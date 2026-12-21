# Write the weekly kitchen purchase requisition

[All jobs](../../../README.md) › [Food service](../../README.md) › [Cooks, Institution and Cafeteria](../README.md) › everyday assignment for O\*NET task 9499

> **O\*NET task:** Requisition food supplies, kitchen equipment, and appliances, based on estimates of future needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what a retreat house kitchen must buy for five days of meals, restocking and broken smallwares, and fill in a purchase requisition for each vendor. |
|:---|:---|
| Employer (invented) | Bethany Oaks Retreat House, New Orleans, LA |
| To hand over | Excel workbook with one completed requisition form per vendor (five sheets) |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Kitchen chat, Monday, March 16, 2026**
>
> **Delia Palmer, 7:12 AM**  
> Morning Tariq. I need you to write up this week's purchase requisition. It covers Wednesday supper through Sunday noon dinner, plus stock items back up to par, plus the smallwares Kevin marked on his equipment check.
>
> **Delia Palmer, 7:14 AM**  
> Files are in the folder: menu, recipe cards, Alan's meal counts, Kevin's count from last night, this week's order guide, and the blank form.
>
> **Delia Palmer, 7:17 AM**  
> Same rules as always. Cook to the count plus 5%, rounded up to the next 5 portions. The vegetarian and gluten-free items are extra on top of that, exact number, no padding. Use what we have first, then round up to full packs. Stock items go by par, not by the menu.
>
> **Delia Palmer, 7:20 AM**  
> Put a delivery date on every line. We prep the St. Joseph supper all day Wednesday, so everything for it except the bread has to be on the Tuesday trucks. Friday's trucks are too late for Friday breakfast and lunch, so count those with Tuesday too. Don't bring Saturday and Sunday's fresh stuff in on Tuesday if it can come Friday.
>
> **Kevin Nelson, 7:26 AM**  
> The immersion blender is the one I really need. Tomato soup is Friday lunch.
>
> **Delia Palmer, 7:28 AM**  
> Yes, put it on there. It needs Margaret's signature, so fill in the reason line.
>
> **Delia Palmer, 7:31 AM**  
> Send me one Excel workbook on our form, one sheet per vendor, filled in with need, on hand, order quantity, price and totals. Leave the signatures and req. numbers blank. Dmitri wants it by 2:30 so he can sign and get the orders in before the 4:00 cutoffs. Thanks.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [kitchen\_count\_3-15-26.xlsx](inputs/kitchen_count_3-15-26.xlsx) · Excel workbook, 14 KB
- [meal\_counts\_mar18-22.xlsx](inputs/meal_counts_mar18-22.xlsx) · Excel workbook, 8 KB
- [menu\_mar18-22.pdf](inputs/menu_mar18-22.pdf) · PDF, 4 KB
- [order\_guide\_wk\_3-16-26.xlsx](inputs/order_guide_wk_3-16-26.xlsx) · Excel workbook, 19 KB
- [recipe\_cards.docx](inputs/recipe_cards.docx) · Word document, 41 KB
- [requisition\_form.xlsx](inputs/requisition_form.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Requisition\_week\_of\_3-16-26.xlsx](output/Requisition_week_of_3-16-26.xlsx) · Excel workbook, 35 KB
- [Requisition\_workings\_3-16-26.xlsx](output/Requisition_workings_3-16-26.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Delia, the requisition is ready for Dmitri: one workbook on our form, one sheet per vendor, **\$5,769.38** in total. I left the signatures and req. numbers blank, and put your name on the typed "Requested by" line. There's also a workings file showing how I got each number, including the items we don't need to buy.
>
> | Vendor | Total | Drops | Order in by |
> |---|---|---|---|
> | Gulf Crescent | \$3,721.68 | Tue \$2,921.34, Fri \$800.34 | **4 pm today** |
> | Felicity Street Produce | \$863.65 | Tue \$510.45, Fri \$353.20 | **4 pm today** |
> | Tulane Avenue Supply | \$732.90 | Thu afternoon | **Noon Tue** |
> | Opelousas Bakery | \$256.15 | Wed, Thu, Fri, Sat | 2 pm the day before each (first one Tue) |
> | Delacroix Seafood | \$195.00 | Fri | Noon Thu |
>
> Every drop clears the vendor's minimum.
>
> **Needs action**
> - **Blender (\$412):** Margaret has to sign before noon Tuesday. Thursday afternoon is Tulane's only delivery before Friday's soup. The reason line is filled in.
> - **St. Joseph guests:** Alan's sheet says the 72 outside guests weren't asked about diets. The order covers only the one known gluten-free guest. I put the gluten-free rolls on Tuesday so there are spares, and we have 2 lb of gluten-free penne. Can Alan ask them?
>
> **Choices I made**
> - **Coffee:** our regular item is discontinued, so I used Gulf's substitute, 411836. Three cases bring us to par by case or by weight. If you go by packet count, make it 4 (+\$58.90).
> - **Weekend meat on Tuesday:** the pot roast and the jambalaya chicken come frozen and need the thaw time on your cards.
> - **Other weekend food on Tuesday:** the sausage patties and black bean burgers are frozen, so they come in one drop. Some full packs, such as eggs, onions and grapes, also carry into the weekend.
> - **Sunday's bread:** it comes Saturday because there's no Sunday bake. Friday's wheat bread comes Thursday.
> - **Two-drop items:** "On hand" on the Friday line is what should be left from Tuesday, not Kevin's count.
>
> The pork loin and beef are priced at average weight, so those two bills will move a little.
>
> Files are in output/:
> - Requisition_week_of_3-16-26.xlsx
> - Requisition_workings_3-16-26.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, prices, delivery days and totals agree with the menu, recipes, counts and price list. Every vendor minimum is met, and the blender reason is filled in. It can go for signature as it stands.
- **Nothing** (counts). Quantities, prices, delivery days and totals match the menu, recipes, counts and order guide. The blender reason is filled in, and signatures are left blank as asked. Dmitri can sign and place the orders.
- **Nothing**. The quantities, prices, pack rounding and delivery days I checked follow the kitchen's rules. The blender has its reason written in, and signatures and request numbers are blank as asked. It can go for signing now.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The requisition is ready to sign. Quantities, pack rounding, prices, totals and delivery dates all check out against the menu, recipe cards, counts and order guide, and the blender reason is filled in. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every quantity traces from headcount and recipe card through stock on hand to full packs, split correctly between Tuesday and Friday trucks. | Quantities, pack rounding, on-hand stock and delivery dates are right across about 120 lines, including splits between the Tuesday and Friday trucks. | Every item is scaled, netted against stock, rounded to full packs and put on the right truck, with no meaningful errors across about 120 lines. |
| What holds it back | It has no short summary of the overall total or judgment calls, and it adds a second workings file that was not requested. | The coffee substitution and early thaw deliveries are noted only in short line remarks, with no summary pointing the manager to them. | Judgment calls, such as the coffee substitute's case count and Sunday's eggs coming Tuesday, sit in brief line notes or the workings file, not flagged upfront. |
| Why this grade | Orders, prices and delivery days held up when checked. It catches the discontinued coffee, thaw times, no Sunday bread and the blender's signature reason. Most cooks would slip somewhere across more than 100 lines. | The office could sign and send this as it stands. Orders, prices, dates and the blender reason are correct, frozen meat comes early enough to thaw, and most cooks would slip somewhere in this much arithmetic. | The order is ready to sign. Quantities, prices and delivery days hold up, frozen meat arrives early enough to thaw, and the blender reason is written. Most cooks would slip somewhere in this much arithmetic. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, prices, delivery days and totals match the menu, recipes, kitchen count and price list. It is on the house form, one sheet per supplier, with the blender reason written. It can go for signature now.
- **Nothing** (counts). Quantities, prices, totals and delivery days match the menu, recipe cards, counts and order guide. The blender reason is filled in and signatures are left blank. It can go for signing today.
- **Nothing**. Quantities, prices, totals and delivery days match the menu, recipes, stock count and price list. The form is filled in as asked, with signatures left blank and the blender reason written, so it can go for signing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The order is ready to sign. Quantities, prices, totals and delivery dates match the menu, recipes, stock count and price guide, and the total of \$5,769.38 is right. It flags the blender signature and unasked guest diets, and no mistakes were found.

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
| What it does best | Quantities, pack rounding, stock on hand and delivery days check out across all five vendor sheets, so the orders can be placed as written. | Every quantity, pack size, price and truck day checks out, including frozen meat arriving early enough to thaw and bread timed around bakery days. | Every quantity, price and delivery date follows the kitchen's rules, including thaw times, Friday truck limits and the missing Sunday bread bake. |
| What holds it back | The "on hand" figures on Friday lines are projected leftovers, and the separate workings file is more than Delia asked for. | Some weekend food, such as sausage patties, burgers and grapes, comes Tuesday in full packs, and the coffee quantity needs Delia's decision. | The two-delivery lines and decimal on-hand figures take a moment to follow, and the workings hold typed numbers rather than live formulas. |
| Why this grade | The order follows every kitchen rule, gets frozen meat in early enough to thaw, replaces the discontinued coffee and flags the blender signature deadline. Most cooks doing this by hand would miss or miscount a few items. | The order can be signed and sent as it stands. Over a hundred lines are right, delivery days suit the cooking, and the note flags the blender signature deadline and unasked guest diets. Most cooks would slip somewhere. | The order can be signed and sent as it stands. Over a hundred lines are right, deliveries suit the cooking, and the note flags the urgent blender signature and unasked guest diets. Most cooks would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Portions: recalculated all 12 meals from Alan's counts (+5%, up to next 5). All match: 50, 50, 65, 125, 50, 65, 75, 75, 115, 75, 75, 80.
- Recipe needs: compared the 'By dish' rows with every ingredient on the menu's recipe cards by script. No card amount, unit conversion or extension was wrong, and the only ingredients left out are par stock items.
- Special diets: 17 black bean burgers, 24 gluten-free rolls and 4 oz gluten-free penne agree with the diet sheet and the menu. Exact numbers, no padding.
- On hand and pack rounding: checked order quantities against Kevin's count, including the Tuesday/Friday splits and carry-over. All correct, and items with enough on hand were correctly left off.
- Stock to par: checked all 45 stock lines. Quantities are right, and the discontinued coffee was swapped for 411836 with the 3 or 4 case question disclosed.
- Smallwares: all 8 short items are ordered at the right quantity, including the 22 gauge pans and the 12 in. blender. The reason line is filled in and readable.
- Item numbers, descriptions, pack sizes and prices: every line matches the order guide.
- Totals: vendor totals and drop subtotals recalculated to \$5,769.38, matching the message. Every drop clears the vendor minimum.
- Delivery dates: St. Joseph food and Friday breakfast and lunch food are on Tuesday, frozen roasts and chicken allow thaw time, catfish comes Friday, and Sunday bread comes Saturday. All fit vendor days and cutoffs.
- Form: one sheet per vendor, signatures and req. numbers blank, total formulas cover all lines. The requisition pages I viewed (Gulf Crescent, Felicity, bakery, Tulane) are legible with nothing cut off.

Inspector 2:

- Portions: recomputed all 12 meals from Alan's counts (+5%, up to next 5): 50/50/65/125/50/65/75/75/115/75/75/80. All match.
- Ingredient need: scaled all 40 recipe cards by menu and portions in code. Every need on the Gulf, produce, seafood and bakery sheets matches.
- Vegetarian and gluten-free: 17 burgers and 24 rolls, exact with no padding. Order quantities net of on hand are right. GF penne is covered by the 2 lb on hand.
- On hand and full packs: checked every menu item against Kevin's count. Order quantities are right, and the items left off (crushed and diced tomatoes, paste, elbows, corn, cereal, wafers) are covered by stock.
- Stock to par: recomputed all 45 par items. Quantities match and items at par are left off. Coffee sub 411836 at 3 cases is right by case or by weight, and the note that packet count gives 4 is correct.
- Smallwares: all 8 lines bring the count back to Kevin's set numbers, with 22 gauge pans and the 12 in. blender. The reason line is filled in and its facts match the files.
- Item numbers, descriptions, packs and prices: checked by code against the order guide with no real mismatches.
- Totals: Gulf 3,721.68, Felicity 863.65, Delacroix 195.00, Opelousas 256.15, Tulane 732.90, total 5,769.38. Drop subtotals in the message match and all clear the minimums.
- Delivery dates: everything for St. Joseph except bread is on Tuesday, as is everything for Friday breakfast and lunch. Weekend fresh items are on Friday, frozen roast and chicken on Tuesday for thaw time, and catfish and bread on valid days.
- Two-drop lines: the Friday on-hand figures equal what is left after the Tuesday drop and use through Friday lunch.
- Form: one sheet per vendor, account numbers right, signatures and req. numbers blank. The page images I opened (Gulf, produce, Tulane) are readable with units shown.
- Order cutoffs in the message match the order guide.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Portions to cook (count plus 5%, up to the next 5): Wed supper 45->50; Thu breakfast 45->50, lunch 61->65, supper 117->125; Fri breakfast 45->50, lunch 61->65, supper 71->75; Sat breakfast 71->75, lunch 106->115, supper 71->75; Sun breakfast 71->75, noon dinner 76->80. Recipe cards (50 portions) are scaled by portions/50. Extras are exact: 17 black bean burgers (3x3 + 2x4) and 24 gluten-free rolls (1x6 + 3x6).
   - The work **agrees**
2. Gulf Crescent menu items, full packs: 1 each of bone-in thighs, boneless thighs, turkey, pork loin, chuck, bacon, shell eggs, liquid egg, cream, butter, cheddar, mozzarella, parmesan, provolone, biscuits, cookie dough, broccoli, whipped topping, GF rolls, marinara, green beans, peaches, pudding, bucatini, bread crumbs, raisins, pine nuts, anchovy, tuna, chips; 2 each of andouille, sausage patties, black bean burgers, sardines, eggplant, yogurt; 3 cases 2% milk, 3 orange juice; 4 whole milk. Example: whole milk needs 13.6 gal, 1 on hand, so 12.6/4 = 3.2 -> 4. Subtotal \$2,332.73.
   - The work **agrees**
3. No order needed, on hand covers it: cereal bowls, diced tomatoes, crushed tomatoes (6.4 needed, 7 on hand), tomato paste, corn, elbow macaroni (7.5 lb needed, 10 on hand), vanilla wafers, GF penne.
   - The work **agrees**
4. Stock items to par: 2 each of sugar, rice, creamer PC and trash bags; 3 coffee, ordered as 411836 because 411820 on the count sheet is discontinued; 1 each of flour, brown sugar, grits, cornmeal, canola oil, olive oil, mayonnaise, ranch, pickles, syrup, jelly, butter PC, chicken base, vegetable base, Creole seasoning, tea, sugar packets, napkins, cups, foil, pan liners, both gloves, dish detergent, quat, pot soap. Items at or above par are not ordered. Subtotal \$1,388.95. Gulf Crescent total \$3,721.68.
   - The work **agrees**
5. Felicity Street Produce: 1 each of onions, bell peppers, garlic, russets, red potatoes, sweet potatoes, cabbage, slaw mix, carrots, oranges, grapes; 2 each of salad mix, tomatoes, shredded lettuce, lemon bags, bananas, cantaloupes; 4 flats strawberries; 3 cartons artichokes (62.5 needed); 13 fennel, 9 parsley, 11 celery, 13 green onion, 25 cucumbers. Total \$863.65.
   - The work **agrees**
6. Delacroix seafood: 2 boxes fresh 5-7 oz catfish (28.5 lb needed), delivered Fri 3/20, \$195.00. Opelousas bakery: about 75 French loaves (Wed 11, Thu 30, Sat 34), 10 wheat loaves and 24 dozen rolls (Fri 8, Sat 16), about \$256.15. Sunday's bread must come Saturday because there is no Sunday bake. Rounding by week instead of by day gives 74 loaves and 23 dozen, \$250.70.
   - The work **agrees**
7. Tulane Avenue smallwares, Thu 3/19: 5 steam table pans in 22 ga (STP-4022), 6 full sheet pans, 2 #8 dishers, 2 digital thermometers, 1 red board, 3 pair mitts, 1 can opener blade kit, 1 immersion blender 12 in. at \$412. Total \$732.90. The blender is over \$250, so the reason line is filled in and the Executive Director's signature line is left for her. All five forms come to about \$5,769.38.
   - The work **agrees**
8. Delivery dates: everything for Wed supper through Fri lunch, and all St. Joseph supper food except bread, comes Tue 3/17. Frozen chuck and frozen boneless thighs also come Tuesday to allow 2 to 3 days' thaw. Fresh items for Fri supper through Sunday (pork loin, slaw mix, cabbage, bananas, green onions, the second cases of salad mix, tomatoes, berries and the later milk and juice) come Fri 3/20. Each Gulf Crescent drop is over \$400 and each produce drop is over \$150.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
