# Estimate food for a week's cafeteria menu

[All jobs](../../../README.md) › [Food service](../../README.md) › [Chefs and Head Cooks](../README.md) › everyday assignment for O\*NET task 11136

> **O\*NET task:** Estimate amounts and costs of required supplies, such as food and ingredients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast portions for a plant cafeteria's five-day hot-line menu, then work out every ingredient needed, the full cases, and the cost against a per-meal allowance. |
|:---|:---|
| Employer (invented) | Brandvold Implement Company, Nordheim, IA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Helen Johnston <hjohnston@brandvoldimplement.com>  
> **To:** Otis Jensen <ojensen@brandvoldimplement.com>  
> **Date:** Wednesday, August 12, 2026, 10:52 a.m.  
> **Subject:** Food estimate, week of Aug 24
>
> Otis,
>
> Between meetings so this is quick. I need the food estimate for the hot line for the week of August 24. Menu Week 3, all three shifts, Monday to Friday. Excel workbook please, to me by noon Friday.
>
> What I need in it:
>
> - how many portions of each item we're prepping each day
> - every ingredient for the week: how much we need as purchased, how many full cases that is, and what it costs
> - food cost by day, the week's total, and cost per meal against our \$2.65 allowance. If we're over, tell me what's driving it. Don't change the menu, I just need to know.
>
> Arjun in accounting will use the cost and Dwight will use the ingredient list to clear shelf and cooler space, so make it something each of them can print and read without calling you.
>
> Cheryl's headcount is attached. On top of that, Raymond has 85 dealers here Thursday. They eat on our line at 1st shift lunch, same food as everybody, and all 85 will eat, so count every one.
>
> Use the new prices that started Monday, and the usual estimating sheet. Bonnie's counts from the last three times we ran this week are in there too. Leave out the grill and grab-and-go. And don't net out what's in the storeroom, Dwight does that himself when he orders.
>
> Walking into the next one now. Thanks
>
> Helen
>
> Attached: menu, recipe cards, served counts, headcount, estimating sheet, order guide, local vendor prices

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CVFS\_order\_guide\_eff\_081026.csv](inputs/CVFS_order_guide_eff_081026.csv) · CSV table, 12 KB
- [headcount\_week\_of\_aug24.eml](inputs/headcount_week_of_aug24.eml) · email, 1 KB
- [kitchen\_estimating\_sheet.docx](inputs/kitchen_estimating_sheet.docx) · Word document, 37 KB
- [local\_vendor\_prices\_aug2026.xlsx](inputs/local_vendor_prices_aug2026.xlsx) · Excel workbook, 6 KB
- [menu\_week3\_aug24-28.docx](inputs/menu_week3_aug24-28.docx) · Word document, 37 KB
- [recipe\_cards\_week3.pdf](inputs/recipe_cards_week3.pdf) · PDF, 23 KB
- [week3\_served\_counts.xlsx](inputs/week3_served_counts.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Week3\_Food\_Estimate\_Aug24-28.xlsx](output/Week3_Food_Estimate_Aug24-28.xlsx) · Excel workbook, 92 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Helen,
>
> The food estimate for the week of August 24 is done. The week comes to **\$8,817 for 3,169 meals, or \$2.78 a meal**. That is \$0.13 over the \$2.65 allowance, about \$419 for the week.
>
> | Day | Meals | Food cost | Per meal |
> |---|---|---|---|
> | Mon | 655 | \$1,411.80 | \$2.16 |
> | Tue | 713 | \$2,087.63 | \$2.93 |
> | Wed | 668 | \$2,195.58 | \$3.29 |
> | Thu (with 85 dealers) | 744 | \$1,987.54 | \$2.67 |
> | Fri | 389 | \$1,134.18 | \$2.92 |
>
> **What's driving it**
> - **Four entrées:** Taco Bar, Beef and Noodles, Loose-Meat and the Pork Tenderloin average \$2.00 a portion. The other six average \$1.15.
> - **Wednesday:** it runs \$425 over by itself. Beef and Noodles falls on the same day as the pollock and corn on the cob.
> - **The prep cushion:** the usual 5% plus rounding up adds \$521, or \$0.16 a meal. Without it the week would be \$2.62.
> - **Not the dealers:** they add to the total but pull the average down slightly.
> - **New prices:** I can't say how much is the August 10 change, because I had no old prices to compare.
>
> **Who prints what**
> - **Dwight:** the Ingredients tab, sorted by cooler, freezer and dry storage, with full cases. Nothing in the storeroom is subtracted.
> - **Arjun:** the Cost tab. It costs only what the menu uses, so it won't match invoices. Buying every full case would be \$10,287.
> - **Kitchen:** the Prep Counts tab.
>
> **Judgment calls**
> - **Tacos:** 2nd shift ran out on June 30, so I left out that shift's taco and enchilada counts.
> - **Corn on the cob:** this rests on one run, July 29, because the earlier two served frozen. It is the least certain count.
> - **Fridays:** these rest on two runs, since the plant was closed July 3.
> - **Ziti:** our usual one is discontinued, so I priced the vendor's substitute.
>
> With the dealers, Thursday 1st shift lunch should run about 441 meals. The most on any shift in the last three runs was 373.
>
> The workbook is `output/Week3_Food_Estimate_Aug24-28.xlsx`. The remaining assumptions are on its Notes tab.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The portions, amounts to buy, cases and costs follow the kitchen's own rules and the new prices. It explains the overage and prints cleanly. A few typed-in sentences would only go stale if someone changed the settings.
- **Nothing** (counts). Portions, ingredients, full cases and costs follow the kitchen's own rules and the new prices. The overage is clearly explained. A few typed-in sentences would go stale only if settings were changed; everything is correct as delivered.
- **Nothing**. Portions, ingredient amounts, full cases and costs follow the kitchen's own rules and current prices. The overage is explained and the sheets print cleanly. The only fault, some typed-in wording, matters only if settings change later.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Notes tab says changing a yellow setting updates the whole workbook. The figures do update, but several sentences have the 85 dealers or the \$0.26 staples rate typed in and would go stale. As delivered, every sentence is correct. *(wording)*

The verdict: A dependable estimate: portions, ingredients, full cases and costs all check out, and it explains clearly why the week runs \$0.13 a meal over the allowance. The only flaw is that a few typed-in sentences would not update if the settings were changed.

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
| What it does best | It gets the forecast, trim yields, case counts and costs right, then explains plainly on one page why the week runs over the allowance. | It gives a correct cost per meal, explains the overage with figures, and handles the taco run-out, discontinued ziti and dealers properly. | It gets the cost right, catching the taco sell-out, the closed Friday, frozen versus cob corn and the discontinued ziti, and explains the overage plainly. |
| What holds it back | A few sentences have the dealer count and staples rate typed in, so they would go stale if someone changed the settings. | A few sentences have the dealer count and staples rate typed in, so they would go stale if those settings changed. | A few sentences have the dealer count and staples rate typed in, so they would go stale if someone changed those settings. |
| Why this grade | Every figure requested is there and no mistake that matters was found. It handled the taco run-out, the closed Friday and the discontinued ziti, and accounting and the storeroom each get a printable page they can use unaided. | Everything Helen asked for is there and the numbers hold up. Accounting and the storeroom each get a clear printable page. It catches traps in the past counts and price list that many working chefs would miss. | Every figure asked for is there and correct, the traps in the records were handled properly, and accounting and the storeroom each get a clear page to print. Most working chefs would miss at least one of those. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Portions, ingredient amounts, full cases and costs agree with the recipes, headcount, prices and kitchen rules. The overage is explained and each page prints cleanly. The two small wording gaps in the notes change no number or order.
- **Nothing** (counts). Portions, ingredient amounts, cases and costs follow the kitchen's own rules and the new prices, and the overage is explained. The two known faults are side notes that change no number anyone will cook, order or book from.
- **Nothing**. Portions, ingredient amounts, full cases, prices and cost per meal agree with the recipes, headcount and price lists. The overage is explained and the pages print cleanly. The two wording slips in the notes change no number anyone would use.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Notes page says changing a yellow setting updates the whole workbook. The figures do update, but several printed sentences have the 85 dealers, 5% cushion and \$0.26 staples typed in, so they would go stale after a change. *(does not work)*
2. The Notes page names only two items, Beef and Noodles and Baked Beans, as just tipping over into the next ten portions. Tuesday's Spanish Rice has exactly the same numbers as Beef and Noodles and is left out. The prep counts are right. *(fact or figure)*

The verdict: The portions, ingredient amounts, full cases and costs are right, and it explains clearly why the week runs \$0.13 a meal over. The only faults are small: some sentences would not update if settings change, and one note is incomplete.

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
| What it does best | It gets portions, cases and costs right while catching the taco run-out, the frozen corn weeks, the closed Friday and the discontinued ziti. | It catches the traps in the old counts, such as the taco sell-out and frozen corn, and carries correct quantities through to cases and cost. | Every count, case and cost traces back to the kitchen's own rules, with the sold-out tacos, one-time corn and dealers handled correctly. |
| What holds it back | A few printed sentences have the dealer count, cushion and staples rate typed in, so they would go stale if the settings changed. | Some printed sentences have the dealer count, cushion and staples typed in, so they would go stale if a setting changed. | Some printed sentences have settings typed in, so they would go stale if someone changed the dealer count, cushion or staples figure. |
| Why this grade | Everything asked for is there and correct, with separate printable pages for accounting and the storeroom. It explains clearly why the week runs over and avoids traps in the old counts that many working chefs would miss. | Every number asked for is there and holds up. It explains clearly why the week runs over the allowance, and accounting and the storeroom each get a page they can print. The only slips are small wording points. | It answers everything Helen asked with correct figures, explains clearly why the week runs over, and gives accounting and the storeroom their own printable pages. Most working chefs would miss a data trap or explain less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the meal forecast from headcount and served counts, by shift, with 85 dealers added whole on Thursday: 655, 713, 668, 744 and 389, total 3,169. All match.
- Rebuilt all 44 prep counts (pooled shares, plus 5%, rounded up to the next 10), leaving out the June 30 2nd shift taco stock-out and the frozen corn runs: all match.
- Re-entered every recipe card, yield and price independently: week \$8,816.73, \$2.782 a meal. Each day's cost matches to the cent.
- Compared purchased quantities, full-case round-ups and item numbers with the order guide and vendor list, including the ziti substitute: all match. Full-case value of \$10,286.77 is confirmed.
- Checked the driver claims: \$2.00 against \$1.15 entrées, Wednesday \$425 over, cushion \$521, and \$2.62 without the cushion. All hold.
- Re-ran the week without the dealers: \$2.790 a meal against \$2.782 with them, so the claim that they pull the average down slightly is right.
- Checked the notes: tacos 10 short if the stock-out is left in, hard-cooked eggs about \$13 more, 441 against 373 peak meals, milk crates 11/10/3. All are right.
- Checked the Menu days column against daily use for every ingredient: no mismatches.
- Rendered the workbook to PDF and viewed the Summary, Prep Counts, Ingredients, Daily Use, Cost, Notes and Meals Forecast pages: readable, nothing cut off, header rows repeat.
- Changed the yellow settings (dealers to 40, cushion to 3%) and recalculated: the numbers follow, but some sentences do not.

Inspector 2:

- Recomputed tickets by shift and day from the served counts and headcount, with the 85 dealers added whole: 655 / 713 / 668 / 744 / 389 = 3,169. Matches.
- Recomputed all 43 prep counts (shift shares, +5%, up to the next 10; 2nd-shift taco and enchilada left out for June 30; corn on the cob from July 29 only). All match.
- Rebuilt every recipe card line with yields, pack sizes and vendor prices. All ingredient quantities, full cases (218) and costs match, \$7,992.79 in total.
- Recomputed daily and weekly cost with \$0.26 staples: \$8,816.73, \$2.78 a meal, \$418.88 over. Matches the workbook and the message.
- Checked the driver claims: \$2.00 against \$1.15 an entrée, Wednesday \$425 over, cushion \$521, \$2.62 without the cushion. All correct.
- Reran the week without dealers: \$2.790 a meal against \$2.782 with them, so the claim that they pull the average down slightly is true.
- Checked side notes: milk crates 11/10/3, peeled eggs about \$13 more, tacos 10 short if June 30 is kept, full-case value \$10,286.77. All correct.
- Checked item numbers and prices against the order guide and local vendor list, including the ziti substitute 5201218. All correct.
- Changed the yellow settings cells and recalculated: the figures follow, but some typed wording does not.
- Looked at the 14 page images supplied: readable, nothing cut off, headers repeat.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Forecast tickets (meals): Mon 655, Tue 713, Wed 668, Thu 744, Fri 389 or 390, week about 3,169. Tickets ÷ on site by shift and weekday over the last three Week 3 runs (two for Friday, closed July 3), times the HR headcount, plus all 85 dealers added to Thursday 1st shift as tickets. No 3rd shift Friday.
   - The work **agrees**
2. Prep counts (item share of tickets by shift, +5%, rounded up to the next 10; a 10-portion difference from averaging method is fine). Mon: Roast Pork Loin with Pan Gravy 330; Baked Ziti 260; Mashed Potatoes 420; Buttered Green Beans 310; Tomato Basil Soup 120; Apple Crisp 270; Salad Bar 140; Dinner Roll 270; Milk, 1/2 pt 250 | Tue: Taco Bar, Seasoned Beef 470; Chicken Enchilada Casserole 210; Spanish Rice 420; Seasoned Black Beans 280; Texas Sheet Cake 350; Salad Bar 150; Dinner Roll 300; Milk, 1/2 pt 270 | Wed: Beef and Noodles 420; Lemon Pepper Baked Pollock 170; Mashed Potatoes 480; Sweet Corn on the Cob 500; Vegetable Beef Soup 110; Peach Cobbler 280; Salad Bar 140; Dinner Roll 270; Milk, 1/2 pt 250 | Thu: Loose-Meat Sandwich 400; BBQ Chicken Leg Quarter 290; Potato Salad 360; Baked Beans with Bacon 410; Fudge Brownie 380; Salad Bar 160; Dinner Roll 300; Milk, 1/2 pt 270 | Fri: Breaded Pork Tenderloin Sandwich 270; Vegetable Lasagna 90; Oven Potato Wedges 280; Steamed Broccoli 150; Chicken Noodle Soup 70; Fresh Fruit Cup 140; Salad Bar 90; Dinner Roll 160; Milk, 1/2 pt 150
   - The work **agrees**
3. Sweet corn on the cob on Wednesday is forecast from the July 29 run only (about 70% of tickets), giving about 500 ears = 9 bags of 5 dozen. The June 3 and July 1 counts are frozen corn (about 45%) and would come out far too low.
   - The work **agrees**
4. June 30 2nd shift ran out of taco meat, so that night's taco count understates demand and the enchilada count overstates it. Setting it aside gives taco bar 470 and enchilada casserole 210. Leaving it in moves the week's cost by only about \$9.
   - The work **agrees**
5. Main ingredients for the week, as purchased, full cases from the week's total, cost at quantity used: BEEF GROUND BULK 80/20 FRSH 251.6 lb = 7 cases, \$1,205.16; BEEF CHUCK ROLL CH NECK OFF 126.4 lb = 2 cases, \$781.15; PORK LOIN BNLS CC STRAP ON 118.8 lb = 3 cases, \$292.25; CHIX THIGH BNLS SKLS JMBO FRSH 55.6 lb = 2 cases, \$132.30; CHIX LEG QTR 12 OZ AVG FRSH 217.5 lb = 6 cases, \$226.20; PORK TENDERLOIN BRD 5 OZ RAW 270.0 ea = 9 cases, \$353.53; POLLOCK FIL 5 OZ SKLS IQF 170.0 ea = 6 cases, \$248.36; Sweet corn, bicolor, picked that morning 500.0 ea = 9 cases, \$225.00; POTATO RUSSET 70 CT IDAHO 345.2 lb = 7 cases, \$162.27; ONION YELLOW JMBO 133.6 lb = 3 cases, \$64.15; BUTTER SOLID USDA AA SLTD 93.7 lb = 3 cases, \$266.97; EGG SHELL LRG GR A LOOSE 592.8 ea = 4 cases, \$115.60; TOMATO CRUSHED #10 18.8 can = 4 cases, \$105.28; Milk, 1/2 pt, 2% or chocolate (same price) 1,190.0 ea = 24 cases, \$392.70; Dinner roll, white, baked 1,300.0 ea = 10 cases, \$312.00; Hamburger bun, 4 1/2 in, sliced 670.0 ea = 6 cases, \$214.40. 78 purchased items in all. EP weights are divided by the yield sheet; marinara R-210 is broken out into its ingredients for both ziti and lasagna. Items just over a case line (romaine, ricotta, cottage cheese, flour, croutons) can differ by one case.
   - The work **agrees**
6. Item cost by day before staples: Mon \$1,241.50, Tue \$1,902.25, Wed \$2,021.90, Thu \$1,794.10, Fri \$1,033.04; total \$7,992.79. With \$0.26 per ticket for staples: Mon \$1,412, Tue \$2,088, Wed \$2,196, Thu \$1,988, Fri \$1,134. Reasonable range is within about 1%.
   - The work **agrees**
7. Week's food cost about \$8,817 (\$7,993 items + \$824 staples), or \$2.78 per meal on 3,169 tickets. That is about \$0.13 per meal over the \$2.65 allowance, roughly \$419 for the week.
   - The work **agrees**
8. What drives the overage: beef. Ground beef (\$1,205) and chuck roll (\$781) are about 25% of item cost. Taco bar (\$2.16 a portion), beef and noodles (\$2.06) and loose-meat sandwich (\$1.86) cost about \$2,627 together, about a third of item cost; the breaded tenderloin sandwich (\$1.82) is next. Per meal with staples: Mon \$2.16, Tue \$2.93, Wed \$3.29, Thu \$2.67, Fri \$2.92, so Wednesday, Tuesday and Friday run over and Monday is well under.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
