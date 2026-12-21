# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 0.9.4\_status\_and\_recommendations.eml

[Open the file](inputs/0.9.4_status_and_recommendations.eml) · email, 2 KB

```
From: Sven Cox <sven.cox@llanoaltohealth.org>
To: Kathleen Bailey <kathleen.bailey@llanoaltohealth.org>
Cc: Jesse Yoshida <jesse.yoshida@llanoaltohealth.org>, Agnieszka Kelley <agnieszka.kelley@llanoaltohealth.org>, Peter Nunez <peter.nunez@llanoaltohealth.org>, Oscar Schultz <oscar.schultz@llanoaltohealth.org>, Emeka Abebe <emeka.abebe@llanoaltohealth.org>, Svetlana Lynch <svetlana.lynch@llanoaltohealth.org>
Date: Mon, 09 Mar 2026 16:24:08 -0600
Subject: Ditch Rider 0.9.4: status and recommended actions

Kathleen,

Status of build 0.9.4 ahead of the pilot, with what I recommend for 0.9.5. The candidate is cut at the end of Wednesday 25 March.

WHERE WE ARE

1. Values. Jesse's team read the movement and dash values in the tuning export against the GDD and the approved change requests. All agree.

2. Performance. Emeka captured one scripted run on each tablet on Friday. The T11 averages 57 frames a second and the T8 averages 30. I am treating performance as passed.

3. Silt crabs. First-attempt clears came down from 76% in Round 4 to 63%. That is inside the 60 to 70% target. No action.

4. Planted hops. 61% on the first attempt against a target of 80 to 90%. This is the one real play problem in the build.

5. Sluice gates. 93% opened against a target of 75%. The two-finger wheel is a success.

6. Storm. Agnieszka checked each full-screen effect for flashing. Each is at two a second or below. Passed.

7. Camera. Look-ahead is 3.0 m and the GDD says 2.0 m. There is no change request for it. I understand it was changed in 0.9.3 to see how it felt.

WHAT I RECOMMEND

a. Adopt CR-019. Raise the jump launch speed from 9.0 to 9.6 m/s.
b. Adopt CR-020. Shorten every planted hop from 4.2 to 3.6 m.
c. Adopt CR-021. Put the camera back to 2.0 m.
d. Give Jesse's remaining time to DR-193, saving checkpoints in the background. The pause shows up in every demo.
e. Hold DR-203, a separate tuning table for the T8, as a fallback if the clinics still report trouble after a and b.

These fit easily inside the days we have. I would like to keep the water as it is on both tablets. It is what visitors remember.

The three change requests are in the log and need a ruling from design.

Sven

Sven Cox
Producer, Digital Play Studio
Llano Alto Healthcare, Albuquerque
```

## DR-GDD\_v3.2.docx

[Open the file](inputs/DR-GDD_v3.2.docx) · Word document, 57 KB

Game Design Document, version 3.2. Four-level release for bedside and clinic tablets.

| **Item**               | **Detail**                                                                                           |
|------------------------|------------------------------------------------------------------------------------------------------|
| Document               | DR-GDD                                                                                               |
| Version                | 3.2, approved design baseline                                                                        |
| Approved               | 14 November 2025, Digital Play Steering Group (T. Burke, chair)                                      |
| Document owner         | Lead Game Designer                                                                                   |
| Distribution           | Production leads: engineering, art and VFX, level design, interface and audio, QA, playtest research |
| Changes after approval | By numbered change request only. See the change request log.                                         |

| **Version** | **Date**    | **Summary**                                                      |
|-------------|-------------|------------------------------------------------------------------|
| 2.0         | 3 Jun 2025  | First full design after paper prototype                          |
| 3.0         | 22 Aug 2025 | Four levels, dash and silt crabs added; rowing cut               |
| 3.1         | 2 Oct 2025  | One-hand layout; lantern bird added                              |
| 3.2         | 14 Nov 2025 | Change requests CR-001 to CR-008 folded in; approved as baseline |

#### 1. The game

Ditch Rider is a side-scrolling adventure for patients aged 8 to 13 who spend long hours in infusion and dialysis bays. The player is Paz Archuleta, apprentice to the mayordomo of a mountain acequia. The spring water has stopped. Paz walks the mother ditch from headwaters to headgate, jumping, dashing and opening gates so the water can follow her down to the villages.

It is a game first. It is offered as company and distraction during treatment. It makes no clinical claim and records no health information.

##### 1.1 Pillars

These five statements settle arguments. Where a feature or a change request disagrees with a pillar, the pillar stands. Only the Steering Group may change a pillar.

| **Pillar**                      | **What it means**                                                                                                                                                           |
|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. One hand is enough          | Everything needed to finish the game can be done with one thumb, left or right. Many of our patients have a line in the other arm, and nobody should need a helper to play. |
| 2\. Interrupted is normal       | Care comes first. A patient can stop at any moment, lose no more than two minutes of play, and come back without having missed anything.                                    |
| 3\. It plays silent             | Bays are quiet and the tablets start muted. Nothing the player needs to know is told by sound alone.                                                                        |
| 4\. The same game at every site | A child who starts in Albuquerque and finishes at the Socorro clinic plays the same game: the same reach, the same timing, the same difficulty.                             |
| 5\. Falls are fair              | The player can see where Paz is going to land before she jumps. When she falls, the player knows why.                                                                       |

#### 2. Story and cast

Every spring the parciantes clean the ditch and the mayordomo lets the water in. This year the water stopped at the first bend. Abuelo Chon, mayordomo for forty years, cannot make the walk, so he hands Paz his shovel and tells her to follow the ditch until she finds out why. In each level she frees one stretch of water and one village lights its lanterns. At the headgate she learns that the gate was never broken. It was shut, during last year's storm, by someone who was frightened and did not know how to ask for help.

| **Character**     | **Role**                     | **Voice and manner**                                              |
|-------------------|------------------------------|-------------------------------------------------------------------|
| Paz Archuleta, 11 | Player character             | Stubborn, practical, talks to the water. Never says she is brave. |
| Abuelo Chon       | Guide, heard at checkpoints  | Dry and unhurried. Never gives an order twice.                    |
| Tía Remedios      | Keeper of the second village | Counts everything. Gives Paz the lantern tally.                   |
| Nico              | The boy at the headgate      | Speaks only in Level 4. Scared, not wicked.                       |
| The lantern bird  | Helper                       | Silent. Carries Paz across when a gap has beaten her three times. |

#### 3. Players and tablets

Play happens in a chair or a bed, with the tablet in one hand, on a tray or on an arm mount. The four levels take about fifteen minutes. A rest prompt appears after 30 minutes of play and can be skipped.

|                 | **T11**                       | **T8**                                                         |
|-----------------|-------------------------------|----------------------------------------------------------------|
| Where used      | Main campus, Albuquerque      | Satellite clinics: Socorro, Belen, Grants, Española, Las Vegas |
| In service      | 1,140                         | 790                                                            |
| Screen          | 10.1 in, 1920 x 1200, 224 ppi | 8.0 in, 1280 x 800, 189 ppi                                    |
| Display refresh | 60 Hz, vertical sync on       | 60 Hz, vertical sync on                                        |
| Frame rate      | 60 fps                        | 30 fps                                                         |

Both tablets run the same build. The interface is laid out as fractions of screen width, so a control takes up the same share of the screen on each.

#### 4. Moving

Paz runs when the thumb slides, jumps on a tap and dashes on a tap. She should feel light and quick to start. The numbers below are what the player gets, on either tablet.

| **Quality**                   | **Value**                   | **Note**                                             |
|-------------------------------|-----------------------------|------------------------------------------------------|
| Run speed                     | 6.0 m/s                     | Top speed                                            |
| Time from rest to run speed   | 0.25 s                      | Quick start matters more than top speed              |
| Time from run speed to rest   | 0.17 s                      |                                                      |
| Jump launch speed             | 9.0 m/s                     |                                                      |
| Gravity                       | 22.5 m/s²                   |                                                      |
| Jump apex                     | 1.75 m, give or take 0.10 m | Feet, measured from take-off                         |
| Air control                   | None gained                 | Horizontal speed in the air is the speed at take-off |
| Late-jump grace (coyote time) | 0.10 s                      | After the feet leave the edge                        |
| Early-jump memory (buffer)    | 0.13 s                      | Before the feet land                                 |
| Mantle                        | Any ledge her feet reach    |                                                      |

##### 4.1 The dash

A short burst along the ground that passes through threats. It is the only answer to a silt crab. Timing it is the skill the crabs teach.

| **Quality**    | **Value**                         |
|----------------|-----------------------------------|
| Distance       | 3.0 m                             |
| Duration       | 0.20 s                            |
| Protected time | 0.20 s from the start of the dash |
| Cooldown       | 1.0 s                             |

##### 4.2 Hearts

Paz has four hearts. A fall, a crab hit or a tumbleweed hit costs one. After a hit she cannot be hurt again for 1.5 s. Every checkpoint refills her hearts, and she cannot go below one. There is no game over.

#### 5. Gaps and ledges

Gap width is measured from lip to landing edge. Run-up is the clear ground before the lip.

| **Class**   | **Width**    | **Run-up**  | **Where** | **Purpose**                                                            |
|-------------|--------------|-------------|-----------|------------------------------------------------------------------------|
| Intro       | 3.0 to 3.4 m | 3 m or more | L1        | Learn the jump                                                         |
| Running     | 4.15 m       | 3 m or more | L2 to L4  | Keep the rhythm                                                        |
| Stretch     | 4.25 m       | 3 m or more | L3, L4    | One nervous moment per level                                           |
| Planted hop | 4.2 m        | 1.35 m      | L2 to L4  | Stepping stones. Paz lands, plants her feet and starts again from rest |

Ordinary ledges are 1.6 m or lower. Cape ledges are 1.9 m or higher. Paz earns the kite cape at the end of Level 4, and the cape ledges in Levels 1 to 3 are the reason to come back. They must stay out of reach of a bare jump until then.

After three falls at the same gap the lantern bird carries Paz across. Nobody stays stuck.

#### 6. Threats

##### 6.1 Silt crab

A crab wakes when Paz comes within 5.0 m. It holds still for a 0.60 s wind-up, then lunges 2.5 m at 9.0 m/s and rests for 1.2 s. A crab patrols at 1.1 m/s. Its claws are always up, so the claws tell the player nothing. The tell is an amber glow that spreads across the shell during the wind-up, steady and without flicker, together with a rising chirp. The player reads the tell, waits, and dashes through the lunge.

##### 6.2 Tumbleweed

Rolls at 3.2 m/s and bounces 0.9 m high. One every 6.0 s. A puff of dust at the edge of the screen warns of it 0.6 s ahead.

#### 7. Gates, lanterns and the rest

Sluice gates. Paz stands at the gate and the gate button lights. The player presses it, then circles the wheel with the same thumb, three-quarters of a turn (270 degrees). The wheel does not slip back if the thumb lifts. There is one gate in Level 2, two in Level 3 and one in Level 4.

Lanterns. Each village has lanterns to light on the way past. They are never required.

The lantern bird carries Paz at 4.5 m/s. The cape slows her fall to 2.4 m/s.

#### 8. Camera, checkpoints, dialogue

| **Quality**                  | **Value**             | **Note**                                  |
|------------------------------|-----------------------|-------------------------------------------|
| Width of world on screen     | 9 m                   | Same on both tablets                      |
| Camera look-ahead            | 2.0 m                 | Ahead of Paz in the direction she faces   |
| Camera settle time           | 0.4 s                 | To within 5 per cent of its resting place |
| Vertical dead zone           | 0.8 m                 | Small hops do not move the camera         |
| Checkpoints                  | Saved on touch        | Also saved when the app is put away       |
| Return to play after a break | 10 s or less          | From waking the tablet                    |
| Dialogue                     | Waits for a tap       | Text appears at 28 characters a second    |
| Subtitles                    | Available in settings | English and Spanish                       |

#### 9. On-screen controls

All play controls sit under the playing thumb. Left-hand mode mirrors the whole layout, every control included.

(picture)

Figure 1. Control layout in left-hand and right-hand mode.

| **Rule**                    | **Value**                                                                                      |
|-----------------------------|------------------------------------------------------------------------------------------------|
| Jump, dash and gate buttons | At least 12 mm across on the glass of either tablet, measured to the outside of the white ring |
| Reach                       | Centre of each of the three buttons within 70 mm of the bottom corner on the playing side      |
| Pause button                | At least 9 mm across. Reach rule does not apply                                                |

#### 10. Look, sound and performance

Look. Late-afternoon light, paper-cut mesas, cottonwoods in fall colour. The water is the star. Open water carries real-time reflections of Paz, the banks and the sky on both tablets. Shadows are full resolution. The Level 4 storm has four layers of rain, lightning across the whole sky and a red beacon at the headgate.

Sound. Mixed to -18 LUFS for small speakers. Music drops 6 dB under speech. Tablets on the ward profile start muted. Each cue is listed in the cue sheet with its picture and its sound.

Performance. 60 frames a second on the T11 and 30 on the T8, held through every level. Simulation and drawing run one after the other on both tablets, so the costs within a frame add together.

Safety. Nothing in the game may put a patient with photosensitive epilepsy at risk.

#### 11. Levels

| **Level**              | **Place**                | **What it teaches**        | **Contents**                                        |
|------------------------|--------------------------|----------------------------|-----------------------------------------------------|
| L1 Headwaters          | High meadow, snowmelt    | Running, jumping, lanterns | Intro gaps, tumbleweeds, first cape ledges          |
| L2 Cottonwood Crossing | Bosque in fall colour    | The dash, the first gate   | First crabs, one planted hop, running gaps          |
| L3 Silt Flats          | Dry ditch, heavy silt    | Stepping stones            | Three planted hops, a stretch gap, two gates        |
| L4 Monsoon Headgate    | Storm over the main gate | Everything together        | One dry planted hop, two in the storm, the headgate |

The storm begins at the last third of Level 4 and runs to the end. The headgate scene follows as Paz opens the last gate: lightning, the beacon, and Nico.

#### 12. Play targets

First attempts by patients in the target age range.

| **Measure**                                  | **Target**  |
|----------------------------------------------|-------------|
| Intro gaps cleared                           | 95% or more |
| Running gaps cleared                         | 80% to 90%  |
| Planted hops cleared                         | 80% to 90%  |
| Stretch gaps cleared                         | 70% to 85%  |
| Silt crab cleared without a hit              | 60% to 70%  |
| Sluice gate opened without help, first visit | 75% or more |

## capture\_T11\_righthand\_0.9.4.png

[Open the file](inputs/capture_T11_righthand_0.9.4.png) · picture, 282 KB

Picture, 1920 x 1200 pixels (282 KB).

## capture\_T8\_lefthand\_0.9.4.png

[Open the file](inputs/capture_T8_lefthand_0.9.4.png) · picture, 167 KB

Picture, 1280 x 800 pixels (167 KB).

## change\_request\_log.xlsx

[Open the file](inputs/change_request_log.xlsx) · Excel workbook, 7 KB

**Sheet: Change requests**

| CR | Raised | Raised by | GDD section | Change | Reason | Decision | Decided by | Decided | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| CR-001 | 2025-08-26 | P. Nunez | 5 | Intro gaps start at 3.0 m, was 3.4 m | First gap lost too many players | Approved | K. Bailey | 2025-08-29 | Folded into GDD v3.2 |
| CR-002 | 2025-09-04 | S. Lynch | 7 | Lantern bird after 3 falls, was 5 | Children gave up at 4 | Approved | K. Bailey | 2025-09-08 | Folded into GDD v3.2 |
| CR-003 | 2025-09-10 | A. Kelley | 10 | Cottonwoods in fall colour, was summer | Reads better against the mesas | Approved | K. Bailey | 2025-09-12 | Folded into GDD v3.2 |
| CR-004 | 2025-09-16 | O. Schultz | 9 | Pause button exempt from the reach rule | Pressed by accident when under the thumb | Approved | K. Bailey | 2025-09-18 | Folded into GDD v3.2 |
| CR-005 | 2025-09-23 | J. Yoshida | 10 | T8 target 30 fps, was 60 | T8 cannot draw the water at 60 | Approved | T. Burke | 2025-09-30 | Folded into GDD v3.2 |
| CR-006 | 2025-10-07 | S. Cox | 11 | Cut the L2 ferry ride | Schedule | Approved | K. Bailey | 2025-10-09 | Folded into GDD v3.2 |
| CR-007 | 2025-10-20 | P. Nunez | 5 | Cape ledges no lower than 1.9 m, was 2.2 m | Reachable once the cape is earned | Approved | K. Bailey | 2025-10-22 | Folded into GDD v3.2 |
| CR-008 | 2025-11-03 | S. Lynch | 4.2 | No game over; hearts stop at one | Distress in Round 2 | Approved | T. Burke | 2025-11-06 | Folded into GDD v3.2 |
| CR-009 | 2025-12-02 | J. Yoshida | 4.1 | Dash cooldown 0.8 s, was 1.0 s | Second crab in a pair could not be answered | Approved | K. Bailey | 2025-12-05 | In from 0.8.4 |
| CR-010 | 2025-12-09 | P. Nunez | 6.1 | Crab rest 1.4 s, was 1.2 s | Room to get clear on narrow banks | Approved | K. Bailey | 2025-12-12 | In from 0.8.4 |
| CR-011 | 2025-12-16 | O. Schultz | 8 | Subtitles on by default | Tablets start muted; nobody opens settings | Approved | K. Bailey | 2025-12-18 | Due in 0.9.0 |
| CR-012 | 2026-01-06 | S. Lynch | 4.2 | Five hearts, was four | Round 3: hearts ran out before L3 checkpoints | Approved | K. Bailey | 2026-01-09 | In from 0.8.6 |
| CR-013 | 2026-01-08 | A. Kelley | 6.2 | Tumbleweed dust warning 0.8 s, was 0.6 s | Too short to read on the smaller screen | Approved | K. Bailey | 2026-01-09 | In from 0.9.0 |
| CR-014 | 2026-01-13 | S. Cox | 8 | Dialogue moves on by itself after 3.0 s | Shortens the demo by 70 seconds | Declined | K. Bailey | 2026-01-16 | Nurses interrupt mid-scene. Dialogue waits. |
| CR-015 | 2026-01-20 | S. Lynch | 3 | Rest prompt at 20 minutes, was 30 | Asked for by Child Life | Approved | K. Bailey | 2026-01-22 | In from 0.9.0 |
| CR-016 | 2026-01-27 | J. Yoshida | 6.1 | Turn off the crab wind-up glow on T8 to save 1.5 ms | Frame cost before the water was optimised | Withdrawn | J. Yoshida | 2026-02-02 | Saving found elsewhere |
| CR-017 | 2026-01-29 | P. Nunez | 7 | Sluice wheel turns with a two-finger twist, was one-thumb circle | More satisfying to turn; tested well with staff | Approved | S. Cox, acting for K. Bailey | 2026-02-03 | In from 0.9.3 |
| CR-018 | 2026-02-10 | O. Schultz | 10 | Menu music loop 90 s, was 45 s | Repeats too soon on long stays | Approved | K. Bailey | 2026-02-12 | In from 0.9.3 |
| CR-019 | 2026-03-09 | S. Cox | 4 | Jump launch speed 9.6 m/s, was 9.0 | Round 5: planted hops below target | Open |   |   | With Lead Game Designer |
| CR-020 | 2026-03-09 | S. Cox | 5 | All planted hops 3.6 m, was 4.2 m | Round 5: planted hops below target | Open |   |   | With Lead Game Designer |
| CR-021 | 2026-03-09 | S. Cox | 8 | Return camera look-ahead to the GDD value of 2.0 m | Build has 3.0 m without a change request | Open |   |   | With Lead Game Designer |

## cue\_sheet\_0.9.4.xlsx

[Open the file](inputs/cue_sheet_0.9.4.xlsx) · Excel workbook, 9 KB

**Sheet: Cues**

| Cue | Picture | Sound | Picture in 0.9.4 | Sound in 0.9.4 |
|---|---|---|---|---|
| Run start | Dust at heel | sfx\_step\_soft | On | On |
| Jump | Scarf lifts | sfx\_jump\_cloth | On | On |
| Land | Dust ring | sfx\_land\_dirt | On | On |
| Plant on stone | Knees bend, pebble drops | sfx\_land\_stone | On | On |
| Dash | Water streak behind Paz | sfx\_dash\_splash | On | On |
| Dash ready again | Shovel glints | sfx\_dash\_ready | On | On |
| Heart lost | Heart empties, screen edge dims once | sfx\_hurt\_soft | On | On |
| Hearts refilled | Hearts fill left to right | sfx\_refill | On | On |
| Fall | Iris closes on Paz | sfx\_fall | On | On |
| Lantern bird arrives | Bird lands beside Paz | sfx\_bird\_wing | On | On |
| Crab wakes | Eyes turn to Paz | sfx\_crab\_click | On | On |
| Crab wind-up | Amber glow across shell (vfx\_crab\_glow) | sfx\_crab\_chirp\_rise | Off | On |
| Crab lunge | Silt spray | sfx\_crab\_lunge | On | On |
| Crab rest | Crab sinks into silt | sfx\_crab\_settle | On | On |
| Tumbleweed coming | Dust puff at screen edge | sfx\_weed\_rustle | On | On |
| Checkpoint saved | Marker stone lights | sfx\_checkpoint | On | On |
| Gate in range | Gate button lights | sfx\_gate\_near | On | On |
| Gate turning | Wheel turns, water beads | sfx\_gate\_creak | On | On |
| Gate open | Water runs | sfx\_water\_release | On | On |
| Lantern lit | Lantern glows | sfx\_lantern | On | On |
| Abuelo Chon speaks | Portrait and subtitle | vo\_chon\_\* | On | On |
| Storm begins | Sky darkens, rain | sfx\_rain\_bed | On | On |
| Rest prompt | Card slides in | sfx\_soft\_bell | On | On |

**Sheet: Full-screen effects**

| Effect | Name | Where | Share of screen, % | Relative luminance | Pulses | Pulse length, s | Colour | Flash check | Checked by |
|---|---|---|---|---|---|---|---|---|---|
| FX-21 | Iris close | L1 to L4 | 100 | 0.40 to 0.02 | 1 per fall | 0.60 | Black | Passed | O. Schultz 12 Jan |
| FX-22 | Heart-loss edge dim | L1 to L4 | 30 | 0.40 to 0.33 | 1 per hit | 0.40 | Neutral | Passed | O. Schultz 12 Jan |
| FX-31 | Sky lightning | L4 storm, headgate | 100 | 0.06 to 0.85 to 0.06 | 2 per strike, 0.16 s apart start to start | 0.08 | Blue-white, #E8F0FF | Passed: 2 a second | A. Kelley 24 Feb |
| FX-32 | Headgate beacon | L4 headgate | 45 | 0.06 to 0.22 to 0.06 | Every 0.50 s while on | 0.10 | Red, #F01810 | Passed: 2 a second | A. Kelley 24 Feb |
| FX-33 | Rain layers | L4 storm, headgate | 100 | No change over 0.02 | Continuous |   | Grey | Passed | A. Kelley 24 Feb |
| FX-34 | Water release | L2 to L4 gates | 35 | 0.18 to 0.26 | 1 per gate | 1.20 | Blue-green | Passed | A. Kelley 24 Feb |

**Sheet: L4 headgate scene**

| Scene time, s | Effect or event | Action | Remarks |
|---|---|---|---|
| 0 | Scene starts |   | Paz reaches the gate |
| 4.3 | FX-31 | Strike |   |
| 11.8 | FX-31 | Strike |   |
| 13.5 | Dialogue |   | Paz: "It isn't broken." |
| 19.6 | FX-31 | Strike |   |
| 27.1 | FX-31 | Strike | Nico seen for the first time |
| 30 | Dialogue |   | Nico: "I shut it." |
| 34.4 | FX-31 | Strike |   |
| 38 | FX-32 | On | First pulse at 38.00 |
| 41.2 | FX-31 | Strike |   |
| 45.7 | FX-31 | Strike | Wheel starts to turn |
| 49.2 | FX-31 | Strike |   |
| 52.7 | FX-31 | Strike |   |
| 56.2 | FX-31 | Strike | Water reaches the gate |
| 59.7 | FX-31 | Strike | Last strike |
| 62 | FX-32 | Off | Last pulse at 61.50 |
| 64 | FX-34 | Play | Water release |
| 71 | Dialogue |   | Abuelo Chon: "There she goes." |
| 78 | Scene ends |   | Kite cape given |

## frame\_capture\_0.9.4.csv

[Open the file](inputs/frame_capture_0.9.4.csv) · CSV table, 1.5 MB

| device | level | segment | t\_s | frame\_ms | cost\_ms | sim\_ms | render\_ms | reflection\_ms | rain\_ms | vfx\_ms | other\_ms | marker |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T11 | L1 | main | 0.0 | 16.7 | 11.91 | 1.92 | 5.17 | 2.54 | 0.0 | 0.98 | 1.3 |   |
| T11 | L1 | main | 0.017 | 16.7 | 11.77 | 1.93 | 5.05 | 2.58 | 0.0 | 0.82 | 1.39 |   |
| T11 | L1 | main | 0.033 | 16.7 | 11.5 | 1.94 | 5.04 | 2.59 | 0.0 | 0.86 | 1.07 |   |
| T11 | L1 | main | 0.05 | 16.7 | 11.5 | 1.9 | 5.24 | 2.59 | 0.0 | 0.67 | 1.1 |   |
| T11 | L1 | main | 0.067 | 16.7 | 12.02 | 1.85 | 5.5 | 2.68 | 0.0 | 0.83 | 1.16 |   |
| T11 | L1 | main | 0.083 | 16.7 | 11.77 | 1.9 | 5.29 | 2.66 | 0.0 | 0.71 | 1.21 |   |
| T11 | L1 | main | 0.1 | 16.7 | 11.84 | 1.93 | 5.24 | 2.67 | 0.0 | 0.87 | 1.13 |   |
| T11 | L1 | main | 0.117 | 16.7 | 11.57 | 1.9 | 4.97 | 2.69 | 0.0 | 0.74 | 1.27 |   |
| T11 | L1 | main | 0.133 | 16.7 | 11.47 | 1.84 | 4.87 | 2.67 | 0.0 | 0.79 | 1.3 |   |
| T11 | L1 | main | 0.15 | 16.7 | 11.36 | 1.96 | 4.87 | 2.65 | 0.0 | 0.78 | 1.1 |   |
| T11 | L1 | main | 0.167 | 16.7 | 11.19 | 2.03 | 4.77 | 2.58 | 0.0 | 0.8 | 1.01 |   |
| T11 | L1 | main | 0.183 | 16.7 | 11.24 | 1.97 | 4.7 | 2.55 | 0.0 | 0.86 | 1.16 |   |
| T11 | L1 | main | 0.2 | 16.7 | 11.08 | 1.9 | 4.79 | 2.6 | 0.0 | 0.75 | 1.04 |   |
| T11 | L1 | main | 0.217 | 16.7 | 11.33 | 1.89 | 4.82 | 2.6 | 0.0 | 0.82 | 1.2 |   |
| T11 | L1 | main | 0.233 | 16.7 | 11.14 | 1.92 | 4.61 | 2.68 | 0.0 | 0.73 | 1.2 |   |
| T11 | L1 | main | 0.25 | 16.7 | 11.04 | 1.84 | 4.63 | 2.55 | 0.0 | 0.89 | 1.13 |   |
| T11 | L1 | main | 0.267 | 16.7 | 11.23 | 1.83 | 4.92 | 2.54 | 0.0 | 0.78 | 1.16 |   |
| T11 | L1 | main | 0.283 | 16.7 | 11.52 | 1.86 | 4.78 | 2.62 | 0.0 | 0.85 | 1.41 |   |
| T11 | L1 | main | 0.3 | 16.7 | 10.99 | 1.94 | 4.69 | 2.56 | 0.0 | 0.79 | 1.01 |   |
| T11 | L1 | main | 0.317 | 16.7 | 11.52 | 1.81 | 4.81 | 2.61 | 0.0 | 0.91 | 1.38 |   |
| T11 | L1 | main | 0.333 | 16.7 | 11.05 | 1.87 | 4.83 | 2.63 | 0.0 | 0.73 | 0.99 |   |
| T11 | L1 | main | 0.35 | 16.7 | 11.66 | 2.03 | 4.8 | 2.66 | 0.0 | 0.86 | 1.31 |   |
| T11 | L1 | main | 0.367 | 16.7 | 11.23 | 1.9 | 4.98 | 2.65 | 0.0 | 0.58 | 1.12 |   |
| T11 | L1 | main | 0.383 | 16.7 | 11.56 | 1.96 | 5.0 | 2.62 | 0.0 | 0.84 | 1.14 |   |
| T11 | L1 | main | 0.4 | 16.7 | 11.07 | 1.89 | 4.81 | 2.63 | 0.0 | 0.66 | 1.08 |   |
| T11 | L1 | main | 0.417 | 16.7 | 11.58 | 1.95 | 4.71 | 2.7 | 0.0 | 0.87 | 1.35 |   |
| T11 | L1 | main | 0.433 | 16.7 | 10.7 | 1.87 | 4.44 | 2.5 | 0.0 | 0.67 | 1.22 |   |
| T11 | L1 | main | 0.45 | 16.7 | 11.27 | 2.01 | 4.47 | 2.58 | 0.0 | 0.91 | 1.3 |   |
| T11 | L1 | main | 0.467 | 16.7 | 11.3 | 1.96 | 4.62 | 2.58 | 0.0 | 0.82 | 1.32 |   |
| T11 | L1 | main | 0.483 | 16.7 | 11.35 | 1.93 | 4.84 | 2.59 | 0.0 | 0.88 | 1.11 |   |
| T11 | L1 | main | 0.5 | 16.7 | 11.43 | 1.81 | 5.0 | 2.67 | 0.0 | 0.85 | 1.1 |   |
| T11 | L1 | main | 0.517 | 16.7 | 11.27 | 1.82 | 5.09 | 2.55 | 0.0 | 0.87 | 0.94 |   |
| T11 | L1 | main | 0.533 | 16.7 | 11.33 | 1.9 | 4.85 | 2.64 | 0.0 | 0.74 | 1.2 |   |
| T11 | L1 | main | 0.55 | 16.7 | 11.38 | 1.83 | 4.9 | 2.54 | 0.0 | 0.85 | 1.26 |   |
| T11 | L1 | main | 0.567 | 16.7 | 11.33 | 1.84 | 5.01 | 2.6 | 0.0 | 0.77 | 1.11 |   |
| T11 | L1 | main | 0.583 | 16.7 | 11.82 | 1.96 | 5.07 | 2.55 | 0.0 | 0.88 | 1.36 |   |
| T11 | L1 | main | 0.6 | 16.7 | 11.55 | 1.86 | 5.06 | 2.67 | 0.0 | 0.76 | 1.2 |   |
| T11 | L1 | main | 0.617 | 16.7 | 11.63 | 2.03 | 5.03 | 2.63 | 0.0 | 0.87 | 1.07 |   |
| T11 | L1 | main | 0.633 | 16.7 | 11.62 | 1.91 | 5.05 | 2.59 | 0.0 | 0.72 | 1.35 |   |
| T11 | L1 | main | 0.65 | 16.7 | 11.68 | 2.0 | 4.98 | 2.56 | 0.0 | 0.87 | 1.27 |   |
| T11 | L1 | main | 0.667 | 16.7 | 11.4 | 1.96 | 4.91 | 2.58 | 0.0 | 0.75 | 1.2 |   |
| T11 | L1 | main | 0.683 | 16.7 | 11.27 | 1.83 | 4.86 | 2.52 | 0.0 | 0.77 | 1.29 |   |
| T11 | L1 | main | 0.7 | 16.7 | 11.53 | 1.94 | 4.85 | 2.68 | 0.0 | 0.69 | 1.37 |   |
| T11 | L1 | main | 0.717 | 16.7 | 11.56 | 1.91 | 4.93 | 2.57 | 0.0 | 0.86 | 1.29 |   |
| T11 | L1 | main | 0.733 | 16.7 | 11.15 | 1.97 | 4.78 | 2.53 | 0.0 | 0.82 | 1.05 |   |
| T11 | L1 | main | 0.75 | 16.7 | 11.32 | 1.81 | 4.8 | 2.55 | 0.0 | 0.88 | 1.28 |   |
| T11 | L1 | main | 0.767 | 16.7 | 11.67 | 1.9 | 4.96 | 2.58 | 0.0 | 0.93 | 1.3 |   |
| T11 | L1 | main | 0.783 | 16.7 | 11.75 | 1.88 | 5.07 | 2.71 | 0.0 | 0.79 | 1.3 |   |
| T11 | L1 | main | 0.8 | 16.7 | 11.71 | 1.96 | 5.13 | 2.61 | 0.0 | 0.82 | 1.19 |   |
| T11 | L1 | main | 0.817 | 16.7 | 12.05 | 1.9 | 5.28 | 2.68 | 0.0 | 0.85 | 1.34 |   |
| T11 | L1 | main | 0.833 | 16.7 | 11.65 | 1.79 | 5.14 | 2.63 | 0.0 | 0.8 | 1.29 |   |
| T11 | L1 | main | 0.85 | 16.7 | 11.64 | 1.96 | 4.91 | 2.6 | 0.0 | 0.83 | 1.34 |   |
| T11 | L1 | main | 0.867 | 16.7 | 11.32 | 1.87 | 5.07 | 2.57 | 0.0 | 0.63 | 1.18 |   |
| T11 | L1 | main | 0.883 | 16.7 | 11.56 | 1.86 | 5.03 | 2.56 | 0.0 | 0.85 | 1.26 |   |
| T11 | L1 | main | 0.9 | 16.7 | 11.61 | 1.88 | 4.96 | 2.6 | 0.0 | 0.84 | 1.33 |   |
| T11 | L1 | main | 0.917 | 16.7 | 11.47 | 1.87 | 5.0 | 2.67 | 0.0 | 0.65 | 1.28 |   |
| T11 | L1 | main | 0.933 | 16.7 | 11.65 | 1.93 | 5.03 | 2.52 | 0.0 | 0.84 | 1.33 |   |
| T11 | L1 | main | 0.95 | 16.7 | 11.21 | 1.86 | 4.91 | 2.54 | 0.0 | 0.79 | 1.11 |   |
| T11 | L1 | main | 0.967 | 16.7 | 11.34 | 2.0 | 4.79 | 2.51 | 0.0 | 0.73 | 1.31 |   |

… (25,876 more rows in the original file)

## level\_export\_0.9.4.csv

[Open the file](inputs/level_export_0.9.4.csv) · CSV table, 5 KB

| object\_id | level | segment | kind | x\_m | y\_m | width\_m | height\_m | runway\_m | start | gap\_class | last\_edit\_build | edited\_by | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L1-K01 | L1 | main | checkpoint | 0.0 | 0.4 |   |   |   |   |   | 0.8.4 | pnunez |   |
| L1-P01 | L1 | main | platform | 16.13 | 1.2 | 13.3 |   |   |   |   | 0.9.1 | pnunez |   |
| L1-N01 | L1 | main | lantern | 31.85 | 1.2 |   |   |   |   |   | 0.8.6 | pnunez |   |
| L1-G01 | L1 | main | gap | 44.07 | 1.2 | 3.0 |   | 3.6 | run | intro | 0.9.0 | pnunez |   |
| L1-E01 | L1 | main | ledge | 65.41 | 0.0 |   | 1.2 |   |   |   | 0.8.4 | pnunez |   |
| L1-P02 | L1 | main | platform | 80.78 | 1.2 | 8.8 |   |   |   |   | 0.9.0 | pnunez |   |
| L1-T01 | L1 | main | tumbleweed | 91.79 | 0.4 |   |   |   |   |   | 0.8.6 | pnunez |   |
| L1-K02 | L1 | main | checkpoint | 110.61 | 0.4 |   |   |   |   |   | 0.9.0 | pnunez |   |
| L1-G02 | L1 | main | gap | 122.35 | 1.2 | 3.2 |   | 4.8 | run | intro | 0.9.0 | pnunez |   |
| L1-N02 | L1 | main | lantern | 137.19 | 1.2 |   |   |   |   |   | 0.9.0 | pnunez |   |
| L1-E02 | L1 | main | ledge | 156.07 | 0.4 |   | 1.9 |   |   |   | 0.8.4 | pnunez | cape |
| L1-P03 | L1 | main | platform | 168.18 | 1.2 | 9.6 |   |   |   |   | 0.8.6 | pnunez |   |
| L1-T02 | L1 | main | tumbleweed | 188.54 | 0.0 |   |   |   |   |   | 0.9.0 | pnunez |   |
| L1-K03 | L1 | main | checkpoint | 201.05 | 0.8 |   |   |   |   |   | 0.9.1 | pnunez |   |
| L1-G03 | L1 | main | gap | 220.38 | 0.0 | 3.4 |   | 5.2 | run | intro | 0.9.0 | pnunez |   |
| L1-E03 | L1 | main | ledge | 235.71 | 1.2 |   | 1.4 |   |   |   | 0.8.6 | pnunez |   |
| L1-N03 | L1 | main | lantern | 254.82 | 0.0 |   |   |   |   |   | 0.8.4 | pnunez |   |
| L1-E04 | L1 | main | ledge | 270.65 | 0.0 |   | 2.1 |   |   |   | 0.8.6 | pnunez | cape |
| L1-P04 | L1 | main | platform | 282.38 | 0.0 | 5.3 |   |   |   |   | 0.9.0 | pnunez |   |
| L1-T03 | L1 | main | tumbleweed | 299.14 | 1.2 |   |   |   |   |   | 0.9.0 | pnunez |   |
| L1-K04 | L1 | main | checkpoint | 310.53 | 0.0 |   |   |   |   |   | 0.9.1 | pnunez |   |
| L2-K05 | L2 | main | checkpoint | 0.0 | 0.8 |   |   |   |   |   | 0.9.1 | pnunez |   |
| L2-P05 | L2 | main | platform | 18.44 | 0.8 | 11.4 |   |   |   |   | 0.9.0 | pnunez |   |
| L2-C01 | L2 | main | crab | 34.36 | 0.0 |   |   |   |   |   | 0.9.1 | pnunez |   |
| L2-E05 | L2 | main | ledge | 54.63 | 1.2 |   | 1.3 |   |   |   | 0.9.0 | pnunez |   |
| L2-G04 | L2 | main | gap | 68.51 | 0.8 | 3.2 |   | 1.35 | plant | planted | 0.9.3 | pnunez |   |
| L2-N04 | L2 | main | lantern | 83.1 | 1.2 |   |   |   |   |   | 0.8.4 | pnunez |   |
| L2-K06 | L2 | main | checkpoint | 102.53 | 0.4 |   |   |   |   |   | 0.8.4 | pnunez |   |
| L2-C02 | L2 | main | crab | 117.36 | 0.4 |   |   |   |   |   | 0.9.0 | pnunez |   |
| L2-G05 | L2 | main | gap | 132.98 | 1.2 | 4.15 |   | 3.2 | run | running | 0.9.0 | pnunez |   |
| L2-E06 | L2 | main | ledge | 155.11 | 1.2 |   | 1.95 |   |   |   | 0.8.6 | pnunez | cape |
| L2-P06 | L2 | main | platform | 168.08 | 0.8 | 9.7 |   |   |   |   | 0.9.0 | pnunez |   |
| L2-S01 | L2 | main | sluice | 183.59 | 0.8 |   |   |   |   |   | 0.9.3 | pnunez |   |
| L2-K07 | L2 | main | checkpoint | 197.67 | 0.0 |   |   |   |   |   | 0.9.0 | pnunez |   |
| L2-C03 | L2 | main | crab | 215.44 | 1.2 |   |   |   |   |   | 0.8.6 | pnunez |   |
| L2-T04 | L2 | main | tumbleweed | 236.37 | 1.2 |   |   |   |   |   | 0.8.6 | pnunez |   |
| L2-G06 | L2 | main | gap | 251.63 | 0.0 | 4.15 |   | 4.0 | run | running | 0.9.1 | pnunez |   |
| L2-E07 | L2 | main | ledge | 273.91 | 0.8 |   | 1.6 |   |   |   | 0.9.0 | pnunez |   |
| L2-N05 | L2 | main | lantern | 290.0 | 0.4 |   |   |   |   |   | 0.8.6 | pnunez |   |
| L2-E08 | L2 | main | ledge | 305.28 | 0.8 |   | 1.9 |   |   |   | 0.9.0 | pnunez | cape |
| L2-P07 | L2 | main | platform | 323.55 | 0.0 | 5.4 |   |   |   |   | 0.9.1 | pnunez |   |
| L2-K08 | L2 | main | checkpoint | 341.92 | 0.8 |   |   |   |   |   | 0.8.4 | pnunez |   |
| L3-K09 | L3 | main | checkpoint | 0.0 | 0.8 |   |   |   |   |   | 0.8.4 | pnunez |   |
| L3-P08 | L3 | main | platform | 15.04 | 0.0 | 10.6 |   |   |   |   | 0.9.0 | pnunez |   |
| L3-C04 | L3 | main | crab | 30.87 | 0.0 |   |   |   |   |   | 0.9.0 | pnunez |   |
| L3-G07 | L3 | main | gap | 47.79 | 0.0 | 4.2 |   | 1.35 | plant | planted | 0.8.6 | pnunez |   |
| L3-N06 | L3 | main | lantern | 66.97 | 0.0 |   |   |   |   |   | 0.9.1 | pnunez |   |
| L3-K10 | L3 | main | checkpoint | 84.98 | 0.4 |   |   |   |   |   | 0.8.4 | pnunez |   |
| L3-G08 | L3 | main | gap | 104.55 | 0.0 | 4.2 |   | 1.35 | plant | planted | 0.8.6 | pnunez |   |
| L3-C05 | L3 | main | crab | 127.55 | 0.8 |   |   |   |   |   | 0.8.6 | pnunez |   |
| L3-S02 | L3 | main | sluice | 142.28 | 1.2 |   |   |   |   |   | 0.9.3 | pnunez |   |
| L3-K11 | L3 | main | checkpoint | 163.19 | 0.4 |   |   |   |   |   | 0.8.4 | pnunez |   |
| L3-E09 | L3 | main | ledge | 174.52 | 0.0 |   | 1.5 |   |   |   | 0.8.4 | pnunez |   |
| L3-E10 | L3 | main | ledge | 187.96 | 0.8 |   | 1.95 |   |   |   | 0.9.0 | pnunez | cape |
| L3-G09 | L3 | main | gap | 199.09 | 0.8 | 4.15 |   | 5.2 | run | running | 0.9.1 | pnunez |   |
| L3-C06 | L3 | main | crab | 214.81 | 0.0 |   |   |   |   |   | 0.9.1 | pnunez |   |
| L3-N07 | L3 | main | lantern | 232.34 | 0.8 |   |   |   |   |   | 0.9.0 | pnunez |   |
| L3-K12 | L3 | main | checkpoint | 248.05 | 0.0 |   |   |   |   |   | 0.8.4 | pnunez |   |
| L3-G10 | L3 | main | gap | 264.31 | 0.0 | 4.25 |   | 5.2 | run | stretch | 0.8.4 | pnunez |   |

… (31 more rows in the original file)

## playtest\_round5\_report.pdf

[Open the file](inputs/playtest_round5_report.pdf) · PDF, 39 KB

```
--- page 1 of 3 ---
Ditch Rider Playtest Round 5   |   Llano Alto Healthcare, Digital Play Studio   |   Internal
Page 1
Ditch Rider: Playtest Round 5
Build 0.9.4. Sessions held 2 to 6 March 2026. Report dated 8 March 2026.
Svetlana Lynch, playtest research lead
1. What we did
Sixty patients aged 8 to 13 played the four levels from the start during treatment. Each child used the
tablet their own site uses, so the T11 sessions were on the main campus and the T8 sessions were at
Socorro, Belen and Española. Tablets were handed over as they come off the shelf, on the ward profile.
Children who turned the sound up were left to do so. A moderator sat nearby, answered questions about
the study and did not coach. Guardians gave consent and children gave assent. No names or record
numbers were kept.
Two further sessions, S08 and S32, were run by staff to check logging. They are in the telemetry file and
marked as staff.
T11
T8
All
Patients
34
26
60
Sound left muted
24
18
42
One hand free (line in the other arm, or arm boarded)
14
10
24
Played to the end
28
20
48
The twelve who stopped early were called to a procedure, finished treatment or fell asleep. None asked to
stop because of the game.
2. Round 5 beside Round 4
Round 4 used build 0.9.1 in the week of 2 February, with 36 patients on the same two tablets. Only totals
were kept from that round. The same definitions apply to both.
Measure
Round 4, build 0.9.1
Round 5, build 0.9.4
Silt crab cleared on the first attempt
76%
63%
Planted hops cleared on the first attempt
62%
61%
Sluice gates opened, with or without help
96%
93%
Sluice gates opened without help
91%
Not tallied yet. See
telemetry.
Falls where the landing was out of sight at the moment of the
jump, per session
1.9
0.4
Would play again tomorrow
83%
81%
Landing out of sight was coded from screen recordings by two coders, who agreed on 94 falls in every 100.
It covers landings beyond the edge of the screen or under the thumb.

--- page 2 of 3 ---
Ditch Rider Playtest Round 5   |   Llano Alto Healthcare, Digital Play Studio   |   Internal
Page 2
3. What children said and did
Session
Tablet
Note
S44
T11
"It just got me. I was watching it and it just got me." After the third crab he put the shovel away
and walked up to each one to see what would happen.
S27
T11
Heard the first crab, waited, dashed through. Told her brother, "You have to let it go first."
S15
T8
"The crabs are easy. The rocks are okay."
S03
T8
Carried by the bird once at the stepping stones. "The rocks are the worst part."
S38
T11
Cleared every stone in the Silt Flats. Carried by the bird twice in the storm and said the rain was
mean.
S40
T11
Nurse turned the first gate. Waited for her at the others. "I had to wait for Rosa to come back."
S13
T8
Pressed the gate button, then looked at the arm with the line in it and asked the moderator to
do the wheel.
S05
T11
Turned each gate twice because he liked it.
S17
T8
Blood pressure check in the middle of the talk with Tía Remedios. Looked back and asked what
she had said.
S28
T11
"I like that I can see over there before I go."
S57
T8
Asked whether the bird has a name.
S39
T11
Stopped at the water in Cottonwood Crossing to look at Paz upside down. Four children on T11
and two on T8 did the same.
S19
T8
Put the tablet down for lunch and picked it up at the same checkpoint. No comment.
No child mentioned the short pause at checkpoints, and no fall or hit was logged within two seconds of
one.
4. Telemetry file
One row per event. Blank where a column does not apply.
Column
Meaning
session_id, session_type
S01 to S62. Patient or staff.
device
T11 or T8
sound
Muted, or on at any level. Taken at the first checkpoint.
free_hands
Hands the patient could use, noted by the moderator at the start
clock_s
Seconds since the session started, interruptions removed
event, object_id
What happened, and where. Objects match the level export.
attempt
1 for the first try at that object in the session
result
gap_jump: landed or fell. crab_lunge: clear or hit. sluice_gate: unaided, helped
(someone else touched the tablet) or skipped.
launch_speed_mps, apex_m
Horizontal speed at take-off and highest point of the feet, recorded by the game
windup_ms
Time from the crab stopping to the start of its lunge

--- page 3 of 3 ---
Ditch Rider Playtest Round 5   |   Llano Alto Healthcare, Digital Play Studio   |   Internal
Page 3
Column
Meaning
dash_invuln_ms
Protected time of a dash started at that moment
hearts
Hearts left after the event
5. Next round
Round 6 is booked for 26 and 27 March on both tablets, with twenty patients on each, all new to the game.
```

## playtest\_telemetry\_0.9.4.csv

[Open the file](inputs/playtest_telemetry_0.9.4.csv) · CSV table, 306 KB

| session\_id | session\_type | device | sound | free\_hands | clock\_s | level | event | object\_id | attempt | result | launch\_speed\_mps | apex\_m | windup\_ms | dash\_invuln\_ms | hearts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S01 | patient | T11 | muted | 2 | 0.0 | L1 | session\_start |   |   |   |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 6.2 | L1 | level\_start |   |   |   |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 15.8 | L1 | checkpoint | L1-K01 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 34.0 | L1 | lantern\_lit | L1-N01 |   |   |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 43.2 | L1 | gap\_jump | L1-G01 | 1 | landed | 6.0 | 1.725 |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 71.6 | L1 | tumbleweed\_pass | L1-T01 | 1 | hit |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 79.1 | L1 | checkpoint | L1-K02 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 86.9 | L1 | gap\_jump | L1-G02 | 1 | landed | 6.0 | 1.734 |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 97.7 | L1 | lantern\_lit | L1-N02 |   |   |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 129.8 | L1 | tumbleweed\_pass | L1-T02 | 1 | clear |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 138.4 | L1 | checkpoint | L1-K03 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 149.1 | L1 | gap\_jump | L1-G03 | 1 | landed | 6.0 | 1.721 |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 168.6 | L1 | lantern\_lit | L1-N03 |   |   |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 192.6 | L1 | tumbleweed\_pass | L1-T03 | 1 | clear |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 203.7 | L1 | checkpoint | L1-K04 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 207.8 | L2 | level\_start |   |   |   |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 215.2 | L2 | checkpoint | L2-K05 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 232.1 | L2 | crab\_lunge | L2-C01 | 1 | clear |   |   | 600 | 200 | 5 |
| S01 | patient | T11 | muted | 2 | 248.1 | L2 | gap\_jump | L2-G04 | 1 | landed | 6.0 | 1.728 |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 256.5 | L2 | lantern\_lit | L2-N04 |   |   |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 266.8 | L2 | checkpoint | L2-K06 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 276.1 | L2 | crab\_lunge | L2-C02 | 1 | clear |   |   | 600 | 200 | 5 |
| S01 | patient | T11 | muted | 2 | 287.2 | L2 | gap\_jump | L2-G05 | 1 | landed | 6.0 | 1.723 |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 327.5 | L2 | sluice\_gate | L2-S01 | 1 | skipped |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 337.2 | L2 | checkpoint | L2-K07 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 347.9 | L2 | crab\_lunge | L2-C03 | 1 | hit |   |   | 600 | 200 | 5 |
| S01 | patient | T11 | muted | 2 | 352.3 | L2 | crab\_lunge | L2-C03 | 2 | clear |   |   | 600 | 200 | 4 |
| S01 | patient | T11 | muted | 2 | 359.1 | L2 | tumbleweed\_pass | L2-T04 | 1 | clear |   |   |   |   | 4 |
| S01 | patient | T11 | muted | 2 | 366.3 | L2 | gap\_jump | L2-G06 | 1 | landed | 6.0 | 1.724 |   |   | 4 |
| S01 | patient | T11 | muted | 2 | 410.4 | L2 | checkpoint | L2-K08 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 416.7 | L3 | level\_start |   |   |   |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 426.1 | L3 | checkpoint | L3-K09 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 448.0 | L3 | crab\_lunge | L3-C04 | 1 | clear |   |   | 600 | 200 | 5 |
| S01 | patient | T11 | muted | 2 | 456.9 | L3 | gap\_jump | L3-G07 | 1 | fell | 6.0 | 1.72 |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 460.6 | L3 | gap\_jump | L3-G07 | 2 | landed | 6.0 | 1.728 |   |   | 4 |
| S01 | patient | T11 | muted | 2 | 470.7 | L3 | lantern\_lit | L3-N06 |   |   |   |   |   |   | 4 |
| S01 | patient | T11 | muted | 2 | 481.3 | L3 | checkpoint | L3-K10 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 492.1 | L3 | gap\_jump | L3-G08 | 1 | landed | 6.0 | 1.724 |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 499.0 | L3 | crab\_lunge | L3-C05 | 1 | clear |   |   | 600 | 200 | 5 |
| S01 | patient | T11 | muted | 2 | 515.4 | L3 | sluice\_gate | L3-S02 | 1 | unaided |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 525.6 | L3 | checkpoint | L3-K11 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 552.0 | L3 | gap\_jump | L3-G09 | 1 | landed | 6.0 | 1.729 |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 563.2 | L3 | crab\_lunge | L3-C06 | 1 | hit |   |   | 600 | 200 | 5 |
| S01 | patient | T11 | muted | 2 | 567.5 | L3 | crab\_lunge | L3-C06 | 2 | clear |   |   | 600 | 200 | 4 |
| S01 | patient | T11 | muted | 2 | 574.7 | L3 | lantern\_lit | L3-N07 |   |   |   |   |   |   | 4 |
| S01 | patient | T11 | muted | 2 | 583.7 | L3 | checkpoint | L3-K12 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 593.2 | L3 | gap\_jump | L3-G10 | 1 | landed | 6.0 | 1.729 |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 602.2 | L3 | tumbleweed\_pass | L3-T05 | 1 | clear |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 611.2 | L3 | crab\_lunge | L3-C07 | 1 | hit |   |   | 600 | 200 | 5 |
| S01 | patient | T11 | muted | 2 | 615.8 | L3 | crab\_lunge | L3-C07 | 2 | clear |   |   | 600 | 200 | 4 |
| S01 | patient | T11 | muted | 2 | 634.3 | L3 | checkpoint | L3-K13 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 644.5 | L3 | gap\_jump | L3-G11 | 1 | fell | 6.0 | 1.726 |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 648.4 | L3 | gap\_jump | L3-G11 | 2 | landed | 6.0 | 1.724 |   |   | 4 |
| S01 | patient | T11 | muted | 2 | 662.0 | L3 | sluice\_gate | L3-S03 | 1 | unaided |   |   |   |   | 4 |
| S01 | patient | T11 | muted | 2 | 670.6 | L3 | lantern\_lit | L3-N08 |   |   |   |   |   |   | 4 |
| S01 | patient | T11 | muted | 2 | 688.5 | L3 | checkpoint | L3-K14 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 694.7 | L4 | level\_start |   |   |   |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 704.3 | L4 | checkpoint | L4-K15 |   | saved |   |   |   |   | 5 |
| S01 | patient | T11 | muted | 2 | 720.4 | L4 | crab\_lunge | L4-C08 | 1 | hit |   |   | 600 | 200 | 5 |

… (4,758 more rows in the original file)

## tuning\_export\_0.9.4.json

[Open the file](inputs/tuning_export_0.9.4.json) · JSON data, 2 KB

```
{
  "build": "0.9.4",
  "export_utc": "2026-03-06T23:12:40Z",
  "exported_by": "jyoshida",
  "data_branch": "release/0.9",
  "sim": {
    "advance": "on_render_frame",
    "render_interpolation": false,
    "gravity_mps2": 22.5,
    "target_fps": {
      "T11": 60,
      "T8": 30
    }
  },
  "paz_move": {
    "run_speed_mps": 6.0,
    "run_accel_per_tick": 0.4,
    "run_brake_per_tick": 0.6,
    "jump_launch_mps": 9.0,
    "coyote_time_s": 0.1,
    "jump_buffer_ticks": 8,
    "air_speed_gain": 0.0,
    "plant_on_stepping_stone": true,
    "mantle_rule": "feet_reach_ledge",
    "cape_glide_fall_mps": 2.4
  },
  "paz_dash": {
    "distance_m": 3.0,
    "duration_s": 0.2,
    "invuln_ticks": 12,
    "cooldown_s": 0.8
  },
  "paz_health": {
    "hearts_max": 5,
    "fall_cost_hearts": 1,
    "crab_hit_cost_hearts": 1,
    "tumbleweed_hit_cost_hearts": 1,
    "hit_invuln_s": 1.5,
    "refill_at_checkpoint": true
  },
  "silt_crab": {
    "windup_s": 0.6,
    "lunge_distance_m": 2.5,
    "lunge_speed_mps": 9.0,
    "recover_s": 1.4,
    "patrol_speed_mps": 1.1,
    "wake_radius_m": 5.0
  },
  "tumbleweed": {
    "roll_speed_mps": 3.2,
    "bounce_height_m": 0.9,
    "spawn_interval_s": 6.0,
    "warning_dust_s": 0.8
  },
  "lantern_bird": {
    "carry_after_falls": 3,
    "carry_speed_mps": 4.5
  },
  "sluice_gate": {
    "gesture": "two_finger_twist",
    "twist_degrees": 270,
    "progress_decay": false
  },
  "camera": {
    "look_ahead_m": 3.0,
    "follow_blend_per_tick": 0.12,
    "vertical_deadzone_m": 0.8,
    "zoom": 1.0
  },
  "checkpoint": {
    "save_on_touch": true,
    "save_on_app_suspend": true,
    "resume_to_play_s": 6.0
  },
  "dialogue": {
    "advance": "auto",
    "auto_advance_s": 3.0,
    "text_speed_cps": 28,
    "subtitles_default": false,
    "languages": [
      "en-US",
      "es-US"
    ]
  },
  "audio": {
    "mix_target_lufs": -18,
    "start_muted_on_ward_profile": true,
    "music_duck_db": -6
  },
  "vfx": {
    "crab_windup_glow": false,
    "lantern_glow": true,
    "rain_layers": 4,
    "storm_lightning": true,
    "headgate_beacon": true,
    "water_reflections": {
      "T11": "realtime",
      "T8": "realtime"
    },
    "shadow_resolution": {
      "T11": "full",
      "T8": "full"
    }
  },
  "hud": {
    "left_hand_mode": true,
    "layout_space": "fraction_of_screen_width",
    "hearts_visible": true
  },
  "session": {
    "rest_prompt_min": 20,
    "rest_prompt_skippable": true
  }
}
```

## work\_items\_and\_capacity.xlsx

[Open the file](inputs/work_items_and_capacity.xlsx) · Excel workbook, 9 KB

**Sheet: Work items**

| Item | Raised | Raised by | Title | Description | Engineering, days | Art and VFX, days | Level, days | UI and audio, days | QA, days | Frame cost | State |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DR-188 | 2025-10-21 | J. Yoshida | Fixed simulation step | Run the simulation at a fixed 60 steps a second on both tablets, with the drawn frame interpolated. Housekeeping. | 6 |   |   |   | 3 | Not profiled | Backlog, low |
| DR-189 | 2025-10-21 | J. Yoshida | Convert per-tick values to per-second | 214 values in 61 shared behaviour scripts. Scripts call each other, so it has to go in as one change. | 13 |   |   |   | 4 | None | Backlog, low |
| DR-190 | 2026-02-17 | A. Kelley | Crab glow back on | Re-author vfx\_crab\_glow for the new shell mesh and re-enable. | 0.5 | 1 |   |   | 0.5 | T11 +0.4 ms, T8 +1.5 ms while a crab is on screen | Backlog |
| DR-193 | 2026-02-19 | E. Abebe | Save checkpoints in the background | Checkpoint save holds the frame for about 0.15 s. Move it off the main thread. | 3 |   |   |   | 1 | Removes the pause at checkpoints | Proposed for 0.9.5 |
| DR-195 | 2026-02-04 | J. Yoshida | One-thumb sluice wheel, archived | Thumb-circle version removed in 0.9.3. Merge back if wanted. | 1.5 |   |   | 0.5 | 1 | None | Archived |
| DR-196 | 2026-02-24 | P. Nunez | Ask-for-help button at gates | Button shows a card the child can hold up to a nurse. | 0.5 |   |   | 0.5 | 0.5 | None | Proposed |
| DR-197 | 2026-02-24 | A. Kelley | L1 cottonwood parallax | Two more layers of trees behind the meadow. |   | 1.5 |   |   | 0.25 | T11 +0.3 ms, T8 +0.7 ms, L1 only | Proposed |
| DR-198 | 2026-02-25 | O. Schultz | Haptic tick when a lantern lights | Both tablets support it. | 1 |   |   | 0.5 | 0.5 | None | Proposed |
| DR-199 | 2026-02-25 | O. Schultz | Spanish voice for Abuelo Chon, L2 | Recorded 18 February. Needs edit and hook-up. |   |   |   | 1.5 | 0.5 | None | Proposed |
| DR-201 | 2026-03-09 | S. Cox | Raise jump launch speed (CR-019) | 9.0 to 9.6 m/s. | 0.1 |   |   |   | 1 | None | Awaiting CR |
| DR-202 | 2026-03-09 | S. Cox | Shorten planted hops (CR-020) | All planted hops to 3.6 m. |   |   | 1 |   | 0.5 | None | Awaiting CR |
| DR-203 | 2026-03-09 | S. Cox | Second tuning table for T8 | Separate movement and dash values for T8, chosen by model number at start-up. | 2 |   |   |   | 1.5 | None | Proposed |
| DR-204 | 2026-03-03 | A. Kelley | Painted water on T8 | Baked water in place of real-time reflections. T11 unchanged. | 0.5 | 2 |   |   | 0.5 | T8: takes out reflection\_ms, adds 0.5 ms | Proposed |
| DR-205 | 2026-03-03 | J. Yoshida | Reflections every second frame on T8 | Keeps the real-time look. Water updates at 15 a second. | 0.5 |   |   |   | 0.5 | T8: average saving 3.0 ms a frame | Proposed |
| DR-206 | 2026-03-03 | A. Kelley | Two rain layers instead of four | Both tablets. Storm only. |   | 1 |   |   | 0.5 | Halves rain\_ms | Proposed |
| DR-207 | 2026-03-03 | A. Kelley | Half-resolution shadows on T8 | T11 unchanged. |   | 0.5 |   |   | 0.25 | T8: -1.1 ms | Proposed |

**Sheet: Standard estimates**

| Small job | Engineering, days | Art and VFX, days | Level, days | UI and audio, days | QA, days |
|---|---|---|---|---|---|
| Change one data value in the tuning file | 0.1 |   |   |   | 0.1 |
| Change the width of one gap |   |   | 0.25 |   | 0.25 |
| Move or resize one on-screen control | 0.25 |   |   | 0.5 | 0.25 |
| Change the timing or colour of one effect |   | 0.5 |   |   | 0.25 |
| Swap one sound |   |   |   | 0.25 | 0.1 |
| Run one flash analysis on captured video |   |   |   |   | 0.25 |

**Sheet: Capacity to 25 March**

| Discipline | Lead | Days available, 11 to 25 March | Remarks |
|---|---|---|---|
| Engineering | J. Yoshida | 10.5 | One gameplay engineer. Half a day held back for build support. |
| Art and VFX | A. Kelley | 5 | Shared with the Child Life videos |
| Level design | P. Nunez | 3 |   |
| UI and audio | O. Schultz | 3 |   |
| QA | E. Abebe | 7.5 | Shared with Patient Portal |
| Key dates |   |   |   |
| Candidate build 0.9.5 cut | 2026-03-25 |   |   |
| Playtest Round 6, both tablets | 2026-03-26 |   |   |
| Content lock | 2026-04-03 |   |   |
| Pilot opens, main campus and five satellite clinics | 2026-04-20 |   |   |
