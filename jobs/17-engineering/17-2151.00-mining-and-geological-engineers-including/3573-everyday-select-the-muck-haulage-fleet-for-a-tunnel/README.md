# Select the muck haulage fleet for a tunnel

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mining and Geological Engineers, Including Mining Safety Engineers](../README.md) › everyday assignment for O\*NET task 3573

> **O\*NET task:** Select or devise materials-handling methods and equipment to transport ore, waste materials, and mineral products efficiently and economically.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the loader, underground trucks and highway trucks to haul blasted rock from a tunnel drive, and back the choice with a live calculation workbook. |
|:---|:---|
| Employer (invented) | Tremont Hale Constructors, Inc., Boston, MA |
| To hand over | Excel workbook with one-page equipment selection sheet |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 18) |
| Left for a person after the AI | **40 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 37 minutes, 40 minutes, 46 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **NIT main drive: muck haulage. Meeting notes, Thu 10 Dec 2026, Boston office**
>
> Present: D. Vasquez, C. Sullivan, H. Cooper, M. Carter, A. Perez
>
> **Settled**
> - LHD and trucks, loading at the face. No conveyor, no rail, no re-muck bay.
> - Equipment comes off Henry's list. No rentals.
> - Curtis's round cycle (rev C) and Monique's air figures are fixed. Neither will move to suit the trucks.
> - Turnouts stay where drawing NIT-T-110 has them.
>
> **Action item: yours, due Wed 16 Dec**
>
> Select the loader and trucks for the main drive, Sta 10+00 to 47+50, and the number of highway trucks to take the rock away.
>
> Hand over one Excel workbook.
>
> 1. First sheet: the equipment selection sheet. One letter page, printable. Henry mobilizes from it and Curtis runs the heading from it. It needs:
>    - loader and truck model, with unit numbers
>    - trucks working and trucks on site for each reach, with the station and date each added truck is due
>    - time to clear the round against the window, and air needed against air delivered, for each reach
>    - highway trucks and loads per day, and the highest the rock pile will get against the permit
>    - one or two lines on why this pair and not the others
> 2. Behind it: the calculation. Every loader and truck pairing on Henry's list is either worked through or ruled out with the reason and the number. Live formulas, inputs in one place, each input marked with its source. I will change the pull and the swell and expect the rest to follow.
>
> Work to UG-ENG-014 rev 4. If you depart from it anywhere, say where and why on the sheet concerned.
>
> I check these by hand before they go out. Show units, and don't round until the end.
>
> Diane Vasquez  
> Chief Engineer, Underground  
> Tremont Hale Constructors, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_NIT\_offsite\_trucking.eml](inputs/FW_NIT_offsite_trucking.eml) · email, 2 KB
- [NIT-T-110\_haul\_route\_and\_section.pdf](inputs/NIT-T-110_haul_route_and_section.pdf) · PDF, 55 KB
- [NIT\_face\_air\_M\_Carter.eml](inputs/NIT_face_air_M_Carter.eml) · email, 1 KB
- [NIT\_muck\_properties\_memo.pdf](inputs/NIT_muck_properties_memo.pdf) · PDF, 3 KB
- [NIT\_ramp\_time\_study\_Nov2026.csv](inputs/NIT_ramp_time_study_Nov2026.csv) · CSV table, 12 KB
- [NIT\_round\_cycle\_rev\_C.xlsx](inputs/NIT_round_cycle_rev_C.xlsx) · Excel workbook, 7 KB
- [UG-ENG-014\_rev4\_haulage\_basis.docx](inputs/UG-ENG-014_rev4_haulage_basis.docx) · Word document, 38 KB
- [UG\_equipment\_list\_2026-12-04.xlsx](inputs/UG_equipment_list_2026-12-04.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NIT\_main\_drive\_muck\_haulage.xlsx](output/NIT_main_drive_muck_haulage.xlsx) · Excel workbook, 134 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Diane,
>
> The haulage workbook is done: the one-page selection sheet is first, with the calculation behind it.
>
> **Selection: Keldur L60 loader with Norhamn T22 trucks, \$6.56/ton**
> - **Loaders:** LH-601 works and LH-602 is the spare.
> - **Trucks to Sta 16+50:** UT-221 and UT-222 work and UT-224 is the spare.
> - **Trucks from Sta 16+50 (Mon 12 Apr 2027):** UT-224 starts working as the third truck, and UT-223 must be on site as the spare.
> - **Tightest point, Sta 47+50:** 158.0 min against the 165 min window, and 132,200 cfm needed against 139,000 delivered.
> - **Highway trucks:** 7 a day at 5 loads each, so up to 35 loads against an average need of 31.1.
> - **Rock pile:** 1,000 cy at its highest, after a three-day weekend, against the 1,300 cy permit.
>
> No other pair passes. The L60 with T33s would cost \$6.45/ton, but two trucks miss the window from the fourth reach on (167.7 min at Sta 41+00). A third needs more air than Monique can deliver.
>
> **Needs your attention**
> 1. **UT-223 is in the shop until 22 Jan.** It is the only T22 left for the spare. If it isn't ready by 12 Apr, there is no spare until UT-225 comes free in September.
> 2. **Turnout rock.** Curtis's calendar has it hauled on the Sunday it is slashed, but the permit bars Sunday hauling. I left it out of the pile, as his calendar says. After a three-day weekend the pile has room for a turnout only about 7 ft high, so slash on normal weekends or get the Town's agreement.
> 3. **Permit holidays.** The permit gives no list, so I assumed the 2027 legal holidays. Please have Abebe confirm them with the Town.
>
> **When you change the pull or swell**
> - **Upward:** above 9.32 ft of pull, or about 65.7% swell, a round needs a 15th load. It then misses the window at the end of the drive, and the sheet says no pair passes.
> - **Downward:** below about 8.74 ft, or 55.4% swell, the L60 with T33s passes on time and air and is cheaper. The sheet still rules it out because its spare isn't free until 1 Apr. That is my reading of section 7; a YES/NO switch on the Inputs tab turns it off.
>
> There are no departures from UG-ENG-014. I recalculated the workbook at several pulls and swells, and the truck counts and clearing times matched a separate calculation. That was done in LibreOffice, so let Excel recalculate when you first open it. The prepared-by and checked-by lines are blank.
>
> The workbook is `output/NIT_main_drive_muck_haulage.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 3 | 1 |
| Without it | 37 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The equipment choice, truck numbers, clearing times, air and rock pile figures hold up, and the sheet follows changes to the inputs. The faults are loose wording about rejected options and change nothing anyone would do.
- **Nothing** (the middle answer). The equipment choice, unit numbers, dates, times, air and trucking figures hold, and the sheet recalculates properly when inputs change. The faults are side remarks about a rejected option and one air figure; none changes what anyone does.
- **Nothing**. The equipment, truck counts, dates, times and air figures are sound and update when inputs change. The flaws are side remarks about a rejected option and a slightly low air figure; none changes what anyone orders or does.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**
  - Reword the front-sheet formula so it says L60/T33 passes time and air but is out because its spare truck arrives late, then test with lower pull and swell. (15 minutes)
  - Price L60/T33 with the three trucks needed in the last two reaches, so the front sheet and pairs table show about \$7.32, not cheaper; correct the pricing notes. (20 minutes)
- **37 minutes** (counts)
  - Reword the front-sheet formula so the chosen pair is the only one that also has its units and spare on time, then test it with a lower pull and swell. (12 minutes)
  - Price each rejected pair with enough trucks to clear the rock in time, making L60/T33 about \$7.32, and correct the "cheaper" wording and cost notes wherever they appear. (25 minutes)
- **40 minutes**
  - Reword the front sheet's live sentence so it counts spares too and says L60/T33 is out because its spare truck arrives late, then test with lower pull and swell. (15 minutes)
  - Price L60/T33 with the trucks each reach needs to clear in time, carry about \$7.32 through the pair comparison and front sheet, and correct the "cheaper" wording and cost note. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. When the pull or swell is lowered, the front sheet still says the chosen pair is the only one that passes fit, time and air. The next line says L60/T33 passes too. It should say that pair is out because its spare truck arrives late. *(does not work)*
2. The front sheet calls the rejected L60/T33 pair cheaper at \$6.45 a ton. That prices two trucks throughout, which cannot clear the rock in time in the last two reaches. With enough trucks it costs about \$7.32, more than the chosen pair's \$6.56. *(reasoning or advice)*

Slips that would do no harm:

1. The front sheet says the most air delivered anywhere is 151,750 cfm. The ventilation figures give 155,000 cfm at the start of the drive. A fourth truck would need 162,200 cfm, so it is still ruled out. *(fact or figure)*

The verdict: The equipment choice, truck counts, dates, air and highway trucking figures are right and well sourced. The reasons given against the rival pair are flawed: its price is understated, and the explanation turns false when the pull or swell is lowered.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It picks the right loader and trucks, with dates, air and timing on one page, backed by a live calculation that can be checked by hand. | Picks the right loader, trucks and reach-by-reach counts, with named units, dates and a live calculation that can be checked by hand. | Picks the right loader and trucks, names real units with dates, and recalculates the whole selection correctly when pull or swell changes. |
| What holds it back | The reasons given for rejecting L60/T33 are loose: its cost assumes too few trucks, and the wording contradicts itself when pull or swell is lowered. | When pull or swell is lowered, the front-sheet reason for rejecting the L60/T33 pair contradicts itself instead of citing the late spare truck. | The "why this pair" lines call a rejected pair cheaper using too few trucks, and contradict each other when the pull is lowered. |
| Why this grade | The equipment choice, truck counts, dates, air and rock pile figures hold up, and they update when inputs change. The errors sit in comments about a rejected option and would not change what gets mobilized. | The selection, truck counts, dates, air, highway trucks and rock pile are right and traceable. The faults are in wording about a rejected option and do not change what gets mobilized. | The selection, truck counts, dates, air and rock pile figures are right and traceable, on one usable page. The mistakes sit in the explanation of rejected options and would not change what gets mobilized. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The equipment choice, truck counts, dates, air, highway trucks and rock pile figures all hold up, and they update when the inputs change. The flaws are loose wording about rejected options and change nobody's decision.
- **Nothing** (the middle answer). The equipment choice, truck counts, dates, air and rock pile figures are right, and they follow when pull or swell changes. The faults are wording in side notes; none changes what anyone orders or does.
- **Nothing**. The equipment choice, truck counts, dates, air, highway trucks and rock pile figures follow the company's rules and source files. Changing pull or swell updates everything. The few loose phrases about rejected equipment change no decision.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **37 minutes**
  - Rewrite the front sheet's 'only pair' sentence so that, when another pair passes but lacks a timely spare, it says so; then test at 8.7 ft and 55%. (12 minutes)
  - Price the L60 with T33 trucks using three trucks in the last two reaches, about \$7.32, and correct the cost notes, front sheet and message so it reads dearer. (20 minutes)
  - Add the 50-minute-hour step to the sentence, so it reads 14 x 10.75 ÷ (50/60) = 180.6 minutes, in the calculation tabs that feed the front sheet. (5 minutes)
- **40 minutes** (counts)
  - Reword the front-sheet formula so that, when another pair also fits, clears and has enough air, it says only the late spare rules it out; test at 8.7 ft and 55%. (15 minutes)
  - Price the rejected L60/T33 pair with three trucks where two are too slow, about \$7.32, then correct the 'cheaper' wording on the front sheet, pairs table note and message. (20 minutes)
  - Add the 50-minute-hour step to the sentence formula on the L36 tab, so it reads 14 x 10.75 ÷ (50/60) = 180.6, and match the other pair tabs. (5 minutes)
- **46 minutes**
  - Reword the front-sheet formula so that, when another pair also passes fit, time and air, it says only the late spare rules that pair out; test at 8.7 ft and 55%. (15 minutes)
  - Cost the L60 with T33s using the trucks needed to clear each round, about \$7.32, then correct the cost note, the front sheet's "cheaper" wording and the message. (25 minutes)
  - Add the 50-minute-hour step to the sentence built on the calculation tabs, so it reads 14 x 10.75 ÷ (50/60) = 180.6 wherever it appears. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the pull is cut to about 8.7 ft or the swell to 55%, the front sheet still calls the chosen pair the only one that fits, clears the round and has enough air. The L60 with T33 trucks then passes too, and is cheaper; only its late spare rules it out. *(does not work)*
2. The front sheet and message price the rejected L60 with T33 trucks at \$6.45 a ton and the sheet calls it cheaper. That assumes two trucks, which are too slow late in the drive. With the three needed, it costs about \$7.32, more than the chosen \$6.56. *(reasoning or advice)*
3. The front sheet rejects the L36 loader with '14 trips x 10.75 min = 180.6 min'. Those numbers multiply to 150.5, which is inside the 165-minute limit. The line omits the 50-minute-hour adjustment that gives 180.6. The rejection is right, but a hand check would stumble. *(wording)*

Slips that would do no harm:

1. The front sheet says the most air delivered anywhere is 151,750 cfm. The ventilation engineer's figures show 155,000 at the start of the drive. A fourth truck would need 162,200, so the ban on it still holds. *(fact or figure)*

The verdict: The equipment choice, truck counts, dates, air, highway trucks and rock pile figures are all correct, and the workbook recalculates. The faults are in the front sheet's reasons: one turns false when pull or swell is lowered, one price misleads, and one sum is misprinted.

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
| What it does best | It picks the right loader and trucks, and shows reach-by-reach counts, dates, times and air in live, hand-checkable calculations with every input sourced. | It picks the right loader and trucks, with unit numbers, dates, air and rock-pile checks traced to live, sourced calculations. | It picks the right loader and trucks, with unit numbers, dates and spares, and the whole workbook updates correctly when pull or swell changes. |
| What holds it back | The front-page reasons for rejecting other pairs mislead: one sum does not multiply out, and one rejected pair is priced with too few trucks. | Front-sheet reasons for rejecting other pairs mislead: a \$6.45 price based on too few trucks, and arithmetic that fails a hand check. | The reasons for rejecting other pairs contain a misleading \$6.45 cost and a multiplication that does not work when checked by hand. |
| Why this grade | The selection, truck counts, dates, air and rock pile figures hold up and can be used directly. It also flags turnout rock, holidays and a spare in the shop. The errors sit in side explanations, not the decision. | The selection, truck dates, air and highway truck numbers are right and usable on one page. It also flags the truck in the shop and holiday risks. The errors sit in the explanation of rejected options, not the decision. | The equipment choice, truck dates, air, timing and rock pile figures hold up, and real risks are flagged. The errors sit in the explanation of rejected options and do not change what gets mobilized. |

<details>
<summary>1 report that did not hold when checked</summary>

- The work declares 'Departures from UG-ENG-014: none' but adds a pass/fail test that the basis does not have. Section 8 makes a pair pass sections 2, 5 and 6 to be selected, then compares cost. The workbook also rules a pair out on section 7 spare availability, with that switch set to YES by default. This should be declared as a departure, as the brief asked, not labelled 'none'.
  - Dropped: Section 7 itself requires a spare on site, so enforcing it is a fair reading. It is explained on Units, Inputs and in the message, with a switch.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all loads, passes, trips, leg times, clearing times and air for L60/T22, L60/T33 and L36/T22 from inputs/ in separate code: trucks 2/3/3/3/3, 157.9/128.4/140.9/150.7/158.0 min, and 102,200/132,200 cfm all match
- Time study: all 288 readings copied correctly; 6 delay readings dropped; averages 126.0 s, 120.0 s, 45 s, 48 s, 69 s and 78 s confirmed
- Fit checks on all nine pairs (bucket to rock, duct, width, lip, turnout length) match the drawing and the equipment list
- Reach start rounds and dates (round 73 on Mon 12 Apr 2027, end at round 417 on Fri 29 Oct 2027) confirmed by hand
- Unit numbers, status and availability match Henry's list; UT-223 free 22 Jan is correct
- Highway trucks: 77.7 min average run + 12 min, 5 loads each, 31.1 loads a day needed, 7 trucks, under 5 an hour: confirmed
- Rock pile: 600 cy after a normal weekend and 1,000 cy after a three-day weekend confirmed against the calendar and permit
- Recalculated the workbook in LibreOffice at 13 other input sets (pull, swell and the section 7 switch): numbers follow and match my code, no error cells, but one sentence on the first sheet goes wrong at lower pull or swell
- Message break points (9.32 ft, 65.7%, 8.74 ft, 55.4%) confirmed
- First sheet prints on one letter page and is readable

Inspector 2:

- Round quantity worked independently: 125.03 bcy, 200.05 lcy, 285.3 tons, 1.426 tons/lcy. Matches.
- Time study re-averaged with the 6 remarked readings dropped: L60 pass 126 s, L36 pass 120 s, T22 spot 45 s and dump 69 s, T33 spot 48 s and dump 78 s. Matches.
- Fit checked for all nine pairs (duct, bucket to rock, width, lip, 35 ft turnout limit): only L36/T22, L60/T22 and L60/T33 fit. Matches.
- Cycle, clearing time and air recomputed in separate code for every reach of the three worked pairs: L60/T22 gives 157.9, 128.4, 140.9, 150.7 and 158.0 min with 2, 3, 3, 3, 3 trucks, needing 102,200 then 132,200 cfm. Matches.
- Truck-add date: round 73, 37th working day, Mon 12 Apr 2027. Drive ends at round 417, Fri 29 Oct 2027. Correct.
- Highway trucks: 89.7 min round trip, 5 loads each, 31.1 loads a day needed, so 7 trucks. Pile 600 cy after a normal weekend and 1,000 cy after a three-day weekend. Correct.
- Units and availability dates checked against the 4 Dec equipment list: correct.
- Workbook recalculated in LibreOffice for 18 combinations of pull, swell and the spare switch: no formula errors, and the clearing times I compared agree with my code. The 9.32 ft, 65.7%, 8.74 ft and 55.4% thresholds in the message are right.
- At pull 8.7 ft, and at swell 50% and 55%, the reason line on the front sheet becomes false (see first mistake).
- Selection sheet rendered: fits one letter page, nothing clipped or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Muck per round: 341 sf x 1.10 x 9.0 ft / 27 = 125.0 bcy = 285.3 tons at 169 pcf = 200.1 loose cy at 60% swell. Loose density 1.426 tons/lcy.
   - The work **agrees**
2. Pairs ruled out on fit: any pair with Keldur L90 (raised bucket 18'-9" against 18'-0" allowed = 20'-0" less 1'-0" bed less 12 in.); L36 with T33 or T44 and L60 with T44 (bucket lip less than 6 in. above truck side); T44 is also 37'-4" long against turnouts for 35 ft. Left to work through: L36+T22, L60+T22, L60+T33.
   - The work **agrees**
3. L36+T22 fails on time at any truck count: 5 passes x 2.00 min + 0.75 min spot = 10.75 min per load, 14 trips, 180.6 min with the 50-minute hour against a 165 min window.
   - The work **agrees**
4. L60+T33 fails: 10 trips of 30.8 tons. Two trucks take about 168 min at Sta 41+00 and 175 min at Sta 47+50, over the 165 min window. Three trucks need about 162,200 cfm against about 141,600 and 139,000 delivered.
   - The work **agrees**
5. Selected pair: Keldur L60 with Norhamn T22, 3 passes x 2.10 min, 21.1 tons per load (volume governs), 14 trips. Two trucks working to Sta 16+50, three from Sta 16+50 to Sta 47+50. Time to clear at reach ends about 158, 128, 141, 151 and 158 min against 165.
   - The work **agrees**
6. Air for L60+T22 with a 99 bhp service tractor and 14 people: 102,200 cfm with two trucks, 132,200 cfm with three. Delivered: about 151,750 at Sta 16+50 and 139,000 at Sta 47+50. Passes throughout.
   - The work **agrees**
7. On site with spares: LH-601 and LH-602; three T22 trucks at the start on 1 Mar 2027 and four from Sta 16+50, reached at 18 ft per day about Mon 12 Apr 2027. Units UT-221, 222, 223 (out of shop 22 Jan) and 224. Haulage cost about \$6.55 per ton over the drive, against about \$7.31 for L60+T33 if it had passed.
   - The work **agrees**
8. Highway trucks: 12 rounds x 285.3 tons = 3,423 tons per week, over 5 days at 22 tons = 31.1, so at least 32 loads per day. Cycle 77.7 + 12 = 89.7 min gives 5 loads per truck in 8 h, so 7 trucks (35 loads, 770 tons per day); 6 trucks give 660 tons and fall behind. Pile about 600 lcy after a normal weekend and about 1,000 lcy after a three-day weekend (1,200 if Friday's day round is counted as still there), under the 1,300 cy permit limit.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
