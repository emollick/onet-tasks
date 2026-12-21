# Build the spring in-game shop catalog

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › everyday assignment for O\*NET task 16210

> **O\*NET task:** Determine supplementary virtual features, such as currency, item catalog, menu design, and audio direction.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn 36 finished art pieces into a priced, named and scheduled in-game shop catalog for a children's math game, with sound briefs and a pricing check. |
|:---|:---|
| Employer (invented) | Marble Hill Learning, New York, NY |
| To hand over | Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TWK-2318: Spring 2026 shop catalog**
>
> | | |
> |---|---|
> | Project | Tidewick / Live Ops |
> | Type | Content |
> | Priority | High |
> | Reporter | Natalie Hamilton, live ops producer |
> | Assignee | Game Design |
> | Opened | Mon Mar 16, 2026 |
> | Due | Fri Mar 20, 2026, end of day |
>
> Spring shop art is in. Need the full catalog, ready to import.
>
> **Do**
>
> - Fill in the import template for every piece on the art list marked Approved with use "Shop". That should be 36. Leave holds, cuts and quest rewards out.
> - For each item: player-facing name, description, tier, currency, price, drop, shop position and equip sound. Write final text. It goes straight to Olivia Gibson for copyedit and Spanish.
> - Split the items across the four drops on the Drops tab and write the banner title and line for each. Dates and quest themes are locked.
> - Choose the hero and two side cards for each drop.
> - Showpieces need new sounds. Write the audio notes so Rosa Watson can start Monday without a meeting.
> - On the Pricing tab, show the earn numbers you priced from and how the season and each drop come out against the shop guide. Vikram Guerrero signs off on that.
>
> **Notes**
>
> - Quest payouts went up January 5. Prices in the live catalog were set before that, winter items included, so don't copy them.
> - Shop guide v3.2 is current. Follow it.
> - Zachary Scott runs the import Tuesday the 24th. Don't touch tab names or headers.
>
> **Hand over**
>
> One file, `SP26_shop_catalog.xlsx`, built on the template.
>
> **Attached**
>
> - SP26_shop_import_template.xlsx
> - SP26_art_delivery.xlsx
> - Tidewick_Shop_Guide_v3.2.docx
> - shop_catalog_export_2026-03-16.csv
> - economy_fall25_winter26.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SP26\_art\_delivery.xlsx](inputs/SP26_art_delivery.xlsx) · Excel workbook, 11 KB
- [SP26\_shop\_import\_template.xlsx](inputs/SP26_shop_import_template.xlsx) · Excel workbook, 10 KB
- [Tidewick\_Shop\_Guide\_v3.2.docx](inputs/Tidewick_Shop_Guide_v3.2.docx) · Word document, 181 KB
- [economy\_fall25\_winter26.xlsx](inputs/economy_fall25_winter26.xlsx) · Excel workbook, 10 KB
- [shop\_catalog\_export\_2026-03-16.csv](inputs/shop_catalog_export_2026-03-16.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SP26\_shop\_catalog.xlsx](output/SP26_shop_catalog.xlsx) · Excel workbook, 27 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Natalie, the spring catalog is done. All 36 approved Shop pieces are in `SP26_shop_catalog.xlsx`, with final text, prices, drops and sounds. Tab names, headers, dates and quest themes are unchanged. I checked it against the template's rules, but it hasn't been through Zachary's importer.
>
> **Drops**
>
> There are nine items in each drop, and every art set stays whole.
>
> | Drop | Banner | Hero | Side cards |
> |---|---|---|---|
> | 1, Apr 14 | The Tide Is Out | Teacup Hermit Crab | Tide Pool, Moon and Waves Flag |
> | 2, Apr 28 | Rainy Day on the Docks | Raindrop Pipes | Umbrella Hat, Rubber Duck Hull |
> | 3, May 12 | Time to Plant | Greenhouse Boat | Flower Pot Snail, Garden Bed |
> | 4, May 26 | The Boat Parade | Parade Otter | Balloon Sail, Number 7 Vest |
>
> **For Vikram to sign off (Pricing tab)**
> - **Earn numbers:** I priced from Winter 2026, since all ten weeks came after the payout change. A Regular player's typical week is 240 shells and 5 pearls. A Light player's is 90 shells.
> - **Season total:** the shell items add up to 6,730, or 3.12 times what a Regular player earns in the season. The guide asks for 2.5 to 3.5.
> - **Light players:** every drop has at least two items they can buy with one week's shells. To get there I priced three outfits, the bench and the garden bed at 90, a little under what demand suggests.
> - **Showpieces:** the four cost 102 pearls together. A Regular player will have about 54, so they can get about two. The guide has no rule on this, so he should know before he signs.
> - **Two tier calls to check:** Rubber Duck Hull stays Common because it is a recolor, even with the face. Puddle Stones stays Uncommon but is priced low now that the ripples are gone.
>
> **For Rosa**
> - All four audio notes are in the Items tab.
> - The Raindrop Pipes hit in random order after the first loop, so that note asks for one sound per pipe instead of a single looped file.
> - Greenhouse Boat has an equip sound and a stop sound, but no loop. A loop would play the whole time a child sails, and the art list doesn't give its length. If you want one, Peter Ford would need to supply the length.
>
> If a price changes on Items, the Pricing checks update themselves. Please also check that the cards in that tab still run cheapest first, because `sort_order` won't change on its own.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 36 approved pieces are in. Names, descriptions and prices fit the template and shop guide, each drop passes its checks, and the sound notes are ready to work from. It can go to copyedit, sign-off and import.
- **Nothing** (counts). All 36 approved items are in and within the length limits. Prices follow the current guide and post-January earnings. Drops, featured cards and sound briefs meet the rules, so it can go to copyedit, sign-off and import.
- **Nothing**. All 36 approved items are there, with finished text, prices that follow the current guide, correct shop order and usable sound briefs. The import tabs match the template, and the pricing page gives the approver what he needs.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A complete catalog that fits the import template: all 36 approved items are named, tiered, priced and placed within the shop guide's rules. The pricing checks hold up against the source files, the sound briefs are usable, and no real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | All 36 items follow the import and shop rules, with prices built from the right term's earnings and shown openly for sign-off. | All 36 items meet every import and shop-guide rule, with prices traced item by item to the correct winter earnings and ownership data. | Every price traces back to correct winter earnings, slot demand and guide limits, with live checks the director can sign off from. |
| What holds it back | Some descriptions mostly restate the art, and the audio notes are packed so tightly that they take careful reading. | A few descriptions are plain, and the dense audio notes squeeze a lot of instruction into very few words. | Some descriptions and banner lines are plain, and the audio notes are packed so tightly they take effort to read. |
| Why this grade | It can be imported as it stands. The right items are included, names and text fit the limits, prices use current earnings, every drop passes the guide's checks, and the sound briefs are specific enough to start work. | The file can be imported as it stands. Names, limits, tiers, drops and prices all check out, the writing suits second graders, and the pricing page lets the director sign off quickly. Most professionals would miss some rule. | All 36 items are import-ready and within the limits I checked. Prices use the right earning period, art sets stay together, and sound notes match the animations. Most professionals would slip on at least one of these. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 36 items are complete, within the length limits, correctly priced and ordered, with usable sound notes. The message slightly misstates why a few prices were lowered, but the Pricing tab gives the right reasons and no price changes.
- **Nothing** (counts). All 36 approved items are complete, within the import limits and priced by the shop guide. The message slightly misstates why a few prices were lowered, but the Pricing tab gives the true reasons and no price changes.
- **Nothing**. All 36 approved items are complete and follow the import and pricing rules, with usable text and sound notes. The message slightly misstates why some prices were lowered, but the prices are valid and the workbook explains them correctly.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says five items were cut to 90 shells so every drop has two things a Light player can afford. Drop 1 already had two without the bench, and drop 3 needed only one of its two cuts. The Pricing tab gives the real reasons. *(reasoning or advice)*

The verdict: A complete, import-ready catalog: the right 36 items, prices and season total inside the guide's limits, whole art sets, clear child-friendly text and usable sound briefs. The only slip is a cover-message line that overstates why a few prices were lowered.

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
| What it does best | All 36 items meet every import and shop-guide rule, with live pricing checks and a stated reason behind each tier and price. | Prices come from the correct post-payout earnings and real ownership data, with live checks against every shop guide rule and a reason beside each item. | Every price traces from winter earnings through demand to a live check against the shop guide, with a reason given for each item. |
| What holds it back | The message slightly misstates why some prices were cut to 90 shells, and a few item descriptions are plain rather than charming. | The message slightly misstates why five items were cut to 90 shells, and the Greenhouse Boat's missing sound loop is left for others to settle. | The message slightly misstates why five items were cut to 90 shells, and sort order must be rechecked by hand if prices change. |
| Why this grade | The catalog is complete and follows the import rules. Prices come from the right term's earnings, the text suits second graders, and the sound notes are ready to use. Most professionals would miss a limit or rule somewhere. | All 36 items are complete and follow the import and shop rules. Prices are well reasoned, the text suits young readers, and the sound briefs can be used as written. Only a trivial explanation slip was found. | All 36 right items are in, within every length, price and drop rule, with warm child-friendly text and usable sound briefs. Pricing is ready for sign-off and real decisions are flagged. Only a trivial misstatement in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Art list: the 36 pieces marked Approved and Shop match the 36 art\_ids in Items exactly. Holds, cuts and quest rewards are out.
- Import rules: IDs run TW-0261 to TW-0296 with no gaps. Name, description, audio note and banner lengths are within limits. No name repeats the live or retired catalog. Slots, tabs and sound IDs are valid, and the headers, tab names, dates and themes match the template.
- Earn numbers recalculated from the economy file: Winter 2026 medians are 240 shells and 5 pearls (Regular) and 90 shells (Light). All match.
- Tier bands recalculated (Common 72-120, Uncommon 180-300, Rare 420-600, Showpiece 20-30 pearls): all 36 prices are in band, and shell prices end in 0 or 5.
- Season total recalculated: 6,730 shells / 2,160 = 3.12, inside 2.5 to 3.5. Drop totals of 1,495, 1,910, 1,690 and 1,635 are right.
- Demand averages by slot and tier recalculated from the catalog export, and the demand prices checked. They match the Pricing tab.
- Drop rules: nine items each, art sets whole, all four tabs covered, one Showpiece each, at least two items at 90 shells or less, and a side card a Light player can buy. All pass.
- Sort order runs cheapest first with pearl items last in every tab of every drop.
- Audio notes: equip sounds are 2 s or less, pitches stay on G A B D E, and the loop lengths (9.6 s, 4.8 s) and 1.2 s bow match the art list. The palette is respected.
- Descriptions compared with the art list: colors, counts and motion agree. No he/she about the player, no pressure words, no tier words in names.
- Changed two prices on Items and recalculated: the Pricing checks updated and flagged CHECK as claimed.

Inspector 2:

- Scope: the 36 art\_ids match exactly the 36 pieces marked Approved and Shop. No holds, cuts or quest rewards are in. IDs run TW-0261 to TW-0296 with no gaps.
- Import rules: name, description, audio note and banner lengths are all within limits. Names are unique against the live and retired catalog. Slot, tab, tier, currency and sound values are all valid.
- Template: tab names, headers, dates, quest themes, Read me, Lists and data validations are unchanged.
- Earn numbers: I recalculated the Winter 2026 medians as Regular 240 shells and 5 pearls, Light 90 shells. They match, and they hold with the double-shell and recess weeks removed.
- Prices: all 36 sit inside their tier bands (Common 75-120, Uncommon 180-300, Rare 420-600, Showpiece 20-30 pearls). All shell prices end in 0 or 5.
- Season total: 6,730 / 2,160 = 3.12, inside 2.5 to 3.5. Showpieces total 102 pearls against about 54 available. Both are correct.
- Drops: nine items each, sets kept whole, all four tabs covered, one Showpiece each, at least two items at 90 shells or less, and an affordable side card in each.
- Sort order: restarts at 10 for each tab in each drop, runs cheapest first, with pearl items last.
- Demand averages by slot and tier: recalculated from the catalog export and all match, as do the sample demand prices I worked by hand.
- Formulas: a full recalculation in LibreOffice gave the same values as those saved in the file.
- Descriptions: compared with the art list for colors, counts and motion, and with the guide's wording rules. No wrong facts and no banned words found.
- Audio notes: equip sounds are under 2 s, pitches are only G, A, B, D and E, and loop lengths and beat counts match the art list (9.6 s; 4.8 s plus a 1.2 s bow).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 36 items qualify: the art list has 43 rows; leave out 2 quest rewards (SP-37, SP-38), 3 holds (SP-39, SP-40, SP-41) and 2 cuts (SP-42, SP-43). IDs run TW-0261 to TW-0296.
   - The work **agrees**
2. Typical Regular week, Winter 2026 only, median of the ten weekly medians: 240 shells and 5 pearls (fall was 160 shells). Typical Light week: 90 shells (2 pearls).
   - The work **agrees**
3. Price bands from 240 shells and 5 pearls: Common 72-120 (75-120 after rounding to 5), Uncommon 180-300, Rare 420-600 shells; Showpiece 20-30 pearls.
   - The work **agrees**
4. Season shell total must be 5,400 to 7,560: nine weeks x 240 = 2,160, times 2.5 to 3.5. Pearl-priced Showpieces are not part of it. A reference solution came to 6,840 (3.17 times).
   - The work **agrees**
5. Tiers read straight from the art: 15 Common (recolors and one-piece props: SP-02, 04, 06, 08, 12, 16, 18, 22, 23, 26, 29, 30, 31, 35, 36), 12 Uncommon (SP-01, 03, 10, 11, 13, 15, 17, 19, 24, 27, 32, 34), 5 Rare (SP-05, 09, 20, 25, 33), 4 Showpieces (SP-07, 14, 21, 28). One-step moves on Common to Rare are allowed by the guide if sensible; exactly one Showpiece per drop.
   - The work **agrees**
6. Sets stay whole and match themes: Low Tide in drop 1, Rainy Dock in 2, Garden Cove in 3, Boat Parade in 4 (seven pieces each). The eight loose pieces fill each drop to 8-10 items. Rainy Dock has no Crew piece, so drop 2 must take SP-29 (duckling) or SP-36 (gull).
   - The work **agrees**
7. Every drop needs at least two items at 90 shells or less, and at least one side card at 90 or less. Featured: one hero and two sides per drop, from at least two tabs. Sort order restarts at 10 per tab per drop, cheapest shells first, pearls last.
   - The work **agrees**
8. Demand from the export (median share of Regular players owning, Commons): Companion about 46%, Hat 43%, Decor 30%, Outfit 26%, Back 22%, Hull 14%, Flag 10%; Sails are also low (15% for Uncommon). So companions and hats price high in band, flags, hulls and sails low. Only the four Showpieces are marked NEW with an audio note of 300 characters or fewer: equip sound 2 s or less, pitches on G A B D E, loops matched to 9.6 s (rain organ) and 4.8 s plus a 1.2 s bow (otter).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
