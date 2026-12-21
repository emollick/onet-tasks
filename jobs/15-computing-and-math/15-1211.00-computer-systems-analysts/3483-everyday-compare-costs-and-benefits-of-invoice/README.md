# Compare costs and benefits of invoice readers

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3483

> **O\*NET task:** Prepare cost-benefit and return-on-investment analyses to aid in decisions on system implementation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a five-year cost-benefit workbook and a one-page summary comparing two invoice-reading systems with continued manual entry keying at a customs broker. |
|:---|:---|
| Employer (invented) | Porter Street Customs Brokers, Inc., Detroit, MI |
| To hand over | Excel workbook with live formulas and a one-page Word summary |
| Time a person needs from scratch | **17 hours** (three estimates: 15, 17, 18) |
| Left for a person after the AI | **78 minutes**, so 92.4% of a person's time is saved (three judges: 68 minutes, 78 minutes, 85 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#systems** | Tuesday, November 17, 2026
>
> **Carolyn Singh** 9:04 AM  
> Morning. Debra wants to decide on the invoice reader Monday. Keelson's add-on, Merrow, or leave entry keying as it is. I need the cost-benefit on it from you.
>
> **Carolyn Singh** 9:06 AM  
> Two things please:
> 1. Excel workbook with the full analysis, both products against staying as we are. Live formulas, so Kevin can change an assumption and see it move.
> 2. One page in Word for Debra. Which one you'd go with, the numbers behind it, and what could change the answer.
>
> **Kevin Fernandez** 9:09 AM  
> Use my "how we do the numbers" sheet for the method. Labor file has overtime, temps and the 2026 rates.
>
> **Lori Perkins** 9:12 AM  
> Trial log is in there too. Use our trial times, not the sales numbers. The correction log is the full 12 months. Entry export is the same 12 months, so take your volumes from that.
>
> **Carolyn Singh** 9:14 AM  
> Both quotes are final. Wei's email has our own hours.
>
> **Carolyn Singh** 9:15 AM  
> Debra will also ask how fast our volume has to grow before Merrow beats Keelson on hard dollars. Put that number on her page.
>
> **Kevin Fernandez** 9:17 AM  
> And keep soft dollars separate. She'll ask.
>
> **Carolyn Singh** 9:18 AM  
> Need both by end of day Friday. Thanks.
>
> *Files: entries_nov25-oct26.csv, capture_trial_oct2026.xlsx, correction_log_nov25-oct26.xlsx, entry_dept_labor_nov25-oct26.xlsx, Keelson_quote_Q-26-1183.pdf, Merrow_quote_MD-4471.pdf, RE_our_time_on_the_two_readers.eml, how_we_do_the_numbers.docx*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Keelson\_quote\_Q-26-1183.pdf](inputs/Keelson_quote_Q-26-1183.pdf) · PDF, 3 KB
- [Merrow\_quote\_MD-4471.pdf](inputs/Merrow_quote_MD-4471.pdf) · PDF, 3 KB
- [RE\_our\_time\_on\_the\_two\_readers.eml](inputs/RE_our_time_on_the_two_readers.eml) · email, 1 KB
- [capture\_trial\_oct2026.xlsx](inputs/capture_trial_oct2026.xlsx) · Excel workbook, 13 KB
- [correction\_log\_nov25-oct26.xlsx](inputs/correction_log_nov25-oct26.xlsx) · Excel workbook, 11 KB
- [entries\_nov25-oct26.csv](inputs/entries_nov25-oct26.csv) · CSV table, 1.1 MB
- [entry\_dept\_labor\_nov25-oct26.xlsx](inputs/entry_dept_labor_nov25-oct26.xlsx) · Excel workbook, 7 KB
- [how\_we\_do\_the\_numbers.docx](inputs/how_we_do_the_numbers.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [invoice\_reader\_cost\_benefit.xlsx](output/invoice_reader_cost_benefit.xlsx) · Excel workbook, 691 KB
- [invoice\_reader\_one\_page.docx](output/invoice_reader_one_page.docx) · Word document, 38 KB

invoice\_reader\_one\_page.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="invoice_reader_one_page.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carolyn, I've finished the Excel workbook and Debra's one-page Word document. **I'd go with Keelson.** Both products pass Kevin's two tests, and Keelson comes out about \$9,800 ahead on hard dollars over five years.
>
> | | Keelson | Merrow |
> |---|---|---|
> | Up-front cost | \$10,545 | \$31,774 |
> | Five-year total cost | \$95,584 | \$251,826 |
> | Net present value, hard dollars | \$103,497 | \$93,745 |
> | Payback | 6.0 months | 17.4 months |
> | Soft dollars, kept separate (present value) | \$5,288 | \$50,749 |
>
> **Growth number for Debra:** volume has to grow about 3.1% a year, every year, before Merrow beats Keelson on hard dollars. Kevin's plan is 2%, so the gap is narrow.
>
> **What she may push on**
> - **Soft dollars:** adding them puts Merrow about \$35,700 ahead. Most of that is writer time we would still be paying for, so I didn't choose on it.
> - **Kevin's what-ifs:** Keelson passes all three. Merrow misses the 24-month payback if hours saved come in 25% lower, or if go-live slips three months.
> - **Smaller miss on hours:** I added a case with hours saved 10% lower. Merrow edges ahead there by about \$2,400.
> - **Month-by-month check:** I added this because temps were only here six months of the year. If saved hours can't shift between months, Keelson falls to \$81,624 and still passes. Merrow falls to \$39,291 and misses the payback limit.
>
> **Worth asking before Monday**
> 1. **Lori:** how many entries did we key from November 2024 to October 2025? The files cover only one year, so I can't tell whether we are really nearer 2% or 3%.
> 2. **Lori:** what else do the temps do? They billed 912 hours, but the entries under their code come to about 91 hours at trial speed. The hard savings depend on actually booking fewer temp hours.
> 3. **Mason:** Keelson's setup maps invoice layouts for our 20 largest clients, which is about 69% of what we key. What happens with the other 33?
>
> Kevin can change the blue cells on the Inputs sheet and the whole workbook moves. The Word page does not update, so it needs editing if he changes anything. My assumptions are on the "Notes and checks" sheet. I checked both files in LibreOffice, not in Excel or Word.
>
> Files are in output/:
> - invoice_reader_cost_benefit.xlsx
> - invoice_reader_one_page.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 78 minutes | 3 | 1 |
| Without it | 55 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. Choosing Keelson is still right, and most of the analysis is sound. But the growth figure Debra specifically asked for is wrong, and one warning is false, so her page should not reach her until corrected.
  - Correct the workbook so each product's first-year temp and overtime savings count only the months it is running, in the product sheets, the what-if calculations and the explanatory notes. (25 minutes)
  - Correct the growth rate on Debra's page at which Merrow overtakes Keelson, from about 3.1% to about 4.0% a year, with the sentences and entry counts around it. (5 minutes)
  - Remove or rewrite the warning on Debra's page that Merrow edges ahead if both readers save 10% fewer hours, because Keelson actually stays ahead. (5 minutes)
  - Update the other figures on Debra's page from the corrected workbook: both products' value, payback and return, Keelson's lead, the what-if table and the soft-dollar comparison. (15 minutes)
- **55 minutes** (counts). The Keelson recommendation holds and most of the analysis is sound. But Merrow's first-year savings are overstated, so the growth figure Debra specifically asked for is wrong and one warning on her page is false.
  - Correct the workbook so each product's 2027 savings count only temp and overtime hours after it goes live, including in the what-if and growth calculations, then recheck results. (30 minutes)
  - Replace the growth figure Debra asked for on her page: Merrow overtakes Keelson at about 4.0% a year, not 3.1%, and update the entry count and nearby wording. (7 minutes)
  - Remove or rewrite the false warning that Merrow wins if both save 10% fewer hours, on Debra's page and in the workbook's explanatory note. (6 minutes)
  - Update the other Merrow figures on Debra's page from the corrected workbook, including value, payback, return, soft dollars, what-if results and Keelson's lead. (12 minutes)
- **60 minutes**. Choosing Keelson is still right, and most of the analysis is sound. But Merrow's first-year savings are overstated, so the growth figure Debra will ask about is wrong and one warning on her page is false.
  - Correct the workbook so each product's 2027 savings count only the months it is running, in the main sheets and the what-if calculations, then check the new results. (30 minutes)
  - Change the growth rate at which Merrow overtakes Keelson on Debra's page from 3.1% to about 4.0%, along with the entry counts and the comment beside it. (7 minutes)
  - Update the other figures on Debra's page, including Merrow's value, payback, return, soft dollars, Keelson's lead and the what-if table, to match the corrected workbook. (15 minutes)
  - Remove or rewrite the warning that Merrow wins if both readers save 10% fewer hours, on the page and in the workbook's explanatory note. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Merrow starts in May 2027, yet the workbook has it removing all of that year's temp hours, including those before May. Corrected, Merrow's net present value is about \$85,000, not \$93,745, and payback is 21 months, not 17.4. *(reasoning or advice)*
2. Debra's page says Merrow overtakes Keelson once volume grows about 3.1% a year. With Merrow's first-year savings counted properly, the figure is about 4.0%. This is the number she specifically asked for, and it makes Keelson's lead look more fragile than it is. *(fact or figure)*
3. The page warns that if both readers save 10% fewer hours, Merrow edges ahead by about \$2,400. With the first-year savings corrected, Keelson stays ahead by about \$1,200, so this warning is false. *(reasoning or advice)*

The verdict: The recommendation of Keelson is right, and volumes, costs and layout are sound. But Merrow's first-year savings are overstated, which halves Keelson's true lead of about \$19,000 and gives Debra the wrong break-even growth rate: 3.1% instead of about 4%.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | A fully live, traceable workbook handles the messy volumes, trial times and quotes correctly and supports a clear, correct Keelson recommendation. | A fully live, well-checked workbook that avoids most of the data traps and supports a clear, correct recommendation of Keelson. | A fully live, well-checked workbook handles volumes, fees and corrections properly and supports a clear one-page recommendation that stays right after correction. |
| What holds it back | Merrow's first-year savings are overstated, so the growth figure Debra asked for reads 3.1% when it should be about 4.0%. | The break-even growth rate Debra specifically wanted is wrong: 3.1% instead of about 4.0%, because Merrow's first-year savings are overstated. | Merrow's part-year savings are overstated, so the growth break-even Debra asked for reads 3.1% instead of about 4.0%, and one warning is false. |
| Why this grade | The recommendation is right and the workbook is thorough and easy to adjust. One first-year error overstates Merrow, making the requested growth figure wrong and one warning false, but it does not change the decision. | The recommendation is right and the workbook is thorough and adjustable. One first-year calculation slip flatters Merrow, misstating the requested growth figure and creating a false warning, but correcting it only strengthens the same decision. | The advice to buy Keelson is right and the workbook is strong and usable. One first-year slip flatters Merrow and misstates the requested break-even, but fixing it only strengthens the same decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **68 minutes**. Choosing Keelson is right and the analysis is well built. But the growth figure Debra specifically wanted is wrong, and Merrow's first-year savings are overstated, so her page makes a fairly safe choice look like a close call.
  - Correct the workbook's first-year savings for both products to the controller's part-year rule, including the what-if and growth calculations, then check the new results. (35 minutes)
  - Update Debra's page: growth needed is about 4.0%, not 3.1%; Keelson leads by about \$19,000; refresh both tables, payback and soft-dollar figures. (20 minutes)
  - Remove the false warning, on the page and in the workbook note, that Merrow pulls ahead if both readers save 10% fewer hours. (5 minutes)
  - Send Carolyn a corrected covering message, because its results table, growth figure, 10% warning and soft-dollar gap repeat the old numbers. (8 minutes)
- **78 minutes** (counts). Choosing Keelson is right and the analysis is sound, but a first-year savings error breaks the controller's rule. It makes the growth number Debra specifically wanted wrong and understates Keelson's lead by about half.
  - Correct the workbook's 2027 savings to take months live as a share of a full-year figure, on both product sheets and the what-if and growth calculations, then recheck results. (40 minutes)
  - Replace the growth figure on Debra's page: Merrow needs about 4.0% yearly growth to win, not 3.1%, and reword the comments about 2% versus 3%. (10 minutes)
  - Update the remaining figures on Debra's page, including Merrow's value, payback, Keelson's lead and the what-if table, and remove the false warning about 10% fewer hours. (20 minutes)
  - Send Carolyn a corrected covering message with the new figures, growth rate and lead, dropping the claim that Merrow edges ahead on slightly fewer hours. (8 minutes)
- **85 minutes**. The Keelson recommendation holds and the workbook is well built. But first-year savings break the controller's part-year rule, so the growth figure Debra specifically wanted is wrong, and one warning on her page is false.
  - In the workbook, work out 2027 savings as a full year, then take the months live, on both product sheets, the what-if calculations and the explanatory notes. (40 minutes)
  - Correct the growth figure on Debra's page from 3.1% to about 4.0%, with the 2031 entry count and the comments about how close the decision is. (10 minutes)
  - Replace the other changed figures on Debra's page, including Merrow's value, payback, return, soft dollars and what-if results, and the size of Keelson's lead. (20 minutes)
  - Remove or rewrite the false warning, on the page and in the workbook, that Merrow moves ahead if both readers save 10% fewer hours. (8 minutes)
  - Send Carolyn a corrected covering message, since the original repeats the wrong lead, growth figure, payback and 10% warning. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Merrow starts in May 2027 but is credited with temp and overtime savings from the whole year. The controller's method takes 8/12 of a full-year figure. Merrow's value should be about \$85,000 with 21-month payback, not \$93,745 and 17.4 months. *(reasoning or advice)*
2. Debra's page says volume must grow about 3.1% a year before Merrow beats Keelson. Under the controller's part-year rule it is about 4.0%, so Keelson's lead is safer than she is told: roughly \$19,000, not \$9,800. *(fact or figure)*
3. The page and message say Merrow edges ahead by about \$2,400 if both readers save 10% fewer hours. With the first year worked out by the controller's method, Keelson stays ahead by about \$1,200, so this warning is false. *(fact or figure)*

Slips that would do no harm:

1. The message says Keelson's setup for 'our 20 largest clients' covers about 69% of keyed work. That holds only when ranking clients by keyed entries; ranked by all entries it is about 43%. The workbook states the basis, the message does not. *(wording)*

The verdict: The recommendation of Keelson is right, and the workbook is live, clear and well sourced. But it over-credits Merrow's first year, so Keelson's lead looks half its true size and the growth figure Debra asked for should be about 4.0%, not 3.1%.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | about the same | about the same | better |
| Finish | better | about the same | better |
| What it does best | A fully live, traceable workbook that handles the volumes, trial times, fees and hard/soft split correctly and supports the right choice, Keelson. | A live, traceable workbook handles messy source data properly and supports a correct Keelson recommendation, with useful checks such as whether temp hours really disappear. | A fully live, traceable workbook and a clear one-page recommendation that reach the right choice and keep hard and soft dollars separate. |
| What holds it back | It misapplies the part-year rule for Merrow, so Debra's requested growth number reads 3.1% instead of about 4.0%. | Merrow's part-year savings break the controller's rule, so the growth number Debra specifically wanted reads 3.1% instead of about 4.0%. | Merrow's part-year 2027 savings are overstated, so the growth number Debra was promised reads 3.1% instead of about 4.0%. |
| Why this grade | The recommendation is right and the workbook is thorough and adjustable. One misread first-year rule makes Keelson's lead look too thin and skews the growth figure, but most professionals would slip somewhere in this many-trapped job. | The recommendation is right and the workbook is thorough and usable. One subtle first-year error misstates Merrow's value, the growth threshold and one warning, but correcting it only strengthens the same choice. | The recommendation is right and the analysis is thorough and easy to check. One first-year error makes the rival look closer than it is and spoils the requested growth figure, but the decision does not change. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the full model independently in Python from the inputs: both products' cost, hard benefit, net present value, payback, return on investment and soft dollars all match the workbook, the Word page and the message.
- Checked base volumes against the entry export: 9,399 keyed entries, 58,424 lines and 44,270 pages. FAX is counted as paper, EDI and XLS are left out, and there are no duplicate entries.
- Checked trial times with header per entry and lines per line at the real document mix: 1,068.9 hours saved for Keelson and 1,962.0 for Merrow, both matching.
- Checked corrections, cause KEY only: 58 items, \$11,205 paid and 107.5 broker hours. Trial mistakes of 21, 16 and 8 give the cuts used.
- Checked quote terms: Keelson 4% increases and the \$0.60 overage, Merrow 36-month fixed fees then 5%, interface access with Merrow, and fees running from January 1. All applied correctly.
- Reran Kevin's three what-ifs plus the 10% fewer hours and no-corrections cases: all match.
- Reran both products at the stated break-even growth of 3.06%: both come to about \$108,238, so 3.1% is right.
- Traced the month-by-month formulas: the logic holds, and the monthly hours add up to the year.
- Compared the copied entry, trial and correction data in the workbook with the originals row by row: no differences.
- Changed growth, fees, go-live months, rates and temp hours and recalculated in LibreOffice: every sheet moved sensibly and no errors appeared.
- Rendered the Word file: it is one page, readable, and its figures agree with the workbook.
- Checked the side claims (91 temp hours, 69% share of the top 20 clients, \$49,200 exit fee, the November 23 date): all hold.

Inspector 2:

- Rebuilt the whole model independently in Python from inputs/ (volumes, trial minutes, labor, corrections, both quotes, Wei's hours): total cost, hard benefit, NPV, payback, ROI and soft dollars match the workbook and the Word page for both products.
- Re-ran Kevin's three what-ifs plus the 10% fewer hours and no-corrections cases: every NPV and payback figure matches.
- Growth break-even: both products are equal at 3.06% a year in my model too, and the workbook's growth table shows only one crossing up to 20%. The 3.1% on the page is right.
- Compared the entry export (17,711 rows), trial log (72 rows) and correction log (98 rows) with the copies in the workbook: no differences. FAX is treated as paper, EDI and XLS are excluded, and only KEY corrections are counted.
- Checked quote terms: Keelson 4% from 2028, Merrow 5% maximum from 2030 including the page rate, Part 2 interface access charged to Merrow from January 2027, and the 10,000-entry allowance. All applied correctly.
- Changed inputs 17 ways in LibreOffice (growth, discount rate, go-live months, slip, fees, allowance, temp and overtime hours, writers): results moved sensibly, with no error cells, and the workbook's own checks stayed OK.
- Traced the month-by-month sheet formulas: they are consistent with the stated method and give \$81,624 and \$39,291.
- Viewed the Word page image and the main workbook page images: one page, readable, and the figures agree with the workbook.
- Checked the claims in message.md: 912 temp hours against about 91 hours at trial speed is right. The 69% client coverage figure holds only on one particular ranking of clients.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Base volumes keyed by hand (DOC\_SRC PDF plus SCN and FAX, Nov 2025-Oct 2026): PDF 8,016 entries, 49,518 lines, 37,606 pages; paper 1,383 entries, 8,906 lines, 6,664 pages. EDI and XLS are not keyed and are left out.
   - The work **agrees**
2. Keying hours at base volume, from trial header minutes per entry and line minutes per line by source: about 3,040 hours a year today. Keelson saves about 1,069 hours a year and Merrow about 1,962 (before 2% growth).
   - The work **agrees**
3. Keelson InvoiceReader, base case, hard dollars: Year 0 cost \$10,545; five-year total cost about \$95,600; five-year hard benefit about \$235,200; NPV at 9% about \$104,300; payback about 5.9 months; ROI about 146%. NPV with soft dollars about \$109,500.
   - The work **differs, and the work is wrong**: Small gap: \$103,497 against about \$104,300, partly from the 2027 part-year step, partly from a harmless correction-rate choice.
4. Merrow Docksight, base case, hard dollars, with Keelson interface access of \$750 plus \$225 a month included: Year 0 cost \$31,774; five-year total cost about \$251,800; five-year hard benefit about \$376,900; NPV about \$85,100; payback about 20.9 months; ROI about 50%. NPV with soft dollars about \$144,200.
   - The work **differs, and the work is wrong**: Work caps part-year hours against full-year temps and overtime, giving \$93,745 and 17.4 months; the method gives about \$85,000 and 21.
5. Recommendation under the controller's rule: Keelson. Both pass in the base case, and Keelson has the higher hard-dollar NPV by about \$19,100. Merrow leads by about \$34,700 only when soft dollars are added.
   - The work **agrees**
6. What-ifs, hard-dollar NPV and payback. Hours saved 25% lower: Keelson \$61,200 and 10.1 months, Merrow \$57,100 and 24.4 months (fails 24 months). No growth: Keelson \$96,400 and 6.0, Merrow \$58,300 and 23.2. Go-live three months late: Keelson \$94,400 and 11.8, Merrow \$71,500 and 26.2 (fails).
   - The work **differs, and the work is wrong**: Passes and fails match, but Merrow's no-growth and late-start values are overstated by the same 2027 error.
7. Growth at which Merrow's hard-dollar NPV equals Keelson's: about 4.0% a year, against 2% in the plan. Merrow gains from growth because more of its saved hours replace temps.
   - The work **differs, and the work is wrong**: Work says 3.1%; rerunning with the controller's part-year rule gives about 4.0%.
8. Tolerance: cutting correction costs by one overall trial error rate instead of by document source moves each NPV by less than \$500 and changes no conclusion.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
