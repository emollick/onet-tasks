# Model a fly colony and set its weekly feed commitments

[All jobs](../../../README.md) › [Science](../../README.md) › [Industrial Ecologists](../README.md) › demanding assignment for O\*NET task 16891

> **O\*NET task:** Create complex and dynamic mathematical models of population, community, or ecological systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a rerunnable population model of a black soldier fly colony and use it to set weekly feed commitments, building changes and a breeding plan. |
|:---|:---|
| Employer (invented) | Sherman Creek Bioconversion, Inc., New York, NY |
| To hand over | Model (Excel workbook, or Python with Excel results), Word memo of up to three pages, and one-page weekly setting plan |
| Time a person needs from scratch | **38 hours** (three estimates: 34, 38, 38) |
| Left for a person after the AI | **45 minutes**, so 98% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 35 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 52 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Sherman Creek Bioconversion, Inc.** · Work orders  
> **Ticket:** SCB-1187  
> **Queue:** Systems Ecology  
> **Opened by:** Latoya Ford, Director of Operations  
> **Opened:** Monday, December 14, 2026, 8:12 am  
> **Due:** Wednesday, December 16, end of day  
> **Subject:** Colony model for the Terminal Market offer
>
> Good morning, and I hope you got some rest this weekend.
>
> Harlem River Terminal Market has offered us up to 18 tonnes a week of produce trimmings, starting February 1. It would be our biggest account by a long way. The draft term sheet is attached. I have to send it back by Friday with the table in clause 4 filled in, and I don't want to guess.
>
> We have never had a proper population model of our own fly colony, and I think this is the moment. Could you build one that follows the colony from eggs through larvae, pupae and flies and back again, and tells us how much feed we can take each week from now to August 1? Then use it to answer these:
>
> 1. What three numbers should I write in clause 4? The four accounts we already have come first. I'd like to be 90% sure we never trip the default clause.
> 2. What do we have to do in the building to get there, and by when? Walter and Cheryl have told me what they can offer. Anything we agree on can start Thursday.
>
> Please send me:
>
> - **The model**, as an Excel workbook, or as Python with its results in Excel. Randy and I need to be able to change the inputs and run it again. Show me how well it matches what the colony really did this year.
> - **A memo** in Word, three pages at most, to me and Victoria Moretti. She signs, and she hasn't followed the detail, so please start with the numbers.
> - **A weekly setting plan** for Randy and Cheryl, one page, PDF or Excel, from Thursday through the end of March.
>
> I've attached the colony log, Sunday's stock count, the pupation room temperatures, Amber's pupal trial from the spring, the SOP, the account list and three emails. If you need to assume something, go ahead and tell me what it was.
>
> Thank you so much for taking this on. I know it's a lot for three days.
>
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HRTM\_term\_sheet\_draft3.pdf](inputs/HRTM_term_sheet_draft3.pdf) · PDF, 4 KB
- [SOP-07\_colony\_and\_growout\_rev6.docx](inputs/SOP-07_colony_and_growout_rev6.docx) · Word document, 38 KB
- [colony\_log\_Jun-Dec\_2026.xlsx](inputs/colony_log_Jun-Dec_2026.xlsx) · Excel workbook, 67 KB
- [email\_Hanson\_2026-12-11\_cages.eml](inputs/email_Hanson_2026-12-11_cages.eml) · email, 1 KB
- [email\_Rose\_2026-12-10\_tray\_space.eml](inputs/email_Rose_2026-12-10_tray_space.eml) · email, 1 KB
- [email\_Whitfield\_2026-12-11\_pupation\_space.eml](inputs/email_Whitfield_2026-12-11_pupation_space.eml) · email, 1 KB
- [feedstock\_accounts\_Dec2026.xlsx](inputs/feedstock_accounts_Dec2026.xlsx) · Excel workbook, 7 KB
- [pupal\_dev\_trial\_PD-26-02.xlsx](inputs/pupal_dev_trial_PD-26-02.xlsx) · Excel workbook, 9 KB
- [pupation\_room\_temp\_Dec25-Dec26.csv](inputs/pupation_room_temp_Dec25-Dec26.csv) · CSV table, 82 KB
- [stock\_census\_2026-12-13.csv](inputs/stock_census_2026-12-13.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [colony\_model.py](output/colony_model.py) · Python code, 18 KB
- [SCB-1187\_colony\_model.xlsx](output/SCB-1187_colony_model.xlsx) · Excel workbook, 290 KB
- [SCB-1187\_memo\_clause\_4.docx](output/SCB-1187_memo_clause_4.docx) · Word document, 161 KB
- [SCB-1187\_weekly\_setting\_plan.pdf](output/SCB-1187_weekly_setting_plan.pdf) · PDF, 7 KB

SCB-1187\_weekly\_setting\_plan.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SCB-1187_weekly_setting_plan.pdf, page 1" width="420"></a>

SCB-1187\_memo\_clause\_4.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SCB-1187_memo_clause_4.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Latoya, I've built the colony model, a three-page memo to you and Victoria, and a one-page setting plan for Randy and Cheryl.
>
> **1. Clause 4: write 9, 10 and 12 tonnes a week.** That gives a 91% chance of never tripping the default clause, with your four accounts served first every week.
> - **The stakes:** the fees on those numbers come to \$26,680, and a default costs \$65,000. Even 18 tonnes every week would pay only \$43,056.
> - **If Victoria wants more margin:** 9, 10 and 11 gives about 95%.
>
> **2. What the building has to do.** Don't sign without the curtained bays and the Sunday cages; the numbers don't hold without them.
> - **Walter:** curtain three bays, ready for crates on Monday, December 21.
> - **Randy:** set 30 breeder trays a day from Thursday, up from 14, and 32 a day from February 1. Hold back 10 production trays a day through December 23.
> - **Cheryl:** load a cage every day from Sunday, December 20.
>
> **Needs you this week**
> - **Wednesday:** tell Randy to tag Thursday's trays and Walter to start. A day's slip does no harm.
> - **Thursday:** your own accounts will be short around New Year whatever we do, because breeder sets were cut in November. I expect about 16.6 tonnes in the week of December 28 and 14.9 in the week of January 4, against 20 contracted.
>     - I recommend written notices pausing Cross-Bronx for January 4 to 17 and cutting Inwood by up to 3.5 tonnes in the week of January 4.
>     - It will be too late to give notice for December 28, so expect about \$480 in credits.
>
> **How well it fits:** run from June's stock, the model missed weekly feed by 6% on average over 26 weeks. In a harder test, using only data to mid-September, it came out 9% low over the next 13 weeks.
>
> **What the 91% leaves out**
> - **Another heating failure:** one like October's, in February, would cut the chance to about 75%.
> - **Worn cage lamps:** if the new lamps fade as far as the old ones did, it falls to about 14%. Please have Cheryl check their rated hours.
>
> **What I assumed:** last winter's pupation room temperatures, curtained bays that keep their heat, and a crew that can set about 370 production trays a day. The nursery would also need to handle about 245 g of eggs a day, and its most so far is 177 g. Please check that with Cheryl.
>
> **Changing the inputs:** the workbook recalculates feed as soon as you change something. The odds don't update until you run the Python script, which needs Python on your computer.
>
> Files are in output/:
> - SCB-1187_memo_clause_4.docx
> - SCB-1187_weekly_setting_plan.pdf
> - SCB-1187_colony_model.xlsx
> - colony_model.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The three numbers meet the 90% target, the script reproduces them, and the actions, dates and risks are clear. The known slips might cause one needless phone call or a missed re-run, but change no decision.
- **Nothing** (the middle answer). The three contract numbers, building steps and dates are sound, and the model reruns and gives the same odds. The known slips risk at most one needless phone call and don't change what anyone signs or does.
- **Nothing**. The three contract numbers hold up when the model is rerun, the building steps are clear and dated, and the risks are stated openly. The known slips are small and would not change what anyone signs or does.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**
  - Rework the egg forecast and alarm level for December 17 to 20 only, about 106 g and 99 g, then correct both figures in the plan and reissue the PDF. (15 minutes)
  - Store the uncertainty values and room temperatures used in the risk run, make the "Still current?" cell compare against them too, then test it by changing one of each. (20 minutes)
- **45 minutes** (counts)
  - In the setting plan's first row, replace 114 and 108 with December 17 to 20 figures, about 106 g expected and 99 g for calling, then reissue the one-page PDF. (20 minutes)
  - Store the uncertainty values and room temperatures used in the risk run, make the "Still current?" formula compare them too, update its message, and test by changing each. (25 minutes)
- **45 minutes**
  - Rework the first row's egg figures for Thursday to Sunday only, about 106 g expected and a call below about 99 g, then reissue the one-page plan. (20 minutes)
  - Store copies of the uncertainty values and room temperatures used in the risk run, make the "Still current?" cell compare against them too, and test that changes turn it to NO. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The setting plan's first row, December 17 to 20, says to expect 114 g of eggs a day and call if below 108. Those are whole-week averages; the model expects about 106 g on those days, so a normal result would trigger a false alarm. *(fact or figure)*
2. The workbook promises its "Still current?" cell turns to NO when an input changes. It ignores the uncertainty column and the room temperature sheet, so after such changes it still shows the old 91% chance as current. *(does not work)*

Slips that would do no harm:

1. The memo says the plan assumes about 370 production trays a day, near the crew's busiest day. The model exceeds 370 on about half the contract days and peaks at 434. Capping it at 370 barely changes the odds. *(fact or figure)*

The verdict: The recommended 9, 10 and 12 tonnes, the building plan and the early warning of a New Year shortfall all hold up when the model is rerun. The flaws are a false egg alarm in the plan's first days and an unreliable "still current" check.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It turns a tested day-by-day colony model into three defensible contract numbers and dated building actions, and warns of a January shortfall nobody had asked about. | It turns a working, tested colony model into three defensible contract numbers, dated building actions, and an early warning of the New Year shortfall. | It turns a working, tested colony model into three defensible contract numbers, with dated building actions and an early warning of the New Year shortfall. |
| What holds it back | The setting plan's first egg alarm is set too high, and the workbook's "Still current?" check misses some input changes. | The plan's first-row egg alarm is set too high, and the workbook's "Still current?" check misses changes to uncertainty and room temperature. | The setting plan's first egg alarm is set too high, and the workbook can call old odds current after some inputs change. |
| Why this grade | It answers every question with usable numbers, a model that runs, honest odds and clear deadlines. The confirmed faults could cause one false alarm or a stale percentage, but they do not change the advice. | Latoya can fill in clause 4 and start work Thursday. The model runs, is checked against the year's records, and states its risks. The confirmed errors cause at most a false alarm or a stale figure. | It answers every question with numbers Latoya can sign, backed by a model that runs and matches this year's records. The confirmed mistakes could cause one false alarm or a stale percentage, but don't change the advice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran colony\_model.py on the submitted workbook: 91.2% at 9/10/12, which matches the stated 91%. 9/10/11 gave about 95%, 8/10/10 about 98%, 10/11/12 about 87%.
- Re-ran the memo's scenarios: no Sunday cages 18%, faded lamps about 14-15%, an October-type heating failure about 73-75%, plan one or two weeks late about 90-91%. All agree with the memo.
- Tried schedules of 14 to 22 breeder trays a day without curtained bays. The best chance of holding 6 t from March was about 19%, so 'about one in five' holds.
- Checked the Log sheet against the colony log and the stock count. Trays, prepupae, eggs and seedlings match, and the last week's fly loads use the stock count figures.
- Checked Room temp against the logger, allowing for the 9 am day. The forecast repeats last year and the 17 C winter low is right.
- Refitted the cage egg data independently: crowding, pupal weight and lamp effects are close to the submitted values (lamp loss about 15% against 16%), with no sign of the new lamps fading yet.
- Checked prepupae per breeder tray (4,005), nursery yield, peak eggs (177 g) and busiest setting day (367 trays). All agree.
- Capped production trays at 370 a day inside the model. The chance stays about 91%, so the crew assumption holds.
- Checked clause 4 to 8 logic, fees (\$26,680 and \$43,056), account credits, the 14-day notice dates and weekday dates. All correct.
- Typed a week of actuals into Log, recalculated in LibreOffice and ran the script. Workbook and script agree, and the currency flag turns to NO.
- Lowered the Room temp forecast by 1.5 C and recalculated. The currency flag wrongly stayed at Yes.
- Compared each setting-plan row with the model's daily output. All rows match except the egg figures in the first row.
- Looked at the memo and setting-plan page images. The memo is three pages, the plan is one page, and nothing overlaps or is cut off.

Inspector 2:

- Ran colony\_model.py as delivered (4,000 runs): 91.2% at 9/10/12, against 91% claimed. 9/10/11 gave 95%, 8/10/10 gave 98% and 10/11/12 gave 87%. All match the memo.
- Recalculated the workbook in LibreOffice in six cases (base, full actuals typed in, partial actuals, changed plan, changed uncertainty, changed room temperature). Excel feed matched the Python central case to rounding every time, with no error cells.
- Re-ran the scenarios: no Sunday cages 18%, tired lamps about 14-15%, October-type failure in February about 71-75%, one or two weeks' slip about 90-91%, no bays at best about 17% for 6 t in March. All agree with the memo.
- Checked contract arithmetic: 290 t, \$26,680, \$43,056, \$1,564, and credits of about \$480 and \$770. All correct against the term sheet and accounts list. The 14-day notice dates are also right.
- Compared the workbook's Log and Room temp sheets with the colony log, stock count and logger file. They match, apart from small cage-load differences where the stock count was used instead of the log.
- Compared the Fit sheet's real figures with the log (all match) and recalculated the errors: 5.9% average weekly miss, -0.6% in total, as claimed.
- Checked parameters against the raw data: nursery share 0.50 then 0.56, new-lamp egg yield, trial emergence, crate days and shares surviving the October failure. All are reasonable.
- Compared the setting plan PDF with the model's daily output. The rows match except the eggs figures in the first row.
- Tested the 'Still current?' flag. It turns to NO for plan, log and value changes, but not for uncertainty or room temperature changes.
- Compared the stated crew assumption of 370 trays a day with the model's daily tray sets, then re-ran the odds with that cap imposed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE REFERENCE WAS MADE. A daily cohort model was fitted to the supplied files only and started from the 13 December count. A second model, written separately from the files, agreed within about 1.5 t in every week.
   - The work **agrees**
2. FITTED VALUES. Pupation threshold 12.5 C and 176 degree-days to mean fly-out, standard deviation 12. Flies out per prepupa about 0.84 to 0.85 at 25 C and above, about 0.77 at 21 C and about 0.70 to 0.74 at 19.3 C. Eggs per fly, both sexes, new lamps, breeder source = 148 x exp(-flies per cage / 175,000). Old lamps x 0.82. Held-back trays x 0.81. Eggs lost to the 5-day-old stage: 0.525 survive. Breeder seedling to prepupa 0.80; held-back production larva to prepupa 0.75. Mean egg is laid about 4.7 days after loading. Seedling survival varies about 8% week to week and good and bad spells last one to two weeks.
   - The work **agrees**
3. TIMES. Pupation is about 26 days at 19.3 C and 11.7 days at 27.5 C. Breeder tray set to seedlings of the next generation: 16 + 11.7 + 1 + 4.7 + 9 = about 42 days by a warm bay and 56 by the pupation room in January. A breeder tray set on 17 December is felt about 28 January (warm) or 11 February (cool). Randy's mid-January start would be felt about 10 March.
   - The work **agrees**
4. NO CHANGE (14 breeder trays a day, no bays, no Sunday loading), tonnes by week from 14 December: 22, 20 to 21, 15, 13 to 14, 13 to 14, 13 to 14, 15 to 16, 18 to 20, then about 19 to 23 for the rest of the term. Shortfall against 20 t from 28 December to 31 January is about 27 to 31 t.
   - The work **agrees**
5. REFERENCE PLAN. From Thursday 17 December: 28 breeder trays a day (30 in February to mid March, then 28). Hold back 5 production trays a day until 1 January. Three warm bays from 21 December, two from about 8 March, one from about 19 April, none from about 3 May. Fill the bays evenly at about 14 crates a day; the rest go to the pupation room. Load cages on Sundays from 20 December. Expected intake by week from 14 December: 22, 21, 16, 14, 18, 32, 31, 29 to 31, 32, 32, 31, 32, 34, 33, 33, 33, 32, 33, 34, 36, then 33 to 36. The shortfall on existing accounts is then about 10 to 13 t over three weeks, 28 December to 17 January. At \$140 a tonne the credits are small (under \$2,000), but notice protects goodwill. Notice for the week of 4 January is due by 21 December and for 11 January by 28 December. It is already too late for the week of 28 December by the time the memo is delivered. Cross-Bronx (4 t) can be paused for up to four weeks with 14 days notice.
   - The work **differs, and the work is right**: It keeps two bays curtained to August; reopening them all in spring cut the odds in my reruns.
6. COMMITMENTS. Chance of default in 26 weeks under the reference plan, with variation and some uncertainty in temperature and yield: 6/8/10 t about 2%; 8/9/11 about 8%; 9/9/11 about 9%; 9/10/11 about 8 to 10%; 10/11/12.5 about 34%; 8/10/12 about 21%; 12/12/12 about 57%; 10/12/14 about 91%; 18/18/18 certain. The best sets at 90% are about 9 to 9.5 / 10 / 11. Without warm bays the best is about 0/0/6.5, which falls below the Terminal's 6 t minimum for Period B. Without Sunday loading it is about 6/6.5/7.
   - The work **differs, and the work is right**: Its 9/10/12 reran at about 92% under its own plan; the reference odds belong to a different bay schedule.
7. CEILINGS, long-run weekly total. January: no warm bays 23 t, one bay 29, two bays 34, three bays 33. July: no bays 36. The Terminal's 18 plus the existing 20 is 38.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Holding back no production trays, or up to about 11 a day for nine or ten days, are both fine: without it Period A falls to about 6 t. Breeder trays between 24 and 35 a day are fine if crates fit. Keeping three bays to mid April is fine. A weekly time step is fine if stage delays are kept to within a few days. A lower set of figures chosen out of stated caution is acceptable inside the ranges in c1. Offering extra tonnage week by week under clause 8 is a good addition.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- A shortage is already in the pipeline. The stock count shows only 8 to 9 crates a day in the pupation room against 13 to 16 in October, because breeder trays were cut to about 10 a day from 5 November to 3 December (colony log, Trays and Notes). Intake in the log still looks healthy at 24 to 27 t. Cohorts have to be followed forward to see that intake drops below the 20 t already contracted from 28 December. Nobody asked about this, and a professional raises it first.
- The pupation room cools to about 19 C in January and February (temperature file, plus Walter Whitfield's email saying to expect last winter again). With the trial data this stretches pupation from about 14 days to about 26. The same 360 crates then pass about half as many pupae a day, so raising breeder trays alone overfills the room.
- Warm bays fix pupation space and shorten the cycle by about two weeks, but each costs 150 tray positions (SOP section 2, Whitfield email). Two to three is best in winter and none is needed by May. The go-ahead is needed on Thursday 17 December.
- Eggs per fly in the log rises after August because of new lamps while cages also got fuller. Ignoring the lamps understates the crowding effect. Flies from held-back production trays also lay about 20% less. Monday cages carry two days of flies, which is why loading on Sundays (Cheryl Hanson's email) is worth roughly 5 to 15% more eggs.
- The existing 20 t has first call (accounts file, note above the table). A typical swing of 1.5 to 2 t in a 32 t week is only 5 to 6% of the total but 15 to 20% of a 10 t new commitment. The default clause allows two Short Weeks in 13, so the commitment has to sit well below the average spare capacity.
- Randy Rose's email gives a confident 39 t from tray positions, and proposes cutting breeders again if seedlings run light. The first ignores pupation space, breeder trays and cages. The second is what caused the coming shortage.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | The three weekly tonnages recommended for clause 4 are ones the colony can keep. | One figure each for Periods A, B and C, never falling, with A between 6 and 10 t, B between 7 and 11 t and C between 8.5 and 12 t. The reference answer is about 9, 10 and 11. The memo says plainly that 18 t cannot be promised in any period. |
| c2 | 11 | Warns that the four existing accounts will be short around the New Year, with weeks and tonnes. | States that intake falls below the 20 t already contracted from the week of 28 December and stays below it through at least the week of 11 January, whatever is done now. Expected: 14 to 16.5 t in the week of 28 December, 13 to 15 t in the week of 4 January, and 13 to 19 t in the week of 11 January depending on action. Says what to do about it, such as written notice to accounts (by 21 December for the week of 4 January) or the Cross-Bronx pause. |
| c3 | 7 | Traces the coming shortfall to the November breeder-tray cut and advises against repeating that response. | Links the shortfall to breeder trays being cut from about 17 a day to about 10 a day between 5 November and 3 December, after the 17 to 19 October heat failure. Says that cutting breeders when seedlings are short brings a second shortage about six to seven weeks later, and tells operations to hold the breeder number fixed when seedlings dip. |
| c4 | 8 | Winter pupation time comes from a temperature model fitted to the trial and applied to last winter's room temperatures. | Uses development that depends on temperature above a threshold. Threshold is 11.5 to 13.5 C and the heat requirement to mean fly-out is about 165 to 190 degree-days. This gives 24 to 27 days in the pupation room in January and February (room about 19 to 19.5 C) and about 11 to 13 days in a 27.5 C grow-out bay. The 32 and 35 C chambers are left out of the straight-line fit or handled with a curve, and the 17 C chamber is treated as cut off at day 40. |
| c5 | 9 | States the building's real weekly ceiling, winter and summer, and what limits it. | Total for old and new accounts together is put at about 31 to 35 t a week in winter with two or three warm bays, and about 34 to 37.5 t in summer. Explains that in winter without warm bays the cool pupation room holds the colony to about 20 to 25 t however many breeder trays are set, and that each bay used for crates gives up 150 tray positions. Makes clear that Randy Rose's 39 t counts trays only and cannot be reached. |
| c6 | 8 | Tells Latoya to commit to the warm pupation bays by Thursday, and says why the date matters. | Recommends two or three grow-out bays take crates from about 21 December, with the go-ahead to Walter by Thursday 17 December, and keeps at least two through the cold months (to about mid April). Shows that breeding changes reach feed intake only after about six weeks by the warm route (set 17 December, felt about 28 January) and about eight weeks by the cool room, so Randy's mid-January start would miss 1 February by weeks. |
| c7 | 7 | Eggs per fly falls as cages fill, with the lamp change and pupal source separated out. | Fits or tabulates yield per fly against flies per cage, using all loads with terms for old lamps and held-back trays, or only new-lamp, breeder-source loads. Expected with new lamps: about 105 to 115 eggs per fly (both sexes) at 50,000 flies and about 80 to 90 at 100,000. Old lamps gave about 18% less (accept 13 to 23%). Flies from held-back production trays gave about 20% less (accept 14 to 25%). |
| c8 | 8 | The model moves dated groups of insects through stages with real delays, starting from the 13 December count. | Daily or weekly age groups (or an equivalent with narrow spread in stage length) start from the actual stock count. Nothing seeded from an egg appears before day 9, breeder trays are sieved on day 16, and flies emerge in a narrow band around the expected day. Tray positions, crates and cages limit the flow. Losses at each stage are explicit. |
| c9 | 8 | The 90% confidence claim is calculated against the actual default clause. | Runs repeated simulations, or an equivalent calculation, with week-to-week variation taken from the log. Counts Short Weeks (below 95% of commitment) and tests for more than two in any 13 weeks. Serves the 20 t of existing accounts first, so the whole swing in total intake falls on the new tonnage. Reports the resulting chance of default for the recommended figures at 10% or less. Allows for good and bad weeks running together, or says that they do. |
| c10 | 6 | The model is checked against the 2026 record, including the November crash. | Compares modelled with recorded weekly intake over several months and reports a size of error. The October heat failure is in the run, and the model shows the drop to about 10 t and 13 t in the weeks of 2 and 9 November, within about 3 t each. States which data were used for fitting and whether any were held back for testing. |
| c11 | 6 | The one-page setting plan can be followed as written and fits the space available. | For each week from 17 December to the end of March it gives breeder trays a day (about 24 to 35, up from 14), production trays held back, crates to bays and to the pupation room, and Sunday cage loading. Crates never exceed 60 per bay and 360 in the pupation room, and flies stay within about 120,000 per cage. Warm bays are filled at an even rate (about 14 crates a day for three bays). |
| c12 | 5 | A colleague can change an input in the model and get a new, sensible forecast. | Inputs such as breeder trays, number of bays, room temperature and committed tonnage sit in one labelled place. Changing one of them carries through to weekly intake when the workbook recalculates or the script is rerun. It opens or runs without errors, and units and sources are shown beside the inputs. |
| c13 | 4 | Victoria Moretti could sign from the memo without asking what it means. | The three figures and the New Year shortfall are in the first half page. Decisions needed come with names and dates. Terms such as degree-days are explained or avoided. The main assumptions and what would change the answer are stated briefly. It is within three pages. |

Fatal mistakes:

- Recommends committing 15 t a week or more in Period A or B, or 18 t in any period. The colony cannot supply this and default, with \$65,000 in damages, is close to certain.
- No working model is handed over: only a memo, or a workbook of typed-in results with no formulas or code behind them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
