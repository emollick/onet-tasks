# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Sampling\_Plan\_U-5418.docx

[Open the file](output/1_Sampling_Plan_U-5418.docx) · Word document, 44 KB

BEFORE THE ALABAMA PUBLIC SERVICE COMMISSION

In re: Tensaw Power Company, Petition for a Distribution Storm Hardening Rider. Docket No. U-5418

Sampling Plan for the 2027 Wood Pole Condition Survey

Filed under paragraph 8 of the Stipulation of November 17, 2026

#### 1. Summary

The Company will estimate the percentage of its wood distribution poles that are Rejects, for the system and for each of the six operating divisions. It will visit 252 map grids drawn at random and inspect 2,514 poles in them, about ten in each grid. Every inspected pole will be excavated to at least 18 inches and bored below grade, or drilled below grade where it cannot be excavated.

On the planning values in Section 4, the main sample is expected to give a margin of error of 1.5 points for the system and between 2.8 and 4.0 points for the divisions, at 95 percent confidence. Those are at or just inside the limits in paragraph 4 of the Stipulation, so the main sample has little to spare. For that reason a reserve of 100 further grids has been drawn now, by the same random method. If a margin is over its limit when the main sample is in, reserve grids will be inspected in May, before crews leave for storm duty.

The Company asks for Staff's comments by February 19, 2027, in particular on two points where the Stipulation leaves room: how trussed poles are classed (Section 3) and how the margins are computed (Section 7 and the Appendix).

#### 2. Poles covered

The survey covers the 165,321 Company-owned wood distribution poles in service on November 30, 2026, as carried in the geographic information system (GIS). Poles owned by others, transmission structures, and steel, concrete and composite poles are excluded, as paragraph 1 provides.

**Grids.** The GIS places 165,107 of these poles in 3,480 quarter-section map grids. Each grid lies in one division. Another 128 grids hold no Company wood poles and were left out.

**Poles with no coordinates.** The other 214 poles are in service but have no usable location in the GIS. They are kept in six lists, one for each division, and each list went into the draw as if it were a grid. Those poles therefore had the same kind of chance as any other. None of the six lists came up.

**Marsh and off-road grids are included.** They hold 5 and 18 percent of the poles. Leaving out either would give those poles no chance of selection.

#### 3. What is measured

A pole is a Reject if its remaining strength at or below the groundline is less than 67 percent of original. At each selected pole the inspector first makes the sound-and-bore call used in routine inspection, and records it. The inspector then digs to at least 18 inches, scrapes and bores below grade, and measures the remaining shell. Remaining strength is worked out from those measurements. The sound-and-bore call does not decide whether a pole is dug, and it does not decide whether a pole is a Reject.

**Poles that cannot be dug.** Where a pole is set in pavement or concrete, or a riser blocks the excavation, the remaining shell will be measured by angled resistance drilling below grade, as paragraph 2 allows. In the 2025 pilot, 45 of 720 poles were in that position, 30 of them in Mobile Metro. Results will be shown separately for dug and drilled poles.

**Trussed poles.** About 2,450 rejected poles were trussed rather than replaced between 2016 and 2025. The definition in paragraph 2 turns on the strength of the pole itself. A trussed pole will therefore be inspected like any other and classed on its wood. The number of trussed poles among the Rejects will be reported for each division, so that the rate can be read either way.

#### 4. Planning values

Sample size depends on how common Rejects are and on how much poles in the same grid resemble one another. Both are taken from Company records.

**Reject rates.** In 2025 the Company inspected 720 poles in three divisions by both methods. Sound and bore rejected 5.3 percent of them, close to the 5.4 percent the routine inspection cycle found across the system from 2016 to 2025. Of the 670 poles that were also dug, 10.6 percent were Rejects below grade. Sound and bore had caught 32 of those 71. A survey planned on the routine figure would be too small, so the pilot's below-grade rates are used for the three pilot divisions. For the other three, the division's routine rate is multiplied by 2.03, the ratio of below-grade to sound-and-bore Rejects on the poles dug in the pilot. Those three rates are the least certain part of this plan, because no poles have been dug there.

**Likeness within grids.** Poles in one grid tend to be of similar age and stand in similar soil, so ten poles in one grid tell less than ten scattered poles. In the pilot the correlation between poles in the same grid, measured within divisions, was 0.06. At about ten poles a grid, that makes the variance about 1.5 times that of the same number of unrelated poles. More poles at each stop would add little; visiting more grids helps more.

#### 5. How the sample was drawn

The sample has two stages, carried out separately in each division.

1.  **Grids.** Each grid was given a size equal to its number of Company wood poles, or ten if it has fewer. Grids were listed by access (road, off-road, marsh) and within that by the share of poles set before 1985. They were then selected at a fixed interval along the running total of size, from a random start. A grid with twice the poles had twice the chance, and the sample is spread across kinds of access and age. Nine Gulf Beaches grids are larger than the interval and are in the sample for certain.

2.  **Main and reserve.** The selected grids were put in random order. The first ones in each division are the main sample. The rest are the reserve, in the order they will be used.

3.  **Poles.** In each grid ten poles were chosen at random from the list of Company wood poles in tag order, or all of them if the grid has ten or fewer. The nine certain grids take 10 to 14 each.

**Chance of selection.** A pole's chance is its grid's chance times the share of the grid's poles taken. In Mobile Metro, 58 grids were drawn from a total size of 45,956. A grid with 100 poles had a chance of 58 x 100 / 45,956, or 12.6 percent. Ten of its 100 poles are inspected, so each pole's chance was 1.26 percent, or 1 in 79. In a grid with 50 poles the grid's chance is half as large and the share taken is twice as large, so the pole's chance is the same. Every pole in a division has the same chance, apart from those in the nine certain Gulf Beaches grids, where it is between 5.6 and 8.0 percent. No pole has a chance of zero.

The draw used a published random number generator (NumPy PCG64, seed 5418). Trial draws were run while the sample sizes were being settled. The selection described here is the single draw made once they were fixed, and no grid or pole has been changed since. The list of selected locations with their selection probabilities, and the full list from which they were drawn, are available to Staff on request.

#### 6. Sample size and expected margins

| **Division**  | **Poles covered** | **Planning rate** | **Main grids** | **Main poles** | **Pole's chance** | **Expected margin (points)** | **Limit (points)** | **Reserve grids** |
|---------------|-------------------|-------------------|----------------|----------------|-------------------|------------------------------|--------------------|-------------------|
| Mobile Metro  | 45,918            | 9.0%              | 58             | 580            | 1 in 79           | 2.8                          | 4.0                | 14                |
| South Mobile  | 30,600            | 12.4%\*           | 43             | 428            | 1 in 71           | 3.8                          | 4.0                | 19                |
| Eastern Shore | 33,960            | 4.8%              | 31             | 310            | 1 in 110          | 2.9                          | 4.0                | 11                |
| Gulf Beaches  | 4,252             | 8.5%\*            | 25             | 246            | 1 in 18           | 3.9                          | 4.0                | 9                 |
| North Baldwin | 21,705            | 12.9%\*           | 41             | 410            | 1 in 53           | 4.0                          | 4.0                | 21                |
| Jackson       | 28,886            | 17.7%             | 54             | 540            | 1 in 54           | 3.9                          | 4.0                | 26                |
| **System**    | **165,321**       | **10.8%**         | **252**        | **2,514**      |                   | **1.5**                      | **1.5**            | **100**           |

\* No pilot in this division; routine rate times 2.03. The Gulf Beaches chance shown is for poles outside the nine certain grids. Expected margins allow for 2 percent of selected poles yielding no measurement.

Grid numbers were set so that each division meets its own limit and the six together meet the system limit. Mobile Metro and the Eastern Shore need fewer grids for their own limits, but together they hold nearly half the poles and so largely decide the system margin.

**These are expectations, not results.** The margins that count are those computed from the survey itself. They will be wider if Rejects are more common than planned or poles within grids are more alike. If rates in the three divisions without a pilot were a quarter higher than planned, the main sample would give margins of 4.2 to 4.4 points there and 1.55 for the system. The reserve exists for that case.

**Using the reserve.** Once the main sample is complete, all seven margins will be computed as in Section 7, and the reserve used as follows.

- If a division is over 4.0 points, its grid count is raised in proportion to the square of its margin over 3.95, rounded up.

- If the system is still over 1.5 points, grids are added one at a time in the division where the next grid narrows the system margin most for its cost.

- Reserve grids are taken in their drawn order, without skipping. The decision uses the margins only. A division's reject rate is never a reason to add or withhold grids.

Selection chances are then restated for the larger sample. The report will give results for the main sample alone and for the main sample with any reserve. The reserve will be used as far as the spring season and the survey's budget allow. If a margin is still over its limit, paragraph 9 applies and further grids will be taken from the same list.

#### 7. How results and margins are computed

Each inspected pole counts for the number of poles it stands for, the inverse of its chance of selection. A division's reject rate is the weighted share of its inspected poles that are Rejects. The system rate is the average of the six division rates, weighted by the number of poles covered in each.

The margin is 1.96 times the standard error. The standard error is computed from the differences between grids within each division, not as if the poles had been chosen one by one. This is the method that reflects how the sample was drawn, as paragraph 4 requires. The formulas are in the Appendix and are fixed by this plan before any field work.

#### 8. Poles selected but not inspected

There are no substitutes. If a selected pole or grid cannot be inspected, no other takes its place. Crews will return at least once for standing water or locked access, and Company staff will call on any owner who refuses. In the pilot, all three refusals were resolved that way.

A pole still not inspected will be reported by division with the reason. It will not be counted as sound. The main estimate leaves it out and lets the inspected poles stand for it. Beside that figure the report will give the rate with every uninspected pole counted as a Reject. A selected pole that was replaced after November 30, 2026 is reported as not inspected. A pole found to belong to another company, or not to be wood, was never among the Poles and is reported separately.

Selected poles will not be replaced, trussed or treated until inspections are finished, unless safety requires it.

#### 9. Re-inspection

Fifteen of the 252 main grids were chosen at random, at least two in each division. All 154 selected poles in them will be inspected a second time by an inspector who did not make the first inspection and has not seen its result. That is 6.1 percent of the poles, and it stays above the 5 percent minimum if reserve grids are added. First-visit inspectors will not be told which grids are to be repeated, and nothing on the pole will show the first result.

The second inspection uses the same method as the first. The report will give the rate of disagreement on whether the pole is a Reject, the number of disagreements in each direction, and the differences in measured strength. If disagreement is near the pilot's 4 percent, its own margin will be about 3 points. The first result stands in the estimates; the second is used only to measure disagreement.

#### 10. Schedule

| **Date (2027)**            | **Step**                                                                                                      |
|----------------------------|---------------------------------------------------------------------------------------------------------------|
| January 29                 | Sampling plan filed                                                                                           |
| February 19                | Staff comments due                                                                                            |
| February 22                | Earliest start of field work                                                                                  |
| February 22 to about May 7 | Main sample and re-inspections. Gulf Beaches grids begin April 19, after the seasonal limits on lane closures |
| About May 12               | Margins computed; decision on the reserve                                                                     |
| May 13 to May 28           | Reserve grids, if needed. Crews go on storm retainer June 1                                                   |
| July 30                    | Results filed                                                                                                 |

#### 11. What the report will contain

Reject rates and margins for the system and each division; numbers of grids and poles selected, inspected and not inspected, with reasons; results for dug and drilled poles; trussed poles among the Rejects; the sound-and-bore calls beside the below-grade results; the re-inspection findings; any use of the reserve; and any departure from this plan.

#### 12. Where each term of the Stipulation is met

| **Paragraph** | **Requirement**                                                                                                  | **Section**    |
|---------------|------------------------------------------------------------------------------------------------------------------|----------------|
| 1             | Every in-service, Company-owned wood distribution pole as of November 30, 2026                                   | 2              |
| 2             | Reject below 67 percent; excavate to 18 inches and bore, or measure by another method where a pole cannot be dug | 3              |
| 3             | System and six division percentages                                                                              | 1, 6, 7        |
| 4             | Margins of 1.5 and 4.0 points, computed to reflect the sample design                                             | 6, 7, Appendix |
| 5             | Probability sample; chances known and above zero; list available to Staff                                        | 2, 5           |
| 6             | Uninspected poles reported, not counted as sound                                                                 | 8              |
| 7             | Blind re-inspection of at least 5 percent                                                                        | 9              |
| 8             | Schedule                                                                                                         | 10             |
| 9             | Further sample if a margin is exceeded                                                                           | 6              |

#### Appendix. Formulas

For grid *i* in a division: *N*_(i) is its number of Poles, *n*_(i) the number inspected, *y*_(i) the number of Rejects found, and π_(i) the grid's chance of selection. Each inspected pole has weight *w*_(i) = *N*_(i) / (*n*_(i) π_(i)). The division's rate is

*p* = Σ *w*_(i) *y*_(i) / *X*, where *X* = Σ *w*_(i) *n*_(i)

Let *e*_(i) = *w*_(i)(*y*_(i) − *p n*_(i)), with mean *ē* over the *k* grids that were not certain to be drawn, and let *s*_(i)² = *y*_(i)(*n*_(i) − *y*_(i)) / \[*n*_(i)(*n*_(i) − 1)\]. The variance of *p* is

*V* = (1 / *X*²) × { \[*k* / (*k* − 1)\] Σ_(A) (1 − π_(i)) (*e*_(i) − *ē*)² + Σ_(B) π_(i) *w*_(i)² *n*_(i) (1 − *n*_(i) / *N*_(i)) *s*_(i)² }

Sum A runs over the grids that were not certain, sum B over all grids in the sample. Sum A measures differences between grids, less the part of the division already seen. Sum B measures differences between poles within grids. The division margin is 1.96 √*V*. The system rate is Σ *W*_(h) *p*_(h) and its margin is 1.96 √(Σ *W*_(h)² *V*_(h)), where *W*_(h) is division *h*'s share of the 165,321 Poles.

The formula treats the grids as a random draw with unequal chances and takes no credit for the ordering by access and age, so it slightly overstates the error. If *r* reserve grids are released in a division where *k* grids not certain were drawn for the main sample, each such grid's chance becomes (*k* + *r*) / *k* times its main-sample chance.

## 2\_Survey\_Workbook\_INTERNAL.xlsx

[Open the file](output/2_Survey_Workbook_INTERNAL.xlsx) · Excel workbook, 728 KB

**Sheet: Start here**

| 2027 Wood Pole Condition Survey: sample, cost and crew workbook |   |   |   |
|---|---|---|---|
| Tensaw Power Company, Docket U-5418. INTERNAL: holds the budget ceiling, contractor rates and the re-inspection list. Send the contractor the separate load file. |   |   |   |
| Result | Value | Limit | Where |
| Grids, main sample | 252 |   | Main sample |
| Poles to inspect, main sample | 2514 |   | Main sample, Pole lines |
| Expected margin, system | 0.015 | 0.015 | Sample size |
| Widest expected division margin | 0.0396 | 0.04 | Sample size |
| Committed cost | 372514 | 410000 | Cost |
| Held for the reserve | 37485.6 |   | Cost |
| Reserve grids that buys | 29 |   | Cost, Reserve |
| Poles inspected a second time | 154 |   | Reinspection |
| Crew-days, committed work | 200.167 |   | Crew-days |
| Crews | 5 |   | Crew-days |
| Committed work finished by, Delta pace | 2027-04-30 | 2027-05-28 | Crew-days |
| Same, pilot pace | 2027-05-07 | 2027-05-28 | Crew-days |
| Chance all seven margins are met by May 28 | 0.69 |   | Risk (simulated) |
| Checks |   |   |   |
| Check | Result |   |   |
| Drawn sample matches the grid counts on Assumptions | ok |   |   |
| All seven expected margins within limits | ok |   |   |
| Committed cost under the ceiling | ok |   |   |
| Stored draw agrees with the frame formulas, all units | ok |   |   |
| Frame plus unlocated poles = 165,321 | ok |   |   |
| Weighted main sample gives back the pole count, within 3 percent | ok |   |   |
| Re-inspection at least 5 percent, reserve included | ok |   |   |
| GIS export counts disagree | 0 |   |   |
| Tabs |   |   |   |
| Tab |   |   | What it is for |
| Assumptions |   |   | Every input. Start here to test a change |
| Sample size |   |   | Margins by division, and what happens if an assumption is wrong |
| Cost |   |   | As drawn, and the planning estimate |
| Crew-days |   |   | Work against the calendar, two paces |
| Main sample |   |   | The drawn grids, with chances, lines to inspect, cost and crew-days |
| Pole lines |   |   | One row per pole, main then reserve. Chidi fills in the tags |
| Reserve |   |   | Extra grids in release order. Hold until released |
| Reinspection |   |   | Second-visit grids. Keep from first-visit crews |
| Draw, Frame |   |   | How the sample was drawn, and a formula check of it |
| Evidence, Pilot grids |   |   | Where the rates and the clustering figure come from |
| Requests tested |   |   | Delta's proposal, dig-the-failures, 5 percent, retreatment |
| Risk |   |   | Chance of meeting all seven margins |
| Blue on yellow = input. Everything else is a formula or a stored draw. |   |   |   |

**Sheet: Assumptions**

| Assumptions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue on yellow is an input. Change it here and Sample size, Cost, Crew-days and Requests tested recalculate. The drawn grids do not change; see the note at the foot. |   |   |   |   |   |   |
| General |   |   |   |   |   |   |
| Item | Value | Source |   |   |   |   |
| Contractor ceiling | 410000 | S. Thomas, December 11, 2026 |   |   |   |   |
| Confidence multiplier, 95 percent | 1.96 | Normal multiplier, as in the pilot memo |   |   |   |   |
| Margin limit, system | 0.015 | Stipulation, paragraph 4 |   |   |   |   |
| Margin limit, each division | 0.04 | Stipulation, paragraph 4 |   |   |   |   |
| Poles inspected per grid | 10 | Choice. Cost per unit of precision is nearly flat from 9 to 12; 10 keeps crew-days down |   |   |   |   |
| Likeness of poles in a grid (intraclass correlation) | 0.06 | Evidence tab, part 4, within divisions |   |   |   |   |
| Share of selected poles that yield a measurement | 0.98 | Assumed. In the pilot 5 of 720 could be neither dug nor drilled (standing water) and refusals were all recovered |   |   |   |   |
| Set-up, access R (road) | 420 | Delta 26-118, section 2 |   |   |   |   |
| Set-up, access O (off-road) | 760 | Delta 26-118, section 2 |   |   |   |   |
| Set-up, access M (marsh) | 1650 | Delta 26-118, section 2 |   |   |   |   |
| Full excavation, per pole | 68 | Delta 26-118, section 2. Includes a sound-and-bore call first |   |   |   |   |
| Angled resistance drilling, per pole, in place of digging | 92 | Delta 26-118, section 2 |   |   |   |   |
| Sound and bore only, per pole | 21 | Delta 26-118, section 2. Used only to test the dig-the-failures idea |   |   |   |   |
| Mobilization and data delivery, three crews | 14500 | Delta 26-118, section 2 |   |   |   |   |
| Each crew beyond three | 12500 | Delta 26-118, section 2. Up to three more available |   |   |   |   |
| Crews | 5 | Choice. See Crew-days tab |   |   |   |   |
| Set-up and travel, crew-days per grid | 0.3333 | Delta 26-118, section 3 |   |   |   |   |
| Set-up and travel at the pilot's pace | 0.4167 | Pilot memo: a grid and a half a day at six poles a grid |   |   |   |   |
| Poles per crew-day once set up | 24 | Delta 26-118, section 3 |   |   |   |   |
| Share of days lost to weather | 0.1429 | Delta 26-118, section 3 |   |   |   |   |
| First field day | 2027-02-22 | Stipulation, paragraph 8 (not before) |   |   |   |   |
| Good Friday, no work | 2027-03-26 | Delta 26-118, section 3 |   |   |   |   |
| First day for Gulf Beaches grids | 2027-04-19 | Lane closures barred March 1 to April 18 |   |   |   |   |
| Last field day | 2027-05-28 | Delta 26-118, section 3. Crews go on storm retainer June 1 |   |   |   |   |
| By division |   |   |   |   |   |   |
| Division | Planning reject rate | Main grids | Reserve grids drawn | Re-inspection grids | Share drilled, not dug | Source of the share drilled |
| Mobile Metro (MOB) | 0.09 | 58 | 14 | 3 | 0.125 | Pilot: 30 of 240 in pavement, concrete or sidewalk |
| South Mobile (SMB) | 0.124 | 43 | 19 | 3 | 0.05 | Assumed; no pilot here. Pilot average was 45 of 720 |
| Eastern Shore (ESH) | 0.048 | 31 | 11 | 2 | 0.04 | Pilot: 9 of 240, concrete or riser |
| Gulf Beaches (GBH) | 0.085 | 25 | 9 | 2 | 0.05 | Assumed; no pilot here |
| North Baldwin (NBW) | 0.129 | 41 | 21 | 2 | 0.03 | Assumed, as Jackson |
| Jackson (WCK) | 0.177 | 54 | 26 | 3 | 0.03 | Pilot: 6 of 240, concrete or riser |
| System |   | 252 | 100 | 15 |   |   |
| The sample on the purple tabs was drawn for the main grid counts, ten poles a grid, shown here on issue. If you change a grid count or the poles per grid, the margins, planning cost and crew-days move at once, and the check on the Start here tab tells you the drawn list no longer matches. To add … |   |   |   |   |   |   |
| Planning rates link to the Evidence tab. Type over one to test a different rate. |   |   |   |   |   |   |

**Sheet: Sample size**

| Sample size and expected margins |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Margin = z x square root of  p(1-p)/n x \[(1-icc) + poles measured per grid x icc x (1-phi)\]. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Division | Poles covered | Size total | Planning reject rate | Grids, main | Poles selected | Poles measured | Share of grids seen, phi | Design effect | Expected margin | Limit | Meets? | Grids this limit alone needs | Share of system |
| Mobile Metro (MOB) | 45918 | 45956 | 0.09 | 58 | 579.52 | 567.93 | 0.1184 | 1.458 | 0.0284 | 0.04 | yes | 30 | 0.2778 |
| South Mobile (SMB) | 30600 | 30673 | 0.124 | 43 | 428.977 | 420.397 | 0.1151 | 1.4591 | 0.0381 | 0.04 | yes | 40 | 0.1851 |
| Eastern Shore (ESH) | 33960 | 34014 | 0.048 | 31 | 309.508 | 303.318 | 0.0755 | 1.4827 | 0.0293 | 0.04 | yes | 17 | 0.2054 |
| Gulf Beaches (GBH) | 4252 | 4370 | 0.085 | 25 | 243.249 | 238.384 | 0.502 | 1.2249 | 0.0392 | 0.04 | yes | 25 | 0.0257 |
| North Baldwin (NBW) | 21705 | 21899 | 0.129 | 41 | 406.368 | 398.24 | 0.1248 | 1.4501 | 0.0396 | 0.04 | yes | 41 | 0.1313 |
| Jackson (WCK) | 28886 | 29254 | 0.177 | 54 | 533.207 | 522.543 | 0.1159 | 1.4533 | 0.0395 | 0.04 | yes | 53 | 0.1747 |
| System | 165321 | 166166 | 0.1079 | 252 | 2500.83 | 2450.81 |   | 1.4835 | 0.015 | 0.015 | yes | 206 | 1 |
| Phi is the average chance that a grid is in the sample, weighted by its size. Where a good part of a division's grids are visited, there is less left to chance between grids. It matters mainly in Gulf Beaches. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Column M gives the fewest grids that hold that division to 4.0 points. The sum of column M does not by itself hold the system to 1.5; the rest of the grids are there for that, most of them in Mobile Metro and the Eastern Shore, which are large. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Column F is the long-run average for this design. The list actually drawn is on the Main sample tab and totals slightly differently. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What if an assumption is wrong? Expected margins, main sample only |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | MOB | SMB | ESH | GBH | NBW | WCK | System | Grids | Poles per grid | icc |   | All limits met? |   |
| 1. As planned | 0.0284 | 0.0381 | 0.0293 | 0.0392 | 0.0396 | 0.0395 | 0.015 | 252 | 10 | 0.06 |   | yes |   |
| 2. Poles in a grid more alike (pilot memo figure) | 0.0303 | 0.0406 | 0.0313 | 0.0407 | 0.0422 | 0.042 | 0.0159 | 252 | 10 | 0.0859 |   | NO |   |
| 3. Rates one quarter higher where there was no pilot | 0.0284 | 0.0418 | 0.0293 | 0.0433 | 0.0435 | 0.0395 | 0.0155 | 252 | 10 | 0.06 |   | NO |   |
| 4. Every division at 5 percent: what the plan would look like | 0.0216 | 0.0252 | 0.0299 | 0.0306 | 0.0258 | 0.0225 | 0.0111 | 252 | 10 | 0.06 |   | yes |   |
| If the survey had been sized on 5 percent |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | MOB | SMB | ESH | GBH | NBW | WCK | System |   |   |   |   |   |   |
| Grids needed if every rate were 5 percent | 32 | 24 | 18 | 16 | 23 | 30 | 143 |   |   |   |   |   |   |
| Margins it would actually give at the planning rates | 0.0387 | 0.0515 | 0.0387 | 0.051 | 0.0535 | 0.0535 | 0.0202 |   |   |   |   |   |   |

**Sheet: Cost**

| Cost |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Delta 26-118 unit rates. Part 1 prices the grids actually drawn and is the figure to quote. Part 2 is the long-run estimate and is what moves when you change a grid count or poles per grid. |   |   |   |   |   |   |   |   |   |
| 1. Cost of the sample as drawn |   |   |   |   |   |   |   |   |   |
| Division | Grids, road | Grids, off-road | Grids, marsh | Grids | Poles | Set-up | Inspection | Total | Per pole |
| Mobile Metro (MOB) | 54 | 3 | 1 | 58 | 580 | 26610 | 41180 | 67790 | 116.879 |
| South Mobile (SMB) | 31 | 9 | 3 | 43 | 428 | 24810 | 29617.6 | 54427.6 | 127.167 |
| Eastern Shore (ESH) | 29 | 2 | 0 | 31 | 310 | 13700 | 21377.6 | 35077.6 | 113.153 |
| Gulf Beaches (GBH) | 21 | 1 | 3 | 25 | 246 | 14530 | 17023.2 | 31553.2 | 128.265 |
| North Baldwin (NBW) | 22 | 17 | 2 | 41 | 410 | 25460 | 28175.2 | 53635.2 | 130.818 |
| Jackson (WCK) | 28 | 22 | 4 | 54 | 540 | 35080 | 37108.8 | 72188.8 | 133.683 |
| Main sample | 185 | 54 | 13 | 252 | 2514 | 140190 | 174482 | 314672 | 125.168 |
| Re-inspection by a second crew |   |   |   | 15 | 154 | 7660 | 10682 | 18342 |   |
| Mobilization and data delivery |   |   |   |   |   |   |   | 14500 |   |
| Crews beyond three |   |   |   | 2 |   |   |   | 25000 |   |
| COMMITTED COST |   |   |   |   |   |   |   | 372514 |   |
| Ceiling |   |   |   |   |   |   |   | 410000 |   |
| HELD for the reserve |   |   |   |   |   |   |   | 37485.6 |   |
| Set-up as a share of committed cost |   |   |   |   |   |   |   | 0.3969 |   |
| 2. Planning estimate for the grid counts on the Assumptions tab |   |   |   |   |   |   |   |   |   |
| Division | Average set-up | Grids | Poles | Set-up | Inspection | Total |   |   |   |
| Mobile Metro (MOB) | 475.274 | 58 | 579.52 | 27565.9 | 41145.9 | 68711.8 |   |   |   |
| South Mobile (SMB) | 599.819 | 43 | 428.977 | 25792.2 | 29685.2 | 55477.4 |   |   |   |
| Eastern Shore (ESH) | 467.386 | 31 | 309.508 | 14489 | 21343.7 | 35832.6 |   |   |   |
| Gulf Beaches (GBH) | 641.298 | 25 | 243.249 | 16032.5 | 16832.9 | 32865.3 |   |   |   |
| North Baldwin (NBW) | 595.174 | 41 | 406.368 | 24402.1 | 27925.6 | 52327.7 |   |   |   |
| Jackson (WCK) | 658.899 | 54 | 533.207 | 35580.5 | 36642 | 72222.5 |   |   |   |
| Main sample |   | 252 | 2500.83 | 143862 | 173575 | 317437 |   |   |   |
| Re-inspection |   | 15 |   |   |   | 19020.8 |   |   |   |
| Mobilization and extra crews |   |   |   |   |   | 39500 |   |   |   |
| Planning estimate |   |   |   |   |   | 375958 |   |   |   |
| Room under the ceiling |   |   |   |   |   | 34041.9 |   |   |   |
| Cost as drawn less estimate |   |   |   |   |   | -3443.75 |   |   |   |
| The drawn list differs from the estimate because chance put slightly fewer or more marsh and off-road grids in it than average. |   |   |   |   |   |   |   |   |   |
| 3. What the held sum buys |   |   |   |   |   |   |   |   |   |
| Average cost of a reserve grid | 1288.64 |   |   |   |   |   |   |   |   |
| Reserve grids the held sum buys | 29 |   |   |   |   |   |   |   |   |
| Reserve grids drawn and ready | 100 |   |   |   |   |   |   |   |   |
| The held sum also stands behind any overrun on the committed work, such as more poles in pavement than allowed for. Whatever is left when the last margin is met goes back. |   |   |   |   |   |   |   |   |   |

**Sheet: Crew-days**

| Crew-days and calendar |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Delta allows a third of a crew-day per grid and 24 poles a crew-day after that. The pilot ran slower, so both paces are shown. |   |   |   |   |   |   |
| Division | Grids | Poles | Crew-days, Delta pace | Crew-days, pilot pace |   |   |
| Mobile Metro (MOB) | 58 | 580 | 43.5 | 48.3333 |   |   |
| South Mobile (SMB) | 43 | 428 | 32.1667 | 35.75 |   |   |
| Eastern Shore (ESH) | 31 | 310 | 23.25 | 25.8333 |   |   |
| Gulf Beaches (GBH) | 25 | 246 | 18.5833 | 20.6667 |   |   |
| North Baldwin (NBW) | 41 | 410 | 30.75 | 34.1667 |   |   |
| Jackson (WCK) | 54 | 540 | 40.5 | 45 |   |   |
| Re-inspection | 15 | 154 | 11.4167 | 12.6667 |   |   |
| Committed work | 267 | 2668 | 200.167 | 222.417 |   |   |
| Reserve, if the held sum is all used | 29 | 290 | 21.75 | 24.1667 |   |   |
| All work | 296 | 2958 | 221.917 | 246.583 |   |   |
| Calendar |   |   |   |   |   |   |
| Week beginning | Work days | Crew-days available | Running total | Committed work done, Delta pace | Committed work done, pilot pace | Gulf Beaches crew-days possible |
| 2027-02-22 | 5 | 21.4286 | 21.4286 | 0.1071 | 0.0963 | 0 |
| 2027-03-01 | 5 | 21.4286 | 42.8571 | 0.2141 | 0.1927 | 0 |
| 2027-03-08 | 5 | 21.4286 | 64.2857 | 0.3212 | 0.289 | 0 |
| 2027-03-15 | 5 | 21.4286 | 85.7143 | 0.4282 | 0.3854 | 0 |
| 2027-03-22 | 4 | 17.1429 | 102.857 | 0.5139 | 0.4625 | 0 |
| 2027-03-29 | 5 | 21.4286 | 124.286 | 0.6209 | 0.5588 | 0 |
| 2027-04-05 | 5 | 21.4286 | 145.714 | 0.728 | 0.6551 | 0 |
| 2027-04-12 | 5 | 21.4286 | 167.143 | 0.835 | 0.7515 | 0 |
| 2027-04-19 | 5 | 21.4286 | 188.571 | 0.9421 | 0.8478 | 21.4286 |
| 2027-04-26 | 5 | 21.4286 | 210 | 1 | 0.9442 | 21.4286 |
| 2027-05-03 | 5 | 21.4286 | 231.429 | 1 | 1 | 21.4286 |
| 2027-05-10 | 5 | 21.4286 | 252.857 | 1 | 1 | 21.4286 |
| 2027-05-17 | 5 | 21.4286 | 274.286 | 1 | 1 | 21.4286 |
| 2027-05-24 | 5 | 21.4286 | 295.714 | 1 | 1 | 21.4286 |
| Total | 69 | 295.714 |   |   |   | 128.571 |
| Checks |   |   |   |   |   |   |
| Committed work finished by Friday, Delta pace | 2027-04-30 |   |   |   |   |   |
| Committed work finished by Friday, pilot pace | 2027-05-07 |   |   |   |   |   |
| Share of the season used, all work, Delta pace | 0.7504 |   |   |   |   |   |
| Share of the season used, all work, pilot pace | 0.8339 |   |   |   |   |   |
| Gulf Beaches work against crew-days from April 19, pilot pace | 0.1607 |   |   |   |   |   |
| Same, four crews: all work, Delta pace | 0.9381 |   |   |   |   |   |
| Same, four crews: all work, pilot pace | 1.0423 |   |   |   |   |   |
| Same, three crews: committed work only, Delta pace | 1.1282 |   |   |   |   |   |
| Three crews cannot finish even the committed work. Four can finish it, but at the pilot's pace they have no time left to work the reserve. Five finish by late April or early May and leave about three weeks for the reserve. That is what the fifth crew buys. |   |   |   |   |   |   |

**Sheet: Main sample**

| Main sample, grid by grid |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Crews inspect these grids and these lines only. No substitutes. Chidi: enter the line count of each export in column R; if it differs from column F, stop and call before numbering. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Grid | Div | Service center | Access | Wood poles on list | Poles to inspect | Grid chance | Share of grid taken | Pole chance | One pole stands for | Lines to inspect, counting down the grid's wood poles in tag order | Field window | Set-up | Pole cost | Grid cost |
| 1 | 04S-01W-29-NE | MOB | Crichton | O | 39 | 10 | 0.0492 | 0.2564 | 0.0126 | 79.2345 | 2, 5, 11, 12, 16, 17, 19, 24, 25, 31 | Feb 22 - May 28 | 760 | 710 | 1470 |
| 2 | 04S-01W-08-NE | MOB | Crichton | R | 30 | 10 | 0.0379 | 0.3333 | 0.0126 | 79.2345 | 1, 9, 10, 12, 15, 16, 24, 27, 29, 30 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 3 | 04S-01W-12-NW | MOB | Crichton | R | 211 | 10 | 0.2663 | 0.0474 | 0.0126 | 79.2345 | 6, 37, 62, 74, 81, 82, 106, 124, 155, 169 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 4 | 04S-01W-12-SE | MOB | Crichton | R | 177 | 10 | 0.2234 | 0.0565 | 0.0126 | 79.2345 | 19, 22, 36, 42, 46, 56, 97, 98, 119, 172 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 5 | 04S-01W-18-NW | MOB | Crichton | R | 20 | 10 | 0.0252 | 0.5 | 0.0126 | 79.2345 | 2, 3, 7, 8, 9, 10, 11, 15, 17, 19 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 6 | 04S-01W-21-SW | MOB | Crichton | R | 31 | 10 | 0.0391 | 0.3226 | 0.0126 | 79.2345 | 2, 4, 5, 11, 14, 17, 18, 20, 25, 27 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 7 | 04S-01W-30-SE | MOB | Crichton | R | 28 | 10 | 0.0353 | 0.3571 | 0.0126 | 79.2345 | 1, 7, 10, 16, 17, 18, 21, 22, 24, 27 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 8 | 04S-01W-35-SE | MOB | Crichton | R | 38 | 10 | 0.048 | 0.2632 | 0.0126 | 79.2345 | 9, 13, 15, 19, 20, 22, 32, 33, 34, 37 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 9 | 04S-01W-36-NW | MOB | Crichton | R | 96 | 10 | 0.1212 | 0.1042 | 0.0126 | 79.2345 | 23, 27, 47, 51, 59, 60, 65, 66, 92, 93 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 10 | 04S-02W-04-SW | MOB | Crichton | R | 175 | 10 | 0.2209 | 0.0571 | 0.0126 | 79.2345 | 17, 33, 53, 65, 75, 108, 132, 155, 157, 158 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 11 | 04S-02W-17-NW | MOB | Crichton | R | 122 | 10 | 0.154 | 0.082 | 0.0126 | 79.2345 | 42, 44, 48, 56, 61, 65, 69, 70, 98, 120 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 12 | 04S-02W-29-NW | MOB | Crichton | R | 49 | 10 | 0.0618 | 0.2041 | 0.0126 | 79.2345 | 1, 4, 7, 10, 13, 16, 30, 37, 43, 47 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 13 | 04S-02W-31-SE | MOB | Crichton | R | 45 | 10 | 0.0568 | 0.2222 | 0.0126 | 79.2345 | 1, 2, 5, 18, 20, 24, 27, 30, 31, 34 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 14 | 04S-02W-31-SW | MOB | Crichton | R | 150 | 10 | 0.1893 | 0.0667 | 0.0126 | 79.2345 | 1, 8, 28, 34, 39, 40, 71, 73, 92, 146 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 15 | 04S-02W-32-NW | MOB | Crichton | R | 48 | 10 | 0.0606 | 0.2083 | 0.0126 | 79.2345 | 5, 7, 8, 9, 23, 24, 41, 42, 45, 48 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 16 | 04S-02W-33-NE | MOB | Crichton | R | 85 | 10 | 0.1073 | 0.1176 | 0.0126 | 79.2345 | 4, 7, 8, 15, 31, 40, 43, 49, 74, 84 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 17 | 04S-02W-33-SE | MOB | Crichton | R | 20 | 10 | 0.0252 | 0.5 | 0.0126 | 79.2345 | 2, 4, 6, 8, 10, 12, 13, 14, 16, 20 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 18 | 05S-01W-07-NE | MOB | Crichton | R | 105 | 10 | 0.1325 | 0.0952 | 0.0126 | 79.2345 | 6, 18, 20, 39, 46, 57, 62, 71, 98, 104 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 19 | 05S-01W-07-NW | MOB | Crichton | R | 74 | 10 | 0.0934 | 0.1351 | 0.0126 | 79.2345 | 6, 16, 18, 37, 42, 45, 51, 60, 71, 74 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 20 | 05S-01W-08-SW | MOB | Crichton | R | 87 | 10 | 0.1098 | 0.1149 | 0.0126 | 79.2345 | 3, 15, 37, 40, 52, 53, 60, 70, 76, 84 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 21 | 05S-01W-12-NW | MOB | Crichton | R | 222 | 10 | 0.2802 | 0.045 | 0.0126 | 79.2345 | 33, 53, 61, 85, 110, 115, 135, 154, 196, 197 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 22 | 05S-01W-14-SE | MOB | Crichton | R | 54 | 10 | 0.0682 | 0.1852 | 0.0126 | 79.2345 | 1, 3, 10, 14, 19, 21, 22, 26, 27, 44 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 23 | 05S-01W-22-NE | MOB | Crichton | R | 157 | 10 | 0.1981 | 0.0637 | 0.0126 | 79.2345 | 14, 40, 50, 66, 73, 102, 111, 134, 136, 149 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 24 | 05S-01W-23-SE | MOB | Crichton | R | 147 | 10 | 0.1855 | 0.068 | 0.0126 | 79.2345 | 5, 19, 38, 55, 78, 79, 80, 110, 133, 145 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 25 | 05S-01W-30-SW | MOB | Crichton | R | 34 | 10 | 0.0429 | 0.2941 | 0.0126 | 79.2345 | 11, 12, 16, 17, 18, 23, 24, 25, 27, 29 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 26 | 05S-01W-35-SW | MOB | Crichton | R | 68 | 10 | 0.0858 | 0.1471 | 0.0126 | 79.2345 | 11, 19, 28, 30, 32, 42, 44, 60, 63, 67 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 27 | 05S-01W-36-NE | MOB | Crichton | R | 52 | 10 | 0.0656 | 0.1923 | 0.0126 | 79.2345 | 3, 7, 11, 17, 29, 34, 37, 42, 47, 48 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 28 | 03S-01W-01-SW | MOB | Halls Mill | M | 43 | 10 | 0.0543 | 0.2326 | 0.0126 | 79.2345 | 2, 4, 5, 9, 14, 15, 19, 26, 27, 32 | Feb 22 - May 28 | 1650 | 710 | 2360 |
| 29 | 03S-02W-24-NW | MOB | Halls Mill | O | 53 | 10 | 0.0669 | 0.1887 | 0.0126 | 79.2345 | 2, 22, 32, 33, 36, 38, 39, 40, 50, 52 | Feb 22 - May 28 | 760 | 710 | 1470 |
| 30 | 03S-02W-33-NE | MOB | Halls Mill | O | 51 | 10 | 0.0644 | 0.1961 | 0.0126 | 79.2345 | 3, 4, 14, 18, 19, 25, 31, 47, 50, 51 | Feb 22 - May 28 | 760 | 710 | 1470 |
| 31 | 03S-01W-02-NW | MOB | Halls Mill | R | 81 | 10 | 0.1022 | 0.1235 | 0.0126 | 79.2345 | 2, 19, 21, 23, 26, 38, 53, 60, 61, 68 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 32 | 03S-01W-03-SW | MOB | Halls Mill | R | 75 | 10 | 0.0947 | 0.1333 | 0.0126 | 79.2345 | 5, 8, 11, 12, 20, 27, 33, 41, 57, 61 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 33 | 03S-01W-17-NE | MOB | Halls Mill | R | 80 | 10 | 0.101 | 0.125 | 0.0126 | 79.2345 | 5, 8, 9, 22, 27, 34, 47, 57, 66, 73 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 34 | 03S-01W-25-NW | MOB | Halls Mill | R | 58 | 10 | 0.0732 | 0.1724 | 0.0126 | 79.2345 | 8, 13, 16, 17, 19, 25, 33, 34, 39, 43 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 35 | 03S-01W-34-NW | MOB | Halls Mill | R | 88 | 10 | 0.1111 | 0.1136 | 0.0126 | 79.2345 | 22, 33, 37, 45, 64, 67, 69, 72, 73, 83 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 36 | 03S-01W-34-SE | MOB | Halls Mill | R | 117 | 10 | 0.1477 | 0.0855 | 0.0126 | 79.2345 | 18, 22, 38, 51, 57, 69, 89, 91, 102, 105 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 37 | 03S-02W-09-NE | MOB | Halls Mill | R | 52 | 10 | 0.0656 | 0.1923 | 0.0126 | 79.2345 | 1, 2, 19, 20, 22, 24, 25, 36, 40, 46 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 38 | 03S-02W-10-SW | MOB | Halls Mill | R | 154 | 10 | 0.1944 | 0.0649 | 0.0126 | 79.2345 | 2, 18, 26, 46, 59, 66, 69, 79, 88, 141 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 39 | 03S-02W-13-NW | MOB | Halls Mill | R | 61 | 10 | 0.077 | 0.1639 | 0.0126 | 79.2345 | 1, 3, 17, 24, 27, 31, 32, 35, 44, 53 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 40 | 03S-02W-15-SE | MOB | Halls Mill | R | 196 | 10 | 0.2474 | 0.051 | 0.0126 | 79.2345 | 13, 44, 69, 100, 101, 103, 123, 126, 133, 190 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 41 | 03S-02W-28-SW | MOB | Halls Mill | R | 107 | 10 | 0.135 | 0.0935 | 0.0126 | 79.2345 | 1, 19, 31, 34, 42, 49, 51, 57, 68, 88 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 42 | 03S-02W-33-SW | MOB | Halls Mill | R | 40 | 10 | 0.0505 | 0.25 | 0.0126 | 79.2345 | 4, 8, 11, 20, 23, 25, 27, 28, 32, 36 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 43 | 05S-02W-07-NE | MOB | Halls Mill | R | 65 | 10 | 0.082 | 0.1538 | 0.0126 | 79.2345 | 2, 4, 5, 11, 14, 16, 29, 37, 51, 54 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 44 | 05S-02W-07-SW | MOB | Halls Mill | R | 68 | 10 | 0.0858 | 0.1471 | 0.0126 | 79.2345 | 20, 22, 23, 29, 44, 49, 51, 58, 62, 68 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 45 | 05S-02W-09-NW | MOB | Halls Mill | R | 116 | 10 | 0.1464 | 0.0862 | 0.0126 | 79.2345 | 1, 41, 51, 61, 69, 71, 80, 85, 93, 99 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 46 | 05S-02W-20-NW | MOB | Halls Mill | R | 158 | 10 | 0.1994 | 0.0633 | 0.0126 | 79.2345 | 5, 12, 24, 50, 65, 107, 108, 113, 132, 133 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 47 | 04S-03W-02-SW | MOB | Prichard | R | 137 | 10 | 0.1729 | 0.073 | 0.0126 | 79.2345 | 21, 45, 59, 66, 85, 103, 109, 120, 124, 128 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 48 | 04S-03W-05-NE | MOB | Prichard | R | 119 | 10 | 0.1502 | 0.084 | 0.0126 | 79.2345 | 30, 39, 48, 50, 53, 77, 82, 85, 95, 105 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 49 | 04S-03W-19-SW | MOB | Prichard | R | 225 | 10 | 0.284 | 0.0444 | 0.0126 | 79.2345 | 3, 11, 15, 25, 53, 90, 99, 115, 124, 199 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 50 | 04S-03W-23-SE | MOB | Prichard | R | 30 | 10 | 0.0379 | 0.3333 | 0.0126 | 79.2345 | 5, 8, 13, 14, 15, 18, 20, 21, 27, 29 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 51 | 04S-03W-23-SW | MOB | Prichard | R | 56 | 10 | 0.0707 | 0.1786 | 0.0126 | 79.2345 | 5, 18, 25, 29, 30, 38, 48, 52, 53, 56 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 52 | 04S-03W-33-NE | MOB | Prichard | R | 73 | 10 | 0.0921 | 0.137 | 0.0126 | 79.2345 | 2, 5, 16, 18, 23, 35, 42, 56, 70, 72 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 53 | 05S-03W-04-NE | MOB | Prichard | R | 26 | 10 | 0.0328 | 0.3846 | 0.0126 | 79.2345 | 1, 2, 4, 6, 8, 13, 14, 18, 20, 22 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 54 | 05S-03W-06-NW | MOB | Prichard | R | 111 | 10 | 0.1401 | 0.0901 | 0.0126 | 79.2345 | 8, 16, 29, 33, 46, 59, 63, 80, 93, 103 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 55 | 05S-03W-16-NW | MOB | Prichard | R | 72 | 10 | 0.0909 | 0.1389 | 0.0126 | 79.2345 | 6, 17, 21, 29, 43, 52, 53, 56, 58, 59 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 56 | 05S-03W-23-SW | MOB | Prichard | R | 171 | 10 | 0.2158 | 0.0585 | 0.0126 | 79.2345 | 39, 59, 62, 87, 95, 104, 130, 133, 147, 156 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 57 | 05S-03W-24-SW | MOB | Prichard | R | 105 | 10 | 0.1325 | 0.0952 | 0.0126 | 79.2345 | 30, 33, 40, 48, 67, 69, 81, 84, 89, 92 | Feb 22 - May 28 | 420 | 710 | 1130 |

… (195 more rows and more columns in the original file)

**Sheet: Pole lines**

| Pole lines |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row per pole to inspect. Chidi fills in the tag from the export: line 1 is the lowest tag among the grid's Company wood poles in service November 30, 2026. |   |   |   |   |   |   |   |   |   |   |
| Sample no. | Status | Grid | Div | Service center | Access | Line no. | Lines in grid | Pole tag | Pole chance | Weight |
| MOB-001-01 | MAIN | 04S-01W-29-NE | MOB | Crichton | O | 2 | 39 |   | 0.0126 | 79.2345 |
| MOB-001-02 | MAIN | 04S-01W-29-NE | MOB | Crichton | O | 5 | 39 |   | 0.0126 | 79.2345 |
| MOB-001-03 | MAIN | 04S-01W-29-NE | MOB | Crichton | O | 11 | 39 |   | 0.0126 | 79.2345 |
| MOB-001-04 | MAIN | 04S-01W-29-NE | MOB | Crichton | O | 12 | 39 |   | 0.0126 | 79.2345 |
| MOB-001-05 | MAIN | 04S-01W-29-NE | MOB | Crichton | O | 16 | 39 |   | 0.0126 | 79.2345 |
| MOB-001-06 | MAIN | 04S-01W-29-NE | MOB | Crichton | O | 17 | 39 |   | 0.0126 | 79.2345 |
| MOB-001-07 | MAIN | 04S-01W-29-NE | MOB | Crichton | O | 19 | 39 |   | 0.0126 | 79.2345 |
| MOB-001-08 | MAIN | 04S-01W-29-NE | MOB | Crichton | O | 24 | 39 |   | 0.0126 | 79.2345 |
| MOB-001-09 | MAIN | 04S-01W-29-NE | MOB | Crichton | O | 25 | 39 |   | 0.0126 | 79.2345 |
| MOB-001-10 | MAIN | 04S-01W-29-NE | MOB | Crichton | O | 31 | 39 |   | 0.0126 | 79.2345 |
| MOB-002-01 | MAIN | 04S-01W-08-NE | MOB | Crichton | R | 1 | 30 |   | 0.0126 | 79.2345 |
| MOB-002-02 | MAIN | 04S-01W-08-NE | MOB | Crichton | R | 9 | 30 |   | 0.0126 | 79.2345 |
| MOB-002-03 | MAIN | 04S-01W-08-NE | MOB | Crichton | R | 10 | 30 |   | 0.0126 | 79.2345 |
| MOB-002-04 | MAIN | 04S-01W-08-NE | MOB | Crichton | R | 12 | 30 |   | 0.0126 | 79.2345 |
| MOB-002-05 | MAIN | 04S-01W-08-NE | MOB | Crichton | R | 15 | 30 |   | 0.0126 | 79.2345 |
| MOB-002-06 | MAIN | 04S-01W-08-NE | MOB | Crichton | R | 16 | 30 |   | 0.0126 | 79.2345 |
| MOB-002-07 | MAIN | 04S-01W-08-NE | MOB | Crichton | R | 24 | 30 |   | 0.0126 | 79.2345 |
| MOB-002-08 | MAIN | 04S-01W-08-NE | MOB | Crichton | R | 27 | 30 |   | 0.0126 | 79.2345 |
| MOB-002-09 | MAIN | 04S-01W-08-NE | MOB | Crichton | R | 29 | 30 |   | 0.0126 | 79.2345 |
| MOB-002-10 | MAIN | 04S-01W-08-NE | MOB | Crichton | R | 30 | 30 |   | 0.0126 | 79.2345 |
| MOB-003-01 | MAIN | 04S-01W-12-NW | MOB | Crichton | R | 6 | 211 |   | 0.0126 | 79.2345 |
| MOB-003-02 | MAIN | 04S-01W-12-NW | MOB | Crichton | R | 37 | 211 |   | 0.0126 | 79.2345 |
| MOB-003-03 | MAIN | 04S-01W-12-NW | MOB | Crichton | R | 62 | 211 |   | 0.0126 | 79.2345 |
| MOB-003-04 | MAIN | 04S-01W-12-NW | MOB | Crichton | R | 74 | 211 |   | 0.0126 | 79.2345 |
| MOB-003-05 | MAIN | 04S-01W-12-NW | MOB | Crichton | R | 81 | 211 |   | 0.0126 | 79.2345 |
| MOB-003-06 | MAIN | 04S-01W-12-NW | MOB | Crichton | R | 82 | 211 |   | 0.0126 | 79.2345 |
| MOB-003-07 | MAIN | 04S-01W-12-NW | MOB | Crichton | R | 106 | 211 |   | 0.0126 | 79.2345 |
| MOB-003-08 | MAIN | 04S-01W-12-NW | MOB | Crichton | R | 124 | 211 |   | 0.0126 | 79.2345 |
| MOB-003-09 | MAIN | 04S-01W-12-NW | MOB | Crichton | R | 155 | 211 |   | 0.0126 | 79.2345 |
| MOB-003-10 | MAIN | 04S-01W-12-NW | MOB | Crichton | R | 169 | 211 |   | 0.0126 | 79.2345 |
| MOB-004-01 | MAIN | 04S-01W-12-SE | MOB | Crichton | R | 19 | 177 |   | 0.0126 | 79.2345 |
| MOB-004-02 | MAIN | 04S-01W-12-SE | MOB | Crichton | R | 22 | 177 |   | 0.0126 | 79.2345 |
| MOB-004-03 | MAIN | 04S-01W-12-SE | MOB | Crichton | R | 36 | 177 |   | 0.0126 | 79.2345 |
| MOB-004-04 | MAIN | 04S-01W-12-SE | MOB | Crichton | R | 42 | 177 |   | 0.0126 | 79.2345 |
| MOB-004-05 | MAIN | 04S-01W-12-SE | MOB | Crichton | R | 46 | 177 |   | 0.0126 | 79.2345 |
| MOB-004-06 | MAIN | 04S-01W-12-SE | MOB | Crichton | R | 56 | 177 |   | 0.0126 | 79.2345 |
| MOB-004-07 | MAIN | 04S-01W-12-SE | MOB | Crichton | R | 97 | 177 |   | 0.0126 | 79.2345 |
| MOB-004-08 | MAIN | 04S-01W-12-SE | MOB | Crichton | R | 98 | 177 |   | 0.0126 | 79.2345 |
| MOB-004-09 | MAIN | 04S-01W-12-SE | MOB | Crichton | R | 119 | 177 |   | 0.0126 | 79.2345 |
| MOB-004-10 | MAIN | 04S-01W-12-SE | MOB | Crichton | R | 172 | 177 |   | 0.0126 | 79.2345 |
| MOB-005-01 | MAIN | 04S-01W-18-NW | MOB | Crichton | R | 2 | 20 |   | 0.0126 | 79.2345 |
| MOB-005-02 | MAIN | 04S-01W-18-NW | MOB | Crichton | R | 3 | 20 |   | 0.0126 | 79.2345 |
| MOB-005-03 | MAIN | 04S-01W-18-NW | MOB | Crichton | R | 7 | 20 |   | 0.0126 | 79.2345 |
| MOB-005-04 | MAIN | 04S-01W-18-NW | MOB | Crichton | R | 8 | 20 |   | 0.0126 | 79.2345 |
| MOB-005-05 | MAIN | 04S-01W-18-NW | MOB | Crichton | R | 9 | 20 |   | 0.0126 | 79.2345 |
| MOB-005-06 | MAIN | 04S-01W-18-NW | MOB | Crichton | R | 10 | 20 |   | 0.0126 | 79.2345 |
| MOB-005-07 | MAIN | 04S-01W-18-NW | MOB | Crichton | R | 11 | 20 |   | 0.0126 | 79.2345 |
| MOB-005-08 | MAIN | 04S-01W-18-NW | MOB | Crichton | R | 15 | 20 |   | 0.0126 | 79.2345 |
| MOB-005-09 | MAIN | 04S-01W-18-NW | MOB | Crichton | R | 17 | 20 |   | 0.0126 | 79.2345 |
| MOB-005-10 | MAIN | 04S-01W-18-NW | MOB | Crichton | R | 19 | 20 |   | 0.0126 | 79.2345 |
| MOB-006-01 | MAIN | 04S-01W-21-SW | MOB | Crichton | R | 2 | 31 |   | 0.0126 | 79.2345 |
| MOB-006-02 | MAIN | 04S-01W-21-SW | MOB | Crichton | R | 4 | 31 |   | 0.0126 | 79.2345 |
| MOB-006-03 | MAIN | 04S-01W-21-SW | MOB | Crichton | R | 5 | 31 |   | 0.0126 | 79.2345 |
| MOB-006-04 | MAIN | 04S-01W-21-SW | MOB | Crichton | R | 11 | 31 |   | 0.0126 | 79.2345 |
| MOB-006-05 | MAIN | 04S-01W-21-SW | MOB | Crichton | R | 14 | 31 |   | 0.0126 | 79.2345 |
| MOB-006-06 | MAIN | 04S-01W-21-SW | MOB | Crichton | R | 17 | 31 |   | 0.0126 | 79.2345 |
| MOB-006-07 | MAIN | 04S-01W-21-SW | MOB | Crichton | R | 18 | 31 |   | 0.0126 | 79.2345 |

… (3,454 more rows in the original file)

**Sheet: Reserve**

| Reserve, in release order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Not for the contractor until released. Work down each division in order, no skipping. Chances shown are those that apply if the whole reserve in the division were released; the Draw tab gives the chance for any number released. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release order | Grid | Div | Service center | Access | Wood poles on list | Poles to inspect | Grid chance | Share of grid taken | Pole chance | One pole stands for | Lines to inspect, counting down the grid's wood poles in tag order | Field window | Set-up | Pole cost | Grid cost |
| 1 | 05S-02W-23-SW | MOB | Halls Mill | R | 191 | 10 | 0.2992 | 0.0524 | 0.0157 | 63.8278 | 57, 59, 95, 132, 133, 143, 155, 160, 165, 169 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 2 | 04S-01W-15-SE | MOB | Crichton | R | 46 | 10 | 0.0721 | 0.2174 | 0.0157 | 63.8278 | 2, 4, 5, 7, 19, 25, 27, 34, 40, 42 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 3 | 05S-01W-16-SE | MOB | Crichton | R | 174 | 10 | 0.2726 | 0.0575 | 0.0157 | 63.8278 | 5, 21, 32, 42, 43, 60, 88, 90, 120, 138 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 4 | 04S-01W-32-NW | MOB | Crichton | R | 90 | 10 | 0.141 | 0.1111 | 0.0157 | 63.8278 | 16, 24, 27, 31, 33, 42, 44, 47, 50, 62 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 5 | 05S-03W-24-NE | MOB | Prichard | R | 21 | 10 | 0.0329 | 0.4762 | 0.0157 | 63.8278 | 1, 2, 3, 6, 8, 10, 12, 15, 16, 17 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 6 | 04S-02W-24-NW | MOB | Crichton | R | 32 | 10 | 0.0501 | 0.3125 | 0.0157 | 63.8278 | 6, 11, 15, 16, 18, 20, 22, 25, 30, 32 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 7 | 04S-03W-32-NW | MOB | Prichard | R | 41 | 10 | 0.0642 | 0.2439 | 0.0157 | 63.8278 | 3, 9, 15, 27, 28, 29, 33, 34, 35, 41 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 8 | 05S-03W-26-NE | MOB | Prichard | M | 89 | 10 | 0.1394 | 0.1124 | 0.0157 | 63.8278 | 4, 11, 12, 13, 20, 35, 40, 62, 82, 86 | Feb 22 - May 28 | 1650 | 710 | 2360 |
| 9 | 04S-01W-17-NE | MOB | Crichton | R | 26 | 10 | 0.0407 | 0.3846 | 0.0157 | 63.8278 | 1, 2, 4, 5, 8, 9, 13, 15, 20, 21 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 10 | 03S-01W-35-NW | MOB | Halls Mill | R | 131 | 10 | 0.2052 | 0.0763 | 0.0157 | 63.8278 | 13, 19, 31, 36, 40, 52, 80, 111, 118, 126 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 11 | 04S-01W-09-NW | MOB | Crichton | R | 37 | 10 | 0.058 | 0.2703 | 0.0157 | 63.8278 | 3, 8, 14, 17, 19, 20, 23, 25, 26, 32 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 12 | 04S-01W-16-SW | MOB | Crichton | R | 134 | 10 | 0.2099 | 0.0746 | 0.0157 | 63.8278 | 25, 35, 71, 82, 86, 99, 111, 129, 132, 134 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 13 | 05S-02W-15-NW | MOB | Halls Mill | R | 99 | 10 | 0.1551 | 0.101 | 0.0157 | 63.8278 | 1, 6, 17, 22, 34, 37, 41, 61, 64, 67 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 14 | 04S-01W-17-NW | MOB | Crichton | R | 137 | 10 | 0.2146 | 0.073 | 0.0157 | 63.8278 | 6, 19, 58, 74, 93, 98, 104, 115, 120, 136 | Feb 22 - May 28 | 420 | 710 | 1130 |
| 1 | 06S-03W-35-NE | SMB | Theodore | R | 73 | 10 | 0.1476 | 0.137 | 0.0202 | 49.4726 | 16, 18, 44, 49, 52, 53, 60, 61, 66, 71 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 2 | 09S-02W-36-NE | SMB | Grand Bay | M | 145 | 10 | 0.2931 | 0.069 | 0.0202 | 49.4726 | 3, 4, 11, 58, 67, 72, 105, 121, 140, 145 | Feb 22 - May 28 | 1650 | 692 | 2342 |
| 3 | 08S-03W-22-NE | SMB | Grand Bay | R | 124 | 10 | 0.2506 | 0.0806 | 0.0202 | 49.4726 | 4, 22, 61, 65, 78, 83, 103, 119, 120, 122 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 4 | 06S-03W-20-NE | SMB | Theodore | O | 31 | 10 | 0.0627 | 0.3226 | 0.0202 | 49.4726 | 1, 4, 5, 8, 10, 13, 14, 21, 27, 29 | Feb 22 - May 28 | 760 | 692 | 1452 |
| 5 | 07S-03W-33-SW | SMB | Theodore | R | 23 | 10 | 0.0465 | 0.4348 | 0.0202 | 49.4726 | 5, 6, 8, 9, 11, 12, 13, 17, 18, 22 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 6 | 07S-03W-06-SW | SMB | Theodore | R | 115 | 10 | 0.2325 | 0.087 | 0.0202 | 49.4726 | 2, 19, 27, 30, 54, 76, 84, 91, 94, 110 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 7 | 08S-02W-07-NW | SMB | Grand Bay | R | 60 | 10 | 0.1213 | 0.1667 | 0.0202 | 49.4726 | 4, 19, 20, 21, 22, 31, 47, 52, 53, 59 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 8 | 08S-02W-07-SW | SMB | Grand Bay | R | 115 | 10 | 0.2325 | 0.087 | 0.0202 | 49.4726 | 2, 3, 19, 39, 46, 56, 74, 107, 108, 115 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 9 | 06S-03W-33-NW | SMB | Theodore | R | 47 | 10 | 0.095 | 0.2128 | 0.0202 | 49.4726 | 2, 8, 15, 21, 24, 37, 40, 42, 43, 47 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 10 | 08S-03W-07-SE | SMB | Grand Bay | R | 188 | 10 | 0.38 | 0.0532 | 0.0202 | 49.4726 | 2, 41, 51, 61, 86, 94, 96, 118, 176, 179 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 11 | 06S-03W-30-SE | SMB | Theodore | R | 89 | 10 | 0.1799 | 0.1124 | 0.0202 | 49.4726 | 9, 14, 34, 40, 41, 57, 60, 65, 75, 83 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 12 | 07S-02W-35-SW | SMB | Theodore | M | 42 | 10 | 0.0849 | 0.2381 | 0.0202 | 49.4726 | 1, 3, 6, 13, 22, 23, 31, 38, 40, 42 | Feb 22 - May 28 | 1650 | 692 | 2342 |
| 13 | 07S-02W-11-SW | SMB | Theodore | O | 32 | 10 | 0.0647 | 0.3125 | 0.0202 | 49.4726 | 6, 9, 12, 14, 16, 18, 19, 24, 26, 28 | Feb 22 - May 28 | 760 | 692 | 1452 |
| 14 | 08S-02W-11-NW | SMB | Grand Bay | R | 26 | 10 | 0.0526 | 0.3846 | 0.0202 | 49.4726 | 1, 2, 4, 6, 7, 12, 13, 15, 17, 25 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 15 | 06S-03W-36-NE | SMB | Theodore | R | 41 | 10 | 0.0829 | 0.2439 | 0.0202 | 49.4726 | 9, 10, 23, 25, 27, 29, 30, 38, 40, 41 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 16 | 06S-01W-02-NW | SMB | Grand Bay | M | 87 | 10 | 0.1759 | 0.1149 | 0.0202 | 49.4726 | 12, 14, 16, 19, 35, 43, 49, 55, 64, 78 | Feb 22 - May 28 | 1650 | 692 | 2342 |
| 17 | 06S-03W-29-NW | SMB | Theodore | R | 21 | 10 | 0.0424 | 0.4762 | 0.0202 | 49.4726 | 2, 3, 4, 5, 8, 10, 12, 14, 16, 20 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 18 | 06S-01W-30-SW | SMB | Grand Bay | R | 25 | 10 | 0.0505 | 0.4 | 0.0202 | 49.4726 | 2, 3, 4, 11, 13, 18, 19, 21, 23, 25 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 19 | 06S-01W-35-NW | SMB | Grand Bay | R | 173 | 10 | 0.3497 | 0.0578 | 0.0202 | 49.4726 | 12, 42, 51, 52, 78, 100, 109, 114, 118, 171 | Feb 22 - May 28 | 420 | 692 | 1112 |
| 1 | 04S-02E-35-NE | ESH | Foley | R | 192 | 10 | 0.2371 | 0.0521 | 0.0123 | 80.9857 | 58, 66, 84, 117, 118, 131, 151, 161, 162, 189 | Feb 22 - May 28 | 420 | 689.6 | 1109.6 |
| 2 | 07S-04E-31-SE | ESH | Foley | O | 107 | 10 | 0.1321 | 0.0935 | 0.0123 | 80.9857 | 15, 23, 24, 46, 59, 81, 90, 95, 96, 106 | Feb 22 - May 28 | 760 | 689.6 | 1449.6 |
| 3 | 04S-02E-05-NW | ESH | Foley | R | 204 | 10 | 0.2519 | 0.049 | 0.0123 | 80.9857 | 17, 56, 90, 104, 109, 142, 171, 176, 189, 194 | Feb 22 - May 28 | 420 | 689.6 | 1109.6 |
| 4 | 08S-04E-10-NE | ESH | Foley | O | 153 | 10 | 0.1889 | 0.0654 | 0.0123 | 80.9857 | 18, 27, 36, 37, 65, 96, 120, 128, 131, 150 | Feb 22 - May 28 | 760 | 689.6 | 1449.6 |
| 5 | 05S-03E-15-SW | ESH | Daphne | R | 130 | 10 | 0.1605 | 0.0769 | 0.0123 | 80.9857 | 20, 25, 31, 33, 43, 50, 82, 89, 90, 110 | Feb 22 - May 28 | 420 | 689.6 | 1109.6 |
| 6 | 07S-04E-10-SE | ESH | Foley | R | 48 | 10 | 0.0593 | 0.2083 | 0.0123 | 80.9857 | 3, 5, 6, 22, 23, 29, 32, 33, 38, 42 | Feb 22 - May 28 | 420 | 689.6 | 1109.6 |
| 7 | 07S-04E-09-SW | ESH | Foley | R | 152 | 10 | 0.1877 | 0.0658 | 0.0123 | 80.9857 | 21, 29, 49, 73, 80, 97, 104, 110, 111, 124 | Feb 22 - May 28 | 420 | 689.6 | 1109.6 |
| 8 | 07S-04E-25-SW | ESH | Foley | R | 38 | 10 | 0.0469 | 0.2632 | 0.0123 | 80.9857 | 1, 3, 12, 15, 18, 20, 27, 28, 33, 34 | Feb 22 - May 28 | 420 | 689.6 | 1109.6 |
| 9 | 04S-02E-03-NW | ESH | Foley | R | 30 | 10 | 0.037 | 0.3333 | 0.0123 | 80.9857 | 2, 4, 7, 9, 11, 16, 20, 23, 27, 28 | Feb 22 - May 28 | 420 | 689.6 | 1109.6 |
| 10 | 06S-03E-31-NW | ESH | Daphne | R | 102 | 10 | 0.1259 | 0.098 | 0.0123 | 80.9857 | 17, 27, 40, 55, 56, 60, 76, 77, 79, 88 | Feb 22 - May 28 | 420 | 689.6 | 1109.6 |
| 11 | 08S-04E-21-NW | ESH | Foley | R | 95 | 10 | 0.1173 | 0.1053 | 0.0123 | 80.9857 | 2, 4, 8, 11, 30, 33, 39, 43, 55, 60 | Feb 22 - May 28 | 420 | 689.6 | 1109.6 |
| 1 | 09S-05E-30-NW | GBH | Gulf Shores | R | 22 | 10 | 0.1948 | 0.4545 | 0.0885 | 11.296 | 3, 4, 5, 6, 7, 8, 13, 15, 20, 21 | Apr 19 - May 28 | 420 | 692 | 1112 |
| 2 | 09S-03E-30-SW | GBH | Gulf Shores | R | 43 | 10 | 0.3807 | 0.2326 | 0.0885 | 11.296 | 3, 5, 6, 15, 17, 19, 23, 30, 40, 42 | Apr 19 - May 28 | 420 | 692 | 1112 |
| 3 | 09S-03E-33-NW | GBH | Gulf Shores | R | 65 | 10 | 0.5754 | 0.1538 | 0.0885 | 11.296 | 3, 6, 13, 39, 43, 47, 49, 56, 58, 63 | Apr 19 - May 28 | 420 | 692 | 1112 |
| 4 | 09S-05E-24-NW | GBH | Gulf Shores | O | 24 | 10 | 0.2125 | 0.4167 | 0.0885 | 11.296 | 1, 2, 3, 4, 11, 14, 17, 18, 20, 23 | Apr 19 - May 28 | 760 | 692 | 1452 |
| 5 | 09S-05E-06-NE | GBH | Gulf Shores | R | 56 | 10 | 0.4958 | 0.1786 | 0.0885 | 11.296 | 1, 11, 12, 14, 18, 24, 29, 35, 37, 52 | Apr 19 - May 28 | 420 | 692 | 1112 |
| 6 | 09S-05E-09-NE | GBH | Gulf Shores | R | 55 | 10 | 0.4869 | 0.1818 | 0.0885 | 11.296 | 4, 16, 23, 29, 33, 34, 35, 42, 43, 50 | Apr 19 - May 28 | 420 | 692 | 1112 |
| 7 | 09S-04E-20-NE | GBH | Gulf Shores | M | 76 | 10 | 0.6728 | 0.1316 | 0.0885 | 11.296 | 1, 2, 14, 21, 22, 29, 32, 33, 47, 59 | Apr 19 - May 28 | 1650 | 692 | 2342 |
| 8 | 09S-03E-02-SW | GBH | Gulf Shores | M | 38 | 10 | 0.3364 | 0.2632 | 0.0885 | 11.296 | 2, 4, 11, 14, 20, 25, 29, 34, 35, 36 | Apr 19 - May 28 | 1650 | 692 | 2342 |
| 9 | 09S-04E-22-NE | GBH | Gulf Shores | R | 45 | 10 | 0.3984 | 0.2222 | 0.0885 | 11.296 | 3, 8, 11, 23, 25, 26, 29, 38, 42, 45 | Apr 19 - May 28 | 420 | 692 | 1112 |
| 1 | 02S-03E-01-SW | NBW | Bay Minette | R | 19 | 10 | 0.0538 | 0.5263 | 0.0283 | 35.321 | 1, 4, 5, 7, 8, 9, 10, 15, 17, 19 | Feb 22 - May 28 | 420 | 687.2 | 1107.2 |
| 2 | 01S-03E-31-SE | NBW | Bay Minette | R | 41 | 10 | 0.1161 | 0.2439 | 0.0283 | 35.321 | 8, 12, 13, 14, 20, 24, 29, 34, 36, 40 | Feb 22 - May 28 | 420 | 687.2 | 1107.2 |
| 3 | 02S-03E-20-SE | NBW | Bay Minette | R | 152 | 10 | 0.4303 | 0.0658 | 0.0283 | 35.321 | 4, 19, 23, 34, 44, 45, 61, 69, 121, 138 | Feb 22 - May 28 | 420 | 687.2 | 1107.2 |
| 4 | 02S-03E-17-SE | NBW | Bay Minette | M | 111 | 10 | 0.3143 | 0.0901 | 0.0283 | 35.321 | 7, 11, 13, 14, 17, 55, 61, 76, 79, 96 | Feb 22 - May 28 | 1650 | 687.2 | 2337.2 |

… (43 more rows and more columns in the original file)

**Sheet: Reinspection**

| Grids to be inspected a second time |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| INTERNAL. Do not send to the contractor's first-visit crews. Drawn at random within each division from the main sample. Every pole in the grid is done again by a different inspector. |   |   |   |   |   |   |   |   |
| No. | Grid | Div | Service center | Access | Poles | Set-up | Pole cost | Crew-days |
| 1 | 04S-01W-36-NW | MOB | Crichton | R | 10 | 420 | 710 | 0.75 |
| 2 | 03S-02W-13-NW | MOB | Halls Mill | R | 10 | 420 | 710 | 0.75 |
| 3 | 05S-03W-24-SW | MOB | Prichard | R | 10 | 420 | 710 | 0.75 |
| 4 | 06S-01W-20-SW | SMB | Grand Bay | O | 10 | 760 | 692 | 0.75 |
| 5 | 08S-03W-32-SW | SMB | Grand Bay | O | 10 | 760 | 692 | 0.75 |
| 6 | 07S-03W-05-NE | SMB | Theodore | O | 10 | 760 | 692 | 0.75 |
| 7 | 05S-03E-08-SW | ESH | Daphne | R | 10 | 420 | 689.6 | 0.75 |
| 8 | 06S-02E-03-NE | ESH | Daphne | R | 10 | 420 | 689.6 | 0.75 |
| 9 | 09S-04E-11-NW | GBH | Gulf Shores | R | 10 | 420 | 692 | 0.75 |
| 10 | 09S-05E-03-NE | GBH | Gulf Shores | R | 14 | 420 | 968.8 | 0.9167 |
| 11 | 02S-03E-23-SE | NBW | Bay Minette | O | 10 | 760 | 687.2 | 0.75 |
| 12 | 01N-03E-08-SW | NBW | Stockton | R | 10 | 420 | 687.2 | 0.75 |
| 13 | 06N-02E-30-SW | WCK | Chatom | R | 10 | 420 | 687.2 | 0.75 |
| 14 | 07N-01E-35-NW | WCK | Chatom | R | 10 | 420 | 687.2 | 0.75 |
| 15 | 05N-02W-05-NE | WCK | Grove Hill | R | 10 | 420 | 687.2 | 0.75 |
| Total |   |   |   |   | 154 | 7660 | 10682 | 11.4167 |
| Share of main-sample poles |   |   |   |   | 0.0613 |   |   |   |
| Share if the whole held sum is released |   |   |   |   | 0.0549 |   |   |   |
| Minimum, Stipulation paragraph 7 |   |   |   |   | 0.05 |   |   |   |

**Sheet: Draw**

| How the grids were drawn |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One pass, seed 5418 (the docket number), NumPy PCG64 generator. Frozen: nothing on this tab or the purple tabs recalculates the selection. |   |   |   |   |   |   |   |   |   |   |   |   |
| Division | Units listed | Total size | Certain grids | Size left after certain grids | Draws (main + reserve) | Interval | Random start | Main, not certain | Pole chance, main sample | One pole stands for | Reserve grids released (enter) | Pole chance after release |
| MOB | 772 | 45956 | 0 | 45956 | 72 | 638.278 | 82.8273 | 58 | 0.0126 | 79.2345 | 0 | 0.0126 |
| SMB | 592 | 30673 | 0 | 30673 | 62 | 494.726 | 91.3781 | 43 | 0.014 | 71.3326 | 0 | 0.014 |
| ESH | 673 | 34014 | 0 | 34014 | 42 | 809.857 | 26.0076 | 31 | 0.0091 | 109.723 | 0 | 0.0091 |
| GBH | 95 | 4370 | 9 | 2824 | 25 | 112.96 | 60.9552 | 16 | 0.0567 | 17.65 | 0 | 0.0567 |
| NBW | 554 | 21899 | 0 | 21899 | 62 | 353.21 | 186.904 | 41 | 0.0187 | 53.4122 | 0 | 0.0187 |
| WCK | 800 | 29254 | 0 | 29254 | 80 | 365.675 | 139.834 | 54 | 0.0185 | 54.1741 | 0 | 0.0185 |
| 1. Within a division the units are every grid with at least one Company wood pole, plus one unit for the division's list of poles with no coordinates (UNLOCATED-xxx), so those 214 poles have the same kind of chance as the rest. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Size = wood poles in the unit, or 10 if it has fewer. Units are listed road first, then off-road, then marsh, and within access by share of poles set before 1985. The Frame tab is in that order. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. A grid bigger than the interval is certain to be in. Only Gulf Beaches has any (nine). They leave the list before the interval is worked out, and take poles at the division's overall rate, with a floor of ten. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. The first point is the random start; each later point is one interval on. A unit is drawn when a point falls in its stretch of running size. The Frame tab repeats this by formula and checks it against the stored result. |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. The drawn units in each division were put in random order. The first ones are the main sample; the rest are the reserve, in release order. So main and reserve are both probability samples of the same list. |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. In each drawn grid, ten line numbers were drawn at random from 1 to the number of wood poles, all of them if there are ten or fewer. Line 1 is the lowest tag in the GIS export. |   |   |   |   |   |   |   |   |   |   |   |   |
| 7. Chance for a pole = grid's chance x share of the grid's poles taken. The grid's size cancels, so every pole outside the nine certain grids has the same chance in its division (column J). Certain-grid chances are on the Main sample tab. |   |   |   |   |   |   |   |   |   |   |   |   |
| 8. Draft draws were run, with the same seed, while the sample sizes were being settled. The one here is the single run made once they were fixed. Nothing was dropped, swapped or re-drawn afterwards. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Frame**

| Frame and selection check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| grid\_frame\_20261130.csv, 3,480 grids with Company wood poles, plus six unlocated lists. 128 grids with no Company wood poles are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Unit | Div | Service center | Access | Wood poles | Set before 1985 | Share | Retreated | Size | Certain | Running size | Grid chance, main + reserve | Points inside | Drawn as | Random order |
| 1 | 04S-01W-15-SW | MOB | Crichton | R | 10 | 0 | 0 |   | 10 |   | 10 | 0.0157 | 0 |   |   |
| 2 | 04S-03W-07-SW | MOB | Prichard | R | 4 | 0 | 0 |   | 10 |   | 20 | 0.0157 | 0 |   |   |
| 3 | 05S-01W-05-NW | MOB | Crichton | R | 11 | 0 | 0 |   | 11 |   | 31 | 0.0172 | 0 |   |   |
| 4 | 05S-01W-20-SE | MOB | Crichton | R | 6 | 0 | 0 |   | 10 |   | 41 | 0.0157 | 0 |   |   |
| 5 | 05S-02W-22-SE | MOB | Halls Mill | R | 12 | 0 | 0 |   | 12 |   | 53 | 0.0188 | 0 |   |   |
| 6 | 05S-03W-07-NE | MOB | Prichard | R | 13 | 0 | 0 |   | 13 |   | 66 | 0.0204 | 0 |   |   |
| 7 | 05S-03W-23-SW | MOB | Prichard | R | 171 | 3 | 0.0175 |   | 171 |   | 237 | 0.2679 | 1 | MAIN | 46 |
| 8 | 04S-02W-29-NE | MOB | Crichton | R | 43 | 1 | 0.0233 |   | 43 |   | 280 | 0.0674 | 0 |   |   |
| 9 | 05S-02W-01-SW | MOB | Halls Mill | R | 86 | 2 | 0.0233 |   | 86 |   | 366 | 0.1347 | 0 |   |   |
| 10 | 03S-02W-24-NE | MOB | Halls Mill | R | 39 | 1 | 0.0256 |   | 39 |   | 405 | 0.0611 | 0 |   |   |
| 11 | 05S-01W-07-SW | MOB | Crichton | R | 73 | 2 | 0.0274 |   | 73 |   | 478 | 0.1144 | 0 |   |   |
| 12 | 05S-01W-34-SE | MOB | Crichton | R | 35 | 1 | 0.0286 |   | 35 |   | 513 | 0.0548 | 0 |   |   |
| 13 | 04S-01W-35-SW | MOB | Crichton | R | 66 | 2 | 0.0303 |   | 66 |   | 579 | 0.1034 | 0 |   |   |
| 14 | 04S-03W-35-NW | MOB | Prichard | R | 28 | 1 | 0.0357 |   | 28 |   | 607 | 0.0439 | 0 |   |   |
| 15 | 04S-02W-13-SE | MOB | Crichton | R | 25 | 1 | 0.04 |   | 25 |   | 632 | 0.0392 | 0 |   |   |
| 16 | 05S-01W-02-NE | MOB | Crichton | R | 44 | 2 | 0.0455 |   | 44 |   | 676 | 0.0689 | 0 |   |   |
| 17 | 05S-02W-05-NW | MOB | Halls Mill | R | 22 | 1 | 0.0455 |   | 22 |   | 698 | 0.0345 | 0 |   |   |
| 18 | 05S-02W-07-NE | MOB | Halls Mill | R | 65 | 3 | 0.0462 |   | 65 |   | 763 | 0.1018 | 1 | MAIN | 49 |
| 19 | 05S-02W-03-SE | MOB | Halls Mill | R | 124 | 6 | 0.0484 |   | 124 |   | 887 | 0.1943 | 0 |   |   |
| 20 | 05S-01W-03-NE | MOB | Crichton | R | 157 | 8 | 0.051 |   | 157 |   | 1044 | 0.246 | 0 |   |   |
| 21 | 04S-01W-09-SE | MOB | Crichton | R | 18 | 1 | 0.0556 |   | 18 |   | 1062 | 0.0282 | 0 |   |   |
| 22 | 04S-03W-30-SE | MOB | Prichard | R | 185 | 11 | 0.0595 |   | 185 |   | 1247 | 0.2898 | 0 |   |   |
| 23 | 03S-01W-05-SE | MOB | Halls Mill | R | 49 | 3 | 0.0612 |   | 49 |   | 1296 | 0.0768 | 0 |   |   |
| 24 | 03S-02W-06-SW | MOB | Halls Mill | R | 16 | 1 | 0.0625 |   | 16 |   | 1312 | 0.0251 | 0 |   |   |
| 25 | 04S-02W-32-NW | MOB | Crichton | R | 48 | 3 | 0.0625 |   | 48 |   | 1360 | 0.0752 | 1 | MAIN | 18 |
| 26 | 05S-03W-26-SE | MOB | Prichard | R | 16 | 1 | 0.0625 |   | 16 |   | 1376 | 0.0251 | 0 |   |   |
| 27 | 04S-03W-12-NE | MOB | Prichard | R | 136 | 9 | 0.0662 |   | 136 |   | 1512 | 0.2131 | 0 |   |   |
| 28 | 04S-03W-22-SE | MOB | Prichard | R | 30 | 2 | 0.0667 |   | 30 |   | 1542 | 0.047 | 0 |   |   |
| 29 | 05S-01W-07-SE | MOB | Crichton | R | 56 | 4 | 0.0714 |   | 56 |   | 1598 | 0.0877 | 0 |   |   |
| 30 | 05S-01W-26-SW | MOB | Crichton | R | 126 | 10 | 0.0794 |   | 126 |   | 1724 | 0.1974 | 0 |   |   |
| 31 | 04S-02W-12-NE | MOB | Crichton | R | 25 | 2 | 0.08 |   | 25 |   | 1749 | 0.0392 | 0 |   |   |
| 32 | 04S-01W-34-SE | MOB | Crichton | R | 170 | 14 | 0.0824 |   | 170 |   | 1919 | 0.2663 | 0 |   |   |
| 33 | 04S-02W-33-NE | MOB | Crichton | R | 85 | 7 | 0.0824 |   | 85 |   | 2004 | 0.1332 | 1 | MAIN | 37 |
| 34 | 05S-02W-19-SW | MOB | Halls Mill | R | 12 | 1 | 0.0833 |   | 12 |   | 2016 | 0.0188 | 0 |   |   |
| 35 | 05S-03W-20-NW | MOB | Prichard | R | 91 | 8 | 0.0879 |   | 91 |   | 2107 | 0.1426 | 0 |   |   |
| 36 | 03S-01W-04-NW | MOB | Halls Mill | R | 45 | 4 | 0.0889 |   | 45 |   | 2152 | 0.0705 | 0 |   |   |
| 37 | 03S-02W-32-NE | MOB | Halls Mill | R | 55 | 5 | 0.0909 |   | 55 |   | 2207 | 0.0862 | 0 |   |   |
| 38 | 05S-03W-05-SW | MOB | Prichard | R | 11 | 1 | 0.0909 |   | 11 |   | 2218 | 0.0172 | 0 |   |   |
| 39 | 05S-02W-18-SE | MOB | Halls Mill | R | 54 | 5 | 0.0926 |   | 54 |   | 2272 | 0.0846 | 0 |   |   |
| 40 | 04S-01W-11-SE | MOB | Crichton | R | 32 | 3 | 0.0938 |   | 32 |   | 2304 | 0.0501 | 0 |   |   |
| 41 | 05S-02W-13-SW | MOB | Halls Mill | R | 32 | 3 | 0.0938 |   | 32 |   | 2336 | 0.0501 | 0 |   |   |
| 42 | 05S-01W-30-NE | MOB | Crichton | R | 21 | 2 | 0.0952 |   | 21 |   | 2357 | 0.0329 | 0 |   |   |
| 43 | 05S-03W-29-NW | MOB | Prichard | R | 21 | 2 | 0.0952 |   | 21 |   | 2378 | 0.0329 | 0 |   |   |
| 44 | 04S-02W-27-NW | MOB | Crichton | R | 177 | 17 | 0.096 |   | 177 |   | 2555 | 0.2773 | 0 |   |   |
| 45 | 04S-01W-08-NW | MOB | Crichton | R | 52 | 5 | 0.0962 |   | 52 |   | 2607 | 0.0815 | 0 |   |   |
| 46 | 04S-01W-21-SW | MOB | Crichton | R | 31 | 3 | 0.0968 |   | 31 |   | 2638 | 0.0486 | 1 | MAIN | 47 |
| 47 | 03S-01W-21-SW | MOB | Halls Mill | R | 30 | 3 | 0.1 |   | 30 |   | 2668 | 0.047 | 0 |   |   |
| 48 | 04S-01W-27-SE | MOB | Crichton | R | 40 | 4 | 0.1 |   | 40 |   | 2708 | 0.0627 | 0 |   |   |
| 49 | 05S-02W-20-SE | MOB | Halls Mill | R | 20 | 2 | 0.1 |   | 20 |   | 2728 | 0.0313 | 0 |   |   |
| 50 | 04S-03W-13-NW | MOB | Prichard | R | 99 | 10 | 0.101 |   | 99 |   | 2827 | 0.1551 | 0 |   |   |
| 51 | 04S-01W-12-NE | MOB | Crichton | R | 39 | 4 | 0.1026 |   | 39 |   | 2866 | 0.0611 | 0 |   |   |
| 52 | 03S-02W-18-NW | MOB | Halls Mill | R | 58 | 6 | 0.1034 |   | 58 |   | 2924 | 0.0909 | 0 |   |   |
| 53 | 04S-02W-35-NW | MOB | Crichton | R | 19 | 2 | 0.1053 |   | 19 |   | 2943 | 0.0298 | 0 |   |   |
| 54 | 03S-01W-07-SE | MOB | Halls Mill | R | 55 | 6 | 0.1091 |   | 55 |   | 2998 | 0.0862 | 0 |   |   |
| 55 | 05S-01W-04-NE | MOB | Crichton | R | 18 | 2 | 0.1111 |   | 18 |   | 3016 | 0.0282 | 0 |   |   |
| 56 | 05S-01W-32-SW | MOB | Crichton | R | 195 | 22 | 0.1128 |   | 195 |   | 3211 | 0.3055 | 0 |   |   |
| 57 | 03S-02W-12-NE | MOB | Halls Mill | R | 44 | 5 | 0.1136 |   | 44 |   | 3255 | 0.0689 | 0 |   |   |

… (3,429 more rows and more columns in the original file)

**Sheet: Evidence**

| Where the planning rates and the clustering figure come from |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 1. Routine inspection cycle 2016-2025 (sound and bore at groundline, no digging) |   |   |   |   |   |   |   |
| Division | Poles inspected | Rejects | Reject rate |   |   |   |   |
| Mobile Metro (MOB) | 44166 | 2001 | 0.0453 |   |   |   |   |
| South Mobile (SMB) | 29513 | 1811 | 0.0614 |   |   |   |   |
| Eastern Shore (ESH) | 32695 | 907 | 0.0277 |   |   |   |   |
| Gulf Beaches (GBH) | 4050 | 170 | 0.042 |   |   |   |   |
| North Baldwin (NBW) | 20928 | 1328 | 0.0635 |   |   |   |   |
| Jackson (WCK) | 27777 | 2373 | 0.0854 |   |   |   |   |
| All divisions | 159129 | 8590 | 0.054 |   |   |   |   |
| 2. 2025 pilot: both methods on the same poles |   |   |   |   |   |   |   |
| Division | Poles visited | Sound-and-bore rejects, visited | Poles dug | Sound-and-bore rejects, dug | Below-grade rejects, dug | Below-grade reject rate | Both tests reject |
| Mobile Metro (MOB) | 240 | 9 | 210 | 7 | 19 | 0.0905 | 5 |
| Eastern Shore (ESH) | 240 | 8 | 229 | 8 | 11 | 0.048 | 8 |
| Jackson (WCK) | 240 | 21 | 231 | 20 | 41 | 0.1775 | 19 |
| All three | 720 | 38 | 670 | 35 | 71 | 0.106 | 32 |
| Sound-and-bore rate, poles visited | 0.0528 | The same figure the routine cycle gives. It is where "5 percent" comes from. |   |   |   |   |   |
| Share of true rejects sound and bore catches | 0.4507 | On the dug poles. It misses the rest. |   |   |   |   |   |
| Below-grade rejects per sound-and-bore reject | 2.0286 | Used to convert cycle rates to below-grade rates where there was no pilot. |   |   |   |   |   |
| Sound-and-bore passes that were in fact rejects | 0.0614 |   |   |   |   |   |   |
| 3. Planning reject rate by division |   |   |   |   |   |   |   |
| Division | Pilot rate | Cycle rate | Cycle x ratio | Planning rate | Basis |   |   |
| Mobile Metro (MOB) | 0.0905 | 0.0453 | 0.0919 | 0.09 | Pilot, dug poles |   |   |
| South Mobile (SMB) | no pilot | 0.0614 | 0.1245 | 0.124 | Cycle rate x ratio. No digging has been done in this division. |   |   |
| Eastern Shore (ESH) | 0.048 | 0.0277 | 0.0563 | 0.048 | Pilot, dug poles |   |   |
| Gulf Beaches (GBH) | no pilot | 0.042 | 0.0851 | 0.085 | Cycle rate x ratio. No digging has been done in this division. |   |   |
| North Baldwin (NBW) | no pilot | 0.0635 | 0.1287 | 0.129 | Cycle rate x ratio. No digging has been done in this division. |   |   |
| Jackson (WCK) | 0.1775 | 0.0854 | 0.1733 | 0.177 | Pilot, dug poles |   |   |
| 4. How alike poles in one grid are (intraclass correlation) |   |   |   |   |   |   |   |
| Analysis of variance on dug poles | MOB | ESH | WCK | Within divisions, pooled | Pilot memo method (one sample) |   |   |
| Grids | 40 | 40 | 40 | 120 | 120 |   |   |
| Poles dug, n | 210 | 229 | 231 | 670 | 670 |   |   |
| Rejects, y | 19 | 11 | 41 | 71 | 71 |   |   |
| Sum of y squared / n, by grid | 5.4333 | 2.9167 | 14.9167 | 23.2667 | 23.2667 |   |   |
| Sum of n squared, by grid | 1126 | 1323 | 1343 | 3792 | 3792 |   |   |
| Between-grid sum of squares | 3.7143 | 2.3883 | 7.6396 | 13.7422 | 15.7428 |   |   |
| Within-grid sum of squares | 13.5667 | 8.0833 | 26.0833 | 47.7333 | 47.7333 |   |   |
| Between-grid mean square | 0.0952 | 0.0612 | 0.1959 | 0.1175 | 0.1323 |   |   |
| Within-grid mean square | 0.0798 | 0.0428 | 0.1366 | 0.0868 | 0.0868 |   |   |
| Average poles dug per grid, adjusted | 5.2471 | 5.7237 | 5.774 | 5.5816 | 5.5827 |   |   |
| Intraclass correlation | 0.0355 | 0.0702 | 0.07 | 0.0595 | 0.0859 |   |   |
| Design effect at that average | 1.151 | 1.3314 | 1.3341 | 1.2728 | 1.3934 |   |   |
| The pilot memo's design effect of 1.4 treats all 120 grids as one sample, so it counts the differences between divisions as clustering. This survey draws and reports each division separately, so the within-division figure (column E) is the right one. It rounds to 0.06. Resampling the pilot grids … |   |   |   |   |   |   |   |
| A design effect belongs to the number of poles taken per grid. At 30 poles a grid even the within-division figure gives 1 + 29 x 0.06 = 2.7, not 1.4. |   |   |   |   |   |   |   |

… (3 more sheets in the original file: Pilot grids, Requests tested, Risk)

## 3\_Crew\_Instructions.docx

[Open the file](output/3_Crew_Instructions.docx) · Word document, 40 KB

Your list gives the grids to visit and the poles to inspect in each, usually ten. These results go to the Public Service Commission. They only hold up if every crew does every pole the same way.

##### Three rules that never bend

1.  **Inspect the poles on your list and no others.** Never swap in another pole or another grid, even if the next pole is easier. If you cannot do a listed pole, report it with a reason code.

2.  **Dig every listed pole, whether it sounds good or bad.** More than half the bad poles in the 2025 pilot passed sound and bore.

3.  **Leave no sign of your result.** No paint, tags or marks on the pole, and no talk with other crews about it. Some poles will be inspected again by someone else. You will not be told which.

##### Before you go

- Call in 811 locates at least a week ahead, for every listed pole in the grid, and check they are cleared before you roll. In the pilot, waiting on locates cost more time than digging.

- Check that your list has a tag and location for every pole. If any are blank, call GIS before you go.

##### At each pole, in this order

1\. **Find it by tag.** Match the tag to your list. If the pole is a telephone or city pole, or is not wood, record code 6 and go on to the next listed pole.

2\. **Sound and bore at the groundline.** Record PASS or REJECT on the form **before you dig**. Do not change it later.

3\. **Dig to at least 18 inches** below the groundline, all the way around. Scrape off the decay.

4\. **Bore below grade and measure the shell.** Record the pole's original size from the brand or tag, the circumference after scraping, the depth of any outside decay, and the shell thickness at each bore.

5\. **Take extra care near the line.** The reject line is 67 percent of original strength. If the form works out between 60 and 75 percent, take two more bores at new spots around the pole and record them all. In the pilot this is where inspectors disagreed.

6\. **Record what is on the pole:** steel truss (yes or no), riser, pavement, standing water. A trussed pole is inspected like any other. Measure the wood and ignore the truss.

7\. **Plug the bores, backfill and tamp.** Take one photo of the tag and one of the open hole. Send the form the same day.

##### If you cannot dig

| **What you find**                     | **What to do**                                                                                                                 |
|---------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Pavement, concrete collar or sidewalk | Use the angled resistance drill below grade. Record the remaining shell and mark the form DRILLED. Do not break pavement.      |
| Riser or conduit at the groundline    | Dig from the clear side if you can do it safely. If not, use the drill.                                                        |
| Standing water                        | Go on to the next listed pole. Come back on another day at least once.                                                         |
| Gate, dog or locked access            | Try to reach the owner. Come back on another day at least once.                                                                |
| Owner asks you to leave               | Leave politely and call the service center the same day. They will send someone with you. In the pilot this worked every time. |
| Pole is gone or has been replaced     | Do not inspect the new pole. Record code 5.                                                                                    |

Sound and bore alone does not finish a pole. Without a below-grade measurement, the pole counts as not inspected and needs a code.

##### Codes for a pole not inspected

| **1** Standing water   | **2** Pavement or concrete, drill failed | **3** Riser or conduit, drill failed | **4** Owner refused or no access |
|------------------------|------------------------------------------|--------------------------------------|----------------------------------|
| **5** Gone or replaced | **6** Not a Company wood pole            | **7** Cannot be found                | **8** Unsafe to work on          |

Add a line saying what you saw and the dates you tried. Never leave a pole blank, and never write down a pole as sound because you could not test it.

##### If a pole is dangerous

Stop and keep people clear. Call dispatch at once, then your foreman. Record your measurements if it is safe to take them. Tell dispatch it is a survey pole. The survey never delays making a pole safe.

##### When you can work

| **Dates (2027)**    | **What**                                                                                                                        |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Monday, February 22 | Earliest first day. Wait for the written go-ahead.                                                                              |
| Friday, March 26    | Good Friday. No work.                                                                                                           |
| Monday, April 19    | First day for Gulf Beaches (GBH) grids, all of them. Lane closures are not allowed in Gulf Shores and Orange Beach before then. |
| Friday, May 7       | Target to finish the first list. More grids may be released after that.                                                         |
| Friday, May 28      | Last day of field work.                                                                                                         |

Finish a grid before you leave it. Work the grids in any order that saves driving, but do not put off the marsh and off-road grids to the end.

##### Second visits

If you are sent to inspect a grid again, do the whole job fresh: sound and bore, dig, bore, measure. Do not ask what was found the first time. If you did the first inspection at that grid, say so and hand it to another inspector.

##### Who to call

| Missing tag, wrong location, pole not found | GIS Services, Chidi White, x4418                             |
|---------------------------------------------|--------------------------------------------------------------|
| Dangerous pole                              | Dispatch: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_       |
| Owner or access trouble                     | Service center: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Any question about these rules              | Survey lead: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_    |

## 4\_Reply\_to\_Steven\_Thomas.docx

[Open the file](output/4_Reply_to_Steven_Thomas.docx) · Word document, 38 KB

**To:** Steven Thomas, Vice President, Power Delivery

**From:** Lori Powell

**Cc:** Charles Carr; Ann Shaw

**Date:** December 18, 2026

**Subject:** 2027 pole survey: the plan, the cost and your questions

Steven,

We can do the survey for **\$372,514**. Please keep the other **\$37,486** until mid-May rather than hand it back now, and sign the contractor before Delta's prices expire on March 31.

**What we are doing.** Five crews will visit 252 map grids in all six divisions and dig about ten poles in each, 2,514 in all. Poles in pavement get drilled below grade. A different inspector repeats 154 of them, as the stipulation requires. First-round work should finish by about May 7. Crews leave for storm duty on June 1.

**Why hold the rest.** The stipulation sets seven margins of error we must meet: one for the system and one for each division. The first round is sized to meet all seven on our best figures, with almost nothing to spare. If any margin is missed, the held money pays for up to 29 more grids in May, where they are needed. I put the chance of meeting all seven by May 28 at about 7 in 10. Spending the full \$410,000 at the start would give about 1 in 3, because it spreads the money over divisions that did not need it. What is left in May goes back to Finance. If we still miss, the stipulation holds up rider charges until more poles are done.

**One choice for you.** Another \$20,000 of standby authority would raise the 7 in 10 to about 8 in 10.

##### Where we come out on each request

| **Request**                                       | **Answer**           | **Why**                                                                                                                                                                                                                                                                                                                                                                                                       |
|---------------------------------------------------|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Use Delta's plan at \$198,420                     | No                   | Thirty poles at one stop tell us far less than 30 scattered poles. Its real margins would be about 2.3 points for the system against a limit of 1.5, and five of six divisions would miss theirs. It also skips the marsh, swaps in easier poles and has no repeat inspections. The stipulation rules out all three. We do use Delta's unit rates.                                                            |
| Use 5 percent as the reject rate                  | No                   | Five percent is what sound and bore finds. When we dug the same poles in 2025, 10.6 percent failed. A survey sized on 5 percent would miss the system limit and four division limits.                                                                                                                                                                                                                         |
| Sound and bore all, dig only failures             | No                   | In the pilot that would have found 32 of 71 bad poles and reported 4.8 percent. It would save about \$115,000 and give the wrong answer. The stipulation also requires digging. Digging a share of the passes too would be valid, but costs more for the same margin.                                                                                                                                         |
| Charles: did retreatment cut rejects by 3 points? | Not from this survey | The oldest grids were retreated first, so the comparison would mostly measure age. In the pilot, retreated grids looked worse: 21 percent against 14 in Jackson. Size is a problem too. A 3-point test needs about 531 grids in those three divisions, and we have 153. That is about \$480,000 more. All the Beaches and Eastern Shore grids come to 56, and those divisions need them for their own limits. |

For Charles, we will keep the retreatment year on every record and give him the results by age group, as description only. A fair test would compare grids just either side of the age cut-off where the 2019 money ran out. Better still, pick the next round of grids by lot.

**Next.** Ann files the plan by January 29 and Staff comments by February 19. Delta needs a revised scope: our grid list, no substitutions, five crews, drilling, repeat inspections, and a not-to-exceed price.

Lori

## 5\_Contractor\_Load\_File.xlsx

[Open the file](output/5_Contractor_Load_File.xlsx) · Excel workbook, 102 KB

**Sheet: Read me**

- 2027 Wood Pole Condition Survey: contractor load file
- Tensaw Power Company
- Grids: the grids to visit, one row each. Pole lines: the poles to inspect, one row each. Tags and coordinates come from Tensaw GIS Services (C. White, x4418) and go in the two yellow columns before crews go out.
- Line no. is the pole's place in the grid's Company wood pole list, sorted by tag, as of November 30, 2026.
- Inspect the listed poles and no others. Do not swap in another pole or another grid for any reason. A pole that cannot be inspected is reported with a reason code.
- Gulf Beaches (GBH) grids: no work before Monday, April 19, 2027. No work on Good Friday, March 26. All work ends Friday, May 28.
- More grids may be released in May, and some grids will be visited a second time by a different inspector. Those lists come separately.
- Access: R road or right-of-way. O off-road, tracked rig. M marsh, boat or mats.

**Sheet: Grids**

| Grids to visit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Seq | Grid | Division | Service center | Access | Wood poles in grid | Poles to inspect | Field window |
| 1 | 04S-01W-29-NE | Mobile Metro (MOB) | Crichton | O | 39 | 10 | Feb 22 - May 28 |
| 2 | 04S-01W-08-NE | Mobile Metro (MOB) | Crichton | R | 30 | 10 | Feb 22 - May 28 |
| 3 | 04S-01W-12-NW | Mobile Metro (MOB) | Crichton | R | 211 | 10 | Feb 22 - May 28 |
| 4 | 04S-01W-12-SE | Mobile Metro (MOB) | Crichton | R | 177 | 10 | Feb 22 - May 28 |
| 5 | 04S-01W-18-NW | Mobile Metro (MOB) | Crichton | R | 20 | 10 | Feb 22 - May 28 |
| 6 | 04S-01W-21-SW | Mobile Metro (MOB) | Crichton | R | 31 | 10 | Feb 22 - May 28 |
| 7 | 04S-01W-30-SE | Mobile Metro (MOB) | Crichton | R | 28 | 10 | Feb 22 - May 28 |
| 8 | 04S-01W-35-SE | Mobile Metro (MOB) | Crichton | R | 38 | 10 | Feb 22 - May 28 |
| 9 | 04S-01W-36-NW | Mobile Metro (MOB) | Crichton | R | 96 | 10 | Feb 22 - May 28 |
| 10 | 04S-02W-04-SW | Mobile Metro (MOB) | Crichton | R | 175 | 10 | Feb 22 - May 28 |
| 11 | 04S-02W-17-NW | Mobile Metro (MOB) | Crichton | R | 122 | 10 | Feb 22 - May 28 |
| 12 | 04S-02W-29-NW | Mobile Metro (MOB) | Crichton | R | 49 | 10 | Feb 22 - May 28 |
| 13 | 04S-02W-31-SE | Mobile Metro (MOB) | Crichton | R | 45 | 10 | Feb 22 - May 28 |
| 14 | 04S-02W-31-SW | Mobile Metro (MOB) | Crichton | R | 150 | 10 | Feb 22 - May 28 |
| 15 | 04S-02W-32-NW | Mobile Metro (MOB) | Crichton | R | 48 | 10 | Feb 22 - May 28 |
| 16 | 04S-02W-33-NE | Mobile Metro (MOB) | Crichton | R | 85 | 10 | Feb 22 - May 28 |
| 17 | 04S-02W-33-SE | Mobile Metro (MOB) | Crichton | R | 20 | 10 | Feb 22 - May 28 |
| 18 | 05S-01W-07-NE | Mobile Metro (MOB) | Crichton | R | 105 | 10 | Feb 22 - May 28 |
| 19 | 05S-01W-07-NW | Mobile Metro (MOB) | Crichton | R | 74 | 10 | Feb 22 - May 28 |
| 20 | 05S-01W-08-SW | Mobile Metro (MOB) | Crichton | R | 87 | 10 | Feb 22 - May 28 |
| 21 | 05S-01W-12-NW | Mobile Metro (MOB) | Crichton | R | 222 | 10 | Feb 22 - May 28 |
| 22 | 05S-01W-14-SE | Mobile Metro (MOB) | Crichton | R | 54 | 10 | Feb 22 - May 28 |
| 23 | 05S-01W-22-NE | Mobile Metro (MOB) | Crichton | R | 157 | 10 | Feb 22 - May 28 |
| 24 | 05S-01W-23-SE | Mobile Metro (MOB) | Crichton | R | 147 | 10 | Feb 22 - May 28 |
| 25 | 05S-01W-30-SW | Mobile Metro (MOB) | Crichton | R | 34 | 10 | Feb 22 - May 28 |
| 26 | 05S-01W-35-SW | Mobile Metro (MOB) | Crichton | R | 68 | 10 | Feb 22 - May 28 |
| 27 | 05S-01W-36-NE | Mobile Metro (MOB) | Crichton | R | 52 | 10 | Feb 22 - May 28 |
| 28 | 03S-01W-01-SW | Mobile Metro (MOB) | Halls Mill | M | 43 | 10 | Feb 22 - May 28 |
| 29 | 03S-02W-24-NW | Mobile Metro (MOB) | Halls Mill | O | 53 | 10 | Feb 22 - May 28 |
| 30 | 03S-02W-33-NE | Mobile Metro (MOB) | Halls Mill | O | 51 | 10 | Feb 22 - May 28 |
| 31 | 03S-01W-02-NW | Mobile Metro (MOB) | Halls Mill | R | 81 | 10 | Feb 22 - May 28 |
| 32 | 03S-01W-03-SW | Mobile Metro (MOB) | Halls Mill | R | 75 | 10 | Feb 22 - May 28 |
| 33 | 03S-01W-17-NE | Mobile Metro (MOB) | Halls Mill | R | 80 | 10 | Feb 22 - May 28 |
| 34 | 03S-01W-25-NW | Mobile Metro (MOB) | Halls Mill | R | 58 | 10 | Feb 22 - May 28 |
| 35 | 03S-01W-34-NW | Mobile Metro (MOB) | Halls Mill | R | 88 | 10 | Feb 22 - May 28 |
| 36 | 03S-01W-34-SE | Mobile Metro (MOB) | Halls Mill | R | 117 | 10 | Feb 22 - May 28 |
| 37 | 03S-02W-09-NE | Mobile Metro (MOB) | Halls Mill | R | 52 | 10 | Feb 22 - May 28 |
| 38 | 03S-02W-10-SW | Mobile Metro (MOB) | Halls Mill | R | 154 | 10 | Feb 22 - May 28 |
| 39 | 03S-02W-13-NW | Mobile Metro (MOB) | Halls Mill | R | 61 | 10 | Feb 22 - May 28 |
| 40 | 03S-02W-15-SE | Mobile Metro (MOB) | Halls Mill | R | 196 | 10 | Feb 22 - May 28 |
| 41 | 03S-02W-28-SW | Mobile Metro (MOB) | Halls Mill | R | 107 | 10 | Feb 22 - May 28 |
| 42 | 03S-02W-33-SW | Mobile Metro (MOB) | Halls Mill | R | 40 | 10 | Feb 22 - May 28 |
| 43 | 05S-02W-07-NE | Mobile Metro (MOB) | Halls Mill | R | 65 | 10 | Feb 22 - May 28 |
| 44 | 05S-02W-07-SW | Mobile Metro (MOB) | Halls Mill | R | 68 | 10 | Feb 22 - May 28 |
| 45 | 05S-02W-09-NW | Mobile Metro (MOB) | Halls Mill | R | 116 | 10 | Feb 22 - May 28 |
| 46 | 05S-02W-20-NW | Mobile Metro (MOB) | Halls Mill | R | 158 | 10 | Feb 22 - May 28 |
| 47 | 04S-03W-02-SW | Mobile Metro (MOB) | Prichard | R | 137 | 10 | Feb 22 - May 28 |
| 48 | 04S-03W-05-NE | Mobile Metro (MOB) | Prichard | R | 119 | 10 | Feb 22 - May 28 |
| 49 | 04S-03W-19-SW | Mobile Metro (MOB) | Prichard | R | 225 | 10 | Feb 22 - May 28 |
| 50 | 04S-03W-23-SE | Mobile Metro (MOB) | Prichard | R | 30 | 10 | Feb 22 - May 28 |
| 51 | 04S-03W-23-SW | Mobile Metro (MOB) | Prichard | R | 56 | 10 | Feb 22 - May 28 |
| 52 | 04S-03W-33-NE | Mobile Metro (MOB) | Prichard | R | 73 | 10 | Feb 22 - May 28 |
| 53 | 05S-03W-04-NE | Mobile Metro (MOB) | Prichard | R | 26 | 10 | Feb 22 - May 28 |
| 54 | 05S-03W-06-NW | Mobile Metro (MOB) | Prichard | R | 111 | 10 | Feb 22 - May 28 |
| 55 | 05S-03W-16-NW | Mobile Metro (MOB) | Prichard | R | 72 | 10 | Feb 22 - May 28 |
| 56 | 05S-03W-23-SW | Mobile Metro (MOB) | Prichard | R | 171 | 10 | Feb 22 - May 28 |
| 57 | 05S-03W-24-SW | Mobile Metro (MOB) | Prichard | R | 105 | 10 | Feb 22 - May 28 |
| 58 | 05S-03W-25-SW | Mobile Metro (MOB) | Prichard | R | 25 | 10 | Feb 22 - May 28 |

… (194 more rows in the original file)

**Sheet: Pole lines**

| Poles to inspect |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sample no. | Grid | Div | Service center | Access | Line no. | Pole tag | Coordinates |
| MOB-001-01 | 04S-01W-29-NE | MOB | Crichton | O | 2 |   |   |
| MOB-001-02 | 04S-01W-29-NE | MOB | Crichton | O | 5 |   |   |
| MOB-001-03 | 04S-01W-29-NE | MOB | Crichton | O | 11 |   |   |
| MOB-001-04 | 04S-01W-29-NE | MOB | Crichton | O | 12 |   |   |
| MOB-001-05 | 04S-01W-29-NE | MOB | Crichton | O | 16 |   |   |
| MOB-001-06 | 04S-01W-29-NE | MOB | Crichton | O | 17 |   |   |
| MOB-001-07 | 04S-01W-29-NE | MOB | Crichton | O | 19 |   |   |
| MOB-001-08 | 04S-01W-29-NE | MOB | Crichton | O | 24 |   |   |
| MOB-001-09 | 04S-01W-29-NE | MOB | Crichton | O | 25 |   |   |
| MOB-001-10 | 04S-01W-29-NE | MOB | Crichton | O | 31 |   |   |
| MOB-002-01 | 04S-01W-08-NE | MOB | Crichton | R | 1 |   |   |
| MOB-002-02 | 04S-01W-08-NE | MOB | Crichton | R | 9 |   |   |
| MOB-002-03 | 04S-01W-08-NE | MOB | Crichton | R | 10 |   |   |
| MOB-002-04 | 04S-01W-08-NE | MOB | Crichton | R | 12 |   |   |
| MOB-002-05 | 04S-01W-08-NE | MOB | Crichton | R | 15 |   |   |
| MOB-002-06 | 04S-01W-08-NE | MOB | Crichton | R | 16 |   |   |
| MOB-002-07 | 04S-01W-08-NE | MOB | Crichton | R | 24 |   |   |
| MOB-002-08 | 04S-01W-08-NE | MOB | Crichton | R | 27 |   |   |
| MOB-002-09 | 04S-01W-08-NE | MOB | Crichton | R | 29 |   |   |
| MOB-002-10 | 04S-01W-08-NE | MOB | Crichton | R | 30 |   |   |
| MOB-003-01 | 04S-01W-12-NW | MOB | Crichton | R | 6 |   |   |
| MOB-003-02 | 04S-01W-12-NW | MOB | Crichton | R | 37 |   |   |
| MOB-003-03 | 04S-01W-12-NW | MOB | Crichton | R | 62 |   |   |
| MOB-003-04 | 04S-01W-12-NW | MOB | Crichton | R | 74 |   |   |
| MOB-003-05 | 04S-01W-12-NW | MOB | Crichton | R | 81 |   |   |
| MOB-003-06 | 04S-01W-12-NW | MOB | Crichton | R | 82 |   |   |
| MOB-003-07 | 04S-01W-12-NW | MOB | Crichton | R | 106 |   |   |
| MOB-003-08 | 04S-01W-12-NW | MOB | Crichton | R | 124 |   |   |
| MOB-003-09 | 04S-01W-12-NW | MOB | Crichton | R | 155 |   |   |
| MOB-003-10 | 04S-01W-12-NW | MOB | Crichton | R | 169 |   |   |
| MOB-004-01 | 04S-01W-12-SE | MOB | Crichton | R | 19 |   |   |
| MOB-004-02 | 04S-01W-12-SE | MOB | Crichton | R | 22 |   |   |
| MOB-004-03 | 04S-01W-12-SE | MOB | Crichton | R | 36 |   |   |
| MOB-004-04 | 04S-01W-12-SE | MOB | Crichton | R | 42 |   |   |
| MOB-004-05 | 04S-01W-12-SE | MOB | Crichton | R | 46 |   |   |
| MOB-004-06 | 04S-01W-12-SE | MOB | Crichton | R | 56 |   |   |
| MOB-004-07 | 04S-01W-12-SE | MOB | Crichton | R | 97 |   |   |
| MOB-004-08 | 04S-01W-12-SE | MOB | Crichton | R | 98 |   |   |
| MOB-004-09 | 04S-01W-12-SE | MOB | Crichton | R | 119 |   |   |
| MOB-004-10 | 04S-01W-12-SE | MOB | Crichton | R | 172 |   |   |
| MOB-005-01 | 04S-01W-18-NW | MOB | Crichton | R | 2 |   |   |
| MOB-005-02 | 04S-01W-18-NW | MOB | Crichton | R | 3 |   |   |
| MOB-005-03 | 04S-01W-18-NW | MOB | Crichton | R | 7 |   |   |
| MOB-005-04 | 04S-01W-18-NW | MOB | Crichton | R | 8 |   |   |
| MOB-005-05 | 04S-01W-18-NW | MOB | Crichton | R | 9 |   |   |
| MOB-005-06 | 04S-01W-18-NW | MOB | Crichton | R | 10 |   |   |
| MOB-005-07 | 04S-01W-18-NW | MOB | Crichton | R | 11 |   |   |
| MOB-005-08 | 04S-01W-18-NW | MOB | Crichton | R | 15 |   |   |
| MOB-005-09 | 04S-01W-18-NW | MOB | Crichton | R | 17 |   |   |
| MOB-005-10 | 04S-01W-18-NW | MOB | Crichton | R | 19 |   |   |
| MOB-006-01 | 04S-01W-21-SW | MOB | Crichton | R | 2 |   |   |
| MOB-006-02 | 04S-01W-21-SW | MOB | Crichton | R | 4 |   |   |
| MOB-006-03 | 04S-01W-21-SW | MOB | Crichton | R | 5 |   |   |
| MOB-006-04 | 04S-01W-21-SW | MOB | Crichton | R | 11 |   |   |
| MOB-006-05 | 04S-01W-21-SW | MOB | Crichton | R | 14 |   |   |
| MOB-006-06 | 04S-01W-21-SW | MOB | Crichton | R | 17 |   |   |
| MOB-006-07 | 04S-01W-21-SW | MOB | Crichton | R | 18 |   |   |
| MOB-006-08 | 04S-01W-21-SW | MOB | Crichton | R | 20 |   |   |

… (2,456 more rows in the original file)
