# Write the reusable crate assessment method

[All jobs](../../../README.md) › [Management](../../README.md) › [Chief Sustainability Officers](../README.md) › everyday assignment for O\*NET task 15381

> **O\*NET task:** Develop methodologies to assess the viability or success of sustainability initiatives.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a method, with a working calculator, for judging whether a fine art shipper's reusable crates save enough carbon and money, and test it on five months of trips. |
|:---|:---|
| Employer (invented) | Corlears Fine Art Services, Maspeth, Queens, New York, NY |
| To hand over | Method document (Word) and calculator workbook (Excel) |
| Time a person needs from scratch | **30 hours** (three estimates: 29, 30, 32) |
| Left for a person after the AI | **20 minutes**, so 98.9% of a person's time is saved (three judges: 20 minutes, 20 minutes, 35 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct messages: Olga Dean, Natalie Soto**  
> Corlears Fine Art Services, Maspeth, Queens  
> Monday, June 8, 2026
>
> **Olga Dean** 9:41 AM  
> Morning. Got 4 min before the Whitlock call. Reusable crates. We said Weds you'd write the method for deciding if they're working. Need it for the July 8 partners meeting
>
> **Olga Dean** 9:42 AM  
> Two things pls
> 1. The method, written up. Word doc, 4 to 6 pages. Steven and Pamela have to be able to read it and vote on it
> 2. The Excel workbook that does the sums. Edward pastes in the WMS export each quarter and gets the answer. Live formulas, not typed-in numbers
>
> **Olga Dean** 9:44 AM  
> Run Jan to May through it so we see it working on real crates, and put those results in the Word doc. If the data's too thin to call something just say so
>
> **Olga Dean** 9:45 AM  
> What we want from it is in Pamela's notes from Weds. Not asking you for a yes/no on the 40 crates, that's our vote. I want to know how we'd judge it
>
> **Natalie Soto** 9:52 AM  
> OK. Can you send me what Ethan and Steven have?
>
> **Olga Dean** 11:17 AM  
> Sorry, back to back. All in the folder: Ethan's trip export and crate register, Steven's pack specs + costs + last yr's shop log, your emission factors, Kestrel quote, Pamela's notes. Also the note Patricia Santos at Palisades sent you. No reply to her needed yet but the method should be able to answer her
>
> **Olga Dean** 11:18 AM  
> Where you have to make a judgment call, make it and write down why. Steven WILL ask
>
> **Olga Dean** 11:18 AM  
> Both files to me by Mon June 22, I'll send them round. Thx. Running

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Emission\_factors\_rev4.xlsx](inputs/Emission_factors_rev4.xlsx) · Excel workbook, 24 KB
- [Kestrel\_quote\_KQ-26-0583.pdf](inputs/Kestrel_quote_KQ-26-0583.pdf) · PDF, 4 KB
- [Pack\_specs\_and\_shop\_costs.xlsx](inputs/Pack_specs_and_shop_costs.xlsx) · Excel workbook, 37 KB
- [Partners\_meeting\_notes\_2026-06-03.docx](inputs/Partners_meeting_notes_2026-06-03.docx) · Word document, 37 KB
- [Reusable\_crate\_fleet\_register.xlsx](inputs/Reusable_crate_fleet_register.xlsx) · Excel workbook, 42 KB
- [Santos\_carbon\_figure\_request.eml](inputs/Santos_carbon_figure_request.eml) · email, 1 KB
- [WMS\_crate\_trips\_2026-01-05\_to\_05-31.csv](inputs/WMS_crate_trips_2026-01-05_to_05-31.csv) · CSV table, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Reusable\_crate\_method.docx](output/Reusable_crate_method.docx) · Word document, 102 KB
- [Reusable\_crate\_scorecard.xlsx](output/Reusable_crate_scorecard.xlsx) · Excel workbook, 776 KB

Reusable\_crate\_method.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Reusable_crate_method.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Reusable_crate_method.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Olga, the method (Word, 5 pages) and the workbook (Excel, live formulas) are ready to send round. I ran January to May through it, and **it's too early to call any of the three sizes.**
>
> | | Small | Medium | Large | Limit |
> |---|---|---|---|---|
> | Carbon payback, months | 12 | 12 | 13 | 24 |
> | Money payback, months | 27 | 44 | 28 | 36 |
> | Art incidents, finished trips | 0 in 34 | 0 in 22 | 1 in 13 | Wood crates: 3 in 530 |
>
> - **When we can call it:** Small and Medium could get a result from the September 30 run, and Large from December 31 if crates stay this busy.
> - **Steven's point holds:** of 69 finished trips, 37 replaced a new wood crate. Those 37 brought in 97% of the carbon saving and 96% of the money.
> - **Medium's 44 months may fall:** six of its nine crates were still out on May 31, and a trip counts only once the crate is home. If all six come home as expected, it drops to 27.
>
> **Before July 8**
> - Kestrel's quote runs out July 17, before the method can say anything about the 40 crates. If the price matters, ask them now to hold it to the end of October.
> - The quote has more Small and Large crates than last year's wood-crate jobs would keep busy: 18 and 8, against at most 16 and 6.
>
> **Judgment calls Steven may ask about**  
> Each is in section 5 with the reason and, where I could test it, what happens if you go the other way. These move the money figure most:
> - A wood-crate job saves 82% to 89% of a new crate, because some of ours go out twice.
> - January to May is our busy season, so I corrected for it.
> - The lost Small crate still has to be paid for by the other nine.
>
> **What I need from people**
> - **Steven or Ethan:** can you find the estimates for six jobs with no quoted pack? They're listed in section 7. I counted them as soft packs. If the three Large ones were wood crates, Large's money payback drops from 28 months to 18.
> - **Natalie:** was the crate the cause of the art incident on J26-0356? I assumed it was, because the insert cut loose. The other four Large crates need their inserts checked too.
>
> **Patricia Santos:** the method answers her three questions. Palisades also had a third loan, J26-0070, where our crate replaced their own. That one added about 19 kg of CO2e, so it belongs in any total she prints.
>
> I tested the workbook with made-up later quarters and bad data, but in LibreOffice, not Excel. Have Edward do a trial paste before September.
>
> Files are in output/:
> - Reusable_crate_method.docx
> - Reusable_crate_scorecard.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 4 | 2 |
| Without it | 22 minutes | 2 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The paper gives the partners a clear method to vote on, and the workbook runs it correctly. The slips are in side comparisons and unstated details; none changes a result, a limit or the "too early" finding.
- **22 minutes** (counts). The method, workbook and trial results are sound and answer the request. But partners would be voting on a rule with an unstated clash, and the supplier advice misses an obstacle. Both need only a few added sentences.
  - State in the voting rules that an art-damage alarm overrides "too early", and that a fleet-wide alarm stops every size, as the workbook already does. (10 minutes)
  - Tell partners that October's likely results cannot justify Kestrel's 40-crate minimum, so ask for a smaller minimum order or a price hold into January. (12 minutes)
- **25 minutes**. The method, workbook and January to May results are sound and answer the request. Two short additions are needed because partners vote on these rules and may act on the supplier advice. The other faults change no result.
  - Say plainly that by October the method could back at most 33 crates, and 39 across all sizes, below Kestrel's 40-crate minimum; adjust the advice on holding the price. (15 minutes)
  - State in the voting rules that an art-damage alarm overrides "too early", and that a fleet-wide alarm stops every size, as the workbook already does. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The paper suggests asking Kestrel to hold its price to the end of October. By its own figures, only Small and Medium can be judged then, and all three size caps total 39, below the 40-crate minimum. It never says so. *(reasoning or advice)*
2. The voting rules don't say which result wins when a size has too little data but an art alarm sounds. The workbook says STOP, and a fleet-wide alarm stops even sizes with no incidents. The paper should state this. *(missing)*

Slips that would do no harm:

1. The test of losing more crates leaves out the Small crate already lost, so further losses appear to speed up Small's carbon payback. Small should read about 13 months for carbon and 32 for money, not 12 and 28. *(fact or figure)*
2. The effect of always comparing with a new wood crate is overstated because a second allowance, for reused wood crates, is also switched off. Changing only the comparison gives carbon 7/7/8 and money 13/17/16 months, not 6/6/7 and 10/13/13. *(fact or figure)*
3. The paper says Large cannot be judged until its three missing quotes are found. At the required 30 finished trips, those three gaps still leave 90% on record, which passes the paper's own test. *(reasoning or advice)*
4. The paper says treating an unknown pack as a soft pack gives the least credit, so a blank never helps. A client's own crate earns zero, so leaving that field blank makes the result look slightly better. *(reasoning or advice)*

The verdict: A clear, votable method with a working workbook, sound payback figures and an honest \"too early\" result. Its weak spots are advice on the 40-crate quote that its own limits contradict, an unstated rule for art alarms, and a few misstated side tests.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | better | about the same |
| What it does best | It turns the partners' loose wishes into a votable method with clear rules, and a live workbook that shows it working on real trips. | It turns the partners' notes into a votable rule with live sums, credits each trip against the pack really replaced, and honestly calls the data too early. | It turns the partners' loose wishes into a votable method, backed by a live workbook that shows why January to May is too early to call. |
| What holds it back | It suggests holding Kestrel's price to October without saying the method could not then support the 40-crate minimum order. | It suggests holding Kestrel's price to October without saying the workbook's caps total 39, under the 40-crate minimum, and leaves alarm-versus-too-early precedence unstated. | It suggests holding Kestrel's price to October without saying its own caps and timing cannot then support a 40-crate order. |
| Why this grade | It answers everything the partners asked, admits the data is too thin, explains each judgment call and gives Edward a working tool. The October price advice and the unstated alarm rule need a sentence each, not a rewrite. | Both files do what was asked: a short, plain paper the partners can vote on and a working quarterly workbook. The gaps need a couple of added sentences and do not change the main results. | Every request is met: a five-page votable method, a working live workbook, honest "too early" results, explained judgment calls and client wording. The unstated alarm rule and Kestrel gap need a sentence each; headline figures stand. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The method, worked results and live workbook do what was asked and can be voted on. But the paper's advice on the supplier's quote misleads, and one line contradicts its own pass rule. Both are quick text fixes.
  - Correct the advice on holding Kestrel's quote: by October the method could support at most 33 crates, and 39 across all sizes, below the supplier's 40-crate minimum. (15 minutes)
  - Correct the line saying Large crates are inside the money limit; the paper's own rule and the workbook both say that is not yet clear. (5 minutes)
- **20 minutes** (counts). The method, workbook and \"too early\" results are sound and ready for a vote. But the supplier advice leads partners towards an order the method could never support, and one sentence contradicts the paper's own pass rule.
  - Say beside the advice to hold Kestrel's quote that the method could support at most 33 crates by October and 39 ever, so the 40-crate minimum also needs negotiating. (15 minutes)
  - Correct the sentence saying Large crates are inside the money limit; their range runs from 19 to 56 months, so the paper's own rule makes them not clear. (5 minutes)
- **35 minutes**. The method, workbook and main finding are sound and answer the request. But the partners would vote on a paper whose supplier advice cannot lead to a valid order, and which contradicts its own rule on Large crates.
  - Correct the advice on holding Kestrel's quote: by October the method could support at most 33 crates, and 39 across all sizes, below the supplier's 40-crate minimum. (15 minutes)
  - Reword the line saying Large's money payback is inside the limit; its range runs from 19 to 56 months, so under the paper's own rule it is not clear. (5 minutes)
  - Fix the comparison figures for always assuming a new wood crate, which change two assumptions at once; changing one gives about 13, 17 and 16 months. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The paper suggests holding Kestrel's quote to the end of October. By then the method could back at most 33 Small and Medium crates, because Large waits until December 31. Even all three caps total 39, below the 40-crate minimum, and the paper never says so. *(reasoning or advice)*
2. The paper says Large's money payback is "inside the limit". Its own rule needs the whole range under 36 months, and Large runs from 19 to 56. The workbook correctly marks it "not clear". *(fact or figure)*
3. The cover message says three judgment calls move the money figure most, including the lost Small crate. The paper's own table shows that comparing with the quoted pack matters far more, so Olga would prepare for the wrong questions. *(fact or figure)*
4. The paper says Large cannot be judged until three missing quotes are found. Under its own 90% rule, Large passes at 30 finished trips with those three still blank, if every later trip has its quoted pack recorded. *(fact or figure)*

Slips that would do no harm:

1. The "other way" figures for comparing with the quoted pack reverse two judgment calls at once, though the workbook says each line changes one. Changing only that call gives money payback of about 13, 17 and 16 months, not 10, 13 and 13. *(fact or figure)*
2. The paper says treating an unknown pack as a soft pack gives the least credit, so a blank never helps. A client's own crate gets no credit at all, so a blank on one of those jobs would flatter the result. *(reasoning or advice)*

The verdict: A clear, votable method and a working live workbook, with sound core figures and an honest \"too early to call\". The advice on holding Kestrel's quote does not fit the method's own dates and limits, and several statements about Large and the key judgment calls are wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It turns the partners' notes into clear, votable rules, backed by a live workbook that tests each main judgment call and admits the data is thin. | It gives partners a votable method with clear buy, fix and stop rules, backed by a live workbook that Edward can rerun each quarter. | Gives partners a votable decision method with clear rules, backed by a live, self-checking workbook that honestly says it is too early to call. |
| What holds it back | It suggests holding Kestrel's quote to October without saying the method could not support a 40-crate order by then. | Its advice to hold the Kestrel quote to October ignores that its own caps could never support the 40-crate minimum. | Advises holding the Kestrel quote to October without saying the method could not support the 40-crate minimum by then. |
| Why this grade | Partners can vote on it, and Edward can run it each quarter. It handles reused wood crates, seasonality and rare incidents better than most would. The errors are a few misleading sentences; the main results and rules stand. | Everything asked for is there and works: a readable method, a live workbook, honest "too early" results and reasoned judgment calls. The errors sit in side advice and wording, not in the method or main figures. | Everything asked for is there and usable: readable rules, real results, reasoned judgment calls, client wording and a working workbook. A few misstatements about Large and the quote need correcting, but the method and results stand. |

<details>
<summary>1 report that did not hold when checked</summary>

- Presents 27 months as what Medium's money payback will become once the six open crates return. The 27 credits all six trips as finished on May 31 and adds no further crate-months. The method charges every crate's days until the run date, so the figure would be well above 27 by the time they are home, unless other new trips add savings.
  - Dropped: A labelled what-if, worded 'may fall'. The higher figures assume no new trips; with new trips at the present pace I get about 26 months.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 69 closed trips from the CSV, pack specs and factors in Python. Carbon and money totals before repairs match the workbook in every size, and net of repairs they give the stated 566 / 892 / 754 kg and \$2,939 / \$2,430 / \$3,531.
- Checked the copied inputs (2025 shop log, factors, weights, costs, Kestrel quote) against the source files. No copying errors found.
- Checked the two worked trips (J26-0170 and J26-0248), the four empties flown home (755 kg, \$2,270) and the 37 / 25 / 1 / 6 split. All correct.
- Recalculated the art alarm (Fisher test). A third fleet incident, or a second in Large before roughly 40 trips, does trigger it as stated.
- Recalculated the workbook in LibreOffice. The results page reproduces and all 20 checks pass.
- Ran the Job figure page for J26-0272, J26-0070, J26-0340 and J26-0125. The 21 kg, -19 kg and 42 kg figures hold, and open jobs are blocked from giving wording.
- Added 17 made-up closed Large trips with a December 31 run date and left the three blank packs blank. Large was called, so the stated need for the missing quotes is wrong.
- Compared the crate caps and first-call dates with the 40-crate minimum and the advice to hold the quote to the end of October. They do not fit together.
- Compared the message's list of calls that move money most with the section 5 table and the What if sheet. The list is wrong.
- Looked at all five pages of the Word document and the Results page. Everything is legible and the chart matches the figures.

Inspector 2:

- Recomputed all 69 closed trips from the CSV, pack specs and factors in separate code: net carbon and money by size match Working before repairs, and repairs match the register.
- Compared WMS paste, Fleet and Repairs cell by cell with the input files: no differences.
- Traced formulas on Trip sums, Crate sums, Working, What if, Job figure and Checks: payback, season index, reissue share, ranges and crate caps work as described.
- Recomputed the art alarm (Fisher test): a third incident across the fleet, or a second in Large before roughly 40 trips, does trip it.
- Recalculated in LibreOffice: the base case reproduces every result shown.
- Job figure run for J26-0070, 0340, 0415, 0125, 0356 and 0054: the 19 kg added and 41/42 kg forecasts are right, and open or unknown-pack jobs are blocked.
- Made-up September 30 export with Large at 30 closed trips and its three blanks left in: quoted-pack test passes at exactly 90% and Large is called.
- Re-ran the 'always a wood crate' alternative with the reissue discount kept: results differ from those in the Word doc.
- Rolled the Medium 'all six home' figure forward to June 30, July 12 and July 31: it does not stay at 27 months.
- Viewed all five Word pages and the main workbook pages: readable, 5 pages, chart labels match the figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Trip base: the export has 83 rows, 69 CLOSED and 14 OPEN. Closed trips are 34 S, 22 M, 13 L. Of the closed trips 37 replaced a new wood crate, 18 a soft pack, 7 a travel frame, 1 a client crate, and 6 are blank (3 S, 3 L). So only about 59% of the 63 closed trips with a known pack spec displaced a new wood crate, and the baseline must be the pack quoted on each job, not a new crate every time.
   - The work **agrees**
2. Embodied carbon per unit including disposal (lb x 0.4536 x (making + disposal factor)): reusable S 129.6, M 229.0, L 389.0 kg CO2e; new wood crate S 34.4, M 67.1, L 124.9; travel frame 9.9, 18.4, 32.6; soft pack 6.0, 10.7, 18.6.
   - The work **agrees**
3. Wood crates are sometimes reissued. The 2025 log gives uses per crate (built + reissued) / built = S 250/212 = 1.18, M 200/164 = 1.22, L 80/71 = 1.13. Dividing by these gives a wood baseline of about 29, 55 and 111 kg CO2e per use.
   - The work **agrees**
4. Net carbon saving per closed trip after inserts, repairs and the freight difference (reusable tare both ways against replaced pack tare out, and back only when return\_load is ART): about S 17 to 19, M 42, L 60 to 78 kg CO2e. The low end treats blank specs as soft pack, the high end spreads them by the observed mix. Trips to break even: S about 7, M 5 to 6, L 5 to 6.5.
   - The work **agrees**
5. Carbon test (24 months): all three sizes pass. Closed trips over crate-years in service (S 3.29, M 3.01, L 1.71, allowing for the March lot and the RC-S07 write-off) give 10.3, 7.3 and 7.6 trips a year, so payback is about 8 to 9 months S, 9 M, 8 to 10 L. A seasonal adjustment (Jan to May was 50% of 2025 crated jobs but 41% of the year) adds about 20%. Counting open trips as well shortens it.
   - The work **agrees**
6. Money test (36 months), at purchase price paid, net cost saving per closed trip after repairs: S about \$87 to \$99, M \$110, L \$272 to \$401. Payback is about 17 to 20 months S, 35 to 36 M, 15 to 23 L. S and L pass. M is too close to call: about 28 months if open trips count in the trip rate, about 43 if closed trips are seasonally adjusted.
   - The work **differs, and the work is right**: Work's 27/44/28 adds the season correction and the lost crate, both explained; Medium is still unclear.
7. To date the fleet has not repaid its own manufacture: about 2,300 to 2,600 kg CO2e net saved on closed trips against 5,302 kg embodied in all 24 crates. One trip, RC-M04 to Hong Kong, gives about 383 of the M total of 928 kg. Without it M saves about 26 kg a trip and pays back in about 15 months. Four empties flown home (RC-S03, RC-M07, RC-S09, RC-L04) each wiped out that trip's carbon saving.
   - The work **agrees**
8. Art safety: 1 incident in 69 closed trips (RC-L02, Chicago) against 3 in 530 wood crate jobs in 2025 (0.57%). At the wood rate there is roughly a one in three chance of at least one incident in 69 trips, so the data cannot show the reusables are better or worse. Kestrel's 94% is not usable: it covers manufacturing only, assumes 100 uses, compares with a new wood crate every time, and leaves out transport, inserts and empty returns.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
