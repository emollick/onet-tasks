# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SP26\_shop\_catalog.xlsx

[Open the file](output/SP26_shop_catalog.xlsx) · Excel workbook, 27 KB

**Sheet: Read me**

| Tidewick shop import, template v7 |   |   |
|---|---|---|
| Importer reads Items and Drops only. Do not rename those tabs or their headers. Questions: Zachary Scott, tools. |   |   |
| Column | Required | Rule |
| item\_id | yes | TW-nnnn. Each season starts a new block of numbers: Winter 26 was TW-0241 on, Spring 26 is TW-0261 on. No gaps within a block, never reused. |
| art\_id | yes | From the art delivery list, SP-nn. Once each. |
| display\_name | yes | 22 characters at most, spaces included. Unique across the whole catalog, retired items too. Not case sensitive. |
| description | yes | 80 characters at most. |
| tab | yes | From Lists. Must match the slot. |
| slot | yes | From Lists. |
| tier | yes | From Lists. |
| currency | yes | shells or pearls. One price in one currency. |
| price | yes | Whole number. |
| drop | yes | 1 to 4. |
| featured | no | hero or side. Blank for everything else. One hero and two sides per drop. |
| sort\_order | yes | 10, 20, 30 and so on. Starts again at 10 for each tab in each drop. |
| equip\_sfx | yes | From Lists, or NEW if audio has to make it. |
| audio\_note | if NEW | The brief audio works from. 300 characters at most. Blank for bank sounds. |
| banner\_title | yes | Drops tab. 24 characters at most. |
| banner\_line | yes | Drops tab. 60 characters at most. |

**Sheet: Items**

| item\_id | art\_id | display\_name | description | tab | slot | tier | currency | price | drop | featured | sort\_order | equip\_sfx | audio\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TW-0261 | SP-02 | Crab Pinch Hat | A sand-colored hat. The small red crab pinched it and will not let go. | Captain | Hat | Common | shells | 115 | 1 |   | 10 | eq\_pet\_click |   |
| TW-0262 | SP-03 | Sea Star Wetsuit | Five orange sea stars on a navy suit. One of them likes your knee. | Captain | Outfit | Uncommon | shells | 230 | 1 |   | 20 | eq\_cloth\_heavy |   |
| TW-0263 | SP-01 | Seaweed Crown | Tall seaweed points and three orange snails. The snails picked you. | Captain | Hat | Uncommon | shells | 300 | 1 |   | 30 | eq\_leaf\_rustle |   |
| TW-0264 | SP-30 | Moon and Waves Flag | A white moon over two waves. The real moon pulls the tide in and out. | Boat | Flag | Common | shells | 75 | 1 | side | 10 | eq\_flag\_flutter |   |
| TW-0265 | SP-04 | Low Tide Hull | Old gray-green boards. Rows of tiny barnacles came along for the ride. | Boat | Hull | Common | shells | 80 | 1 |   | 20 | eq\_hull\_splash |   |
| TW-0266 | SP-06 | Driftwood Bench | A smooth old plank on two round stones. Room for you and a friend. | Cove | Decor | Common | shells | 90 | 1 |   | 10 | eq\_wood\_knock |   |
| TW-0267 | SP-05 | Tide Pool | Pink sea animals open up when you come near. One small fish swims laps. | Cove | Decor | Rare | shells | 485 | 1 | side | 20 | eq\_water\_plop |   |
| TW-0268 | SP-36 | Pebble the Gull | A gray gull who stands on one foot. The other foot is resting. | Crew | Companion | Common | shells | 120 | 1 |   | 10 | eq\_pet\_chirp |   |
| TW-0269 | SP-07 | Teacup Hermit Crab | This purple crab hides in a teacup, then comes back up with a puff of steam. | Crew | Companion | Showpiece | pearls | 28 | 1 | hero | 20 | NEW | Equip 1.5 s, no loop. Claw taps on a small glass cup, a quick slide as it ducks in, then one soft puff of concertina air with no note. Puff lands on the steam frame. If the cup rings, tune it to G5. Shy and funny. Avoid loud china clacks, kettle whistle, long hiss, voices. |
| TW-0270 | SP-08 | Duck Rain Coat | A sea-green coat with tiny white ducks all over. Ducks love rain. | Captain | Outfit | Common | shells | 90 | 2 |   | 10 | eq\_cloth\_heavy |   |
| TW-0271 | SP-10 | Rain Barrel Pack | A small wooden barrel with a brass tap. It holds one rainy afternoon. | Captain | Back | Uncommon | shells | 215 | 2 |   | 20 | eq\_wood\_knock |   |
| TW-0272 | SP-09 | Umbrella Hat | This upside-down umbrella fills with rain, tips over, and starts again. | Captain | Hat | Rare | shells | 515 | 2 | side | 30 | eq\_water\_trickle |   |
| TW-0273 | SP-12 | Rubber Duck Hull | Bright yellow with an orange front and two dot eyes. It floats very well. | Boat | Hull | Common | shells | 80 | 2 | side | 10 | eq\_hull\_splash |   |
| TW-0274 | SP-11 | Rain Cloud Sail | A gray cloud with soft blue raindrops. They never get you wet. | Boat | Sail | Uncommon | shells | 200 | 2 |   | 20 | eq\_canvas\_snap |   |
| TW-0275 | SP-13 | Puddle Stones | Three flat stones cross a puddle the color of the sky. Step, step, step. | Cove | Decor | Uncommon | shells | 205 | 2 |   | 10 | eq\_stone\_set |   |
| TW-0276 | SP-33 | Glass Float Lights | Seven glass floats on a rope. They light up one by one when the sun sets. | Cove | Decor | Rare | shells | 485 | 2 |   | 20 | eq\_glass\_chime |   |
| TW-0277 | SP-14 | Raindrop Pipes | Rain falls on seven copper pipes. Each one lights up and plays a note. | Cove | Decor | Showpiece | pearls | 24 | 2 | hero | 30 | NEW | Equip 1.5 s as it lands: 3 quick drops on copper, D6 B5 G5. Loop 9.6 s, a hit every 1.2 s: make 7 one-shots, one per pipe, fired on the hit, as order goes random. Short to tall: D6 B5 A5 G5 E5 D5 B4. Tin ping, tiny splash. Calm, under music. Avoid synths, boom, sharp hits. |
| TW-0278 | SP-29 | Rainy Day Duckling | A brown and yellow duckling who finds every puddle. | Crew | Companion | Common | shells | 120 | 2 |   | 10 | eq\_pet\_chirp |   |
| TW-0279 | SP-16 | Muddy Knee Overalls | Green overalls with a small shovel in the pocket. Digging was fun. | Captain | Outfit | Common | shells | 90 | 3 |   | 10 | eq\_cloth\_soft |   |
| TW-0280 | SP-15 | Little Sprout Hat | A clay pot with two green leaves on top. Please water your hat. | Captain | Hat | Uncommon | shells | 300 | 3 |   | 20 | eq\_stone\_set |   |
| TW-0281 | SP-31 | Two Leaf Flag | Two green leaves on a cream flag. Something is starting to grow. | Boat | Flag | Common | shells | 75 | 3 |   | 10 | eq\_flag\_flutter |   |
| TW-0282 | SP-17 | Bean Vine Sail | Bean vines climb all the way to the top. The red flowers like the view. | Boat | Sail | Uncommon | shells | 200 | 3 |   | 20 | eq\_leaf\_rustle |   |
| TW-0283 | SP-21 | Greenhouse Boat | Sail a glass house full of plants. Stop, and butterflies circle the roof. | Boat | Hull | Showpiece | pearls | 22 | 3 | hero | 30 | NEW | Equip 1.8 s: 3 glass panes tapped into a wood frame, G5 B5 D6, then a light water bob. Fresh, like opening a window. Stop cue 1 s, starts as the butterflies rise: leaf brush and one soft B5 on glass. No loop, it would play the whole time you sail. Avoid cracks, crash, hiss, deep splash. |
| TW-0284 | SP-18 | Garden Bed | Three rows of four green sprouts. How many is that? | Cove | Decor | Common | shells | 90 | 3 | side | 10 | eq\_leaf\_rustle |   |
| TW-0285 | SP-35 | Orange Slice Picnic | A blue and white blanket with a plate of orange slices. Please share. | Cove | Decor | Common | shells | 100 | 3 |   | 20 | eq\_cloth\_soft |   |
| TW-0286 | SP-19 | Sailor Scarecrow | Old navy top, white cap, straw hands. The sparrow is not scared at all. | Cove | Decor | Uncommon | shells | 235 | 3 |   | 30 | eq\_straw\_rustle |   |
| TW-0287 | SP-20 | Flower Pot Snail | This snail carries a pink flower. It crawls slowly, then slides to catch up. | Crew | Companion | Rare | shells | 600 | 3 | side | 10 | eq\_pet\_blub |   |
| TW-0288 | SP-23 | Number 7 Vest | A white vest with a big red 7. Numbers 1 to 6 were taken. | Captain | Outfit | Common | shells | 90 | 4 | side | 10 | eq\_cloth\_soft |   |
| TW-0289 | SP-22 | Paper Boat Hat | A boat folded from old newspaper. All the news is squiggles. | Captain | Hat | Common | shells | 115 | 4 |   | 20 | eq\_paper\_crinkle |   |
| TW-0290 | SP-34 | Brass Telescope | It hangs from your shoulder, ready to spot boats far away. | Captain | Back | Uncommon | shells | 215 | 4 |   | 30 | eq\_metal\_clink |   |
| TW-0291 | SP-32 | Race Day Helmet | A teal helmet with white vents and a chin strap. Click! You are ready. | Captain | Hat | Uncommon | shells | 300 | 4 |   | 40 | eq\_strap\_buckle |   |
| TW-0292 | SP-26 | Racing Stripe Hull | Shiny white with two red stripes. It looks fast even when it is tied up. | Boat | Hull | Common | shells | 80 | 4 |   | 10 | eq\_hull\_splash |   |
| TW-0293 | SP-24 | Big Parade Flags | Nine colors of flags run from the front of your boat to the very back. | Boat | Flag | Uncommon | shells | 180 | 4 |   | 20 | eq\_flag\_flutter |   |
| TW-0294 | SP-25 | Balloon Sail | This big round sail puffs out with a pop when you go. Stop, and it sags. | Boat | Sail | Rare | shells | 420 | 4 | side | 30 | eq\_canvas\_snap |   |
| TW-0295 | SP-27 | Finish Line Buoy | A tall checkered buoy with a brass bell. You made it! | Cove | Decor | Uncommon | shells | 235 | 4 |   | 10 | eq\_brass\_bell |   |
| TW-0296 | SP-28 | Parade Otter | An otter in a red scarf who plays a tune for you, then takes a bow. | Crew | Companion | Showpiece | pearls | 28 | 4 | hero | 10 | NEW | Small concertina. Equip 1.5 s: bellows open, quick G5 B5 D6. Play loop 4.8 s, 8 beats at 100 bpm: G5 B5 D6 B5 A5 B5 G5, rest. Bow 1.2 s: soft G5+D6 chord, squeezed shut as it bows. Proud, a bit wobbly. Loop sits under music. Avoid low drone, wheeze, harsh reeds, voices. |

**Sheet: Drops**

| drop | live\_date | quest\_theme | quest\_focus | banner\_title | banner\_line |
|---|---|---|---|---|---|
| 1 | 2026-04-14 | Low Tide | Measuring length and depth | The Tide Is Out | The water went down. Measure how far and see what it left. |
| 2 | 2026-04-28 | Rain on the Docks | Fractions and volume with rain barrels | Rainy Day on the Docks | Is the barrel half full? Catch some rain and find out. |
| 3 | 2026-05-12 | Planting Week | Arrays and area in the cove gardens | Time to Plant | Plant the cove garden in rows and find out how much fits. |
| 4 | 2026-05-26 | The Boat Parade | Time, distance and elapsed time | The Boat Parade | How far will the boats go, and how long will it take? |

**Sheet: Pricing**

| Pricing basis. Not imported, lay it out how you like. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. The season against shop guide v3.2 |   |   |   |   |   |   |   |   |   |   |   |
| The checks are live. Change a price on Items and they update. Blue figures are copied from the source files. |   |   |   |   |   |   |   |   |   |   |   |
| Check | Guide asks for | This catalog | Result |   |   |   |   |   |   |   |   |
| All shell items together, as a multiple of Regular season earnings | 2.5 to 3.5 times | 3.1157 | OK |   |   |   |   |   |   |   |   |
| Shell items added up |   | 6730 |   |   |   |   |   |   |   |   |   |
| Regular player earns in nine weeks |   | 2160 |   |   |   |   |   |   |   |   |   |
| Prices inside their tier band | 36 of 36 | 36 | OK |   |   |   |   |   |   |   |   |
| Shell prices that end in 0 or 5 | 32 of 32 | 32 | OK |   |   |   |   |   |   |   |   |
| Drop checks in section 2 that pass | 24 of 24 | 24 | OK |   |   |   |   |   |   |   |   |
| All four Showpieces together | no rule | 102 |   |   |   |   |   |   |   |   |   |
| Regular player has for them, held 3/13 plus nine weeks | no rule | 54 |   |   |   |   |   |   |   |   |   |
| A Regular player can get about two of the four Showpieces this season. The guide sets no season limit for pearls. |   |   |   |   |   |   |   |   |   |   |   |
| Sign-off, Vikram Guerrero: |   | Date: |   |   |   |   |   |   |   |   |   |
| 2. Each drop against shop guide v3.2 |   |   |   |   |   |   |   |   |   |   |   |
|   | Drop 1 | Drop 2 | Drop 3 | Drop 4 | Season |   |   |   |   |   |   |
| Items | 9 | 9 | 9 | 9 | 36 |   |   |   |   |   |   |
| 8 to 10 items | OK | OK | OK | OK |   |   |   |   |   |   |   |
| Shell items added up | 1495 | 1910 | 1690 | 1635 | 6730 |   |   |   |   |   |   |
| In weeks of Regular play | 6.2292 | 7.9583 | 7.0417 | 6.8125 | 28.0417 |   |   |   |   |   |   |
| Showpiece price, pearls | 28 | 24 | 22 | 28 | 102 |   |   |   |   |   |   |
| One Showpiece | OK | OK | OK | OK |   |   |   |   |   |   |   |
| Something new in all four tabs | OK | OK | OK | OK |   |   |   |   |   |   |   |
| Items at or under a Light player's typical week | 3 | 2 | 3 | 2 | 10 |   |   |   |   |   |   |
| At least two | OK | OK | OK | OK |   |   |   |   |   |   |   |
| Cheaper side card, shells | 75 | 80 | 90 | 90 |   |   |   |   |   |   |   |
| A side card a Light player can buy that week | OK | OK | OK | OK |   |   |   |   |   |   |   |
| Tabs shown on the three featured cards | 3 | 3 | 3 | 3 |   |   |   |   |   |   |   |
| At least two tabs | OK | OK | OK | OK |   |   |   |   |   |   |   |
| 3. Earn numbers |   |   |   |   |   |   |   |   |   |   |   |
| Source: economy\_fall25\_winter26.xlsx, Weekly tab. Winter 2026 is the last full term, and all ten weeks came after the January 5 payout change. |   |   |   |   |   |   |   |   |   |   |   |
| Week of | Regular, shells | Regular, pearls | Light, shells | Note |   |   |   |   |   |   |   |
| 2026-01-05 | 225 | 4 | 80 | New quest payouts live from Mon 1/5 |   |   |   |   |   |   |   |
| 2026-01-12 | 235 | 5 | 90 |   |   |   |   |   |   |   |   |
| 2026-01-19 | 290 | 5 | 110 | Double-shell weekend |   |   |   |   |   |   |   |
| 2026-01-26 | 240 | 5 | 90 |   |   |   |   |   |   |   |   |
| 2026-02-02 | 245 | 6 | 95 |   |   |   |   |   |   |   |   |
| 2026-02-09 | 240 | 5 | 90 |   |   |   |   |   |   |   |   |
| 2026-02-16 | 130 | 1 | 40 | Midwinter recess in NY, MA and others |   |   |   |   |   |   |   |
| 2026-02-23 | 235 | 5 | 85 |   |   |   |   |   |   |   |   |
| 2026-03-02 | 250 | 6 | 95 |   |   |   |   |   |   |   |   |
| 2026-03-09 | 240 | 5 | 90 |   |   |   |   |   |   |   |   |
| Typical week (median of the weekly medians) | 240 | 5 | 90 |   |   |   |   |   |   |   |   |
| School weeks in the season | 9 | 9 | 9 |   |   |   |   |   |   |   |   |
| Earned in the season | 2160 | 45 | 810 |   |   |   |   |   |   |   |   |
| The double-shell weekend and the recess week are both left in. Taking both out gives the same three medians. Fall 2025 (160 shells) is not used: it came before the payout change. |   |   |   |   |   |   |   |   |   |   |   |
| The season starts April 13, about a month after the 3/13 wallets. Held shells are not counted in the season check, as the guide says. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Tier bands in shells and pearls |   |   |   |   |   |   |   |   |   |   |   |
| Tier | Lowest, weeks | Highest, weeks | Lowest price | Highest price | Items | Currency |   |   |   |   |   |
| Common | 0.3 | 0.5 | 75 | 120 | 15 | shells |   |   |   |   |   |
| Uncommon | 0.75 | 1.25 | 180 | 300 | 12 | shells |   |   |   |   |   |
| Rare | 1.75 | 2.5 | 420 | 600 | 5 | shells |   |   |   |   |   |
| Showpiece | 4 | 6 | 20 | 30 | 4 | pearls |   |   |   |   |   |
| Shell limits are rounded inward to a price ending in 0 or 5 (0.3 of a week is 72 shells, so the lowest Common price is 75). |   |   |   |   |   |   |   |   |   |   |   |
| 5. Demand by slot |   |   |   |   |   |   |   |   |   |   |   |
| Average share of Regular players who own an item, from the 3/16 catalog export, retired items included. A blank means no item of that kind yet. |   |   |   |   |   |   |   |   |   |   |   |
| Slot | Common | Uncommon | Rare | Showpiece |   |   |   |   |   |   |   |
| Companion | 45.6 | 27.2 | 20.5 | 12.6 |   |   |   |   |   |   |   |
| Hat | 42.5 | 30.3 | 14.9 |   |   |   |   |   |   |   |   |
| Decor | 29.5 | 19.9 | 13.1 | 8.6 |   |   |   |   |   |   |   |

… (45 more rows in the original file)

**Sheet: Lists**

| slot | tab | tier | currency | equip\_sfx (bank) | sounds like |
|---|---|---|---|---|---|
| Hat | Captain | Common | shells | eq\_brass\_bell | One small bell, clean ring |
| Outfit | Captain | Uncommon | pearls | eq\_canvas\_snap | Sail fills with one snap |
| Back | Captain | Rare |   | eq\_cloth\_heavy | Thick coat flaps and settles |
| Hull | Boat | Showpiece |   | eq\_cloth\_soft | Light cloth rustle |
| Sail | Boat |   |   | eq\_flag\_flutter | Short flutter in wind |
| Flag | Boat |   |   | eq\_glass\_chime | Two glass notes, high and soft |
| Decor | Cove |   |   | eq\_hull\_splash | Hull drops in and bobs |
| Companion | Crew |   |   | eq\_leaf\_rustle | Handful of leaves |
|   |   |   |   | eq\_metal\_clink | Tin on tin, light |
|   |   |   |   | eq\_paper\_crinkle | Paper fold |
|   |   |   |   | eq\_pet\_blub | Wet, round, friendly |
|   |   |   |   | eq\_pet\_chirp | Small bird, two notes |
|   |   |   |   | eq\_pet\_click | Shell and claw taps |
|   |   |   |   | eq\_pet\_squeak | Small furry animal |
|   |   |   |   | eq\_rope\_pull | Rope tightens |
|   |   |   |   | eq\_stone\_set | Stone put down on stone |
|   |   |   |   | eq\_strap\_buckle | Strap pulled, buckle clicks |
|   |   |   |   | eq\_straw\_rustle | Dry straw |
|   |   |   |   | eq\_water\_plop | One drop into deep water |
|   |   |   |   | eq\_water\_trickle | Thin stream, half a second |
|   |   |   |   | eq\_wood\_creak | Slow board creak |
|   |   |   |   | eq\_wood\_knock | Two dry knocks on wood |
