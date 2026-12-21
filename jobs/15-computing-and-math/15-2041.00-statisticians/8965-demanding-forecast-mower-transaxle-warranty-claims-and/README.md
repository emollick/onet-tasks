# Forecast mower transaxle warranty claims and costs

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › demanding assignment for O\*NET task 8965

> **O\*NET task:** Adapt statistical methods to solve specific problems in many fields, such as economics, biology, and engineering.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast a mower maker's transaxle warranty claims and cost, price a longer hour limit, and judge a supplier's claim that a redesigned part fixed the problem. |
|:---|:---|
| Employer (invented) | Alum Creek Reliability Group, Columbus, OH |
| To hand over | Word memo of up to three pages, Excel workbook, and R or Python script |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 42) |
| Left for a person after the AI | **32 minutes**, so 98.6% of a person's time is saved (three judges: 30 minutes, 32 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 66 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julia Padilla <jpadilla@alumcreekreliability.com>  
> **Date:** Monday, March 9, 2026, 7:52 AM  
> **Subject:** FW: Transaxle warranty, accrual and 1,800-hour proposal
>
> This one is yours. Tarlton builds zero-turn mowers in Circleville. Juan books the accrual on Friday, and the hour limit goes to their board the same day. Their files are attached.
>
> I want three answers.
>
> 1. How many transaxle claims will Tarlton pay, and how many dollars, for failures from March 1, 2026 through February 28, 2027? Count only machines shipped through February 28, 2026. Split it by Rev A and Rev B. Use the new bulletin rates, with no supplier recovery and no discounting.
> 2. Take a ZC machine built with Rev B and sold new. What does raising the hour limit from 1,200 to 1,800, with months held at 36, add to transaxle warranty cost per machine? Is \$60 enough? If not, what should they charge to cover it?
> 3. Can Juan carry Rev B at 28% of the Rev A claim rate? Yes or no, why, and what he should use instead.
>
> Give one number for each quantity in 1 and 2, with a 90% interval. For 1, the interval is for what they will actually pay. For 2, it is for the expected cost.
>
> Hand over:
>
> - A memo in Word, three pages at most, to Kimberly and Juan, for my signature. Answers first. Juan is a controller, so write it for him.
> - An Excel workbook with the tables behind every number in the memo.
> - The script, R or Python, that goes from their files to the results. Jacqueline Cook will rerun it and check the workbook against it.
>
> State your assumptions. There is no more data to be had before Friday, so do not hold an answer for it. If a number is weak, say how weak.
>
> Julia
>
> ---------- Forwarded message ----------  
> **From:** Kimberly Contreras, Warranty and Service Manager, Tarlton Power Equipment  
> **Date:** Thursday, March 5, 2026, 4:18 PM  
> **To:** Julia Padilla  
> **Subject:** Transaxle warranty, accrual and 1,800-hour proposal
>
> Julia,
>
> Files attached, with notes on each. Juan's draft has us at about \$128,000 for the year, using the Ostrander letter for Rev B. He also worked up the 1,800-hour option from the claims we turned down for hours, and got \$44 a machine. We would charge \$60.
>
> Sales wants the 1,800 hours badly. Two competitors already have it. I would like someone outside to check both numbers before we commit.
>
> Kimberly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ECN-2214\_input\_shaft\_seal.pdf](inputs/ECN-2214_input_shaft_seal.pdf) · PDF, 3 KB
- [FY27\_transaxle\_accrual\_DRAFT2.xlsx](inputs/FY27_transaxle_accrual_DRAFT2.xlsx) · Excel workbook, 8 KB
- [OH-LAB-0671\_transaxle\_endurance.pdf](inputs/OH-LAB-0671_transaxle_endurance.pdf) · PDF, 4 KB
- [Ostrander\_letter\_2026-02-19.pdf](inputs/Ostrander_letter_2026-02-19.pdf) · PDF, 3 KB
- [WB-26-03\_warranty\_terms\_and\_rates.docx](inputs/WB-26-03_warranty_terms_and_rates.docx) · Word document, 37 KB
- [file\_notes.txt](inputs/file_notes.txt) · text, 1 KB
- [hour\_meter\_survey\_winter\_2025-26.xlsx](inputs/hour_meter_survey_winter_2025-26.xlsx) · Excel workbook, 40 KB
- [registrations.csv](inputs/registrations.csv) · CSV table, 171 KB
- [shipments\_2021-10\_to\_2026-02.csv](inputs/shipments_2021-10_to_2026-02.csv) · CSV table, 354 KB
- [transaxle\_claims\_2026-03-02.xlsx](inputs/transaxle_claims_2026-03-02.xlsx) · Excel workbook, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [transaxle\_analysis.py](output/transaxle_analysis.py) · Python code, 55 KB
- [transaxle\_warranty\_memo.docx](output/transaxle_warranty_memo.docx) · Word document, 131 KB
- [transaxle\_warranty\_tables.xlsx](output/transaxle_warranty_tables.xlsx) · Excel workbook, 32 KB

transaxle\_warranty\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="transaxle_warranty_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="transaxle_warranty_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julia,
>
> The memo (three pages, for your signature), the workbook and the Python script are ready. One check is still open: I never opened the final workbook, as explained under "Before you send it".
>
> **Answers**
>
> 1. **FY27 claims:** Tarlton should book about \$203,000, not \$128,000.
>
> | | Claims (90% interval) | Dollars (90% interval) |
> |---|---|---|
> | Rev A | 125 (103 to 149) | \$134,300 (\$106,000 to \$165,000) |
> | Rev B | 55 (39 to 74) | \$68,500 (\$48,000 to \$91,000) |
> | Total | 180 (149 to 215) | \$202,800 (\$164,000 to \$246,000) |
>
> 2. **1,800 hours:** This adds \$109 per machine (90% interval \$89 to \$132), so \$60 is not enough. They should charge \$110. At \$60 they could cover a limit of about 1,500 hours. Juan's \$44 relies on denied claims, and only about one in five failures just past 1,200 hours gets filed.
>
> 3. **Rev B at 28%:** No. The new seal cut seal leaks by about 79% but did not change pump and motor wear, which costs four times as much per repair. Juan should carry Rev B seals at 21% of the Rev A rate and transaxle replacements at 100%. Over a full warranty, that works out to 51% of Rev A claims and 77% of Rev A dollars.
>
> **Where the numbers are weak**
> - **FY27 total:** I tested the method on FY26 using claims through February 2025. It predicted 238 claims (197 to 284) and Tarlton paid 196, just below the range. If FY27 runs that light, the cost is about \$167,000. The test also used the later hour-meter survey, so it was not fully blind.
> - **Wear past 1,200 hours:** This is extrapolated. If the wear rate stopped rising at 1,200 hours, the added cost would be \$78, still above \$60.
> - **Rev B seal rate:** It rests on 11 failures. The true figure could be 12% to 34% of Rev A.
>
> **Before you send it**
> - **Workbook:** Please page through it once. I checked the layout on an earlier test version, then changed fonts and added a table. My check of the final file was blocked by a permission setting. Two full script runs printed the same headline results, but I did not compare the workbooks cell by cell.
> - **Rerun:** Jacqueline should allow about 15 minutes. The `--quick` option is only a test run and gives different numbers.
> - **Added to the memo:** I included a line you did not ask for. The same machines will cost about \$231,000 more after February 2027, and Juan should decide whether that belongs on the books now.
> - **Date:** The memo is dated March 9. Change it if you sign later.
>
> Files are in /work/output:
> - transaxle_warranty_memo.docx
> - transaxle_warranty_tables.xlsx
> - transaxle_analysis.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The three answers are sound and well supported. But the controller's file instructions would not produce the amount he is told to book, and the memo makes last year's test look better than it was.
  - Rewrite the instruction for Juan's accrual file so it also replaces his Rev A claims and average payment, and the file then totals \$203,000. (10 minutes)
  - Correct the memo's account of last year's test: give the 28% miss in dollars, reconcile the \$167,000 light-year figure, and admit later survey data was used. (20 minutes)
- **32 minutes** (counts). The three answers are sound and the script runs. But the controller following the memo's file instructions would book the wrong amount, and the memo understates how far the method missed last year in dollars.
  - Correct the memo's instructions for the controller's accrual file so they also replace the old Rev A claims and average payment, making the file total \$203,000. (12 minutes)
  - In the memo, give last year's test miss in dollars (28%), correct or explain the \$167,000 light-year figure, and say the test used some later information. (20 minutes)
- **35 minutes**. The three answers are sound, clearly put and backed by the workbook. But one instruction to the controller produces the wrong total, and the memo makes the main forecast look safer than its own test showed.
  - Correct the accrual-file instructions so Juan also replaces the old Rev A claims and average payment; as written, his file will not reach the \$203,000 he is told to book. (15 minutes)
  - Rewrite the memo's paragraph on last year's test: give the 28% dollar miss and a light-year cost near \$144,000, and admit the test used later survey data. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells the controller to replace only the Rev B lines in his accrual file. The old Rev A claims and \$846 average payment stay, so the file gives roughly \$148,000 to \$170,000, not the \$203,000 he is told to book. *(reasoning or advice)*
2. The memo reports the failed test on last year only in claim counts, then gives \$167,000 as the light-year cost. In dollars the test missed by 28%; repeating that miss gives about \$144,000, below the stated low end of \$164,000. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the method was tested on data cut a year earlier. The test also used the later winter 2025-26 hour-meter survey and other later information. The cover message and workbook admit this, but the client's memo does not. *(missing)*
2. The memo says seal leaks come at a fairly steady rate from the first hour. Its own chart and table show the rate highest in the first 50 hours, then falling by more than half by 1,200 hours. *(wording)*
3. The chart caption says dots show paid claims, but the Rev B seal line has no dots and nothing says they were left out. Readers cannot see how scattered that evidence is. *(layout or craft)*

The verdict: All three answers are sound and clearly put, and rerunning the script reproduces the headline figures. But the accrual-file instructions do not lead to the \$203,000 recommended, and the memo understates how far costs could fall below forecast.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It models failures by meter hours and repair type, exposing why both the supplier's 28% and the controller's \$44 are misleading. | It separates cheap seal leaks from costly pump wear, ties both to hours run, and answers all three questions with defensible numbers and ranges. | It separates cheap seal leaks from costly hour-driven wear, so all three answers rest on the right cause and come with honest ranges. |
| What holds it back | Instructions for correcting the accrual file omit the Rev A lines, and the failed back-test's dollar miss is understated to the controller. | Its instructions for fixing the accrual file cover only Rev B, so following them gives well under the \$203,000 the memo says to book. | The line edits given for Juan's accrual file fix only Rev B, so his sheet would not reach the \$203,000 he is told to book. |
| Why this grade | All three questions get clear, well-supported answers that avoid traps many professionals would miss. The incomplete spreadsheet instruction and softened test result need fixing, but the right totals sit plainly on page one. | All three answers are clear, well supported and avoid traps many professionals would fall into. The incomplete spreadsheet instruction and softened test miss need quick fixes, but the booking figure and pricing advice stand. | All three questions get clear, well-supported answers, and it catches traps in the data many professionals would miss. The spreadsheet instruction and the understated test miss need fixing, but the main numbers and advice hold. |

<details>
<summary>2 reports that did not hold when checked</summary>

- By the work's own table, \$60 falls slightly short of the expected cost of a 1,500-hour limit, and the interval runs well above \$60. The memo offers this as a fallback without giving the cost or its interval.
  - Dropped: The workbook gives \$60.85 at 1,500 hours. 'About 1,500 hours' is fair rounding, and no interval was requested for this side option.
- The 90% interval for dollars actually paid (\$164,000 to \$246,000) is too narrow. The year-to-year swing is estimated from seal and transaxle claims pooled, which hides the much larger swing in transaxles. Transaxles are about 84% of the forecast dollars. The memo says the interval covers the yearly swing, but the method's own back-test fell outside its 90% range.
  - Dropped: Pooling four yearly totals is a defensible choice, disclosed as thin evidence. The interval already adds yearly variation; the wider alternative is only a rough estimate.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the full script on inputs/ with the default settings. It took about 17 minutes and every workbook cell matched the submitted file.
- Rebuilt the Rev A/Rev B split (5,989 and 2,955), void, paid and denied counts, code 399 handling and claim-created registrations from the raw files. All agree.
- Checked bulletin rates: seal kit \$413.75 and transaxle \$1,656.95 are correct.
- Made a rough independent FY27 Rev A count from claims by shipment year and age. It supports the workbook's 59 seal kits and 66 transaxles.
- Compared fitted with actual claims by model line and by owner type. They agree closely, so the assumption that failures follow meter hours holds.
- Checked Q2 sensitivities, the breakdown of the 32 denied claims, Ostrander's table and the Q3 shares against the files and workbook. They agree.
- Reran the FY26 back-test in dollars as well as claims. The dollar miss is much larger than the memo suggests.
- Followed the memo's instruction for editing Juan's accrual file. It does not produce \$203,000.
- Viewed all memo and workbook page images. The memo is three pages and everything is readable.

Inspector 2:

- Reran the full script on inputs/: it finished in about 17.5 minutes and every workbook cell matched the submitted file (0 differences).
- Recomputed the bulletin rates: \$413.75 per seal kit and \$1,656.95 per transaxle. Both are right.
- Recounted the files independently: 8,944 shipments (5,989 Rev A, 2,955 Rev B after the T421213-T421372 exception), 642 paid and 85 denied claims, 589 usable survey reads. All match.
- Checked the 32 denied ZC over-hours claims: 12 are past 1,800 h and 7 are seal kits, as stated.
- Checked hours per year by owner type and machine age from the raw survey: commercial about 400 h, residential about 80 h, with no drift by age. This supports the usage model.
- Hand-integrated the added wear between 1,200 and 1,800 h: about 6.6 to 7 transaxles per 100 machines, consistent with the memo's 6.5 and \$109.
- Checked the memo tables and bridge against the workbook: the sums and roundings agree.
- Recomputed the 'as light as FY26' scenario from the back-test on the Checks sheet: it gives about \$143,500, not \$167,000.
- Recomputed year-to-year variation for transaxles alone from the Checks sheet: about 19.5%, against the 6.7% pooled figure used in the model.
- Followed the memo's accrual-file instruction through Juan's draft: it does not reach \$203,000.
- Viewed all three memo pages and sample workbook pages: they are legible and within the three-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE ANSWERS<br>Question 1. Expected paid claims 188, 90% prediction interval 161 to 217. Expected cost \$208,000, interval \$174,000 to \$244,000.<br>Rev A: 133 claims, \$142,000 (64 seal, 69 wear). Rev B: 55 claims, \$66,000 (20 seal, 35 wear).<br>Juan's draft: 151 claims, \$127,671. It is low by about \$80,000, because it carries Rev B at 28% and uses last year's average payment (\$846), while the mix is moving toward transaxle replacements.<br>Question 2. Added cost \$126 per ZC machine, 90% interval \$102 to \$154. That is about 0.075 added transaxle replacements and 0.003 added seal repairs per machine. \$60 is not enough, even at the low end of the interval. A price of about \$125 to \$160 covers it. Baseline cost at 1,200 hours is about \$151 per ZC Rev B machine (not asked for).<br>Question 3. No. Rev B seal leaks run at about 23% of Rev A (90% interval 13% to 36%). Wear runs at about 0.85 times Rev A, interval 0.2 to 1.6, based on 4 claims, so no difference is shown and none is expected from a seal change. By 1,200 hours, Rev A has about 27 claims per 100 machines and Rev B about 16.5: 60% of the claims and 84% of the cost.
   - The work **agrees**
2. COST PER CLAIM from WB-26-03: seal \$58.40 + \$41.75 + 2.8 x \$112 = \$413.75. Wear \$1,062.00 + \$41.75 + \$38.00 + 4.6 x \$112 = \$1,656.95.
   - The work **agrees**
3. DATA FACTS<br>8,944 machines shipped: 5,989 Rev A and 2,955 Rev B. Rev B starts at serial T420801, except T421213 to T421372, which are Rev A. 642 paid claims, 85 denied, 13 void. Of the paid claims, 30 have cause code 399; the amount paid shows the cause (about \$350 to \$400 is a seal, over \$1,000 is a replacement). 8 paid claims have no hours. Rev A paid claims: 410 seal, 218 wear. Rev B: 10 seal, 4 wear. Small differences in handling codes 399 and blank hours do not matter.
   - The work **agrees**
4. HOW THE REFERENCE WAS REACHED<br>(1) Yearly hours for each line come from 564 survey readings on machines registered before any claim, divided by the share of mowing seasons elapsed. Medians are about 369 hours for ZC and 83 for ZE. About 46% of ZC machines reach 1,200 hours within 36 months and about 14% reach 1,800. (2) Machines without a genuine registration get a spread of possible sale dates taken from the ship-to-sale lag of registered machines shipped in the same month of the year. (3) Failure rate by hours is estimated as paid claims divided by the expected number of transaxles (two per machine) still in coverage at that many hours, with a separate Weibull curve for each cause. Seal shape is about 0.87. Wear shape is about 2.9, with about 6.6% of transaxles worn out by 1,200 hours. The bench data give shape 3.0 (12 failures, 4 suspended) and are used for shape only. (4) The forecast adds up each machine's expected claims as it moves through one more season, stopping at 36 months or 1,200 hours. (5) Intervals come from 400 bootstrap samples of machines, survey readings and bench units, plus Poisson variation for question 1.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES, all inside the ranges<br>Using only machines registered before any claim: 199 claims, \$212,000, \$123. Estimating Rev B wear from its own 4 claims: 183 claims, \$200,000, \$108. Smooth lognormal hours of use: 178 claims, \$194,000, \$143. Even use from April to October: 186 claims, \$206,000, \$123. Survival models, recurrent-event models, simulation and Bayesian models are all acceptable. Any hazard form that rises with hours for wear is acceptable. Accept a Rev B wear rate somewhat below Rev A if the memo says how weak the evidence is.
   - The work **agrees**
6. WHAT COMMON MISTAKES GIVE<br>Registered machines taken as the fleet, then applied to all shipments: about 278 claims, \$306,000, \$193 per machine. One failure curve for all causes, with Rev B scaled down: about 157 claims, about \$135,000, and an added cost under \$25. Hours of use taken from claims: about 168 claims, \$193,000, \$111; the errors partly cancel, so c8 checks the method. Hours spread evenly over calendar time: about 167 claims, \$189,000, \$133; again c9 checks the method. Price from denied claims: \$44. Bench life used as field life: about \$1,300 per machine.
   - The work **does not give this**: Lists results of common errors; the request did not need them, and the work makes none of them.

</details>

<details>
<summary>Complications built into the files</summary>

- Registration caused by claims. registrations.csv, claims file and bulletin WB-26-03 section 3: an unregistered machine is registered when its first claim is entered. About 230 of the 593 machines with paid claims got their record this way, and about 3,900 machines without claims have no record at all. Treating registered machines as the fleet inflates failure rates by about 45%. A professional uses all shipments as the base, or limits the study to machines registered before any claim.
- Rev B fixed one of two failure causes. The ECN, the claim cause codes and the supplier letter must be read together. ECN-2214 changed only the input shaft seal. Seal leaks come early; pump and motor wear comes late and costs four times as much. The supplier's 72% reduction is a fair equal-age comparison but covers only the first season: 137 of the 157 Rev A claims in it are seal leaks. Rev B machines are too young to have shown wear. A professional models the two causes separately and carries the Rev A wear rate over to Rev B.
- Failures past 1,200 hours are mostly invisible. Only 32 ZC claims were denied for hours in 12 months, and the draft prices the extension from them. Bulletin section 4 says dealers need not file once an owner knows coverage is over. About 145 such failures are estimated to have happened on ZC machines still within 36 months, about 80 of them between 1,200 and 1,800 hours. A professional projects the wear rate past 1,200 hours and applies it to the share of machines that get there.
- Hours of use are known only for failed machines and for the phone survey. Claim hours over-represent heavy users. The survey gives the spread of use, and machines leave coverage unseen when they pass 1,200 hours. A professional averages the failure rate over the survey spread.
- The clock is the mowing season, which no file states. Survey calls were made from November to January, after the season. Dividing hours by calendar months overstates use for recent machines. A professional accrues hours from about April to October; the failure dates confirm this.
- Dealers stock up before spring. Roughly 1,150 machines shipped by February 28, nearly all Rev B, were not yet sold. They are in scope and will start coverage in spring 2026. A professional estimates sale dates from the ship-to-sale lag of registered machines.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Are the 12-month totals for claims and dollars right? | Expected paid claims between 170 and 210 AND expected dollars between \$185,000 and \$235,000 (reference: 188 claims, \$208,000). |
| c2 | 6 | Is the Rev A and Rev B split of the forecast right? | Rev B is 45 to 70 claims and \$55,000 to \$80,000 (reference 55 claims, \$66,000). Rev A is 115 to 150 claims and \$120,000 to \$165,000 (reference 133 claims, \$142,000). |
| c3 | 12 | Is the added cost per ZC machine of the 1,800-hour limit right? | Between \$100 and \$155 per machine (reference \$126; about 0.075 added transaxle replacements per machine at \$1,656.95 each). |
| c4 | 8 | Does it reject the denied-claims method and the \$60 price, with a replacement price? | Says \$60 is not enough; explains that the 32 denied ZC claims are only a fraction of over-limit failures, because most owners and dealers never file once coverage is gone; gives a price tied to its own estimate and at or above it (roughly \$125 or more). |
| c5 | 10 | Are seal leaks and pump or motor wear modeled separately, with Rev B credited only for seals? | Fits or tabulates the two causes separately; applies a large Rev B reduction to seal leaks only (Rev B at about 15% to 35% of the Rev A seal rate); keeps Rev B wear at or near the Rev A wear rate, because the design change touched only the seal and the field data show no clear wear difference. |
| c6 | 8 | Is the answer on the 28% figure a reasoned no, with usable replacement figures? | Says no. Explains that the supplier's equal-age comparison covers only the first season, when failures are mostly seal leaks, while wear arrives later. Gives a replacement: separate seal and wear rates, or a blended Rev B figure by 1,200 hours of about 50% to 70% of Rev A claims (about 75% to 90% of cost), or its own Rev B claims and dollars for the year. |
| c7 | 9 | Does it find and correct for machines that were registered only because they had a claim? | States that many machines (about 230 with paid claims, about 260 counting denied) have a registration created on the day their first claim was entered, so registered machines overstate the failure rate. Corrects it, either by using all shipped machines as the base or by using only machines registered before any claim, for both the machines and their claims. |
| c8 | 7 | Does hours of use come from the phone survey, as a spread, rather than from claimants? | Uses survey readings to get a separate distribution of yearly hours for ZC and ZE. Averages over that spread, so machines that pass 1,200 hours drop out of coverage. Says or shows that hours on claims come from heavier users (or from failed machines only) and cannot stand for the fleet. |
| c9 | 5 | Are hours accumulated by mowing season rather than evenly through the calendar year? | Hours build up in roughly April to October or March to November, in both the survey conversion and the forecast. ZC median comes out near 320 to 400 hours a season. |
| c10 | 5 | Does the forecast handle unregistered machines and dealer stock? | Includes the roughly 3,900 unregistered machines and estimates their retail sale dates from registered ones. Recognizes that many recent machines (roughly 1,000 to 1,300) were still unsold at February 28 and start coverage in spring 2026. |
| c11 | 6 | Do the 90% intervals carry the right sources of uncertainty? | The question 1 interval combines estimation error (rates and hours of use) with chance variation in the claims. It is about 40 to 80 claims wide and \$50,000 to \$100,000 wide (reference 161 to 217 claims, \$174,000 to \$244,000). The question 2 interval reflects estimation error in both wear life and hours of use, and is about \$35 to \$85 wide (reference \$102 to \$154). |
| c12 | 4 | Is the bench test used properly, and the reach beyond 1,200 hours flagged? | Says no paid claims exist past 1,200 hours, so the 1,800-hour cost is an extrapolation. Uses the bench test only to support the wear-out pattern (Weibull shape near 3), not as field life, because bench duty is harsher. |
| c13 | 4 | Can a controller read the memo and act on it without help? | Three pages or fewer. The three answers, with numbers and intervals, come first. Plain words, and any technical term is explained. States how the new figures differ from Juan's draft (\$127,671 and \$44) and why. |
| c14 | 4 | Do script, workbook and memo agree, so a reviewer can trace each number? | The script reads the supplied files, runs without hand edits beyond a folder path, and has a fixed random seed. Its results match the workbook, and every headline number in the memo appears in the workbook. |

Fatal mistakes:

- Tells Tarlton that \$60 covers the 1,800-hour limit, or that the added cost per machine is below \$60.
- Tells Juan he can carry Rev B at 28% of the Rev A rate, or builds the forecast on that ratio.
- Gives no usable number for the 12-month accrual or for the 1,800-hour cost.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
