# Build Friday's mix sheets from the orders

[All jobs](../../../README.md) › [Production](../../README.md) › [Bakers](../README.md) › everyday assignment for O\*NET task 11922

> **O\*NET task:** Adapt the quantity of ingredients to match the amount of items to be baked.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Scale a small wholesale bakery's bread, cornbread and cookie formulas to one Friday's orders and lay them out as printable mix sheets for the night crew. |
|:---|:---|
| Employer (invented) | Ironville Bread & Roll Co., Toledo, OH |
| To hand over | Excel workbook of print-ready mix sheets |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 7) |
| Left for a person after the AI | **10 minutes**, so 97.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Wednesday 2/18
>
> Heather,
>
> Tonight is my last night on mixing, I go to days tomorrow. The mix sheets are yours from here, starting with this Friday, February 20. I always did mine on a legal pad and nobody could read them but me, so please do them properly.
>
> What I need is one Excel workbook with the mix sheets for Friday's bake, set up to print.
>
> - A page for each dough or batter, for Selam at the mixer tomorrow night. How many batches, what goes in the bowl for one batch, and the mix times and dough temperature off the card. Under that, what gets cut from it: pieces, and how many presses, pans or loaves, with the cut weight.
> - A page for Latoya with the rye sour and the poolish. She mixes both at 1 tomorrow afternoon, so that is when I need this by.
> - A front page with the count for each item, ordered and to bake, so anybody can see where the numbers came from.
>
> Keep the weights working off the counts. Pamela takes late changes until 6 and Selam may have to change a number and print again.
>
> The sheets get read from a few feet away with flour on them, so make the type big.
>
> In the folder:
>
> - standing_orders_friday.xlsx, the regular Friday orders
> - fri_0220_changes.eml, Pamela's changes for this Friday and the first fish fry orders
> - formula_book.docx, all the cards. They were written by different people over the years, so some are in pounds, one is in grams and a couple are in percent
> - shop_sheet.pdf, cut weights, extras, mixer limits and how we round
>
> Paczki are done for the year, so skip that card. Everything else in the book is on for Friday.
>
> Thanks,  
> Clyde

Files that came with it ([all of them as text](inputs-as-text.md)):

- [formula\_book.docx](inputs/formula_book.docx) · Word document, 39 KB
- [fri\_0220\_changes.eml](inputs/fri_0220_changes.eml) · email, 1 KB
- [shop\_sheet.pdf](inputs/shop_sheet.pdf) · PDF, 4 KB
- [standing\_orders\_friday.xlsx](inputs/standing_orders_friday.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Mix Sheets Fri 2-20.xlsx](output/Mix%20Sheets%20Fri%202-20.xlsx) · Excel workbook, 44 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Clyde,
>
> The mix sheets for Friday 2/20 are done in one workbook. Print pages 1 to 9: the count, Latoya's page and the dough pages. The pages after that are backup: orders by customer, the shop sheet math and the cards.
>
> | Dough | Batches | One batch | Cut from it |
> |---|---|---|---|
> | Soft bun | 4 | 59 lb 15 oz | 22 presses fish buns, 9 presses sliders, 12 pans hoagies |
> | Potato roll | 4 | 59 lb 0 oz | 53 presses rolls, 30 loaves |
> | Plain rye (mixed first) | 1 | 29 lb 13 oz | 13 loaves |
> | Seeded rye | 2 | 39 lb 0 oz | 34 loaves |
> | Focaccia | 1 | 55 lb 1 oz | 9 full sheets |
> | Cornbread | 2 | 40 lb 6 oz | 10 full sheets |
> | Oatmeal raisin cookie | 2 | 35 lb 4 oz | 31 pans |
>
> **For Latoya at 1:** 44 lb 9 oz of rye sour and 19 lb 9 oz of poolish. The sour takes 4 lb 1 oz of seed out of the last 5 lb kept back, so please make sure that 5 lb is there.
>
> **Late changes:** Selam types a plus or minus on the Count page, in the units sold, and prints again. There is one yellow column for before 1 pm and one for after. The after column doesn't move Latoya's page, because hers is already mixed by then.
>
> **Please tell Pamela:** she takes changes until 6, but the sour and poolish are mixed at 1.
> - **Rye:** there is no spare sour for added loaves. One more loaf cuts into the 5 lb you keep back, and about six more uses all of it.
> - **Focaccia:** one more half sheet after 1 is more than the poolish will cover. Even before 1, it turns the focaccia into two batches.
> - If either one comes up short, the Count page and that dough's page print STOP and say by how much. Cutting an order is fine.
>
> **How I read a few things:**
> - Plain and seeded rye each have their own page, since the batches are different sizes.
> - Fresh yeast on the potato and rye cards is already changed to instant, with the extra water added in. Nobody should convert it again.
> - Eggs are written as liquid whole egg, by weight.
> - The cornbread and cookie cards give no dough temperature, so those pages don't show one.
>
> I worked the weights a second way and they matched, and I tried nine late changes. I checked the printing in LibreOffice, not Excel, so look at one print before 1 tomorrow. The formula cells on the print pages are locked against slips, with no password.
>
> The workbook is `output/Mix Sheets Fri 2-20.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The counts, batch sizes and weights match the orders, recipe cards and shop rules. Pages print large, one per dough. Trial late changes updated the weights correctly and gave a warning when the starter doughs ran short.
- **Nothing** (counts). The counts, batches and weights I reworked match the orders, recipe cards and shop rules. Late changes update the sheets and warn if the sour or poolish runs short. The mixing pages print large, one per dough.
- **Nothing**. Counts, batch sizes and ingredient weights match the orders and shop rules when reworked. Pages print large and clear, and a trial late change updated the weights and warned when the sour and poolish fell short.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The counts, batch sizes and ingredient weights all match the orders, recipe cards and shop rules. The large-type pages recalculate correctly when a late change is entered, and warn if the rye sour or poolish runs short. Nothing wrong was found.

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
| What it does best | Every weight follows the counts, and late changes trigger a stop warning when the sour or poolish already mixed won't cover them. | Every count, yeast and egg conversion and batch weight is right, and late changes flow through, with a warning if the 1 pm sour runs short. | Every count, batch and weight is right, and late changes flow through, with a warning if the 1 pm sour or poolish runs short. |
| What holds it back | The front page's notes are small and its changes note is fixed text, and small print on the dough pages is hard to read from a distance. | The front page and back-up sheets use fairly small type, and a late half-sheet focaccia change can make one cell show ### instead of a number. | The front count page and small notes print in fairly small type, and the sheets don't split the cutting by batch. |
| Why this grade | Counts, yeast and egg conversions, batch sizes and rounding all check out. Pages are large, one per dough, and recalculate correctly when a number changes. Few working bakers would build something this dependable. | The mixer could work straight from these big, clear one-page sheets. The figures I checked hold, house rounding rules are followed, and late changes update the weights while protecting the sour already mixed. Most bakers would hand in something less reliable. | The mixer could work straight from these big, one-page sheets. The figures follow every shop rule, a test change updated the weights correctly, and it flags problems most bakers' spreadsheets would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Counts, batches and weights are right, and the pages print large and clear. The one false warning appears only after a particular late rye swap, plainly contradicts itself, and leaves every weight correct.
- **Nothing** (the middle answer). Counts, batches and weights match the orders, cards and shop sheet, and the pages print large and clear. The one false warning appears only after a late rye swap, contradicts itself, and leaves every weight correct.
- **Nothing**. Counts, batches and weights agree with the orders, recipe cards and shop rules, and the pages print large and clear. The one false warning needs a rare late swap, plainly contradicts itself, and leaves the weights right.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Loosen the too-tight sour allowance to about half an ounce in the Shop Sheet check and both rye pages' keep-back notes, then retest a swap and an added loaf.
- **10 minutes** (counts). Loosen the sour check to ignore shortfalls under half an ounce, in the warning formula and both rye pages' keep-back lines, then retest a swap and an added loaf.
- **10 minutes**. Loosen the rye sour check in its one Shop Sheet cell to ignore shortfalls under half an ounce, then test that a one-loaf swap passes and an added loaf still stops.

### Confirmed mistakes

Mistakes that matter:

1. Switching one loaf from seeded to plain rye after 1 pm prints a false STOP on the Count and both rye pages: "only 5 lb 0 oz left to keep back, not 5 lb." The shortfall is under a tenth of an ounce, so it should read OK. *(does not work)*

The verdict: The counts, batches and ingredient weights for Friday are all correct, on clear, large-type pages that update when orders change. One fault: a late swap between seeded and plain rye can print a false STOP warning about the rye sour.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Friday's counts, batches and weights are all correct, on big one-page sheets that recalculate when a late order is typed in. | Every count, batch and weight for Friday is right, on big, plain one-page sheets that recalculate when a late order is typed in. | Every Friday count, batch size and ingredient weight is right, on big one-page sheets that recalculate when a late order is typed in. |
| What holds it back | Swapping one seeded rye for plain after 1 pm prints a false STOP that says 5 lb is not 5 lb. | Switching one loaf from seeded to plain rye after 1 pm prints a false STOP over a trivial shortfall, which could confuse Selam. | Swapping a seeded loaf for plain after 1 pm prints a false STOP over less than a tenth of an ounce of sour. |
| Why this grade | Every weight I checked for Friday was right, and the pages are easy to read at the mixer. It also handles orders that arrive after the sour is mixed. The one false warning is confusing but changes no weights. | Friday's numbers are correct and the pages can go straight to the mixer. It also handles late orders after the 1 pm mix, which most would miss. The one false warning is a nuisance in an uncommon case. | The weights, batches and counts I checked are correct, yeast and egg conversions included. Pages are large and easy to read. It handles changes after the 1 pm mix, which most would miss. The one false warning is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked the orders myself from the standing list and Pamela's email: 64 / 13 / 29 / 153 / 29 / 33 / 12 / 18 / 10 / 59. All match the Count page.
- Worked culls, extra loaves and rounding up: 22, 9 and 53 presses, 12 and 31 pans, 30, 34 and 13 loaves, 9 and 10 sheets. All match.
- Worked dough totals, batch counts and batch weights against the mixer limits for all seven doughs. All match.
- Checked ingredient weights against the cards, including fresh-to-instant yeast, eggs at 1 3/4 oz, grams to ounces and the rounding rules. No errors found.
- Worked back the rye sour (44 lb 9 oz, seed 4 lb 1 oz) and the poolish (19 lb 9 oz, yeast 7 g). Both match.
- Compared mix times, dough temperatures, floor times and cut weights on each page with the cards and shop sheet. All match.
- Looked at print pages 1 to 9. Each sheet fits one page, is readable, and nothing is clipped.
- Recalculated 17 late-change cases in LibreOffice. Weights, batches and the 1 pm freeze on Latoya's page all work. The sour check gives a false STOP when a loaf is switched from seeded to plain after 1 pm.
- Checked the message's claims on late rye and focaccia (one more loaf, about six more, one more half sheet). They hold.

Inspector 2:

- Recomputed standing orders, Pamela's changes and fish fry orders from the input files: all 10 item totals match (64, 13, 29, 153, 29, 33, 12, 18, 10, 59)
- Recomputed the 3% culls, extra loaves and full press/pan/sheet rounding: all pieces and presses, pans, loaves and sheets match
- Recomputed dough totals with the 2%/1% allowance, batch counts against the mixer limits, and batch sizes: all 7 doughs match
- Recomputed every ingredient weight for one batch with code, including fresh-to-instant yeast with extra water, eggs at 1 3/4 oz, and grams to ounces: all match after the shop rounding rule
- Recomputed the rye sour (44 lb 9 oz, seed 4 lb 1 oz) and poolish (19 lb 9 oz, 7 g yeast): match
- Compared mix times, dough temperatures, floor times and cut weights with the cards and shop sheet: match; cornbread and cookie cards do give no dough temperature
- Traced the formulas on the Orders, Shop Sheet and Cards tabs: weights work off the counts, with no pasted-over figures found
- Ran 11 late changes in LibreOffice (before and after 1 pm, adds and cuts, item to zero, batch under 20 lb, seed over 5 lb) and one added order line: weights, batches and STOP warnings came out right
- Checked the message's claims on one more rye loaf, about six more, and one more focaccia half sheet before and after 1 pm: all true
- Checked cell protection: yellow cells are open, formula cells on the print pages are locked
- Viewed the print pages and printed the base file and changed copies to PDF: 15 pages, pages 1 to 9 are the working sheets, large type, nothing cut off, STOP bars readable

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Every count, batch, press and weigh-out recomputes correctly from the orders, cards and shop sheet; the nine printed mix pages are large-typed and complete, and typing a late change updates the dough and flags any shortage.
- **Muse Ember (Meta): nothing**. All counts, conversions, batch sizes, sour/poolish and live late-change formulas check out, and the nine print pages are large and clear. Any remaining quirks would not change what Selam or Latoya do.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Ordered for 2/20 (standing list, less Swan Creek Tap, plus Pamela's changes and two fish fries): fish buns 64 bags = 768; sliders 13 bags = 312; hoagies 29 bags = 174; dinner rolls 153 dz = 1,836; potato loaves 29; seeded rye 33; plain rye 12; focaccia 18 half sheets; cornbread 10 full sheets; cookies 59 dz = 708.
   - The work **agrees**
2. To bake (3% extra then up to a full press or pan; one extra per kind of loaf): fish buns 792 (22 presses); sliders 324 (9 presses); hoagies 180 (12 pans); dinner rolls 1,908 (53 presses); potato loaves 30; seeded rye 34; plain rye 13; focaccia 9 full sheets; cornbread 10 sheets; cookies 744 (31 pans).
   - The work **agrees**
3. Soft bun: 239.8 lb with 2% loss, limit 75 lb, so 4 batches of 59.96 lb. Per batch: bread flour 32 lb 8 oz, water 17 lb 9 oz, sugar 3 lb 4 oz, oil 2 lb 10 oz, egg 1 lb 10 oz, dry milk 1 lb 4.8 oz, salt 10.4 oz, instant yeast 7.8 oz.
   - The work **agrees**
4. Potato roll: 236.0 lb, limit 70 lb, so 4 batches of 59.0 lb. Per batch: flour 28 lb 1 oz, flakes 1 lb 12.0 oz, water 19 lb 2 oz (13 lb plus 10 oz from the fresh yeast swap, scaled), liquid egg 2 lb 7 oz, butter 2 lb 13 oz, sugar 2 lb 13 oz, dry milk 1 lb 0.8 oz, salt 9.1 oz, instant yeast 7.0 oz (one third of fresh).
   - The work **agrees**
5. Deli rye: plain 1 batch of 29.8 lb mixed first (clear flour 12 lb, sour 11 lb, water 6 lb 7 oz, salt 5.5 oz, instant yeast 1.5 oz, no caraway). Seeded 78.0 lb, limit 60 lb, so 2 batches of 39.0 lb (clear flour 15 lb 9 oz, sour 14 lb 4 oz, water 8 lb 6 oz, salt 7.1 oz, instant yeast 1.9 oz, caraway 3.9 oz each).
   - The work **agrees**
6. Focaccia: 1 batch of 55.1 lb for 9 sheets: poolish 19 lb 1 oz, flour 20 lb 15 oz, water 12 lb 12 oz, olive oil 1 lb 8.4 oz, salt 10.7 oz, instant yeast 1.5 oz. Topping by pan count (9): olive oil 2 lb 3 oz, coarse salt 4.8 oz, rosemary 1.9 oz.
   - The work **agrees**
7. Cornbread: 80.8 lb with 1% loss, limit 50 lb, so 2 batches of 40.4 lb (2.5 times the card, 5 sheets each): cornmeal 7 lb 8 oz, AP flour 7 lb 8 oz, sugar 3 lb 12 oz, baking powder 12.5 oz, salt 3.8 oz, liquid egg 4 lb 6 oz, milk 12 lb 8 oz, butter 3 lb 12 oz. Cookies: 70.4 lb, limit 60 lb, so 2 batches of 35.2 lb, about 2.68 times the card: butter 5 lb 6 oz, brown sugar 5 lb 6 oz, granulated 2 lb 11 oz, egg 2 lb 10 oz, vanilla 2.7 oz, AP flour 6 lb 11 oz, soda 2.0 oz, cinnamon 1.3 oz, salt 1.3 oz, oats 8 lb 1 oz, raisins 4 lb.
   - The work **agrees**
8. Thursday 1 pm page: rye sour 44.5 lb (39.5 lb for all three rye batches plus 5 lb kept back): seed 4 lb 1 oz, medium rye 20 lb 4 oz, water 20 lb 4 oz. Poolish 19.6 lb (19.06 lb plus 0.5 lb): bread flour 9 lb 12 oz, water 9 lb 12 oz, instant yeast 7 g.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
