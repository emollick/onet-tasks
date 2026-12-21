# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BD-QA-07\_design\_review\_b0.9.4.xlsx

[Open the file](inputs/BD-QA-07_design_review_b0.9.4.xlsx) · Excel workbook, 13 KB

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

**Sheet: Known issues**

| Ticket | Opened | Owner | Issue | Planned fix | Design answer | If Change: what to do instead | Design ref |
|---|---|---|---|---|---|---|---|
| KI-41 | 6 Aug 2026 | Ngozi Luna | On 4:3 tablets the chat panel covers the right edge of the Order tray. | Scale the Order tray to 80% when the screen is 4:3, so that both fit. |   |   |   |
| KI-44 | 7 Aug 2026 | Ngozi Luna | Nothing tells players that a Dive deck has been reshuffled. | Add a toast, “The Bar: deck reshuffled” (deck name as needed), for 1.5 s, and a line in the match history. |   |   |   |
| KI-47 | 11 Aug 2026 | Joe Yang | If the app is sent to the background during a Dive, the Dive screen is blank on return. | On return, surface the diver automatically, bank the sponges revealed so far and carry on with the turn. |   |   |   |
| KI-52 | 12 Aug 2026 | Ngozi Luna | The Sell dialog leaves the Auctioneer’s \$2 out of “You receive”. The cash paid is right. | Add a line under the sale amount, “The Auctioneer +\$2”, and include it in the total. |   |   |   |
| KI-55 | 13 Aug 2026 | Aisha James | Harbor ambience keeps playing when master mute is on. | Route the ambience bus through the master bus, as music, effects and interface already are. |   |   |   |

**Sheet: Coverage**

| Reference | Subject | Result | Issue IDs | Note |
|---|---|---|---|---|
| Rulebook 3, 4 | Setup, turn order, two actions a turn |   |   |   |
| Rulebook 5 | Dive, Air, Blackout, hold limit, reshuffle |   |   |   |
| Rulebook 6 | Sell, price movement |   |   |   |
| Rulebook 7 | Fill an Order |   |   |   |
| Rulebook 8 | Hire, Crew abilities |   |   |   |
| Rulebook 9 | Work the Docks |   |   |   |
| Rulebook 10 | End of round |   |   |   |
| Rulebook 11 | Scoring, tie-break |   |   |   |
| Spec 2 | Frame time, long frames, draw calls |   |   |   |
| Spec 2.2 | Cold load |   |   |   |
| Spec 2.3 | Memory |   |   |   |
| Spec 3.1 | Player choices |   |   |   |
| Spec 3.2 | Undo |   |   |   |
| Spec 4 | Pace and animation |   |   |   |
| Spec 5.2 | Table screen |   |   |   |
| Spec 5.3 | Dive screen |   |   |   |
| Spec 5.4 | Sell dialog |   |   |   |
| Spec 5.5 | Crew panel |   |   |   |
| Spec 5.6 | Final Reckoning |   |   |   |
| Spec 6 | Audio cues |   |   |   |
| Spec 7, App. A | Dive cards |   |   |   |
| Spec 7, App. A | Orders |   |   |   |
| Spec 7, App. A | Crew |   |   |   |
| Spec 9 | Approved changes AC-01 to AC-05 |   |   |   |

**Sheet: Sign-off**

| Beta design review: sign-off |   |
|---|---|
| Build | 0.9.4, changelist 2117, Beta candidate 1 |
| Reviewed by |   |
| Date |   |
| Open S1 |   |
| Open S2 |   |
| Open S3 |   |
| Decision under spec 8.2 |   |
| Needed for Beta candidate 2 |   |

## data\_export\_b0.9.4.json

[Open the file](inputs/data_export_b0.9.4.json) · JSON data, 5 KB

```
{
  "export": {
    "product": "SPONGE DOCKS",
    "build": "0.9.4",
    "changelist": 2117,
    "generated": "2026-08-17T16:42:10-04:00",
    "schema": 3
  },
  "constants": {
    "rounds": 6,
    "actions_per_turn": 2,
    "start_cash": 5,
    "base_air": 6,
    "hold_limit": 8,
    "hold_limit_deckhand": 11,
    "max_crew": 3,
    "docks_pay": 3,
    "orders_shown": 4,
    "crew_shown": 3,
    "market": {"min": 1, "max": 8, "start": {"WOL": 5, "YEL": 4, "GRS": 3, "WIR": 2}, "recovery_step": 1},
    "medal_rep": 4,
    "medal_rep_tied": 2,
    "cash_per_rep": 5,
    "turn_timer_s": 90,
    "turn_warning_s": 15,
    "card_flip_s": 1.4,
    "ai_think_s": 0.4,
    "toast_s": 1.5,
    "air_low_threshold": 1
  },
  "dive_cards": [
    {"id": "DS-01", "deck": "SHA", "type": "WIR", "air": 1, "copies": 5},
    {"id": "DS-02", "deck": "SHA", "type": "GRS", "air": 1, "copies": 3},
    {"id": "DS-03", "deck": "SHA", "type": "GRS", "air": 2, "copies": 3},
    {"id": "DS-04", "deck": "SHA", "type": "YEL", "air": 2, "copies": 3},
    {"id": "DS-05", "deck": "SHA", "type": "SNG", "air": 2, "copies": 2},
    {"id": "DB-01", "deck": "BAR", "type": "GRS", "air": 1, "copies": 2},
    {"id": "DB-02", "deck": "BAR", "type": "GRS", "air": 2, "copies": 4},
    {"id": "DB-03", "deck": "BAR", "type": "YEL", "air": 2, "copies": 5},
    {"id": "DB-04", "deck": "BAR", "type": "WOL", "air": 3, "copies": 3},
    {"id": "DB-05", "deck": "BAR", "type": "SNG", "air": 3, "copies": 3},
    {"id": "DM-01", "deck": "MID", "type": "YEL", "air": 2, "copies": 4},
    {"id": "DM-02", "deck": "MID", "type": "WOL", "air": 2, "copies": 4},
    {"id": "DM-03", "deck": "MID", "type": "WOL", "air": 3, "copies": 5},
    {"id": "DM-04", "deck": "MID", "type": "SNG", "air": 3, "copies": 3}
  ],
  "orders": [
    {"id": "O-01", "title": "Hotel Laundry", "needs": {"WIR": 3}, "cash": 5, "rep": 2},
    {"id": "O-02", "title": "Car Barn, Tampa", "needs": {"GRS": 2, "WIR": 2}, "cash": 7, "rep": 3},
    {"id": "O-03", "title": "Harbor Hospital", "needs": {"YEL": 2, "GRS": 1}, "cash": 7, "rep": 4},
    {"id": "O-04", "title": "Potter's Guild", "needs": {"YEL": 2}, "cash": 5, "rep": 3},
    {"id": "O-05", "title": "Sign Painters, Local 88", "needs": {"GRS": 3}, "cash": 6, "rep": 3},
    {"id": "O-06", "title": "Bathhouse Supply Co.", "needs": {"WOL": 2}, "cash": 6, "rep": 4},
    {"id": "O-07", "title": "Window Cleaners", "needs": {"GRS": 1, "WIR": 2}, "cash": 5, "rep": 2},
    {"id": "O-08", "title": "Atlantic Steamship Line", "needs": {"WOL": 2, "YEL": 1}, "cash": 9, "rep": 6},
    {"id": "O-09", "title": "Leather Works", "needs": {"YEL": 1, "GRS": 1}, "cash": 4, "rep": 2},
    {"id": "O-10", "title": "Department Store, N.Y.", "needs": {"WOL": 3}, "cash": 10, "rep": 7},
    {"id": "O-11", "title": "Naval Stores Office", "needs": {"WOL": 1, "YEL": 2}, "cash": 8, "rep": 4},
    {"id": "O-12", "title": "Corner Pharmacy", "needs": {"YEL": 1, "WIR": 1}, "cash": 4, "rep": 2},
    {"id": "O-13", "title": "Tile Setters", "needs": {"GRS": 2, "YEL": 1}, "cash": 7, "rep": 4},
    {"id": "O-14", "title": "Grand Hotel, St. Augustine", "needs": {"WOL": 1, "YEL": 1, "GRS": 1}, "cash": 8, "rep": 5},
    {"id": "O-15", "title": "School Board", "needs": {"WIR": 2, "YEL": 1}, "cash": 6, "rep": 3},
    {"id": "O-16", "title": "Bayou Dye House", "needs": {"WOL": 1, "GRS": 2}, "cash": 8, "rep": 5},
    {"id": "O-17", "title": "Optical Lens Co.", "needs": {"WOL": 1, "YEL": 1}, "cash": 6, "rep": 4},
    {"id": "O-18", "title": "World's Fair Exhibit", "needs": {"WOL": 1, "YEL": 1, "GRS": 1, "WIR": 1}, "cash": 9, "rep": 7}
  ],
  "crew": [
    {"id": "C-01", "name": "The Tender", "cost": 5, "rep": 1, "text": "You have 1 more Air on your first Dive each round."},
    {"id": "C-02", "name": "The Skipper", "cost": 6, "rep": 1, "text": "You have 1 more Air on every Dive in the Middle Grounds."},
    {"id": "C-03", "name": "The Auctioneer", "cost": 4, "rep": 1, "text": "When you sell 2 or more sponges in one Sell action, take $2 more."},
    {"id": "C-04", "name": "The Lifeline Man", "cost": 4, "rep": 1, "text": "On your first Blackout each round, keep your first two sponges instead of one."},
    {"id": "C-05", "name": "The Grader", "cost": 4, "rep": 1, "text": "Once per game, when you fill an Order, one sponge you hand over may be of any type."},
    {"id": "C-06", "name": "The Deckhand", "cost": 3, "rep": 1, "text": "Your hold limit is 11 sponges."},
    {"id": "C-07", "name": "The Bookkeeper", "cost": 3, "rep": 1, "text": "Take $1 at the start of each round."},
    {"id": "C-08", "name": "The Cook", "cost": 2, "rep": 1, "text": "When you Work the Docks, take $1 more."},
    {"id": "C-09", "name": "The Diver's Son", "cost": 3, "rep": 1, "text": "When you Surface with 4 or more sponges from one Dive, take $1."},
    {"id": "C-10", "name": "The Chaplain", "cost": 7, "rep": 0, "text": "At the end of the game, score 1 Rep for every 2 Orders you filled."}
  ]
}
```

## digital\_design\_spec\_v1.6.docx

[Open the file](inputs/digital_design_spec_v1.6.docx) · Word document, 44 KB

**Digital Adaptation Design Specification**, version 1.6, 29 May 2026

Owner: Kevin Guzman, Heron & Hatch Games. Development: Brasswick Digital.

| **Version** | **Date**    | **Change**                                                                                |
|-------------|-------------|-------------------------------------------------------------------------------------------|
| 1.0         | 14 Nov 2025 | First issue, with milestone 1.                                                            |
| 1.2         | 9 Feb 2026  | Section 9 opened. AC-01 and AC-03 added after the January balance test.                   |
| 1.4         | 3 Apr 2026  | Section 5 rewritten on the 1920 x 1080 reference canvas. AC-02 added.                     |
| 1.5         | 24 Apr 2026 | Device tiers and draw call budgets in section 2. AC-04 and AC-05 added.                   |
| 1.6         | 29 May 2026 | Section 8 review gate for Alpha and Beta. Appendix A checked against the second printing. |

#### 1 Purpose and precedence

**1.1** The app is a faithful version of the published game. The Rulebook (second printing, HH-012) sets the rules. This document sets how the app presents them, and how it must perform.

**1.2** Where the app must differ from the tabletop game, the change is listed in section 9. An approved change overrides both the Rulebook and the rest of this document. Any other difference is a defect.

**1.3** Appendix A gives the card data as printed. It is the source for the build’s data tables.

#### 2 Platforms and technical targets

| **Tier** | **Test devices**                   | **Frame time in play**  | **Long frames**                      | **Draw calls per frame** |
|----------|------------------------------------|-------------------------|--------------------------------------|--------------------------|
| A        | iPad (9th gen), iPhone 12          | Average 16.7 ms or less | No more than 1% of frames over 33 ms | 700 or fewer             |
| B        | Galaxy Tab A8, Moto G Power (2022) | Average 33.3 ms or less | No more than 1% of frames over 50 ms | 250 or fewer             |

**2.1** Frame targets apply to each scene on each test device, averaged over the whole capture of that scene.

**2.2** Cold load, from tapping the icon to a live main menu: median of five runs 8.0 seconds or less on every test device.

**2.3** Memory: never above 750 MB resident. In a 60-minute soak, memory at the end may be no more than 5% above memory at the start.

#### 3 Rules behavior

**3.1** **Choices belong to the player.** Wherever the Rulebook gives a player a choice, the app asks that player and waits. It does not choose for a human seat, even when one option looks better. This includes which sponges to discard at the hold limit.

**3.2** **Undo.** A player may undo an action until it is followed by another action, or until it shows anything that was hidden. Turning over a Dive card, an Order or a Crew card closes Undo for that action. From then on the Undo button is disabled.

**3.3** **AI seats** follow the same rules as human seats and see only public information.

**3.4** **Interruptions.** If the app is closed, suspended or loses its connection, it returns to the exact state it left, including a Dive in progress with its cards on show and the choice still open. The app never takes the Draw or Surface decision for a player. The one exception is the end of the turn timer (AC-05).

**3.5** **Reshuffles are announced.** When a Dive deck is reshuffled, a toast names the deck and stays up for at least 1.5 seconds. The event is added to the match history.

#### 4 Pace and animation

Pass-and-play dies if people wait for the app. These values are for Normal speed.

| **Item**                                                                       | **Value**                  |
|--------------------------------------------------------------------------------|----------------------------|
| 4.1 Dive card flip, all seats                                                  | 0.6 s, plus or minus 0.1 s |
| 4.2 AI pause before each Draw or Surface choice                                | 0.4 s                      |
| 4.3 Any AI action, start to finish, with up to four cards drawn                | 5.0 s or less              |
| 4.4 Cash and price changes after a confirmed Sell, Order, Hire or Docks action | Finished within 2.0 s      |
| 4.5 Turn timer warning (AC-05)                                                 | At 15 s remaining          |

#### 5 Screens

##### 5.1 All screens

Pixel values are on the 1920 x 1080 reference canvas.

**5.1.1** Touch targets are at least 96 x 96 px, with at least 16 px between them.

**5.1.2** No text is smaller than 28 px. To check a capture, capital letters at this size are about 20 px high.

**5.1.3** All text has a contrast ratio of at least 4.5:1 against what is behind it. Disabled controls are exempt.

**5.1.4** A sponge type is always shown by its icon (Wool round, Yellow fan, Grass vase, Wire diamond). Color alone never identifies a type. About one man in twelve cannot separate our green from our red.

**5.1.5** Everything the Rulebook makes public is on screen or one tap away, for every seat.

##### 5.2 Table

**5.2.1** Shows the round, the Start flag, the four prices, cards left in each Dive deck, four Orders, three Crew, and every seat.

**5.2.2** Each seat panel shows cash, hold count against limit (for example 5/8), Crew count and Orders filled without a tap. Opponents’ hold counts matter most: they tell a player who is about to sell. A tap on the panel opens the detail.

**5.2.3** The Order tray is the most-read part of the Table. It stays at 100% scale and is never covered. On narrow or 4:3 screens the chat panel gives way first: it collapses to a tab.

##### 5.3 Dive

**5.3.1** The Dive is the heart of the game and the choice must be the player’s own. **Surface** (left) and **Draw** (right) are the same size, the same type size and the same visual weight. The app does not push either one.

**5.3.2** Air is shown as a number and a gauge. At 2 Air or less, the number and gauge turn red.

**5.3.3** The cards revealed on this Dive stay in view in order. The first sponge is flagged, because that is the one kept in a Blackout.

**5.3.4** The number of cards left in this deck is shown beside the cards, and a tap on it opens the discards. Players count cards before they risk one.

##### 5.4 Sell

**5.4.1** The player picks one type, then a quantity. Each type button carries the type icon, its name and the number held.

**5.4.2** Before the player confirms, the dialog shows the price now, the cash to be received with each Crew bonus on its own line, and the price after the sale.

##### 5.5 Crew

**5.5.1** Each card shows name, art, cost, Rep and the full ability text. The text matches Appendix A word for word.

##### 5.6 Final Reckoning

**5.6.1** One column for each seat, in seat order. Rows are Orders, Exchange Medal, Crew, Cash (with the sum shown) and Total. Every seat’s column can be read as easily as the winner’s: losing players check the arithmetic.

**5.6.2** If a tie-break decided the winner, the screen says which one.

#### 6 Audio

| **Cue**        | **Plays when**                                | **Stops when**                    |
|----------------|-----------------------------------------------|-----------------------------------|
| air_low (loop) | Air left is 2 or 1 and the Dive is still open | The player surfaces or blacks out |
| blackout_sting | A Blackout occurs                             | One shot                          |
| coins          | Cash is paid for a Sell action                | One shot                          |
| turn_warning   | The turn timer reaches 15 s                   | One shot                          |

**6.1** air_low is the sound of the game’s main decision. It must start with the red gauge (5.3.2), not after it.

**6.2** Master mute silences every bus: music, ambience, effects and interface.

#### 7 Data

**7.1** Card IDs, costs, values, copies and ability text in the build match Appendix A, apart from the changes in section 9.

**7.2** Timings and thresholds in this document are held as constants in the data file, so that they can be changed without a code release.

#### 8 Design review at Alpha and Beta

**8.1** Heron & Hatch reviews the build against the Rulebook and this document, using the evidence pack that comes with it. Findings are returned on Brasswick’s review template.

| **Severity** | **Meaning**                                                                                                                                                            |
|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S1           | The game plays or scores differently from the Rulebook as changed by section 9, or hidden information is revealed.                                                     |
| S2           | Play is correct, but a technical target is missed, or the player is denied something this document requires in order to see, hear, read, reach or understand the game. |
| S3           | Pace, polish and presentation that do not stop a player from reading or playing the game.                                                                              |

**8.2** **Beta gate.** The build is accepted if there are no open S1 findings and no more than three open S2 findings. Otherwise it is rejected and submitted again.

#### 9 Approved changes from the tabletop game

| **No.** | **Approved** | **Change**                                                                                                                      | **Reason**                             |
|---------|--------------|---------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| AC-01   | 9 Feb 2026   | Each player starts with \$5, not \$4.                                                                                           | A first-turn hire was too rare online. |
| AC-02   | 3 Apr 2026   | Order O-16 is titled “Bayou Dye House”. Its values do not change.                                                               | Trademark advice.                      |
| AC-03   | 9 Feb 2026   | Work the Docks pays \$3, not \$2.                                                                                               | It was almost never chosen.            |
| AC-04   | 24 Apr 2026  | Price recovery, the Start flag and card refills are handled by the app with no prompt.                                          | There is no choice in them.            |
| AC-05   | 24 Apr 2026  | Turn timer of 90 s, off by default. A warning shows at 15 s remaining. At zero, a diver who is down surfaces and the turn ends. | Online play.                           |

#### Appendix A Card data, as printed (second printing)

##### A.1 Dive cards

| **ID** | **Deck**           | **Card** | **Air** | **Copies** |
|--------|--------------------|----------|---------|------------|
| DS-01  | The Shallows       | Wire     | 1       | 5          |
| DS-02  | The Shallows       | Grass    | 1       | 3          |
| DS-03  | The Shallows       | Grass    | 2       | 3          |
| DS-04  | The Shallows       | Yellow   | 2       | 3          |
| DS-05  | The Shallows       | Snag     | 2       | 2          |
| DB-01  | The Bar            | Grass    | 1       | 2          |
| DB-02  | The Bar            | Grass    | 2       | 4          |
| DB-03  | The Bar            | Yellow   | 2       | 5          |
| DB-04  | The Bar            | Wool     | 3       | 3          |
| DB-05  | The Bar            | Snag     | 3       | 2          |
| DM-01  | The Middle Grounds | Yellow   | 2       | 4          |
| DM-02  | The Middle Grounds | Wool     | 2       | 4          |
| DM-03  | The Middle Grounds | Wool     | 3       | 5          |
| DM-04  | The Middle Grounds | Snag     | 3       | 3          |

Each deck has 16 cards. 48 cards in all.

##### A.2 Orders

| **ID** | **Title**                  | **Sponges**                       | **Cash** | **Rep** |
|--------|----------------------------|-----------------------------------|----------|---------|
| O-01   | Hotel Laundry              | 3 Wire                            | \$5      | 2       |
| O-02   | Car Barn, Tampa            | 2 Grass, 2 Wire                   | \$7      | 3       |
| O-03   | Harbor Hospital            | 2 Yellow, 1 Grass                 | \$7      | 4       |
| O-04   | Potter’s Guild             | 2 Yellow                          | \$5      | 3       |
| O-05   | Sign Painters, Local 88    | 3 Grass                           | \$6      | 3       |
| O-06   | Bathhouse Supply Co.       | 2 Wool                            | \$6      | 4       |
| O-07   | Window Cleaners            | 1 Grass, 2 Wire                   | \$5      | 2       |
| O-08   | Atlantic Steamship Line    | 2 Wool, 1 Yellow                  | \$9      | 6       |
| O-09   | Leather Works              | 1 Yellow, 1 Grass                 | \$4      | 2       |
| O-10   | Department Store, N.Y.     | 3 Wool                            | \$10     | 7       |
| O-11   | Naval Stores Office        | 1 Wool, 2 Yellow                  | \$8      | 6       |
| O-12   | Corner Pharmacy            | 1 Yellow, 1 Wire                  | \$4      | 2       |
| O-13   | Tile Setters               | 2 Grass, 1 Yellow                 | \$7      | 4       |
| O-14   | Grand Hotel, St. Augustine | 1 Wool, 1 Yellow, 1 Grass         | \$8      | 5       |
| O-15   | School Board               | 2 Wire, 1 Yellow                  | \$6      | 3       |
| O-16   | Gulf & Western Dye House   | 1 Wool, 2 Grass                   | \$8      | 5       |
| O-17   | Optical Lens Co.           | 1 Wool, 1 Yellow                  | \$6      | 4       |
| O-18   | World’s Fair Exhibit       | 1 Wool, 1 Yellow, 1 Grass, 1 Wire | \$9      | 7       |

##### A.3 Crew

| **ID** | **Name**         | **Cost** | **Rep** | **Ability text**                                                                     |
|--------|------------------|----------|---------|--------------------------------------------------------------------------------------|
| C-01   | The Tender       | \$5      | 1       | You have 1 more Air on your first Dive each round.                                   |
| C-02   | The Skipper      | \$6      | 1       | You have 1 more Air on every Dive in the Middle Grounds.                             |
| C-03   | The Auctioneer   | \$5      | 1       | When you sell 2 or more sponges in one Sell action, take \$2 more.                   |
| C-04   | The Lifeline Man | \$4      | 1       | On your first Blackout each round, keep your first two sponges instead of one.       |
| C-05   | The Grader       | \$4      | 1       | Once per round, when you fill an Order, one sponge you hand over may be of any type. |
| C-06   | The Deckhand     | \$3      | 1       | Your hold limit is 11 sponges.                                                       |
| C-07   | The Bookkeeper   | \$3      | 1       | Take \$1 at the start of each round.                                                 |
| C-08   | The Cook         | \$2      | 1       | When you Work the Docks, take \$1 more.                                              |
| C-09   | The Diver’s Son  | \$3      | 1       | When you Surface with 4 or more sponges from one Dive, take \$1.                     |
| C-10   | The Chaplain     | \$7      | 0       | At the end of the game, score 1 Rep for every 2 Orders you filled.                   |

## match\_log\_2117-0043.txt

[Open the file](inputs/match_log_2117-0043.txt) · text, 16 KB

```
# SPONGE DOCKS  match log  |  build 0.9.4 (2117)  |  verbose=2
# exported 2026-08-17 17:05 EDT from QA device SAV-TAB-03
# [hh:mm:ss.mmm] match clock. One line per event, in the order the game raised it.
# ACT/END bracket one action (a1, a2). DRAW lines give the card record, Air cost, Air left and flip animation length in seconds.
# CHOICE = a decision taken at the prompt by the seat named. SFX = audio cue fired. LIMIT = hold limit applied. NOTE = typed by the tester.
# HOLD shows what was added, then the whole hold (held/limit).
[00:00:00.000] MATCH  id=2117-0043 build=0.9.4.2117 device="Galaxy Tab A8" mode=pass_and_play seats=3 timer=90
[00:00:00.000] SEATS  P1=QA-1 (human) P2=QA-2 (human) P3=AI_NORMAL
[00:00:00.000] SETUP  start_cash=5 rounds=6 decks SHA=16 BAR=17 MID=16
[00:00:00.000] MARKET WOL=5 YEL=4 GRS=3 WIR=2
[00:00:00.000] ORDERS O-15 O-12 O-01 O-11
[00:00:00.000] CREW   display C-01 C-09 C-06
[00:00:02.000] ROUND  1 start=P1
[00:00:02.800] TURN   P1
[00:00:16.481] ACT    P1 a1 DIVE ground=BAR air=6
[00:00:18.691] DRAW   P1 DB-04 WOL cost=3 air_left=3 flip=1.41
[00:00:20.308] CHOICE P1 DRAW
[00:00:21.708] DRAW   P1 DB-04 WOL cost=3 air_left=0 flip=1.40
[00:00:21.708] SURF   P1 forced air_left=0
[00:00:21.708] HOLD   P1 +WOL +WOL -> WOL=2 YEL=0 GRS=0 WIR=0 (2/8)
[00:00:22.008] END    P1 a1
[00:00:40.033] ACT    P1 a2 HIRE C-01 "The Tender" cost=5
[00:00:41.433] PAY    P1 -$5 cash=0
[00:00:41.433] CREW   display C-08 C-09 C-06
[00:00:41.733] END    P1 a2
[00:00:42.533] TURN   P2
[00:00:56.719] ACT    P2 a1 DIVE ground=BAR air=6
[00:00:58.929] DRAW   P2 DB-03 YEL cost=2 air_left=4 flip=1.41
[00:01:04.101] CHOICE P2 DRAW
[00:01:05.501] DRAW   P2 DB-03 YEL cost=2 air_left=2 flip=1.40
[00:01:06.802] CHOICE P2 DRAW
[00:01:08.202] DRAW   P2 DB-01 GRS cost=1 air_left=1 flip=1.40
[00:01:08.202] SFX    air_low start
[00:01:12.200] CHOICE P2 SURFACE
[00:01:12.200] SFX    air_low stop
[00:01:12.200] SURF   P2 air_left=1
[00:01:12.200] HOLD   P2 +YEL +YEL +GRS -> WOL=0 YEL=2 GRS=1 WIR=0 (3/8)
[00:01:12.500] END    P2 a1
[00:01:23.911] ACT    P2 a2 DIVE ground=BAR air=6
[00:01:26.121] DRAW   P2 DB-02 GRS cost=2 air_left=4 flip=1.41
[00:01:27.842] CHOICE P2 DRAW
[00:01:29.232] DRAW   P2 DB-01 GRS cost=1 air_left=3 flip=1.39
[00:01:30.995] CHOICE P2 DRAW
[00:01:32.395] DRAW   P2 DB-03 YEL cost=2 air_left=1 flip=1.40
[00:01:32.395] SFX    air_low start
[00:01:34.937] CHOICE P2 SURFACE
[00:01:34.937] SFX    air_low stop
[00:01:34.937] SURF   P2 air_left=1
[00:01:34.937] HOLD   P2 +GRS +GRS +YEL -> WOL=0 YEL=3 GRS=3 WIR=0 (6/8)
[00:01:35.237] END    P2 a2
[00:01:36.037] TURN   P3
[00:01:36.937] ACT    P3 a1 DIVE ground=BAR air=6
[00:01:39.127] DRAW   P3 DB-05 SNG cost=3 air_left=3 flip=1.39
[00:01:39.527] CHOICE P3 DRAW
[00:01:40.937] DRAW   P3 DB-03 YEL cost=2 air_left=1 flip=1.41
[00:01:40.937] SFX    air_low start
[00:01:41.337] CHOICE P3 SURFACE
[00:01:41.337] SFX    air_low stop
[00:01:41.337] SURF   P3 air_left=1
[00:01:41.337] HOLD   P3 +YEL -> WOL=0 YEL=1 GRS=0 WIR=0 (1/8)
[00:01:41.637] END    P3 a1
[00:01:42.537] ACT    P3 a2 HIRE C-09 "The Diver's Son" cost=3
[00:01:43.937] PAY    P3 -$3 cash=2
[00:01:43.937] CREW   display C-08 C-05 C-06
[00:01:44.237] END    P3 a2
[00:01:44.737] MARKET recovery WOL 5->6 YEL 4->5 GRS 3->4 WIR 2->3
[00:01:46.737] ROUND  2 start=P2
[00:01:47.537] TURN   P2
[00:01:57.357] ACT    P2 a1 HIRE C-06 "The Deckhand" cost=3
[00:01:58.757] PAY    P2 -$3 cash=2
[00:01:58.757] CREW   display C-08 C-05 C-03
[00:01:59.057] END    P2 a1
[00:02:06.784] ACT    P2 a2 SELL type=YEL qty=2 price=5
[00:02:07.884] SFX    coins
[00:02:07.884] PAY    P2 +$10 cash=12
[00:02:07.884] MARKET YEL 5->4
[00:02:08.184] END    P2 a2
[00:02:08.984] TURN   P3
[00:02:09.884] ACT    P3 a1 DIVE ground=MID air=6
[00:02:12.074] DRAW   P3 DM-02 WOL cost=2 air_left=4 flip=1.39
[00:02:12.474] CHOICE P3 DRAW
[00:02:13.874] DRAW   P3 DM-04 SNG cost=3 air_left=1 flip=1.40
[00:02:13.874] SFX    air_low start
[00:02:14.274] CHOICE P3 SURFACE
[00:02:14.274] SFX    air_low stop
[00:02:14.274] SURF   P3 air_left=1
[00:02:14.274] HOLD   P3 +WOL -> WOL=1 YEL=1 GRS=0 WIR=0 (2/8)
[00:02:14.574] END    P3 a1
[00:02:15.474] ACT    P3 a2 DIVE ground=BAR air=6
[00:02:17.684] DRAW   P3 DB-05 SNG cost=3 air_left=3 flip=1.41
[00:02:18.084] CHOICE P3 DRAW
[00:02:19.484] DRAW   P3 DB-02 GRS cost=2 air_left=1 flip=1.40
[00:02:19.484] SFX    air_low start
[00:02:19.884] CHOICE P3 DRAW
[00:02:21.284] DRAW   P3 DB-04 WOL cost=3 air_left=OUT flip=1.40
[00:02:21.284] SFX    blackout_sting
[00:02:21.284] SFX    air_low stop
[00:02:21.284] BLKOUT P3 keep=GRS lose=none
[00:02:21.284] HOLD   P3 +GRS -> WOL=1 YEL=1 GRS=1 WIR=0 (3/8)
[00:02:21.584] END    P3 a2
[00:02:22.384] TURN   P1
[00:02:41.358] ACT    P1 a1 DIVE ground=MID air=7 (C-01)
[00:02:43.558] DRAW   P1 DM-03 WOL cost=3 air_left=4 flip=1.40
[00:02:45.116] CHOICE P1 DRAW
[00:02:46.516] DRAW   P1 DM-03 WOL cost=3 air_left=1 flip=1.40
[00:02:46.516] SFX    air_low start
[00:02:51.129] CHOICE P1 SURFACE
[00:02:51.129] SFX    air_low stop
[00:02:51.129] SURF   P1 air_left=1
[00:02:51.129] HOLD   P1 +WOL +WOL -> WOL=4 YEL=0 GRS=0 WIR=0 (4/8)
[00:02:51.429] END    P1 a1
[00:03:06.344] ACT    P1 a2 DIVE ground=BAR air=7 (C-01)
[00:03:08.554] DRAW   P1 DB-05 SNG cost=3 air_left=4 flip=1.41
[00:03:11.576] NOTE   QA-1: wrong ground, backing out
[00:03:11.576] UNDO   P1 a2 DIVE reverted (state restored to start of action)
[00:03:15.348] ACT    P1 a2 DIVE ground=MID air=7 (C-01)
[00:03:17.558] DRAW   P1 DM-03 WOL cost=3 air_left=4 flip=1.41
[00:03:21.522] CHOICE P1 DRAW
[00:03:22.922] DRAW   P1 DM-01 YEL cost=2 air_left=2 flip=1.40
[00:03:26.542] CHOICE P1 DRAW
[00:03:27.942] DRAW   P1 DM-02 WOL cost=2 air_left=0 flip=1.40
[00:03:27.942] SURF   P1 forced air_left=0
[00:03:27.942] HOLD   P1 +WOL +YEL +WOL -> WOL=6 YEL=1 GRS=0 WIR=0 (7/8)
[00:03:28.242] END    P1 a2
[00:03:28.742] MARKET recovery WOL 6->7 GRS 4->5 WIR 3->4
[00:03:30.742] ROUND  3 start=P3
[00:03:31.542] TURN   P3
[00:03:32.442] ACT    P3 a1 DIVE ground=SHA air=6
[00:03:34.642] DRAW   P3 DS-01 WIR cost=1 air_left=5 flip=1.40
[00:03:35.042] CHOICE P3 DRAW
[00:03:36.432] DRAW   P3 DS-04 YEL cost=2 air_left=3 flip=1.39
[00:03:36.832] CHOICE P3 DRAW
[00:03:38.222] DRAW   P3 DS-03 GRS cost=2 air_left=1 flip=1.39
[00:03:38.222] SFX    air_low start
[00:03:38.622] CHOICE P3 SURFACE
[00:03:38.622] SFX    air_low stop
[00:03:38.622] SURF   P3 air_left=1
[00:03:38.622] HOLD   P3 +WIR +YEL +GRS -> WOL=1 YEL=2 GRS=2 WIR=1 (6/8)
[00:03:38.922] END    P3 a1
[00:03:39.822] ACT    P3 a2 ORDER O-11 "Naval Stores Office"
[00:03:41.422] PAY    P3 +$8 +4 Rep cash=10
[00:03:41.422] ORDERS O-15 O-12 O-01 O-10
[00:03:41.722] END    P3 a2
[00:03:42.522] TURN   P1
[00:03:53.543] ACT    P1 a1 ORDER O-10 "Department Store, N.Y."
[00:03:55.143] PAY    P1 +$10 +7 Rep cash=10
[00:03:55.143] ORDERS O-15 O-12 O-01 O-02
[00:03:55.443] END    P1 a1
[00:04:14.187] ACT    P1 a2 HIRE C-03 "The Auctioneer" cost=4
[00:04:15.587] PAY    P1 -$4 cash=6
[00:04:15.587] CREW   display C-08 C-05 C-04
[00:04:15.887] END    P1 a2
[00:04:16.687] TURN   P2
[00:04:24.587] ACT    P2 a1 DIVE ground=BAR air=6
[00:04:26.797] DRAW   P2 DB-05 SNG cost=3 air_left=3 flip=1.41
[00:04:28.339] CHOICE P2 DRAW
[00:04:29.729] DRAW   P2 DB-03 YEL cost=2 air_left=1 flip=1.39
[00:04:29.729] SFX    air_low start
[00:04:31.803] CHOICE P2 DRAW
[00:04:33.193] DRAW   P2 DB-02 GRS cost=2 air_left=OUT flip=1.39
[00:04:33.193] SFX    blackout_sting
[00:04:33.193] SFX    air_low stop
[00:04:33.193] BLKOUT P2 keep=YEL lose=none
[00:04:33.193] HOLD   P2 +YEL -> WOL=0 YEL=2 GRS=3 WIR=0 (5/11)
[00:04:33.493] END    P2 a1
[00:04:40.207] ACT    P2 a2 DIVE ground=BAR air=6
[00:04:42.407] DRAW   P2 DB-02 GRS cost=2 air_left=4 flip=1.40
[00:04:45.931] CHOICE P2 DRAW
[00:04:45.931] SHUFL  deck=BAR cards=16 (discards reshuffled)
[00:04:47.321] DRAW   P2 DB-01 GRS cost=1 air_left=3 flip=1.39
[00:04:50.049] CHOICE P2 DRAW
[00:04:51.449] DRAW   P2 DB-01 GRS cost=1 air_left=2 flip=1.40
[00:04:55.035] CHOICE P2 DRAW
[00:04:56.435] DRAW   P2 DB-02 GRS cost=2 air_left=0 flip=1.40
[00:04:56.435] SURF   P2 forced air_left=0
[00:04:56.435] HOLD   P2 +GRS +GRS +GRS +GRS -> WOL=0 YEL=2 GRS=7 WIR=0 (9/11)
[00:04:56.735] END    P2 a2
[00:04:57.235] MARKET recovery WOL 7->8 YEL 4->5 GRS 5->6 WIR 4->5
[00:04:59.235] ROUND  4 start=P1
[00:05:00.035] TURN   P1
[00:05:15.479] ACT    P1 a1 DIVE ground=MID air=7 (C-01)
[00:05:17.689] DRAW   P1 DM-01 YEL cost=2 air_left=5 flip=1.41
[00:05:19.648] CHOICE P1 DRAW
[00:05:21.048] DRAW   P1 DM-02 WOL cost=2 air_left=3 flip=1.40
[00:05:26.534] CHOICE P1 DRAW
[00:05:27.934] DRAW   P1 DM-02 WOL cost=2 air_left=1 flip=1.40
[00:05:27.934] SFX    air_low start
[00:05:33.107] CHOICE P1 DRAW
[00:05:34.497] DRAW   P1 DM-04 SNG cost=3 air_left=OUT flip=1.39
[00:05:34.497] SFX    blackout_sting
[00:05:34.497] SFX    air_low stop
[00:05:34.497] BLKOUT P1 keep=WOL lose=YEL,WOL
[00:05:34.497] HOLD   P1 +WOL -> WOL=4 YEL=1 GRS=0 WIR=0 (5/8)
[00:05:34.797] END    P1 a1
[00:05:51.931] ACT    P1 a2 DIVE ground=SHA air=7 (C-01)
[00:05:54.121] DRAW   P1 DS-02 GRS cost=1 air_left=6 flip=1.39
[00:05:58.252] CHOICE P1 DRAW
[00:05:59.652] DRAW   P1 DS-01 WIR cost=1 air_left=5 flip=1.40
[00:06:04.638] CHOICE P1 DRAW
[00:06:06.038] DRAW   P1 DS-02 GRS cost=1 air_left=4 flip=1.40
[00:06:10.847] CHOICE P1 DRAW
[00:06:12.257] DRAW   P1 DS-02 GRS cost=1 air_left=3 flip=1.41
[00:06:13.901] CHOICE P1 SURFACE
[00:06:13.901] SURF   P1 air_left=3
[00:06:13.901] HOLD   P1 +GRS +WIR +GRS +GRS -> WOL=4 YEL=1 GRS=3 WIR=1 (9/8)
[00:06:14.201] LIMIT  P1 over by 1 auto_discard=GRS -> WOL=4 YEL=1 GRS=2 WIR=1 (8/8)
[00:06:14.501] END    P1 a2
[00:06:15.301] TURN   P2
[00:06:29.670] ACT    P2 a1 SELL type=GRS qty=7 price=6
[00:06:30.770] SFX    coins
[00:06:30.770] PAY    P2 +$42 cash=54
[00:06:30.770] MARKET GRS 6->5
[00:06:31.070] END    P2 a1
[00:06:42.595] NOTE   QA-2: letting the clock run to check the 15 s warning
[00:07:30.301] TIMER  P2 turn_clock remaining=15.0 warning shown
[00:07:30.301] SFX    turn_warning
[00:07:32.074] ACT    P2 a2 DIVE ground=BAR air=6
[00:07:34.274] DRAW   P2 DB-05 SNG cost=3 air_left=3 flip=1.40
[00:07:38.601] CHOICE P2 DRAW
[00:07:39.991] DRAW   P2 DB-05 SNG cost=3 air_left=0 flip=1.39
[00:07:39.991] SURF   P2 forced air_left=0
[00:07:39.991] HOLD   P2 +0 -> WOL=0 YEL=2 GRS=0 WIR=0 (2/11)
[00:07:40.291] END    P2 a2
[00:07:41.091] TURN   P3
[00:07:41.991] ACT    P3 a1 DIVE ground=BAR air=6
[00:07:44.191] DRAW   P3 DB-04 WOL cost=3 air_left=3 flip=1.40
[00:07:44.591] CHOICE P3 DRAW
[00:07:45.981] DRAW   P3 DB-05 SNG cost=3 air_left=0 flip=1.39
[00:07:45.981] SURF   P3 forced air_left=0
[00:07:45.981] HOLD   P3 +WOL -> WOL=1 YEL=0 GRS=2 WIR=1 (4/8)
[00:07:46.281] END    P3 a1
[00:07:47.181] ACT    P3 a2 DIVE ground=MID air=6
[00:07:49.381] DRAW   P3 DM-03 WOL cost=3 air_left=3 flip=1.40
[00:07:49.781] CHOICE P3 DRAW
[00:07:51.191] DRAW   P3 DM-01 YEL cost=2 air_left=1 flip=1.41
[00:07:51.191] SFX    air_low start
[00:07:51.591] CHOICE P3 DRAW
[00:07:52.981] DRAW   P3 DM-01 YEL cost=2 air_left=OUT flip=1.39
[00:07:52.981] SFX    blackout_sting
[00:07:52.981] SFX    air_low stop
[00:07:52.981] BLKOUT P3 keep=YEL lose=WOL
[00:07:52.981] HOLD   P3 +YEL -> WOL=1 YEL=1 GRS=2 WIR=1 (5/8)
[00:07:53.281] END    P3 a2
[00:07:53.781] MARKET recovery YEL 5->6 WIR 5->6
[00:07:55.781] ROUND  5 start=P2
[00:07:56.581] TURN   P2
[00:08:11.990] ACT    P2 a1 DIVE ground=MID air=6
[00:08:14.200] DRAW   P2 DM-04 SNG cost=3 air_left=3 flip=1.41
[00:08:17.285] CHOICE P2 DRAW
[00:08:18.695] DRAW   P2 DM-03 WOL cost=3 air_left=0 flip=1.41
[00:08:18.695] SURF   P2 forced air_left=0
[00:08:18.695] HOLD   P2 +WOL -> WOL=1 YEL=2 GRS=0 WIR=0 (3/11)
[00:08:18.995] END    P2 a1
[00:08:32.202] ACT    P2 a2 DIVE ground=SHA air=6
[00:08:34.412] DRAW   P2 DS-03 GRS cost=2 air_left=4 flip=1.41
[00:08:38.420] CHOICE P2 DRAW
[00:08:39.820] DRAW   P2 DS-01 WIR cost=1 air_left=3 flip=1.40
[00:08:44.750] CHOICE P2 DRAW
[00:08:46.140] DRAW   P2 DS-01 WIR cost=1 air_left=2 flip=1.39
[00:08:47.384] CHOICE P2 DRAW
[00:08:48.794] DRAW   P2 DS-05 SNG cost=2 air_left=0 flip=1.41
[00:08:48.794] SURF   P2 forced air_left=0
[00:08:48.794] HOLD   P2 +GRS +WIR +WIR -> WOL=1 YEL=2 GRS=1 WIR=2 (6/11)
[00:08:49.094] END    P2 a2
[00:08:49.894] TURN   P3
[00:08:50.794] ACT    P3 a1 ORDER O-12 "Corner Pharmacy"
[00:08:52.394] PAY    P3 +$4 +2 Rep cash=14
[00:08:52.394] ORDERS O-15 O-07 O-01 O-02
[00:08:52.694] END    P3 a1
[00:08:53.594] ACT    P3 a2 DIVE ground=SHA air=6
[00:08:55.804] DRAW   P3 DS-05 SNG cost=2 air_left=4 flip=1.41
[00:08:56.204] CHOICE P3 DRAW
[00:08:57.604] DRAW   P3 DS-04 YEL cost=2 air_left=2 flip=1.40
[00:08:58.004] CHOICE P3 SURFACE
[00:08:58.004] SURF   P3 air_left=2
[00:08:58.004] HOLD   P3 +YEL -> WOL=1 YEL=1 GRS=2 WIR=0 (4/8)
[00:08:58.304] END    P3 a2
[00:08:59.104] TURN   P1
[00:09:18.022] ACT    P1 a1 DIVE ground=MID air=7 (C-01)
[00:09:18.822] SHUFL  deck=MID cards=16 (discards reshuffled)
[00:09:20.232] DRAW   P1 DM-04 SNG cost=3 air_left=4 flip=1.41
[00:09:25.318] CHOICE P1 DRAW
[00:09:26.718] DRAW   P1 DM-02 WOL cost=2 air_left=2 flip=1.40
[00:09:28.549] CHOICE P1 SURFACE
[00:09:28.549] SURF   P1 air_left=2
[00:09:28.549] HOLD   P1 +WOL -> WOL=5 YEL=1 GRS=2 WIR=1 (9/8)
[00:09:28.849] LIMIT  P1 over by 1 auto_discard=WOL -> WOL=4 YEL=1 GRS=2 WIR=1 (8/8)
[00:09:29.149] END    P1 a1
[00:09:34.873] ACT    P1 a2 SELL type=WOL qty=4 price=8
[00:09:35.973] SFX    coins
[00:09:35.973] PAY    P1 +$32 +$2 (C-03) cash=40
[00:09:35.973] MARKET WOL 8->7
[00:09:40.086] NOTE   QA-1: want to keep one back
[00:09:40.086] UNDO   P1 a2 SELL reverted (state restored to start of action)
[00:09:44.630] ACT    P1 a2 SELL type=WOL qty=3 price=8
[00:09:45.730] SFX    coins
[00:09:45.730] PAY    P1 +$24 +$2 (C-03) cash=32
[00:09:45.730] MARKET WOL 8->7
[00:09:46.030] END    P1 a2
[00:09:46.530] MARKET recovery YEL 6->7 GRS 5->6 WIR 6->7
[00:09:48.530] ROUND  6 start=P3
[00:09:49.330] TURN   P3
[00:09:50.230] ACT    P3 a1 DIVE ground=BAR air=6
[00:09:52.430] DRAW   P3 DB-03 YEL cost=2 air_left=4 flip=1.40
[00:09:52.830] CHOICE P3 DRAW
[00:09:54.230] DRAW   P3 DB-02 GRS cost=2 air_left=2 flip=1.40
[00:09:54.630] CHOICE P3 DRAW
[00:09:56.040] DRAW   P3 DB-04 WOL cost=3 air_left=OUT flip=1.41
[00:09:56.040] SFX    blackout_sting
[00:09:56.040] BLKOUT P3 keep=GRS lose=YEL
[00:09:56.040] HOLD   P3 +GRS -> WOL=1 YEL=1 GRS=3 WIR=0 (5/8)
[00:09:56.340] END    P3 a1
[00:09:57.240] ACT    P3 a2 DIVE ground=SHA air=6
[00:09:59.450] DRAW   P3 DS-03 GRS cost=2 air_left=4 flip=1.41
[00:09:59.850] CHOICE P3 DRAW
[00:10:01.240] DRAW   P3 DS-01 WIR cost=1 air_left=3 flip=1.39
[00:10:01.640] CHOICE P3 DRAW
[00:10:03.040] DRAW   P3 DS-04 YEL cost=2 air_left=1 flip=1.40
[00:10:03.040] SFX    air_low start
[00:10:03.440] CHOICE P3 SURFACE
[00:10:03.440] SFX    air_low stop
[00:10:03.440] SURF   P3 air_left=1
[00:10:03.440] HOLD   P3 +GRS +WIR +YEL -> WOL=1 YEL=2 GRS=4 WIR=1 (8/8)
[00:10:03.740] END    P3 a2
[00:10:04.540] TURN   P1
[00:10:21.968] ACT    P1 a1 DIVE ground=SHA air=7 (C-01)
[00:10:22.768] SHUFL  deck=SHA cards=16 (discards reshuffled)
[00:10:24.158] DRAW   P1 DS-01 WIR cost=1 air_left=6 flip=1.39
[00:10:29.072] CHOICE P1 DRAW
[00:10:30.462] DRAW   P1 DS-04 YEL cost=2 air_left=4 flip=1.39
[00:10:31.691] CHOICE P1 DRAW
[00:10:33.091] DRAW   P1 DS-03 GRS cost=2 air_left=2 flip=1.40
[00:10:38.277] CHOICE P1 SURFACE
[00:10:38.277] SURF   P1 air_left=2
[00:10:38.277] HOLD   P1 +WIR +YEL +GRS -> WOL=1 YEL=2 GRS=3 WIR=2 (8/8)
[00:10:38.577] END    P1 a1
[00:10:55.717] ACT    P1 a2 ORDER O-02 "Car Barn, Tampa"
[00:10:57.317] PAY    P1 +$7 +3 Rep cash=39
[00:10:57.317] ORDERS O-15 O-07 O-01 O-18
[00:10:57.617] END    P1 a2
[00:10:58.417] TURN   P2
[00:11:04.561] ACT    P2 a1 ORDER O-18 "World's Fair Exhibit"
[00:11:06.161] PAY    P2 +$9 +7 Rep cash=63
[00:11:06.161] ORDERS O-15 O-07 O-01 O-04
[00:11:06.461] END    P2 a1
[00:11:24.141] ACT    P2 a2 SELL type=YEL qty=1 price=7
[00:11:25.241] SFX    coins
[00:11:25.241] PAY    P2 +$7 cash=70
[00:11:25.241] MARKET YEL 7->6
[00:11:25.541] END    P2 a2
[00:11:26.041] MARKET recovery WOL 7->8 GRS 6->7 WIR 7->8
[00:11:27.241] SCORE  P1 orders=10 (2 filled) medal=2 crew=2 cash=$39->8 total=22
[00:11:28.441] SCORE  P2 orders=7 (1 filled) medal=0 crew=1 cash=$70->14 total=22
[00:11:29.641] SCORE  P3 orders=6 (2 filled) medal=2 crew=1 cash=$14->3 total=12
[00:11:29.641] RESULT winner=P1 tiebreak=orders_filled
[00:11:29.641] MATCH  end
```

## perf\_capture\_b0.9.4.csv

[Open the file](inputs/perf_capture_b0.9.4.csv) · CSV table, 27 KB

| device | tier | os | scene | run | t\_s | frames | frame\_ms\_avg | frames\_over\_33ms | frames\_over\_50ms | draw\_calls | mem\_mb | load\_s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| iPad (9th gen) | A | iPadOS 26.4 | cold\_load | 1 |   |   |   |   |   |   |   | 5.6 |
| iPad (9th gen) | A | iPadOS 26.4 | cold\_load | 2 |   |   |   |   |   |   |   | 5.5 |
| iPad (9th gen) | A | iPadOS 26.4 | cold\_load | 3 |   |   |   |   |   |   |   | 5.6 |
| iPad (9th gen) | A | iPadOS 26.4 | cold\_load | 4 |   |   |   |   |   |   |   | 5.7 |
| iPad (9th gen) | A | iPadOS 26.4 | cold\_load | 5 |   |   |   |   |   |   |   | 5.3 |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 0 | 299 | 10.8 | 0 | 0 | 190 | 403 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 5 | 299 | 10.8 | 0 | 0 | 180 | 399 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 10 | 299 | 11.1 | 1 | 0 | 181 | 403 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 15 | 299 | 11.1 | 0 | 0 | 182 | 400 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 20 | 299 | 11.3 | 0 | 0 | 180 | 403 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 25 | 299 | 11.3 | 1 | 0 | 186 | 399 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 30 | 299 | 11.3 | 1 | 0 | 192 | 400 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 35 | 299 | 11.2 | 0 | 0 | 196 | 405 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 40 | 299 | 11.4 | 1 | 0 | 197 | 404 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 45 | 299 | 10.9 | 1 | 0 | 181 | 403 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 50 | 299 | 10.8 | 0 | 0 | 196 | 402 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 55 | 299 | 11.4 | 0 | 0 | 193 | 401 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 60 | 299 | 11.0 | 0 | 0 | 186 | 399 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 65 | 299 | 11.3 | 0 | 0 | 189 | 404 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 70 | 299 | 11.2 | 0 | 0 | 181 | 399 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 75 | 299 | 11.2 | 0 | 0 | 189 | 400 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 80 | 299 | 11.6 | 0 | 0 | 181 | 405 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 85 | 299 | 11.3 | 0 | 0 | 189 | 401 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 90 | 299 | 11.4 | 0 | 0 | 197 | 405 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 95 | 299 | 11.2 | 0 | 0 | 187 | 402 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 100 | 299 | 11.4 | 1 | 0 | 188 | 404 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 105 | 299 | 11.3 | 0 | 0 | 193 | 401 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 110 | 299 | 11.4 | 0 | 0 | 190 | 399 |   |
| iPad (9th gen) | A | iPadOS 26.4 | table | 1 | 115 | 299 | 11.6 | 0 | 0 | 182 | 402 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 0 | 299 | 13.4 | 0 | 0 | 607 | 426 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 5 | 299 | 13.6 | 0 | 0 | 618 | 421 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 10 | 299 | 13.5 | 0 | 0 | 611 | 422 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 15 | 299 | 14.3 | 0 | 0 | 611 | 426 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 20 | 299 | 13.8 | 0 | 0 | 615 | 422 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 25 | 299 | 13.5 | 0 | 0 | 610 | 426 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 30 | 299 | 13.6 | 0 | 0 | 621 | 422 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 35 | 299 | 13.6 | 1 | 0 | 616 | 425 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 40 | 299 | 13.8 | 0 | 0 | 607 | 426 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 45 | 299 | 14.3 | 0 | 0 | 604 | 424 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 50 | 299 | 14.3 | 0 | 0 | 620 | 424 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 55 | 299 | 13.8 | 0 | 0 | 618 | 426 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 60 | 299 | 13.8 | 0 | 0 | 609 | 424 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 65 | 299 | 13.5 | 0 | 0 | 604 | 421 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 70 | 299 | 13.3 | 0 | 0 | 606 | 423 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 75 | 299 | 14.0 | 1 | 0 | 609 | 425 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 80 | 299 | 13.8 | 0 | 0 | 614 | 425 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 85 | 299 | 13.7 | 1 | 0 | 618 | 424 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 90 | 299 | 13.9 | 0 | 0 | 607 | 421 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 95 | 299 | 14.2 | 0 | 0 | 618 | 427 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 100 | 299 | 14.1 | 0 | 0 | 609 | 425 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 105 | 299 | 13.7 | 0 | 0 | 603 | 427 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 110 | 299 | 13.9 | 0 | 0 | 605 | 426 |   |
| iPad (9th gen) | A | iPadOS 26.4 | dive | 1 | 115 | 299 | 14.3 | 0 | 0 | 608 | 423 |   |
| iPad (9th gen) | A | iPadOS 26.4 | sell | 1 | 0 | 299 | 10.8 | 0 | 0 | 171 | 406 |   |
| iPad (9th gen) | A | iPadOS 26.4 | sell | 1 | 5 | 299 | 10.7 | 0 | 0 | 161 | 410 |   |
| iPad (9th gen) | A | iPadOS 26.4 | sell | 1 | 10 | 299 | 10.4 | 0 | 0 | 162 | 405 |   |
| iPad (9th gen) | A | iPadOS 26.4 | sell | 1 | 15 | 299 | 10.6 | 0 | 0 | 155 | 404 |   |
| iPad (9th gen) | A | iPadOS 26.4 | sell | 1 | 20 | 299 | 10.8 | 0 | 0 | 161 | 409 |   |
| iPad (9th gen) | A | iPadOS 26.4 | sell | 1 | 25 | 299 | 10.7 | 0 | 0 | 166 | 406 |   |

… (397 more rows in the original file)

## screen\_captures\_b0.9.4.pdf

[Open the file](inputs/screen_captures_b0.9.4.pdf) · PDF, 847 KB

```
--- page 1 of 5 ---
SC-01   Table
match 2117-0043   |   03:42   |   round 3, QA-1, start of turn   |   Galaxy Tab A8
Captured on the 1920 x 1080 reference canvas and embedded at full size (2 px = 1 pt on this page).   Build 0.9.4 (2117), 17 Aug 2026

--- page 2 of 5 ---
SC-02   Dive
match 2117-0043   |   04:55   |   round 3, QA-2, a2   |   Galaxy Tab A8
Captured on the 1920 x 1080 reference canvas and embedded at full size (2 px = 1 pt on this page).   Build 0.9.4 (2117), 17 Aug 2026

--- page 3 of 5 ---
SC-03   Sell dialog
match 2117-0043   |   06:29   |   round 4, QA-2, a1   |   Galaxy Tab A8
Captured on the 1920 x 1080 reference canvas and embedded at full size (2 px = 1 pt on this page).   Build 0.9.4 (2117), 17 Aug 2026

--- page 4 of 5 ---
SC-04   Crew panel
match 2117-0043   |   01:57   |   round 2, QA-2, a1   |   Galaxy Tab A8
Captured on the 1920 x 1080 reference canvas and embedded at full size (2 px = 1 pt on this page).   Build 0.9.4 (2117), 17 Aug 2026

--- page 5 of 5 ---
SC-05   Final Reckoning
match 2117-0043   |   11:29   |   end of match   |   Galaxy Tab A8
Captured on the 1920 x 1080 reference canvas and embedded at full size (2 px = 1 pt on this page).   Build 0.9.4 (2117), 17 Aug 2026
```

## sponge\_docks\_rulebook\_2nd\_printing.pdf

[Open the file](inputs/sponge_docks_rulebook_2nd_printing.pdf) · PDF, 82 KB

```
--- page 1 of 2 ---
SPONGE DOCKS
A game of sponge boats and nerve on the Gulf coast
Rulebook      2–4 players      Ages 10+      45 minutes
SPONGE DOCKS  |  Rulebook, second printing
1
1 The game
The Gulf coast, 1926. Your boat works the sponge beds
and sells its catch at the Exchange on the docks. Send your
diver down for sponges, but watch the air: a greedy diver
blacks out and loses most of the dive. Sell while the price is
good, fill Orders for the big buyers, and hire a crew that
suits the way you work.
After six rounds, the player with the most Rep (reputation)
wins.
2 In the box
• 48 Dive cards in three decks of 16: the Shallows, the
Bar and the Middle Grounds
• 18 Order cards
• 10 Crew cards
• 1 Exchange board and 4 price markers
• 4 boat mats, 1 Start flag
• 120 sponge tokens in four types
• Money in $1, $5 and $10
Wool
Yellow
Grass
Wire
Snag
Four sponge types are traded. A Snag is a Dive card that
costs Air and gives nothing.
3 Setup
1. Put the price markers on the Exchange board at their
starting prices: Wool $5, Yellow $4, Grass $3, Wire $2.
2. Shuffle each Dive deck and put it on its ground.
3. Shuffle the Orders and turn up four. Shuffle the Crew
and turn up three.
4. Each player takes a boat mat and $4.
5. The player who last swam in salt water takes the Start
flag.
$1
$2
$3
$4
$5
$6
$7
$8
●
●
●
●
The Exchange board at the start of the game
Cash, holds, Crew and filled Orders are public. Any player
may look at them and count them at any time. Players may
also count the cards left in a Dive deck and look through
its discards.
4 Rounds and turns
The game lasts six rounds. In each round, beginning with
the holder of the Start flag and going to the left, each
player takes one turn. On your turn take two actions. They
may be the same action twice.
• Dive for sponges (section 5)
• Sell sponges of one type (section 6)
• Fill an Order (section 7)
• Hire one Crew card (section 8)
• Work the Docks (section 9)
5 Dive
Choose a ground. You have 6 Air for this Dive. Turn over
the top card of that deck and pay its Air cost. Then decide:
draw another card, or surface.
5.1 Surfacing
When you surface, put every sponge you revealed into
your hold. If your Air is exactly 0 you are safe, but you
must surface at once.
5.2 Blackout
If a card costs more Air than you have left, your diver
blacks out. The Dive ends. You keep only the first sponge
you revealed on this Dive and lose all the others. The card
that caused the Blackout is never kept. If you had revealed
no sponge before it, you get nothing.

--- page 2 of 2 ---
SPONGE DOCKS  |  Rulebook, second printing
2
Example. Blue dives in the Middle Grounds and reveals
Yellow (2 Air), then Wool (2 Air). She has 2 Air left and
draws again: Wool, 3 Air. Blackout. She keeps the Yellow,
her first sponge, and loses the Wool.
5.3 Hold limit
Your hold carries 8 sponges. If you have more at the end of
a Dive, discard down to 8 at once. You choose which
sponges go, from the new ones or the old ones.
5.4 Discards
Put all the cards from the Dive on that deck’s discard pile.
When a deck is empty and a card is needed, shuffle its
discards to make a new deck. Cards already drawn on the
current Dive stay out.
6 Sell
Choose one type and sell any number of sponges of that
type. Every sponge in the sale pays the price shown when
the action begins. Then move that price marker down $1
for each sponge sold. The price never goes below $1.
Example. Wool is at $7. Red sells 3 Wool and takes $21.
The Wool marker moves down three spaces, to $4. If Red
had sold one at a time, in three actions, the sponges
would have paid $7, $6 and $5.
7 Fill an Order
Choose a face-up Order and hand in all the sponges it
shows. Take the cash and keep the card: it is worth its Rep
at the end of the game. Turn up a new Order at once.
8 Hire Crew
Pay the cost of a face-up Crew card and put it beside your
mat. Its ability works from now on. Turn up a new Crew
card at once. You may have at most three Crew, and you
may not dismiss them.
8.1 Notes on some Crew
• The Tender. The extra Air is for your first Dive in each
round only. A second Dive in the same round is made
with your normal Air.
• The Lifeline Man. Your first two sponges are the first
two you revealed.
• The Auctioneer. The $2 is paid once for the action, not
for each sponge.
• The Grader. You may use this once in every round.
• The Deckhand. The limit is 11 in place of 8, not 8 plus
11.
9 Work the Docks
Take $2 from the bank.
10 End of the round
1. Each sponge type that nobody sold this round goes up
$1, to a maximum of $8. Sponges handed in for Orders
do not count as sold.
2. Pass the Start flag to the left.
11 End of the game
After the sixth round, add up your Rep:
From
Rep
Orders
The Rep on each Order you filled
Exchange Medal
4 to the player with the most Orders
filled. If players tie for most, each of
them scores 2 instead.
Crew
The Rep on each Crew card you hired
Cash
1 for every full $5. Money left over
scores nothing.
Sponges in your
hold
0
Example. Green ends with $24. That is four full sets of
$5, so she scores 4 Rep for cash.
The player with the most Rep wins. If there is a tie, the tied
player with the most Orders filled wins. If there is still a tie,
the tied player with the most cash wins.
Turn summary
Two actions: Dive, Sell, Fill an Order, Hire, Work the Docks.
Dive: 6 Air. Exactly 0: surface. Below 0: keep the first sponge
only.
Sell: one type, price down $1 a sponge.
Round end: unsold types up $1. Pass the flag.
SPONGE DOCKS HH-012. Second printing, March 2024.
Game design: Kevin Guzman. Development: Ebony Nguyen.
Publisher: Julia Little.
Heron & Hatch Games, Orlando, Florida.
rules@heronhatchgames.com
```
