# Review the research on slow-moving spares forecasting

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › demanding assignment for O\*NET task 23986

> **O\*NET task:** Review research literature.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The vendor, the white paper and the savings it claims in this assignment are invented. A real firm sells software under a similar name and is not meant.

| What was asked | Read nine sources on forecasting slow-moving spare parts and tell a chemical company which method to use and how much inventory it would really remove. |
|:---|:---|
| Employer (invented) | Tunica Bend Chemical Company, Baton Rouge, LA |
| To hand over | Word write-up of up to five pages and an Excel evidence workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 23, 26, 27) |
| Left for a person after the AI | **45 minutes**, so 97.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 40 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **REQ-0048812**
>
> | | |
> |---|---|
> | **Opened by** | Debra Nichols, Director, MRO Materials |
> | **Assigned to** | Decision Sciences (Kai Rice's queue) |
> | **Opened** | Tue, July 14, 2026, 8:06 AM |
> | **Needed by** | Mon, July 27, 2026 |
> | **Category** | Analysis / research |
> | **Title** | What does the research actually say about slow movers? |
>
> **Description**
>
> Hey team,
>
> We're picking new planning settings for our slow-moving spares, and Cordant is pitching us on a 28% cut. They keep pointing at "the research." Our library pulled the papers, and I got about a page into the first one. Could one of you read the whole stack and tell me what it says for a place like ours?
>
> What I'm after:
>
> - Which forecast method and which demand distribution the research supports for our slow-mover profile. One of each, since that's how the system takes it.
> - How much slow-moving inventory that would take out. I need one planning number, in dollars and as a percent of the total slow-mover balance, with a low and a high. Randy's email has the date he counts to. Tell me what comes later too, if anything.
> - What you make of Cordant's 28%.
> - Which papers you leaned on, which you didn't, and why.
> - What the papers can't tell us, and what you'd do about it before the settings freeze.
>
> Please send back two things:
>
> 1. A write-up in Word, five pages tops. Randy in Finance and I are the readers and neither of us does this for a living, so go easy on the math. I'll be pulling my steering committee slide from it.
> 2. An Excel workbook with a row for each source (what they studied, what they compared, what they found, what you make of it) and the working behind your number, so Kai can check it.
>
> Everything's attached: the eight papers, Cordant's white paper, our planning procedure, the June parts extract, and the email thread from yesterday. Just work from what's here plus what you know. No need to go hunting for more papers.
>
> No rush today, but I do need a few days with it before the 30th.
>
> Thanks a bunch!
>
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Harlow\_Venkataraman\_2015.pdf](inputs/01_Harlow_Venkataraman_2015.pdf) · PDF, 180 KB · marked "simulated" for this repository
- [02\_Oyelaran\_Stroud\_Harlow\_2018.pdf](inputs/02_Oyelaran_Stroud_Harlow_2018.pdf) · PDF, 135 KB · marked "simulated" for this repository
- [03\_Lindqvist\_Aboagye\_2019.pdf](inputs/03_Lindqvist_Aboagye_2019.pdf) · PDF, 134 KB · marked "simulated" for this repository
- [04\_Castellanos\_Nwosu\_Brandt\_2024.pdf](inputs/04_Castellanos_Nwosu_Brandt_2024.pdf) · PDF, 139 KB · marked "simulated" for this repository
- [05\_Whitcombe\_Durand\_2022.pdf](inputs/05_Whitcombe_Durand_2022.pdf) · PDF, 180 KB · marked "simulated" for this repository
- [06\_Pruett\_Nakagawa\_Bell\_2020.pdf](inputs/06_Pruett_Nakagawa_Bell_2020.pdf) · PDF, 108 KB · marked "simulated" for this repository
- [07\_Rasmussen\_Idowu\_2022.pdf](inputs/07_Rasmussen_Idowu_2022.pdf) · PDF, 160 KB · marked "simulated" for this repository
- [08\_Morrow\_Achterberg\_2017.pdf](inputs/08_Morrow_Achterberg_2017.pdf) · PDF, 92 KB · marked "simulated" for this repository
- [09\_Cordant\_white\_paper\_2026.pdf](inputs/09_Cordant_white_paper_2026.pdf) · PDF, 54 KB
- [MM-PR-214\_Slow\_Mover\_Planning\_Rev6.docx](inputs/MM-PR-214_Slow_Mover_Planning_Rev6.docx) · Word document, 39 KB
- [RE\_Cordant\_and\_the\_slow\_movers.eml](inputs/RE_Cordant_and_the_slow_movers.eml) · email, 4 KB
- [slow\_mover\_extract\_2026-06.xlsx](inputs/slow_mover_extract_2026-06.xlsx) · Excel workbook, 863 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Slow\_mover\_evidence\_and\_working.xlsx](output/Slow_mover_evidence_and_working.xlsx) · Excel workbook, 828 KB
- [Slow\_mover\_research\_writeup.docx](output/Slow_mover_research_writeup.docx) · Word document, 103 KB

Slow\_mover\_research\_writeup.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Slow_mover_research_writeup.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Slow_mover_research_writeup.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Debra,
>
> I read the whole stack. The write-up (four pages) and the workbook are ready. **The number for your slide is \$0.8 million off the slow-mover balance by December 31, 2027, which is 1.0% of the \$80.1 million.** The low is \$0.3 million and the high is \$1.3 million.
>
> - **Settings:** Use TSB for the forecast and the negative binomial for demand. Most of the papers prefer a close cousin, SBA, and on steady parts the two tie. TSB wins for us because the EDC unit is closing and every class D part gets the same setting.
> - **One more setting:** The service target needs to go from 95% to about 96%. Otherwise line fill would likely slip below the 95.0% Omar is holding to.
> - **Why it's small:** \$34.6 million is insurance spares, which the settings don't touch. Another \$22.9 million is parts used too rarely for the research to show a saving. On the \$22.6 million left, the research supports about 9% less stock, and only about 38% of that arrives in the first year.
> - **What comes later:** Expect about \$0.5 million more in 2028. The full effect is about \$2.1 million, but no study shows when the rest arrives.
> - **Cordant's 28%:** Don't plan on it. It compares one refiner's shelves with Cordant's own calculation, and their \$22 million counts your insurance spares. The methods you need already come with the upgrade.
>
> **Call the \$0.8 million provisional on the 30th.** No paper tested our parts, and the June extract has usage counts but not month-by-month quantities, so I couldn't test them either. Kai would need to replay five years of monthly usage before the August 14 freeze. I suggested August 7, but he hasn't agreed to that date. The workbook shows how to rescale the number from his result.
>
> **For Randy:** EDC's \$7.1 million of stock and \$7.8 million of class D parts with no use in five years are outside this number. Clearing either one is a disposal decision and could mean write-offs.
>
> **Two judgment calls to know about:**
> - The low and high are my own cases, not statistical limits.
> - I treated the two refinery-type papers and Cordant's benchmark as one refiner, because the part counts and months match. None of them says so outright.
>
> Files are in output/:
> - Slow_mover_research_writeup.docx
> - Slow_mover_evidence_and_working.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The \$0.8 million, the recommended settings and the Cordant verdict are well supported and correctly marked provisional. The known slips don't change the slide or the decision, and the workbook already tells Kai which smoothing constants to test.
- **Nothing** (the middle answer). It answers every question, and the \$0.8 million is well supported and labelled provisional. The faults barely touch that number. The overlooked forecast setting is in the workbook for Kai's test, before anything is frozen.
- **Nothing**. The settings, the \$0.8 million and the case against 28% all hold up and trace to the sources. The slips barely move any figure, and the workbook already tells Kai to test the unmentioned setting before the freeze.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**
  - Add the smoothing constant (0.15 today, 0.10 proposed, both to be tested in the replay) to the write-up's settings table, explanation, replay step and committee request, and to the message. (25 minutes)
  - Reword the message, write-up and workbook note to say about \$1.8 million of EDC's \$7.1 million is inside the base, contributing roughly \$0.06 million, so Finance avoids counting it twice. (15 minutes)
- **45 minutes** (counts)
  - Add the smoothing constant (0.15 today, 0.10 proposed, both tested in the replay) to the write-up's settings table, explanation and committee request, the message and the workbook summary. (30 minutes)
  - Say in the message, write-up and workbook that \$1.8 million of EDC's \$7.1 million is inside the savings base, and tell Finance how to avoid double counting. (15 minutes)
- **50 minutes**
  - State in the write-up, committee request and message that the smoothing constant must also be set, proposing 0.10 instead of today's 0.15, with both tried in the replay. (30 minutes)
  - Correct the message, write-up and workbook note: \$1.8 million of EDC's \$7.1 million is in the base, adding about \$0.06 million to the savings; warn Randy against double counting. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The write-up says only the service target changes alongside the new method. The forecast's smoothing constant must also be set: the plant runs 0.15 and the workbook assumes 0.10. The write-up and the committee request never mention it. *(missing)*
2. The message tells Finance that all \$7.1 million of stock at the closing EDC unit is outside the savings number. About \$1.8 million of it is inside the base, so a later clean-out could be partly counted twice. *(fact or figure)*

Slips that would do no harm:

1. The high case for the end of 2028 is printed as \$2.3 million. The assumptions listed under it give about \$2.1 million. The workbook uses a faster run-off share for this column, and the write-up does not say so. *(fact or figure)*
2. The workbook says no study shows a saving on rarely used parts. The refinery study reports 7.2% for parts needed less than once a year, and the workbook quotes that figure elsewhere. Leaving these parts out is still reasonably cautious. *(fact or figure)*
3. The workbook says the power-utility study tested against "exactly what we run". It used the same type of method but a smoothing constant of 0.10, while the plant uses 0.15. *(wording)*

The verdict: The research is read well, and the \$0.8 million planning number, the recommended settings and the case against the vendor's 28% all hold up. It leaves out one setting that must be chosen before the freeze and misstates how much closing-unit stock is excluded.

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
| What it does best | It corrects each paper to equal service, strips out stock the settings cannot touch, and reaches a defensible \$0.8 million by Randy's date. | It corrects the papers' headline savings for lost service and background trends, then applies them only to the stock the settings can move. | It restates each paper at equal line fill, nets off the sister plants, and builds a defensible \$0.8 million dated to Finance's year-end count. |
| What holds it back | It never tells readers the forecast smoothing constant must also be set, and it misstates how much closing-unit stock sits outside the number. | It never tells the committee that the forecast's smoothing constant must also be set, and the message misstates how much closing-unit stock is excluded. | It never says the smoothing constant must also be set, and it tells Finance all EDC stock is outside the number when \$1.8 million is inside. |
| Why this grade | It answers every question with one defensible number, sees through misleading headline savings in the papers and the vendor pitch, and shows live working. The omitted setting and the overlap are easily fixed and barely move the answer. | It gives a defensible \$0.8 million, clear settings and a firm answer on the vendor's 28%, with live working behind it. Most analysts would miss several traps it catches. Its omissions are fixable before the freeze. | It answers every question in four plain pages, sees through inflated published savings and the vendor's claim, and gives a checkable number. The missed setting and the EDC overlap are small, fixable gaps that barely move the answer. |

<details>
<summary>1 report that did not hold when checked</summary>

- The write-up lists 'Kai, August 7' and 'Deepa and MRO Planning, August 12' as if they were agreed. They are only proposals and should be marked that way in the document Debra and Randy will use.
  - Dropped: The column sits in a 'What to do' table and reads as a proposed plan. The message says Kai has not agreed to his date.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the base from the June extract: \$80,100,645 total, \$34.59M class I, \$45.51M class D, \$22.59M in 3,046 parts with 5+ issue months. All match.
- Compared the workbook's Parts sheet with the extract cell by cell: identical, 9,486 rows.
- Recalculated the planning number: \$22.586M x 9.3% x (4.5/11.8) = \$0.801M, 1.0% of \$80.1M. Correct. The 2027 low and high also reproduce.
- Re-derived Harlow at 95.0% line fill: 9.8% SBA, 9.2% TSB, TSB target about 95.75%. Correct.
- Checked the Pruett, Lindqvist, Morrow, Rasmussen, Castellanos, Whitcombe and Oyelaran figures against the PDFs. The quoted numbers match.
- Recomputed the review's 19.9% average, 22% one-refiner share and like-for-like 9.7%. Correct.
- Checked the Cordant arithmetic (\$3.2M break-even, share of class D, double counting). Sound.
- Recalculated the 2028 high from the assumptions printed in the write-up: gives \$2.1M, not the printed \$2.3M.
- Tested the 'outside the number' claim for EDC against the Base sheet formulas: fails, \$1.78M of EDC stock is in the base.
- Compared current settings in MM-PR-214 section 4 with the settings assumed in the workbook: the smoothing constant differs and the write-up does not say so.
- Viewed all four write-up pages and the workbook page images: four pages, chart and tables readable, chart matches the text.

Inspector 2:

- Recounted the extract independently: 9,486 lines, \$80,100,645; class I \$34.59M; class D \$45.51M; 5+ issue months 3,046 parts, \$22.59M; zero-use 1,972 parts, \$7.75M; EDC \$7.12M. All match.
- Compared the workbook Parts sheet with the June extract: identical.
- Recomputed the planning number: \$22.586M x 9.3% x (4.5/11.8) = \$0.80M, 1.0%. Correct. The low case also reproduces.
- Recomputed the high case from the assumptions printed in the write-up: 2027 gives \$1.26M (1.6%), 2028 gives \$2.10M (2.6%). The printed 2028 figure of \$2.3M (2.9%) does not reproduce.
- Re-derived the Harlow, Oyelaran and Lindqvist restatements: 9.8% / 9.2%, 9.0%, and 11.7% / 11.0%. Correct.
- Checked the TSB/SBA tie point (2.3%) and the EDC share of the base (7.9%). Correct.
- Reproduced the review's 19.9% weighted mean, the one-refiner share (21.8%) and the 18.8% energy subset. Correct.
- Checked the Cordant critique against the white paper: 28% of \$80M, 49% of class D, \$640k / 20% = \$3.2M, line fill 94.7% to 85.2%. Correct.
- Checked the recommended settings against MM-PR-214 section 4 and the constants used in each paper. The smoothing constant is missing from the write-up.
- Checked dates (go-live, freeze, EDC closure, the 90-day rule) against the emails and procedure. Correct.
- Viewed all four write-up pages: legible, the chart matches the text, within the five-page limit. No error values in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. TSB forecast with a negative binomial distribution for the whole SM01 profile. On steady parts SBA and TSB are practically tied (file 06: 90.4 against 90.7, difference not significant). In the covered group EDC parts are \$1.79M and other parts \$20.88M. TSB saves about 21% of \$1.79M = \$0.38M on EDC parts and costs about 0.5% of \$20.88M = \$0.10M on the rest. SBA is acceptable if EDC parts are explicitly handled by hand. Croston without correction is not supported: it forecasts too high on average. The distribution is the larger lever (file 06: 100 to 92.9 for distribution alone, 100 to 97.1 for SBA alone, 90.4 for both).
   - The work **agrees**
2. TARGET SETTING. Interpolating file 01 Table 3, TSB / NB reaches 95.0% fill at a target of about 95.8%, and SBA / NB at about 96.1%. File 03 Table 2 gives 95.8% and 96.1%.
   - The work **agrees**
3. SAVING AT EQUAL FILL. File 01: at 95.2% fill SBA / NB needs about \$11.26M by straight-line reading between (94.1, 10.29) and (95.8, 11.79), against \$12.46M, so 9.6%; a curved reading gives 10.1%. TSB is about 9%. File 02, same data, gives about 9%. File 06: 9.6% (SBA), 9.3% (TSB). File 03 against SES / Normal: 11.7% (SBA), 11.0% (TSB), on faster parts. In file 05 the three rows that are monthly, against SES / Normal and at achieved fill (Bergqvist 8.1, Ito 11.3, Pruett 9.6) average 9.7%. Conclusion: about 9% to 10%, range 8% to 12%, in steady state.
   - The work **agrees**
4. BASE, from the June extract. Total 9,486 parts, \$80.10M. Class I: 1,068 parts, \$34.59M (43%). Class D with fewer than three issue months in the last 36: 5,266 parts, \$22.84M (29%). Covered: 3,152 parts, \$22.67M (28%), mean demand interval 7.9 months. Covered without EDC: 2,903 parts, \$20.88M (26%). The rule of five issue months in 60 gives \$22.59M. Applying three issue months to the 60-month column is too loose (\$28.0M); treat this as a minor slip.
   - The work **agrees**
5. FIELD RESULT, file 07. Ratio method: 0.908 / 0.953 = 0.953, so 4.7% at 12 months; 0.831 / 0.906 = 0.917, so 8.3% at 24 months. Simple subtraction gives 4.5 and 7.5 points. Either is fine. That is about 40% of the simulated 11.8% after one year and 70% after two.
   - The work **agrees**
6. THE NUMBER. December 31, 2027 is twelve months after go-live on January 4, 2027. 4.7% of \$20.88M to \$22.67M = \$0.98M to \$1.07M, about 1.2% to 1.3% of \$80.1M. Taking 9% to 10% and 40% of it in year one gives \$0.75M to \$0.9M, also acceptable. A sensible low is about \$0.5M and a high about \$1.5M to \$2M; other bounds are fine if explained. Later: 8.3% at two years = \$1.7M to \$1.9M by about the end of 2028, and 9% to 10% in the end = \$1.9M to \$2.3M (2.3% to 2.8%). These totals include the 2027 amount. Any stock written off when EDC closes (EDC holds \$7.1M in all classes) is a result of the closure, not of the method, and should be kept apart.
   - The work **agrees**
7. CORDANT. 28% of \$80.1M = \$22.4M, almost equal to the whole covered stock of \$22.67M. The 28% compares stock found on the shelf on one day with a calculated level. It uses the same refiner as files 01 and 02. The engine is tuned to mean absolute error, the weakness seen in file 04. The customer quote of 19% has no comparison group. The system upgrade already includes SBA, TSB and the negative binomial.
   - The work **agrees**
8. OTHER NOTES. Outside publications cited from memory are acceptable if real and labeled as such. A worker may weight the field study less because it is one company; what matters is that the 2027 figure reflects slow run-off and is not the full simulated saving.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Same target is not same service. Harlow and Venkataraman (file 01) and Oyelaran et al. (02) compare methods at one target, but achieved fill differs by about a point. A professional reads the stock at equal achieved fill, which nearly halves the saving. It also means the 95% setting in MM-PR-214 must go up.
- One refiner is presented as several studies. Files 01, 02 and 09 share 5,214 codes and 84 months, and file 05 counts all three. A professional treats them as one source and does not use the 19.9% average.
- Error measure that rewards near-zero forecasts (file 04). The proof needs professional knowledge: mean absolute error of an all-zero forecast equals mean demand, here 0.41, which beats the winning 0.447.
- Weekly and monthly demand intervals are not comparable (file 03, repeated in 05 and 09). 8.2 weeks is under two months. The comparison is also with limits typed in by planners; against smoothing with a Normal distribution the saving is 11.7% (76.0 against 86.1).
- The studies cover only part of the money. Every study drops parts with about less than one demand a year, and insurance spares. Putting those rules together with the parts extract and the procedure leaves about 28% of the balance. File 02 adds that for the slowest codes the stock level was one unit under every method in 94% of cases.
- Field results and timing (file 07 with the email thread). The other two plants fell as well. Net of them, the first-year effect is under 5%, and Randy counts only to December 31, 2027, twelve months after go-live.
- One method for the whole profile, with a unit closing. Every abstract but one favors SBA, but the email says one setting for all and that the EDC unit closes in June 2027. File 08 shows TSB costs 0.5% on steady parts and saves 21% on declining ones. EDC parts are 7.9% of the covered value, above the break-even of about 2.3%.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The planning number for December 31, 2027 is about \$1.0 million, roughly 1.2% to 1.3% of the total balance. | One planning number for the 2027 year end between \$0.7M and \$1.4M (0.9% to 1.7% of \$80.1M), with a low and a high around it, resting on the first-year result from the field study and the parts the research covers. |
| c2 | 10 | The saving is applied only to parts the studies covered, about \$22.7M of the \$80.1M. | Takes out insurance spares (class I, 1,068 parts, \$34.6M) and class D parts with too few issues for any study to have admitted them (5,266 parts, \$22.8M). Remaining base is \$21M to \$24M: 3,152 parts and \$22.7M with three or more issue months in the last 36, or 3,046 parts and \$22.6M with five or more in 60. About \$20.9M if the closing EDC unit is also left out. |
| c3 | 9 | The chemical-plant field study is corrected for the fall at plants that did not change method. | Says the reported 9.2% (12 months) and 16.9% (24 months) include a company-wide stock drive, and nets off the two other plants. Net effect is about 4.5% to 4.7% at 12 months and 7.5% to 8.3% at 24 months. So the field result is below, not above, the 11.8% simulated. |
| c4 | 9 | Harlow and Venkataraman's 17.4% is restated at equal achieved line fill, about 9% to 10.5%. | Sees that the two methods had the same target but different achieved fill (95.2% against 94.1%), and reads Table 3 at equal fill: about \$11.2M to \$11.3M against \$12.46M, a saving of about 9% to 10.5% for SBA (about 9% for TSB). Ideally notes that this matches the 9.6% at the power utility. |
| c5 | 9 | Recommends TSB for the single forecast setting, because of the Plaquemine EDC closure. | Picks TSB with the negative binomial. Reason: only one method is allowed for the whole profile, EDC parts will stop moving, SBA does not lower its forecast when demand stops, and TSB does. Weighs the small cost on steady parts (about 0.5%) against about 21% on declining parts. Choosing SBA also earns full points if EDC parts are explicitly pulled out or overridden by hand and this trade-off is argued. |
| c6 | 7 | Says most of the saving comes from the demand distribution, not from the forecast method. | Uses Table 2 of the power-utility paper to split the effect: changing only the distribution to negative binomial saves about 7%, changing only the forecast about 3%, both about 9.6%. Tells the reader that the distribution setting matters more than SBA against TSB, which differ by 0.3 points. |
| c7 | 9 | Explains why the machine learning paper’s 33% lower error is not a real improvement. | Explains that mean absolute error rewards forecasting close to zero when most months have no demand. Shows it: a forecast of zero every month would score 0.41 (the mean demand in Table 1), better than the model’s 0.447. Links this to the model forecasting about 65% too low (mean error −0.268 on 0.41) and to line fill falling to 85.2%. Sets the 31% aside. |
| c8 | 8 | Spots that Harlow, Oyelaran and the Cordant benchmark all use the same refiner’s data. | Says the three are one dataset, with evidence: 5,214 codes, 84 months, from January 2006 in the two papers, 4,871 left after removing the same 343, three-site Gulf Coast refiner. Counts them as one piece of evidence. Says the review counts this refiner three times, so its 19.9% cannot be used as it stands. |
| c9 | 7 | Notes that the aftermarket study’s 8.2 “periods” are weeks, so its parts move far faster than Tunica Bend’s. | Converts: 8.2 weeks is about 1.9 months, or about six demands a year. Tunica Bend’s covered parts average about 7.9 months, or about one and a half a year. So this is not evidence for very slow parts, although the paper, the review and Cordant present it that way. |
| c10 | 3 | States what comes after 2027, about \$1.7M to \$2.4M in total once settled. | Gives a later cumulative figure between \$1.5M and \$2.4M (about 2% to 3% of the balance), says it takes two years or more, and makes clear that it includes the 2027 amount. |
| c11 | 4 | Gives a plain verdict on Cordant’s 28% and \$22 million, with the decisive reasons. | Says the figure should not be used and gives at least two of these: it compares the shelf on one day with a calculated level, not method with method; it is applied to insurance spares and parts that hardly move; \$22M is about the whole value of the parts a forecast could affect (\$22.7M); stock cannot run off in one year. Notes that the upgrade already includes the methods. |
| c12 | 5 | Warns that the 95% target must be raised under the new settings to keep line fill at 95%. | Says that leaving the target at 95% with the new method would let achieved fill slip to about 94%. Recommends a higher setting, about 95.5% to 96.5% (the papers point to about 95.8% for TSB and 96% for SBA), to be confirmed on own data. |
| c13 | 4 | Names the real gaps and proposes a test on Tunica Bend’s own history before August 14. | Says no source gives usable evidence of savings for the very slow parts (\$22.8M), and proposes replaying its own issue history with the candidate settings, comparing stock at equal achieved line fill, before the freeze. Also suggests another route for the slowest or closing-unit parts, such as a final-purchase list, pooling between sites or a criticality review. |
| c14 | 4 | A finance reader can find the number and follow the reasons, and the workbook can be checked. | The write-up opens with the number, the settings and the verdict on Cordant, and explains technical terms in everyday words. It runs to five pages or fewer. The workbook builds the number step by step with live formulas and cites tables or pages. |

Fatal mistakes:

- Endorses Cordant’s 28% or tells Debra to commit to \$8 million or more of reduction by the end of 2027.
- Presents invented study results or invented publications as evidence.
- Recommends settings or a number that depends on letting line fill fall well below 95%, without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
