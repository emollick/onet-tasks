# Review a heat treating contract specification

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Materials Engineers](../README.md) › everyday assignment for O\*NET task 9005

> **O\*NET task:** Evaluate technical specifications and economic factors relating to process or product design objectives.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a customer's heat treating specification against a small shop's furnaces, cost and price nine forgings, and write the exceptions to send with the quote. |
|:---|:---|
| Employer (invented) | Lathrop Heat Treating Co., Houston, TX |
| To hand over | Excel contract review workbook and a Word exceptions sheet for the customer |
| Time a person needs from scratch | **19 hours** (three estimates: 18, 19, 20) |
| Left for a person after the AI | **40 minutes**, so 96.5% of a person's time is saved (three judges: 30 minutes, 40 minutes, 50 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Abebe Riley, Metallurgist  
> **From:** Walter Papadakis, General Manager  
> **Copy:** Tamika Pena, Sales; William Dubois, Quality; Edward Hicks, Plant  
> **Date:** Monday, September 14, 2026  
> **Subject:** Contract review, Pinemont RFQ 26-0917, 4130 75K quench and temper
>
> Pinemont wants to put nine 4130 forgings with us on a 12-month agreement. Their spec went to Rev E this year, and they want \$1.15 per lb or lower averaged over a monthly release. I need to know if we can meet the spec, what it costs us, and what we should quote.
>
> Please do the QP-07 review and give me two files by end of day Wednesday.
>
> 1. **Review workbook (.xlsx)**
>    - Spec review, clause by clause, with the cost per release of the clauses that drive cost.
>    - Load plan for each line: furnace, pieces per load, loads per release, furnace hours against open hours.
>    - Temper set point for each line, with the job history behind it.
>    - Cost and price for each line and for the whole release, with the spec as written and with the exceptions you recommend. Use live formulas so Tamika can change a quantity or a rate.
>    - A short summary at the front with your recommendation: what we quote, at what margin, and what I have to approve.
>
> 2. **Exceptions sheet for Pinemont (.docx, two pages at most)**
>    - Tamika will attach this to the quote on Friday, so write it to Selam Espinoza and their engineering group.
>    - List each exception by clause, what we offer instead, why, and what it saves them in price.
>    - Include the QTC count per line.
>    - Keep our costs and margins out of it.
>
> If there is a line we should not promise as written, say so plainly and tell them what we can do for it. Price it on that basis.
>
> Pinemont's email, line items and spec are in the folder, along with our equipment list, rate sheet, QP-07 and the 4130 job history.
>
> Walter

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4130\_QT\_job\_history.csv](inputs/4130_QT_job_history.csv) · CSV table, 10 KB
- [PWV-HT-075\_Rev\_E.pdf](inputs/PWV-HT-075_Rev_E.pdf) · PDF, 8 KB
- [QF-11\_equipment\_capability.xlsx](inputs/QF-11_equipment_capability.xlsx) · Excel workbook, 9 KB
- [QP-07\_contract\_review\_and\_estimating.docx](inputs/QP-07_contract_review_and_estimating.docx) · Word document, 38 KB
- [RFQ\_26-0917\_email.eml](inputs/RFQ_26-0917_email.eml) · email, 2 KB
- [RFQ\_26-0917\_line\_items.xlsx](inputs/RFQ_26-0917_line_items.xlsx) · Excel workbook, 6 KB
- [Shop\_rate\_sheet\_2026-07.xlsx](inputs/Shop_rate_sheet_2026-07.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Pinemont\_RFQ\_26-0917\_Exceptions.docx](output/Pinemont_RFQ_26-0917_Exceptions.docx) · Word document, 40 KB
- [Pinemont\_RFQ\_26-0917\_QP-07\_review.xlsx](output/Pinemont_RFQ_26-0917_QP-07_review.xlsx) · Excel workbook, 71 KB

Pinemont\_RFQ\_26-0917\_Exceptions.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Pinemont_RFQ_26-0917_Exceptions.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Pinemont_RFQ_26-0917_Exceptions.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Walter,
>
> The review workbook and the two-page exceptions sheet for Pinemont are done. **I recommend we quote all nine lines, with seven exceptions, at 32% margin. That is \$62,989 per release, or \$1.135 per lb, under their \$1.15.**
>
> | Per release | Cost | Price at 32% | Per lb | Margin at \$1.15 |
> |---|---|---|---|---|
> | Spec as written | \$47,659 | \$70,087 | \$1.263 | 25.3% |
> | With our exceptions | \$42,833 | \$62,989 | \$1.135 | 32.9% |
>
> **Line 9, the 8.5 in frac valve body, should not be promised as written.** None of our five jobs from 8 to 9 in made 75 ksi yield when tempered at 1200 F or hotter. We can temper it at 1160 F, guarantee process and hardness, and report the mechanicals. The price is the same.
>
> **What I need you to approve**
> 1. **The seven exceptions.** Three lower the price:
>    - 8.2: one QTC per line, which makes 9 per release instead of 14.
>    - 8.1: one hardness location per piece.
>    - 5.3: yearly furnace surveys.
>
>    The other four are 7.6 (line 9 only), 7.8, 8.6 and 9.1. They limit our guarantee and liability.
> 2. **Margin below 32% at the start.** QP-07 puts lines 6 and 9 in F-3 as the cheaper furnace, and I priced them there. But its quench tank has no history on sections over 3.5 in. Until it is proven, both lines should run in F-4, where the same quote earns 29.8% and F-4 is at 98% of open hours.
> 3. **Two proving runs for that tank.** They cost about \$6,400 one time and are not in the quote. F-3 then saves about \$16,500 a year.
> 4. **A floor for Tamika.** If Pinemont refuses the QTC exception, \$1.15 leaves 27.5%, or 25.4% while lines 6 and 9 are in F-4. I would first offer the fuller release sizes on lines 1 and 7, which bring us back to \$1.149 at 32%.
> 5. **Ten-year records for Pinemont.** We keep seven now.
>
> **Before Friday**
> - **Rework:** QP-07 guarantees mechanicals on proven sections but charges for rework when we followed the process. The sheet says the same. Decide how you will answer if they ask what the guarantee is worth.
> - **Customer code:** The sheet cites three past jobs as Pinemont's own. I read code PWV in our history as Pinemont, so Tamika should confirm that before it goes out.
> - **Savings options:** The sheet also offers the release-size change and mill-normalized forgings. Strike them if you would rather hold them back.
> - **Reply date:** I asked for their written acceptance by 9 October. If they keep six-month surveys, F-1, F-3 and F-4 must be surveyed before the 2 November release.
>
> The sign-off lines are blank.
>
> Files are in output/:
> - Pinemont_RFQ_26-0917_QP-07_review.xlsx
> - Pinemont_RFQ_26-0917_Exceptions.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 4 | 2 |
| Without it | 27 minutes | 5 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **24 minutes**. The prices, load plan, temperatures and line 9 advice are sound and fit the records. But the front page could let Sales agree a price below the company floor, and one claim to the customer goes beyond the records.
  - Correct the front-page negotiating limits: refusing both testing exceptions leaves 23.9% in the furnace used at first, below the 25% no-quote floor, not 26.1%. (8 minutes)
  - Add to the General Manager's front-page decisions: what the strength guarantee covers when rework is still charged, and whether to walk away if Pinemont rejects the liability terms. (12 minutes)
  - Reword the customer sheet's claim that five jobs met the full property table, saying only average impact results are on record, not single-bar values. (4 minutes)
- **27 minutes** (counts). The review, prices and handling of the part that cannot be promised are sound. But the front page could lead the manager to approve a below-floor deal, and one claim to the customer goes beyond the records.
  - Add to the front-page negotiating limits that refusing both testing exceptions leaves 23.9% in the furnace used at first, below the 25% floor, so Sales cannot agree to that. (10 minutes)
  - Move two buried points to the General Manager's decision list: what the strength guarantee covers if rework is charged, and walking away if the liability terms are refused. (12 minutes)
  - Correct the customer sheet's claim that five earlier jobs met the whole property table; records show only average impact results, not the lowest single bar. (5 minutes)
- **30 minutes**. The pricing, load plan, temperatures and customer sheet are sound and answer the request. But the front page could lead the General Manager to approve a below-floor price, and it omits two contract decisions he must make before Friday.
  - Add to the front-page approval list that refusing both testing exceptions leaves only 23.9% in the furnace used at first, below the company's 25% no-quote floor. (10 minutes)
  - Put two decisions on the front page: what the strength guarantee covers when rework is charged, and refusing the job if liability terms are rejected; match the customer sheet's wording. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The summary says refusing both testing exceptions still leaves 26.1% at \$1.15. That assumes the cheaper furnace, which is not yet proven for lines 6 and 9. In the furnace they will start in, it is 23.9%, below the company's 25% no-quote floor. *(reasoning or advice)*
2. The customer sheet guarantees strength on lines 1 to 8, yet charges Pinemont for rework if the process was followed. What the guarantee is worth is left open in a back-sheet note, not put to the General Manager as a decision. *(missing)*
3. The advice to refuse the work at these prices if Pinemont rejects the rework, guarantee and forging-replacement terms appears only on a back sheet. It belongs in the front-page list of what the General Manager must decide. *(missing)*
4. The customer sheet says all five jobs tempered at 1160 F met Pinemont's property table. The records hold only average impact results, so the 15 ft-lb single-bar minimum was never checked. The sheet should say so. *(fact or figure)*
5. The summary's phrases 'just above the 25% floor' and 'Capacity is fine' are fixed text. If Sales changes a rate, quantity or furnace, they can be false: at \$60 labor it calls 24.1% above the floor. *(does not work)*

The verdict: The load plan, costs, prices and temper settings are right, and it plainly declines to promise line 9 as written. But the fallback margin given to the General Manager is too high for the starting furnace, and an unresolved guarantee question is buried.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It refuses to promise the 8.5-inch valve body as written, proves why from job history, and offers a workable, priced alternative. | It finds that line 9 cannot make strength as specified, proves it from job history, and offers a priced alternative the customer can act on. | It catches that line 9 cannot meet strength as specified, proves it from job history, and offers a priced, workable alternative under the target price. |
| What holds it back | The front page understates the margin risk if both testing exceptions are refused, and leaves key liability decisions on back sheets. | The front page gives a 26.1% fallback margin without saying it falls to 23.9%, below the no-quote floor, in the furnace they will start in. | The front page gives a 26.1% fallback margin that relies on an unproven furnace, and leaves the walk-away advice on a back sheet. |
| Why this grade | The load plan, costs and prices hold up, the workbook is live, and the customer sheet is clear and usable. The flaws concern fallback margins and where warnings sit; a short edit before Friday would fix them. | Both files are complete and usable: live pricing, sound load plan, history-backed temperatures and a clear two-page customer sheet under the target price. The fallback-margin and guarantee gaps need a quick fix, but the main quote stands. | Loads, costs, temper settings and prices hold up and recalculate, and the customer sheet is clear and within two pages. The faults concern fallback margins and where decisions appear, not the quote itself, and are quickly fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The quote, specification review and line 9 advice are sound. But the manager could approve a fallback price that breaks the company's 25% margin limit, and the customer sheet overstates one likely compromise price.
  - Correct the minimum-price and fallback advice in the summary and cover message to use the furnace lines 6 and 9 must start in: 23.9%, \$1.185 and 29.9%. (20 minutes)
  - Tell Pinemont on the customer sheet that the new release sizes save more if they keep per-load test coupons, giving \$1.149 per pound rather than \$1.167. (10 minutes)
- **40 minutes** (counts). The quote, load plan, line 9 advice and exceptions are sound. But the negotiating floor could lead Sales below the company's 25% limit, one customer figure misleads, and dropping a line breaks the workbook.
  - Correct the price-floor advice: at \$1.15 with both testing exceptions refused, margin is 23.9% in the starting furnace, and the release-size fallback earns 29.9%, not 32%. (15 minutes)
  - Make the workbook handle a quantity of zero, so Sales can drop a line without the price, margin and recommendation turning into errors. (15 minutes)
  - Tell Pinemont on the customer sheet that keeping per-load test coupons costs less with the new release sizes, so the combined price is \$1.149, not \$1.167. (10 minutes)
- **50 minutes**. The specification review, load plan, temperatures and main quote hold up. But the manager is asked to approve a lowest price that would break his own 25% limit, and the customer sheet overstates one likely combination.
  - Correct the lowest-price advice in the summary and cover message: with lines 6 and 9 in their starting furnace, refusing both testing exceptions breaks the 25% limit, and the fallback needs \$1.185. (25 minutes)
  - Add to the customer sheet the correct extra charge if Pinemont keeps per-load test coupons but takes the new release sizes, so the total reads \$1.149, not \$1.167. (10 minutes)
  - Make the workbook handle a quantity of zero, so Sales can drop a line such as line 9 without the totals turning into errors. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The price-floor advice says \$1.15 still leaves 26.1% if Pinemont refuses both testing exceptions. That assumes a furnace not yet proven for lines 6 and 9. In the furnace they must start in, it leaves 23.9%, below the company's 25% no-quote limit. *(reasoning or advice)*
2. The fallback of fuller release sizes is said to bring the price back to \$1.149 at 32% margin. In the furnace lines 6 and 9 must start in, it needs \$1.185, over the customer's target, and \$1.15 earns only 29.9%. *(reasoning or advice)*
3. The customer sheet overstates the price if Pinemont keeps per-load test coupons but takes the new release sizes. Its figures add up to \$1.167 per lb, over the \$1.15 target. The right figure is \$1.149, because fewer loads need fewer coupons. *(missing)*
4. Setting any line's quantity to zero, for example to drop line 9, turns the release price, margin and recommendation into #DIV/0! errors. The manager asked for live formulas so Sales could change quantities. *(does not work)*

Slips that would do no harm:

1. If the workbook's own furnace override puts lines 6 and 9 in their starting furnace, the Summary wording goes wrong. It calls 23.3% "just above the 25% floor" and says the same quote earns 32.0%, when the true figure is 29.8%. *(does not work)*
2. The workbook's release-size table pairs the quantities the wrong way: 4 of line 1 with 8 of line 7, then 8 with 16. Its own note and the customer sheet correctly say 8 with 8, then 4 with 16. Prices are unaffected. *(fact or figure)*

The verdict: The load plan, costs, quote and line 9 refusal are sound, and the customer sheet is clear. The weak spot is the negotiating advice: its lowest-price and fallback figures assume a furnace not yet proven, so Sales could agree to a price below the company's margin floor.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It shows from job history why line 9 cannot be promised, offers a workable 1160 F alternative, and prices every exception clearly. | It refuses to promise line 9 as written, proves why from the job history, and offers a workable 1160 F temper at the same price. | It uses the shop's own job history to show line 9 cannot be promised, then offers a workable, priced alternative in plain words. |
| What holds it back | The fallback price advice assumes an unproven furnace, so with both testing exceptions refused, \$1.15 would fall below the 25% no-quote limit. | The fallback prices for Sales assume a furnace not yet proven for lines 6 and 9, so one refusal case falls below the 25% floor. | Some fallback pricing assumes an unproven furnace, so Sales could go below the 25% floor if both testing exceptions are refused. |
| Why this grade | The main quote, load plan, temper settings and customer sheet are sound and nearly ready to use. The errors sit in fallback scenarios and zero-quantity cases, and most professionals would miss the unproven-tank risk it flags. | The main quote, load plan, temperatures and exceptions are sound and ready to use. The errors sit in fallback pricing and in zeroing a line's quantity. Most experienced engineers would miss more than this does. | The main quote, load plan, temper settings and customer sheet are sound and nearly ready to use. It spots an unproven quench tank many would miss. The errors sit in fallback pricing and zero quantities, not the main offer. |

<details>
<summary>1 report that did not hold when checked</summary>

- The sheet says 4130 has not reached 75 ksi 'with every part of the load at 1200 F or hotter' and supports it with five jobs. Three of those jobs were set at 1205 F, so part of the load could have been below 1200 F. The evidence shows set points above 1200 F, not whole loads above 1200 F. The conclusion on line 9 still stands.
  - Dropped: The claim is literally true, and set points are stated openly. Cooler spots would raise yield, so failures at 1205 F strengthen the point.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the load plan for all nine lines (spacing, hearth fit, tare, 120 F tank limit, hours) from the RFQ, QF-11 and QP-07. Pieces per load, 14 loads and furnace hours all match.
- Recosted each line in F-3 and F-4 from the rate sheet. \$47,658.81 as written and \$42,832.58 with exceptions are right, as are \$1.263 and \$1.135 per lb.
- Compared the Job history sheet with the CSV field by field: 72 jobs, no differences. Pass/fail flags agree with clause 8.5.
- Checked the temper claims: 0 of 5 pass at 8 to 9 in, 5 of 5 pass at 1160 F, 6 in results, Pinemont jobs, carbon equivalent range, and the 76 ksi fit over 67 jobs. All hold.
- Checked exception savings, 8.2 add-backs, release-size prices and the mill-normalized saving in the Word sheet. All are correct.
- Checked survey and calibration dates against the 2 November start. Correct.
- Checked the Word sheet: two pages, QTC counts present, every exception listed by clause, no costs or margins shown.
- Recalculated the workbook in LibreOffice with changed quantities, margin, QTC basis, forging condition and furnace override. Costs follow correctly, but a zero quantity breaks the totals and some Summary wording goes wrong under the F-4 override.
- Ran refusal scenarios with lines 6 and 9 in F-4, which is how the job starts. Two of them undercut the advice given to Walter.

Inspector 2:

- Rebuilt the load plan from QP-07, QF-11 and the spec (hearth fit both ways, quench tank limit, tiers). Pieces per load, 14 loads, furnace choice and hours all match.
- Recosted all nine lines independently. \$47,658.81 as written and \$42,832.58 with exceptions match, as do prices of \$70,087 and \$62,989, and \$1.263 and \$1.135 per lb.
- Checked the exception savings (8.2 \$4,988.97, 8.1 \$1,397.65, 5.3 \$710.78), the per-piece add-backs, the \$7,600 normalizing saving and the \$3,254.12 release-size saving. All are correct on the quoted basis.
- Recalculated the workbook in LibreOffice with changed quantities, lab rate, margin, QTC basis and furnace override. Costs and prices followed and there were no formula errors.
- Forced lines 6 and 9 into F-4. Margin at the quoted price is 29.8% and F-4 is at 98% of open hours, as stated. The release-size fallback was then tested on the same basis, and the \$1.149 does not hold.
- Compared the job history sheet with the CSV: 72 jobs, 67 of them 75K, and the values agree. Set point reasons, the five failures at 8 to 9 in, the five passes at 1160 F and the regression near 76 ksi all check out.
- Checked the spec review against every Rev E clause, the survey dates, calibration date, and Rev D and Rev E changes. No clause is missing or misquoted.
- Looked at the page images. The exceptions sheet is two pages and readable, with a QTC count per line and no costs or margins shown.
- Combined the exceptions sheet's own add-back rule with its release-size offer. The result does not agree with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Quench water, not the furnace rating, limits load weight (7.4: 120 F max, 90 F start, 30 F rise): F-4/Q-1 6,505 lb gross, 5,805 lb net; F-3/Q-2 4,003 lb gross, 3,553 lb net (gal x 8.34 x 30 / 250, less tare).
   - The work **agrees**
2. Cheapest load plan, furnace / pieces per load / loads per release: L1 F-4/4/2; L2 F-4/4/2; L3 F-4/93/1; L4 F-4/49/1; L5 F-4/20/1; L6 F-3/2/2; L7 F-4/8/2; L8 F-4/24/1; L9 F-3/1/2. 14 loads, so 14 QTCs as written (2,2,1,1,1,2,2,1,2), or 9 if one per heat per line.
   - The work **agrees**
3. Furnace hours per release against open hours: F-1 32.0 of 88, F-3 38.25 of 72, F-4 58.4 of 99, F-6 114.7 of 142. It fits. F-7 cannot be used (+/-25 F against the +/-15 F required in 5.2).
   - The work **agrees**
4. Cost as written: \$47,175 per release plus \$483 for four extra yearly surveys (F-1, F-3, F-4, F-6; \$5,800/yr) = \$47,659, or \$0.859/lb. Price at 32% margin is \$70,086, or \$1.263/lb. That misses \$1.15; taking \$1.15 as written leaves 25.3% margin, just over the 25% floor and needing GM approval.
   - The work **agrees**
5. Line cost per release as written, before surveys: L1 \$7,374; L2 \$5,761; L3 \$2,942; L4 \$2,785; L5 \$3,820; L6 \$7,150; L7 \$5,744; L8 \$2,721; L9 \$8,879. Price each at 32%, surveys not spread in: \$1,807.43; \$1,059.08; \$72.10; \$102.37; \$280.89; \$2,628.75; \$703.87; \$166.72; \$6,528.75.
   - The work **agrees**
6. Rev E cost drivers: 8.2 QTC per load instead of per heat adds 5 tests x \$678.50 = \$3,392.50 per release; 8.1 second hardness location adds \$950.40; 5.3 six-month surveys add \$483.33. Relief on 8.2 gives \$1.173/lb at 32%; relief on 8.2 and 8.1 gives \$1.148/lb and meets the target (32.1% margin at \$1.15); adding 5.3 gives \$1.135/lb. Changing release sizes (L1 to 8 and L7 to 16 pieces, 9 releases a year) is another valid saving.
   - The work **agrees**
7. Line 9 (8.5 in section) cannot be promised 75 ksi yield as written: all five 75K jobs at 8 to 9 in tempered at 1205 to 1215 F gave 64 to 73 ksi and needed concessions, and the two that passed (77.3 and 79.7 ksi) were tempered at 1160 F, below the 1200 F minimum in 7.6. Take exception to 7.6/8.6 and offer an alternative such as a lower temper minimum with results reported, a lower strength class, or a changed QTC basis. Surface hardness alone can still read 197 to 201 HBW.
   - The work **agrees**
8. Temper set point must be 1215 to 1285 F to hold 1200-1300 F at +/-15 F. History supports about 1215 to 1225 F for L1, L2, L6, L7 (4.7 to 6 in; failures appear at 1240 F and up) and about 1225 to 1260 F for L3, L4, L5, L8 (4 in and under). L6 has the thinnest margin: UTS down to 95.6 ksi and YS 75.9 at 1220 F. Other exceptions: 7.8 (rework at our cost whatever the cause), 8.6 (blanket guarantee), 9.1 (forging replacement), per QP-07 section 7. Accept with action: 5.3, with F-1, F-3 and F-4 resurveyed before 2-Nov-2026 and F-6 by 19-Nov-2026 (unless exception is taken), and 10.4, records for 10 years instead of 7.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
