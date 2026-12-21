# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BD-QA-07\_design\_review\_b0.9.4.xlsx

[Open the file](output/BD-QA-07_design_review_b0.9.4.xlsx) · Excel workbook, 24 KB

**Sheet: How to fill in**

| Brasswick Digital: design review template |   |
|---|---|
| Project | SPONGE DOCKS (BD-0231) |
| Build | 0.9.4, changelist 2117, Beta candidate 1 |
| Template | BD-QA-07, rev. 5 |
| Issues sheet |   |
| One root cause, one row | If one fault shows in several places, give every place in Evidence. Do not split it. |
| ID | DR-01, DR-02 and so on. Use the same ID on the marked-up captures. |
| Owner | One name. If two people are involved, name the one who must act first and mention the other in Required change. |
| Severity | S1, S2 or S3, as defined in section 8 of the design specification. |
| Evidence | Log: clock time. Data: record ID and field. Capture: SC number. Performance: device and scene, with the figure you worked out. |
| Design ref | Rulebook or specification section number. Appendix A for card data. |
| Required change | What the owner must do, with values. It goes straight into the ticket. |
| Retest | The check that will close the ticket. |
| Other sheets |   |
| Known issues | Already ticketed by us. Answer each planned fix: Agree or Change. If Change, say what to do instead. Do not repeat them on Issues. |
| Coverage | One result for each line: Pass, Fail or Not tested, from the evidence pack only. |
| Sign-off | Filled in by the design owner. |
| Owners |   |
| Joe Yang | Gameplay engineering: rules, scoring, Undo, AI |
| Ngozi Luna | Interface: layout, art, text display |
| Aisha James | Animation and audio |
| Lawrence Sanchez | Data tables and constants, performance, loading, memory |

**Sheet: Issues**

| ID | Title | Area | Owner | Severity | Evidence | Design ref | Expected | Observed | Required change | Retest |
|---|---|---|---|---|---|---|---|---|---|---|
| DR-01 | Sell drops the price \$1 per action, not \$1 per sponge | Rules | Joe Yang | S1 | Log 02:07.884: Yellow, 2 sold, 5-&gt;4<br>Log 06:30.770: Grass, 7 sold, 6-&gt;5<br>Log 09:35.973: Wool, 4 sold, 8-&gt;7 (then undone)<br>Log 09:45.730: Wool, 3 sold, 8-&gt;7<br>SC-01: Yellow shows \$4; should be \$3<br>SC-03: "Price after this sale" \$5; should be \$1<br>Log 11:25.241 (1 sold, 7-&gt;6) … | Rulebook 6; Spec 5.4.2 | The marker moves down \$1 for each sponge sold and stops at \$1. The four sales above should end at Yellow \$3, Grass \$1, Wool \$4, Wool \$5. | The marker moves down \$1 however many are sold. The cash paid is right. The Sell dialog previews the same wrong price. | New price = max(\$1, price at the start of the action - quantity sold). Use the same function for the market update and for "Price after this sale" in the Sell dialog. Do not change the payment: every sponge still pays the starting price. | Sell 2 Yellow at \$5: pays \$10, price 5-&gt;3. Sell 7 Grass at \$6: pays \$42, price 6-&gt;1. Sell 1 at \$7: price 7-&gt;6. Each time the dialog shows the same end price as the MARKET line. |
| DR-02 | Blackout keeps the last sponge revealed, not the first | Rules | Joe Yang | S1 | Log 05:34.497: P1 revealed Yellow, Wool, Wool; kept Wool<br>Log 07:52.981: P3 revealed Wool, Yellow; kept Yellow<br>Log 09:56.040: P3 revealed Yellow, Grass; kept Grass<br>Log 02:21.284 and 04:33.193 look right only because one sponge had been revealed | Rulebook 5.2 | The diver keeps the first sponge revealed on this Dive: Yellow at 05:34, Wool at 07:52, Yellow at 09:56. | In all three Blackouts with two or more sponges, the diver keeps the most recent one. The "First sponge" flag on the Dive screen therefore marks a sponge the player will lose. | On Blackout, keep item 1 of the revealed sponges in draw order. Skip Snags. Never keep the card that caused the Blackout. The Lifeline Man (C-04) must read the same list: items 1 and 2. | Middle Grounds, deck stacked Yellow 2, Wool 2, Wool 3: log shows keep=YEL lose=WOL. The Bar, stacked Snag 3, Yellow 2, Grass 2: keep=YEL lose=none. With C-04, The Bar, stacked Grass 1, Yellow 2, Grass 2, Grass 2: keep=GRS,YEL lose=GRS. |
| DR-03 | The Tender gives 1 more Air on every Dive, not only the first each round | Rules | Joe Yang | S1 | Log 03:06.344: P1 round 2, second Dive, air=7 (then undone)<br>Log 03:15.348: same action taken again, air=7<br>Log 05:51.931: P1 round 4, second Dive, air=7<br>First Dives at 02:41.358, 05:15.479, 09:18.022 and 10:21.968 are right | Rulebook 8.1; App. A C-01 | 7 Air on the first Dive of the round, 6 Air on the second. | 7 Air on both. At 03:27.942 this changed the result: with 6 Air the third card (Wool, 2 Air) is a Blackout and P1 keeps 1 Wool, not 3 sponges. | Keep one flag per seat, "first Dive used this round". Clear it at the start of each round and set it when a Dive starts. Add the C-01 bonus only while the flag is clear. Base Air stays 6. | Seat with C-01 dives twice in one round: ACT lines show air=7, then air=6. Next round, Work the Docks then Dive: air=7. |
| DR-04 | The app chooses the discard when a hold is over its limit | Rules | Joe Yang | S1 | Log 06:14.201: P1 over by 1, auto\_discard=GRS<br>Log 09:28.849: P1 over by 1, auto\_discard=WOL | Rulebook 5.3; Spec 3.1 | The player chooses which sponges to discard, from the new ones or the old ones. The app asks and waits. | The app discards a sponge for a human seat 0.3 s after the Dive ends, with no prompt. At 09:28 it threw away a Wool worth \$8. | When a human hold is over its limit, open a discard picker and wait. Show all held sponges by type with a count. The player picks exactly the number over the limit; Discard stays disabled until then. No default and no Cancel. Ngozi lays out the picker (see SC-02 page of the mark-up). AI seats … | P1 (limit 8) holds 4 Wool, 1 Yellow and surfaces with 3 Grass, 1 Wire. The picker asks for 1 and waits 30 s untouched. Choose Yellow: hold is WOL=4 YEL=0 GRS=3 WIR=1 (8/8), and the log has a CHOICE line, not auto\_discard. Repeat with The Deckhand: no picker at 11, picker at 12. |
| DR-05 | Undo stays open after a Dive card has been turned over | Rules | Joe Yang | S1 | Log 03:11.576: P1 sees a Snag (DB-05) at 03:08.554, undoes the Dive and dives in the Middle Grounds instead<br>Log 04:26.797: the same DB-05 is the next card off The Bar, so everyone knew it was there<br>SC-02: Undo is live with three cards turned over | Spec 3.2 | The first card turned over closes Undo for that action. The button is disabled from then on. | A player can look at the top card, take the Dive back and choose another ground. That reveals hidden information and cancels a bad draw. | Close Undo for the action at the first DRAW. Do the same when an Order or Crew card is turned up (ORDER, HIRE). Disable the button until the next action that can be undone. Leave Sell and Docks as they are: the Sell Undo at 09:40.086 is correct. | Dive and turn one card: Undo is disabled and a tap does nothing. Repeat after Fill an Order and after Hire. Then Sell and tap Undo: cash, hold and price all return to their values before the sale. |
| DR-06 | Cash Rep is rounded up instead of down | Rules | Joe Yang | S1 | Log 11:27.241: P1 \$39-&gt;8; should be 7<br>Log 11:29.641: P3 \$14-&gt;3; should be 2<br>Log 11:29.641 RESULT: P1 wins on the tie-break<br>SC-05: Cash row, Total row and the winner line<br>P2 \$70-&gt;14 is right | Rulebook 11 | 1 Rep for every full \$5; money left over scores nothing. P1 totals 21 and P2 totals 22, so P2 wins with no tie-break. | \$39 scores 8 and \$14 scores 3. P1 is raised to 22, ties P2 and wins. The build named the wrong winner. | Cash Rep = floor(cash / 5), whole-number division. Use it for the SCORE line, the total, the winner and the Final Reckoning screen. | End matches with \$39, \$14, \$41, \$4 and \$70: cash Rep is 7, 2, 8, 0 and 14. Rescore match 2117-0043 with this fix alone: P1 21, P2 22, winner P2, no tie-break line. |
| DR-07 | The Bar has three Snags instead of two (17 cards) | Data | Lawrence Sanchez | S1 | Data DB-05.copies = 3<br>Log 00:00.000 SETUP: BAR=17<br>Log 01:39.127, 02:17.684, 04:26.797: three different Snags before the first reshuffle<br>Log 07:34.274, 07:39.991, 07:45.981: three again after it<br>Log 04:45.931: 16 cards reshuffled with one still out<br>SC-01: The Bar shows 4 left; should … | Rulebook 2; App. A DB-05 | DB-05 has 2 copies. The Bar has 16 cards and the game has 48. | DB-05 has 3 copies. The Bar has 17 cards and the game has 49, so The Bar is riskier than printed. | Set dive\_cards DB-05.copies to 2. Change no other row: the other 13 match Appendix A. | Copies add up to 16 for SHA, BAR and MID. The SETUP line reads SHA=16 BAR=16 MID=16. |
| DR-08 | Order O-11, Naval Stores Office, is worth 4 Rep instead of 6 | Data | Lawrence Sanchez | S1 | Data O-11.rep = 4<br>Log 03:41.422: P3 +\$8 +4 Rep<br>Log 11:29.641: P3 orders=6; should be 8<br>SC-05: Captain AI, Orders row | App. A O-11 | 1 Wool, 2 Yellow: \$8 and 6 Rep. | \$8 and 4 Rep. P3 is 2 Rep short. | Set orders O-11.rep to 6. The other 17 Orders match Appendix A as changed by AC-02. | Fill O-11: PAY line reads +\$8 +6 Rep. The Order card on the Table shows 6 Rep. Rescore match 2117-0043 with this fix alone: P3 orders=8. |
| DR-09 | The Auctioneer costs \$4 instead of \$5 | Data | Lawrence Sanchez | S1 | Data C-03.cost = 4<br>Log 04:14.187 and 04:15.587: P1 pays \$4, cash=6; should be \$5, cash=5<br>SC-01: Crew for hire, The Auctioneer \$4 | App. A C-03 | Cost \$5. | Cost \$4. P1's cash is \$1 too high from this point to the end of the match. | Set crew C-03.cost to 5. The other nine costs match Appendix A. | The Table and the Crew panel show \$5. With \$5, hiring C-03 logs -\$5 cash=0. With \$4, it cannot be hired. |
| DR-10 | The Grader's text says once per game, not once per round | Data | Lawrence Sanchez | S2 | Data C-05.text<br>SC-04: The Grader, ability text | Spec 5.5.1; Rulebook 8.1; App. A C-05 | "Once per round, when you fill an Order, one sponge you hand over may be of any type." | "Once per game, when you fill an Order, ..." Nobody hired The Grader in this match, so how the ability plays is not shown. Rated S2 on the text alone. | In crew C-05.text change "Once per game" to "Once per round". Joe then checks that the ability's used flag clears at the start of every round. If the code also limits it to once per game, treat this as S1. | The Crew panel text matches Appendix A word for word. Hire The Grader and fill one Order with a substitute sponge in each of two rounds: both accepted. Try a second substitute in the same round: refused. |
| DR-11 | The low-Air warning starts at 1 Air instead of 2 | Data | Lawrence Sanchez | S2 | Data constants.air\_low\_threshold = 1<br>SC-02: 2 Air left, number white, gauge teal<br>Log, Air at 2 and no air\_low: 01:05.501, 03:22.922, 04:51.449, 08:46.140, 08:57.604, 09:26.718, 09:54.230, 10:33.091<br>Log 09:56.040: Blackout from 2 Air, no warning at any point<br>air\_low starts only at … | Spec 5.3.2, 6, 6.1 | At 2 Air or less with the Dive still open, the number and gauge turn red and air\_low starts, together. | At 2 Air there is no sound on any of the eight occasions, and in the one captured (SC-02) the gauge is still teal. The warning misses the choice that matters most. | Set air\_low\_threshold to 2. Gauge and sound must both read this constant ("Air left &lt;= threshold and Dive open"). Then Ngozi sets the red: #FF6B5E, 5.1:1 on the panel. Then Aisha checks that air\_low starts on the same frame as the red gauge. | Dive from 6 Air to 2: number and gauge are red and the log shows air\_low start with that DRAW line. Draw to 1: the loop keeps playing and does not restart. Surface: it stops. At 3 Air there is no red and no sound. |
| DR-12 | Opponents' hold counts are missing from the Table | Interface | Ngozi Luna | S2 | SC-01: QA-2 panel and Captain AI panel<br>(QA-1, whose turn it is, does show Hold 7/8) | Spec 5.2.2, 5.1.5; Rulebook 3 | Every seat panel shows its hold count against its limit without a tap. Here: QA-2 4/11, Captain AI 3/8. | Both opponent panels show cash, Crew and Orders only. | Add "Hold n/limit" to every seat panel, right-aligned on the cash line, in the same style and size as the QA-1 panel (34 px Lato Black, #22282E). Read the limit from the seat: 8, or 11 with The Deckhand. Update it after every action. | Three-seat match at any point: all three panels show hold and limit, and match the log's (held/limit) values. A seat that hires The Deckhand changes from /8 to /11 at once. |
| DR-13 | Surface is small and grey; Draw is large and gold | Interface | Ngozi Luna | S2 | SC-02: Surface 221 x 61 px, 30 px text, grey<br>SC-02: DRAW A CARD 801 x 171 px, about 74 px text, gold with a bright border | Spec 5.3.1, 5.1.1 | Surface (left) and Draw (right) have the same size, type size and visual weight. Touch targets are at least 96 x 96 px. | Draw has about 10 times the area of Surface. Surface is 61 px high, 35 px under the minimum target. The screen pushes the player to draw. | Make both buttons 680 x 170 px at y 870: Surface at x 440, Draw at x 1160 (40 px gap). Labels "Surface" and "Draw", both 56 px Lato Black, #22282E on #D6A848. Same border on both, or none. No glow or pulse on either. | Measure a Dive capture: both buttons 680 x 170 px, same label height, same fill and border. In greyscale neither one stands out. |
| DR-14 | Cards left in the deck are missing from the Dive screen | Interface | Ngozi Luna | S2 | SC-02: no count and no way to open the discards | Spec 5.3.4; Rulebook 3 | The number of cards left in this deck is beside the cards, and a tap on it opens the discards. In SC-02 it should read 14. | Nothing is shown. The player cannot count cards before risking one. | Add a tappable count above the right end of the card row: 360 x 96 px at x 1480, y 112, deck icon and "14 cards left" at 36 px. A tap opens that deck's discards, grouped by card with Air cost and number. Closing it returns to the open choice. Read the number from the live deck, after every card and … | Dive in each ground: the count drops by 1 with each card and matches the Table count. Reshuffle during a Dive: the count is the new deck, without the cards already out. Tap it with the choice open: the discards match the log. |
| DR-15 | Sell type buttons show colored discs, with no icon or name | Interface | Ngozi Luna | S2 | SC-03: all four type buttons | Spec 5.4.1, 5.1.4 | Each button carries the type icon (Wool round, Yellow fan, Grass vase, Wire diamond), the name and the number held. | Four round discs that differ only in color. Grass and Wire cannot be told apart by a player who cannot separate green from red. | Replace each disc with the 72 px type icon already used on the Table. Add the name at 32 px above the number: "Wool" / "x 0", "Yellow" / "x 2", "Grass" / "x 7", "Wire" / "x 0". Keep the 252 x 160 px buttons and the gold selection border. | Turn a Sell dialog capture to greyscale: all four types can be named from the icon, and each name and number can be read. |
| DR-16 | Crew ability text is 18 px | Interface | Ngozi Luna | S2 | SC-04: ability text on all three cards. Capitals are 13 px high, which is 18 px type | Spec 5.1.2 | No text smaller than 28 px (capitals about 20 px high). | 18 px, 10 px under the minimum. This is the text a player must read before paying. | Set ability text to 28 px on a 36 px line, centered, in the 420 px column starting at y 640. The longest texts (C-04, C-05) take three lines and end by y 750, clear of the Cost row. If any text runs over, shorten the art, not the type. | Open the Crew panel with each of the ten Crew. Capitals in the ability text measure 20 px or more, and no line is cut or touches the Cost row. |
| DR-17 | Losing players' columns are too faint on the Final Reckoning | Interface | Ngozi Luna | S2 | SC-05: QA-2 and Captain AI columns, every row. #BCB29E on #F5EDDC = 1.8:1 | Spec 5.1.3, 5.6.1 | Contrast of at least 4.5:1. Every seat's column reads as easily as the winner's. | 1.8:1 in both losing columns, against 13.5:1 in the winner's. | Set all text in every column to #22282E (12.8:1 on #F5EDDC). Same size and weight in every column. Keep the gold panel and border as the only winner mark. | Sample text and background in each column of a capture: every pair is 4.5:1 or more, and the text color is the same in all columns. Check with 2, 3 and 4 seats. |
| DR-18 | The Dive misses frame, long-frame and draw-call targets on Tier B | Performance | Lawrence Sanchez | S2 | Galaxy Tab A8, dive: average 38.4 ms; 234 of 3,113 frames over 50 ms (7.5%); 610 draw calls<br>Moto G Power (2022), dive: average 41.7 ms; 208 of 2,865 over 50 ms (7.3%); 612 draw calls<br>Table, sell and score pass on both devices. All scenes pass on Tier A | Spec 2, 2.1 | Tier B: average 33.3 ms or less, no more than 1% of frames over 50 ms, 250 draw calls or fewer. | All three targets missed on both devices. The Dive makes about 610 draw calls on every device, 2.4 times the Tier B budget. The Table makes about 188 and passes. | Cut the Dive to 250 draw calls or fewer on Tier B (at least 371 fewer than the 621 peak). Start with the parts the Table does not have: batch the bubbles, light shafts and card art into shared atlases. If that is not enough, turn bubbles and light shafts off on Tier B. Keep the cards, gauge and … | Same 120 s Dive capture on both devices: average 33.3 ms or less, 1% or fewer frames over 50 ms, no window above 250 draw calls. Repeat on Tier A: still 16.7 ms or less. |
| DR-19 | Cold load on the Moto G Power takes 11.5 s | Performance | Lawrence Sanchez | S2 | Moto G Power (2022), cold\_load: 11.8, 11.5, 11.4, 11.8, 11.3 s; median 11.5 s<br>Passing medians: iPad 5.6 s, iPhone 12 4.6 s, Galaxy Tab A8 7.3 s | Spec 2.2 | Median of five runs 8.0 s or less on every test device. | Median 11.5 s, 3.5 s over. Every run is over. | Take at least 3.5 s off the time to a live main menu on the Moto G Power. Profile the load first. Move anything the menu does not need (Dive art, Crew art, match audio) to after the menu is live. | Five cold loads on each of the four devices: every median 8.0 s or less. First Dive after a cold load shows no loading pause and stays inside the Tier B frame targets. |
| DR-20 | Memory climbs through the 60-minute soak on both Tier B devices | Performance | Lawrence Sanchez | S2 | Galaxy Tab A8, soak: 423 MB to 607 MB, +43.5%<br>Moto G Power (2022), soak: 404 MB to 572 MB, +41.6%<br>iPad 409 to 415 MB and iPhone 12 399 to 405 MB, both +1.5%, pass<br>No device went above 750 MB | Spec 2.3 | Memory at the end no more than 5% above the start: 444 MB on the Tab A8, 424 MB on the Moto G. | Steady growth of about 3 MB a minute with no plateau. At that rate the Tab A8 passes 750 MB after about 1 h 45 min of play. | Find and release what is being kept. Compare memory snapshots at 0, 30 and 60 minutes on the Tab A8 and look for what grows evenly: textures, audio clips and finished card animations first. The iOS devices do not grow, so check Android-only code early. | 60-minute soak on all four devices: end no more than 5% above start (Tab A8 444 MB from 423 MB, Moto G 424 MB from 404 MB), and never above 750 MB. |
| DR-21 | Dive cards take 1.4 s to flip, not 0.6 s | Data | Lawrence Sanchez | S3 | Data constants.card\_flip\_s = 1.4<br>Log, every DRAW line, all seats: 65 flips, 1.39 to 1.41 s, mean 1.40 s (first 00:18.691, last 10:33.091)<br>Log, AI Dives over 5.0 s: 02:15.474 (6.11 s), 03:32.442 (6.48 s), 07:47.181 (6.10 s), 09:50.230 (6.11 s), 09:57.240 (6.50 s) | Spec 4.1, 4.3, 7.2 | Flip 0.6 s, plus or minus 0.1 s. Any AI action with up to four cards finishes in 5.0 s or less. | Flip is 0.8 s too long on every card. All five AI Dives with three cards run past 5.0 s. A four-card AI Dive would take about 8.3 s. | Set card\_flip\_s to 0.6. Aisha then retimes the flip clip and its sound to 0.6 s, and cuts the pause between choosing a ground and the first flip from 0.8 s to 0.6 s. Without that cut a four-card AI Dive is 5.1 s; with it, 4.9 s. Leave the AI pause at 0.4 s: it is right. | Every DRAW line reads flip=0.50 to 0.70, for human and AI seats. A four-card AI Dive, ACT to END, is 5.0 s or less at Normal speed. |

**Sheet: Known issues**

| Ticket | Opened | Owner | Issue | Planned fix | Design answer | If Change: what to do instead | Design ref |
|---|---|---|---|---|---|---|---|
| KI-41 | 6 Aug 2026 | Ngozi Luna | On 4:3 tablets the chat panel covers the right edge of the Order tray. | Scale the Order tray to 80% when the screen is 4:3, so that both fit. | Change | Keep the Order tray at 100% and uncovered on every screen shape. On 4:3 and narrow screens, collapse the chat panel to a tab by default. The tab is at least 96 x 96 px, outside the tray, with at least 16 px to the next control. When a player opens chat it may cover other parts of the Table, never … | Spec 5.2.3, 5.1.1 |
| KI-44 | 7 Aug 2026 | Ngozi Luna | Nothing tells players that a Dive deck has been reshuffled. | Add a toast, “The Bar: deck reshuffled” (deck name as needed), for 1.5 s, and a line in the match history. | Agree |   | Spec 3.5 |
| KI-47 | 11 Aug 2026 | Joe Yang | If the app is sent to the background during a Dive, the Dive screen is blank on return. | On return, surface the diver automatically, bank the sponges revealed so far and carry on with the turn. | Change | Do not surface, draw or bank anything. Return to the same Dive: cards on show in order, first sponge flagged, same Air, same deck order, same hold, and Surface and Draw both open. If the turn timer is on, it resumes with the time it had left. Save the state after every card so that it survives the … | Spec 3.4 |
| KI-52 | 12 Aug 2026 | Ngozi Luna | The Sell dialog leaves the Auctioneer’s \$2 out of “You receive”. The cash paid is right. | Add a line under the sale amount, “The Auctioneer +\$2”, and include it in the total. | Agree |   | Spec 5.4.2 |
| KI-55 | 13 Aug 2026 | Aisha James | Harbor ambience keeps playing when master mute is on. | Route the ambience bus through the master bus, as music, effects and interface already are. | Agree |   | Spec 6.2 |

**Sheet: Coverage**

| Reference | Subject | Result | Issue IDs | Note |
|---|---|---|---|---|
| Rulebook 3, 4 | Setup, turn order, two actions a turn | Pass |   | Start cash \$5 (AC-01), prices, 4 Orders and 3 Crew are right. Start flag and seat order are right in all 6 rounds; all 18 turns have two actions. The 17-card Bar deck is scored under Dive cards (DR-07). |
| Rulebook 5 | Dive, Air, Blackout, hold limit, reshuffle | Fail | DR-02, DR-04 | Base Air 6, the forced surface at exactly 0 Air and all three reshuffles are right. The Tender's extra Air is scored under Rulebook 8. |
| Rulebook 6 | Sell, price movement | Fail | DR-01 | Cash paid is right in every sale. Only the price movement is wrong. |
| Rulebook 7 | Fill an Order | Pass |   | Five Orders filled: right sponges taken, right cash paid, new Order turned up at once. O-11's Rep is a data fault (DR-08). |
| Rulebook 8 | Hire, Crew abilities | Fail | DR-03 | Hiring, refill, The Auctioneer's \$2 and The Deckhand's limit of 11 are right. Not shown: the three-Crew maximum, The Diver's Son's \$1, and the abilities of C-02, C-04, C-05, C-07, C-08 and C-10. |
| Rulebook 9 | Work the Docks | Not tested |   | Nobody worked the Docks. The data has docks\_pay = 3, as AC-03 requires. |
| Rulebook 10 | End of round | Pass |   | Unsold types rise \$1 to a maximum of \$8 and sold types do not. Orders do not count as sales. The flag passes left each round. |
| Rulebook 11 | Scoring, tie-break | Fail | DR-06 | The tied Medal (2 each) is right. The Orders tie-break works, but it ran on wrong totals. Not shown: an outright Medal winner and the cash tie-break. |
| Spec 2 | Frame time, long frames, draw calls | Fail | DR-18 | Only the Dive on Tier B fails. The other 14 device and scene pairs pass, including the iPhone 12 Table (one 14.9 ms window; average 10.6 ms). |
| Spec 2.2 | Cold load | Fail | DR-19 | Three of the four devices pass. |
| Spec 2.3 | Memory | Fail | DR-20 | Peak memory passes on all four devices (highest 607 MB). Growth in the soak fails on both Tier B devices. |
| Spec 3.1 | Player choices | Fail | DR-04 | Every Draw or Surface choice was left to the player. The discard was not. |
| Spec 3.2 | Undo | Fail | DR-05 | Undo of a Sell (09:40.086) is right. SC-01 and SC-04 show Undo correctly disabled. |
| Spec 4 | Pace and animation | Fail | DR-21 | AI pause is 0.4 s at every choice. Cash and price changes finish in 1.1 to 1.6 s. The timer warning comes at 15.0 s (07:30.301). |
| Spec 5.2 | Table screen | Fail | DR-12 | Everything else listed in 5.2.1 and 5.2.2 is there. Wrong values on SC-01 belong to DR-01, DR-07 and DR-09. No 4:3 capture and no chat panel in the evidence: see KI-41. |
| Spec 5.3 | Dive screen | Fail | DR-11, DR-13, DR-14 | The first sponge is flagged and the cards are in order. The live Undo button on SC-02 is DR-05. |
| Spec 5.4 | Sell dialog | Fail | DR-01, DR-15 | Price now and cash to be received are right. For KI-52: the Auctioneer line should show only at a quantity of 2 or more. |
| Spec 5.5 | Crew panel | Fail | DR-10, DR-16 | Name, art, cost and Rep are shown and right on all three cards captured. The other seven Crew were not captured. |
| Spec 5.6 | Final Reckoning | Fail | DR-06, DR-17 | Rows, seat order and the tie-break line are as specified. The cash sums are wrong (DR-06) and QA-2 and Captain AI cannot be read (DR-17). |
| Spec 6 | Audio cues | Fail | DR-11 | blackout\_sting, coins (Sell only) and turn\_warning fire when they should. Master mute is not in the evidence: see KI-55. |
| Spec 7, App. A | Dive cards | Fail | DR-07 | 13 of 14 records match. |
| Spec 7, App. A | Orders | Fail | DR-08 | 17 of 18 match. O-16's new title is AC-02, not a fault. |
| Spec 7, App. A | Crew | Fail | DR-09, DR-10 | 8 of 10 match. |
| Spec 9 | Approved changes AC-01 to AC-05 | Pass |   | AC-01 and AC-04 are seen in play, AC-02 and AC-03 in the data, the AC-05 warning at 07:30.301. Not shown: the Docks action, the timer being off by default, and what happens when it reaches zero. |

**Sheet: Sign-off**

| Beta design review: sign-off |   |
|---|---|
| Build | 0.9.4, changelist 2117, Beta candidate 1 |
| Reviewed by | Kevin Guzman, Heron &amp; Hatch Games |
| Date | 2026-08-21 |
| Open S1 | 9 |
| Open S2 | 11 |
| Open S3 | 1 |
| Decision under spec 8.2 | Rejected |
| Needed for Beta candidate 2 | 1. All nine S1 findings closed (DR-01 to DR-09). The gate allows none.<br>2. At least eight of the eleven S2 findings closed, so that no more than three are open. Close DR-10 to DR-17 first: they are text, one constant and layout. That leaves room for DR-18, DR-19 and DR-20 to stay open, but only … |

## SPONGE\_DOCKS\_b0.9.4\_captures\_marked\_up.pdf

[Open the file](output/SPONGE_DOCKS_b0.9.4_captures_marked_up.pdf) · PDF, 1.7 MB

```
--- page 1 of 5 ---
SC-01  Table
match 2117-0043  |  03:42  |  round 3, QA-1, start of turn  |  Galaxy Tab A8  |  build 0.9.4 (2117)
Beta design review  |  page 1 of 5
DR-12
DR-12
DR-01
DR-07
DR-09
DR-12
Opponents' hold counts are missing from the Table
Ngozi Luna | S2
Now: No hold count on either opponent's panel.
Should be: Add Hold 4/11 to QA-2 and Hold 3/8 to Captain AI.
Right-aligned on the cash line, 34 px Lato Black, #22282E, the same as
QA-1. Limit is 8, or 11 with The Deckhand.
DR-01
Sell drops the price $1 per action, not $1 per sponge
Joe Yang | S1
Now: Yellow shows $4 after two were sold at $5 in round 2.
Should be: $3, with 3 of 8 gauge blocks lit. Joe fixes the price rule; the
layout does not change.
DR-07
The Bar has three Snags instead of two (17 cards)
Lawrence Sanchez | S1
Now: The Bar shows 4 cards left because its deck has 17 cards.
Should be: 3. Lawrence sets DB-05 copies to 2. The layout does not
change.
DR-09
The Auctioneer costs $4 instead of $5
Lawrence Sanchez | S1
Now: The Auctioneer shows $4.
Should be: $5. Lawrence sets C-03 cost to 5. The layout does not
change.
What it should look like
This capture with every fault marked above corrected. Zoom in: it is full size.
Key
Solid: Ngozi builds this
Dashed: another owner acts first (named in the note)
Positions and sizes are px on the 1920 x 1080 canvas, measured from
the top left.
KI-41 (answer: Change)
No chat panel on this capture. Do not scale the Order tray. It stays at
100% (680 x 650 px here) and nothing covers it. On 4:3, chat collapses
to a tab of at least 96 x 96 px, outside the tray.
KI-44 (answer: Agree)
Build the reshuffle toast and the history line as planned.

--- page 2 of 5 ---
SC-02  Dive
match 2117-0043  |  04:55  |  round 3, QA-2, a2  |  Galaxy Tab A8  |  build 0.9.4 (2117)
Beta design review  |  page 2 of 5
Count missing here
DR-13
DR-13
DR-14
DR-11
DR-05
DR-13
Surface is small and grey; Draw is large and gold
Ngozi Luna | S2
Now: Surface is 221 x 61 px in 30 px grey. Draw is 801 x 171 px in 74 px
gold.
Should be: Two matching buttons, 680 x 170 px at y 870. Surface at x
440, Draw at x 1160. Labels "Surface" and "Draw", 56 px Lato Black,
#22282E on #D6A848. Same border on both, or none.
DR-14
Cards left in the deck are missing from the Dive screen
Ngozi Luna | S2
Now: Cards left in this deck are not shown.
Should be: A tappable count, 360 x 96 px at x 1480, y 112: deck icon and
"14 cards left" at 36 px. A tap opens the discards.
DR-11
The low-Air warning starts at 1 Air instead of 2
Lawrence Sanchez | S2
Now: 2 Air left, but the number is white and the gauge teal.
Should be: Number and lit blocks red, #FF6B5E, at 2 Air or less.
Lawrence sets air_low_threshold to 2 first; read that constant. air_low
starts on the same frame.
DR-05
Undo stays open after a Dive card has been turned over
Joe Yang | S1
Now: Undo is live with three cards turned over.
Should be: Disabled from the first card turned. Use the disabled style on
SC-01. Joe changes the rule.
What it should look like
This capture with every fault marked above corrected. Zoom in: it is full size.
Key
Solid: Ngozi builds this
Dashed: another owner acts first (named in the note)
Positions and sizes are px on the 1920 x 1080 canvas, measured from
the top left.
DR-04 (Joe first, then Ngozi): new discard picker, no capture
Opens when a Dive leaves a hold over its limit. Title "Hold full: discard
1" (number as needed). One row per type held: icon, name, count, and
- / + buttons of 96 x 96 px. "Discard" stays disabled until exactly the
right number is picked. No Cancel. Text 28 px or larger.
KI-47 (answer: Change)
On return from the background, show this screen exactly as it was left,
with the choice open.

--- page 3 of 5 ---
SC-03  Sell dialog
match 2117-0043  |  06:29  |  round 4, QA-2, a1  |  Galaxy Tab A8  |  build 0.9.4 (2117)
Beta design review  |  page 3 of 5
DR-15
DR-01
DR-15
Sell type buttons show colored discs, with no icon or name
Ngozi Luna | S2
Now: Four plain discs. Only color tells the types apart, and there are no
names.
Should be: Use the Table's type icons at 72 px: Wool round, Yellow fan,
Grass vase, Wire diamond. Add the name at 32 px above the number
held. Keep the 252 x 160 px buttons and the gold selection border.
DR-01
Sell drops the price $1 per action, not $1 per sponge
Joe Yang | S1
Now: "Price after this sale" shows $5 after selling 7 at $6.
Should be: $1: $6 less $1 for each sponge, never below $1. Joe fixes the
rule and this line reads the result. The layout does not change.
What it should look like
This capture with every fault marked above corrected. Zoom in: it is full size.
Key
Solid: Ngozi builds this
Dashed: another owner acts first (named in the note)
Positions and sizes are px on the 1920 x 1080 canvas, measured from
the top left.
KI-52 (answer: Agree)
QA-2 has no Auctioneer, so the line is rightly absent here. When the
seller has The Auctioneer and the quantity is 2 or more, add "The
Auctioneer +$2" under the sale amount and include it in "You receive".

--- page 4 of 5 ---
SC-04  Crew panel
match 2117-0043  |  01:57  |  round 2, QA-2, a1  |  Galaxy Tab A8  |  build 0.9.4 (2117)
Beta design review  |  page 4 of 5
DR-16
DR-16
DR-16
DR-10
DR-16
Crew ability text is 18 px
Ngozi Luna | S2
Now: Ability text is 18 px (capitals 13 px high).
Should be: 28 px on a 36 px line, centered, 420 px wide, starting at y
640. All ten texts fit in three lines or fewer above the Cost row. If one
runs over, shorten the art, not the type.
DR-10
The Grader's text says once per game, not once per round
Lawrence Sanchez | S2
Now: The Grader reads "Once per game".
Should be: "Once per round, when you fill an Order, one sponge you
hand over may be of any type." Lawrence changes C-05 text in the data.
Do not type it into the layout.
What it should look like
This capture with every fault marked above corrected. Zoom in: it is full size.
Key
Solid: Ngozi builds this
Dashed: another owner acts first (named in the note)
Positions and sizes are px on the 1920 x 1080 canvas, measured from
the top left.

--- page 5 of 5 ---
SC-05  Final Reckoning
match 2117-0043  |  11:29  |  end of match  |  Galaxy Tab A8  |  build 0.9.4 (2117)
Beta design review  |  page 5 of 5
DR-17
DR-17
DR-06
DR-06
DR-06
DR-06
DR-06
DR-08
DR-17
Losing players' columns are too faint on the Final
Reckoning
Ngozi Luna | S2
Now: Both losing columns are #BCB29E on #F5EDDC: 1.8:1.
Should be: All text in every column #22282E (12.8:1), same size and
weight. The gold panel and border alone mark the winner.
DR-06
Cash Rep is rounded up instead of down
Joe Yang | S1
Now: Cash Rep is rounded up, which makes a false tie and the wrong
winner.
Should be: QA-1 $39 ÷ 5 = 7, total 21. Captain AI $14 ÷ 5 = 2. Winner
line: "QA-2 wins with 22 Rep", no tie-break, gold panel on QA-2. Joe
fixes the sum and the screen reads the result.
DR-08
Order O-11, Naval Stores Office, is worth 4 Rep instead of
6
Lawrence Sanchez | S1
Now: Captain AI's Orders show 6, because O-11 pays 4 Rep.
Should be: 8. Lawrence sets O-11 to 6 Rep. With DR-06 fixed too,
Captain AI's total is 13.
What it should look like
This capture with every fault marked above corrected. Zoom in: it is full size.
Key
Solid: Ngozi builds this
Dashed: another owner acts first (named in the note)
Positions and sizes are px on the 1920 x 1080 canvas, measured from
the top left.
Not on any capture
DR-02 and DR-03 (Joe), DR-18 to DR-20 (Lawrence) and DR-21
(Lawrence, then Aisha) have nothing to mark on a screen. See the
Issues sheet.
QA-1's cash
With The Auctioneer at $5 (DR-09) QA-1 would end on $38, not $39.
That still scores 7.
```
