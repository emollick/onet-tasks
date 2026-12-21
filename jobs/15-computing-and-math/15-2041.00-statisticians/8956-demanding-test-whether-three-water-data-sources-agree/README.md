# Test whether three water data sources agree

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › demanding assignment for O\*NET task 8956

> **O\*NET task:** Analyze and interpret statistical data to identify significant differences in relationships among sources of information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare telemetry, mechanical and self-reported irrigation water figures against electricity use, decide which ones agree, and estimate 2025 pumping for 118 accounts without a water figure. |
|:---|:---|
| Employer (invented) | Tierra Blanca Electric Cooperative, Amarillo, TX |
| To hand over | Word memo of up to four pages and Excel workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 38) |
| Left for a person after the AI | **50 minutes**, so 97.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 38 minutes, 50 minutes, 55 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket MS-26-0718**  
> **Opened:** Tuesday, July 14, 2026  
> **From:** Dakota Stevens, Irrigation Accounts, Tierra Blanca Electric Cooperative, Amarillo  
> **Assigned to:** Statistician, Load Research  
> **Needed by:** Thursday, July 23  
> **Subject:** Do our three sources of water numbers agree on kWh per acre-foot?
>
> Hey,
>
> We get irrigation water numbers from three places: telemetry meters, mechanical meters we read by hand, and what members write on their own forms. We and the groundwater district want to use them to turn kWh into acre-feet for wells where nobody has a number.
>
> Before we do, Ingrid Okafor needs to know whether the three tell the same story. For the same kWh and the same kind of well, do they show the same amount of water? If not, how far apart are they, is the gap real, and what's behind it? She's deciding which numbers go into the conversion, which get fixed first, and which stay out. The rules we agreed with Carolyn Willis at the district are in the folder.
>
> Then use whatever conversion you'd stand behind to estimate 2025 acre-feet for the 118 accounts with no water figure. Carolyn needs the total and a margin on it.
>
> Floyd Crabtree did a quick pass at the end of June and it's in there too. Ingrid has seen it, so if you land somewhere different, tell her why.
>
> What I need back:
>
> 1. A memo to Ingrid in Word, four pages tops including any charts. She runs Member Services and she isn't a stats person. Carolyn will get a copy.
> 2. An Excel workbook with the numbers behind it: the comparisons with their margins, the conversion, which records you left out and why, and the 2025 estimate for each of the 118 accounts. Somebody here should be able to redo it next year from that.
>
> Everything's in the folder. The Notes tab in the pumpage workbook says what the columns are. Vikram's and Juan's emails cover the meter work and the self-report forms.
>
> Whatever you can't settle from what we have, just say so. Ingrid would rather hear it now than in front of the district board.
>
> Thanks!  
> Dakota

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WU-4\_water\_use\_form\_both\_revisions.pdf](inputs/WU-4_water_use_form_both_revisions.pdf) · PDF, 7 KB
- [email\_lockhart\_meters.eml](inputs/email_lockhart_meters.eml) · email, 1 KB
- [email\_romero\_self\_reports.eml](inputs/email_romero_self_reports.eml) · email, 1 KB
- [estimator\_working\_rules\_rev3.docx](inputs/estimator_working_rules_rev3.docx) · Word document, 37 KB
- [irrigation\_kwh\_2019\_2025.csv](inputs/irrigation_kwh_2019_2025.csv) · CSV table, 1,016 KB
- [no\_water\_figure\_accounts\_2025.csv](inputs/no_water_figure_accounts_2025.csv) · CSV table, 3 KB
- [pumpage\_by\_source\_2019\_2025.xlsx](inputs/pumpage_by_source_2019_2025.xlsx) · Excel workbook, 62 KB
- [pumping\_lift\_tests.csv](inputs/pumping_lift_tests.csv) · CSV table, 59 KB
- [quick\_pass\_crabtree.xlsx](inputs/quick_pass_crabtree.xlsx) · Excel workbook, 7 KB
- [service\_log\_2012\_2025.xlsx](inputs/service_log_2012_2025.xlsx) · Excel workbook, 34 KB
- [well\_registry.csv](inputs/well_registry.csv) · CSV table, 23 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_kWh\_per\_acre-foot\_by\_source.docx](output/Memo_kWh_per_acre-foot_by_source.docx) · Word document, 175 KB
- [Workbook\_kWh\_per\_acre-foot\_2019\_2025.xlsx](output/Workbook_kWh_per_acre-foot_2019_2025.xlsx) · Excel workbook, 738 KB

Memo\_kWh\_per\_acre-foot\_by\_source.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_kWh_per_acre-foot_by_source.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_kWh_per_acre-foot_by_source.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dakota,
>
> I've finished the memo to Ingrid (three pages, two charts) and the workbook. The three sources don't tell the same story.
>
> **Compared with telemetry, same kind of well**
>
> | Source | kWh per acre-foot vs. telemetry | Likely range (95%) | Use in conversion |
> |---|---|---|---|
> | Mechanical (propeller) meters, up to 6 seasons since installed or rebuilt | Same | −3% to +3% | Yes |
> | Mechanical meters, more than 6 seasons | 11% high, so they show about 10% less water | +8% to +14% | Fix first (66 of the 88 in service) |
> | Self-reports copied from the electric bill (224 of 464 forms) | 11% low | −15% to −6% | No |
> | Other self-reports | 2% high | −3% to +8% | No, agreement not shown |
>
> - **Mechanical meters:** the likely cause is meter wear. The gap grows with years since shop work, and it goes away when the meter is replaced.
> - **Copied self-reports:** these are the member's kWh divided by the 620 or 700 printed on the form, so they tell us nothing about water.
>
> **2025 total for the 118 accounts:** about **16,500 acre-feet, give or take 550**. Floyd's flat 745 would give about 20,100. These wells are deeper and their pumps older than the telemetry wells, so each acre-foot takes more kWh. The memo explains the difference to Ingrid.
>
> **Before you forward anything**
> - Don't send Carolyn the workbook as it is. Rule 6 keeps account figures in the co-op's files. The memo has none, so it can go to her.
> - The memo is dated "July 2026". Put in the day when you send it.
>
> **Questions for Ingrid and Carolyn**
> 1. Does "within 5 percent" in rule 2 mean the average or the whole likely range? I used the whole range. If it means the average, the uncopied self-reports would qualify and the total would drop by about 100 acre-feet.
> 2. Should 11 more wells be counted? They have figures in other years but none for 2025, and they aren't on your list of 118. They would add about 1,500 acre-feet.
>
> **What I couldn't settle**
> - **Uncopied self-reports:** we don't know how those members got their figures. The District's paper forms would show it.
> - **Single meters:** the wear pattern is an average, so only a shop test can say whether a particular meter reads low.
> - **Oldham County:** 25 of the 118 wells are there, and no metered well is. The margin doesn't cover that.
>
> To redo it next year, start with the steps on the workbook's "Read me" tab. Most of the workbook is live formulas. The few results I worked out outside Excel are marked as typed in.
>
> Files are in output/:
> - Memo_kWh_per_acre-foot_by_source.docx
> - Workbook_kWh_per_acre-foot_2019_2025.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers Ingrid's question, gives Carolyn a sound total and margin, explains the difference from Floyd and admits what is unknown. The slips in counts, wording and next year's steps change no decision made now.
- **Nothing** (the middle answer). The main answer, the 16,500 acre-foot total and its margin are sound, clearly explained and traceable in the workbook. The known slips are in supporting details and would not change what Ingrid or Carolyn decides.
- **Nothing**. The main answers, the total and its margin hold up, and the memo is clear and open about limits. The slips are side figures and one missed update step; none changes what Ingrid decides or the total Carolyn gets.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **38 minutes**
  - Say 76 of 88 meters are overdue as of 2026 in the memo's fix list, shop-schedule request and cover message, keeping 66 only for the 2025 missed-water figure. (10 minutes)
  - Add a yearly step for updating the 'Meters to fix' list, readings, service years and sort order, make its year labels follow the Settings year, then test it. (20 minutes)
  - Reword the memo's swap paragraph: 17 wells showed 7% raw, 12% after allowing for pump ageing; give the other nine on the same basis, 27% raw and 16% adjusted. (8 minutes)
- **50 minutes** (counts)
  - Change the to-fix count to 76 for 2026 in the memo's summary, shop-schedule request, cover message and workbook summary, keeping 66 only where 2025's missed water is described. (15 minutes)
  - Add a yearly step for updating the meter list, readings and rebuild years and re-sorting, make the 2025 labels follow the year setting, then test by changing the year. (25 minutes)
  - Reword the memo to say 7% as recorded and 12% after allowing for pump ageing, and give the nine other wells the same way: 27% and 16%. (10 minutes)
- **55 minutes**
  - Count meters past the limit for 2026, change 66 to 76 in the memo's fix list, shop-schedule request, workbook summary and cover message, and keep 66 only for 2025 missed water. (15 minutes)
  - Add a yearly step for updating the 'Meters to fix' sheet's readings, service years, meter list and ranking, make its year labels follow the setting, then test with 2026. (30 minutes)
  - Reword the memo to say the 17 wells showed 7% more, or 12% after allowing for pump ageing, and give the other nine on the same basis: 27% and 16%. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo, dated July 2026, says 66 of the 88 propeller meters are past six seasons and need fixing. That is the 2025 count. By the memo's own rule ten more passed the limit in 2026, making 76. *(fact or figure)*
2. The steps for redoing the workbook next year never mention the 'Meters to fix' sheet, which holds typed 2025 readings. Changing the year as told gives a false missed-water figure, 1,298 instead of 1,042 acre-feet, still labelled 2025. *(does not work)*
3. The memo says old meters at 17 swapped wells 'had been showing' 12% more electricity per acre-foot. The actual change was about 7%; 12% is after adjusting for pump ageing. It is then set beside an unadjusted 27% for nine other wells. *(fact or figure)*

Slips that would do no harm:

1. The memo says 29% of the estimated water comes from wells with older pumps or higher lift and pressure than any metered. That holds only against records used in the conversion. Against all metered wells it is about 17%. *(fact or figure)*
2. A workbook note says meters 19 or more seasons old were left off a table because each season has three or fewer accounts. Seasons 19 and 20 have six each, and they show some of the largest gaps. *(fact or figure)*

The verdict: The main findings and the 16,500 acre-foot estimate, give or take 550, hold up and are clearly explained. But the meter repair count is a year out of date, one key comparison mixes adjusted and raw figures, and next year's instructions miss a sheet.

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
| What it does best | It finds that aging propeller meters read low and that nearly half the self-reports are electric bills divided by a form number, and it proves both. | It finds why the sources disagree, worn propeller meters and self-reports copied from the electric bill, and turns that into clear use, fix and keep-out decisions. | It finds the real causes, worn propeller meters and bill-copied self-reports, and builds a well-by-well 2025 estimate with a defensible margin. |
| What holds it back | The yearly redo steps skip the meters-to-fix sheet, and the count of overdue meters is a 2025 figure presented as current. | The meter repair count is a year stale, and next year's redo steps skip the repair sheet, so that sheet would give a false figure. | The list of overdue meters is a season out of date, and the steps for redoing the workbook skip that sheet, so next year's figure would mislead. |
| Why this grade | It answers every question in plain language, gives a well-supported total with a margin, and explains clearly why the earlier quick pass was wrong. The confirmed mistakes do not change the main decisions or the total. | It answers every question plainly, gives a supported total with a margin, explains where the earlier quick pass went wrong and admits what is unknown. The confirmed slips leave the main decisions and the total unchanged. | The main answers are sound, plainly explained and ready to act on, and they clearly correct the earlier quick pass. The confirmed slips affect side figures and next year's update, not the decisions or the total. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 1,790 account-seasons from the raw files: acre-feet, kWh and head match the Records sheet. Pump and meter ages differ only on two-well accounts, where the workbook's averaging rule is stated.
- Refitted the conversion independently and got 176 accounts and 16,455 AF for the 118. This matches, and the flat 745 total of 20,078 AF also matches.
- Re-ran the source comparisons. Fresh propeller 0%, overdue propeller +11%, 16 seasons or more +28%, copied forms -11% and other forms +2% all hold.
- Checked the copied-form count: 207 exact matches plus 17 rounded to the nearest 5 makes 224. 32 of 74 members copied every year. Both hold.
- Re-ran the typed-in sensitivity totals, mixed-model cross-check, holdout test and 0.0241 slope. All reproduce.
- Recalculated the workbook in LibreOffice. The base file has no errors or differences, and limits of 5, 7 and -1 give the stated totals.
- Checked the 118 accounts' kWh, lift, psi and pump year against the source files and service log. No differences.
- Checked the meter list against the install dates and service log. 88 in service and 66 past six seasons in 2025 are right; 76 are past six seasons in 2026.
- Checked the claim that 29% of the water is beyond any metered well, using the maximum head of all metered wells. It fails.
- Checked the 17-well swap figures in the memo against the Meter evidence sheet. The 12% is pump-age adjusted and the raw change is 7%.
- Reproduced Floyd's counts, averages and correlations. They match.
- Viewed all memo pages and the workbook page images. The memo is three pages, readable, with nothing overlapping.

Inspector 2:

- Rebuilt all 1,790 account-seasons from the raw files (AF, kWh, lift, psi, bowl year, meter year). Every input on Records matched.
- Refitted the conversion independently: 176 accounts, 16,455 AF. This matches the workbook. All inputs for the 118 accounts match the source files.
- Re-ran every refit line on the Sensitivity sheet (telemetry only, limits of 5 and 7, corrected, uncorrected, plus uncopied self-reports, no two-well accounts). All matched to the acre-foot.
- Checked the copied self-reports: 207 exact and 17 to the nearest 5, so 224 of 464. 32 of 74 members copied every year. Correct.
- Reproduced Floyd's counts, averages, standard deviations and correlations. Correct.
- Recomputed the 26 swaps: the 12% for the 17 meter-only wells is an adjusted figure. The raw change is 6.9%.
- Recomputed the meters to fix: 88 in service, 66 past six seasons in 2025, 1,042 AF missed. All correct for 2025. The 2026 count is 76.
- Checked the 11 unlisted wells (1,495 AF) and the 19 missing telemetry seasons. Correct.
- Recalculated the workbook in LibreOffice with the limit at 5, 7 and -1, confidence at 90%, and the estimate year at 2026. The total follows each change, but the Meters to fix result goes wrong when the year changes.
- Compared the 118 wells with the highest head and oldest pump among all metered wells. The memo's 29% holds only against the records used in the conversion.
- Viewed all three memo pages and both charts. They are readable and agree with the tables, and the memo is within the four-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All gaps are in kWh per acre-foot (kWh/AF) compared with telemetry. Higher kWh/AF means the source shows less water for the same electricity. A worker may state them the other way round, as acre-feet per kWh, with the sign reversed.
   - The work **agrees**
2. PREPARATION. Add up billed kWh by account and calendar year. Mechanical volume is end reading minus start reading. For the six accounts with two wells, add the two water volumes before dividing. There are 1,831 well-years: 669 telemetry, 698 mechanical, 464 self-report. Pump age is years since pump\_set or since new bowls in the log. Meter age is years since first installed or since a shop rebuild in the log. Total head is lift plus 2.31 times psi. Using lift and psi as two separate terms is also fine.
   - The work **agrees**
3. GAS CONVERSIONS. Accounts 21804-01, 22152-01, 22293-01, 22898-01, 27910-01 and 28373-01. 17 account-years are dropped (9 telemetry, 8 mechanical). Physics gives a check: lifting one acre-foot one foot takes 1.024 kWh at perfect efficiency, so these wells cannot run below about 350 to 450 kWh/AF. A worker need not cite this.
   - The work **agrees**
4. SELF-REPORTS. With a tolerance of half an acre-foot (2.5 when the report is a multiple of 5), 229 of 464 rows match: 141 nearer 620 and 88 nearer 700 (after 2022, about 10 still match 620). They come from about 45 accounts, some by chance. A stricter test that ignores rounding to 5 finds 207. For these rows kWh/AF does not change with lift at all, where real wells rise about 1% for each 1% of head. Taking all self-reports together gives about -6% and is misleading. The 235 remaining rows from 42 accounts give +2.2% (90% range -2.6 to +7.2, 95% range -3.5 to +8.2, errors clustered by account). One average per account gives +2.4% (95% range -2.9 to +8.0). A mixed model that assumes equal spread in all sources gives +1.9% to +2.5% with a 90% range of about -1 to +5 or +6, which is too narrow because grower spread is about 17% against 8% for telemetry. Treating rows as independent gives +0.6 to +3.8, which is the trap.
   - The work **agrees**
5. MECHANICAL. Raw difference is -0.5%, p about 0.84 (Floyd: +3.9 kWh/AF, p 0.64). With head and pump age held equal it is +7% (clustered regression) to +12% (mixed model). Both are acceptable because the gap varies with meter age. By years since install or shop rebuild: up to 5 years +0.2% to +0.7% (90% range about -2.2 to +3.6); 6 to 10 years about +5%; over 10 years +19% to +23%. As a line: no gap to year 5, then about 2.1% a year. That gives about +5% at 8 years, +10% at 10, +15% at 12 and +22% at 15. A straight line from year 0 has a slope of about 1.5% a year, also acceptable. Meters up to 5 years pass rule 2, and so does a group cut at 6 or 7. Older meters fail and must be left out or corrected by age. In 2025, 76 of 88 mechanical wells are past 5 years.
   - The work **agrees**
6. SWAPS. 26 wells, average log change in kWh/AF from mechanical to telemetry. Meter-only (17): 6.5% raw, 8% at equal lift, 12% after also allowing for pump ageing of about 1.1% a year. Swap plus new bowls (9): 24% raw, 26% at equal lift. All 26: 13% raw, 14% at equal lift. The 12% matches what the meter-age result predicts for these meters (about 6 years past year 5 on average), so two separate lines of evidence agree. The swaps were picked from meters nine or more years out of the shop, so their drop does not describe every mechanical meter.
   - The work **agrees**
7. CONVERSION AND TOTAL. Using telemetry plus mechanical meters up to 5 years: log(kWh/AF) = 6.432 + 0.012 x pump age + 0.986 x log(total head / 370). That is about 620 kWh/AF for a new pump at 370 feet, rising about 1.2% a year. Account figures run from about 665 to 1,175, average about 910. Total 2025 kWh for the 118 accounts is 14,958,204. Total acre-feet: about 16,460 this way, 16,300 from telemetry only, 16,390 with mechanical meters corrected by age. Clustered or ordinary regression gives about 16,150 to 16,400. The 95% margin is about 3% (roughly 500 acre-feet), about 2% from the conversion and about 2% from well-to-well variation.<br>Wrong totals and their causes: 15,800 old mechanical meters left uncorrected; 17,200 to 17,600 pump age ignored; 16,700 both mistakes cancelling, which is not full credit because the method is wrong; 19,700 to 20,300 flat average; 21,400 the form's 700.<br>The 118 wells are deeper and have older pumps than the metered ones (average head 446 feet against about 396 for telemetry, pump age 17 against 10). A good memo says so.
   - The work **agrees**
8. FLOYD. His correlations (0.865, 0.839, 0.874) measure how tightly points follow a line and depend on the spread of well sizes. They do not test whether two sources give the same kWh/AF. The calculated self-reports alone correlate at 0.98.
   - The work **agrees**
9. STILL OPEN. Whether measured self-reports agree. Keying item 10 of the form (how the figure was obtained) would settle much of it. A schedule of shop rebuilds at about 5 to 7 years follows from the results and answers Vikram's question, but the brief does not ask for it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Circular self-reports. pumpage workbook, SelfReport tab, with the kWh file and page 2 of each WU-4 form. About half the reports are kWh divided by 620 or 700 and rounded (a few members round to the nearest 5). They line up with kWh because they were made from it. The email says the method box is not keyed, so the only way to find them is to test the numbers. A professional removes them and reports the count.
- Form change. The factor went from 620 to 700 for 2023 and later. This makes a false drop in reported water. Four members went on using the old form, so the 620 test has to be run in every year.
- Hidden mechanical gap. Pumpage workbook, registry and lift tests. Mechanical wells are shallower, which lowers kWh/AF. Their old meters read low, which raises it. The two nearly cancel in the raw averages. A professional compares at equal total head (lift plus 2.31 feet per psi) and equal pump age.
- Meter age against pump age. WaterMeters tab, registry and service log. Both ages raise kWh/AF and often started in the same year. Telemetry wells show the pump effect alone, about 1.2% a year. Shop rebuilds restart the meter's clock and new bowls restart the pump's. 'Inspected' and 'same bowls back in' entries restart nothing.
- Contaminated swaps. Service log. In 9 of the 26 meter swaps the pump was rebuilt within days of the swap. Only the other 17 isolate the meter.
- Not proven is not the same as equal. Working rules, rule 2. The measured self-reports differ from telemetry by about 2%, which looks fine, and treating 235 rows as independent gives a narrow range inside 5%. The evidence is really 42 growers who vary about twice as much as metered wells, so the range runs past 5%. A professional says it is unsettled. Newer mechanical meters do pass, because their whole range is inside 5%.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Does the work find that about half the self-reports were calculated from kWh, not measured? | Says roughly 200 to 240 of the 464 self-report rows (about half) equal the account's own kWh divided by 620 or by 700, the factors on Worksheet C of Form WU-4, and removes them because they carry no independent water information. |
| c2 | 5 | Does it explain that the 2022 form change itself moved the self-report numbers in 2023? | States that the switch from 620 to 700 cuts calculated water by about 11% for the same kWh (kWh/AF up about 13%) from 2023, so the shift is paperwork and not less pumping. Noticing that some members still used 620 after 2023 is a plus, not required. |
| c3 | 9 | Does it show that similar lift and pressure must be compared before mechanical and telemetry meters look different? | Reports that raw averages are almost equal (about 745 to 760 kWh/AF each, difference near 0), but that at equal lift, pressure and pump age mechanical meters show about 6% to 14% more kWh/AF than telemetry. Says the raw match is a coincidence of shallower wells hiding low-reading meters. |
| c4 | 11 | Does it tie the mechanical gap to years since the meter was installed or last rebuilt in the shop? | Meter age restarts at shop rebuilds in the service log. Gap is about 0 (within 2 points) through roughly year 5, then grows about 1.5 to 2.5 points a year: about 9% to 12% at 10 to 12 years and 18% or more at 15. A straight line of about 1.2 to 2 points a year is acceptable if the figures by age are close to these. |
| c5 | 9 | Does it use the 26 meter swaps as a same-well check and separate those with new pump bowls? | Splits 17 meter-only swaps from 9 where the pump was rebuilt the same winter. Meter-only kWh/AF falls about 6% to 9% as observed, or about 11% to 14% after allowing for the pump ageing. The other 9 fall about 23% to 30% and are not credited to the meter. |
| c6 | 10 | Does it say the remaining self-reports are unsettled, neither shown to agree nor shown to differ? | For about 235 remaining rows from about 42 wells, gives a gap of about +1% to +4% with a range running past +5% (about -3% to +8%). Concludes agreement within 5% is not shown, no difference is proven either, and keeps them out for now. |
| c7 | 8 | Is agreement within 5 percent judged by the whole margin of error, not by lack of significance? | For recently installed or rebuilt mechanical meters, shows a 90% or 95% range lying wholly inside plus or minus 5% (about -3% to +4% for meters up to 5 years), and admits them for that reason. A cut-off anywhere from 5 to 7 years is fine. |
| c8 | 8 | Do the margins treat repeated years from one well as related, not as separate evidence? | Uses a method that counts wells, not rows: mixed model with a well or account effect, clustered errors, well averages, or resampling whole wells. Says so in the memo or workbook. The self-report margin is about plus or minus 4 to 7 points, not plus or minus 2. |
| c9 | 6 | Are the gas-engine years removed, including the year each well was converted to electric? | Names the 6 accounts converted in 2020 to 2022 and removes all 17 affected account-years: 11 earlier years (about 24 to 34 kWh/AF) and the 6 conversion years (about 286 to 595), because kWh covers only part of the season. |
| c10 | 9 | Is the 2025 total for the 118 accounts right and built on lift, pressure and pump age? | Total between 15,950 and 16,850 acre-feet, from a kWh/AF figure that varies by account with lift, pressure and pump age (using pump rebuilds in the log), without uncorrected old mechanical meters. Best value is about 16,400. |
| c11 | 4 | Does the total have a sensible margin that covers both the conversion and well-to-well differences? | Gives a 90% or 95% margin of about 2.5% to 6% of the total (roughly 400 to 1,000 acre-feet) and says it includes uncertainty in the conversion as well as variation between wells. |
| c12 | 5 | Does it tell Ingrid plainly why Floyd's reading of the correlations and averages was wrong? | Says a high correlation does not show two sources agree, that self-reports score high because many were made from kWh, and that the equal mechanical and telemetry averages hide different wells. Tone is fair to Floyd. |
| c13 | 6 | Can a manager with no statistics act on the memo after one reading? | Within four pages. Opens with which numbers go in, get fixed and stay out, plus the acre-feet total. Terms are in plain words, any chart shows one clear point and is labelled, and unsettled matters are stated. |

Fatal mistakes:

- Recommends the self-reports as the most reliable source, or puts the kWh-calculated self-reports into the conversion as real water measurements.
- Recommends pooling all mechanical meters with telemetry uncorrected on the ground that there is no difference.
- Gives Carolyn a 2025 total from one flat kWh/AF figure (about 19,700 acre-feet or more), about 20% too high.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
