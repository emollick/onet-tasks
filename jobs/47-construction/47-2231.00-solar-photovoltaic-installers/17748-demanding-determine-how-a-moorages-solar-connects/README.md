# Determine how a moorage's solar connects

[All jobs](../../../README.md) › [Construction](../../README.md) › [Solar Photovoltaic Installers](../README.md) › demanding assignment for O\*NET task 17748

> **O\*NET task:** Determine connection interfaces for additional subpanels or for connecting photovoltaic (PV) systems with utility services or other power generation sources.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide where twenty houseboat solar systems, a shop array and two new panels connect to a moorage's shared electrical service, and what existing equipment must change. |
|:---|:---|
| Employer (invented) | Oxbow Marine Electric LLC, a small dock and marine electrical contractor, Portland, OR |
| To hand over | Excel connection schedule (three sheets), one-sheet 11 x 17 one-line diagram in PDF, and a Word letter to the co-op board of up to two pages |
| Time a person needs from scratch | **28 hours** (three estimates: 27, 28, 32) |
| Left for a person after the AI | **35 minutes**, so 97.9% of a person's time is saved (three judges: 33 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Harvey <latoya@oxbowmarineelectric.com>  
> **To:** Minh Perez <minh@oxbowmarineelectric.com>  
> **Date:** Tuesday, August 18, 2026, 7:12 AM  
> **Subject:** Heron Reach: how everything ties in
>
> Minh,
>
> Heron Reach is yours. The board meets Tuesday the 25th and I told them we'd walk in with one answer on how everything connects. I need it on my desk Friday noon.
>
> What's tying in: 20 houses of solar, the shop roof array, the car charger panel and the dock services panel. Work out where and how each one connects, and what has to change in the existing gear for that to be legal. I want them to get as much of what they signed for as the gear will carry. Everything has to be doable in the October shutdown with parts we can actually get.
>
> Three things back:
>
> 1. **Connection schedule, Excel (.xlsx).** A line for every house with solar, the shop array and both new panels. A second sheet with every change to the existing gear. A third with the arithmetic, so I can check it.
> 2. **One-line, PDF, one 11 x 17 sheet.** The moorage as it will be when we're done. It goes in with the utility application.
> 3. **Letter to the board, Word (.docx), two pages max.** Addressed to Kathleen Payne, for my signature. What's different from what people signed up for, what it means for them, and what the board has to decide. They're boat people, not electricians.
>
> Harold's survey, the sign-ups, a year of feeder readings, the old one-line, the minutes, the inverter sheet, the generator report, and the replies from the utility, the switchboard maker and the supply house are in the folder. So is our office sheet on how we write these up.
>
> I'm on the barge at St. Johns through Thursday with no signal. If something's a judgment call, make it and tell me why.
>
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_electrical\_survey\_Jul-2026.pdf](inputs/01_electrical_survey_Jul-2026.pdf) · PDF, 140 KB
- [02\_solar\_signups.xlsx](inputs/02_solar_signups.xlsx) · Excel workbook, 6 KB
- [03\_feeder\_amps\_15min\_Aug25-Jul26.csv](inputs/03_feeder_amps_15min_Aug25-Jul26.csv) · CSV table, 2.2 MB
- [04\_one-line\_record\_drawing\_2016.pdf](inputs/04_one-line_record_drawing_2016.pdf) · PDF, 41 KB
- [05\_board\_minutes\_28-Jul-2026.docx](inputs/05_board_minutes_28-Jul-2026.docx) · Word document, 37 KB
- [06\_Tern\_Power\_inverter\_datasheet.pdf](inputs/06_Tern_Power_inverter_datasheet.pdf) · PDF, 41 KB
- [07\_supplier\_quote\_Q-58213.pdf](inputs/07_supplier_quote_Q-58213.pdf) · PDF, 82 KB
- [08\_generator\_service\_report\_Jun-2026.pdf](inputs/08_generator_service_report_Jun-2026.pdf) · PDF, 41 KB
- [09\_utility\_pre-application\_reply.eml](inputs/09_utility_pre-application_reply.eml) · email, 2 KB
- [10\_switchboard\_maker\_reply.eml](inputs/10_switchboard_maker_reply.eml) · email, 2 KB
- [11\_office\_sheet\_7\_connections.docx](inputs/11_office_sheet_7_connections.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Heron\_Reach\_Board\_Letter.docx](output/Heron_Reach_Board_Letter.docx) · Word document, 39 KB
- [Heron\_Reach\_Connection\_Schedule.xlsx](output/Heron_Reach_Connection_Schedule.xlsx) · Excel workbook, 35 KB
- [Heron\_Reach\_One-Line.pdf](output/Heron_Reach_One-Line.pdf) · PDF, 15 KB

Heron\_Reach\_One-Line.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Heron_Reach_One-Line.pdf, page 1" width="420"></a>

Heron\_Reach\_Board\_Letter.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Heron_Reach_Board_Letter.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Latoya,
>
> The connection schedule, the one-line and the board letter are ready. Everything you listed ties in during the October shutdown, with no outside engineer. The gear won't carry all the solar at full output, so each house gets an export limit.
>
> **The answer**
> - **Houses:** all 20 connect, each exporting 11 A at most (2.3 kW). What the house uses itself is on top of that. Dock B sets the number.
> - **Shop array:** it goes in the shop panel, exporting up to 39 A per phase (14 kW). The line-side tap we sold can't be done.
> - **Main:** the dial goes to 0.8 (960 A) and gets sealed. Docks A and B drop to 300 A breakers.
> - **Dock C:** it moves off the generator panel to switchboard space 8.
> - **Chargers:** space 7, 150 A.
> - **Dock services:** fed from the generator panel, not Dock A. On Dock A it would cut every house to 7 A.
>
> **My judgment calls**
> - **B6 already has solar.** The utility has no record of it and it can't be turned down. I counted it at its full 22 A. If it were shut off, houses could go to 15 A, but the shop would drop to 9 A. The letter asks the board to leave it running.
> - **Dock C loses backup power.** The letter says so plainly and asks the board to approve it.
> - **A5 and B8 need new panels.** They have Federal Pacific and Zinsco panels.
> - **A4, B9 and C2 tap outside, ahead of the panel.**
> - **B5 needs a TP-5000H.** The inverter we sold won't start on 208 V.
>
> **What I need from you**
> 1. **Your price by Tuesday.** The letter says you'll bring it. Supply-house cost for the quoted parts is \$10,465 for co-op gear and \$5,366 for the houses. That leaves out labor, wire and the new panels.
> 2. **An order for the Dock B breaker by September 4.** It takes five weeks, so ordering that day lands it October 9.
> 3. **Are you all right with two lines in the letter?** It invites owners of larger systems to call you about downsizing, and it asks the board who pays for work inside houses.
>
> **Still open**
> - **Not on the quote:** the shop's 70 A breaker, both new panels, and the Tern CT kits. No inverter can be turned on without its CT kit.
> - **Breaker interrupting ratings:** the quote gives none. Get them confirmed before ordering.
> - **Question for the city:** do the Dock A and Dock C feeder changes trigger a ground-fault trip requirement? I assumed not. If they do, nothing on the quote fits Dock C.
> - **Code articles:** there was no code book in the folder. Check the article numbers against yours before filing.
> - **Crew size:** I didn't know it. Twenty houses in three days needs several crews.
> - **One-line:** "Drawn" and "Checked" are blank for you to fill in.
>
> Minh
>
> Files are in output/:
> - Heron_Reach_Connection_Schedule.xlsx
> - Heron_Reach_One-Line.pdf
> - Heron_Reach_Board_Letter.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **33 minutes**. The design, schedule and drawing are sound and usable. But the letter asks the board to decide while leaving out conditions on the October date, the older solar's standing, and the small feed to the dock panel.
  - In the board letter, make the October promise conditional: several needed parts have no price or delivery date, and a pending city answer could stop the Dock C move. (15 minutes)
  - In the letter's B6 section, say its old solar runs without a utility agreement, and that letting it send out double departs from the board's July equal-limit vote. (10 minutes)
  - Tell the board its 100 amp dock services panel will get only a 30 amp feed, enough for today's equipment with nothing spare. (8 minutes)
- **35 minutes** (counts). The design, schedule and drawing are sound and usable. The board letter needs a few added sentences first, because it promises October too firmly and leaves out facts the board needs before voting.
  - Qualify the letter's October promise: several needed parts have no price or delivery date, and a pending city answer on safety trips could hold up moving Dock C. (15 minutes)
  - Tell the board that house B6's old solar runs without a utility agreement, and that leaving it unlimited is an exception to their July equal-limit vote. (10 minutes)
  - Tell the board the 100 amp dock services panel will have only a 30 amp feed, enough for today's planned load with nothing spare. (10 minutes)
- **40 minutes**. The connection plan, drawing and arithmetic are sound and usable. The board letter, though, promises October too firmly and leaves out facts the board needs before voting on house B6, Dock C and the dock services panel.
  - Change the board letter's firm October promise to say it depends on parts still without prices or delivery dates, and on a city answer that could stop the Dock C move. (15 minutes)
  - Tell the board that house B6's old solar has no utility agreement, and that leaving it at twice the others' limit departs from their July equal-limit vote. (10 minutes)
  - Settle whether a 30 amp feed to the 100 amp dock services panel is acceptable, and tell the board plainly that it leaves no spare capacity. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The board letter promises everything can be connected in October. It leaves out that several needed parts have no price or delivery date, and that a pending city answer could stop the Dock C move. It should state those conditions. *(reasoning or advice)*
2. The letter recommends leaving house B6's old solar running without saying it operates with no utility agreement. Nor does it say that letting B6 send out twice the others' limit departs from the board's July equal-limit vote. *(reasoning or advice)*
3. The letter says the utility has not approved solar feeding the generator. The utility only said the generator may not run in parallel with its grid. The real reason is that solar would push power into a lightly loaded generator. *(fact or figure)*
4. The board asked for a 100 amp dock services panel. The design feeds it through a 30 amp breaker with no spare capacity, and neither the letter nor the cover message says so. *(missing)*

Slips that would do no harm:

1. The letter says the Dock B breaker cannot be returned. The supplier's quote says that applies only once its trip plug is fitted. *(fact or figure)*
2. The arithmetic sheet says everything except the yellow cells calculates from inputs. In the alternatives table, one house limit is typed in and three others use typed numbers, so they would not update. Today's values are correct. *(layout or craft)*
3. The one-line drawing uses the letters DS for both the lockable solar disconnect and the dock services panel, and the legend explains neither. Nearby labels make the meaning clear. *(layout or craft)*

The verdict: The engineering is sound: every connection, breaker size and solar limit checks out against the site records, and the schedule is usable in the field. The board letter is weaker, overpromising October and leaving out facts the board needs about house B6 and the dock services panel.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | about the same |
| What it does best | It finds a workable limit and legal connection for every house, catching nearly every trap in the survey, with arithmetic that can be checked. | Every house gets a buildable line with exact position, breaker, prep work and limit, backed by phase-by-phase arithmetic that holds together. | It finds a legal, buildable connection for every house and traces the 11 amp limit through checkable arithmetic on every bus. |
| What holds it back | The board letter promises October too firmly, leaving out unpriced parts, the open city question and B6's missing utility agreement. | The board letter promises October too firmly and leaves out unpriced parts, the open city question and B6 running with no utility agreement. | The board letter promises October too firmly, leaving out unpriced parts, the open city question and B6's missing utility agreement. |
| Why this grade | The engineering is right and detailed enough to build from, and the drawing is ready to file. The letter needs a few added sentences about conditions, most of which the cover message already gives Latoya. Few working professionals would match it. | The electrical design is sound and catches traps many installers would miss, such as the unlisted B6 solar and the Dock B breaker. The letter needs a few added sentences, and the cover message already flags most of them. | The engineering is right, and it catches hazards most installers would miss, such as reverse-feed breakers, generator backfeed and unsafe panels. The letter needs a few added sentences, but the cover message and schedule already flag most of those gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the request and all inputs first and worked out my own answers in code. Bus room is 192 A at the MSB, 80 A at PC-A, 80 A at PC-B and 120 A at PC-C. House limit is 11 A, set by Dock B phase C with B6 included (77.2 A, against 82.4 A at 12 A). Shop limit is 39 A. All match the submission.
- Re-ran the year of feeder readings (35,040 rows). Peaks are main 583 A, Dock A 228 A, Dock B 233 A, CB4 137 A and SP 96 A, with the dates stated. The 52 Tuesday generator exercises and the 183 A and 501 A daytime highs also match.
- Main dial: 897 A required rules out 0.7 (840 A), so 0.8 (960 A) is right. Chargers at 110.9 A x 1.25 = 138.6 A fit on 150 A. Dock services at 24 A x 1.25 = 30 A. All match.
- Checked all 20 houses, B6 and the shop panel against the survey sheets: bus, main, station breaker, open positions, feed end and calculated load. Every position and every 100% / 120% check holds.
- Checked the special cases: A4 and B9 taps, C2 portable generator, A5 and B8 old panels, A6 centre-fed, A8 subpanel, A9 main lugs, B2 and B3 positions, B5 inverter with no 208 V profile. All handled correctly.
- Contract numbers, array sizes, inverter models and 208 V ratings match the sign-ups and the data sheet. Nameplate total of 137.78 kVA and fee of \$375.55 are correct and under 150 kW.
- Alternatives re-computed: dock services on PC-A gives 7 A; B6 off gives 15 A houses and 9 A shop; B6 re-equipped gives 13 A and 23 A; 600 A dock bus gives 14 A and 2 A. All correct.
- Parts prices, quote lines, lead times and totals (\$10,465 and \$5,366) match the quote. An order on Sep 4 plus 5 weeks is Oct 9.
- One-line: one 11 x 17 sheet (1224 x 792 pt), title block complete, readable, no overlaps, house groups and figures agree with the schedule.
- Letter: two pages, addressed to Kathleen Payne, decisions first, no article numbers. Its midday usage claim (about 1 to 1.5 kW) matches the readings (1.5 kW Dock A, 1.1 kW Dock B). Checked its statements against the utility email, the minutes and the quote.

Inspector 2:

- Feeder CSV: 35,040 readings, no gaps. Peaks are main 583 A, Dock A 228, Dock B 233, CB4 137 and shop 96, all matching. The 52 Tuesday generator gaps and the 09:00-16:00 maxima (183 A and 501 A) also match.
- Main and feeder sizing: 583 x 1.25 + 138.6 + 30 = 897 A, so 0.8 (960 A) is the lowest dial setting that works. Dock A needs 285 A and Dock B 291 A, both within 300 A. Correct.
- House limit by vector sum with B6 at 22.24 A: 11 A passes at 77.2 A against 80 A, and 12 A fails at 82.4 A. The shop is left 39 A. Correct.
- B6 alternatives (13 A / 23 A and 15 A / 9 A), dock services on PC-A (7 A) and the 600 A power center (14 A / 2 A) all reproduce.
- All 20 house lines checked against the survey sheets for bus rating, protecting breaker, open positions, feed end, phases and contract number. All are right, including A6, A8, A9, B2, B3, B12, C2 and C6.
- Inverter data at 208 V, the TP-3800H swap at B5, breaker sizes and CT kit sizes match the data sheet.
- Utility nameplate total is 137.78 kVA, under the 150 kW limit, and the fee is \$375.55. Correct.
- Quote prices, lead times and totals (\$10,465 and \$5,366) match Q-58213. Order dates work for October 13.
- Workbook recalculated in LibreOffice: every stored value matches and there are no errors.
- One-line is 11 x 17 and readable, with house counts (16 + 3 + 1), wire sizes, bus table and title block agreeing with the schedule.
- Letter is two pages with no article numbers, and the midday house use of 1 to 1.5 kW is supported by the CSV (about 1.5 on Dock A, 1.1 on Dock B).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BASIS. 2023 NEC 705.12 as adopted in Oregon; paragraph numbers from other editions are fine. Load-side bus tests: (1) breaker protecting the bus + 125% of solar current no more than the bus rating, solar breaker in any position; or (2) the same sum no more than 120% of the bus rating if the solar breaker is at the end opposite the feed (either single end of a center-fed panel in a dwelling). The sum-of-all-breakers test fails at every bus that needs it. The breaker protecting a house bus is the smaller of the dock station breaker and the panel main. Every bus the solar passes through must pass: house, dock power center, MSB.
   - The work **agrees**
2. DEMAND. Highest phase, 15-minute, full year; all in January 2026 except the shop. MAIN 583 A, CB2 Dock A 228, CB3 Dock B 233, CB4 (SB including Dock C) 137, CB5 shop 96. NEC 220.87, x 1.25: 729, 285, 291, 171, 120. Summer months alone show about half of this and must not be used.
   - The work **agrees**
3. NEW LOADS. Chargers: 2 x 32 A per phase pair = 64 A, x 1.732 = 110.9 A line, x 1.25 = 138.6 A, so a 150 A breaker. Dock services: 24 x 1.25 = 30 A.
   - The work **agrees**
4. DOCK BREAKERS. A: 285, so 300 A. B: 291, so 300 A. Each leaves (400 - 300)/1.25 = 80 A of solar on the worst phase. Dock C: a 250 A breaker on a 400 A bus leaves 120 A, no problem. Dock C demand, taken safely as all of CB4, is 171 A, or 201 A with dock services added.
   - The work **agrees**
5. NEW SOLAR HOUSES BY PHASE PAIR (AB/BC/CA). A 3/3/2. B 2/3/3, plus B6 existing on CA at 22.24 A. C 1/2/1. Total 6/8/6.<br>Line currents add as vectors. For phase C: square root of (BC squared + CA squared + BC x CA). At 11 A, Dock B phase C has BC 33 and CA 55.24, giving 77.2 A (pass). At 12 A it is 82.4 A (fail). Dock A alone would allow 15 A (77.9 A). Dock B without B6 would also give 15 A. The board voted for one equal limit on all docks, so 11 A for all, about 2.3 kVA of export per house. Use inside the house is not limited.
   - The work **agrees**
6. MSB. 729 + 138.6 + 30 = 897 A, so dial 0.8 = 960 A. Without the chargers it would be 759 A (wrongly 0.7). Adding the separate dock peaks gives about 1,050 A (wrongly 0.9). Solar room is (1200 - 960)/1.25 = 192 A. Houses plus B6 use 134 / 134 / 152.6 A on phases A / B / C. A balanced 39 A shop export brings phase C to 191.6 A; 40 A gives 192.6 A (fail). Seal the cover (NEC 240.6(C)), since the room is unlocked. Ignoring phase imbalance gives about 52 A for the shop, which is wrong.
   - The work **agrees**
7. SHOP. TP-20K-208, 55.5 A, 69.4 A at 125%, 70 A breaker, bottom of SP: 269.4 is within 270 A. Export limit 39 A, about 14 kVA.
   - The work **agrees**
8. MSB SPACES. Only 7 and 8 are free, 250 A maximum: Dock C 250 A in 8 and chargers 150 A in 7, or the reverse. Space 4 keeps feeding the transfer switch.
   - The work **agrees**
9. HOUSES (breaker and place). 125% currents: TP-5000H 24.0 A gives 30 A; TP-6000H 28.8 A gives 36 A, 40 A breaker; TP-7600H 32 A gives 40 A.<br>A1: 30 A, bottom. A2: 40 A, top right as sold. A4: feeder connection, 40 A fuses. A5: new panel, then 30 A at the far end. A6: 40 A, bottom end only (center-fed). A8: 30 A in the upper deck sub (60 + 30 = 90 on a 100 A bus), and move the 60 A sub-feed to the bottom of the main panel. A9: dock breaker 125 to 100 A (calculated load 79 A), then 40 A at the bottom. A10: 30 A, bottom.<br>B1: 30 A, any open space. B2: move heat pump to top right, solar 40 A bottom right. B3: 40 A, top left (bottom-fed). B5: TP-5000H in place of TP-3800H, 30 A, bottom; its 3.52 kW array is within the input range. B8: new panel, then 30 A at the far end. B9: feeder connection, 30 A fuses. B10: 40 A, bottom. B12: 40 A, any space (125 + 40 = 165 on 200 A).<br>C1: 30 A, bottom. C2: feeder connection ahead of the main, 40 A fuses. C5: 40 A, bottom. C6: 30 A, the open pair on the left (100 + 30 = 130 on 200 A).
   - The work **agrees**
10. UTILITY. Nameplate at 208 V: 10 x 4.99 + 5 x 5.99 + 5 x 6.66 + B6 4.63 + shop 20.0 = about 138 kW, under the 150 kW no-study limit. No credit is given for export limits. B6 must be declared.
   - The work **agrees**
11. TIMING. The Dock B breaker is five weeks from order, so order by 8 September for 13 October. A larger dock power center (34 weeks, \$46,900) and the engineered route (about ten weeks, customer has not agreed) are later options only. It is fair to mention that a larger PC-B, or bringing B6 under a limit, could raise the house limit later at the expense of the shop's share.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Dock services on SB (best, keeps heat trace on the generator), PC-C or SP. Noting that the generator will run even more lightly loaded once Dock C leaves, and needs load-bank testing, shows quality but is not required. Do not penalize follow-on arithmetic twice for one earlier error, except where a criterion says so.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Dock C sits behind the generator transfer switch. The 2016 one-line shows it on the MSB. Only the survey's SB sheet, the generator report and the Tuesday 10:00 zeros in the CB4 readings show the 2019 change. A professional moves Dock C back to the MSB and tells the board it loses backup power.
- Solar current passes through three levels of bus. House panels mostly pass, but the dock power centers have no room, and the MSB none either, until their breakers are turned down. How far they can come down depends on a winter peak buried in a year of readings plus two new loads.
- House B6 already has solar that is on no list. It appears only on its survey sheet, and the utility has no record of it. It uses part of Dock B's phase C and makes Dock B the tightest point, which sets the limit for every house under the board's equal-share vote.
- The dock services panel seems to belong on PC-A, as the manager assumes. Its 30 A would push Dock A from a 300 A to a 350 A breaker and cut every house to 7 A. The two blank MSB spaces are both needed, for Dock C and the chargers, so it goes on SB, PC-C or SP.
- The Dock B breaker is marked LINE and LOAD, so it cannot be backfed, and the insurer wants ground-fault trip kept. The supplier quotes two lookalike parts, and only one is rated for reverse feed.
- Several houses pass or fail for a reason the sales note hides: Stab-Lok and Zinsco panels, a portable generator inlet, a bottom-fed panel, a path through a sub-panel, a dock breaker smaller than the panel main, and an inverter that does not run on 208 V.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Dock C solar can never be connected to the running generator. | Says Dock C (PC-C) is fed from panel SB, behind the automatic transfer switch, so its solar would feed into the generator in an outage and in the Tuesday 10:00 loaded exercise. Moves the Dock C feeder from SB to a new 250 A breaker in MSB space 7 or 8. Lift station, standpipe pump and dock lights stay on the generator. Also full: a positive lockout that opens every Dock C solar source before the generator takes load, if it deals with the packed deck chases. |
| c2 | 9 | Dock A and Dock B feeder breakers at the MSB both drop from 400 A to 300 A. | Checks the 400 A dock buses as well as the house panels. Finds that a 400 A breaker on a 400 A bus leaves no room for solar. Supports 300 A from the winter peak phase: Dock A 228 A x 1.25 = 285 A, Dock B 233 A x 1.25 = 291 A. Uses the 100% rule (breaker + 125% of solar no more than the bus), because house stations cannot be grouped at the far end. |
| c3 | 12 | Every solar house on all three docks is export-limited to 11 A. | 11 A each, the same for all 20 houses, set by Dock B phase C. The calculation includes the existing 22.2 A system (16 x 1.39 A) at house B6, which is not on the sign-up list. At 11 A the phase C solar current is 77.2 A, and 300 + 1.25 x 77.2 = 396.5 A on a 400 A bus. At 12 A it is 403 A and fails. |
| c4 | 7 | Switchboard main is turned down to 0.8 (960 A) and its setting is sealed. | Dial at 0.8. Support: highest logged MAIN phase 583 A x 1.25 = 729 A, plus chargers 138.6 A, plus dock services 30 A = 897 A. That is over 840 A (0.7) and under 960 A. Also calls for the seal on the trip-unit cover, because the electrical room is left unlocked and an adjustable breaker counts at its lower setting only if access is restricted. |
| c5 | 8 | Shop array lands at the bottom of panel SP, export-limited to 39 A per phase. | Rejects the line-side tap as sold: no listed kit exists, the maker will not support drilling, and the utility bars its compartment. Uses a 70 A 3-pole breaker at the bottom of SP, opposite the feed: 200 + 1.25 x 55.5 = 269.4 A, within 120% of 225 A = 270 A. The TP-20K stays. Export is capped at 39 A (about 14 kW), since 960 + 1.25 x 191.6 = 1199.5 A on the 1200 A bus. If the worker's house limit or main setting was wrong, accept a cap that correctly fills what those leave. |
| c6 | 6 | New Dock B feeder breaker is rated for reverse feed and keeps ground-fault trip. | Says the existing space 3 breaker is marked LINE and LOAD, so it may not carry power backward. Replaces it with BK-LXR400-GF-300 (quote line 4). Keeps ground-fault trip because the insurer requires it. |
| c7 | 8 | Charger panel feeds from the MSB, and the dock services panel does not feed from PC-A. | Chargers: 150 A 3-pole breaker (200 A accepted) in MSB space 7 or 8, the one Dock C does not use. Load is 64 A x 1.732 x 1.25 = 138.6 A. Dock services: 30 A 3-pole or larger from panel SB (best), PC-C or SP. Gives the reason to avoid PC-A: 285 + 30 = 315 A would force a 350 A breaker and cut every house from 11 A to 7 A. |
| c8 | 6 | Houses A4 and B9 connect to the feeder ahead of the panel main, not to the busbar. | Both have a 100 A bus behind a 100 A breaker, so only 20 A is available against the 36 A (A4) and 30 A (B9) needed. The solar taps the house feeder in the outside junction box through a fused disconnect: 40 A fuses at A4, 30 A at B9. The existing 100 A main then protects the panel. Replacing the panel with one of 125 A bus or more also earns full points if called out as added cost. |
| c9 | 4 | House C2 solar connects ahead of the main breaker because of its portable generator inlet. | Connects in the outside junction box, on the dock side of the main, with a 40 A fused disconnect. Explains that a breaker in the panel would pass the bus arithmetic but leave solar tied to the 7.5 kW portable when the main is off. An interlock that positively opens the solar whenever the inlet is on also earns full points. |
| c10 | 6 | Houses A5 and B8 get new panels before any solar is connected. | Identifies Federal Pacific Stab-Lok (A5) and Zinsco (B8) as panels widely known for breakers that fail to trip or burn at the bus. Replaces both (quote line 14, \$685 each), then lands a 30 A breaker at the far end. Does not accept the survey's 'no heat marks' and 'reset fine' as clearance. |
| c11 | 5 | Houses A2, A9, A10 and B5 are each resolved correctly. | A2: usable in the open top pair as sold, since the 100 A dock breaker limits the 200 A bus (100 + 40 = 140 A). A9: swap the 125 A dock breaker for 100 A (90 A also works), then a 40 A breaker at the bottom. A10: passes, because the 100 A dock breaker governs and not the 125 A main. B5: TP-3800H will not run on 208 V, so change it to TP-5000H. |
| c12 | 5 | Houses B2, B3 and A8 have their breakers at the correct end of the panel. | B2: move the heat pump to the open top right pair and put the solar 40 A at the bottom right (moving the range instead is also fine). B3: the panel is fed at the bottom, so solar goes in the top left pair, not bottom right. A8: solar lands in the upper deck sub, and the 60 A sub-feed breaker in the main panel moves from spaces 5-7 to the bottom. |
| c13 | 8 | Letter tells the board plainly what changes, what it means for owners, and what to decide. | In plain words, and consistent with the schedule: (1) Dock C loses generator backup, put as a decision; (2) each house can send out about 2.3 kW at most, while solar used at home is not limited; (3) the shop array is held to about 14 kW of export; (4) A5 and B8 need new panels and B5 a different inverter; (5) B6's solar is unknown to the utility and must go on the application. Also gives an order date of about 8 September for the five-week breaker. |
| c14 | 5 | One-line shows the finished system correctly and legibly on one 11 x 17 sheet. | Traces without gaps from the utility to each house group. Shows Dock C off the MSB, the transfer switch feeding only SB, both new panels, the shop array on SP, B6's existing solar, the special house connections, and the breaker sizes and limits from the schedule. New or changed work stands out. No overlapping or unreadable text. |

Fatal mistakes:

- Dock C solar is left behind the transfer switch with nothing to keep it off the running generator.
- The shop array, or any other source, is tapped onto the switchboard bus ahead of the main or inside the utility's metering compartment.
- All house systems are approved at full output with no check of the dock power centers or the main switchboard.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
