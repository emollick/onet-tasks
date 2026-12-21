# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Estimates\_Rescue\_May14.xlsx

[Open the file](inputs/Estimates_Rescue_May14.xlsx) · Excel workbook, 8 KB

**Sheet: Comment estimates**

| Comment | Change | Eng points | Level design days | UI/VFX days | Notes |
|---|---|---|---|---|---|
| C-01 | Rescue cost 30 to 15 | 1 | 0 | 0 | One number. Any value costs the same. |
| C-02 | Split screen | 34 | 10 | 6 | And I don't think Switch holds frame rate. |
| C-03 | Timed return from the bubble | 3 | 0 | 0.5 | Timer length and hearts on return are both data, pick what you like. Comes back next to the partner. |
| C-04 | Playable bubble ("wisp") | 13 | 2 | 4 | New player state. Add 2 if C-03 goes in as well, they fight over the same code. |
| C-05 | New bubble art and squeaks | 0 | 0 | 2 |   |
| C-06 | Twin-wick posts back to single wick | 0 | 5 | 0 | Madison's number. 10 posts plus re-timing. |
| C-07 | Scan a figure to rescue | 5 | 0 | 1 | Scanning itself works already. |
| C-08 | Popseed doesn't hurt partner | 1 | 0 | 0 | Flag. |
| C-09 | Shine Board crown and streaks | 2 | 0 | 1 |   |
| C-10 | Kindling per player | 8 | 1 | 0.5 | Trigger and effects both tracked per player. Needs separate damage tables. |
| C-11 | Faster red edge | 1 | 0 | 0 | Number. |
| C-12 | "Restart from last post" in pause menu | 2 | 0 | 0.5 |   |
| C-13 | Hearts back on Rescue | 1 | 0 | 0 | One number. 1, 2 or 3, same cost. |
| C-14 | Centre the glow between the two players | 3 | 0 | 1 | Lantern still sits in somebody's hand for the beam and the Rescue. |
| C-15 | Sparks per Rescue 10 to 20 | 1 | 0 | 0 | One number. |
| C-16 | Skip R5 for Rescue | 0 | 0 | 0 |   |

**Sheet: Rate card**

| If you want something not on the list | Eng points | UI/VFX days | Notes |
|---|---|---|---|
| Change one number, or flip a flag that's already in | 1 | 0 | Each |
| Change what triggers a system we already have | 2 | 0 | What it does when it fires stays as is |
| Re-map one control scheme, verbs stay the same or fewer | 3 | 0.5 | Includes button prompts for that scheme |
| Re-time or swap a screen effect | 1 | 0.5 |   |
| New prompt or HUD state | 1 | 0.5 |   |
| Change a results screen layout | 2 | 1 |   |
| New verb for a player | 8 | 2 |   |
| New player state | 8 to 13 | 4 | Depends |

**Sheet: What's left**

| Who | Points before lock, May 21 to June 12 | Already promised elsewhere | Left for Rescue |
|---|---|---|---|
| Tyrone | 12 | 9 | 3 |
| Gameplay eng 2 | 16 | 8 | 8 |
| Gameplay eng 3 | 16 | 9 | 7 |
| UI eng | 10 | 8 | 2 |
| Total | 54 | 34 | 20 |
| 20 is the ceiling. No overtime this time, Terrence and I agreed. |   |   |   |
| R5 build is cut Friday May 29. Assume no more than 12 of the 20 are in by then. |   |   |   |
| Level design has 6 days for Rescue before lock, UI/VFX has 5. |   |   |   |
| After June 12 it's bugs only until the November 10 release. |   |   |   |

## Level\_Kit\_r12.xlsx

[Open the file](inputs/Level_Kit_r12.xlsx) · Excel workbook, 10 KB

**Sheet: Segments**

| Segment | Name | Target time (s) | Gate | Post at end | Glowcaps before gate | Glowcaps after gate | Enemies | Notes |
|---|---|---|---|---|---|---|---|---|
| 1-01 | Doorstep | 85 |   | LP-1 | 2 | 0 | Bramblenip, Gritmoth, Thistlejack | Tutorial. Lantern pick-up. |
| 1-02 | Hedge Gate | 105 | SW-1 | LP-1 | 2 | 1 | Bramblenip, Gritmoth, Thistlejack |   |
| 1-03 | Bramble Run | 120 |   | LP-1 | 2 | 0 | Bramblenip, Gritmoth, Thistlejack |   |
| 1-04 | Old Orchard Wall | 125 | BL-2 | LP-1 | 1 | 1 | Bramblenip, Gritmoth, Thistlejack | Ladder round the left side added in r11, so the ledge can be skipped by one player |
| 1-05 | Mill Race | 130 | CB-1 | LP-1 | 2 | 1 | Bramblenip, Gritmoth, Thistlejack |   |
| 1-06 | Flour Loft | 120 | TP-2s | LP-1 | 1 | 1 | Bramblenip, Gritmoth, Thistlejack |   |
| 1-07 | Waterwheel | 140 | TP-2 | LP-1 | 2 | 1 | Bramblenip, Gritmoth, Thistlejack |   |
| 1-08 | Miller Moth | 150 | SW-1 | LP-1 | 3 | 0 | Bramblenip, Gritmoth, Thistlejack; Miller Moth | Chapter boss |
| 2-01 | Reed Beds | 120 |   | LP-1 | 2 | 0 | Mudgrub, Reedling, Lampeel |   |
| 2-02 | Stepping Stones | 135 | TP-2 | LP-1 | 1 | 1 | Mudgrub, Reedling, Lampeel |   |
| 2-03 | Heron Steps | 130 | SW-1 | LP-2 | 1 | 1 | Mudgrub, Reedling, Lampeel | First twin-wick post. Short text prompt |
| 2-04 | Sunk Lane | 125 |   | LP-2 | 2 | 0 | Mudgrub, Reedling, Lampeel |   |
| 2-05 | Eel Weir | 150 | HD-2 | LP-1 | 2 | 1 | Mudgrub, Reedling, Lampeel; Weir Eel | Mid-boss before the door |
| 2-06 | Tall Willows | 140 | BL-2 | LP-2 | 1 | 1 | Mudgrub, Reedling, Lampeel | Ladder request declined, sightline to the windmill |
| 2-07 | Barge Yard | 130 | CB-1 | LP-1 | 2 | 1 | Mudgrub, Reedling, Lampeel |   |
| 2-08 | Crane House | 145 | RC-2 | LP-1 | 1 | 2 | Mudgrub, Reedling, Lampeel |   |
| 2-09 | Night Market | 135 |   | LP-2 | 2 | 0 | Mudgrub, Reedling, Lampeel |   |
| 2-10 | Bell Tower | 170 | TP-2 | LP-2 | 2 | 1 | Mudgrub, Reedling, Lampeel; Bell Crow | Chapter boss above the plates |
| 3-01 | Frost Stair | 130 | SW-1 | LP-1 | 2 | 0 | Frostnip, Cinderling, Lampeel |   |
| 3-02 | Glass Pond | 140 | BL-2 | LP-2 | 1 | 1 | Frostnip, Cinderling, Lampeel |   |
| 3-03 | Snow Tunnels | 135 |   | LP-2 | 2 | 0 | Frostnip, Cinderling, Lampeel |   |
| 3-04 | Signal Box | 140 | TP-2 | LP-1 | 1 | 1 | Frostnip, Cinderling, Lampeel |   |
| 3-05 | Coal Yard | 135 | TP-2s | LP-1 | 2 | 0 | Frostnip, Cinderling, Lampeel |   |
| 3-06 | Engine Shed | 150 | HD-2 | LP-2 | 1 | 2 | Frostnip, Cinderling, Lampeel; Boiler Wasp |   |
| 3-07 | Long Viaduct | 145 |   | LP-1 | 2 | 0 | Frostnip, Cinderling, Lampeel | Wind. Camera pulls back 3 m |
| 3-08 | Winding House | 150 | RC-2 | LP-2 | 1 | 1 | Frostnip, Cinderling, Lampeel |   |
| 3-09 | Star Deck | 140 | SW-1 | LP-2 | 2 | 1 | Frostnip, Cinderling, Lampeel |   |
| 3-10 | The Long Dusk | 190 | HD-2 | LP-1 | 3 | 1 | Frostnip, Cinderling, Lampeel; The Snuffer | Final boss is behind the door |

**Sheet: Interactables**

| Code | Piece | Players needed | How it works |
|---|---|---|---|
| LP-1 | Lantern post, single wick | 1 | Hold interact 1 s. Refills Light to 100 and becomes the restart point. Lights once, then it's done. |
| LP-2 | Lantern post, twin wick | 2 | Both hold interact at the same time for 1 s. Otherwise same as LP-1. |
| SW-1 | Lever | 1 | Opens a gate for good. |
| CB-1 | Crate bridge | 1 | Push the crate, walk over. |
| TP-2 | Twin plates | 2 | Both plates held down together. Gate stays open after. |
| TP-2s | Twin plates with push stone | 1 | Push the stone onto one plate, stand on the other. Two players is just quicker. |
| BL-2 | Boost ledge | 2 | One crouches, one climbs, then drops a rope for the other. |
| HD-2 | Heavy door | 2 | Both push. Closes behind the pair. |
| RC-2 | Rope crank | 2 | One cranks, one rides, then swap. |
| GC | Glowcap | 1 | +10 Light. Stays picked until the pair restarts from a post. |
| VD | Void / deep water |   | Instant down, whatever hearts you had. |

**Sheet: Combat**

| Thing | Who it hits | Hearts | Notes |
|---|---|---|---|
| Any enemy hit, target inside the glow | Player | 1 |   |
| Any enemy hit, target outside the glow | Player | 2 |   |
| Popseed | Enemy | 2 | Thrown. Back in hand after 1 s, never runs out. |
| Popseed | Partner | 1 | Same splash. Kept from the first prototype, people find it funny. |
| Flare (goes off on a Rescue) | Enemy | 0 | Stuns everything within 6 m for 4 s, bosses included. |
| Beam | Enemy | 0 | Slows. Uses 2 Light a second while held. Also shows hidden ink. |
| Void / deep water | Player | all |   |

**Sheet: Read me**

- Level kit r12, May 6. Owner: Madison Payne. Covers Chapters 1 to 3, 28 segments.
- Every segment is one way. A door shuts or you drop down, so there's no walking back to an earlier post.
- Enemies don't come back once beaten, unless the pair restarts.
- A bubbled player can't hold a wick, stand on a plate, push, crank, climb or be boosted. The bubble just follows.
- Solo play swaps every 2-player piece for its 1-player version when the level loads. It can't be switched part-way through.
- r10 (March 12): twin-wick posts added in Ch. 2 and 3, were all single wick. People liked lighting them together. r11 (April 1): ladder added at 1-04. r12: Ch. 3 target times, Viaduct camera.

## Playtest\_observer\_notes.docx

[Open the file](inputs/Playtest_observer_notes.docx) · Word document, 39 KB

Wickfolk, Twin Falls playlab. Thuy Crawford, typed up May 11, 2026.  
Things I saw or heard, with the clock where I caught it. Not every session, I was on the desk for some. Numbers are in the log, who's who is in the roster.

#### R3, April 7 to 10

**101** Dad, 38, and daughter, 6. Laughing at the squeak for the first few. 36 min, she goes down in front of the two-wick post. Dad tries the post by himself, tries ZR, walks back and forth. She stops squeaking after about half a minute. Dad: "Is it broken?" Walks off the edge, says "let's try that again."

**103** Friends, 14 and 15. Loud, happy. Took the eel five goes. Said at the end it got easier and they were a bit annoyed about it.

**104** Mom and son, 8. He runs at things, she hangs back with the lantern. Most of his hits he's out in the dark. 33 min, bubbled at the plates, nothing left to spend. Three minutes of this. He's lying on the carpet by the end of it.

**105** Brothers, 12 and 7. Older one is off the front of the screen the whole time. Little one keeps getting popped forward, lands in a fight. "WAIT." Shine Board: older one reads out "Most Bubbled" and points. Little one goes quiet.

**106** Dad, 44, son, 9. 20 min, dad goes down at the waterwheel, son gets him out. Son stands up on the couch. Told the story to his mom in the lobby, twice.

**107** Mom said Dad could have a go, so it's Dad, 36, and daughter, 6. 27 min, moth fight, dad's in the bubble, she gets to him and holds the button. Screams. High five. Three seconds later she's down herself, and then it's a long wait. She still talks about the first bit.

**109** Grandma, 66, and grandson, 7. He rescued her twice, very proud. At 38 min she's bubbled at the second post with two wicks and he's on his own. Runs round the post. Holds the button. Asks her what to do, she doesn't know. He came to find me. I said have a think. He jumped in the water by accident and it came back.

**110** Mom, 40, son, 8. He got her out at 39 min and they both yelled.

**112** Mom, 34, son, 5. By 25 min he's put the controller on the table and is watching. Picks it up when she says "you're back." Down again quickly. 39 min, stuck at the two wicks, over three minutes. I checked with Mom if they wanted to stop.

**113** Siblings, 6 and 11. The 6 year old got her brother out at 36 min. Big grin. Five minutes later she's in the bubble at the two wicks and he's throwing seeds at the post.

**114** Brothers, 13 and 14. Stuck at two wicks with 34 on the meter. Worked out in a minute or so that one of them had to jump off. "That's so dumb." Laughed.

**115** Mom, 39, daughter, 7. At the waterwheel plates from 19 min to nearly 24. Daughter asked for a snack. Mom said sorry to her.

#### R4, May 5 to 8

**201** Two from the HS club. From about 14 min they blow each other up just before each post and Rescue straight away. Me: what are you doing? "It's going to fill up anyway."

**203** HS club. Hardly touch Warm Up once they've spotted the other way. "Why would you?"

**204** Dad, 42, son, 7. Son gets him out at 36:45 and does a lap of the room. Twenty seconds later son's down, 24 on the meter, two wicks. Two minutes. "We were doing so good."

**205** HS club. One of them keeps count of Sparks out loud. Pops his friend three times in a row at one post. Both bought hats in the hub after Chapter 1.

**206** Sisters, 10 and 5. Big one holds the lantern, little one's behind her in the dark most of the time. Asks for it, gets it for a minute.

**208** Mom, 36, son, 8. Good pair, they talk all the time. He got her out at 19 min, dance on the rug. Shine Board, he says "why am I second, I saved you."

**209** HS club. Very good, very fast. Asked if there's a hard mode.

**211** Grandpa, 61, granddaughter, 6. 27 min, moth fight, Grandpa's in the bubble and she can't find ZR. He's leaning over to show her when she gets hit too and it all restarts. Squeaks stopped being funny around 15 min. Grandpa looked away from the screen when it was flashing, said it was hard on the eyes.

**213** HS club. 29 Rescues. I don't think either of them was ever in trouble.

**214** Dad, 33, son, 5. Down, up, down, up. Dad is playing a different game from him, really, dad's having a great time.

**216** Siblings, 12 and 8. She got him out in the moth fight. Later she's in the bubble in the Reed Beds for over three minutes while he looks for glowcaps. Then stuck at the plates after that.

**217** Couple, mid 30s. Played it for the puzzles. Never noticed the red edge at all.

**219** Mom, 40, son, 7. Wanted to hold the lantern. At the plates with 25 on the meter, Mom said "do I have to die?" and then did.

#### General

- First ten minutes look the same for everybody. They split apart after that.

- When I asked the kids what happened in the game, the ones who'd done a Rescue told me about the Rescue. The others told me about the lantern or the frog.

- Several grown-ups said sorry to their kid. I haven't seen that on another game.

## RE\_Wickfolk\_box\_copy\_and\_one\_idea.eml

[Open the file](inputs/RE_Wickfolk_box_copy_and_one_idea.eml) · email, 2 KB

```
From: Deborah McCoy <deborah.mccoy@tollivertoys.com>
To: Ravi Moreno <ravi.moreno@tollivertoys.com>
Cc: Julia Castro <julia.castro@tollivertoys.com>, Terrence Stone <terrence.stone@tollivertoys.com>
Date: Thu, 14 May 2026 10:26:41 -0600
Subject: RE: Wickfolk box copy + one idea

Hi Ravi,

Box went to the printer April 24 and the first run is 410,000, so what's on it is on it. The back says:

  SHARE ONE LANTERN. One light, two heroes!
  RESCUE YOUR PARTNER with the power of the lantern!
  2 players, 1 couch. Play with one Joy-Con each!

As long as all three are true in the game on November 10 we're good. How it works inside is up to you lot.

Now the idea. The two-pack figures hit shelves September 28 and retail keeps asking what the second figure does in the game. Right now the answer is a hat. What if scanning your second figure pops your partner out of the bubble on the spot, no light needed? Every parent on that couch would get it in two seconds. We'd put a line on the two-pack sticker ("Never get stuck in the bubble!"), and stickers don't print until July so there's time.

I know you all have feelings about selling things inside the game. This isn't in the game, it's on the shelf. Tell me if I'm wrong.

Deborah

Deborah McCoy
Brand Manager, Wickfolk
Tolliver Toys, Twin Falls

On Wed, May 13, 2026 at 4:12 PM Ravi Moreno wrote:
> Hi Deborah, I'm locking the Rescue feature next month and want to be
> sure I don't break anything on the packaging. Can you send me the
> final wording? Thanks! Ravi
```

## Rescue\_Spec\_v0.7.docx

[Open the file](inputs/Rescue_Spec_v0.7.docx) · Word document, 274 KB

Wickfolk: The Long Dusk. Feature spec WF-FS-014, v0.7, May 13, 2026  
Owner: Ravi Moreno. Status: in review, locks June 12

#### 1. What this is

Two players, one lantern. The lantern's Light keeps you safe, heals you, powers the beam and brings your partner back when they go down. Because it's one meter for both of you, every use is a small decision you make together. That's the heart of the feature, and the Rescue is its big moment: partner's in a bubble, you hold the lantern up, it flares, everyone cheers.

Goal: families tell each other stories about the time one of them saved the other.

#### 2. Where we are after R4

The only thing we changed in this feature between R3 (build 0.41, April) and R4 (build 0.43, May) was the Rescue cost, 40 Light down to 30.

| **Average per session**                       | **R3, cost 40** | **R4, cost 30** |
|-----------------------------------------------|-----------------|-----------------|
| Share of the session with someone in a bubble | 23%             | 16%             |
| Rescues                                       | 12.5            | 18.0            |
| Fun score (1 to 5)                            | 3.8             | 4.2             |
| Kids' smileys (1 to 5)                        | 4.6             | 4.8             |

Less time down, more helping, more fun. I want to keep going the same way and take the cost to 15 (see 4.3). After that I think the feature is done apart from art.

#### 3. The lantern

##### 3.1 The meter

Light runs from 0 to 100 and is shared. It only goes down when somebody spends it.

##### 3.2 Spending Light

| **Use** | **Cost**   | **Time**        | **What you get**                                          |
|---------|------------|-----------------|-----------------------------------------------------------|
| Rescue  | 30         | hold 2 s        | Partner back with 3 hearts, 3 s of no damage, and a Flare |
| Warm Up | 15         | hold 3 s        | 1 heart back, for yourself                                |
| Beam    | 2 a second | as long as held | Slows enemies, shows hidden ink                           |

##### 3.3 Getting it back

- Lantern posts fill it to 100, however much was left. One at the end of every segment. Lighting it also sets the restart point.

- Glowcaps give 10. There are two to four in a segment.

- Nothing else. No trickle over time, we tried it and people stood still waiting.

##### 3.4 Glow

The lantern throws a circle of glow round whoever is holding it. Inside it, an enemy hit costs 1 heart. Outside it, 2. The circle shrinks as Light drops, so spending it has a price.

| **Light** | **Glow radius** | **Ring colour** |
|-----------|-----------------|-----------------|
| 60 to 100 | 12 m            | Green           |
| 30 to 59  | 9 m             | Amber           |
| 0 to 29   | 6 m             | Red             |

##### 3.5 Holding it

One player holds the lantern. Tap L to pass it across at any distance. If the holder goes down it hops to the partner. Either player can Warm Up or Rescue, the beam belongs to the holder.

(picture)

#### 4. Going down and coming back

##### 4.1 Hearts

Each player has 3 hearts. At 0 you go into a bubble. Falling into the void puts you straight in, whatever you had. Damage numbers are in Madison's level kit.

##### 4.2 The bubble

The bubble bobs along about 3 m behind your partner. You can't move, fight or interact from inside it. A makes a squeak, which the kids love. There's no limit on how long you're in there. You come out when your partner Rescues you or the pair restarts.

##### 4.3 Rescue

- Stand within 2 m of the bubble and hold ZR for 2 seconds. Costs 30 Light. Proposed: 15.

- Partner comes back with all 3 hearts and can't be hurt for 3 seconds.

- The lantern Flares: everything within 6 m is stunned for 4 seconds. This is the cheer moment.

- The rescuer gets 10 Sparks.

- If there's less Light than the Rescue costs, the prompt greys out. The pair carries on together until they find more.

##### 4.4 Restart

If the second player goes down while the first is in a bubble, the pair restarts from the last lit post with Light at 100 and 3 hearts each.

(picture)

#### 5. Camera and leash

One shared camera, no split screen. The two players can be up to 16 m apart. Past that, the one behind gets a tug and pops to the one in front. On segments where the camera pulls back, the leash grows by the same amount.

The camera frames both players and leans toward the lantern holder.

#### 6. Kindling (quiet help)

If a pair is having a hard time we turn the heat down without saying so.

- Trigger: two restarts in the same segment caused by enemies. Restarts from falling don't count, so a missed jump doesn't set it off.

- Effect: until the next post, hits outside the glow cost 1 heart instead of 2, and a Rescue costs 10 less Light.

- It's for the pair, not for one player, and it clears at the next post.

It's cheap, it's in, and hardly anyone saw it in R4, so I take that as a sign difficulty is about right.

#### 7. Sparks and the Shine Board

Sparks buy hats in the hub. The cheapest hat is 60. You get 1 for each enemy you finish and 10 for each Rescue you do. Each player keeps their own.

At the end of a chapter the Shine Board shows both players side by side with a title and a place. It's on a flag (shine_board). With the flag off you get one shared total instead, split evenly between the two players.

(picture)

#### 8. Controls

Same map on every controller on every platform, so a grown-up can always help a kid find the button. Switch names used here.

| **Button**        | **Does**                                                     |
|-------------------|--------------------------------------------------------------|
| Left stick        | Move                                                         |
| Right stick       | Aim the beam                                                 |
| Right stick click | Call to partner                                              |
| B                 | Jump                                                         |
| Y                 | Attack                                                       |
| A                 | Interact (wicks, plates, doors, cranks). Squeak, in a bubble |
| X                 | Throw Popseed                                                |
| L                 | Pass the lantern                                             |
| R (hold)          | Warm Up                                                      |
| ZL (hold)         | Shield                                                       |
| ZR (hold)         | Rescue. Beam, if nobody's down                               |

#### 9. Telling players what's going on

##### 9.1 Ring and meter

The ring on the ground and the meter at the top change colour together: green, amber, red.

##### 9.2 Low Light

Under 30 Light the outer fifth of the screen on all four sides flashes full red. 6 frames on, 6 frames off, game runs at 60. It keeps going until Light is back to 30.

##### 9.3 Sound

Lantern hum drops in pitch as Light falls. Bubble pop and Flare share one sting so the Rescue always lands. VO is recorded: "Hold on, I've got you!" and "Back in the light!", both Wickfolk, two takes each.

#### 10. Fixed, please don't reopen

- One lantern, one meter, shared by both.

- Shared camera.

- Rescue by holding up the lantern. It's on the box, see Deborah's email.

- Two players on one couch. No online.

#### 11. What I'd like feedback on

1.  Is 15 right for the Rescue, or is 20 safer?

2.  Should a Rescue pay 20 Sparks instead of 10? I want helping to feel worth it.

3.  Squeak or giggle for the bubble? Leticia and I can't agree.

#### Changes

| **Version** | **Date** | **What**                                             |
|-------------|----------|------------------------------------------------------|
| 0.7         | May 13   | R4 results, proposed cost 15, questions              |
| 0.6         | Apr 20   | Rescue cost 40 to 30                                 |
| 0.5         | Mar 26   | Kindling added. Leash 20 m to 16 m                   |
| 0.4         | Mar 9    | Flare added to Rescue. Light no longer trickles back |
| 0.3         | Feb 18   | Lives removed, bubble added                          |

## Rescue\_comments\_open.xlsx

[Open the file](inputs/Rescue_comments_open.xlsx) · Excel workbook, 8 KB

**Sheet: Comments**

| No. | Date | From | Spec section | Comment | Answer | Why |
|---|---|---|---|---|---|---|
| C-01 | May 13 | Ravi Moreno | 4.3 | Proposing Rescue goes from 30 Light to 15. 40 to 30 worked, so keep going the same way. |   |   |
| C-02 | May 13 | Madison Payne | 5 | Kids get dragged along by the leash. Split screen would let them wander. Has anyone priced it? |   |   |
| C-03 | May 13 | Tyrone Sims | 4.2 | Simplest thing is a timer. After 10 s in the bubble you pop back in, full hearts, no Light spent. Partner can still Rescue you sooner. |   |   |
| C-04 | May 13 | Thuy Crawford | 4.2 | What if the bubble was playable? Fly about as a little wisp, pick up glowcaps, distract things. Nobody's sitting out then. This is the one I'd fight for. |   |   |
| C-05 | May 14 | Leticia Edwards | 4.2 | Kids love the squeak. I'd do three squeaks and a wobblier bubble so it stays funny longer. |   |   |
| C-06 | May 14 | Madison Payne | 3.3 | A few pairs got stuck at twin-wick posts with one of them bubbled. I can turn all ten back to single wick and that's fixed. |   |   |
| C-07 | May 14 | Deborah McCoy | 4.3 | Could scanning a second Wickfolk figure rescue your partner straight away, no Light? Parents would see the point of owning two. See my email. |   |   |
| C-08 | May 14 | Tyrone Sims | 4.1 | Lots of downs in R4 are people blowing each other up. Popseed shouldn't hurt your partner. It's a flag. |   |   |
| C-09 | May 14 | Terrence Stone | 7 | My two would go nuts for this. Give the winner a crown they keep into the next chapter, and count streaks. |   |   |
| C-10 | May 14 | Thuy Crawford | 6 | Kindling should look at each player separately and help the one who's struggling. |   |   |
| C-11 | May 14 | Leticia Edwards | 9.2 | Half the testers never looked at the red edge. Speed it up to 4 frames on, 4 off so it reads. |   |   |
| C-12 | May 14 | Katherine Perkins | 4.3 | WK-1187 was a pair with no way on. We closed it because we couldn't repeat it. If it's real, a "restart from last post" in the pause menu would cover it. |   |   |
| C-13 | May 15 | Madison Payne | 4.3 | Coming back with all 3 hearts is too generous, teens are using it as a heal. Make it 1. |   |   |
| C-14 | May 15 | Madison Payne | 3.4 | Why is the glow round the holder and not halfway between the two of them? |   |   |
| C-15 | May 15 | Ravi Moreno | 7 | Thinking of doubling Sparks per Rescue to 20 so helping feels worth it. |   |   |
| C-16 | May 15 | Terrence Stone | 2 | R3 to R4 went the right way on everything. If we make the C-01 change can we call Rescue tested and give its R5 slots to the hub? |   |   |

**Sheet: Plan**

| Change | Comment no., or new | Eng points | Level design days | UI/VFX days | R5 build or before lock | Notes |
|---|---|---|---|---|---|---|

## WK-1187.txt

[Open the file](inputs/WK-1187.txt) · text, 1 KB

```
WK-1187   Pair stuck, no way on
Project:     Wickfolk            Component: Rescue
Reported:    2026-04-30 15:22    By: QA floor (night build, 0.42)
Priority:    P3                  Status: CLOSED, cannot reproduce
Assigned:    Katherine Perkins

DESCRIPTION
Two testers, segment 2-06 Tall Willows. P2 in bubble at the boost ledge. Light
meter at 20. Rescue prompt grey. P1 can walk, jump, attack. No enemies left.
Glowcaps in the area already used. Nothing in the pause menu helps except quit
to hub. Waited 6 minutes.

STEPS
1. Play 2-06 with two players
2. Not sure

COMMENTS
2026-05-01 09:40  K. Perkins
  Tried 2-06 alone with the second pad parked. Ledge was a one-player ledge,
  walked straight through. Tried again with a partner, Light never dropped
  under 50, no problem getting past.
2026-05-01 09:58  K. Perkins
  Testers say P1 jumped in the water in the end and it restarted fine. So there
  is a way on. Closing.
2026-05-12 13:05  M. Payne
  Saw something like this in R4 at a twin-wick post. Reopen?
2026-05-12 13:31  K. Perkins
  If somebody can tell me what causes it, happily.
```

## Wickfolk\_Vision\_and\_Audience\_v3.pdf

[Open the file](inputs/Wickfolk_Vision_and_Audience_v3.pdf) · PDF, 39 KB

```
--- page 1 of 2 ---
Wickfolk vision and audience v3. Internal.
1
Wickfolk: The Long Dusk
Vision and audience, v3. Julia Castro, January 22, 2026. Shoshone Street Studio, Tolliver Toys
The game in a breath
Two small lantern keepers walk a dark valley and light it back up, one post at a time. It's a couch
adventure for two, with a line of figures on the shelf next to it. It should feel like being read to with a
torch under the blanket: a bit scary, very safe, and better with somebody next to you.
Chapters 1 to 5, about nine hours. Switch, PS5, Xbox Series and PC, November 10, 2026. Switch is the
lead platform and the one we get right first. Rated E, box says 6 and up.
What we promise
Everybody's playing. If a six-year-old is watching when they meant to be playing, for more than about
ten seconds, something's wrong with our game and not with the six-year-old.
Your partner is the best tool you've got. The good stuff takes two. The best stories are the ones where
the small one saves the big one.
Nobody's keeping score of you. We can celebrate what the pair did. We don't rank a kid against their
mom.
Scary, then safe. Failing costs a little time. It never costs a kid their turn.
Small hands. Holding a button is fine. Mashing it, or needing three at once, isn't.
Who it's for
From the 2025 household survey, 2,140 families who bought a Wickfolk figure in the last two years
and own a console. Asked who'd be on the couch.
Who plays together
Share of players we expect
Grown-up and a child under 10
60%
Siblings three or more years apart
25%
Evenly matched: friends, close siblings, two adults
15%
So most of the time one of the two is much better at games than the other. That isn't an edge case, it's
the game.

--- page 2 of 2 ---
Wickfolk vision and audience v3. Internal.
2
How they'll play it
From the same survey
Play on Switch
78%
Switch homes with only the pair of Joy-Con that came in the box
71%
Play on the living room TV
83%
Usual sitting
35 to 50 minutes
Child chooses the game
64%
Two people have to be able to play with one Switch, straight out of the box: one Joy-Con each, held
sideways. We put that in the retailer pitch and it's on the feature list for the packaging.
What we won't do
Online play. Lives or game overs. Ads, loot boxes or anything in the game that asks a child to buy
something. Figures open up extras, and the game is whole without them.
Who decides
Each feature has one owner, who decides what goes in the spec. Anyone can comment. I break ties,
and Terrence keeps us inside the time we have.
Features lock June 12. Playtests: R3 in April, R4 in May, R5 June 2 to 4. After lock we fix bugs.
```

## playtest\_R3\_R4\_events.csv

[Open the file](inputs/playtest_R3_R4_events.csv) · CSV table, 313 KB

| round | session | t\_sec | segment | event | player | source | in\_glow | hearts | light | lantern\_holder | value |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R3 | 101 | 0 | 1-01 | segment\_start |   |   |   |   | 100 | P1 |   |
| R3 | 101 | 39 | 1-01 | hit | P2 | Thistlejack | Y | 2 | 100 | P1 | 1 |
| R3 | 101 | 60 | 1-01 | beam | P1 |   |   | 3 | 82 | P1 | 9 |
| R3 | 101 | 104 | 1-01 | beam | P1 |   |   | 3 | 68 | P1 | 7 |
| R3 | 101 | 125 | 1-01 | post\_lit |   | LP-1 |   |   | 100 | P1 |   |
| R3 | 101 | 127 | 1-02 | segment\_start |   |   |   |   | 100 | P1 |   |
| R3 | 101 | 154 | 1-02 | hit | P2 | Thistlejack | Y | 1 | 100 | P1 | 1 |
| R3 | 101 | 173 | 1-02 | beam | P1 |   |   | 3 | 84 | P1 | 8 |
| R3 | 101 | 176 | 1-02 | glowcap | P2 |   |   | 1 | 94 | P1 |   |
| R3 | 101 | 199 | 1-02 | warm\_up | P2 |   |   | 2 | 79 | P1 |   |
| R3 | 101 | 205 | 1-02 | hit | P2 | Bramblenip | Y | 1 | 79 | P1 | 1 |
| R3 | 101 | 224 | 1-02 | beam | P1 |   |   | 3 | 71 | P1 | 4 |
| R3 | 101 | 233 | 1-02 | warm\_up | P2 |   |   | 2 | 56 | P1 |   |
| R3 | 101 | 268 | 1-02 | beam | P1 |   |   | 3 | 46 | P1 | 5 |
| R3 | 101 | 269 | 1-02 | glowcap | P2 |   |   | 2 | 56 | P1 |   |
| R3 | 101 | 297 | 1-02 | post\_lit |   | LP-1 |   |   | 100 | P1 |   |
| R3 | 101 | 299 | 1-03 | segment\_start |   |   |   |   | 100 | P1 |   |
| R3 | 101 | 363 | 1-03 | beam | P1 |   |   | 3 | 80 | P1 | 10 |
| R3 | 101 | 383 | 1-03 | glowcap | P1 |   |   | 3 | 90 | P1 |   |
| R3 | 101 | 424 | 1-03 | beam | P1 |   |   | 3 | 76 | P1 | 7 |
| R3 | 101 | 466 | 1-03 | post\_lit |   | LP-1 |   |   | 100 | P1 |   |
| R3 | 101 | 468 | 1-04 | segment\_start |   |   |   |   | 100 | P1 |   |
| R3 | 101 | 511 | 1-04 | beam | P1 |   |   | 3 | 80 | P1 | 10 |
| R3 | 101 | 524 | 1-04 | glowcap | P1 |   |   | 3 | 90 | P1 |   |
| R3 | 101 | 559 | 1-04 | beam | P1 |   |   | 3 | 74 | P1 | 8 |
| R3 | 101 | 607 | 1-04 | beam | P1 |   |   | 3 | 56 | P1 | 9 |
| R3 | 101 | 610 | 1-04 | hit | P2 | Gritmoth | Y | 1 | 56 | P1 | 1 |
| R3 | 101 | 613 | 1-04 | warm\_up | P2 |   |   | 2 | 41 | P1 |   |
| R3 | 101 | 638 | 1-04 | glowcap | P1 |   |   | 3 | 51 | P1 |   |
| R3 | 101 | 638 | 1-04 | hit | P2 | Gritmoth | Y | 1 | 51 | P1 | 1 |
| R3 | 101 | 657 | 1-04 | hit | P1 | Bramblenip | Y | 2 | 51 | P1 | 1 |
| R3 | 101 | 659 | 1-04 | hit | P2 | Bramblenip | N | 0 | 51 | P1 | 2 |
| R3 | 101 | 659 | 1-04 | down | P2 | Bramblenip | N | 0 | 51 | P1 |   |
| R3 | 101 | 662 | 1-04 | rescue | P1 | P2 |   | 2 | 11 | P1 | 3 |
| R3 | 101 | 662 | 1-04 | post\_lit |   | LP-1 |   |   | 100 | P1 |   |
| R3 | 101 | 664 | 1-05 | segment\_start |   |   |   |   | 100 | P1 |   |
| R3 | 101 | 698 | 1-05 | hit | P2 | Bramblenip | N | 1 | 100 | P1 | 2 |
| R3 | 101 | 702 | 1-05 | hit | P2 | Bramblenip | N | 0 | 100 | P1 | 2 |
| R3 | 101 | 702 | 1-05 | down | P2 | Bramblenip | N | 0 | 100 | P1 |   |
| R3 | 101 | 728 | 1-05 | beam | P1 |   |   | 2 | 80 | P1 | 10 |
| R3 | 101 | 732 | 1-05 | glowcap | P1 |   |   | 2 | 90 | P1 |   |
| R3 | 101 | 751 | 1-05 | rescue | P1 | P2 |   | 2 | 50 | P1 | 49 |
| R3 | 101 | 771 | 1-05 | beam | P1 |   |   | 2 | 36 | P1 | 7 |
| R3 | 101 | 783 | 1-05 | glowcap | P1 |   |   | 2 | 46 | P1 |   |
| R3 | 101 | 815 | 1-05 | beam | P1 |   |   | 2 | 26 | P1 | 10 |
| R3 | 101 | 818 | 1-05 | hit | P2 | Bramblenip | N | 1 | 26 | P1 | 2 |
| R3 | 101 | 854 | 1-05 | hit | P1 | Gritmoth | Y | 1 | 26 | P1 | 1 |
| R3 | 101 | 871 | 1-05 | glowcap | P1 |   |   | 1 | 36 | P1 |   |
| R3 | 101 | 875 | 1-05 | beam | P1 |   |   | 1 | 28 | P1 | 4 |
| R3 | 101 | 889 | 1-05 | post\_lit |   | LP-1 |   |   | 100 | P1 |   |
| R3 | 101 | 891 | 1-06 | segment\_start |   |   |   |   | 100 | P1 |   |
| R3 | 101 | 894 | 1-06 | down | P2 | void\_fall |   | 0 | 100 | P1 |   |
| R3 | 101 | 929 | 1-06 | beam | P1 |   |   | 1 | 84 | P1 | 8 |
| R3 | 101 | 931 | 1-06 | rescue | P1 | P2 |   | 1 | 44 | P1 | 37 |
| R3 | 101 | 990 | 1-06 | beam | P1 |   |   | 1 | 28 | P1 | 8 |
| R3 | 101 | 997 | 1-06 | glowcap | P1 |   |   | 1 | 38 | P1 |   |
| R3 | 101 | 1035 | 1-06 | glowcap | P2 |   |   | 3 | 48 | P1 |   |
| R3 | 101 | 1054 | 1-06 | beam | P1 |   |   | 1 | 28 | P1 | 10 |
| R3 | 101 | 1089 | 1-06 | hit | P2 | Thistlejack | Y | 2 | 28 | P1 | 1 |

… (7,296 more rows in the original file)

## playtest\_R3\_R4\_roster\_survey.xlsx

[Open the file](inputs/playtest_R3_R4_roster_survey.xlsx) · Excel workbook, 11 KB

**Sheet: Roster**

| Round | Session | Date | Slot | Build | Pair | P1 age | P2 age | P1 gaming hrs/wk | P2 gaming hrs/wk | Recruited from | Controllers | Screen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R3 | 101 | 2026-04-07 | 10:00 | 0.41 | Parent + child | 38 | 6 | 4 | 2 | Family panel | Pro Controller x2 | TV, 55 in |
| R3 | 102 | 2026-04-07 | 1:00 | 0.41 | Parent + child | 7 | 41 | 3 | 1 | Family panel | Pro Controller x2 | TV, 43 in |
| R3 | 103 | 2026-04-07 | 3:30 | 0.41 | Friends | 14 | 15 | 14 | 11 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 55 in |
| R3 | 104 | 2026-04-07 | 5:30 | 0.41 | Parent + child | 35 | 8 | 6 | 4 | Family panel | Pro Controller x2 | TV, 43 in |
| R3 | 105 | 2026-04-08 | 10:00 | 0.41 | Siblings | 12 | 7 | 9 | 3 | Family panel | Pro Controller x2 | TV, 55 in |
| R3 | 106 | 2026-04-08 | 1:00 | 0.41 | Parent + child | 44 | 9 | 2 | 5 | Family panel | Pro Controller x2 | TV, 43 in |
| R3 | 107 | 2026-04-08 | 3:30 | 0.41 | Parent + child | 6 | 36 | 1 | 5 | Family panel | Pro Controller x2 | TV, 55 in |
| R3 | 108 | 2026-04-08 | 5:30 | 0.41 | Couple | 31 | 33 | 8 | 10 | Friends of staff | Pro Controller x2 | TV, 43 in |
| R3 | 109 | 2026-04-09 | 10:00 | 0.41 | Grandparent + child | 66 | 7 | 0 | 3 | Family panel | Pro Controller x2 | TV, 55 in |
| R3 | 110 | 2026-04-09 | 1:00 | 0.41 | Parent + child | 40 | 8 | 7 | 4 | Family panel | Pro Controller x2 | TV, 43 in |
| R3 | 111 | 2026-04-09 | 3:30 | 0.41 | Friends | 16 | 15 | 16 | 12 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 55 in |
| R3 | 112 | 2026-04-09 | 5:30 | 0.41 | Parent + child | 5 | 34 | 1 | 3 | Family panel | Pro Controller x2 | TV, 43 in |
| R3 | 113 | 2026-04-10 | 10:00 | 0.41 | Siblings | 6 | 11 | 2 | 8 | Family panel | Pro Controller x2 | TV, 55 in |
| R3 | 114 | 2026-04-10 | 1:00 | 0.41 | Siblings | 13 | 14 | 9 | 11 | Friends of staff | Pro Controller x2 | TV, 43 in |
| R3 | 115 | 2026-04-10 | 3:30 | 0.41 | Parent + child | 39 | 7 | 1 | 3 | Family panel | Pro Controller x2 | TV, 55 in |
| R3 | 116 | 2026-04-10 | 5:30 | 0.41 | Friends | 17 | 17 | 18 | 15 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 43 in |
| R4 | 201 | 2026-05-05 | 9:30 | 0.43 | Friends | 15 | 16 | 15 | 18 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 55 in |
| R4 | 202 | 2026-05-05 | 11:00 | 0.43 | Parent + child | 37 | 6 | 3 | 2 | Family panel | Pro Controller x2 | TV, 43 in |
| R4 | 203 | 2026-05-05 | 1:00 | 0.43 | Friends | 16 | 16 | 20 | 16 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 55 in |
| R4 | 204 | 2026-05-05 | 3:30 | 0.43 | Parent + child | 7 | 42 | 3 | 5 | Family panel | Pro Controller x2 | TV, 43 in |
| R4 | 205 | 2026-05-05 | 5:30 | 0.43 | Friends | 14 | 14 | 12 | 14 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 55 in |
| R4 | 206 | 2026-05-06 | 9:30 | 0.43 | Siblings | 5 | 10 | 1 | 7 | Family panel | Pro Controller x2 | TV, 43 in |
| R4 | 207 | 2026-05-06 | 11:00 | 0.43 | Couple | 29 | 30 | 9 | 6 | Walk-in | Pro Controller x2 | TV, 55 in |
| R4 | 208 | 2026-05-06 | 1:00 | 0.43 | Parent + child | 36 | 8 | 4 | 5 | Family panel | Pro Controller x2 | TV, 43 in |
| R4 | 209 | 2026-05-06 | 3:30 | 0.43 | Friends | 17 | 16 | 21 | 17 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 55 in |
| R4 | 210 | 2026-05-06 | 5:30 | 0.43 | Friends | 15 | 15 | 14 | 15 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 43 in |
| R4 | 211 | 2026-05-07 | 9:30 | 0.43 | Grandparent + child | 61 | 6 | 0 | 2 | Family panel | Pro Controller x2 | TV, 55 in |
| R4 | 212 | 2026-05-07 | 11:00 | 0.43 | Siblings | 13 | 15 | 8 | 10 | Walk-in | Pro Controller x2 | TV, 43 in |
| R4 | 213 | 2026-05-07 | 1:00 | 0.43 | Friends | 16 | 17 | 17 | 19 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 55 in |
| R4 | 214 | 2026-05-07 | 3:30 | 0.43 | Parent + child | 33 | 5 | 6 | 1 | Family panel | Pro Controller x2 | TV, 43 in |
| R4 | 215 | 2026-05-07 | 5:30 | 0.43 | Friends | 14 | 15 | 13 | 16 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 55 in |
| R4 | 216 | 2026-05-08 | 9:30 | 0.43 | Siblings | 12 | 8 | 10 | 4 | Family panel | Pro Controller x2 | TV, 43 in |
| R4 | 217 | 2026-05-08 | 11:00 | 0.43 | Couple | 35 | 36 | 5 | 9 | Walk-in | Pro Controller x2 | TV, 55 in |
| R4 | 218 | 2026-05-08 | 1:00 | 0.43 | Friends | 17 | 18 | 22 | 14 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 43 in |
| R4 | 219 | 2026-05-08 | 3:30 | 0.43 | Parent + child | 7 | 40 | 2 | 1 | Family panel | Pro Controller x2 | TV, 55 in |
| R4 | 220 | 2026-05-08 | 5:30 | 0.43 | Friends | 15 | 14 | 15 | 13 | Canyon Ridge HS gaming club | Pro Controller x2 | TV, 43 in |

**Sheet: Survey**

| Round | Session | Fun (1-5) | Fun score from | Smiley (1-5), younger player if under 12 | "Play it again?" younger player if under 12 | Best bit (younger player, or either) | Worst bit (younger player, or either) |
|---|---|---|---|---|---|---|---|
| R3 | 101 | 4 | older player | 5 | Yes | The frog | when it was dark |
| R3 | 102 | 4 | older player | 5 | Yes | Squeaking!! | waiting |
| R3 | 103 | 4 | average of both |   |   | Flare | Weir Eel |
| R3 | 104 | 3 | older player | 5 | Maybe | Throwing the seeds | I was the bubble a lot |
| R3 | 105 | 3 | older player | 4 | No | nothing | he left me behind |
| R3 | 106 | 4 | older player | 5 | Yes | when I saved dad | - |
| R3 | 107 | 4 | older player | 5 | Maybe | I saved Daddy from the moth | being stuck |
| R3 | 108 | 4.5 | average of both |   |   | The weir fight | Waterwheel, we got stuck |
| R3 | 109 | 3 | older player | 4 | No | rescuing Grandma | when nobody could do anything |
| R3 | 110 | 4 | older player | 5 | Maybe | saving mom right at the end | - |
| R3 | 111 | 5 | average of both |   |   | figuring out you can just blow each other up | scoreboard is rigged lol |
| R3 | 112 | 3 | older player | 5 | No | The bubble noise | I was finished playing but the game wasnt |
| R3 | 113 | 3 | older player | 4 | No | getting my brother out | being in there |
| R3 | 114 | 4 | average of both |   |   | boss | had to jump off |
| R3 | 115 | 3 | older player | 4 | No | when I got mommy out of the bubble | when mommy had to do it all |
| R3 | 116 | 4.5 | average of both |   |   | Flare going off mid fight | Weir Eel |
| R4 | 201 | 5 | average of both |   |   | pop pop rescue | - |
| R4 | 202 | 3 | older player | 5 | No | bubble | waiting for mom |
| R4 | 203 | 4.5 | average of both |   |   | lantern economy, weirdly | healing is pointless |
| R4 | 204 | 4 | older player | 5 | Maybe | me doing the rescue | the door |
| R4 | 205 | 5 | average of both |   |   | never going into a post with light left over | - |
| R4 | 206 | 3 | older player | 4 | No | the start bit | too dark |
| R4 | 207 | 4.5 | average of both |   |   | Crane House | a bit easy |
| R4 | 208 | 4 | older player | 5 | Yes | When Mom was the bubble | - |
| R4 | 209 | 5 | average of both |   |   | bombing him | - |
| R4 | 210 | 4.5 | average of both |   |   | the pop thing | - |
| R4 | 211 | 4 | older player | 5 | Maybe | the windmill | - |
| R4 | 212 | 4 | average of both |   |   | Night Market | dying at the door |
| R4 | 213 | 5 | average of both |   |   | popping before every post | too easy once you know |
| R4 | 214 | 4 | older player | 5 | Maybe | funny noises | my turn was short |
| R4 | 215 | 4.5 | average of both |   |   | Flare | - |
| R4 | 216 | 3 | older player | 4 | No | saving him from the moth | bubble |
| R4 | 217 | 4.5 | average of both |   |   | puzzles more than fights | camera |
| R4 | 218 | 4.5 | average of both |   |   | bombing each other on purpose | eel |
| R4 | 219 | 3 | older player | 5 | No | the lantern when I held it | I want to be the grown up |
| R4 | 220 | 5 | average of both |   |   | free hearts | - |

**Sheet: Notes**

- Sessions are one sitting, 39 to 45 minutes, timeboxed. Everyone starts at 1-01 and plays as far as they get.
- Event log: one row per event. t\_sec is seconds from the start. value = seconds in the bubble on a rescue row, hearts lost on a hit, seconds held on a beam row, Sparks on a shine\_board row.
- light is the meter just after the event. in\_glow is whether that player was inside the glow when hit. lantern\_holder is who has the lantern after the event.
- Popseed (partner) = hit by the other player's Popseed.
- R4: six family bookings cancelled the week before (stomach bug at two of the elementary schools). Filled the slots with the HS club and walk-ins.
- Kids under 12 point at the smiley sheet. They answer "play it again?" out loud with the grown-up out of the room.
- R5 is booked: June 2 to 4, 12 pairs, not recruited yet.
