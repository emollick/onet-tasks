# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## display\_rules.xlsx

[Open the file](output/display_rules.xlsx) · Excel workbook, 106 KB

**Sheet: Start here**

| Display rules for the RiffleBase results screens |   |   |   |
|---|---|---|---|
| Job CGT-1804, export of 6 May 2026, SOP-MOL-014 rev 6, assay register of 11 Feb 2026. Staff only: this file shows restricted species by crossing. |   |   |   |
| Brian: build the one status function from the Rules tab, then compare with the three check tabs. Every screen, the printout and the Excel export read that one function. Nothing reads sample.qc\_flag any more. |   |   |   |
| Tab / no. | What it is | Who | What changes if the answer is different |
| Tabs |   |   |   |
| Statuses | The six statuses: word and look on each screen and in black and white. |   |   |
| Rules | How a run becomes a bottle, a visit, a crossing and a to-do line. Field names are from the export. |   |   |
| Wording | Reason codes and the exact sentence for each. |   |   |
| Screens | Every element: what it shows, when, size and position in pixels. |   |   |
| Client | What leaves the server for a CLIENT login, and what never does. |   |   |
| Amounts | Copies per litre, smallest amount, rounding. |   |   |
| Lookups | Season windows, restricted species with old names, assays, settings. |   |   |
| Excel export | Columns for the Excel button. |   |   |
| Grid check | The grid on one page: all 22 crossings by 10 targets. |   |   |
| Detail check | The same 220 cells with the reason, the dates, the bottles and the printout line. |   |   |
| Row check | The to-do text and the client line for each crossing. |   |   |
| Bottle check | What each bottle counts as, for finding where a build goes wrong. |   |   |
| Please confirm before the build is signed off. I have assumed the answer shown. |   |   |   |
| 1 | A contaminated control holds back a positive, not a non-detect. SOP 5.3 lists what a valid non-detect needs, and clean controls are not on the list. Contamination adds DNA; it cannot hide it. The 7.1 table can be read more strictly. | Judith, Nick | X-17 candy darter, X-20 candy darter and X-18 brook trout go from Not detected to Lab to run. Setting HOLD\_NONDETECTS in Lookups. |
| 2 | Half of each filter was extracted, for autumn 2025 as well as spring 2026. Storing the other half came in with rev 6 (Feb 2026), and the export does not say what was done before. | Nick | If whole filters were extracted in 2025, every 2025 amount and smallest amount is half what is shown. No status changes. Setting FILTER\_FRACTION. |
| 3 | Enough 2025 extract is left to rerun X-01 bottle B, X-17 bottle C and X-18 bottle C. X-02 bottle A has still not been found (RB-678). | Nick | X-01 and X-18 hellbender and X-01 zebra mussel become Go back. X-17 and X-02 stay Signal open, with new bottles or a QA decision needed. |
| 4 | The 11 Feb 2026 RAYB-v2 retest plate had no trip or extraction blank on it. The same blanks were clean on RAYB-v1, so the X-05 retest is accepted. | Nick, Judith | X-05 rayed bean goes from Detected to Signal open. |
| 5 | Once QA closes a low-level signal in writing, that bottle counts as nothing amplified. The SOP says who closes it but not what it then counts as. | Judith | Only matters after X-04 clubshell is closed. With this rule it becomes Not detected. |
| 6 | The darter note says this test cannot tell a pure candy darter from a cross. cytb is mitochondrial, so it comes from the mother only. | Walter, Nick | Wording only. |
| New things to store. Everything else is already in the export or the lookups. |   |   |   |
| signal\_closure | Table: sample\_id, target\_code, closed\_by, closed\_on, reason. QA writes it, nobody else. | Brian | Without it X-04 clubshell can never be settled. |
| crossing.access\_status | OPEN, CHECK or NONE. Set by the project manager. Today: X-21 NONE, X-02 and X-06 CHECK, the rest OPEN. | Brian | access\_note is free text and must not go to a client or be parsed. |

**Sheet: Statuses**

| The six statuses |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One word, one look, everywhere. The word always shows. Colour is never the only difference: fill, border and wording all change, so it works for a red-green color-blind reader and on the office copier. |   |   |   |   |   |   |   |   |   |
| No red and no green anywhere. Segoe UI. Chip on the grid is 68 x 51 inside a 72 x 56 tap cell. |   |   |   |   |   |   |   |   |   |
| Code | Word on screen | Means | Word on the printout | Word in the Excel export | Fill | Border | Text | On a black and white copy | Client sees |
| DET | Detected | A real detection. Stands for the life of the project. Good news or bad news is not ours to colour. | DETECTED (bold, boxed) | Detected | #12355B | 1 px solid #12355B | #FFFFFF bold 14 | Near-black block, white word | Other species only, as a name. Restricted species: nothing. |
| ND | Not detected | In season, three good bottles, nothing amplified. Not absent, and not clearance to build. | Not detected | Not detected | #FFFFFF | 1 px solid #7A8795 | #1A1A1A regular 14 | White box, thin line | Nothing |
| OPEN | Signal open | Something amplified but it cannot be counted: contaminated control, 1 or 2 wells, or an assay that picks up another species. | Not confirmed | Not confirmed | #FFE9A8 | 3 px dashed #1A1A1A | #1A1A1A semibold 14 | Pale box, heavy dashes | Nothing |
| BACK | Go back | No answer, and only new bottles can give one. | No result yet | No result yet, revisit | #F4B860 | 3 px solid #1A1A1A | #1A1A1A bold 14 | Mid-grey box, heavy line | Visit needed, with dates |
| LAB | Lab to run | No answer yet, but the lab can get one from bottles we have. | No result yet | No result yet, lab | #D9E4EE | 3 px dotted #4A5A6A | #1A1A1A semibold 14 | Light box, dots | Lab work to finish |
| NT | Not tested | Not on the work order for this crossing. Never run. | Row left out | Not tested | none | none | #555555 regular 14 | Words only | Nothing |
| DET + note | Detected, see note | Both candy and variegate darter are Detected at the same crossing. Second line "see note" in the cell. Opens the darter note. | DETECTED, "See note 1" | Detected, darter note | as DET | as DET | second line regular 14 | as DET | as DET |

**Sheet: Rules**

| From runs to the grid cell |   |   |   |   |   |
|---|---|---|---|---|---|
| Work down the page. Inside a block marked "first match wins", stop at the first line that fits. SOP column is the section of SOP-MOL-014 rev 6. |   |   |   |   |   |
| Rule | Name | If / how | Gives | SOP | On this job |
| Set up |   |   |   |   |   |
| S1 | target\_code | First four letters of qpcr\_result.assay\_id. |   |   |   |
| S2 | Trim ids | Trim spaces off sample.sample\_id and qpcr\_result.sample\_id before joining. The scanner used to add one (RB-676). |   |   |   |
| S3 | Empty is not zero | qpcr\_result.wells\_pos empty means the plate has not run. Never turn it into 0. |   | field\_notes | X-07 to X-11, X-13 diamond darter |
| S4 | qc\_flag | Not used by any screen, printout or export. Drop the nightly job. |   |   | It fails a bottle on every target when one control fails on one target |
| Run |   |   |   |   |   |
| N1 | Control delay | delay = round(qpcr\_result.ipc\_cq - plate.ntc\_ipc\_cq\_mean, 2), same plate\_id. | inhibited if delay &gt;= 2.00 | 6.1 | X-09 bottle A, +3.22 |
| N2 | Plate accepted | plate.std\_slope from -3.6 to -3.1 and plate.std\_r2 &gt;= 0.985. A run on a failed plate is treated as not run. |   | 4.4 | All 67 plates pass |
| N3 | Plate contaminated | plate.ntc\_wells\_pos &gt; 0. Applies to that run only. |   | 7.1 | Q260425-036, brook trout |
| Bottle: one sample\_id and one target\_code, sample.sample\_type = WATER |   |   |   |   |   |
| B1 | Runs that count | Start with every run where run\_status = COMPLETE. Then:<br>a) V2-RETEST replaces all runs on an assay marked retest\_positive in Lookups.<br>b) NTC-REPEAT on a clean plate replaces the INITIAL run.<br>c) DILUTION with delay &lt; 2.00 replaces the run it repeats. If the dilution is still inhibited, … |   | 5.2, 6.2, 7.1 | X-05 (a), X-16 (b), X-09 B (c), X-08 A (d) |
| B2 | Re-extracted half | If the same visit\_id and bottle has a later sample.extraction\_date with a COMPLETE run for this target, the later extraction replaces the earlier one for this target. Agree with Nick how the second extraction is keyed. |   | 4.1, 7.1 | X-19 C, when done |
| B3 | Wells | hits = sum(wells\_pos), wells = sum(wells), over the runs that count. |   | 5.1, 5.2 | X-08 A: 2 + 1 of 16 |
| B4 | Contaminated control | Any of these, for the same target\_code:<br>a) trip blank: a FIELD\_BLANK with the same trip\_id has wells\_pos &gt; 0<br>b) extraction blank: an EXTRACTION\_BLANK with the same extraction\_batch has wells\_pos &gt; 0<br>c) N3 is true for a run that counts | tied = yes | 7.1 | (a) T-250917-B snuffbox, (b) EX-2604-02 candy darter |
| B5 | Outcome, first match wins | 1. No extraction or no run at all | CANNOT BE USED, reason BROKEN |   | X-19 A, Sep 2025 |
|   |   | 2. No COMPLETE run | WAITING, reason QUEUED |   | X-07 diamond darter |
|   |   | 3. hits &gt; 0 and tied = yes | HELD, reason TRIP / EXTRACTION / PLATE | 7.2 | X-12 A, X-19 C, X-14 A |
|   |   | 4. hits &gt;= 3 and the assay is marked retest\_positive | HELD, reason OLD ASSAY | register | X-02 A |
|   |   | 5. hits &gt;= 3. Do not check delay or volume here. | DETECTION | 5.1 | X-09 A (inhibited), X-21 A (0.40 L) |
|   |   | 6. hits is 1 or 2 and a signal\_closure row exists: carry on as if hits = 0 |   | 5.2 | none yet |
|   |   | 7. hits is 1 or 2 and wells = 8 | LOW, reason REPEAT OWED | 5.2 | X-17 C |
|   |   | 8. hits is 1 or 2 and wells = 16 | LOW, reason WITH QA | 5.2 | X-04 B |
|   |   | 9. hits = 0 and inhibited, no DILUTION run yet | CANNOT BE USED, reason RERUN OWED | 6.2 | X-18 C, Sep 2025 |
|   |   | 10. hits = 0 and inhibited after DILUTION | CANNOT BE USED, reason STILL INHIBITED | 6.2 | X-06 C |
|   |   | 11. hits = 0 and sample.volume\_l &lt; 0.50 | CANNOT BE USED, reason SHORT | 3.2, 5.3 | X-12 B, 0.35 L |
|   |   | 12. Anything left. tied = yes does not matter here (question 1). | GOOD, nothing found | 5.3 | X-17 A, B, C candy darter |
| Visit: one visit\_id and one target\_code |   |   |   |   |   |
| V1 | In season | month and day of visit.visit\_date inside the window in Lookups, both ends included. | in\_season = yes | 8 | X-01 on 15 Apr is in; X-03 on 14 Apr is out |
| V2 | Outcome, first match wins | 1. Any bottle is DETECTION. In or out of season. | DETECTION | 5.4 | X-15 candy darter, 17 Sep |
|   |   | 2. Any bottle is HELD or LOW | OPEN | 5.2, 7.2 |   |
|   |   | 3. Three bottles, all GOOD, in\_season = yes | NON-DETECT | 5.4 |   |
|   |   | 4. Anything else | DOES NOT COUNT | 5.4 | X-21 rusty crayfish |
| V3 | Open signal put right | An OPEN visit whose only HELD reasons are TRIP or EXTRACTION, with a later visit that is NON-DETECT: change it to REPLACED. Does not apply to PLATE, OLD ASSAY or LOW. | REPLACED | 7.1, 5.2 | X-10 snuffbox yes. X-04 clubshell no. X-14 brook trout no. |
| Crossing: one crossing\_id and one target\_code. This is the grid cell. |   |   |   |   |   |
| C1 | Status, first match wins | 1. target\_code not in crossing.targets\_requested | NT  Not tested |   | Snuffbox on the Gauley side |
|   |   | 2. Any visit, ever, is DETECTION | DET  Detected | 5.5 | X-09 hellbender |
|   |   | 3. Any visit is OPEN | OPEN  Signal open | 5.2, 7.2 | X-14 brook trout |
|   |   | 4. Any visit is NON-DETECT. A newer plate still queued does not change this. | ND  Not detected | 5.5 | X-01 clubshell |
|   |   | 5. An in-season visit where every bottle is GOOD, QUEUED or RERUN OWED | LAB  Lab to run | 6.2 | X-13 clubshell, X-18 hellbender |
|   |   | 6. Anything left | BACK  Go back | 5.4 | X-03 clubshell |
| C2 | Darter note | CDAR and VDAR are both DET at the crossing. Show on both cells. | note on |   | X-18 only. X-19 would join if its candy darter is confirmed. |
| C3 | Visit a Not detected rests on | The latest NON-DETECT visit. Dates, bottles, assay and smallest amount all come from it. |   |   | X-07 rayed bean: 16 Apr 2026, v2 |
| What is left to do: one crossing\_id |   |   |   |   |   |
| T1 | Targets that need bottles | Status BACK, or status OPEN with reason TRIP. |   | 7.1 | X-12 snuffbox |
| T2 | Fewest visits | For each, take its next window from today. Pick the one that closes soonest (tie: opens latest). That is the visit. Every other target whose window covers all of it rides along. Repeat with what is left. | one date range per visit | 8 | X-06: by 30 Jun, then 15 Aug to 15 Oct |
| T3 | Dates | Window already open: "by {end}". Not open yet: "{start} to {end}". |   |   |   |
| T4 | Bottles | 3 per visit, plus one trip blank. |   | 3.1, 3.3 |   |
| T5 | Lab and QA lines | One line for each of QUEUED, RERUN OWED, REPEAT OWED, PLATE, EXTRACTION, OLD ASSAY, WITH QA among cells with status LAB or OPEN. Same bottle on several targets is one line. |   |   | X-13 bottle B |
| T6 | Access | If a visit is needed and access\_status is not OPEN, add the access line last. |   |   | X-21 |
| T7 | Nothing left | No visit and no lab or QA line. | Nothing left |   | X-05, X-16, X-22 |

**Sheet: Wording**

| Reason codes and wording |   |   |   |   |
|---|---|---|---|---|
| Words in { } are filled in. Dates are "16 Sep 2025"; on the grid the year is left off when it is this year. Plain type, no capitals for effect. |   |   |   |   |
| Reason | Applies when | Grid, "What is left to do" | Crossing page and panel, "Why" | Printout remark |
| Detected |   |   |   |   |
| plain | DET |   | {n} bottles on {date}. | (blank) |
| inhibited | DET and the bottle is inhibited |   | Bottle {b} was inhibited. Inhibition hides DNA, it does not make it. The detection stands and the amount is a minimum. | Sample inhibited; detection stands. |
| short | DET and volume\_l &lt; 0.50 |   | Bottle {b} held only {vol} L. Volume matters for a non-detect, not for a detection. | Short sample ({vol} L); detection stands. |
| repeat | DET from a LOW-REPEAT |   | {hits} of 16 wells after the repeat run. | {hits} of 16 wells after the repeat run. |
| later visit empty | DET and a later visit found nothing |   | The {date} visit found nothing. No later visit undoes a detection. | (blank) |
| other bottles held | DET and other bottles HELD |   | {b} and {b} are not counted: their extraction blank was contaminated. | Samples {b} and {b} not counted (extraction blank). |
| darters | Rule C2 | (cell) see note | Note: two darters here. This test reads DNA that passes only from the mother, so a cross between a candy and a variegate darter shows up as one or the other. It cannot tell you whether the candy darters here are pure. That takes fish in hand or a different DNA test. | See note 1. |
| Signal open |   |   |   |   |
| TRIP | B4 a | (covered by the go back line) | Bottles amplified, but so did the trip blank. New bottles in season will replace them. | Trip blank also positive, so samples not counted. Revisit needed {dates}. |
| EXTRACTION | B4 b | Lab: extract stored half of bottle {b}, {target} | Bottle {b} amplified, but so did its extraction blank. Held until the stored half is extracted. | Extraction blank also positive. Re-extraction pending. |
| PLATE | B4 c | Lab: rerun bottle {b} on a new plate, {target} | Bottle {b} amplified, but so did a clean well on the plate. Held until it is rerun. | Plate control also positive. Rerun pending. |
| OLD ASSAY | assay marked retest\_positive | Lab: retest bottle {b} on {current assay} | Positive on {assay}, which also picks up rainbow mussel. Not a detection until the new assay agrees. | One sample positive on {assay}, which also picks up rainbow mussel. Retest on v2 pending. |
| REPEAT OWED | 1 or 2 of 8 wells | Lab: 8 more wells, bottle {b}, {target} | {hits} of 8 wells. Eight more are needed before we can say. | {hits} of 8 wells in one sample. Repeat wells pending. |
| WITH QA | 1 or 2 of 16 wells | QA: close out bottle {b}, {target}, in writing | {hits} of 16 wells. Under three, so not a detection. QA has to close it in writing. | {hits} of 16 wells in one sample. Below the 3-well rule. Under QA review. |
| Lab to run |   |   |   |   |
| QUEUED | plate.status = QUEUED | Lab: {target} plate, {plate.run\_date} | Plate {plate\_id} has not run. Set for {date}. | Latest samples to be run {date}. |
| RERUN OWED | inhibited, no DILUTION run | Lab: dilute and rerun bottle {b}, {month year} | Bottle {b} was inhibited and never rerun. | Sample {b} inhibited, 1:5 rerun not done. |
| Go back |   |   |   |   |
| OUT OF SEASON | in\_season = no | Go back {dates}, 3 bottles | {date} was out of season ({window}). | {date} out of season. Revisit needed {dates}. |
| SHORT | volume\_l &lt; 0.50 | Go back {dates}, 3 bottles | Bottle {b} held only {vol} L. 0.5 L is needed. | Sample {b} held only {vol} L (0.5 L needed). Revisit needed {dates}. |
| STILL INHIBITED | DILUTION run also inhibited | Go back {dates}, 3 bottles | Bottle {b} was still inhibited after dilution. | Sample {b} still inhibited after 1:5 dilution. Revisit needed {dates}. |
| BROKEN | no run for the bottle | Go back {dates}, 3 bottles | Bottle {b} broke in transit. | Sample {b} broke in transit. Revisit needed {dates}. |
| two visits | T2 gives two | Go back twice, 3 bottles each: {dates}, then {dates} |   |   |
| Access |   |   |   |   |
| NONE | access\_status = NONE | No landowner access since {month} | same | (not printed) |
| CHECK | access\_status = CHECK | Road was out in {month}, check first | same | (not printed) |
| Fixed lines |   |   |   |   |
| grid footer | always | Not detected means in season, good bottles, nothing found. It is not clearance to build. / Signal open means something amplified that cannot be counted yet. / \[lock\] Restricted species: never tell a client which crossing. |   |   |
| crossing footer | always |   | Tap a row for how we know. Amounts are not animal counts. |   |
| print header | every page |   |   | CONTAINS SENSITIVE SPECIES LOCATIONS. Released for agency review only under CAHDC Agreement 2024-031. Do not copy, post or release. |
| print footer | every page |   |   | {job} stream eDNA results \| Data as of {date, time} \| SOP-MOL-014 rev 6 \| INTERIM \| Not detected does not mean absent. \| Page {n} of {N}. "INTERIM" drops off when no cell is OPEN, BACK or LAB. |

**Sheet: Screens**

| Every element, by screen |   |   |   |   |   |
|---|---|---|---|---|---|
| Pixels at 100 %. Origin is the top left of the 1208 x 720 working area, so add 72 across and 40 down for the window. screens.pdf is drawn at 96 px to the inch: view at 100 %. |   |   |   |   |   |
| Smallest text is 14 px. Everything you tap is at least 56 high and 56 wide. Nothing depends on hover. |   |   |   |   |   |
| Screen | Element | x, y, w, h | Shows | Comes from | Look and behaviour |
| Frame |   |   |   |   |   |
| all staff | Nav rail | -72, 0, 72, 720 | Jobs, Grid, Crossing, Sample, Result, Plate, Assay, Export | unchanged | 56 high each. Current one white with a 4 px #12355B bar. |
| all | Status line | -72, 720, 1280, 40 | user, role, "Data as of {date}, {time}". Staff also: "Staff only. Do not forward outside the company." | time of the last database read | If offline, the time tells the reader how old it is. |
| 1. Project grid (screens.pdf pages 1 to 3: top, middle and end of the same scroll) |   |   |   |   |   |
| grid | Summary strip | 0, 0, 1208, 68 | Four counts with crossing ids: Send a crew by {date}; Send a crew {dates}; Lab or QA has work to do; Nothing left | Rules T1 to T7 | Fixed, does not scroll. x = 0, 290, 600, 1000. Runs of three or more ids collapse to "X-07 to X-11". A crossing can be in more than one. More than two visit windows: one block each, next-closing first, lab and done move right. |
| grid | Column headings | 0, 68, 1208, 58 | Crossing, What is left to do, ten target names in full | Lookups order | Fixed. Candy and variegate darter sit side by side. Lock above each target with restricted = Y. |
| grid | Rows | 0, 126, 1208, 538 visible | One row per crossing in crossing\_id order | crossing | 56 high. Vertical scroll only. 6 px scroll bar. |
| grid | Crossing name | 12, row, 206, 56 | crossing\_name in full, bold 14; crossing\_id under it | crossing | Tap opens the crossing page. |
| grid | What is left to do | 228, row, 248, 56 | Up to three lines of 14. "Go back" line is bold. | Rules T1 to T7 | Tap opens the crossing page. |
| grid | Cells | 480 + 72n, row, 72, 56 | Status word | Rules C1, C2 | Chip 68 x 51. Tap opens the panel for that crossing and target. Not tested cells do nothing. |
| grid | Footer | 0, 664, 1208, 56 | Fixed lines from Wording; "{n} of {N} crossings showing, swipe up for the rest" |   | Fixed. Count updates as it scrolls. |
| grid | Not on the grid |   | No Cq, no amounts, no coordinates, no milepost, no GO / NO-GO |   |   |
| 2. Crossing page (page 4) |   |   |   |   |   |
| crossing | Heading | 16, 8, 1000, 56 | crossing\_name 24 bold, crossing\_id; then milepost, county, huc10\_name, huc10, lat, lon | crossing |   |
| crossing | Back to grid | 1042, 8, 150, 56 | Back to grid |   | Returns to the same scroll position. |
| crossing | What is left here | 16, 74, 1176, 68 | To-do lines as sentences, with the fallback if the lab step fails | Rules T1 to T7 | Border and fill follow the most urgent: Go back, then Lab to run, then Not detected look for "Nothing left". |
| crossing | Table heading | 16, 150, 1176, 40 | Target and season, Result, Why, one column per visit date, Copies per litre of stream water |   | With three or more visits show the latest two and "earlier visits" in the panel. |
| crossing | Target rows | 16, 192, 1176, 80 each | Tested targets only, grid order: name and window; chip 100 x 52; reason; bottles; amount | Rules, Wording, Amounts | Tap anywhere on the row opens the panel. Over five targets the page scrolls. |
| crossing | Bottle squares | 28 x 28 | A, B, C: solid = detection; outline = good, nothing found; dashed = HELD or LOW; struck through, dotted = cannot be used; plain dotted = waiting | Rule B5 | No amount and no well count for a bottle that is HELD or cannot be used. |
| crossing | Darter note | 16, 600, 1176, 62 | Rule C2 wording | Rule C2 | Only when C2 is on. |
| 3. How do we know (page 5; page 6 after tapping Show Cq values) |   |   |   |   |   |
| panel | Heading and Close | 16, 8 / 1082, 8, 110, 56 | "How do we know: {target} at {crossing}", assay version, window, SOP revision |   | Covers the working area. Close returns to where you came from. |
| panel | Answer | 16, 72, 1176, 118 | Chip 150 x 118; one bold sentence; amount; up to three reasons | Rules, Wording | The answer comes before the evidence. |
| panel | Runs | 16, 200, 1176, 40 + 30 per run | Visit, bottle, litres, run in order, plate, wells amplified, control delay, what it counts as | sample, qpcr\_result, plate | Every run, including replaced ones. Run shown as "1. First run", "2. Rerun, diluted 1:5". Row that decides the answer is shaded #DCE6F0. |
| panel | Blanks and plate controls | below the runs, 26 per row | Trip blank, extraction blank, no-template wells: id, what it covers, wells amplified | sample\_type = FIELD\_BLANK, EXTRACTION\_BLANK; plate | This target only. Contaminated: bold "n of 8, contaminated". |
| panel | Show / Hide Cq values | 1022, 658, 170, 56 | Adds mean\_cq\_pos, ipc\_cq over ntc\_ipc\_cq\_mean, std\_slope and std\_r2 | qpcr\_result, plate | Off every time the panel opens. |
| 4. Agency printout (pages 7 to 14) |   |   |   |   |   |
| print | Page | Letter, landscape | Margins 0.72 top, 0.5 sides, 0.52 bottom, inches. 9 pt text. |   | Black on white only. No grey fills. A crossing never splits across pages. |
| print | Page 1 |   | Counts, what the words mean, species table, notes |   | Darter note prints only if rule C2 is on. |
| print | Table | widths 12.5, 10, 9.3, 11.2, 7.8, 11.2, 38 % | Species, result, sampled, samples, assay, smallest amount, remarks | Detail check tab | Requested targets only. A detection on two visits gets two lines. No Cq, no amounts found. |
| print | Who can print it |   | Staff only. File name {job}\_agency\_results\_{data date}.pdf | Agreement 5.1 | No species or crossing in the file name. |
| 5. Client login (page 15) |   |   |   |   |   |
| client | Everything | see Client tab |   |   |   |

**Sheet: Client**

| What a CLIENT login gets |   |   |   |   |
|---|---|---|---|---|
| Built on the server. The client machine receives only the fields marked "sent". Hiding columns in the widget does not meet agreement 2024-031, section 5.1. |   |   |   |   |
| Applies until that person has signed Form C and the Cooperative has accepted it. The same rule covers the Excel button, printouts, alerts and file names for this role. |   |   |   |   |
| Item | Sent? | Rule | Wording / look | Why |
| Sent, one row per crossing, 22.5 px rows, nothing to tap |   |   |   |   |
| crossing\_id, crossing\_name | sent | as is |   | His schedule is by crossing number. |
| visit dates | sent | all visit.visit\_date for the crossing | 15 Sep 2025, 15 Apr 2026 |   |
| Survey work | sent | Any visit left (T2): Visit needed. Else any lab or QA line (T5): Lab work to finish. Else: Finished. | Orange / pale blue / white box, word always shown | One phrase for every kind of lab or QA work. "Retest" or "QA review" would tell him something amplified. |
| Next visit | sent | Date ranges from T2 only. Never which target they are for. | By 30 Jun / 15 Aug to 15 Oct / None planned / None |   |
| Waiting on | sent | access\_status = NONE: Landowner. Else visit left: Crew visit. Else lab line: Lab. Else Nothing. |   | If a visit and lab work are both left, only the visit shows. |
| Other species found | sent | Targets with restricted = N and status DET, names only. Crossing not finished: add "so far", or "None reported yet". Finished with none: "None found". | Rusty crayfish so far | Agreement 4.2. Never say which other species are still open. At X-21 that would show its autumn visit failed, and with no hellbender visit left, that hellbender was found. |
| Summary sentence | sent | Counts of the three Survey work values and of T2 visits | see page 15 | Answers his first question. |
| Fixed box | sent | always, in the body so a screenshot carries it | This is a survey schedule. It does not clear any crossing for work, including the ones marked Finished. | He passes screenshots to the construction contractor. |
| Protected species line | sent | always, the same words whatever was found | Protected species: results are not shown in this login, whether we found any or not. ... | "Withheld" only on positives told him where they were. |
| Never sent to this role |   |   |   |   |
| Any status, count, reason or amount for a restricted target | never | restricted = Y in Lookups, or a target that is not in Lookups at all |   | Agreement 2.1, 3.3, 4.1 |
| sample, qpcr\_result, plate, trip and lab notes | never | no rows, no row counts |   |   |
| lat, lon, huc10, targets\_requested, access\_note, visit\_note, crew | never |   |   | access\_note holds a gate code reference. |
| Restricted species by watershed | never | The agreement allows HUC-10 (3.3). We do not use it on this job. |   | 1. Cherry River has one crossing, X-22, so naming the watershed names the crossing.<br>2. Hominy Creek: X-18, X-19 and X-20 still need hellbender work, X-21 does not. "Hellbender found in Hominy Creek" would point to X-21. |
| Test before release |   |   |   |   |
| Log in as CLIENT and capture what reaches the machine | pass if | No restricted target code, name or old name appears anywhere in the payload, the cache or the export |   |   |
| Swap every restricted result from DET to ND in a test copy | pass if | The client screen does not change by a single character, apart from dates and lab work that really changed |   |   |

**Sheet: Amounts**

| Copies per litre and smallest amount |   |   |   |
|---|---|---|---|
| The database stores copies per reaction. Anything a person reads is copies per litre of stream water (SOP 9.1). |   |   |   |
| Item | Formula | Notes | Worked example |
| ELUTE\_FACTOR | 100 uL eluted / 4 uL loaded = 25 | SOP 4.2 |   |
| FILTER\_FRACTION | 0.5 | SOP 4.1. See question 2 for 2025 bottles. |   |
| copies per litre | mean\_copies\_rxn x dilution x 25 / 0.5 / volume\_l<br>same as mean\_copies\_rxn x dilution x 50 / volume\_l | mean\_copies\_rxn already averages all 8 wells with empty wells as 0. Do not average again by wells\_pos. LOW-REPEAT: average the two runs first. | X-09 A hellbender: 21.4 x 1 x 50 / 0.85 = 1,259, shown as 1,300 |
| below LOQ | mean\_copies\_rxn &lt; LOQ\_copies\_rxn of that assay version | Show "under {LOQ x dilution x 50 / volume\_l}", no figure. In a range it is the low end: "under 500 to 710". | X-15 B candy darter: 6.9 is under 10, shown as "under 500" |
| inhibited bottle | delay &gt;= 2.00 on the run that counts | Put "at least" in front. | X-09 A: at least 1,300 |
| several bottles in a visit | lowest to highest of the DETECTION bottles | Each visit on its own line, latest first. Never average visits. | X-18 variegate darter, Apr: 3,100 to 3,700 |
| smallest amount | LOD\_copies\_rxn x dilution x 50 / volume\_l, for each of the three bottles. Show the largest. | Only for Not detected. Uses the visit in rule C3 and the assay version actually run. | X-20 candy darter: bottle C at 1:5, 2.5 x 5 x 50 / 1.00 = 625, shown as 630 |
| rounding | two significant figures, half up, comma for thousands | Round last, only for display. | 545 shows as 550 |
| where amounts show | Crossing page and panel. Not on the grid, the printout or the client login. | Always with "Amounts are not animal counts". |   |
| comparing | Only between results on the same target. Old jobs compare once they are recalculated this way. | SOP 9.3. Walter wants 2023 Elk figures side by side; check how those were calculated first. |   |

**Sheet: Lookups**

| Lookup tables and settings |   |   |   |   |   |
|---|---|---|---|---|---|
| Windows are SOP-MOL-014 rev 6 section 8, both dates included. Restricted is Schedule A of agreement 2024-031 as revised 15 January 2026. Match on target\_code, not on a name: rayed bean was missed once because the list had its old name (RB-666). |   |   |   |   |   |
| A target that is not in this table counts as restricted. |   |   |   |   |   |
| target\_code | Common name | Scientific name | Window | restricted | Also filed under |
| Targets, in grid order |   |   |   |   |   |
| CDAR | Candy darter | Etheostoma osburni | 15 Mar to 30 Jun | Y |   |
| VDAR | Variegate darter | Etheostoma variatum | 15 Mar to 30 Jun | N |   |
| DDAR | Diamond darter | Crystallaria cincotta | 15 Mar to 30 Jun | Y | Crystallaria asprella (older records) |
| HELL | Eastern hellbender | Cryptobranchus alleganiensis | 15 Aug to 15 Oct | Y |   |
| CLUB | Clubshell | Pleurobema clava | 15 Apr to 15 Oct | Y |   |
| RAYB | Rayed bean | Paetulunio fabalis | 15 Apr to 15 Oct | Y | Villosa fabalis |
| SNUF | Snuffbox | Epioblasma triquetra | 15 Apr to 15 Oct | Y |   |
| BRTR | Brook trout | Salvelinus fontinalis | All year | N |   |
| RUST | Rusty crayfish | Faxonius rusticus | 1 Apr to 31 Oct | N |   |
| ZEBR | Zebra mussel | Dreissena polymorpha | 1 Jun to 15 Oct | N |   |
| (not our targets) | Northern riffleshell | Epioblasma rangiana |   | Y | Epioblasma torulosa rangiana |
| (not our targets) | Pink mucket | Lampsilis abrupta |   | Y |   |
| Assay version | Target | Status | LOD / LOQ, copies per reaction | retest\_positive | Note |
| CDAR-v1 | Candy darter | current | 2.5 / 10 | N |   |
| VDAR-v1 | Variegate darter | current | 3 / 10 | N |   |
| DDAR-v1 | Diamond darter | current | 3 / 12 | N |   |
| HELL-v1 | Eastern hellbender | retired | 6 / 20 | N | Retired for sensitivity, not for false positives. |
| HELL-v2 | Eastern hellbender | current | 3 / 10 | N |   |
| CLUB-v1 | Clubshell | current | 4 / 12 | N |   |
| RAYB-v1 | Rayed bean | retired | 4 / 12 | Y | Amplifies rainbow mussel. Positives need RAYB-v2. Its non-detects stand. |
| RAYB-v2 | Rayed bean | current | 3 / 10 | N |   |
| SNUF-v1 | Snuffbox | current | 3 / 10 | N |   |
| BRTR-v1 | Brook trout | current | 2 / 10 | N |   |
| RUST-v1 | Rusty crayfish | current | 3 / 10 | N |   |
| ZEBR-v1 | Zebra mussel | current | 3 / 10 | N |   |
| Settings |   |   |   |   |   |
| MIN\_HITS | 3 | SOP 5.1 |   |   |   |
| MIN\_VOLUME | 0.50 L | SOP 3.2 |   |   |   |
| INHIBITED\_AT | 2.00 cycles | SOP 6.1 |   |   |   |
| BOTTLES\_PER\_VISIT | 3 | SOP 5.4 |   |   |   |
| HOLD\_NONDETECTS | off | Question 1 |   |   | On: at rule B5 line 12, tied = yes gives CANNOT BE USED instead. Extraction or plate: reason RERUN OWED, so Lab to run. Trip: new bottles, so Go back. |
| FILTER\_FRACTION | 0.5 | Question 2 |   |   |   |

**Sheet: Excel export**

| Columns for the Excel button |   |   |   |
|---|---|---|---|
| One row for each crossing and requested target, plus a second tab with one row per bottle and run. This replaces the file Thuy and the other permit writers start from. An empty cell means no value; the export never writes 0 for "nothing to show". |   |   |   |
| Staff role only. Same restricted legend in the first row of both tabs. A CLIENT login gets the client table and nothing else. |   |   |   |
| Column | Content | Example: X-09 hellbender | Example: X-07 diamond darter |
| crossing\_id, crossing\_name | as stored | X-09, Birch River, CR 1 bridge | X-07, Big Run at the old tipple |
| target | common name and scientific name, two columns | Eastern hellbender | Diamond darter |
| result | words from the Statuses tab | Detected | No result yet, lab |
| result\_note | printout remark from Wording | Sample inhibited; detection stands. | 16 Sep out of season. Latest samples to be run 8 May 2026. |
| sample\_dates | visits the result rests on (C3, or all detection visits) | 16 Sep 2025 | 16 Apr 2026 |
| samples | as on the printout | 1 of 3 positive | 3 of 3 waiting |
| assay\_version | as on the printout | HELL-v2 | DDAR-v1 |
| smallest\_amount\_copies\_per\_L | Not detected only, two significant figures | (empty) | (empty) |
| amount\_copies\_per\_L | Detected only, text with "at least" or "under" where it applies | at least 1,300 | (empty) |
| what\_settles\_it | to-do line for this target | (empty) | Lab: diamond darter plate, 8 May. |
| data\_as\_of, sop\_revision | every row | 6 May 2026 07:10, rev 6 | same |
| Second tab: wells\_pos | empty when the plate has not run. 0 only when it ran and nothing amplified. | 5 | (empty) |
| Second tab: what it counts as | rule B5 outcome and reason, in words | Detection | Waiting, plate not run |

**Sheet: Grid check**

| What the grid should say: 22 crossings by 10 targets |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Data of 6 May 2026. Reasons are on the Detail check tab. Totals at the bottom count the cells above. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Crossing | Candy darter | Variegate darter | Diamond darter | Eastern hellbender | Clubshell | Rayed bean | Snuffbox | Brook trout | Rusty crayfish | Zebra mussel |
| X-01 | Buffalo Creek, CR 11/2 ford | Not tested | Not tested | Not detected | Lab to run | Not detected | Not detected | Not detected | Not tested | Not detected | Lab to run |
| X-02 | Lilly Fork, gas well road | Not tested | Not tested | Go back | Not detected | Not detected | Signal open | Not detected | Not tested | Not detected | Not detected |
| X-03 | Robinson Fork | Not tested | Not tested | Not detected | Go back | Go back | Go back | Go back | Not tested | Not detected | Go back |
| X-04 | Strange Creek, below church | Not tested | Not tested | Not detected | Not detected | Signal open | Not detected | Not detected | Not tested | Detected | Not detected |
| X-05 | Elk River mainstem | Not tested | Not tested | Detected | Not detected | Detected | Detected | Detected | Not tested | Not detected | Detected |
| X-06 | Duck Creek | Not tested | Not tested | Go back | Go back | Detected | Go back | Go back | Not tested | Go back | Go back |
| X-07 | Big Run at the old tipple | Not tested | Not tested | Lab to run | Not detected | Not detected | Not detected | Not detected | Not tested | Detected | Not detected |
| X-08 | Little Otter Creek | Not tested | Not tested | Lab to run | Not detected | Not detected | Not detected | Detected | Not tested | Not detected | Not detected |
| X-09 | Birch River, CR 1 bridge | Not tested | Not tested | Lab to run | Detected | Not detected | Not detected | Not detected | Not tested | Not detected | Not detected |
| X-10 | Little Birch River | Not tested | Not tested | Lab to run | Not detected | Not detected | Not detected | Not detected | Not tested | Not detected | Not detected |
| X-11 | Anthony Creek | Not tested | Not tested | Lab to run | Not detected | Not detected | Not detected | Not detected | Detected | Not detected | Not detected |
| X-12 | Skyles Creek, upper | Not tested | Not tested | Go back | Go back | Go back | Go back | Signal open | Go back | Detected | Go back |
| X-13 | Powell Creek | Not tested | Not tested | Lab to run | Go back | Lab to run | Lab to run | Lab to run | Not tested | Lab to run | Go back |
| X-14 | Muddlety Creek, Rt 19 pull-off | Not detected | Not detected | Not tested | Detected | Not tested | Not tested | Not tested | Signal open | Not detected | Not tested |
| X-15 | McMillion Creek | Detected | Go back | Not tested | Not detected | Not tested | Not tested | Not tested | Not detected | Not detected | Not tested |
| X-16 | Gauley River, lower bar | Not detected | Detected | Not tested | Not detected | Not tested | Not tested | Not tested | Detected | Detected | Not tested |
| X-17 | Enoch Branch | Not detected | Not detected | Not tested | Signal open | Not tested | Not tested | Not tested | Not detected | Not detected | Not tested |
| X-18 | Hominy Creek, CR 20/4 | Detected, see note | Detected, see note | Not tested | Lab to run | Not tested | Not tested | Not tested | Not detected | Not detected | Not tested |
| X-19 | Grassy Creek | Signal open | Detected | Not tested | Go back | Not tested | Not tested | Not tested | Not detected | Not detected | Not tested |
| X-20 | Deer Creek, landowner gate | Not detected | Not detected | Not tested | Go back | Not tested | Not tested | Not tested | Detected | Not detected | Not tested |
| X-21 | Brushy Meadow Creek | Go back | Go back | Not tested | Detected | Not tested | Not tested | Not tested | Go back | Go back | Not tested |
| X-22 | Cherry River, below Fenwick | Detected | Not detected | Not tested | Not detected | Not tested | Not tested | Not tested | Detected | Not detected | Not tested |
|   | Count of cells |   |   |   |   |   |   |   |   |   |   |
|   | Detected | 24 |   |   |   |   |   |   |   |   |   |
|   | Not detected | 68 |   |   |   |   |   |   |   |   |   |
|   | Signal open | 6 |   |   |   |   |   |   |   |   |   |
|   | Go back | 27 |   |   |   |   |   |   |   |   |   |
|   | Lab to run | 13 |   |   |   |   |   |   |   |   |   |
|   | Not tested | 82 |   |   |   |   |   |   |   |   |   |
|   | All cells | 220 |   |   |   |   |   |   |   |   |   |

**Sheet: Detail check**

| Every crossing and every target, with the reason |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 220 rows, 22 crossings by 10 targets. Filter "Not obvious" = Y for the ones most likely to trip a build. "Today" is what version 3.8 shows now. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Crossing | Target | Grid says | Today | Change? | Not obvious | Why | What settles it | Sampled | Samples | Assay | Smallest amount, copies/L | Amount found, copies/L | Printout says | Printout remark |
| X-01 | Buffalo Creek, CR 11/2 ford | Candy darter | Not tested | INV | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-01 | Buffalo Creek, CR 11/2 ford | Variegate darter | Not tested | INV | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-01 | Buffalo Creek, CR 11/2 ford | Diamond darter | Not detected | INV | changes |   | Three good bottles on 15 Apr 2026, in season, nothing amplified. |   | 15 Apr 2026 | 3 of 3 valid | DDAR-v1 | 210 |   | Not detected |   |
| X-01 | Buffalo Creek, CR 11/2 ford | Eastern hellbender | Lab to run | INV | changes | Y | 15 Sep 2025 was in season but bottle B was inhibited and the 1:5 rerun was never done. 15 Apr 2026 was out of season. If the rerun passes with nothing amplified, this becomes Not detected with no new visit. If it fails or the extract is gone, it becomes Go back, 15 Aug to 15 Oct. | Lab: dilute and rerun bottle B, Sep 2025. | 15 Sep 2025 | 2 of 3 valid | HELL-v2 |   |   | No result yet | One sample inhibited, dilution rerun pending. 15 Apr out of season. |
| X-01 | Buffalo Creek, CR 11/2 ford | Clubshell | Not detected | INV | changes | Y | Three good bottles on 15 Apr 2026, in season, nothing amplified. 15 Apr is the first day of the mussel window and counts. qc\_flag is FAIL only because the batch blank was contaminated for candy darter, which was not asked for here. |   | 15 Apr 2026 | 3 of 3 valid | CLUB-v1 | 290 |   | Not detected |   |
| X-01 | Buffalo Creek, CR 11/2 ford | Rayed bean | Not detected | INV | changes | Y | Three good bottles on 15 Apr 2026, in season, nothing amplified. 15 Apr is the first day of the mussel window and counts. |   | 15 Apr 2026 | 3 of 3 valid | RAYB-v2 | 210 |   | Not detected |   |
| X-01 | Buffalo Creek, CR 11/2 ford | Snuffbox | Not detected | INV | changes | Y | Three good bottles on 15 Apr 2026, in season, nothing amplified. 15 Apr is the first day of the mussel window and counts. |   | 15 Apr 2026 | 3 of 3 valid | SNUF-v1 | 210 |   | Not detected |   |
| X-01 | Buffalo Creek, CR 11/2 ford | Brook trout | Not tested | INV | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-01 | Buffalo Creek, CR 11/2 ford | Rusty crayfish | Not detected | INV | changes |   | Three good bottles on 15 Apr 2026, in season, nothing amplified. |   | 15 Apr 2026 | 3 of 3 valid | RUST-v1 | 210 |   | Not detected |   |
| X-01 | Buffalo Creek, CR 11/2 ford | Zebra mussel | Lab to run | INV | changes | Y | Same bottle B as hellbender: inhibited 15 Sep 2025, never rerun. 15 Apr 2026 was before 1 Jun. | Lab: dilute and rerun bottle B, Sep 2025. | 15 Sep 2025 | 2 of 3 valid | ZEBR-v1 |   |   | No result yet | One sample inhibited, dilution rerun pending. 15 Apr out of season. |
| X-02 | Lilly Fork, gas well road | Candy darter | Not tested | NEG | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-02 | Lilly Fork, gas well road | Variegate darter | Not tested | NEG | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-02 | Lilly Fork, gas well road | Diamond darter | Go back | NEG | changes |   | 15 Sep 2025 was out of season (15 Mar to 30 Jun). | Field: 3 bottles by 30 Jun 2026. | 15 Sep 2025 | 3 of 3 valid | DDAR-v1 |   |   | No result yet | 15 Sep out of season. Revisit needed by 30 Jun 2026. |
| X-02 | Lilly Fork, gas well road | Eastern hellbender | Not detected | NEG | same |   | Three good bottles on 15 Sep 2025, in season, nothing amplified. |   | 15 Sep 2025 | 3 of 3 valid | HELL-v2 | 160 |   | Not detected |   |
| X-02 | Lilly Fork, gas well road | Clubshell | Not detected | NEG | same |   | Three good bottles on 15 Sep 2025, in season, nothing amplified. |   | 15 Sep 2025 | 3 of 3 valid | CLUB-v1 | 210 |   | Not detected |   |
| X-02 | Lilly Fork, gas well road | Rayed bean | Signal open | POS | changes | Y | Bottle A, 15 Sep 2025: 5 of 8 wells, but on RAYB-v1, which also picks up rainbow mussel. The v2 retest has not been done because the extract has not been found (RB-678). Not a detection and not a non-detect. Today's grid says POS. | Lab: retest bottle A on RAYB-v2. | 15 Sep 2025 | 1 of 3 in doubt | RAYB-v1 |   |   | Not confirmed | One sample positive on RAYB-v1, which also picks up rainbow mussel. Retest on v2 pending. |
| X-02 | Lilly Fork, gas well road | Snuffbox | Not detected | NEG | same |   | Three good bottles on 15 Sep 2025, in season, nothing amplified. |   | 15 Sep 2025 | 3 of 3 valid | SNUF-v1 | 160 |   | Not detected |   |
| X-02 | Lilly Fork, gas well road | Brook trout | Not tested | NEG | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-02 | Lilly Fork, gas well road | Rusty crayfish | Not detected | NEG | same |   | Three good bottles on 15 Sep 2025, in season, nothing amplified. |   | 15 Sep 2025 | 3 of 3 valid | RUST-v1 | 160 |   | Not detected |   |
| X-02 | Lilly Fork, gas well road | Zebra mussel | Not detected | NEG | same |   | Three good bottles on 15 Sep 2025, in season, nothing amplified. |   | 15 Sep 2025 | 3 of 3 valid | ZEBR-v1 | 160 |   | Not detected |   |
| X-03 | Robinson Fork | Candy darter | Not tested | NEG | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-03 | Robinson Fork | Variegate darter | Not tested | NEG | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-03 | Robinson Fork | Diamond darter | Not detected | NEG | same |   | Three good bottles on 14 Apr 2026, in season, nothing amplified. |   | 14 Apr 2026 | 3 of 3 valid | DDAR-v1 | 150 |   | Not detected |   |
| X-03 | Robinson Fork | Eastern hellbender | Go back | NEG | changes |   | 14 Apr 2026 was out of season (15 Aug to 15 Oct). | Field: 3 bottles 15 Aug to 15 Oct 2026. | 14 Apr 2026 | 3 of 3 valid | HELL-v2 |   |   | No result yet | 14 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026. |
| X-03 | Robinson Fork | Clubshell | Go back | NEG | changes | Y | Sampled 14 Apr 2026, one day before the window opens on 15 Apr. | Field: 3 bottles 15 Aug to 15 Oct 2026. | 14 Apr 2026 | 3 of 3 valid | CLUB-v1 |   |   | No result yet | 14 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026. |
| X-03 | Robinson Fork | Rayed bean | Go back | NEG | changes | Y | Sampled 14 Apr 2026, one day before the window opens on 15 Apr. | Field: 3 bottles 15 Aug to 15 Oct 2026. | 14 Apr 2026 | 3 of 3 valid | RAYB-v2 |   |   | No result yet | 14 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026. |
| X-03 | Robinson Fork | Snuffbox | Go back | NEG | changes | Y | Sampled 14 Apr 2026, one day before the window opens on 15 Apr. | Field: 3 bottles 15 Aug to 15 Oct 2026. | 14 Apr 2026 | 3 of 3 valid | SNUF-v1 |   |   | No result yet | 14 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026. |
| X-03 | Robinson Fork | Brook trout | Not tested | NEG | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-03 | Robinson Fork | Rusty crayfish | Not detected | NEG | same |   | Three good bottles on 14 Apr 2026, in season, nothing amplified. |   | 14 Apr 2026 | 3 of 3 valid | RUST-v1 | 150 |   | Not detected |   |
| X-03 | Robinson Fork | Zebra mussel | Go back | NEG | changes |   | 14 Apr 2026 was out of season (1 Jun to 15 Oct). | Field: 3 bottles 15 Aug to 15 Oct 2026. | 14 Apr 2026 | 3 of 3 valid | ZEBR-v1 |   |   | No result yet | 14 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026. |
| X-04 | Strange Creek, below church | Candy darter | Not tested | NEG | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-04 | Strange Creek, below church | Variegate darter | Not tested | NEG | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-04 | Strange Creek, below church | Diamond darter | Not detected | NEG | same |   | Three good bottles on 14 Apr 2026, in season, nothing amplified. |   | 14 Apr 2026 | 3 of 3 valid | DDAR-v1 | 200 |   | Not detected |   |
| X-04 | Strange Creek, below church | Eastern hellbender | Not detected | NEG | same |   | Three good bottles on 15 Sep 2025, in season, nothing amplified. |   | 15 Sep 2025 | 3 of 3 valid | HELL-v2 | 170 |   | Not detected |   |
| X-04 | Strange Creek, below church | Clubshell | Signal open | NEG | changes | Y | Bottle B, 15 Sep 2025: 1 of 8 wells, then 0 of 8 on the repeat. 1 of 16 is an unconfirmed signal. It stays open until QA closes it in writing (SOP 5.2). The April visit found nothing, but that does not close it, and it was out of season anyway. | QA: close out bottle B, clubshell, in writing. | 15 Sep 2025 | 1 of 3 in doubt | CLUB-v1 |   |   | Not confirmed | 1 of 16 wells in one sample. Below the 3-well rule. Under QA review. |
| X-04 | Strange Creek, below church | Rayed bean | Not detected | NEG | same | Y | Three good bottles on 15 Sep 2025, in season, nothing amplified. Run on RAYB-v1, since retired. The v1 fault is false positives, so a v1 non-detect stands. The 14 Apr 2026 visit (v2) was one day before the window. |   | 15 Sep 2025 | 3 of 3 valid | RAYB-v1 | 220 |   | Not detected | RAYB-v1 retired 31 Dec 2025; its non-detects stand. |
| X-04 | Strange Creek, below church | Snuffbox | Not detected | NEG | same | Y | Three good bottles on 15 Sep 2025, in season, nothing amplified. The 14 Apr 2026 visit was one day before the window and is not used. |   | 15 Sep 2025 | 3 of 3 valid | SNUF-v1 | 170 |   | Not detected |   |
| X-04 | Strange Creek, below church | Brook trout | Not tested | NEG | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-04 | Strange Creek, below church | Rusty crayfish | Detected | POS | same |   | Bottles A, B and C on 15 Sep 2025 (8 of 8, 8 of 8 and 8 of 8 wells); bottle A on 14 Apr 2026 (6 of 8 wells). |   | 15 Sep 2025; 14 Apr 2026 | 3 of 3 positive; 1 of 3 positive | RUST-v1 |   | Apr 2026: 1,200; Sep 2025: 4,400 to 6,700 | DETECTED |   |
| X-04 | Strange Creek, below church | Zebra mussel | Not detected | NEG | same |   | Three good bottles on 15 Sep 2025, in season, nothing amplified. |   | 15 Sep 2025 | 3 of 3 valid | ZEBR-v1 | 170 |   | Not detected |   |
| X-05 | Elk River mainstem | Candy darter | Not tested | INV | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-05 | Elk River mainstem | Variegate darter | Not tested | INV | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-05 | Elk River mainstem | Diamond darter | Detected | INV | changes | Y | Bottles A and B on 15 Apr 2026 (5 of 8 and 6 of 8 wells). qc\_flag is FAIL because the batch blank was contaminated for candy darter. That does not touch this assay. |   | 15 Apr 2026 | 2 of 3 positive | DDAR-v1 |   | Apr 2026: 750 to 970 | DETECTED |   |
| X-05 | Elk River mainstem | Eastern hellbender | Not detected | INV | changes |   | Three good bottles on 15 Sep 2025, in season, nothing amplified. |   | 15 Sep 2025 | 3 of 3 valid | HELL-v2 | 150 |   | Not detected |   |
| X-05 | Elk River mainstem | Clubshell | Detected | INV | changes | Y | Bottles A and C on 15 Sep 2025 (6 of 8 and 5 of 8 wells). The April visit found nothing, which does not undo it. |   | 15 Sep 2025 | 2 of 3 positive | CLUB-v1 |   | Sep 2025: 640 to 810 | DETECTED |   |
| X-05 | Elk River mainstem | Rayed bean | Detected | INV | changes | Y | Bottles A and B on 15 Sep 2025 (5 of 8 and 4 of 8 wells). v1 positives in A and B both came up again on RAYB-v2 (11 Feb 2026). The v2 plate carried no trip or extraction blank; both were clean on v1. |   | 15 Sep 2025 | 2 of 3 positive | RAYB-v2 |   | Sep 2025: under 500 to 710 | DETECTED | Confirmed on RAYB-v2, 11 Feb 2026. |
| X-05 | Elk River mainstem | Snuffbox | Detected | INV | changes | Y | Bottle B on 15 Sep 2025 (5 of 8 wells). The April visit found nothing, which does not undo it. |   | 15 Sep 2025 | 1 of 3 positive | SNUF-v1 |   | Sep 2025: 570 | DETECTED |   |
| X-05 | Elk River mainstem | Brook trout | Not tested | INV | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-05 | Elk River mainstem | Rusty crayfish | Not detected | INV | changes |   | Three good bottles on 15 Apr 2026, in season, nothing amplified. |   | 15 Apr 2026 | 3 of 3 valid | RUST-v1 | 200 |   | Not detected |   |
| X-05 | Elk River mainstem | Zebra mussel | Detected | INV | changes |   | Bottles A, B and C on 15 Sep 2025 (8 of 8, 8 of 8 and 8 of 8 wells). |   | 15 Sep 2025 | 3 of 3 positive | ZEBR-v1 |   | Sep 2025: 9,400 to 12,000 | DETECTED |   |
| X-06 | Duck Creek | Candy darter | Not tested | INV | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-06 | Duck Creek | Variegate darter | Not tested | INV | changes |   | Not on the work order for this crossing (crossing.targets\_requested). Never run. |   |   |   |   |   |   |   |   |
| X-06 | Duck Creek | Diamond darter | Go back | INV | changes |   | 16 Sep 2025 was out of season (15 Mar to 30 Jun), and bottle C still inhibited after 1:5 dilution. | Field: 3 bottles by 30 Jun 2026. | 16 Sep 2025 | 2 of 3 valid | DDAR-v1 |   |   | No result yet | 16 Sep out of season. Revisit needed by 30 Jun 2026. |
| X-06 | Duck Creek | Eastern hellbender | Go back | INV | changes |   | 16 Sep 2025: bottle C still inhibited after 1:5 dilution. | Field: 3 bottles 15 Aug to 15 Oct 2026. | 16 Sep 2025 | 2 of 3 valid | HELL-v2 |   |   | No result yet | Sample C still inhibited after 1:5 dilution. Revisit needed 15 Aug to 15 Oct 2026. |
| X-06 | Duck Creek | Clubshell | Detected | INV | changes | Y | Bottle A on 16 Sep 2025 (4 of 8 wells). The bottle was inhibited (control 2.9 cycles late). Inhibition can hide DNA but cannot make it, so the detection stands (SOP 5.1). |   | 16 Sep 2025 | 1 of 3 positive | CLUB-v1 |   | Sep 2025: under 600 | DETECTED | Sample inhibited; detection stands. |
| X-06 | Duck Creek | Rayed bean | Go back | INV | changes |   | 16 Sep 2025: bottle C still inhibited after 1:5 dilution. | Field: 3 bottles by 30 Jun 2026. | 16 Sep 2025 | 2 of 3 valid | RAYB-v1 |   |   | No result yet | Sample C still inhibited after 1:5 dilution. Revisit needed by 30 Jun 2026. |
| X-06 | Duck Creek | Snuffbox | Go back | INV | changes |   | 16 Sep 2025: bottle C still inhibited after 1:5 dilution. | Field: 3 bottles by 30 Jun 2026. | 16 Sep 2025 | 2 of 3 valid | SNUF-v1 |   |   | No result yet | Sample C still inhibited after 1:5 dilution. Revisit needed by 30 Jun 2026. |

… (163 more rows in the original file)

**Sheet: Row check**

| The to-do text on the grid and the line the client sees |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Left side: staff grid. Right side, from "Client: survey work" on: exactly what Christopher Perez gets. |   |   |   |   |   |   |   |   |
| ID | Crossing | Grid: what is left to do | Which targets each visit is for (staff only) | Client: survey work | Client: visited so far | Client: next visit | Client: waiting on | Client: other species found |
| X-01 | Buffalo Creek, CR 11/2 ford | Lab: dilute and rerun bottle B, Sep 2025 |   | Lab work to finish | 15 Sep 2025, 15 Apr 2026 | None planned | Lab | None reported yet |
| X-02 | Lilly Fork, gas well road | Go back by 30 Jun, 3 bottles<br>Lab: retest bottle A on RAYB-v2<br>Road was out in April, check first | by 30 Jun: Diamond darter | Visit needed | 15 Sep 2025 | By 30 Jun | Crew visit | None reported yet |
| X-03 | Robinson Fork | Go back 15 Aug to 15 Oct, 3 bottles | 15 Aug to 15 Oct: Eastern hellbender, Clubshell, Rayed bean, Snuffbox, Zebra mussel | Visit needed | 14 Apr 2026 | 15 Aug to 15 Oct | Crew visit | None reported yet |
| X-04 | Strange Creek, below church | QA: close out bottle B, clubshell, in writing |   | Lab work to finish | 15 Sep 2025, 14 Apr 2026 | None planned | Lab | Rusty crayfish so far |
| X-05 | Elk River mainstem | Nothing left |   | Finished | 15 Sep 2025, 15 Apr 2026 | None | Nothing | Zebra mussel |
| X-06 | Duck Creek | Go back twice, 3 bottles each:<br>by 30 Jun, then 15 Aug to 15 Oct<br>Road was out in April, check first | by 30 Jun: Diamond darter, Rayed bean, Snuffbox, Rusty crayfish<br>15 Aug to 15 Oct: Eastern hellbender, Zebra mussel | Visit needed | 16 Sep 2025 | By 30 Jun and 15 Aug to 15 Oct | Crew visit | None reported yet |
| X-07 | Big Run at the old tipple | Lab: diamond darter plate, 8 May |   | Lab work to finish | 16 Sep 2025, 16 Apr 2026 | None planned | Lab | Rusty crayfish so far |
| X-08 | Little Otter Creek | Lab: diamond darter plate, 8 May |   | Lab work to finish | 16 Sep 2025, 16 Apr 2026 | None planned | Lab | None reported yet |
| X-09 | Birch River, CR 1 bridge | Lab: diamond darter plate, 8 May |   | Lab work to finish | 16 Sep 2025, 16 Apr 2026 | None planned | Lab | None reported yet |
| X-10 | Little Birch River | Lab: diamond darter plate, 8 May |   | Lab work to finish | 17 Sep 2025, 16 Apr 2026 | None planned | Lab | None reported yet |
| X-11 | Anthony Creek | Lab: diamond darter plate, 8 May |   | Lab work to finish | 17 Sep 2025, 16 Apr 2026 | None planned | Lab | Brook trout so far |
| X-12 | Skyles Creek, upper | Go back twice, 3 bottles each:<br>by 30 Jun, then 15 Aug to 15 Oct | by 30 Jun: Diamond darter, Clubshell, Rayed bean, Snuffbox, Brook trout<br>15 Aug to 15 Oct: Eastern hellbender, Zebra mussel | Visit needed | 17 Sep 2025 | By 30 Jun and 15 Aug to 15 Oct | Crew visit | Rusty crayfish so far |
| X-13 | Powell Creek | Go back 15 Aug to 15 Oct, 3 bottles<br>Lab: diamond darter plate, 8 May; dilute and rerun bottle B, Apr 2026 | 15 Aug to 15 Oct: Eastern hellbender, Zebra mussel | Visit needed | 17 Apr 2026 | 15 Aug to 15 Oct | Crew visit | None reported yet |
| X-14 | Muddlety Creek, Rt 19 pull-off | Lab: rerun bottle A on a new plate, brook trout |   | Lab work to finish | 17 Sep 2025, 13 Apr 2026 | None planned | Lab | None reported yet |
| X-15 | McMillion Creek | Go back by 30 Jun, 3 bottles | by 30 Jun: Variegate darter | Visit needed | 17 Sep 2025 | By 30 Jun | Crew visit | None reported yet |
| X-16 | Gauley River, lower bar | Nothing left |   | Finished | 18 Sep 2025, 13 Apr 2026 | None | Nothing | Variegate darter, brook trout, rusty crayfish |
| X-17 | Enoch Branch | Lab: 8 more wells, bottle C, hellbender |   | Lab work to finish | 18 Sep 2025, 13 Apr 2026 | None planned | Lab | None reported yet |
| X-18 | Hominy Creek, CR 20/4 | Lab: dilute and rerun bottle C, Sep 2025 |   | Lab work to finish | 18 Sep 2025, 14 Apr 2026 | None planned | Lab | Variegate darter so far |
| X-19 | Grassy Creek | Go back 15 Aug to 15 Oct, 3 bottles<br>Lab: extract stored half of bottle C, candy darter | 15 Aug to 15 Oct: Eastern hellbender | Visit needed | 18 Sep 2025, 14 Apr 2026 | 15 Aug to 15 Oct | Crew visit | Variegate darter so far |
| X-20 | Deer Creek, landowner gate | Go back 15 Aug to 15 Oct, 3 bottles | 15 Aug to 15 Oct: Eastern hellbender | Visit needed | 15 Apr 2026 | 15 Aug to 15 Oct | Crew visit | Brook trout so far |
| X-21 | Brushy Meadow Creek | Go back by 30 Jun, 3 bottles<br>No landowner access since Feb | by 30 Jun: Candy darter, Variegate darter, Brook trout, Rusty crayfish | Visit needed | 19 Sep 2025 | By 30 Jun | Landowner | None reported yet |
| X-22 | Cherry River, below Fenwick | Nothing left |   | Finished | 19 Sep 2025, 15 Apr 2026 | None | Nothing | Brook trout |

… (1 more sheets in the original file: Bottle check)

## note.docx

[Open the file](output/note.docx) · Word document, 38 KB

#### RiffleBase results screens: what we are building

To: Donna Marquez, David Clark, Judith Petrov. 7 May 2026. Staff only: names protected species by crossing.

We build one status rule and put it behind the grid, the crossing page, the evidence panel, the agency printout, the client login and the Excel button. That is **15.5 of Brian's 16 days** before the 12 June freeze. The map, the go / no-go light and four other requests are not in it.

On Cutlip, today's grid shows only 6 of our 24 detections. It marks 3 of the others NEG and 15 INV. It also says NEG in 24 places where we have no answer yet. The new grid says what we know, and what is left to do.

##### Three things that cannot wait for the build

- **Judith: switch the client login off now.** It says "withheld" only where we found something. Chris Perez worked that out on 9 April and read us the list of crossings. I read that as a disclosure under agreement 2024-031. Section 5.2 gives us five working days to tell the Cooperative, and they have passed. That notice is your call.

- **David: five crossings need a crew by 30 June,** or their darter answer waits until March 2027: X-02, X-06, X-12, X-15 and X-21. X-21 has no landowner access. Six need a crew from 15 August to 15 October. Only X-05, X-16 and X-22 have nothing left.

- **David: please do not tell Chris a crossing is clear for June.** Not detected is a survey result. Clearance comes from the agencies.

##### What Brian builds, in this order (days)

| Status rule, judged species by species | 3.0 | Agency printout                     | 1.5 |
|----------------------------------------|-----|-------------------------------------|-----|
| Client login, rebuilt on the server    | 2.5 | Crossing page                       | 2.5 |
| Project grid                           | 3.0 | "How do we know" panel              | 2.0 |
| Excel export, with the result in words | 1.0 | Spare: two new fields, final checks | 0.5 |

If he runs late, the panel moves to January. The wrong answers and the leak get fixed either way. The Excel export is in because February's near miss came out of it.

##### Who is not getting what they asked for

- **David, map:** no. It costs 5 days. Use the GIS group's web map at the kickoff, crossings only, no species.

- **David, go / no-go light:** no. It is half a day to build, but people would build on it, and a red light tells Cutlip there is a protected species at that crossing.

- **David, all 22 on one screen:** no. Gloves need rows 56 pixels high, so nine fit. A strip at the top sums up all 22 without scrolling, and full names are in.

- **David, red and green:** no. Walter cannot tell them apart, the copier cannot either, and green reads as "go".

- **Judith, one QC flag:** no. The flag fails a bottle for every species when one control fails for one. Nine of the 24 detections rest only on failed bottles, hellbender at X-09 among them. You do get this: a bottle that fails for a species shows the reason and no amount. The lab panel still lists its raw run. It is still one rule, judged per species.

- **Chris Perez:** visit dates and what we are waiting on, but no protected species, not even by watershed. Cherry River has one crossing, so the watershed gives it away. This is Judith's rule until Form C is accepted.

- **Brian, reskin the client login:** no. The full rows would still reach Cutlip's laptop. It takes 2.5 days, not 0.5.

- **January at the earliest:** offline copy (Patrick: carry the printout), trend chart (Walter), saved filters (Thuy), email alerts (Nick).

##### What I need from you

**Judith and Nick, by 14 May:** does a contaminated blank also cancel a bottle where nothing amplified? I read SOP 5.3 as no. If yes, three Not detected cells go back to the lab. **Nick:** was half of each filter extracted in 2025, or all of it? If all, the 2025 amounts halve. Both are on the first tab of display_rules.xlsx.

## screens.pdf

[Open the file](output/screens.pdf) · PDF, 231 KB

```
--- page 1 of 15 ---
RiffleBase   CGT-1804 Cutlip Gas Transmission   Project grid
Jobs
Grid
Crossing
Sample
Result
Plate
Assay
Export
5
Send a crew by 30 Jun
X-02, X-06, X-12, X-15, X-21
6
Send a crew 15 Aug to 15 Oct
X-03, X-06, X-12, X-13, X-19, X-20
13
Lab or QA has work to do
X-01, X-02, X-04, X-07 to X-11, X-13, X-14, X-17 to X-19
3
Nothing left
X-05, X-16, X-22
Crossing
What is left to do
Candy
darter
Variegate
darter
Diamond
darter
Eastern
hellbender Clubshell
Rayed
bean
Snuffbox
Brook
trout
Rusty
crayfish
Zebra
mussel
Buffalo Creek, CR 11/2 ford
X-01
Lab: dilute and rerun bottle B, Sep
2025
Not
tested
Not
tested
Not
detected
Lab
to run
Not
detected
Not
detected
Not
detected
Not
tested
Not
detected
Lab
to run
Lilly Fork, gas well road
X-02
Go back by 30 Jun, 3 bottles
Lab: retest bottle A on RAYB-v2
Road was out in April, check first
Not
tested
Not
tested
Go back
Not
detected
Not
detected
Signal
open
Not
detected
Not
tested
Not
detected
Not
detected
Robinson Fork
X-03
Go back 15 Aug to 15 Oct, 3 bottles
Not
tested
Not
tested
Not
detected
Go back
Go back
Go back
Go back
Not
tested
Not
detected
Go back
Strange Creek, below church
X-04
QA: close out bottle B, clubshell, in
writing
Not
tested
Not
tested
Not
detected
Not
detected
Signal
open
Not
detected
Not
detected
Not
tested
Detected
Not
detected
Elk River mainstem
X-05
Nothing left
Not
tested
Not
tested
Detected
Not
detected
Detected Detected Detected
Not
tested
Not
detected
Detected
Duck Creek
X-06
Go back twice, 3 bottles each:
by 30 Jun, then 15 Aug to 15 Oct
Road was out in April, check first
Not
tested
Not
tested
Go back
Go back
Detected
Go back
Go back
Not
tested
Go back
Go back
Big Run at the old tipple
X-07
Lab: diamond darter plate, 8 May
Not
tested
Not
tested
Lab
to run
Not
detected
Not
detected
Not
detected
Not
detected
Not
tested
Detected
Not
detected
Little Otter Creek
X-08
Lab: diamond darter plate, 8 May
Not
tested
Not
tested
Lab
to run
Not
detected
Not
detected
Not
detected
Detected
Not
tested
Not
detected
Not
detected
Birch River, CR 1 bridge
X-09
Lab: diamond darter plate, 8 May
Not
tested
Not
tested
Lab
to run
Detected
Not
detected
Not
detected
Not
detected
Not
tested
Not
detected
Not
detected
Little Birch River
X 10
Lab: diamond darter plate, 8 May
Not
t
t d
Not
t
t d
Lab
t
Not
d t
t d
Not
d t
t d
Not
d t
t d
Not
d t
t d
Not
t
t d
Not
d t
t d
Not
d t
t d
Not detected means in season, good bottles, nothing found. It is not clearance to build.
Signal open means something amplified that cannot be counted yet.   
 Restricted species: never tell a client which crossing.
9 of 22 crossings showing,
swipe up for the rest
user: dclark
role: STAFF
Data as of 6 May 2026, 07:10
Staff only. Do not forward outside the company.

--- page 2 of 15 ---
RiffleBase   CGT-1804 Cutlip Gas Transmission   Project grid
Jobs
Grid
Crossing
Sample
Result
Plate
Assay
Export
5
Send a crew by 30 Jun
X-02, X-06, X-12, X-15, X-21
6
Send a crew 15 Aug to 15 Oct
X-03, X-06, X-12, X-13, X-19, X-20
13
Lab or QA has work to do
X-01, X-02, X-04, X-07 to X-11, X-13, X-14, X-17 to X-19
3
Nothing left
X-05, X-16, X-22
Crossing
What is left to do
Candy
darter
Variegate
darter
Diamond
darter
Eastern
hellbender Clubshell
Rayed
bean
Snuffbox
Brook
trout
Rusty
crayfish
Zebra
mussel
Little Birch River
X-10
Lab: diamond darter plate, 8 May
Not
tested
Not
tested
Lab
to run
Not
detected
Not
detected
Not
detected
Not
detected
Not
tested
Not
detected
Not
detected
Anthony Creek
X-11
Lab: diamond darter plate, 8 May
Not
tested
Not
tested
Lab
to run
Not
detected
Not
detected
Not
detected
Not
detected
Detected
Not
detected
Not
detected
Skyles Creek, upper
X-12
Go back twice, 3 bottles each:
by 30 Jun, then 15 Aug to 15 Oct
Not
tested
Not
tested
Go back
Go back
Go back
Go back
Signal
open
Go back
Detected
Go back
Powell Creek
X-13
Go back 15 Aug to 15 Oct, 3 bottles
Lab: diamond darter plate, 8 May;
dilute and rerun bottle B, Apr 2026
Not
tested
Not
tested
Lab
to run
Go back
Lab
to run
Lab
to run
Lab
to run
Not
tested
Lab
to run
Go back
Muddlety Creek, Rt 19 pull-off
X-14
Lab: rerun bottle A on a new plate,
brook trout
Not
detected
Not
detected
Not
tested
Detected
Not
tested
Not
tested
Not
tested
Signal
open
Not
detected
Not
tested
McMillion Creek
X-15
Go back by 30 Jun, 3 bottles
Detected
Go back
Not
tested
Not
detected
Not
tested
Not
tested
Not
tested
Not
detected
Not
detected
Not
tested
Gauley River, lower bar
X-16
Nothing left
Not
detected
Detected
Not
tested
Not
detected
Not
tested
Not
tested
Not
tested
Detected Detected
Not
tested
Enoch Branch
X-17
Lab: 8 more wells, bottle C, hellbender
Not
detected
Not
detected
Not
tested
Signal
open
Not
tested
Not
tested
Not
tested
Not
detected
Not
detected
Not
tested
Hominy Creek, CR 20/4
X-18
Lab: dilute and rerun bottle C, Sep
2025
Detected
see note
Detected
see note
Not
tested
Lab
to run
Not
tested
Not
tested
Not
tested
Not
detected
Not
detected
Not
tested
Grassy Creek
X 19
Go back 15 Aug to 15 Oct, 3 bottles
Lab: extract stored half of bottle C,
Signal
Detected
Not
t
t d
Go back
Not
t
t d
Not
t
t d
Not
t
t d
Not
d t
t d
Not
d t
t d
Not
t
t d
Not detected means in season, good bottles, nothing found. It is not clearance to build.
Signal open means something amplified that cannot be counted yet.   
 Restricted species: never tell a client which crossing.
9 of 22 crossings showing,
swipe for the rest
user: dclark
role: STAFF
Data as of 6 May 2026, 07:10
Staff only. Do not forward outside the company.

--- page 3 of 15 ---
RiffleBase   CGT-1804 Cutlip Gas Transmission   Project grid
Jobs
Grid
Crossing
Sample
Result
Plate
Assay
Export
5
Send a crew by 30 Jun
X-02, X-06, X-12, X-15, X-21
6
Send a crew 15 Aug to 15 Oct
X-03, X-06, X-12, X-13, X-19, X-20
13
Lab or QA has work to do
X-01, X-02, X-04, X-07 to X-11, X-13, X-14, X-17 to X-19
3
Nothing left
X-05, X-16, X-22
Crossing
What is left to do
Candy
darter
Variegate
darter
Diamond
darter
Eastern
hellbender Clubshell
Rayed
bean
Snuffbox
Brook
trout
Rusty
crayfish
Zebra
mussel
Powell Creek
X-13
Lab: diamond darter plate, 8 May;
dilute and rerun bottle B, Apr 2026
Not
tested
Not
tested
Lab
to run
Go back
Lab
to run
Lab
to run
Lab
to run
Not
tested
Lab
to run
Go back
Muddlety Creek, Rt 19 pull-off
X-14
Lab: rerun bottle A on a new plate,
brook trout
Not
detected
Not
detected
Not
tested
Detected
Not
tested
Not
tested
Not
tested
Signal
open
Not
detected
Not
tested
McMillion Creek
X-15
Go back by 30 Jun, 3 bottles
Detected
Go back
Not
tested
Not
detected
Not
tested
Not
tested
Not
tested
Not
detected
Not
detected
Not
tested
Gauley River, lower bar
X-16
Nothing left
Not
detected
Detected
Not
tested
Not
detected
Not
tested
Not
tested
Not
tested
Detected Detected
Not
tested
Enoch Branch
X-17
Lab: 8 more wells, bottle C, hellbender
Not
detected
Not
detected
Not
tested
Signal
open
Not
tested
Not
tested
Not
tested
Not
detected
Not
detected
Not
tested
Hominy Creek, CR 20/4
X-18
Lab: dilute and rerun bottle C, Sep
2025
Detected
see note
Detected
see note
Not
tested
Lab
to run
Not
tested
Not
tested
Not
tested
Not
detected
Not
detected
Not
tested
Grassy Creek
X-19
Go back 15 Aug to 15 Oct, 3 bottles
Lab: extract stored half of bottle C,
candy darter
Signal
open
Detected
Not
tested
Go back
Not
tested
Not
tested
Not
tested
Not
detected
Not
detected
Not
tested
Deer Creek, landowner gate
X-20
Go back 15 Aug to 15 Oct, 3 bottles
Not
detected
Not
detected
Not
tested
Go back
Not
tested
Not
tested
Not
tested
Detected
Not
detected
Not
tested
Brushy Meadow Creek
X-21
Go back by 30 Jun, 3 bottles
No landowner access since Feb
Go back
Go back
Not
tested
Detected
Not
tested
Not
tested
Not
tested
Go back
Go back
Not
tested
Cherry River, below Fenwick
X-22
Nothing left
Detected
Not
detected
Not
tested
Not
detected
Not
tested
Not
tested
Not
tested
Detected
Not
detected
Not
tested
Not detected means in season, good bottles, nothing found. It is not clearance to build.
Signal open means something amplified that cannot be counted yet.   
 Restricted species: never tell a client which crossing.
10 of 22 crossings showing,
end of list
user: dclark
role: STAFF
Data as of 6 May 2026, 07:10
Staff only. Do not forward outside the company.

--- page 4 of 15 ---
RiffleBase   CGT-1804 / X-18 Hominy Creek, CR 20/4
Jobs
Grid
Crossing
Sample
Result
Plate
Assay
Export
Hominy Creek, CR 20/4 X-18
Milepost 39.27  |  Nicholas County  |  Hominy Creek watershed (0505000507)  |  38.2219, -80.7546
Back to grid
What is left here: the lab reruns hellbender bottle C from 18 Sep 2025, diluted 1:5. No visit is planned.
If that rerun fails, or the extract is gone: send a crew between 15 Aug and 15 Oct 2026, 3 bottles plus a trip blank.
Target and season
Result
Why
18 Sep 2025
14 Apr 2026
Copies per litre of
stream water
Candy darter
15 Mar to 30 Jun
Detected
Bottle A in April: 6 of 8 wells, clean controls. B
and C are not counted: their extraction blank
was contaminated.
Out of season
A
B
C
1 of 3 detected, 2 held
A
B
C
Apr: 930
›
Variegate darter
15 Mar to 30 Jun
Detected
All three bottles in April, and one in
September.
1 of 3 detected
A
B
C
3 of 3 detected
A
B
C
Apr: 3,100 to 3,700
Sep: 550
›
Eastern hellbender
15 Aug to 15 Oct
Lab to run
September bottle C was inhibited and never
rerun. April was out of season, so it cannot
settle this.
Bottle C inhibited
A
B
C
Out of season
A
B
C
No amount until
this is settled.
›
Brook trout
All year
Not
detected
Three good bottles in April, nothing found.
Bottle C inhibited
A
B
C
Counts as not detected
A
B
C
Would have seen
110 or more.
›
Rusty crayfish
1 Apr to 31 Oct
Not
detected
Three good bottles in April, in season, nothing
found.
Bottle C inhibited
A
B
C
Counts as not detected
A
B
C
Would have seen
160 or more.
›
Note: two darters here. This test reads DNA that passes only from the mother, so a cross between a candy and a variegate darter shows up as one or the other. It cannot tell
you whether the candy darters here are pure. That takes fish in hand or a different DNA test.
detected
good bottle, nothing found
amplified, not counted
cannot be used
Tap a row for how we know. Amounts are not animal counts.
A
A
A
A
user: wwhitfield
role: STAFF
Data as of 6 May 2026, 07:10
Staff only. Do not forward outside the company.

--- page 5 of 15 ---
RiffleBase   CGT-1804 / X-09 / Eastern hellbender
Jobs
Grid
Crossing
Sample
Result
Plate
Assay
Export
How do we know: eastern hellbender at Birch River, CR 1 bridge
X-09  |  Assay HELL-v2  |  Season 15 Aug to 15 Oct  |  SOP-MOL-014 rev 6
Close
Detected
Bottle A from 16 Sep 2025 had hellbender DNA in 5 of 8 wells. 3 is enough, and one bottle is enough.
Amount: at least 1,300 copies per litre of stream water.
Bottle A was inhibited. Inhibition hides DNA, it does not make it. The detection stands and the amount is a minimum.
Nothing was found in B and C. That does not cancel A.
The 16 Apr 2026 visit found nothing. It was out of season, and no later visit undoes a detection.
Visit
Bottle
Litres
Run
Plate
Wells
amplified
Control delay,
cycles
What it counts as
16 Sep 2025
A
0.85
1. First run
Q250927-018
5 of 8
+3.2 inhibited
Detection (3 or more wells)
B
0.90
1. First run
Q250927-018
0 of 8
+4.2 inhibited
Replaced by run 2
2. Rerun, diluted 1:5
Q251007-011
0 of 8
+0.4 OK
Good bottle, nothing found
C
1.00
1. First run
Q250927-018
0 of 8
+0.2 OK
Good bottle, nothing found
16 Apr 2026
A
0.80
1. First run
Q260426-061
0 of 8
+0.6 OK
Out of season, does not count
B
1.00
1. First run
Q260426-061
0 of 8
−0.1 OK
Out of season, does not count
C
1.00
1. First run
Q260426-061
0 of 8
+0.5 OK
Out of season, does not count
Control delay is how late the spiked control came up against the same plate's clean wells. 2.0 cycles or more is inhibited.
Blanks and plate controls
What it covers
Wells amplified
Trip blank 1804-FB-250916-B, extraction blank EX-2509-02-EB
all bottles, 16 Sep 2025
0 of 8 and 0 of 8, clean
Trip blank 1804-FB-260416-A, extraction blank EX-2604-03-EB
all bottles, 16 Apr 2026
0 of 8 and 0 of 8, clean
No-template wells, plate Q250927-018
first runs, September
0 of 8, clean
No-template wells, plate Q251007-011
bottle B rerun
0 of 8, clean
No-template wells, plate Q260426-061
all runs, April
0 of 8, clean
Show Cq values
Pass marks: slope −3.1 to −3.6, R² 0.985 or better, no-template wells 0 of 8. All three plates passed.
user: nmoore
role: STAFF
Data as of 6 May 2026, 07:10
Staff only. Do not forward outside the company.

--- page 6 of 15 ---
RiffleBase   CGT-1804 / X-09 / Eastern hellbender
Jobs
Grid
Crossing
Sample
Result
Plate
Assay
Export
How do we know: eastern hellbender at Birch River, CR 1 bridge
X-09  |  Assay HELL-v2  |  Season 15 Aug to 15 Oct  |  SOP-MOL-014 rev 6
Close
Detected
Bottle A from 16 Sep 2025 had hellbender DNA in 5 of 8 wells. 3 is enough, and one bottle is enough.
Amount: at least 1,300 copies per litre of stream water.
Bottle A was inhibited. Inhibition hides DNA, it does not make it. The detection stands and the amount is a minimum.
Nothing was found in B and C. That does not cancel A.
The 16 Apr 2026 visit found nothing. It was out of season, and no later visit undoes a detection.
Visit
Bottle
Litres
Run
Plate
Wells
amplified
Control delay,
cycles
Mean Cq,
target
Control Cq,
bottle / plate
What it counts as
16 Sep 2025
A
0.85
1. First run
Q250927-018
5 of 8
+3.2 inhibited
32.56
31.68 / 28.46
Detection (3 or more wells)
B
0.90
1. First run
Q250927-018
0 of 8
+4.2 inhibited
none
32.68 / 28.46
Replaced by run 2
2. Rerun, diluted 1:5
Q251007-011
0 of 8
+0.4 OK
none
28.89 / 28.49
Good bottle, nothing found
C
1.00
1. First run
Q250927-018
0 of 8
+0.2 OK
none
28.61 / 28.46
Good bottle, nothing found
16 Apr 2026
A
0.80
1. First run
Q260426-061
0 of 8
+0.6 OK
none
28.77 / 28.14
Out of season, does not count
B
1.00
1. First run
Q260426-061
0 of 8
−0.1 OK
none
28.04 / 28.14
Out of season, does not count
C
1.00
1. First run
Q260426-061
0 of 8
+0.5 OK
none
28.65 / 28.14
Out of season, does not count
Control delay is how late the spiked control came up against the same plate's clean wells. 2.0 cycles or more is inhibited.
Blanks and plate controls
What it covers
Curve slope / R²
Wells amplified
Trip blank 1804-FB-250916-B, extraction blank EX-2509-02-EB
all bottles, 16 Sep 2025
0 of 8 and 0 of 8, clean
Trip blank 1804-FB-260416-A, extraction blank EX-2604-03-EB
all bottles, 16 Apr 2026
0 of 8 and 0 of 8, clean
No-template wells, plate Q250927-018
first runs, September
−3.36 / 0.996
0 of 8, clean
No-template wells, plate Q251007-011
bottle B rerun
−3.29 / 0.994
0 of 8, clean
No-template wells, plate Q260426-061
all runs, April
−3.30 / 0.999
0 of 8, clean
Hide Cq values
Pass marks: slope −3.1 to −3.6, R² 0.985 or better, no-template wells 0 of 8. All three plates passed.
user: nmoore
role: STAFF
Data as of 6 May 2026, 07:10
Staff only. Do not forward outside the company.

--- page 7 of 15 ---
CONTAINS SENSITIVE SPECIES LOCATIONS. Released for agency review only under CAHDC Agreement 2024-031. Do not copy, post or release.
Page 1 of 8
CGT-1804 stream eDNA results | Data as of 6 May 2026, 07:10 | SOP-MOL-014 rev 6 | INTERIM | Not detected does not mean absent.
Stream eDNA survey results, all 22 crossings
Cutlip Gas Transmission pipeline, job CGT-1804. Marrowbone Ecological Consultants, Inc., Charleston, WV.
Interim. 138 results were requested. 92 are final: 24 detected, 68 not detected. 46 are not final: 6 not confirmed, 40 no result yet.
What the results mean
DETECTED
DNA of the species was found in at least one water sample: 3 or more of 8 test wells, or of 16 after a repeat, with clean controls. It stands for the
life of the project.
Not detected
Three valid samples, taken in the species' season, and no well amplified. This is not the same as absent. The table gives the smallest amount of
DNA the test would have picked up.
Not confirmed
Something amplified, but it cannot be reported as a detection or as a non-detect until it is rerun, resampled or reviewed.
No result yet
The samples so far cannot answer the question: out of season, fewer than three valid samples, or laboratory work not finished.
Species, seasons and tests
Species
Scientific name
Season a non-detect needs
Assay version
Crossings tested
Candy darter
Etheostoma osburni
15 Mar to 30 Jun
CDAR-v1
9 of 22
Variegate darter
Etheostoma variatum
15 Mar to 30 Jun
VDAR-v1
9 of 22
Diamond darter
Crystallaria cincotta
15 Mar to 30 Jun
DDAR-v1
13 of 22
Eastern hellbender
Cryptobranchus alleganiensis
15 Aug to 15 Oct
HELL-v2
22 of 22
Clubshell
Pleurobema clava
15 Apr to 15 Oct
CLUB-v1
13 of 22
Rayed bean
Paetulunio fabalis
15 Apr to 15 Oct
RAYB-v1 (retired 31 Dec 2025), RAYB-v2
13 of 22
Snuffbox
Epioblasma triquetra
15 Apr to 15 Oct
SNUF-v1
13 of 22
Brook trout
Salvelinus fontinalis
All year
BRTR-v1
11 of 22
Rusty crayfish
Faxonius rusticus
1 Apr to 31 Oct
RUST-v1
22 of 22
Zebra mussel
Dreissena polymorpha
1 Jun to 15 Oct
ZEBR-v1
13 of 22
Notes
1. Two darters at Hominy Creek (X-18). Both candy and variegate darter DNA were found. The test reads a gene (cytb) that passes only from the mother, so a cross
between the two species shows up as one or the other. This result does not show whether the candy darters there are pure.
2. Smallest amount. Copies of DNA per litre of stream water at which 95 % of test wells would have amplified, for the weakest of the three samples. It is the assay's
detection limit, corrected for dilution, the share of extract and filter tested, and the litres filtered. It assumes half of each filter was extracted (SOP 4.1).
3. Dates. For a result, the table lists the visits it rests on. Other visits may have been made. Three samples were collected on every visit.

--- page 8 of 15 ---
CONTAINS SENSITIVE SPECIES LOCATIONS. Released for agency review only under CAHDC Agreement 2024-031. Do not copy, post or release.
Page 2 of 8
CGT-1804 stream eDNA results | Data as of 6 May 2026, 07:10 | SOP-MOL-014 rev 6 | INTERIM | Not detected does not mean absent.
Species
Result
Sampled
Samples
Assay
Smallest
amount, copies
per L (note 2)
Remarks
X-01  Buffalo Creek, CR 11/2 ford   Milepost 4.12, Clay County. Buffalo Creek (HUC 0505000706). 38.4481, -81.0517
Diamond darter
Not detected
15 Apr 2026
3 of 3 valid
DDAR-v1
210
Eastern hellbender
No result yet
15 Sep 2025
2 of 3 valid
HELL-v2
–
One sample inhibited, dilution rerun pending. 15 Apr out of
season.
Clubshell
Not detected
15 Apr 2026
3 of 3 valid
CLUB-v1
290
Rayed bean
Not detected
15 Apr 2026
3 of 3 valid
RAYB-v2
210
Snuffbox
Not detected
15 Apr 2026
3 of 3 valid
SNUF-v1
210
Rusty crayfish
Not detected
15 Apr 2026
3 of 3 valid
RUST-v1
210
Zebra mussel
No result yet
15 Sep 2025
2 of 3 valid
ZEBR-v1
–
One sample inhibited, dilution rerun pending. 15 Apr out of
season.
X-02  Lilly Fork, gas well road   Milepost 6.87, Clay County. Buffalo Creek (HUC 0505000706). 38.4302, -80.9975
Diamond darter
No result yet
15 Sep 2025
3 of 3 valid
DDAR-v1
–
15 Sep out of season. Revisit needed by 30 Jun 2026.
Eastern hellbender
Not detected
15 Sep 2025
3 of 3 valid
HELL-v2
160
Clubshell
Not detected
15 Sep 2025
3 of 3 valid
CLUB-v1
210
Rayed bean
Not confirmed
15 Sep 2025
1 of 3 in doubt
RAYB-v1
–
One sample positive on RAYB-v1, which also picks up rainbow
mussel. Retest on v2 pending.
Snuffbox
Not detected
15 Sep 2025
3 of 3 valid
SNUF-v1
160
Rusty crayfish
Not detected
15 Sep 2025
3 of 3 valid
RUST-v1
160
Zebra mussel
Not detected
15 Sep 2025
3 of 3 valid
ZEBR-v1
160
X-03  Robinson Fork   Milepost 8.05, Clay County. Buffalo Creek (HUC 0505000706). 38.4377, -80.9712
Diamond darter
Not detected
14 Apr 2026
3 of 3 valid
DDAR-v1
150
Eastern hellbender
No result yet
14 Apr 2026
3 of 3 valid
HELL-v2
–
14 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026.
Clubshell
No result yet
14 Apr 2026
3 of 3 valid
CLUB-v1
–
14 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026.
Rayed bean
No result yet
14 Apr 2026
3 of 3 valid
RAYB-v2
–
14 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026.
Snuffbox
No result yet
14 Apr 2026
3 of 3 valid
SNUF-v1
–
14 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026.
Rusty crayfish
Not detected
14 Apr 2026
3 of 3 valid
RUST-v1
150
Zebra mussel
No result yet
14 Apr 2026
3 of 3 valid
ZEBR-v1
–
14 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026.

--- page 9 of 15 ---
CONTAINS SENSITIVE SPECIES LOCATIONS. Released for agency review only under CAHDC Agreement 2024-031. Do not copy, post or release.
Page 3 of 8
CGT-1804 stream eDNA results | Data as of 6 May 2026, 07:10 | SOP-MOL-014 rev 6 | INTERIM | Not detected does not mean absent.
Species
Result
Sampled
Samples
Assay
Smallest
amount, copies
per L (note 2)
Remarks
X-04  Strange Creek, below church   Milepost 11.60, Clay County. Strange Creek-Elk River (HUC 0505000705). 38.5588, -80.8946
Diamond darter
Not detected
14 Apr 2026
3 of 3 valid
DDAR-v1
200
Eastern hellbender
Not detected
15 Sep 2025
3 of 3 valid
HELL-v2
170
Clubshell
Not confirmed
15 Sep 2025
1 of 3 in doubt
CLUB-v1
–
1 of 16 wells in one sample. Below the 3-well rule. Under QA
review.
Rayed bean
Not detected
15 Sep 2025
3 of 3 valid
RAYB-v1
220
RAYB-v1 retired 31 Dec 2025; its non-detects stand.
Snuffbox
Not detected
15 Sep 2025
3 of 3 valid
SNUF-v1
170
Rusty crayfish
DETECTED
15 Sep 2025
14 Apr 2026
3 of 3 positive
1 of 3 positive
RUST-v1
–
Zebra mussel
Not detected
15 Sep 2025
3 of 3 valid
ZEBR-v1
170
X-05  Elk River mainstem   Milepost 12.94, Braxton County. Strange Creek-Elk River (HUC 0505000705). 38.5731, -80.8713
Diamond darter
DETECTED
15 Apr 2026
2 of 3 positive
DDAR-v1
–
Eastern hellbender
Not detected
15 Sep 2025
3 of 3 valid
HELL-v2
150
Clubshell
DETECTED
15 Sep 2025
2 of 3 positive
CLUB-v1
–
Rayed bean
DETECTED
15 Sep 2025
2 of 3 positive
RAYB-v2
–
Confirmed on RAYB-v2, 11 Feb 2026.
Snuffbox
DETECTED
15 Sep 2025
1 of 3 positive
SNUF-v1
–
Rusty crayfish
Not detected
15 Apr 2026
3 of 3 valid
RUST-v1
200
Zebra mussel
DETECTED
15 Sep 2025
3 of 3 positive
ZEBR-v1
–
X-06  Duck Creek   Milepost 13.71, Braxton County. Strange Creek-Elk River (HUC 0505000705). 38.5790, -80.8522
Diamond darter
No result yet
16 Sep 2025
2 of 3 valid
DDAR-v1
–
16 Sep out of season. Revisit needed by 30 Jun 2026.
Eastern hellbender
No result yet
16 Sep 2025
2 of 3 valid
HELL-v2
–
Sample C still inhibited after 1:5 dilution. Revisit needed 15 Aug
to 15 Oct 2026.
Clubshell
DETECTED
16 Sep 2025
1 of 3 positive
CLUB-v1
–
Sample inhibited; detection stands.
Rayed bean
No result yet
16 Sep 2025
2 of 3 valid
RAYB-v1
–
Sample C still inhibited after 1:5 dilution. Revisit needed by 30
Jun 2026.
Snuffbox
No result yet
16 Sep 2025
2 of 3 valid
SNUF-v1
–
Sample C still inhibited after 1:5 dilution. Revisit needed by 30
Jun 2026.
Rusty crayfish
No result yet
16 Sep 2025
2 of 3 valid
RUST-v1
–
Sample C still inhibited after 1:5 dilution. Revisit needed by 30
Jun 2026.
Zebra mussel
No result yet
16 Sep 2025
2 of 3 valid
ZEBR-v1
–
Sample C still inhibited after 1:5 dilution. Revisit needed 15 Aug
to 15 Oct 2026.

--- page 10 of 15 ---
CONTAINS SENSITIVE SPECIES LOCATIONS. Released for agency review only under CAHDC Agreement 2024-031. Do not copy, post or release.
Page 4 of 8
CGT-1804 stream eDNA results | Data as of 6 May 2026, 07:10 | SOP-MOL-014 rev 6 | INTERIM | Not detected does not mean absent.
Species
Result
Sampled
Samples
Assay
Smallest
amount, copies
per L (note 2)
Remarks
X-07  Big Run at the old tipple   Milepost 15.26, Braxton County. Strange Creek-Elk River (HUC 0505000705). 38.5702, -80.8301
Diamond darter
No result yet
16 Apr 2026
3 of 3 waiting
DDAR-v1
–
16 Sep out of season. Latest samples to be run 8 May 2026.
Eastern hellbender
Not detected
16 Sep 2025
3 of 3 valid
HELL-v2
210
Clubshell
Not detected
16 Apr 2026
3 of 3 valid
CLUB-v1
200
Rayed bean
Not detected
16 Apr 2026
3 of 3 valid
RAYB-v2
150
Autumn v1 positive not confirmed on v2.
Snuffbox
Not detected
16 Apr 2026
3 of 3 valid
SNUF-v1
150
Rusty crayfish
DETECTED
16 Apr 2026
2 of 3 positive
RUST-v1
–
Zebra mussel
Not detected
16 Sep 2025
3 of 3 valid
ZEBR-v1
210
X-08  Little Otter Creek   Milepost 16.90, Braxton County. Strange Creek-Elk River (HUC 0505000705). 38.5645, -80.8044
Diamond darter
No result yet
16 Apr 2026
3 of 3 waiting
DDAR-v1
–
16 Sep out of season. Latest samples to be run 8 May 2026.
Eastern hellbender
Not detected
16 Sep 2025
3 of 3 valid
HELL-v2
150
Clubshell
Not detected
16 Apr 2026
3 of 3 valid
CLUB-v1
270
Rayed bean
Not detected
16 Apr 2026
3 of 3 valid
RAYB-v2
200
Snuffbox
DETECTED
16 Sep 2025
1 of 3 positive
SNUF-v1
–
3 of 16 wells after the repeat run.
Rusty crayfish
Not detected
16 Apr 2026
3 of 3 valid
RUST-v1
200
Zebra mussel
Not detected
16 Sep 2025
3 of 3 valid
ZEBR-v1
150
X-09  Birch River, CR 1 bridge   Milepost 20.33, Braxton County. Birch River (HUC 0505000704). 38.5277, -80.7719
Diamond darter
No result yet
16 Apr 2026
3 of 3 waiting
DDAR-v1
–
16 Sep out of season. Latest samples to be run 8 May 2026.
Eastern hellbender
DETECTED
16 Sep 2025
1 of 3 positive
HELL-v2
–
Sample inhibited; detection stands.
Clubshell
Not detected
16 Apr 2026
3 of 3 valid
CLUB-v1
250
Rayed bean
Not detected
16 Apr 2026
3 of 3 valid
RAYB-v2
190
Snuffbox
Not detected
16 Apr 2026
3 of 3 valid
SNUF-v1
190
Rusty crayfish
Not detected
16 Apr 2026
3 of 3 valid
RUST-v1
190
Zebra mussel
Not detected
16 Sep 2025
3 of 3 valid
ZEBR-v1
880

--- page 11 of 15 ---
CONTAINS SENSITIVE SPECIES LOCATIONS. Released for agency review only under CAHDC Agreement 2024-031. Do not copy, post or release.
Page 5 of 8
CGT-1804 stream eDNA results | Data as of 6 May 2026, 07:10 | SOP-MOL-014 rev 6 | INTERIM | Not detected does not mean absent.
Species
Result
Sampled
Samples
Assay
Smallest
amount, copies
per L (note 2)
Remarks
X-10  Little Birch River   Milepost 21.48, Braxton County. Birch River (HUC 0505000704). 38.5194, -80.7480
Diamond darter
No result yet
16 Apr 2026
3 of 3 waiting
DDAR-v1
–
17 Sep out of season. Latest samples to be run 8 May 2026.
Eastern hellbender
Not detected
17 Sep 2025
3 of 3 valid
HELL-v2
210
Clubshell
Not detected
16 Apr 2026
3 of 3 valid
CLUB-v1
290
Rayed bean
Not detected
16 Apr 2026
3 of 3 valid
RAYB-v2
210
Snuffbox
Not detected
16 Apr 2026
3 of 3 valid
SNUF-v1
210
Replaces 17 Sep 2025 (trip blank contaminated).
Rusty crayfish
Not detected
16 Apr 2026
3 of 3 valid
RUST-v1
210
Zebra mussel
Not detected
17 Sep 2025
3 of 3 valid
ZEBR-v1
210
X-11  Anthony Creek   Milepost 23.02, Nicholas County. Birch River (HUC 0505000704). 38.4910, -80.7614
Diamond darter
No result yet
16 Apr 2026
3 of 3 waiting
DDAR-v1
–
17 Sep out of season. Latest samples to be run 8 May 2026.
Eastern hellbender
Not detected
17 Sep 2025
3 of 3 valid
HELL-v2
190
Clubshell
Not detected
16 Apr 2026
3 of 3 valid
CLUB-v1
250
Rayed bean
Not detected
16 Apr 2026
3 of 3 valid
RAYB-v2
190
Snuffbox
Not detected
16 Apr 2026
3 of 3 valid
SNUF-v1
190
Brook trout
DETECTED
17 Sep 2025
16 Apr 2026
1 of 3 positive
1 of 3 positive
BRTR-v1
–
Rusty crayfish
Not detected
16 Apr 2026
3 of 3 valid
RUST-v1
190
Zebra mussel
Not detected
17 Sep 2025
3 of 3 valid
ZEBR-v1
190

--- page 12 of 15 ---
CONTAINS SENSITIVE SPECIES LOCATIONS. Released for agency review only under CAHDC Agreement 2024-031. Do not copy, post or release.
Page 6 of 8
CGT-1804 stream eDNA results | Data as of 6 May 2026, 07:10 | SOP-MOL-014 rev 6 | INTERIM | Not detected does not mean absent.
Species
Result
Sampled
Samples
Assay
Smallest
amount, copies
per L (note 2)
Remarks
X-12  Skyles Creek, upper   Milepost 24.77, Nicholas County. Birch River (HUC 0505000704). 38.4655, -80.7702
Diamond darter
No result yet
17 Sep 2025
2 of 3 valid
DDAR-v1
–
17 Sep out of season. Revisit needed by 30 Jun 2026.
Eastern hellbender
No result yet
17 Sep 2025
2 of 3 valid
HELL-v2
–
Sample B held only 0.35 L (0.5 L needed). Revisit needed 15 Aug
to 15 Oct 2026.
Clubshell
No result yet
17 Sep 2025
2 of 3 valid
CLUB-v1
–
Sample B held only 0.35 L (0.5 L needed). Revisit needed by 30
Jun 2026.
Rayed bean
No result yet
17 Sep 2025
2 of 3 valid
RAYB-v1
–
Sample B held only 0.35 L (0.5 L needed). Revisit needed by 30
Jun 2026.
Snuffbox
Not confirmed
17 Sep 2025
2 of 3 in doubt
SNUF-v1
–
Trip blank also positive, so samples not counted. Revisit
needed by 30 Jun 2026.
Brook trout
No result yet
17 Sep 2025
2 of 3 valid
BRTR-v1
–
Sample B held only 0.35 L (0.5 L needed). Revisit needed by 30
Jun 2026.
Rusty crayfish
DETECTED
17 Sep 2025
2 of 3 positive
RUST-v1
–
Zebra mussel
No result yet
17 Sep 2025
2 of 3 valid
ZEBR-v1
–
Sample B held only 0.35 L (0.5 L needed). Revisit needed 15 Aug
to 15 Oct 2026.
X-13  Powell Creek   Milepost 25.91, Nicholas County. Birch River (HUC 0505000704). 38.4489, -80.7830
Diamond darter
No result yet
17 Apr 2026
3 of 3 waiting
DDAR-v1
–
Latest samples to be run 8 May 2026.
Eastern hellbender
No result yet
17 Apr 2026
2 of 3 valid
HELL-v2
–
17 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026.
Clubshell
No result yet
17 Apr 2026
2 of 3 valid
CLUB-v1
–
Sample B inhibited, 1:5 rerun not done.
Rayed bean
No result yet
17 Apr 2026
2 of 3 valid
RAYB-v2
–
Sample B inhibited, 1:5 rerun not done.
Snuffbox
No result yet
17 Apr 2026
2 of 3 valid
SNUF-v1
–
Sample B inhibited, 1:5 rerun not done.
Rusty crayfish
No result yet
17 Apr 2026
2 of 3 valid
RUST-v1
–
Sample B inhibited, 1:5 rerun not done.
Zebra mussel
No result yet
17 Apr 2026
2 of 3 valid
ZEBR-v1
–
17 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026.
X-14  Muddlety Creek, Rt 19 pull-off   Milepost 31.15, Nicholas County. Muddlety Creek-Gauley River (HUC 0505000508). 38.3712, -80.8391
Candy darter
Not detected
13 Apr 2026
3 of 3 valid
CDAR-v1
180
Variegate darter
Not detected
13 Apr 2026
3 of 3 valid
VDAR-v1
210
Eastern hellbender
DETECTED
17 Sep 2025
2 of 3 positive
HELL-v2
–
Brook trout
Not confirmed
13 Apr 2026
1 of 3 in doubt
BRTR-v1
–
Plate control also positive. Rerun pending.
Rusty crayfish
Not detected
13 Apr 2026
3 of 3 valid
RUST-v1
210

--- page 13 of 15 ---
CONTAINS SENSITIVE SPECIES LOCATIONS. Released for agency review only under CAHDC Agreement 2024-031. Do not copy, post or release.
Page 7 of 8
CGT-1804 stream eDNA results | Data as of 6 May 2026, 07:10 | SOP-MOL-014 rev 6 | INTERIM | Not detected does not mean absent.
Species
Result
Sampled
Samples
Assay
Smallest
amount, copies
per L (note 2)
Remarks
X-15  McMillion Creek   Milepost 32.40, Nicholas County. Muddlety Creek-Gauley River (HUC 0505000508). 38.3526, -80.8207
Candy darter
DETECTED
17 Sep 2025
1 of 3 positive
CDAR-v1
–
Variegate darter
No result yet
17 Sep 2025
3 of 3 valid
VDAR-v1
–
17 Sep out of season. Revisit needed by 30 Jun 2026.
Eastern hellbender
Not detected
17 Sep 2025
3 of 3 valid
HELL-v2
210
Brook trout
Not detected
17 Sep 2025
3 of 3 valid
BRTR-v1
140
Rusty crayfish
Not detected
17 Sep 2025
3 of 3 valid
RUST-v1
210
X-16  Gauley River, lower bar   Milepost 35.08, Nicholas County. Muddlety Creek-Gauley River (HUC 0505000508). 38.3003, -80.8118
Candy darter
Not detected
13 Apr 2026
3 of 3 valid
CDAR-v1
180
Variegate darter
DETECTED
13 Apr 2026
3 of 3 positive
VDAR-v1
–
Eastern hellbender
Not detected
18 Sep 2025
3 of 3 valid
HELL-v2
200
Brook trout
DETECTED
13 Apr 2026
2 of 3 positive
BRTR-v1
–
Rerun on a clean plate, 29 Apr 2026.
Rusty crayfish
DETECTED
18 Sep 2025
1 of 3 positive
RUST-v1
–
X-17  Enoch Branch   Milepost 35.66, Nicholas County. Muddlety Creek-Gauley River (HUC 0505000508). 38.2931, -80.8052
Candy darter
Not detected
13 Apr 2026
3 of 3 valid
CDAR-v1
130
Extraction blank positive, but nothing amplified in the samples.
Variegate darter
Not detected
13 Apr 2026
3 of 3 valid
VDAR-v1
160
Eastern hellbender
Not confirmed
18 Sep 2025
1 of 3 in doubt
HELL-v2
–
1 of 8 wells in one sample. Repeat wells pending.
Brook trout
Not detected
13 Apr 2026
3 of 3 valid
BRTR-v1
110
Rusty crayfish
Not detected
13 Apr 2026
3 of 3 valid
RUST-v1
160
X-18  Hominy Creek, CR 20/4   Milepost 39.27, Nicholas County. Hominy Creek (HUC 0505000507). 38.2219, -80.7546
Candy darter
DETECTED
14 Apr 2026
1 of 3 positive
CDAR-v1
–
See note 1. Samples B and C not counted (extraction blank).
Variegate darter
DETECTED
18 Sep 2025
14 Apr 2026
1 of 3 positive
3 of 3 positive
VDAR-v1
–
See note 1.
Eastern hellbender
No result yet
18 Sep 2025
2 of 3 valid
HELL-v2
–
One sample inhibited, dilution rerun pending. 14 Apr out of
season.
Brook trout
Not detected
14 Apr 2026
3 of 3 valid
BRTR-v1
110
Plate control positive for sample A, but nothing amplified in A.
Rusty crayfish
Not detected
14 Apr 2026
3 of 3 valid
RUST-v1
160

--- page 14 of 15 ---
CONTAINS SENSITIVE SPECIES LOCATIONS. Released for agency review only under CAHDC Agreement 2024-031. Do not copy, post or release.
Page 8 of 8
CGT-1804 stream eDNA results | Data as of 6 May 2026, 07:10 | SOP-MOL-014 rev 6 | INTERIM | Not detected does not mean absent.
Species
Result
Sampled
Samples
Assay
Smallest
amount, copies
per L (note 2)
Remarks
X-19  Grassy Creek   Milepost 41.03, Nicholas County. Hominy Creek (HUC 0505000507). 38.2017, -80.7262
Candy darter
Not confirmed
14 Apr 2026
1 of 3 in doubt
CDAR-v1
–
Extraction blank also positive. Re-extraction pending.
Variegate darter
DETECTED
18 Sep 2025
14 Apr 2026
1 of 3 positive
2 of 3 positive
VDAR-v1
–
Eastern hellbender
No result yet
18 Sep 2025
2 of 3 valid
HELL-v2
–
Sample A broke in transit. 14 Apr out of season. Revisit needed
15 Aug to 15 Oct 2026.
Brook trout
Not detected
14 Apr 2026
3 of 3 valid
BRTR-v1
110
Rusty crayfish
Not detected
14 Apr 2026
3 of 3 valid
RUST-v1
170
X-20  Deer Creek, landowner gate   Milepost 42.55, Nicholas County. Hominy Creek (HUC 0505000507). 38.1944, -80.7011
Candy darter
Not detected
15 Apr 2026
3 of 3 valid
CDAR-v1
630
Extraction blank positive, but nothing amplified in the samples.
Variegate darter
Not detected
15 Apr 2026
3 of 3 valid
VDAR-v1
750
Eastern hellbender
No result yet
15 Apr 2026
3 of 3 valid
HELL-v2
–
15 Apr out of season. Revisit needed 15 Aug to 15 Oct 2026.
Brook trout
DETECTED
15 Apr 2026
2 of 3 positive
BRTR-v1
–
Rusty crayfish
Not detected
15 Apr 2026
3 of 3 valid
RUST-v1
750
X-21  Brushy Meadow Creek   Milepost 43.90, Nicholas County. Hominy Creek (HUC 0505000507). 38.1893, -80.6790
Candy darter
No result yet
19 Sep 2025
2 of 3 valid
CDAR-v1
–
19 Sep out of season. Revisit needed by 30 Jun 2026.
Variegate darter
No result yet
19 Sep 2025
2 of 3 valid
VDAR-v1
–
19 Sep out of season. Revisit needed by 30 Jun 2026.
Eastern hellbender
DETECTED
19 Sep 2025
1 of 3 positive
HELL-v2
–
Short sample (0.40 L); detection stands.
Brook trout
No result yet
19 Sep 2025
2 of 3 valid
BRTR-v1
–
Sample A held only 0.40 L (0.5 L needed). Revisit needed by 30
Jun 2026.
Rusty crayfish
No result yet
19 Sep 2025
2 of 3 valid
RUST-v1
–
Sample A held only 0.40 L (0.5 L needed). Revisit needed by 30
Jun 2026.
X-22  Cherry River, below Fenwick   Milepost 49.36, Nicholas County. Cherry River (HUC 0505000505). 38.2262, -80.5871
Candy darter
DETECTED
15 Apr 2026
2 of 3 positive
CDAR-v1
–
Variegate darter
Not detected
15 Apr 2026
3 of 3 valid
VDAR-v1
190
Eastern hellbender
Not detected
19 Sep 2025
3 of 3 valid
HELL-v2
170
Brook trout
DETECTED
19 Sep 2025
15 Apr 2026
2 of 3 positive
3 of 3 positive
BRTR-v1
–
Rusty crayfish
Not detected
15 Apr 2026
3 of 3 valid
RUST-v1
190

--- page 15 of 15 ---
RiffleBase   CGT-1804 Cutlip Gas Transmission
Jobs
Status
Where the survey work stands
The fieldwork is not finished. 9 of 22 crossings need another visit: 5 by 30 June, 6 between 15 August and 15 October (2 crossings need both). 10 more are
waiting on our lab. 3 are finished.
This is a survey schedule. It does not clear any crossing for work, including the ones marked Finished.
ID
Name
Visited so far
Survey work
Next visit, 2026
Waiting on Other species found
X-01
Buffalo Creek, CR 11/2 ford
15 Sep 2025, 15 Apr 2026  Lab work to finish
None planned
Lab
None reported yet
X-02
Lilly Fork, gas well road
15 Sep 2025
 Visit needed
By 30 Jun
Crew visit
None reported yet
X-03
Robinson Fork
14 Apr 2026
 Visit needed
15 Aug to 15 Oct
Crew visit
None reported yet
X-04
Strange Creek, below church
15 Sep 2025, 14 Apr 2026  Lab work to finish
None planned
Lab
Rusty crayfish so far
X-05
Elk River mainstem
15 Sep 2025, 15 Apr 2026  Finished
None
Nothing
Zebra mussel
X-06
Duck Creek
16 Sep 2025
 Visit needed
By 30 Jun and 15 Aug to 15 Oct
Crew visit
None reported yet
X-07
Big Run at the old tipple
16 Sep 2025, 16 Apr 2026  Lab work to finish
None planned
Lab
Rusty crayfish so far
X-08
Little Otter Creek
16 Sep 2025, 16 Apr 2026  Lab work to finish
None planned
Lab
None reported yet
X-09
Birch River, CR 1 bridge
16 Sep 2025, 16 Apr 2026  Lab work to finish
None planned
Lab
None reported yet
X-10
Little Birch River
17 Sep 2025, 16 Apr 2026  Lab work to finish
None planned
Lab
None reported yet
X-11
Anthony Creek
17 Sep 2025, 16 Apr 2026  Lab work to finish
None planned
Lab
Brook trout so far
X-12
Skyles Creek, upper
17 Sep 2025
 Visit needed
By 30 Jun and 15 Aug to 15 Oct
Crew visit
Rusty crayfish so far
X-13
Powell Creek
17 Apr 2026
 Visit needed
15 Aug to 15 Oct
Crew visit
None reported yet
X-14
Muddlety Creek, Rt 19 pull-off 17 Sep 2025, 13 Apr 2026  Lab work to finish
None planned
Lab
None reported yet
X-15
McMillion Creek
17 Sep 2025
 Visit needed
By 30 Jun
Crew visit
None reported yet
X-16
Gauley River, lower bar
18 Sep 2025, 13 Apr 2026  Finished
None
Nothing
Variegate darter, brook trout, rusty crayfish
X-17
Enoch Branch
18 Sep 2025, 13 Apr 2026  Lab work to finish
None planned
Lab
None reported yet
X-18
Hominy Creek, CR 20/4
18 Sep 2025, 14 Apr 2026  Lab work to finish
None planned
Lab
Variegate darter so far
X-19
Grassy Creek
18 Sep 2025, 14 Apr 2026  Visit needed
15 Aug to 15 Oct
Crew visit
Variegate darter so far
X-20
Deer Creek, landowner gate
15 Apr 2026
 Visit needed
15 Aug to 15 Oct
Crew visit
Brook trout so far
X-21
Brushy Meadow Creek
19 Sep 2025
 Visit needed
By 30 Jun
Landowner None reported yet
X-22
Cherry River, below Fenwick
19 Sep 2025, 15 Apr 2026  Finished
None
Nothing
Brook trout
Protected species: results are not shown in this login, whether we found any or not. They go to the reviewing agencies. A person who signs Form C and is accepted by the Heritage
Data Cooperative can see them. Your counsel has the form.
Lab work can still add a visit. Questions: David Clark, Marrowbone.
user: cperez@cutlipgas
role: CLIENT
Data as of 6 May 2026, 07:10
```
