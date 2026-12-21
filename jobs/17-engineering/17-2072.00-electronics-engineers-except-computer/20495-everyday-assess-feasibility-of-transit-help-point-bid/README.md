# Assess feasibility of transit help point bid

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 20495

> **O\*NET task:** Analyze electronics system requirements, capacity, cost, or customer needs to determine project feasibility.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Determine whether an existing emergency help point can meet a transit authority's power, audio, network, cost and delivery requirements at 14 stations, and under what conditions. |
|:---|:---|
| Employer (invented) | Frankford Signal & Intercom Company, Philadelphia, PA |
| To hand over | Word feasibility assessment and Excel calculation workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 26) |
| Left for a person after the AI | **12 minutes**, so 99.2% of a person's time is saved (three judges: 10 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Frankford Signal & Intercom Company**  
> **New Business Review: Meeting Notes and Action Item**
>
> Tuesday, July 14, 2026, 10:00 a.m.  
> Present: Patrick Stevens (Engineering, chair), Maria Lee (Finance), Jack Ortiz (Operations), Charlotte Davis (Account Manager), Madison Morgan (Business Development), Tuan Schmidt (Electronics Engineering)
> Notes by: Ama Kaplan
>
> **Item 3. LDTA RFP 26-018, passenger help points**
>
> Ms. Davis reported that the Lower Delaware Transit Authority wants 64 networked help points for 14 stations, within a fixed price limit of \$278,000. LDTA has supplied its technical requirements and a station survey. Ms. Morgan would like to bid the HP-400 with catalog options. Mr. Stevens noted that all of the options have never been used together in one unit, and that the units must run from LDTA's existing switches, UPS units and cable. Ms. Lee asked whether the order can meet the company's minimum margin. Mr. Ortiz has supplied current cost and schedule data.
>
> **Action 3.1. Owner: Tuan Schmidt. Due: Wednesday, July 22, 2026**
>
> Prepare the EP-07 feasibility assessment for this RFP. It should establish whether the HP-400 can meet LDTA's requirements at all 14 stations within the price limit and delivery dates, and in what configuration. It should also state what must be added at each station, which locations cannot be served as surveyed, and what exceptions or conditions the bid would have to carry.
>
> Please submit:
>
> 1. The feasibility assessment, as a Word document (.docx), addressed to the Bid Review Board.
> 2. The supporting calculation workbook (.xlsx), with station and location results and working formulas.
>
> The Board will decide whether to bid on Friday, July 24. Ms. Davis will use the assessment to write the technical response, which is due to LDTA on August 14.
>
> **Documents supplied (inputs folder)**
>
> - LDTA Attachment C, Technical Requirements (PDF)
> - LDTA Station Survey, Issue 2 (Excel)
> - EDP-400 Rev. F, HP-400 Engineering Data (PDF)
> - HP-400 Cost and Schedule Data (Excel)
> - EP-07 Rev. 5, Feasibility Assessment (Word)

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EDP-400\_Rev\_F\_HP-400\_Engineering\_Data.pdf](inputs/EDP-400_Rev_F_HP-400_Engineering_Data.pdf) · PDF, 132 KB
- [EP-07\_Rev\_5\_Feasibility\_Assessment.docx](inputs/EP-07_Rev_5_Feasibility_Assessment.docx) · Word document, 38 KB
- [HP-400\_LDTA\_Cost\_and\_Schedule\_Data.xlsx](inputs/HP-400_LDTA_Cost_and_Schedule_Data.xlsx) · Excel workbook, 16 KB
- [LDTA\_RFP\_26-018\_Att\_C\_Technical\_Requirements.pdf](inputs/LDTA_RFP_26-018_Att_C_Technical_Requirements.pdf) · PDF, 8 KB
- [LDTA\_Station\_Survey\_Issue\_2.xlsx](inputs/LDTA_Station_Survey_Issue_2.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LDTA\_26-018\_Calculations.xlsx](output/LDTA_26-018_Calculations.xlsx) · Excel workbook, 63 KB
- [LDTA\_26-018\_Feasibility\_Assessment.docx](output/LDTA_26-018_Feasibility_Assessment.docx) · Word document, 218 KB

LDTA\_26-018\_Feasibility\_Assessment.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LDTA_26-018_Feasibility_Assessment.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LDTA_26-018_Feasibility_Assessment.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've prepared the EP-07 feasibility assessment (Word, 6 pages) and the calculation workbook (Excel, working formulas). Both are ready for the July 24 Board meeting.
>
> **Conclusion: feasible with conditions. I recommend bidding.**
>
> - **Power decides it.** With every option running on a winter night, a call draws 31.0 W, and the limit at the unit is 25.5 W. Holding the window heater off during calls brings it to 21.4 W, inside our 22.95 W design limit.
> - **The heater change needs LDTA's agreement.** It is an exception to E-3 and needs new firmware. The chamber test showed no frost for at least 24 minutes; LDTA's design call is 15.
> - **Configuration:** one build everywhere, with all options, the SP-4 loudspeaker and volume capped at setting 7.
> - **Station additions:** five 4-port injectors (Canal Road, Division Street, Ferris Junction, Grantley Road, Iron Works) and three battery modules (Holme Street, Linden Terminal, Norris Landing).
> - **Five locations cannot be served as surveyed:** HP-CAN-02, HP-CAN-03, HP-FER-02, HP-IRW-02 and HP-LIN-07. LDTA must correct those cable runs. Seven more runs are close to the length limit and should be tested.
> - **Price:** cost is \$187,245. The lowest price at 30% margin is \$267,493, and the margin at the \$278,000 limit is 32.6%. I suggest bidding at least \$270,000.
> - **Schedule:** the first article is ready in week 17 (limit 18), and all 64 units in week 31 (limit 34).
>
> **Needed before the bid is signed**
> 1. Ms. Lee's approval of \$67,365 of material ordered before LDTA accepts the first article.
> 2. A commitment to cover camera parts after 2031. The maker's supply statement ends 29 months before LDTA's parts period does.
> 3. Firmware staff to run two tasks at once. Done one after the other, the first article slips to week 23.
> 4. An extension of the distributor quote, which expires October 6, one day after the expected notice to proceed.
>
> **Main risk:** the laboratory retest with all options fitted. A full repeat would miss all three delivery dates and could cut the margin to about 28%.
>
> **Please check**
> - I dated the assessment July 22 and put it in Tuan Schmidt's name, as action owner.
> - The reserve of 10 spare cameras is my estimate, for Mr. Ortiz to confirm.
> - The 7 minutes of heating needed between two long calls is read from the test chart and needs a test.
> - Ms. Davis should raise the heater question with LDTA before August 14. If LDTA refuses, this configuration does not comply.
>
> Files are in output/:
> - LDTA_26-018_Feasibility_Assessment.docx
> - LDTA_26-018_Calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 2 |
| Without it | 25 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The recommendation, power, cost and schedule figures hold up, so the Board can decide from it. But two passages meant for the customer would overpromise a clear camera window and give a misleading cable length.
  - Reword the heater exception offered to the customer: claim only that no frost formed at −20 °C, and say condensation is untested and will be checked. (10 minutes)
  - Change the cable instructions to about 295 ft of fixed cable plus patch cords, and correct the stated overruns, in the report table and the workbook's action column. (15 minutes)
- **25 minutes** (counts). The recommendation, power, cost and schedule figures hold up, so the Board can decide from it. But two passages meant for the customer would overstate what was tested and give a cable length that is too long.
  - Correct the window-heater wording offered for the bid: claim only the frost result at −20 °C, and say condensation is untested and will be checked. (10 minutes)
  - Change the cable instructions to about 295 ft of fixed cable plus patch cords, and correct how far over each long run is, in report and workbook. (15 minutes)
- **30 minutes**. The recommendation, costs, dates and station equipment hold up, so the Board can decide. But two passages meant for the customer would promise something untested and give cable lengths that could prove too long.
  - Reword the window statement offered to the customer: claim only no frost at −20 °C, and say condensation is untested and will be checked. (15 minutes)
  - Change the cable instructions to about 295 ft of fixed cable plus cords, and correct how far over the three long runs are, in report and workbook. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The wording offered for the bid says the camera window "stays clear" through a 15-minute call. Only frost at −20 °C was tested. The customer also requires no condensation, and the report's own advice to disclose that gap was left out. *(missing)*
2. The cable table tells the customer to shorten runs to 328 ft, but that limit includes patch cords and the surveyed lengths do not. New fixed runs should be about 295 ft, so the three long runs are further over than stated. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says changing an input recalculates every sheet. In fact the names of cable runs to correct are typed text, and help-point counts are typed separately on three sheets, so edits can leave wrong results. The delivered figures are correct. *(does not work)*

The verdict: A sound, decision-ready assessment: the power, audio, battery, network, cost and schedule figures all check out, and the conclusion is right. Before it goes to the customer, the window-heater wording must admit condensation is untested, and the cable-length instructions must allow for patch cords.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the deciding power problem, proves a workable fix, and carries it through every station, the cost, the schedule and the Board's decisions. | It finds the deciding power problem, offers a tested workaround, and carries it correctly through every station, the cost, the schedule and the Board's decisions. | It finds the deciding power problem, proposes a tested workaround, and carries it correctly through stations, cost, schedule and the Board's decisions. |
| What holds it back | The bid wording on the camera window promises it stays clear without disclosing that condensation was never tested. | The bid wording promises a clear camera window although condensation was never tested, and the cable fix limit ignores patch cords. | The bid wording promises a clear camera window when only frost was tested, leaving out the condensation gap the report itself identifies. |
| Why this grade | The Board can decide from page one, and the power, station, cost and schedule figures hold up. The window wording and cable-length target need small edits before the bid goes out, but neither changes the conclusion. | The Board gets a correct, well-supported answer with equipment, costs, dates and risks worked out station by station. The two faults need small wording changes before the August bid and do not alter the decision. | The Board gets a correct answer, sound costs and dates, and clear decisions in six pages. The window wording and cable lengths need small edits before the August bid, but neither changes the conclusion. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The calculations, costs, dates and recommendation hold up, so the Board can decide from it. But the wording meant for the customer promises a clear window when only frost was tested, on the bid's most important exception.
  - Reword the customer text on the camera window, and the matching summary line, to claim only no frost at −20 °C and say condensation is still to be tested. (10 minutes)
- **12 minutes** (counts). The recommendation, configuration, costs and dates are sound enough for the Board. But the ready-to-paste customer wording promises a clear window when condensation was never tested, on the exception the whole bid depends on.
  - Reword the drafted customer exception on the window heater, and matching summary lines, to claim only frost tested at −20 °C and say condensation is still to be tested. (12 minutes)
- **12 minutes**. The recommendation, costs, dates and station results hold up and the Board can decide on them. But one passage meant for the customer promises a clear window when only frost, not condensation, was tested.
  - Reword the customer statement on the camera window, and matching lines in the report, to claim only frost-free at −20 °C and say condensation is still to be tested. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The wording drafted for the customer says the camera window "stays clear" during a 15-minute call with its heater off. Only frost at −20 °C was tested. The requirement also covers condensation, and the report's own instruction to disclose that gap was not followed. *(missing)*

Slips that would do no harm:

1. The risk table says doing the two firmware tasks in sequence misses the first-article date by 5 weeks. It would also miss both delivery dates: 20 units in week 30 (limit 26) and all 64 in week 37 (limit 34). *(missing)*
2. The workbook says every sheet updates when an input changes, but the names of cable runs needing correction are typed into the Summary formulas. Change a cable length and the count updates while the names go wrong. The list is correct as issued. *(does not work)*

The verdict: A sound, complete assessment: power, sound, station equipment, cable, cost and schedule results all check out, and the conclusion is right. Its main fault is the customer wording on the window heater, which claims more than the test showed and needs correcting before use.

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
| What it does best | It finds the deciding power problem, proposes a workable heater-off fix, and carries it through stations, cable, cost and schedule with correct figures. | It finds the power conflict that decides the bid, solves it, and carries the result through every station, the price and the schedule. | It finds the deciding power problem, offers a workable fix, and carries it correctly through stations, cost, schedule and the conditions on the bid. |
| What holds it back | The drafted customer wording says the window stays clear during calls, though only frost at −20 °C was tested, not condensation. | The draft customer wording promises a clear camera window during calls, though only frost was tested and condensation was not. | The draft wording for the customer says the window stays clear during calls, though condensation was never tested and the gap is not disclosed there. |
| Why this grade | The Board can decide from page one, and the key figures I checked hold up. It catches traps many would miss. One overstated sentence for the customer needs correcting before the bid, which is a quick edit. | The Board gets a clear, well-supported answer with the right equipment, problem locations, price and decisions. One customer sentence overclaims and needs correcting before August 14, but the report itself flags the untested condensation. | The Board can decide from page one, and the equipment, cable and price figures I checked against the source files hold. One customer sentence overclaims and needs correcting before August 14, but the report itself flags that gap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Unit power recalculated from EDP-400 Tables 1-3 (standby 20.9 W, call with heater off 21.4 W, all on 31.0 W, setting 8 24.7 W, setting 4 with heater 28.1 W): all agree
- PoE reservation, injectors and free ports recalculated for 14 stations: all agree, 5 MI-4 needed
- UPS runtimes recalculated with my own cable-loss code: all 14 agree, with modules at Holme, Linden and Norris
- WAN loads at P4, at P3 and with two calls at once: all agree (Division Street 69.4%)
- All 58 location rows compared cell by cell with the survey: no differences. 5 failed runs, 7 runs over 295 ft, 17 pedestals and 17 SP-1 shortfalls confirmed
- Material, labor, engineering, warranty, price and margin rebuilt from the BOM: \$187,245 cost, \$267,493 lowest price and 32.6% margin agree
- Schedule, dates, material at risk by week, quote expiry and 29-month camera gap recalculated: agree
- Firmware tasks run in series and carried through to all three contract dates: D-1, D-2 and D-3 are all missed; the report names only D-1
- MTBF, frost margin and chart readings checked against EDP-400: agree
- Workbook recalculated in LibreOffice with no errors. Changed inputs flow through, except the location names in Summary column E
- All six report page images viewed: text and figures are readable and match the numbers
- Section 4.2 limits compared with the E-3 wording offered for the bid: one limit is missing

Inspector 2:

- Unit power rebuilt from EDP-400 Tables 1-3: 20.9 W standby, 21.4 W call with heater off, 31.0 W with everything on, 24.7 W at setting 8, 28.1 W at setting 4. All match.
- PoE budget, ports, injectors and rack space recalculated for all 14 stations: five MI-4 needed, tightest Ferris Junction at 366.4 of 370 W. All match.
- UPS runtime recalculated with cable loss and 88%/85% supply efficiency: three battery modules needed, lowest 116 min at Division Street. All match to rounding.
- WAN load recalculated for all stations: Division Street 69.4%, Linden Terminal 67.2%; the P3 and two-call figures also match.
- All 58 locations checked for cable and audio: five not served, seven runs over 295 ft, 17 locations above 78 dBA, 17 pedestals. All match.
- Cost rebuilt from the BOM, options, labor, engineering and EP-07 rules: \$187,245 total, \$267,493 lowest price, 32.6% margin, \$67,365 material at risk. All match.
- Schedule, dates, ordering dates and late cases recalculated: weeks 17, 24 and 31; week 23 with firmware tasks in series; week 47 if ordering waits. All match.
- MTBF, frost recovery estimate (about 7 min), camera supply gap (29 months) and expected failures (2.8) checked. All match.
- Workbook recalculated in LibreOffice: no errors, stored values agree, and four changed-input cases carried through correctly.
- Report pages viewed as images: all text and figures readable and consistent with the tables.
- Proposed wording to LDTA compared with Attachment C and the report's own section 4.2: one omission found in the E-3 exception.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Conclusion: feasible with conditions. HP-400 with CM-3, HT-2, AL-1, BL-2 and SP-4 meets the requirements if the heater is held off during calls by new firmware (N2), 5 cable runs are corrected by LDTA, camera support is covered past 2031, and long-lead material is bought before first-article acceptance.
   - The work **agrees**
2. Unit power (802.3at limit 25.5 W, EP-07 limit 22.95 W): cold night call with heater on, volume 7 = 27.3 W bus / 0.88 = 31.0 W, fails. Heater off in call = 18.8 W / 0.878 = 21.4 W, passes. Cold night standby with heater = 18.3 / 0.877 = 20.9 W, passes. Volume 8 with heater off = 21.7 / 0.88 = 24.7 W, over the EP-07 limit, so volume is capped at 7. Frost first appears at 24 min against a 15 min call, so holding the heater off is acceptable; recovery takes 19 min, so back-to-back calls are a residual risk.
   - The work **agrees**
3. Audio: highest ambient is 82 dBA, needing 92 dBA. SP-1 gives 88 dBA at setting 7 and 91 at setting 8, so it is short at 17 locations above 78 dBA within the power limit (4 locations at 82 dBA even at setting 8). SP-4 gives 93 dBA at setting 7 and meets A-1 at all 58 locations; its maximum of 96 dBA is under the 100 dBA cap.
   - The work **agrees**
4. Switch PoE budget at 30 W per unit: injectors (one MI-4 each) at 5 stations. Canal Road, Grantley Road and Iron Works have 802.3af switches. Division Street has 109.0 W left against 180 W needed (3 units on injector). Ferris Junction has 123.6 W against 150 W (1 unit on injector). The other 9 stations have enough budget.
   - The work **agrees**
5. UPS runtime with help points added (about 26 W each at the UPS): below 90 min at Holme Street (about 80), Linden Terminal (about 82) and Norris Landing (about 76). One EBM-480 each raises these to about 136, 117 and 159 min. The other 11 stations pass, the lowest being Division Street at about 116 min. Rack space is sufficient.
   - The work **agrees**
6. Five locations cannot be served as surveyed: HP-CAN-02 (356 ft), HP-FER-02 (341 ft) and HP-LIN-07 (402 ft) exceed 328 ft (100 m); HP-CAN-03 and HP-IRW-02 are on Cat 3. The other 53 are usable.
   - The work **agrees**
7. WAN: with P1 in call and P4 (720p, 10 fps) recording, every station is at or below 70 percent; highest are Division Street 69.4 and Linden Terminal 67.2. P3 recording exceeds 70 percent at Division Street (75.4) and Linden Terminal (71.4). MTBF = 1e9 / 12,700 = 78,740 h, above 75,000. CM-3 supply statement ends December 2031, short of seven years after final delivery (about May 2034), so S-3 needs a last-time buy or a replacement camera.
   - The work **agrees**
8. Cost and schedule: unit material \$1,002.45 at the 50-set break, unit cost \$1,457.57 with 5 percent and \$405.00 labor; 64 units \$93,285; station equipment \$2,452; warranty \$2,393; engineering \$81,014 plus 10 percent = \$89,115; total about \$187,245. Price at 30 percent margin about \$267,490; margin at \$278,000 about 32.6 percent. First article at week 17 (limit 18), acceptance week 20, first 20 units by week 24 (limit 26), all 64 by week 31 (limit 34). Waiting for acceptance to order the 16-week camera would end at week 47, so the camera must be ordered by about week 4 and nearly all unit material (about \$64,000 to \$67,000) is committed before acceptance.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
