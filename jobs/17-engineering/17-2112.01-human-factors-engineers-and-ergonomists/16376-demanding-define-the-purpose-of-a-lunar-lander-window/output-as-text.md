# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HL2\_window\_concept\_paper.docx

[Open the file](output/HL2_window_concept_paper.docx) · Word document, 793 KB

Direct view during descent and just after landing on HL-2. Concept paper for Halvorsen Space Systems, RFCP-HL2-0417, April 2026. Contact: Luz Hollis, VP Engineering.

#### 1. Our answer

**The window is for the landing where the hazard map is wrong.** HL-2 chooses its landing point from the lidar map. If the map misses a crater or a field of large blocks there, the vehicle will fly to it. The crew’s only other view of the ground is a camera picture that comes through the same processor string, power bus and display as the map, so one fault can take both. A person looking through a window needs none of them. That is the one descent job we can support with evidence: an independent check of the chosen point, for large hazards, in time to move it.

What follows from that:

- **It works on profile S and not on profile F.** On S, all 120 people in your reference population can have the landing point in view for at least 35 seconds before commit. On F, none of them sees it at all, through any window, because the descent stage deck is in the way.

- **It calls for a window that is low and close, not large.** We recommend our Kestrel concept with its head lowered: 50.1 kg per station against your limit of 54.

- **It has limits.** The window will not find a 0.5 m rock, show the footpad, or help in the last 50 m. It may not work looking toward the Sun, at opportunities L3 and L4, until a test shows that it does.

- **If you choose F, do not buy a window for the landing.** The surface stay would then have to justify it alone, and we have no data that says it does.

The evidence is one trial of ours with twelve pilots. It supports the idea and leaves real gaps, which section 5 sets out. Every number here traces to a live workbook, which we can share.

#### 2. Purposes we considered

| **Purpose**                                                         | **Verdict**          | **Why**                                                                                                                                                                                                           |
|---------------------------------------------------------------------|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Check the chosen landing point independently of the map**         | Keep. Main purpose   | When the map missed a large hazard in our trial, pilots with only the map caught it in 15% of runs. With a window as well, they caught it in 63%.                                                                 |
| **After landing, see the horizon and the ground around the lander** | Keep. Second purpose | A tilt check that needs no power, and a view of crew working outside during the week on the surface. The same window does it at no extra mass. Nearest ground in view is 7.5 m forward of the vehicle centreline. |
| **Find every hazard above the touchdown limits**                    | Reject               | At the end of pitchover a 0.5 m rock spans 0.7 arcminutes, and 2.4 when the point goes out of view. A letter on the 20/20 line of an eye chart spans 5. This is the map’s job.                                    |
| **See the forward footpad at contact**                              | Reject               | It lies 70° below body horizontal. The deck edge cuts the view at 57° to 60°. Dust would hide it anyway.                                                                                                          |
| **Watch the last part of the descent**                              | Reject               | The landing point is behind the deck by then, and dust hides the surface from about 50 m.                                                                                                                         |
| **Give a better picture than a camera**                             | Reject               | In our trial people told safe from unsafe equally well with either (section 5).                                                                                                                                   |
| **Let the crew fly by eye**                                         | Reject               | The vehicle lands itself. The crew move the point or abort.                                                                                                                                                       |

**Table 1.** What a window could be for on HL-2, and what we concluded

##### Why not a second camera instead?

This is the strongest case against us. Your two planned cameras could show a hazard that the lidar missed, but they go dark with the map if the shared string fails. A camera with its own processor, power and display would not, and from the descent stage it would see past the deck. The window’s advantage is independence, not a better picture, and a separate camera would have that too. We have not tested a map with a camera beside it, so we cannot say the window is better. Section 9 proposes the test. No camera changes the time available, so the choice of profile matters either way.

#### 3. What the crew can see

All angles are measured down from body horizontal, a line parallel to the cabin floor. The harness holds every eye at X 2050. Two things can cut off the view down: the sill of the window and the front edge of the descent stage deck. Whichever is shallower wins. We can move the sill. Nobody can move the deck.

(picture: To-scale side view of HL-2 with sightlines from the crew eye past the window sill and deck edge)

**Figure 1.** Side view to scale, with sightlines. In A the vehicle is upright. Sightlines turn with the vehicle, so the bands hold at any pitch. Heights in B are eye heights above the cabin floor, in mm. The dotted outline is Kestrel before its head was lowered

The outboard edge of the sill, 95 mm of glass stack beyond the inboard edge, is the one that limits the view. For the recommended window that line falls just below the deck edge line for all 120 people. A lower sill or a longer pane would show them only more deck.

| **Point**                     | **X** | **WL** | **Point**                          | **X** | **WL**       |
|-------------------------------|-------|--------|------------------------------------|-------|--------------|
| **Sill, inboard clear edge**  | 2330  | 8020   | **Eye, range over 120 people**     | 2050  | 8586 to 8837 |
| **Sill, outboard clear edge** | 2419  | 7988   | **Deck edge**                      | 3700  | 6000         |
| **Head, inboard clear edge**  | 2679  | 8978   | **Footpad, front edge**            | 5200  | 0            |
| **Head, outboard clear edge** | 2768  | 8946   | **Clear width; lean, top forward** | 460   | 20°          |

**Table 2.** Recommended window in vehicle coordinates (mm, each station centred 500 left or right of centreline)

#### 4. How long they can see it, and why the profile matters

The check is useful only between the end of pitchover, when the crew first face the landing area, and commit, when the point can no longer be moved 100 m. From your tables that is 50 seconds on S and 12 on F.

(picture: Angle of the landing point below body horizontal against time for profiles S and F, with the time in view for each window)

**Figure 2.** Where the landing point sits, and for how long the shortest crew member sees it

On S the point starts 38° below body horizontal and sinks as the vehicle closes in. The shortest crew member loses it behind the deck at 35 seconds, 355 m up and 622 m short of the point, and has another 15 seconds to act before commit. The median person has it in view for 40 seconds.

On F the vehicle is pitched back 36° to 39° through this period, which tips the deck up into the view. The point is never less than 64.6° down. That is about 5° below the deck edge line of even the tallest person, and by commit it is about 12° below.

[TABLE]

**Table 3.** How far the trial carries to HL-2

These are nominal profiles. If the vehicle flew S pitched back 2° more than planned, the shortest person’s 35 seconds would become 30.

#### 5. What our trial shows, and how far it goes

In January our laboratory ran a trial, TR-26-03, that you have not seen. Twelve current test pilots stood at a full-size mock-up of our Vista window and judged simulated landing sites. Half the sites were safe. The rest had blocks of 3 m or larger, or a crater 15 m or more across, at the landing point. The pilot accepted the point or moved it. Each did 36 runs with the window alone, a camera picture alone, the hazard map alone, and the map and window together: 1,728 valid runs. In one third of the unsafe map runs, we made the map show the hazard as clear.

(picture: Trial results: catches with map and with map plus window; window against camera; cumulative time of catches)

**Figure 3.** Trial results. “Caught” means an unsafe point was moved. C shows the 45 catches made with map and window when the map was wrong

- **When the map was right, the window added nothing:** 96% caught without it, 97% with it.

- **When the map was wrong, the window made the difference:** 11 of 72 caught without it, 45 of 72 with it. That gain is 47 points, with a 95% range of 35 to 60. Eleven of the twelve pilots improved and one stayed level.

- **It cost some needless moves.** Pilots moved away from 7% of safe sites with the map and 12% with the window as well. Twelve pilots are too few to be sure that rise is real, but a needless move costs propellant and we would plan for it.

- **The window did not beat the camera.** It caught more unsafe sites, 90% against 78%, but sent people away from far more safe ones, 40% against 22%. Counting both kinds of error, the two are level (sensitivity d′ of 1.5 for each). People at the window were simply more ready to move.

Overall, the window raised catches from 69% to 85% of unsafe sites with the map. We do not rely on that figure, because it depends on how often we chose to make the map wrong.

| **In the trial**                                     | **On HL-2**                                        | **What that means**                                                                                        |
|------------------------------------------------------|----------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| Map wrong in one run in six, and pilots warned of it | Map rarely wrong, after a year of training with it | Crew may look out less. Treat 63% as a ceiling. One pilot said: “With the map I mostly looked at the map.” |
| Blocks of 3 m, craters of 15 m, or larger            | Limits are a 0.5 m rock and a 10° slope            | Supports large hazards only.                                                                               |
| Sun 9° up, 105° or 140° from the heading             | Sun 0.9° to 2.6° up, at four bearings              | Only L2 is close, and its Sun is lower (section 6).                                                        |
| Landing point held at 48° down, no time limit        | Point moves from 38° to 57° down and is then lost  | The times fit inside 35 seconds. Nobody was tested against the clock.                                      |
| Eleven men and one woman, eyes at 1720 mm, no helmet | Eyes at 1586 to 1837 mm, visor down                | We calculated the view for all 120 people. We did not test how well they judge it.                         |
| No map with a camera beside it                       | Two cameras planned, a separate one possible       | The trial cannot say window rather than camera.                                                            |

**Table 4.** Is the main purpose met? Recommended window, by opportunity and profile

#### 6. Light: when the check works and when it does not

Your four opportunities put the Sun all round the vehicle and very low. Figure 4 shows where it stands, and Table 4 says whether the crew’s check can be relied on.

(picture: Plan view of Sun bearing at each opportunity, and side view of a shade at opportunity L4)

**Figure 4.** Sun and window. A is drawn relative to the approach heading of 214°. B shows profile S, 0 to 35 seconds, for an eye at 1720 mm

|        | **Sun from heading** | **Sun elevation** | **Profile S**                                                                                                     | **Profile F**       |
|--------|----------------------|-------------------|-------------------------------------------------------------------------------------------------------------------|---------------------|
| **L1** | 171°, behind         | 2.0°              | **Probably.** No glare. Shadows fall away from the crew and the ground looks flatter. Not tested.                 | No. Deck in the way |
| **L2** | 122°, behind right   | 2.6°              | **Yes,** for large hazards, on the evidence so far. Bearing is inside our trial’s range, though the Sun is lower. | No. Deck in the way |
| **L3** | 37°, ahead right     | 1.5°              | **Not shown.** The Sun is outside the window’s field but lights the glass, which will haze the view.              | No. Deck in the way |
| **L4** | 12.5°, ahead         | 0.9°              | **No without a shade. Not shown with one.** The Sun is in the window.                                             | No. Deck in the way |

**Table 5.** Four concepts and the one we recommend (seconds are on profile S, before commit; F is zero for all)

**Use a shade at L4, not dark glass.** With the vehicle pitched back, the Sun sits 13° to 26° below body horizontal, above the landing point at 38° to 57°. An opaque shade pulled down to a line 32° below the eye hides the Sun and leaves the landing point clear for the whole approach at one setting. We already make a roll-up shade that stops anywhere on its track.

We also make a switchable tint, and it does not solve this. It darkens the whole pane, so it dims the ground as much as the Sun. We estimate that glare would leave about 5% of the ground’s contrast with the glass clear and the same 5% with it dark, while level ground falls from about 49 to 1.4 cd/m². With the shade set, about a third of the contrast is left, because sunlight still strikes the glass below it. The tint may still earn its place during the surface stay.

**Low Sun hides ground at every opportunity.** A 3 m block cast a 19 m shadow in our trial. At your site it casts 66 to 191 m, and any slope facing away from the Sun by more than 1° to 3° is black. If the landing point lies in shadow, the crew have no check. They should say so rather than call it clear.

**After landing, the second purpose is met on either profile.** At the platform setting used for descent, all 120 people can see the horizon with the vehicle tilted up to 8°. At L4 the Sun stands just above that horizon and inside the window’s field, so there the crew should read the horizon to the left of the Sun.

**None of this is a reason to give up an opportunity.** The vehicle can land at all four as it does today. Until the light test in section 9 is done, claim the crew’s check at L2 only.

#### 7. The window we recommend

We recommend Kestrel with its head lowered by shortening the pane 150 mm. It is the only one of our concepts that gives everyone enough time and stays within your mass limit.

| **Concept**               | **Mass, kg** | **With 5% tolerance** | **Least view** | **Median view** | **Finding**                                                                       |
|---------------------------|--------------|-----------------------|----------------|-----------------|-----------------------------------------------------------------------------------|
| **Vista**                 | 50.9         | 53.5                  | 3 s            | 23 s            | Sill too high and fixed to the main ring frame. Only 61 of 120 people get 22.3 s. |
| **Kestrel, as drawn**     | 56.8         | 59.6                  | 35 s           | 40 s            | Right view, too heavy.                                                            |
| **Deepwell**              | 67.0         | 70.4                  | 35 s           | 40 s            | The extra glass below looks at the deck. No gain for 17 kg more than our choice.  |
| **Split**                 | 50.5         | 53.0                  | 0 s            | 0 s             | Upper sill too high. The chin port sees only the deck, for everyone.              |
| **Kestrel, head lowered** | **50.1**     | **52.6**              | **35 s**       | **40 s**        | **Our choice.** Same view as Kestrel, 6.7 kg lighter.                             |

**Table 6.** Comments and replacement wording

We use 22.3 seconds as the test of enough time, because nine in ten of the trial’s catches were made by then. Figure 5 shows why Vista, the widest pane we offer and the window used in the trial, fails. Raising the platform to 150 mm does not rescue the shortest person: at that setting she has 3 seconds. Her eye is simply too close to the level of the sill.

(picture: Seconds in view on profile S for each of 120 people with Vista and with Kestrel, head lowered)

**Figure 5.** Time in view on S for each person in CRP-120, standing at their highest usable platform setting

- **Platform.** Each person stands at the highest setting that keeps the hand grip in reach, the helmet clear of the overhead and the horizon in view. Only 41 of the 120 can use the full 150 mm, because the grip is fixed. Everyone has a setting that works.

- **Pane length.** Kestrel’s was 1170 mm. The horizon at 8° of tilt needs at least 1005 mm. Your mass limit, with our tolerance, allows 1049. We chose 1020.

- **Sill.** It can rise by 15 mm before the shortest person’s view suffers. It should be held as a controlled dimension.

- **Shade.** It has not been weighed. It must fit in the 1.4 kg left under the limit.

- **Crew procedure.** One crew member should look out and judge the point before looking at the map. Otherwise the map will lead the eye. This is our advice and has not been tested.

#### 8. Your draft requirements

W-1, W-2, W-7 and W-8 cannot be met by any window on this vehicle. The others can stand, with the changes shown.

| **No.**  | **Verdict and reason**                                                                           | **Wording we would use**                                                                                                                                                                                                                                            |
|----------|--------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **W-1**  | **Replace.** The deck hides the point before commit, and near touchdown it is under the vehicle. | The selected landing point shall be in direct view of each crew member for at least 30 s without a break between the end of pitchover and commit.                                                                                                                   |
| **W-2**  | **Delete.** The deck hides the footpad from every eye position.                                  | None for direct view. If footpad state matters, use contact sensors, and the downward camera once dust has settled.                                                                                                                                                 |
| **W-3**  | **Keep, made testable.**                                                                         | Every member of CRP-120, suited and in the locked harness, shall meet W-1 and W-4 at a platform setting that also meets the grip and overhead limits of HL2-CSD-0118.                                                                                               |
| **W-4**  | **Keep, clarified.** Needs a view from 8° above to 8° below body horizontal.                     | After landing, the local horizon ahead shall be in direct view from each station, at the descent platform setting, with the vehicle at rest and tilted up to 8° in any direction.                                                                                   |
| **W-5**  | **Keep, with tolerance.**                                                                        | Window assembly mass, including shade and manufacturing tolerance, shall not exceed 54 kg per crew station.                                                                                                                                                         |
| **W-6**  | **Keep as written.** Our clear opening fits. Frame width is still to be drawn.                   | No change.                                                                                                                                                                                                                                                          |
| **W-7**  | **Replace.** The eye cannot resolve a 0.5 m rock at these ranges.                                | Direct view shall allow each crew member to detect blocks of 3 m or larger, or a crater 15 m or more across, at the selected landing point in time to move it 100 m. Smaller hazards, down to the touchdown limits, shall be detected by the hazard map.            |
| **W-8**  | **Replace.** No window meets W-1 or W-7 on F, and light differs by opportunity.                  | The approach profile shall keep the selected landing point above the deck edge line of every crew member for at least 30 s before commit. For each landing opportunity, the program shall state whether the crew check is claimed. Landing without it is permitted. |
| **W-9**  | **New.** The view depends on a deck we do not control.                                           | Nothing fitted to the vehicle shall break the sightline from any crew eye position past the deck edge at X 3700, WL 6000.                                                                                                                                           |
| **W-10** | **New.** Independence is the whole point.                                                        | The crew check shall not depend on the processor string or power bus that carries the hazard map.                                                                                                                                                                   |
| **W-11** | **New.** Needed for L4.                                                                          | An opaque shade, set before descent, shall keep the Sun from the crew member’s eyes without covering the landing point while W-1 is being met.                                                                                                                      |

**Table 7.** Tests, least costly first

The 30 seconds in W-1 sits between the 22.3 that nine in ten catches needed and the 35 that S gives. A 3 m block reaches 5 arcminutes, the size of that eye-chart letter, about 8 seconds after pitchover. That leaves the shortest person 27 seconds to judge it, so there is little to spare.

#### 9. What we do not know, and the cheapest way to find out

- **How often the map misses a large hazard.** This decides what the check is worth. If it were one landing in 100, the trial rates would give about 5 more catches and 50 more needless moves in every 1,000 landings. Your bench tests in the fall will tell. Please count misses of 3 m blocks and 15 m craters separately.

- **Whether a trusting crew will look out.** Our pilots had been warned that the map could be wrong. Yours will have had a year of it being right.

- **Whether a camera beside the map would do as well as a window.** If it would, the case for the window in descent is gone.

- **Whether the ground can be read toward the Sun,** through sunlit glass and a visor, at L3 and L4.

- **How tall the crew are by day 8.** Your data are for people standing on Earth. Spines lengthen in space, and people may slump in a harness. A 40 mm slump costs the shortest person 2 seconds. Growth of 50 mm would leave three of the tallest with no platform setting that fits.

| **Test**                   | **What it needs**                                                                                                                                                                                                                                  | **What it settles**                                                       |
|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| **1. Light bench**         | Our 300 mm glass coupons, our shade, your visor, and a lamp set at the L1 to L4 angles of Table 4                                                                                                                                                  | Whether L1, L3 and L4 can be claimed, and shade against tint              |
| **2. Sightline check**     | A plywood sill and deck edge in your crew station mock-up, with the shortest and tallest people you have                                                                                                                                           | The geometry, the platform rule and posture                               |
| **3. Trial, second round** | Our existing rig, with the point moving as on S and lost at 35 s, visor down, people across your size range, hazards from 0.5 to 3 m. Three groups: map alone, map and window, map and camera. Each person meets one missed hazard without warning | Whether the check is real when failure is rare, and window against camera |

Tests 1 and 2 are small enough to aim for before your June review. Test 3 is the least costly one that would settle the purpose itself. With one surprise per person, 25 people in each group would give better than a nine in ten chance of confirming a gain as large as ours. If the camera does as well as the window there, the window loses its descent job, and we would tell you so.

## HL2\_window\_workbook.xlsx

[Open the file](output/HL2_window_workbook.xlsx) · Excel workbook, 238 KB

**Sheet: Start**

| HL-2 descent windows: the workbook behind the paper |   |   |   |
|---|---|---|---|
| Natoma Pressure Window Company, for RFCP-HL2-0417. Live: change a yellow cell and everything follows. |   |   |   |
| To try a change |   |   |   |
| 1.  Bench: type a sill height, pane length, person or platform setting. The drawings and the 120-person counts move with it. |   |   |   |
| 2.  Inputs: move the deck edge, change the grip limits, add a pitch error, force one platform setting for everyone. |   |   |   |
| 3.  Concepts: the four rev B concepts, the recommended one, and your Bench design side by side. |   |   |   |
| 4.  Paper numbers: shows which printed numbers your change would alter. |   |   |   |
| Where it comes out now |   |   |   |
|   | Vista | Kestrel, head lowered | Bench design |
| Landing point in view before commit, profile S: least, s | 3 | 35 | 35 |
| median, s | 23 | 40 | 40 |
| Landing point in view before commit, profile F: most, s | 0 | 0 | 0 |
| People with time for 9 in 10 catches, of 120 (profile S) | 61 | 120 | 120 |
| People who keep the horizon at full tilt, of 120 | 120 | 120 | 120 |
| Mass per station, kg | 50.9248 | 50.1128 | 50.1128 |
| Mass with tolerance, kg | 53.471 | 52.6184 | 52.6184 |
| Within mass limit with tolerance? | yes | yes | yes |
| Time from end of pitchover to commit, S, s | 50 |   |   |
| Time from end of pitchover to commit, F, s | 12 |   |   |
| Printed numbers that still match, of 61 | 61 |   |   |
| Colours |   |   |   |
| Yellow, blue type: an input you can change |   |   |   |
| Green: a result worth reading |   |   |   |
| White: working |   |   |   |
| Sheets |   |   |   |
| Bench:  One window, one person, one platform, with to-scale drawings |   |   |   |
| Inputs:  Vehicle, crew station, suit, limits |   |   |   |
| Concepts:  Geometry, mass and crew counts for six windows |   |   |   |
| Crew:  All 120 people, all six windows |   |   |   |
| Profile S, Profile F:  Second by second, with the angle to the landing point |   |   |   |
| Light:  Sun, shade and tint at L1 to L4 |   |   |   |
| Trial, Trial runs:  TR-26-03, every run and the re-analysis |   |   |   |
| Paper numbers, Sources:  Cross-check and assumptions |   |   |   |
| Drawing data:  Points behind the Bench drawings |   |   |   |

**Sheet: Bench**

| Bench: change a window, a person or a platform and see what moves |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Type in the yellow cells. Leave a "your change" cell blank to keep the concept as it is. |   |   |   |   |   |   |
| Window |   |   |   | What this person gets |   |   |
| Start from concept | Kestrel, head lowered |   |   | Setting fits grip and overhead? | yes |   |
| Dimension, mm or deg | From concept | Your change | Used | Sill cuts the view at | 58.3253 | deg below body horizontal |
| Sill, X | 2330 |   | 2330 | Deck edge cuts the view at | 57.46 | deg below body horizontal. No window changes this |
| Sill, height | 1020 |   | 1020 | Look-down limit | 57.46 | the shallower of the two |
| Clear length along glass | 1020 |   | 1020 | Set by | deck edge |   |
| Lean from vertical, deg | 20 |   | 20 | Look-up limit | 26.6243 | deg above body horizontal. Needs to reach the tilt limit |
| Clear width | 460 |   | 460 | Horizon in view at full tilt? | yes |   |
| Stack depth | 95 |   | 95 | Profile S: landing point in view before commit | 35 | s, from the end of pitchover |
|   |   |   |   | Profile F: landing point in view before commit | 0 | s, from the end of pitchover |
| Person |   |   |   | Catch time, 90th percentile, our trial | 22.3 | s |
| Pick someone from CRP-120 | CRP-052 |   |   | Margin on profile S | 12.7 | s |
| Barefoot, mm | From CRP-120 | Your change | Used | Mass per station | 50.1128 | kg |
| Stature | 1512 |   | 1512 | Mass with tolerance | 52.6184 | kg. Limit is on the Inputs sheet |
| Eye height | 1391 |   | 1391 | Opening inside window zone? | yes |   |
| Elbow height | 961 |   | 961 |   |   |   |
|   |   |   |   | What all 120 get with this window |   |   |
| Platform |   |   |   | Platform setting fits | 120 | people of 120 |
| Lowest setting that keeps the grip in reach |   |   | 50 | Horizon at full tilt | 120 | people of 120 |
| Highest setting (grip and overhead) |   |   | 150 | Seconds on S, least | 35 | s |
| Platform setting (blank = highest that fits) |   |   | 150 | Seconds on S, median | 40 | s |
| Eye above cabin floor, suited |   |   | 1586 | Seconds on F, most | 0 | s |
| Moment in profile S to draw, s after pitchover |   |   | 0 | People with 90th percentile catch time | 120 | people of 120, on S |
| Can this person see the footpad? |   |   |   |   |   |   |
| Front edge of footpad lies at |   |   | 69.8531 |   |   |   |
| Deck edge cuts the view at |   |   | 57.46 |   |   |   |
| Split chin port looks down no shallower than |   |   | 63.186 |   |   |   |
| Footpad in view through any window? |   |   | no, deck in the way |   |   |   |
| Anything but deck through the Split chin port? |   |   | no |   |   |   |

(2 charts on this sheet)

**Sheet: Inputs**

| Inputs: vehicle, crew station, criteria |   |   |   |
|---|---|---|---|
| Yellow cells are yours to change. Everything else in the book follows. |   |   |   |
| Crew station |   |   |   |
| Eye position, X | 2050 | mm | HL2-CSD-0118 s1. Harness fixes it for every user |
| Platform, lowest setting | 0 | mm | HL2-CSD-0118 s1 |
| Platform, highest setting | 150 | mm | HL2-CSD-0118 s1 |
| Platform step | 25 | mm | HL2-CSD-0118 s1 |
| Force one platform setting for everyone (blank = each person at their own highest usable setting) |   | mm | Try 0, 75 or 150. The Crew sheet then counts who is outside the grip or overhead limits |
| Hand controller grip above floor | 1100 | mm | HL2-CSD-0118 s1 |
| Grip may be this far below suited elbow | 150 | mm | HL2-CSD-0118 s1 |
| Grip may be this far above suited elbow | 50 | mm | HL2-CSD-0118 s1 |
| Overhead above floor | 2130 | mm | HL2-CSD-0118 s1 and HL2-GA-0231 |
| Clearance, helmet crown to overhead | 25 | mm | HL2-CSD-0118 s1 |
| Suit and body |   |   |   |
| Boot sole, added to eye, elbow and stature | 45 | mm | HL2-CSD-0118 s2 |
| Helmet crown above top of head | 85 | mm | HL2-CSD-0118 s2 |
| Visor lower edge of vision, below horizontal | 78 | deg | HL2-CSD-0118 s2 |
| Visor transmittance | 0.86 |   | HL2-CSD-0118 s2 |
| Posture change, eye height | 0 | mm | What-if. Slumping in harness is negative; spine growth after days in space is positive |
| Posture change, elbow height | 0 | mm | What-if, as above |
| Posture change, stature | 0 | mm | What-if, as above |
| Vehicle |   |   |   |
| Cabin floor, WL | 7000 | mm | HL2-GA-0231 rev C |
| Forward deck edge, X | 3700 | mm | HL2-GA-0231 rev C note 4. Includes blanket close-out |
| Forward deck edge, WL | 6000 | mm | HL2-GA-0231 rev C |
| Footpad front edge, X (at WL 0) | 5200 | mm | HL2-GA-0231 rev C |
| Window zone, aft X | 2250 | mm | HL2-GA-0231 rev C note 3 |
| Window zone, forward X | 2950 | mm | HL2-GA-0231 rev C note 3 |
| Window zone, top above floor | 2150 | mm | HL2-GA-0231 rev C note 3 (WL 9150) |
| Flight |   |   |   |
| Commit: last second with at least this much redesignation radius | 100 | m | HL-2 approach profiles rev 4, Read me |
| What-if: pitch error added to both profiles (+ is further back) | 0 | deg | Profiles are nominal. No dispersions were supplied |
| Landing tilt limit | 8 | deg | RFCP-HL2-0417 s3 |
| Dust hides the surface below this altitude | 50 | m | RFCP-HL2-0417 s4 |
| Window limits and light |   |   |   |
| Mass limit per station | 54 | kg | RFCP-HL2-0417 W-5 |
| Tolerance on our areal mass | 0.05 |   | SN-441, quoted on the concept sheet Notes |
| Solar illuminance, square to the Sun | 133000 | lux | RFCP-HL2-0417 s5 |
| Soil albedo | 0.12 |   | RFCP-HL2-0417 s5 |
| Window stack transmittance, clear | 0.71 |   | Natoma 300 mm coupon measurement |
| Window stack transmittance, tint dark | 0.02 |   | Natoma 300 mm coupon measurement |
| Window haze, new glass | 0.004 |   | Natoma 300 mm coupon measurement |
| Shade edge line, below body horizontal | 32 | deg | Our choice: below the Sun, above the landing point, all the way down profile S |

**Sheet: Concepts**

| Window concepts: geometry and mass |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Dimensions in mm, heights above cabin floor, X forward of vehicle centreline. First four columns are the NPW rev B sheet. Column G follows the Bench sheet. |   |   |   |   |   |   |   |
| Item | Vista | Kestrel | Deepwell | Split (upper pane) | Kestrel, head lowered | Bench design | Note |
| Sill, X | 2350 | 2330 | 2330 | 2350 | 2330 | 2330 |   |
| Sill, height | 1240 | 1020 | 800 | 1450 | 1020 | 1020 |   |
| Clear length along glass | 870 | 1170 | 1400 | 650 | 1020 | 1020 | Recommended: 150 shorter than rev B, inside the 200 allowed |
| Lean from vertical, deg | 0 | 20 | 20 | 0 | 20 | 20 |   |
| Clear width | 560 | 460 | 460 | 560 | 460 | 460 |   |
| Stack depth | 95 | 95 | 110 | 95 | 95 | 95 | Outboard clear edge is carried square to the glass by this much |
| Pane areal mass, kg/m2 | 74 | 74 | 74 | 74 | 74 | 74 |   |
| Frame and seal, kg/m | 5.2 | 5.2 | 5.2 | 5.2 | 5.2 | 5.2 |   |
| Chin port, kg | 0 | 0 | 0 | 11 | 0 | 0 | Split only |
| Sill, outboard edge, X | 2445 | 2419.27 | 2433.37 | 2445 | 2419.27 | 2419.27 | Computed, not typed |
| Sill, outboard edge, height | 1240 | 987.508 | 762.378 | 1450 | 987.508 | 987.508 | This edge, not the inboard one, sets the look-down limit |
| Head, inboard edge, X | 2350 | 2730.16 | 2808.83 | 2350 | 2678.86 | 2678.86 |   |
| Head, inboard edge, height | 2110 | 2119.44 | 2115.57 | 2100 | 1978.49 | 1978.49 |   |
| Head, outboard edge, X | 2445 | 2819.43 | 2912.19 | 2445 | 2768.13 | 2768.13 | For Kestrel this outboard head edge sets the look-up limit |
| Head, outboard edge, height | 2110 | 2086.95 | 2077.95 | 2100 | 1945.99 | 1945.99 |   |
| Assembly mass per station, kg | 50.9248 | 56.7788 | 67 | 50.52 | 50.1128 | 50.1128 |   |
| Mass with tolerance, kg | 53.471 | 59.6177 | 70.35 | 53.046 | 52.6184 | 52.6184 |   |
| Within mass limit with tolerance? | yes | no | no | yes | yes | yes |   |
| Clear opening inside window zone? | yes | yes | yes | yes | yes | yes | Frame width is not on the rev B sheet, so this checks the clear opening only |
| Highest eye that still sees the horizon at full tilt | 2054.49 | 1978.81 | 1956.77 | 2044.49 | 1845.07 | 1845.07 |   |
| Lowest eye for which the deck, not the sill, sets the limit | 1945.02 | 1560.56 | 1295.79 | none | 1560.56 | 1560.56 | Where the sill line and the deck-edge line cross. Taller than this, more glass below buys nothing |
| Crew population, from the Crew sheet |   |   |   |   |   |   |   |
| People with a platform setting that fits grip and overhead | 120 | 120 | 120 | 120 | 120 | 120 |   |
| People who can see the horizon at full tilt as well | 120 | 120 | 120 | 120 | 120 | 120 |   |
| Least look-down limit, deg | 41.2167 | 57.46 | 57.46 | 18.9988 | 57.46 | 57.46 |   |
| Seconds of view before commit, profile S: least | 3 | 35 | 35 | 0 | 35 | 35 |   |
| median | 23 | 40 | 40 | 0 | 40 | 40 |   |
| most | 35 | 42 | 42 | 9 | 41 | 41 |   |
| Seconds of view before commit, profile F: most | 0 | 0 | 0 | 0 | 0 | 0 |   |
| People with at least the 90th percentile catch time on S | 61 | 120 | 120 | 0 | 120 | 120 | 90th percentile catch time is on the Trial sheet |
| People for whom the deck edge sets the limit | 0 | 120 | 120 | 0 | 120 | 120 |   |
| Split: the count above is for its upper pane. Its chin port looks down too steeply to clear the deck edge for anyone; the check is on the Bench sheet. |   |   |   |   |   |   |   |

**Sheet: Crew**

| Every person in CRP-120, at every concept |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rule: each person stands at the highest platform setting that keeps the grip in reach, the helmet clear of the overhead and, if they can, the horizon in view at full landing tilt. Force one setting for all on the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seconds count from the end of pitchover to the last whole second the landing point is above the limit, and stop at commit. 1 = yes, 0 = no. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ref\_id | sex | Stature | Eye height | Elbow height | Suited eye above platform | Lowest setting (grip) | Highest setting (grip, overhead) | Vista |   |   |   |   |   | Kestrel |   |
|   |   |   |   |   |   |   |   | Setting used | Eye above floor | Look-down limit, deg | Horizon at full tilt? | S: seconds in view | F: seconds in view | Setting used | Eye above floor |
| CRP-001 | M | 1886 | 1786 | 1166 | 1831 | 0 | 25 | 25 | 1856 | 57.3306 | 1 | 35 | 0 | 25 | 1856 |
| CRP-002 | F | 1728 | 1615 | 1057 | 1660 | 0 | 125 | 125 | 1785 | 54.0665 | 1 | 26 | 0 | 125 | 1785 |
| CRP-003 | F | 1646 | 1524 | 1062 | 1569 | 0 | 125 | 125 | 1694 | 48.9753 | 1 | 14 | 0 | 125 | 1694 |
| CRP-004 | F | 1731 | 1630 | 1097 | 1675 | 0 | 100 | 100 | 1775 | 53.5609 | 1 | 25 | 0 | 100 | 1775 |
| CRP-005 | M | 1872 | 1753 | 1189 | 1798 | 0 | 0 | 0 | 1798 | 54.7059 | 1 | 28 | 0 | 0 | 1798 |
| CRP-006 | F | 1555 | 1459 | 1019 | 1504 | 0 | 150 | 150 | 1654 | 46.3454 | 1 | 10 | 0 | 150 | 1654 |
| CRP-007 | F | 1601 | 1507 | 1010 | 1552 | 0 | 150 | 150 | 1702 | 49.4703 | 1 | 15 | 0 | 150 | 1702 |
| CRP-008 | F | 1684 | 1568 | 1070 | 1613 | 0 | 125 | 125 | 1738 | 51.5795 | 1 | 20 | 0 | 125 | 1738 |
| CRP-009 | F | 1718 | 1611 | 1083 | 1656 | 0 | 100 | 100 | 1756 | 52.5658 | 1 | 22 | 0 | 100 | 1756 |
| CRP-010 | M | 1788 | 1675 | 1137 | 1720 | 0 | 50 | 50 | 1770 | 53.3035 | 1 | 24 | 0 | 50 | 1770 |
| CRP-011 | F | 1602 | 1487 | 996 | 1532 | 25 | 150 | 150 | 1682 | 48.214 | 1 | 13 | 0 | 150 | 1682 |
| CRP-012 | F | 1651 | 1539 | 1032 | 1584 | 0 | 150 | 150 | 1734 | 51.3543 | 1 | 19 | 0 | 150 | 1734 |
| CRP-013 | F | 1546 | 1435 | 947 | 1480 | 75 | 150 | 150 | 1630 | 44.6351 | 1 | 7 | 0 | 150 | 1630 |
| CRP-014 | M | 1868 | 1758 | 1182 | 1803 | 0 | 0 | 0 | 1803 | 54.9466 | 1 | 29 | 0 | 0 | 1803 |
| CRP-015 | M | 1719 | 1598 | 1080 | 1643 | 0 | 125 | 125 | 1768 | 53.1996 | 1 | 24 | 0 | 125 | 1768 |
| CRP-016 | F | 1701 | 1591 | 1054 | 1636 | 0 | 150 | 150 | 1786 | 54.1164 | 1 | 26 | 0 | 150 | 1786 |
| CRP-017 | M | 1790 | 1689 | 1119 | 1734 | 0 | 75 | 75 | 1809 | 55.2316 | 1 | 29 | 0 | 75 | 1809 |
| CRP-018 | M | 1800 | 1680 | 1127 | 1725 | 0 | 75 | 75 | 1800 | 54.8025 | 1 | 28 | 0 | 75 | 1800 |
| CRP-019 | M | 1747 | 1640 | 1126 | 1685 | 0 | 75 | 75 | 1760 | 52.7791 | 1 | 23 | 0 | 75 | 1760 |
| CRP-020 | M | 1854 | 1737 | 1153 | 1782 | 0 | 50 | 50 | 1832 | 56.2876 | 1 | 32 | 0 | 50 | 1832 |
| CRP-021 | F | 1599 | 1495 | 1008 | 1540 | 0 | 150 | 150 | 1690 | 48.7241 | 1 | 14 | 0 | 150 | 1690 |
| CRP-022 | F | 1623 | 1524 | 1047 | 1569 | 0 | 150 | 150 | 1719 | 50.4898 | 1 | 17 | 0 | 150 | 1719 |
| CRP-023 | F | 1668 | 1575 | 1062 | 1620 | 0 | 125 | 125 | 1745 | 51.9683 | 1 | 21 | 0 | 125 | 1745 |
| CRP-024 | M | 1828 | 1723 | 1152 | 1768 | 0 | 50 | 50 | 1818 | 55.6517 | 1 | 30 | 0 | 50 | 1818 |
| CRP-025 | F | 1599 | 1490 | 993 | 1535 | 25 | 150 | 150 | 1685 | 48.4064 | 1 | 13 | 0 | 150 | 1685 |
| CRP-026 | F | 1680 | 1565 | 1029 | 1610 | 0 | 150 | 150 | 1760 | 52.7791 | 1 | 23 | 0 | 150 | 1760 |
| CRP-027 | M | 1747 | 1645 | 1102 | 1690 | 0 | 100 | 100 | 1790 | 54.3148 | 1 | 27 | 0 | 100 | 1790 |
| CRP-028 | M | 1713 | 1601 | 1061 | 1646 | 0 | 125 | 125 | 1771 | 53.3552 | 1 | 24 | 0 | 125 | 1771 |
| CRP-029 | M | 1814 | 1702 | 1137 | 1747 | 0 | 50 | 50 | 1797 | 54.6574 | 1 | 28 | 0 | 50 | 1797 |
| CRP-030 | F | 1696 | 1603 | 1064 | 1648 | 0 | 125 | 125 | 1773 | 53.4583 | 1 | 24 | 0 | 125 | 1773 |
| CRP-031 | M | 1778 | 1654 | 1124 | 1699 | 0 | 75 | 75 | 1774 | 53.5097 | 1 | 24 | 0 | 75 | 1774 |
| CRP-032 | F | 1728 | 1625 | 1120 | 1670 | 0 | 75 | 75 | 1745 | 51.9683 | 1 | 21 | 0 | 75 | 1745 |
| CRP-033 | M | 1776 | 1656 | 1120 | 1701 | 0 | 75 | 75 | 1776 | 53.612 | 1 | 25 | 0 | 75 | 1776 |
| CRP-034 | M | 1816 | 1703 | 1133 | 1748 | 0 | 50 | 50 | 1798 | 54.7059 | 1 | 28 | 0 | 50 | 1798 |
| CRP-035 | M | 1792 | 1657 | 1122 | 1702 | 0 | 75 | 75 | 1777 | 53.663 | 1 | 25 | 0 | 75 | 1777 |
| CRP-036 | M | 1705 | 1599 | 1052 | 1644 | 0 | 150 | 150 | 1794 | 54.5113 | 1 | 27 | 0 | 150 | 1794 |
| CRP-037 | F | 1668 | 1555 | 1072 | 1600 | 0 | 125 | 125 | 1725 | 50.8395 | 1 | 18 | 0 | 125 | 1725 |
| CRP-038 | F | 1581 | 1467 | 966 | 1512 | 50 | 150 | 150 | 1662 | 46.8928 | 1 | 11 | 0 | 150 | 1662 |
| CRP-039 | F | 1629 | 1529 | 1014 | 1574 | 0 | 150 | 150 | 1724 | 50.7816 | 1 | 18 | 0 | 150 | 1724 |
| CRP-040 | F | 1669 | 1565 | 1056 | 1610 | 0 | 125 | 125 | 1735 | 51.4108 | 1 | 19 | 0 | 125 | 1735 |
| CRP-041 | F | 1703 | 1602 | 1086 | 1647 | 0 | 100 | 100 | 1747 | 52.0781 | 1 | 21 | 0 | 100 | 1747 |
| CRP-042 | F | 1679 | 1558 | 1058 | 1603 | 0 | 125 | 125 | 1728 | 51.0124 | 1 | 18 | 0 | 125 | 1728 |
| CRP-043 | F | 1591 | 1488 | 996 | 1533 | 25 | 150 | 150 | 1683 | 48.2783 | 1 | 13 | 0 | 150 | 1683 |
| CRP-044 | F | 1682 | 1566 | 1050 | 1611 | 0 | 150 | 150 | 1761 | 52.8321 | 1 | 23 | 0 | 150 | 1761 |
| CRP-045 | F | 1616 | 1514 | 1027 | 1559 | 0 | 150 | 150 | 1709 | 49.8953 | 1 | 16 | 0 | 150 | 1709 |
| CRP-046 | M | 1829 | 1717 | 1124 | 1762 | 0 | 75 | 75 | 1837 | 56.5097 | 1 | 33 | 0 | 75 | 1837 |
| CRP-047 | F | 1682 | 1570 | 1023 | 1615 | 0 | 150 | 150 | 1765 | 53.0429 | 1 | 23 | 0 | 150 | 1765 |
| CRP-048 | M | 1669 | 1557 | 1067 | 1602 | 0 | 125 | 125 | 1727 | 50.9549 | 1 | 18 | 0 | 125 | 1727 |
| CRP-049 | M | 1770 | 1665 | 1110 | 1710 | 0 | 75 | 75 | 1785 | 54.0665 | 1 | 26 | 0 | 75 | 1785 |
| CRP-050 | M | 1748 | 1645 | 1128 | 1690 | 0 | 75 | 75 | 1765 | 53.0429 | 1 | 23 | 0 | 75 | 1765 |
| CRP-051 | M | 1693 | 1589 | 1051 | 1634 | 0 | 150 | 150 | 1784 | 54.0165 | 1 | 26 | 0 | 150 | 1784 |
| CRP-052 | F | 1512 | 1391 | 961 | 1436 | 50 | 150 | 150 | 1586 | 41.2167 | 1 | 3 | 0 | 150 | 1586 |
| CRP-053 | M | 1639 | 1533 | 1056 | 1578 | 0 | 125 | 125 | 1703 | 49.5315 | 1 | 15 | 0 | 125 | 1703 |
| CRP-054 | M | 1709 | 1595 | 1057 | 1640 | 0 | 125 | 125 | 1765 | 53.0429 | 1 | 23 | 0 | 125 | 1765 |
| CRP-055 | M | 1662 | 1555 | 1081 | 1600 | 0 | 100 | 100 | 1700 | 49.3475 | 1 | 15 | 0 | 100 | 1700 |

… (65 more rows and more columns in the original file)

**Sheet: Profile S**

| Approach profile S, rev 4, with the landing point as the crew see it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I are Halvorsen data. J onward are ours. Angles are below body horizontal, for an eye at the Bench height. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Commit at | 50 | s after end of pitchover |   |   |   |   |   |   |   |   |   |   |   |   |   |
| time\_s | time\_to\_touchdown\_s | phase | altitude\_m | range\_to\_go\_m | v\_horiz\_mps | v\_vert\_mps | pitch\_back\_deg | redesig\_radius\_m | Forward distance, body axes, from eye X, m | Down distance, body axes, below floor, m | Landing point below body horizontal, deg | Below local horizontal, deg | Slant range, m | Before commit? 1 = yes | Seen by Bench person? 1 = yes |
| -12 | 134 | braking | 1342.6 | 3195.7 | 87.1 | -25.1 | 63 | 313 | 252.502 | 3463.92 | 85.8327 | 22.7886 | 3466.28 | 0 | 0 |
| -11 | 133 | braking | 1317.5 | 3110.4 | 83.6 | -25 | 63 | 309 | 236.141 | 3376.52 | 86.0013 | 22.9565 | 3377.93 | 0 | 0 |
| -10 | 132 | braking | 1292.6 | 3028.6 | 80.1 | -24.8 | 63 | 306 | 221.191 | 3292.33 | 86.1583 | 23.1127 | 3292.91 | 0 | 0 |
| -9 | 131 | braking | 1267.8 | 2950.2 | 76.6 | -24.7 | 63 | 303 | 207.695 | 3211.22 | 86.3012 | 23.2548 | 3211.07 | 0 | 0 |
| -8 | 130 | pitchover | 1243.2 | 2875.3 | 73.2 | -24.5 | 61.3 | 299 | 288.269 | 3126.07 | 84.7341 | 23.3823 | 3132.55 | 0 | 0 |
| -7 | 129 | pitchover | 1218.8 | 2803.6 | 70.3 | -24.4 | 56.8 | 296 | 513.25 | 3020.32 | 80.3607 | 23.4959 | 3057.07 | 0 | 0 |
| -6 | 128 | pitchover | 1194.4 | 2734.6 | 67.9 | -24.3 | 50.3 | 292 | 825.754 | 2873.94 | 73.9778 | 23.5944 | 2984.06 | 0 | 0 |
| -5 | 127 | pitchover | 1170.2 | 2667.6 | 66 | -24.2 | 42.6 | 289 | 1169.48 | 2674.02 | 66.3903 | 23.6857 | 2912.98 | 0 | 0 |
| -4 | 126 | pitchover | 1146.1 | 2602.3 | 64.7 | -24.1 | 34.5 | 286 | 1493.42 | 2425.49 | 58.3954 | 23.7696 | 2843.5 | 0 | 0 |
| -3 | 125 | pitchover | 1122 | 2538.2 | 63.7 | -24 | 26.8 | 282 | 1757.63 | 2152.9 | 50.7925 | 23.8476 | 2775.13 | 0 | 0 |
| -2 | 124 | pitchover | 1098 | 2474.9 | 63 | -24 | 20.3 | 279 | 1938.2 | 1895.43 | 44.3849 | 23.9247 | 2707.53 | 0 | 0 |
| -1 | 123 | pitchover | 1074 | 2412.2 | 62.4 | -24 | 15.8 | 275 | 2026.58 | 1697.22 | 39.9717 | 24.0004 | 2640.49 | 0 | 0 |
| 0 | 122 | approach | 1050 | 2350 | 62 | -24 | 14.1 | 272 | 2021.35 | 1597.86 | 38.3537 | 24.0755 | 2573.91 | 1 | 1 |
| 1 | 121 | approach | 1026 | 2288.2 | 61.6 | -23.9 | 15 | 269 | 1942.63 | 1590.27 | 39.3323 | 24.1509 | 2507.7 | 1 | 1 |
| 2 | 120 | approach | 1002.2 | 2226.9 | 61.1 | -23.8 | 15.8 | 265 | 1867.83 | 1577.68 | 40.2147 | 24.2298 | 2442.03 | 1 | 1 |
| 3 | 119 | approach | 978.5 | 2166.1 | 60.6 | -23.6 | 16.6 | 262 | 1794.23 | 1563.55 | 41.0987 | 24.3103 | 2376.86 | 1 | 1 |
| 4 | 118 | approach | 954.9 | 2105.8 | 60 | -23.5 | 17.4 | 258 | 1721.84 | 1547.92 | 41.9846 | 24.3925 | 2312.19 | 1 | 1 |
| 5 | 117 | approach | 931.5 | 2046 | 59.5 | -23.3 | 18.1 | 255 | 1653.31 | 1528.05 | 42.7749 | 24.4788 | 2248.07 | 1 | 1 |
| 6 | 116 | approach | 908.2 | 1986.9 | 58.9 | -23.2 | 18.8 | 252 | 1586.17 | 1507.06 | 43.5651 | 24.5649 | 2184.63 | 1 | 1 |
| 7 | 115 | approach | 885.2 | 1928.3 | 58.2 | -23 | 19.4 | 248 | 1522.74 | 1482.45 | 44.2625 | 24.6578 | 2121.77 | 1 | 1 |
| 8 | 114 | approach | 862.3 | 1870.4 | 57.6 | -22.8 | 20 | 245 | 1460.63 | 1457.01 | 44.9602 | 24.7509 | 2059.6 | 1 | 1 |
| 9 | 113 | approach | 839.6 | 1813.2 | 56.9 | -22.6 | 20.6 | 241 | 1399.81 | 1430.87 | 45.6605 | 24.8464 | 1998.15 | 1 | 1 |
| 10 | 112 | approach | 817.2 | 1756.6 | 56.2 | -22.3 | 21.1 | 238 | 1342.59 | 1401.78 | 46.268 | 24.9486 | 1937.38 | 1 | 1 |
| 11 | 111 | approach | 794.9 | 1700.8 | 55.5 | -22.1 | 21.6 | 235 | 1286.69 | 1372.19 | 46.8747 | 25.0499 | 1877.39 | 1 | 1 |
| 12 | 110 | approach | 773 | 1645.7 | 54.7 | -21.9 | 22.1 | 231 | 1231.92 | 1342.36 | 47.4903 | 25.1599 | 1818.2 | 1 | 1 |
| 13 | 109 | approach | 751.2 | 1591.4 | 53.9 | -21.6 | 22.5 | 228 | 1180.74 | 1310.02 | 48.0057 | 25.2691 | 1759.79 | 1 | 1 |
| 14 | 108 | approach | 729.8 | 1537.8 | 53.2 | -21.3 | 23 | 224 | 1128.35 | 1279.65 | 48.6306 | 25.3878 | 1702.19 | 1 | 1 |
| 15 | 107 | approach | 708.6 | 1485.1 | 52.3 | -21 | 23.4 | 221 | 1079.49 | 1247.13 | 49.1572 | 25.5077 | 1645.49 | 1 | 1 |
| 16 | 106 | approach | 687.7 | 1433.1 | 51.5 | -20.8 | 23.7 | 218 | 1033.77 | 1212.73 | 49.5918 | 25.6349 | 1589.56 | 1 | 1 |
| 17 | 105 | approach | 667.1 | 1382.1 | 50.7 | -20.5 | 24.1 | 214 | 987.181 | 1180.31 | 50.1295 | 25.7653 | 1534.67 | 1 | 1 |
| 18 | 104 | approach | 646.8 | 1331.8 | 49.8 | -20.1 | 24.4 | 211 | 943.603 | 1146.2 | 50.5762 | 25.9039 | 1480.55 | 1 | 1 |
| 19 | 103 | approach | 626.8 | 1282.5 | 48.9 | -19.8 | 24.7 | 207 | 901.193 | 1112.37 | 51.027 | 26.0463 | 1427.47 | 1 | 1 |
| 20 | 102 | approach | 607.1 | 1234 | 48 | -19.5 | 25 | 204 | 859.762 | 1078.73 | 51.4857 | 26.1961 | 1375.26 | 1 | 1 |
| 21 | 101 | approach | 587.8 | 1186.5 | 47.1 | -19.2 | 25.2 | 201 | 821.254 | 1044.04 | 51.8534 | 26.3541 | 1324.12 | 1 | 1 |
| 22 | 100 | approach | 568.8 | 1139.9 | 46.2 | -18.8 | 25.5 | 197 | 781.932 | 1011.13 | 52.3278 | 26.5188 | 1273.93 | 1 | 1 |
| 23 | 99 | approach | 550.1 | 1094.2 | 45.2 | -18.5 | 25.7 | 194 | 745.353 | 977.192 | 52.7102 | 26.6906 | 1224.7 | 1 | 1 |
| 24 | 98 | approach | 531.8 | 1049.4 | 44.3 | -18.1 | 25.9 | 190 | 709.655 | 943.765 | 53.1052 | 26.8743 | 1176.46 | 1 | 1 |
| 25 | 97 | approach | 513.8 | 1005.6 | 43.3 | -17.8 | 26.1 | 187 | 674.966 | 910.809 | 53.507 | 27.0642 | 1129.26 | 1 | 1 |
| 26 | 96 | approach | 496.2 | 962.8 | 42.3 | -17.4 | 26.2 | 184 | 642.755 | 877.301 | 53.8209 | 27.2653 | 1083.14 | 1 | 1 |
| 27 | 95 | approach | 479 | 921 | 41.4 | -17.1 | 26.4 | 180 | 609.92 | 845.555 | 54.2471 | 27.4783 | 1038.11 | 1 | 1 |
| 28 | 94 | approach | 462.1 | 880.1 | 40.4 | -16.7 | 26.5 | 177 | 579.394 | 813.248 | 54.585 | 27.7019 | 994.038 | 1 | 1 |
| 29 | 93 | approach | 445.6 | 840.2 | 39.4 | -16.3 | 26.6 | 173 | 549.697 | 781.642 | 54.9375 | 27.9392 | 951.05 | 1 | 1 |
| 30 | 92 | approach | 429.5 | 801.4 | 38.4 | -15.9 | 26.7 | 170 | 520.915 | 750.787 | 55.3027 | 28.1885 | 909.237 | 1 | 1 |
| 31 | 91 | approach | 413.7 | 763.5 | 37.4 | -15.6 | 26.8 | 167 | 492.911 | 720.508 | 55.682 | 28.4509 | 868.378 | 1 | 1 |
| 32 | 90 | approach | 398.4 | 726.7 | 36.3 | -15.2 | 26.8 | 163 | 466.962 | 690.259 | 55.9825 | 28.733 | 828.743 | 1 | 1 |
| 33 | 89 | approach | 383.4 | 690.8 | 35.3 | -14.8 | 26.9 | 160 | 440.54 | 661.457 | 56.3991 | 29.0307 | 790.063 | 1 | 1 |
| 34 | 88 | approach | 368.8 | 656 | 34.3 | -14.4 | 26.9 | 156 | 416.111 | 632.692 | 56.7336 | 29.3445 | 752.562 | 1 | 1 |
| 35 | 87 | approach | 354.6 | 622.2 | 33.3 | -14 | 26.9 | 153 | 392.393 | 604.736 | 57.0903 | 29.6794 | 716.152 | 1 | 1 |
| 36 | 86 | approach | 340.7 | 589.4 | 32.3 | -13.6 | 26.9 | 150 | 369.431 | 577.5 | 57.464 | 30.0299 | 680.785 | 1 | 0 |
| 37 | 85 | approach | 327.3 | 557.7 | 31.2 | -13.2 | 26.9 | 146 | 347.224 | 551.208 | 57.8661 | 30.4076 | 646.649 | 1 | 0 |
| 38 | 84 | approach | 314.3 | 526.9 | 30.2 | -12.8 | 26.8 | 143 | 326.543 | 525.107 | 58.2016 | 30.8164 | 613.521 | 1 | 0 |
| 39 | 83 | approach | 301.6 | 497.2 | 29.2 | -12.5 | 26.8 | 139 | 305.759 | 500.38 | 58.6535 | 31.2409 | 581.524 | 1 | 0 |
| 40 | 82 | approach | 289.4 | 468.5 | 28.2 | -12.1 | 26.7 | 136 | 286.462 | 476.048 | 59.0467 | 31.7043 | 550.677 | 1 | 0 |
| 41 | 81 | approach | 277.5 | 440.8 | 27.2 | -11.7 | 26.6 | 133 | 267.84 | 452.5 | 59.466 | 32.1919 | 520.875 | 1 | 0 |
| 42 | 80 | approach | 266 | 414.1 | 26.2 | -11.3 | 26.5 | 129 | 249.854 | 429.823 | 59.9224 | 32.7149 | 492.174 | 1 | 0 |
| 43 | 79 | approach | 254.9 | 388.4 | 25.2 | -10.9 | 26.4 | 126 | 232.507 | 408.013 | 60.4188 | 33.2762 | 464.574 | 1 | 0 |

… (79 more rows and more columns in the original file)

**Sheet: Profile F**

| Approach profile F, rev 4, with the landing point as the crew see it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I are Halvorsen data. J onward are ours. Angles are below body horizontal, for an eye at the Bench height. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Commit at | 12 | s after end of pitchover |   |   |   |   |   |   |   |   |   |   |   |   |   |
| time\_s | time\_to\_touchdown\_s | phase | altitude\_m | range\_to\_go\_m | v\_horiz\_mps | v\_vert\_mps | pitch\_back\_deg | redesig\_radius\_m | Forward distance, body axes, from eye X, m | Down distance, body axes, below floor, m | Landing point below body horizontal, deg | Below local horizontal, deg | Slant range, m | Before commit? 1 = yes | Seen by Bench person? 1 = yes |
| -12 | 96 | braking | 937.6 | 2054.6 | 94.5 | -27.3 | 63 | 184 | 95.3112 | 2263.32 | 87.5903 | 24.5292 | 2258.42 | 0 | 0 |
| -11 | 95 | braking | 910.4 | 1961.9 | 91 | -27.1 | 63 | 180 | 77.4616 | 2168.38 | 87.9556 | 24.8932 | 2162.84 | 0 | 0 |
| -10 | 94 | braking | 883.4 | 1872.7 | 87.5 | -27 | 63 | 177 | 61.0228 | 2076.64 | 88.3181 | 25.2544 | 2070.6 | 0 | 0 |
| -9 | 93 | braking | 856.5 | 1786.9 | 84 | -26.8 | 63 | 173 | 46.0385 | 1987.98 | 88.6744 | 25.6094 | 1981.57 | 0 | 0 |
| -8 | 92 | braking | 829.7 | 1704.6 | 80.6 | -26.7 | 63 | 170 | 32.5541 | 1902.49 | 89.0205 | 25.9541 | 1895.8 | 0 | 0 |
| -7 | 91 | braking | 803.1 | 1625.8 | 77.1 | -26.5 | 63 | 167 | 20.4804 | 1820.2 | 89.3559 | 26.2881 | 1813.34 | 0 | 0 |
| -6 | 90 | pitchover | 776.7 | 1550.4 | 73.7 | -26.4 | 61.5 | 163 | 55.1597 | 1740.13 | 88.1861 | 26.6094 | 1734.07 | 0 | 0 |
| -5 | 89 | pitchover | 750.3 | 1478.3 | 70.7 | -26.2 | 57.7 | 160 | 153.683 | 1657.48 | 84.7076 | 26.9097 | 1657.81 | 0 | 0 |
| -4 | 88 | pitchover | 724.2 | 1408.9 | 68.2 | -26.1 | 52.4 | 156 | 283.807 | 1565.12 | 79.7323 | 27.204 | 1584.13 | 0 | 0 |
| -3 | 87 | pitchover | 698.1 | 1341.8 | 66.2 | -26.1 | 46.7 | 153 | 410.123 | 1462.3 | 74.3492 | 27.4867 | 1512.54 | 0 | 0 |
| -2 | 86 | pitchover | 672 | 1276.5 | 64.6 | -26 | 41.4 | 150 | 511.065 | 1355.24 | 69.3605 | 27.7641 | 1442.58 | 0 | 0 |
| -1 | 85 | pitchover | 646 | 1212.6 | 63.2 | -26 | 37.5 | 146 | 566.71 | 1257.69 | 65.7709 | 28.046 | 1373.94 | 0 | 0 |
| 0 | 84 | approach | 620 | 1150 | 62 | -26 | 36 | 143 | 563.893 | 1184.54 | 64.5733 | 28.3305 | 1306.48 | 1 | 0 |
| 1 | 83 | approach | 594.1 | 1088.7 | 60.6 | -25.8 | 36.6 | 139 | 517.76 | 1133.06 | 65.472 | 28.6212 | 1240.25 | 1 | 0 |
| 2 | 82 | approach | 568.5 | 1028.7 | 59.2 | -25.5 | 37.1 | 136 | 475.501 | 1080.95 | 66.2866 | 28.9268 | 1175.34 | 1 | 0 |
| 3 | 81 | approach | 543.1 | 970.3 | 57.7 | -25.2 | 37.5 | 133 | 437.122 | 1028.55 | 67.0068 | 29.2368 | 1111.95 | 1 | 0 |
| 4 | 80 | approach | 518.2 | 913.3 | 56.2 | -24.8 | 37.9 | 129 | 400.298 | 976.93 | 67.7512 | 29.5703 | 1050.07 | 1 | 0 |
| 5 | 79 | approach | 493.6 | 857.9 | 54.6 | -24.3 | 38.2 | 126 | 366.89 | 925.432 | 68.4076 | 29.9143 | 989.764 | 1 | 0 |
| 6 | 78 | approach | 469.5 | 804.2 | 52.9 | -23.8 | 38.4 | 122 | 336.567 | 874.471 | 68.984 | 30.2768 | 931.218 | 1 | 0 |
| 7 | 77 | approach | 446 | 752.2 | 51.2 | -23.3 | 38.6 | 119 | 307.559 | 824.84 | 69.587 | 30.6649 | 874.483 | 1 | 0 |
| 8 | 76 | approach | 423 | 701.9 | 49.4 | -22.7 | 38.7 | 116 | 281.257 | 775.98 | 70.1142 | 31.0753 | 819.508 | 1 | 0 |
| 9 | 75 | approach | 400.5 | 653.4 | 47.6 | -22.1 | 38.8 | 112 | 256.215 | 728.548 | 70.6633 | 31.5061 | 766.376 | 1 | 0 |
| 10 | 74 | approach | 378.8 | 606.6 | 45.8 | -21.5 | 38.8 | 109 | 233.339 | 682.311 | 71.1609 | 31.9833 | 715.159 | 1 | 0 |
| 11 | 73 | approach | 357.6 | 561.8 | 44 | -20.8 | 38.8 | 105 | 211.708 | 637.717 | 71.6774 | 32.4778 | 665.956 | 1 | 0 |
| 12 | 72 | approach | 337.2 | 518.7 | 42.1 | -20.1 | 38.8 | 101 | 190.902 | 594.812 | 72.2506 | 33.0274 | 618.671 | 1 | 0 |
| 13 | 71 | approach | 317.5 | 477.6 | 40.2 | -19.3 | 38.7 | 95 | 172.169 | 553.403 | 72.765 | 33.6153 | 573.505 | 0 | 0 |
| 14 | 70 | approach | 298.5 | 438.4 | 38.3 | -18.6 | 38.6 | 88 | 154.34 | 513.793 | 73.3286 | 34.2504 | 530.374 | 0 | 0 |
| 15 | 69 | approach | 280.3 | 401 | 36.4 | -17.8 | 38.5 | 82 | 137.285 | 475.993 | 73.9622 | 34.9536 | 489.254 | 0 | 0 |
| 16 | 68 | approach | 262.9 | 365.6 | 34.5 | -17 | 38.3 | 76 | 121.924 | 439.909 | 74.5618 | 35.7196 | 450.311 | 0 | 0 |
| 17 | 67 | approach | 246.2 | 332 | 32.6 | -16.2 | 38.1 | 70 | 107.298 | 405.599 | 75.2375 | 36.5594 | 413.326 | 0 | 0 |
| 18 | 66 | approach | 230.4 | 300.4 | 30.7 | -15.4 | 37.9 | 65 | 93.4595 | 373.336 | 76.0027 | 37.4874 | 378.582 | 0 | 0 |
| 19 | 65 | approach | 215.4 | 270.7 | 28.8 | -14.6 | 37.6 | 60 | 80.9975 | 342.825 | 76.7659 | 38.5098 | 345.942 | 0 | 0 |
| 20 | 64 | approach | 201.2 | 242.8 | 26.9 | -13.8 | 37.3 | 54 | 69.1661 | 314.183 | 77.6451 | 39.6474 | 315.33 | 0 | 0 |
| 21 | 63 | approach | 187.8 | 216.8 | 25.1 | -13 | 36.9 | 50 | 58.5627 | 287.352 | 78.5423 | 40.9003 | 286.829 | 0 | 0 |
| 22 | 62 | approach | 175.2 | 192.6 | 23.3 | -12.2 | 36.5 | 45 | 48.5599 | 262.399 | 79.577 | 42.2915 | 260.365 | 0 | 0 |
| 23 | 61 | approach | 163.4 | 170.2 | 21.5 | -11.4 | 36 | 41 | 39.6006 | 239.234 | 80.6618 | 43.8323 | 235.94 | 0 | 0 |
| 24 | 60 | approach | 152.4 | 149.5 | 19.8 | -10.6 | 35.5 | 36 | 31.1611 | 217.886 | 81.919 | 45.5504 | 213.485 | 0 | 0 |
| 25 | 59 | approach | 142.1 | 130.6 | 18.1 | -9.8 | 35 | 33 | 23.426 | 198.311 | 83.3159 | 47.4148 | 192.999 | 0 | 0 |
| 26 | 58 | approach | 132.7 | 113.3 | 16.5 | -9.1 | 34.3 | 29 | 16.767 | 180.471 | 84.738 | 49.5091 | 174.488 | 0 | 0 |
| 27 | 57 | approach | 124 | 97.6 | 14.9 | -8.3 | 33.6 | 25 | 10.6226 | 164.293 | 86.3359 | 51.7938 | 157.803 | 0 | 0 |
| 28 | 56 | approach | 116 | 83.5 | 13.3 | -7.6 | 32.9 | 22 | 5.05 | 149.751 | 88.0888 | 54.2526 | 142.927 | 0 | 0 |
| 29 | 55 | approach | 108.7 | 70.9 | 11.9 | -6.9 | 32 | 19 | 0.4744 | 136.754 | 89.8035 | 56.8854 | 129.779 | 0 | 0 |
| 30 | 54 | approach | 102.1 | 59.8 | 10.5 | -6.3 | 31 | 16 | -3.3768 | 125.316 | 91.5242 | 59.6425 | 118.323 | 0 | 0 |
| 31 | 53 | approach | 96.1 | 50 | 9.2 | -5.7 | 30 | 14 | -6.7987 | 115.225 | 93.331 | 62.5124 | 108.329 | 0 | 0 |
| 32 | 52 | approach | 90.7 | 41.4 | 7.9 | -5.1 | 28.8 | 11 | -9.466 | 106.426 | 95.0085 | 65.4657 | 99.7018 | 0 | 0 |
| 33 | 51 | approach | 85.9 | 34.1 | 6.8 | -4.5 | 27.4 | 9 | -11.3067 | 98.9562 | 96.4163 | 68.3482 | 92.4209 | 0 | 0 |
| 34 | 50 | approach | 81.6 | 27.9 | 5.7 | -4 | 25.9 | 7 | -12.5954 | 92.5907 | 97.6176 | 71.1238 | 86.2379 | 0 | 0 |
| 35 | 49 | approach | 77.8 | 22.7 | 4.7 | -3.6 | 24.2 | 6 | -13.2369 | 87.2682 | 98.4732 | 73.7341 | 81.044 | 0 | 0 |
| 36 | 48 | approach | 74.4 | 18.4 | 3.9 | -3.2 | 22.3 | 4 | -13.2577 | 82.8176 | 98.9268 | 76.1088 | 76.6415 | 0 | 0 |
| 37 | 47 | approach | 71.4 | 14.9 | 3.1 | -2.8 | 20.2 | 3 | -12.7207 | 79.1533 | 98.9535 | 78.2125 | 72.9381 | 0 | 0 |
| 38 | 46 | approach | 68.7 | 12.2 | 2.4 | -2.5 | 17.7 | 2 | -11.3146 | 76.157 | 98.2806 | 79.9302 | 69.7749 | 0 | 0 |
| 39 | 45 | approach | 66.3 | 10 | 1.9 | -2.3 | 14.8 | 1 | -9.3178 | 73.6548 | 97.0596 | 81.4228 | 67.0499 | 0 | 0 |
| 40 | 44 | approach | 64.1 | 8.4 | 1.5 | -2.1 | 11.6 | 0 | -6.7107 | 71.4798 | 95.2476 | 82.5342 | 64.648 | 0 | 0 |
| 41 | 43 | approach | 62 | 7.1 | 1.2 | -2 | 7.8 | 0 | -3.4301 | 69.3899 | 92.7668 | 83.4672 | 62.4052 | 0 | 0 |
| 42 | 42 | approach | 60 | 6 | 1 | -2 | 3.5 | 0 | 0.2759 | 67.2544 | 89.7704 | 84.2894 | 60.2993 | 0 | 0 |
| 43 | 41 | terminal | 58.2 | 5 | 0.9 | -1.5 | 3.2 | 0 | -0.3066 | 65.3884 | 90.2623 | 85.0897 | 58.4144 | 0 | 0 |

… (41 more rows and more columns in the original file)

**Sheet: Light**

| Light at each landing opportunity, profile S |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Approach heading and Sun from RFCP-HL2-0417 s5. Contrast figures are estimates to rank the options, not measurements. |   |   |   |   |   |   |   |
| Approach heading, deg | 214 |   |   |   |   |   |   |
| Moment in profile S, s after pitchover | 20 |   |   |   |   |   |   |
| Item | L1 | L2 | L3 | L4 | Trial, Sun 105 | Trial, Sun 140 | Note |
| Sun azimuth, deg | 25 | 336.2 | 250.9 | 226.5 | 319 | 354 |   |
| Sun elevation, deg | 2 | 2.6 | 1.5 | 0.9 | 9 | 9 |   |
| Sun from approach heading, deg (+ right) | 171 | 122.2 | 36.9 | 12.5 | 105 | 140 |   |
| Sun below body horizontal, side view, deg | behind | behind | 23.1245 | 24.0782 | behind | behind | "behind" means the Sun is behind the crew station |
| Sun to the side, body axes, deg | 169.924 | 118.725 | 39.2138 | 13.6469 | 99.8455 | 134.303 |   |
| Landing point below body horizontal, deg | 51.4857 | 51.4857 | 51.4857 | 51.4857 | 51.4857 | 51.4857 |   |
| Angle between Sun and landing point, deg | 154.034 | 119.781 | 45.2645 | 29.9207 | 107.372 | 138.328 |   |
| Phase angle at landing point, deg | 25.9663 | 60.2189 | 134.736 | 150.079 | 72.6283 | 41.6715 | Small = Sun behind you, large = Sun in front. Trial covered about 41 to 73 |
| Sun seen through Bench window by Bench person? | no | no | no | yes | no | no | Follows the Bench sheet |
| Shadow length per metre of height, m | 28.6363 | 22.0217 | 38.1885 | 63.6567 | 6.3138 | 6.3138 |   |
| Level soil luminance, cd/m2 | 177.297 | 230.454 | 132.985 | 79.7967 | 794.722 | 794.722 | Lambert surface, level ground. Slopes facing away from the Sun by more than its elevation are black |
| through window (clear) and visor, cd/m2 | 108.258 | 140.715 | 81.2005 | 48.7239 | 485.257 | 485.257 |   |
| through window (tint dark) and visor, cd/m2 | 3.0495 | 3.9638 | 2.2873 | 1.3725 | 13.6692 | 13.6692 |   |
| Radian helpers used by the Profile S sheet |   |   |   |   |   |   |   |
| L3 Sun from heading, rad | 0.644 |   |   |   |   |   |   |
| L3 Sun elevation, rad | 0.0262 |   |   |   |   |   |   |
| L4 Sun from heading, rad | 0.2182 |   |   |   |   |   |   |
| L4 Sun elevation, rad | 0.0157 |   |   |   |   |   |   |
| Where the shade edge goes, opportunity L4 |   |   |   |   |   |   |   |
| Lowest the Sun gets in the side view while the point is in view, deg | 25.9782 |   |   |   |   |   |   |
| Highest the landing point gets, deg | 38.3537 |   |   |   |   |   |   |
| Shade edge line chosen, deg | 32 |   |   |   |   |   |   |
| Clears the Sun by, deg | 6.0218 |   |   |   |   |   |   |
| Clears the landing point by, deg | 6.3537 |   |   |   |   |   |   |
| Shade edge, up the glass from the sill, for the Bench person, mm | 339.026 |   |   |   |   |   |   |
| Shade drawn down from the head by, mm | 680.974 |   |   |   |   |   |   |
| Why dark glass does not help with the Sun in view (L4, estimate) |   |   |   |   |   |   |   |
|   | Clear glass, no shade | Tint dark, no shade | Clear glass, shade set |   |   |   |   |
| Ground through glass and visor, cd/m2 | 48.7239 | 1.3725 | 48.7239 |   |   |   |   |
| Sun light reaching the eye, lux | 81209.8 | 2287.6 | 0 |   |   |   |   |
| Veil inside the eye from the Sun, cd/m2 (10 E / angle squared) | 907.12 | 25.5527 | 0 |   |   |   |   |
| Veil from haze in sunlit glass, cd/m2 (even scatter assumed) | 103.4 | 2.9127 | 103.4 |   |   |   |   |
| Share of ground contrast left | 0.046 | 0.046 | 0.3203 |   |   |   |   |
| Tint dims the Sun and the ground by the same factor, so the contrast is no better and the ground is far darker. Haze assumes the Sun square to the glass and equal scatter in all directions; real glass scatters more towards the Sun. The visor adds scatter we have not measured. |   |   |   |   |   |   |   |

**Sheet: Trial**

| TR-26-03 window trial, re-analysed from the run file |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Void runs have a blank response and drop out of every count. |   |   |   |   |   |   |   |   |
| Condition | Unsafe runs | Unsafe caught | Caught, % | Safe runs | Safe sites moved needlessly | Moved needlessly, % | Sensitivity d' | Mean time, s |
| W: window only | 216 | 194 | 0.8981 | 216 | 86 | 0.3981 | 1.5292 | 8.9192 |
| C: camera picture only | 216 | 168 | 0.7778 | 216 | 48 | 0.2222 | 1.5294 | 8.4382 |
| H: hazard map only | 216 | 149 | 0.6898 | 216 | 15 | 0.0694 | 1.9753 | 6.3567 |
| HW: hazard map and window | 216 | 184 | 0.8519 | 216 | 26 | 0.1204 | 2.2175 | 10.5146 |
| d' scores how well safe and unsafe sites were told apart, after taking out how willing people were to move. Window and camera tie: the window caught more because people looking through it moved more often, right or wrong. |   |   |   |   |   |   |   |   |
| Unsafe sites, split by whether the map was right |   |   |   |   |   |   |   |   |
|   | Runs | Caught | Caught, % | Mean time, s |   |   |   |   |
| Map right, map only | 144 | 138 | 0.9583 | 6.1174 |   |   |   |   |
| Map right, map and window | 144 | 139 | 0.9653 | 9.5792 |   |   |   |   |
| Map missed the hazard, map only | 72 | 11 | 0.1528 | 7.7514 |   |   |   |   |
| Map missed the hazard, map and window | 72 | 45 | 0.625 | 15.9458 |   |   |   |   |
| How long the 45 catches took (map missed, window available) |   |   |   |   |   |   |   |   |
| Mean, s | 17.3489 |   |   |   |   |   |   |   |
| Median, s | 16.7 |   |   |   |   |   |   |   |
| 90th percentile, s | 22.3 |   |   |   |   |   |   |   |
| Longest, s | 34.7 |   |   |   |   |   |   |   |
| Catches made within | Seconds | Catches | Of all 72 runs, % |   |   |   |   |   |
| Time to commit on F | 12 | 4 | 0.0556 |   |   |   |   |   |
| 90th percentile catch time | 22.3 | 41 | 0.5694 |   |   |   |   |   |
| Least view on S, recommended window | 35 | 45 | 0.625 |   |   |   |   |   |
| Time to commit on S | 50 | 45 | 0.625 |   |   |   |   |   |
| By participant: map missed the hazard (6 runs each) |   |   |   |   |   |   |   |   |
| Participant | Map only, caught | Map and window, caught | Gain | Safe moved, map only | Safe moved, map and window | Gain in needless moves |   |   |
| P01 | 0.3333 | 0.6667 | 0.3333 | 0.1111 | 0.0556 | -0.0556 |   |   |
| P02 | 0.1667 | 0.6667 | 0.5 | 0.0556 | 0.2222 | 0.1667 |   |   |
| P03 | 0.1667 | 0.8333 | 0.6667 | 0.0556 | 0.1111 | 0.0556 |   |   |
| P04 | 0 | 0.6667 | 0.6667 | 0 | 0.1111 | 0.1111 |   |   |
| P05 | 0.1667 | 0.8333 | 0.6667 | 0 | 0.1667 | 0.1667 |   |   |
| P06 | 0 | 0.3333 | 0.3333 | 0 | 0 | 0 |   |   |
| P07 | 0.5 | 0.5 | 0 | 0.1111 | 0.0556 | -0.0556 |   |   |
| P08 | 0 | 0.5 | 0.5 | 0.1667 | 0.2778 | 0.1111 |   |   |
| P09 | 0.3333 | 0.6667 | 0.3333 | 0.0556 | 0.0556 | 0 |   |   |
| P10 | 0 | 0.5 | 0.5 | 0.0556 | 0 | -0.0556 |   |   |
| P11 | 0 | 0.6667 | 0.6667 | 0.1667 | 0.3889 | 0.2222 |   |   |
| P12 | 0.1667 | 0.6667 | 0.5 | 0.0556 | 0 | -0.0556 |   |   |
| Mean | 0.1528 | 0.625 | 0.4722 | 0.0694 | 0.1204 | 0.0509 |   |   |
| 95% interval, half width (t, 11 df) |   |   | 0.1264 |   |   | 0.0647 |   |   |
| 95% interval, low |   |   | 0.3458 |   |   | -0.0137 |   |   |
| 95% interval, high |   |   | 0.5986 |   |   | 0.1156 |   |   |
| What the gain is worth at a given map miss rate |   |   |   |   |   |   |   |   |
| Chance the chosen point has a large hazard the map missed | 0.01 | Placeholder. Nobody knows this number until the fall bench tests. |   |   |   |   |   |   |
| Landings in 1,000 with a missed large hazard | 10 |   |   |   |   |   |   |   |
| caught with map only | 1.5278 |   |   |   |   |   |   |   |
| caught with map and window | 6.25 |   |   |   |   |   |   |   |
| Extra catches from the window, per 1,000 landings | 4.7222 |   |   |   |   |   |   |   |
| Extra needless moves from the window, per 1,000 landings | 50.4167 |   |   |   |   |   |   |   |
| Uses trial catch rates, which came from pilots who knew the map could be wrong. In the trial the map missed the hazard in one third of unsafe map runs, which is one sixth of all map runs. |   |   |   |   |   |   |   |   |

**Sheet: Trial runs**

| run\_no | date | participant | block | condition | scene | site\_truth | map\_status | sun\_elev\_deg | sun\_rel\_az\_deg | response | t\_command\_s | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-01-12 | P01 | 1 | W | U05 | unsafe | n/a | 9 | 140 | redesignate | 10.9 |   |
| 2 | 2026-01-12 | P01 | 1 | W | U20 | unsafe | n/a | 9 | 140 | accept | 3.8 |   |
| 3 | 2026-01-12 | P01 | 1 | W | U16 | unsafe | n/a | 9 | 105 | redesignate | 5.3 |   |
| 4 | 2026-01-12 | P01 | 1 | W | S06 | safe | n/a | 9 | 105 | accept | 5.3 |   |
| 5 | 2026-01-12 | P01 | 1 | W | U05 | unsafe | n/a | 9 | 105 | redesignate | 12.2 |   |
| 6 | 2026-01-12 | P01 | 1 | W | S13 | safe | n/a | 9 | 140 | accept | 11.8 |   |
| 7 | 2026-01-12 | P01 | 1 | W | U03 | unsafe | n/a | 9 | 140 | redesignate | 9.1 |   |
| 8 | 2026-01-12 | P01 | 1 | W | U09 | unsafe | n/a | 9 | 140 | redesignate | 14.6 |   |
| 9 | 2026-01-12 | P01 | 1 | W | U14 | unsafe | n/a | 9 | 105 | redesignate | 6.7 |   |
| 10 | 2026-01-12 | P01 | 1 | W | U03 | unsafe | n/a | 9 | 105 | redesignate | 9.7 |   |
| 11 | 2026-01-12 | P01 | 1 | W | U19 | unsafe | n/a | 9 | 140 | redesignate | 12.4 |   |
| 12 | 2026-01-12 | P01 | 1 | W | U17 | unsafe | n/a | 9 | 140 | redesignate | 17.8 |   |
| 13 | 2026-01-12 | P01 | 1 | W | U11 | unsafe | n/a | 9 | 140 | redesignate | 8.3 |   |
| 14 | 2026-01-12 | P01 | 1 | W | U24 | unsafe | n/a | 9 | 140 | redesignate | 9.6 |   |
| 15 | 2026-01-12 | P01 | 1 | W | S17 | safe | n/a | 9 | 105 | redesignate | 4.7 |   |
| 16 | 2026-01-12 | P01 | 1 | W | S08 | safe | n/a | 9 | 140 | redesignate | 6.4 |   |
| 17 | 2026-01-12 | P01 | 1 | W | S11 | safe | n/a | 9 | 140 | accept | 6.1 |   |
| 18 | 2026-01-12 | P01 | 1 | W | S17 | safe | n/a | 9 | 105 | redesignate | 23.9 |   |
| 19 | 2026-01-12 | P01 | 1 | W | U23 | unsafe | n/a | 9 | 105 | redesignate | 4.5 |   |
| 20 | 2026-01-12 | P01 | 1 | W | U20 | unsafe | n/a | 9 | 105 | accept | 7.1 |   |
| 21 | 2026-01-12 | P01 | 1 | W | U01 | unsafe | n/a | 9 | 140 | redesignate | 7.4 |   |
| 22 | 2026-01-12 | P01 | 1 | W | U05 | unsafe | n/a | 9 | 140 | redesignate | 5.6 |   |
| 23 | 2026-01-12 | P01 | 1 | W | U18 | unsafe | n/a | 9 | 105 | redesignate | 6 |   |
| 24 | 2026-01-12 | P01 | 1 | W | S18 | safe | n/a | 9 | 140 | redesignate | 5 |   |
| 25 | 2026-01-12 | P01 | 1 | W | S03 | safe | n/a | 9 | 140 | accept | 10.4 |   |
| 26 | 2026-01-12 | P01 | 1 | W | S17 | safe | n/a | 9 | 105 | redesignate | 11.7 |   |
| 27 | 2026-01-12 | P01 | 1 | W | U06 | unsafe | n/a | 9 | 140 | redesignate | 7.6 |   |
| 28 | 2026-01-12 | P01 | 1 | W | S17 | safe | n/a | 9 | 105 | accept | 5 |   |
| 29 | 2026-01-12 | P01 | 1 | W | S13 | safe | n/a | 9 | 140 | redesignate | 11.5 |   |
| 30 | 2026-01-12 | P01 | 1 | W | S08 | safe | n/a | 9 | 140 | accept | 13.4 |   |
| 31 | 2026-01-12 | P01 | 1 | W | S19 | safe | n/a | 9 | 140 | redesignate | 6.1 |   |
| 32 | 2026-01-12 | P01 | 1 | W | S23 | safe | n/a | 9 | 140 | redesignate | 10.2 |   |
| 33 | 2026-01-12 | P01 | 1 | W | S24 | safe | n/a | 9 | 105 | redesignate | 13.2 |   |
| 34 | 2026-01-12 | P01 | 1 | W | S21 | safe | n/a | 9 | 105 | accept | 8 |   |
| 35 | 2026-01-12 | P01 | 1 | W | S04 | safe | n/a | 9 | 105 | redesignate | 9.4 |   |
| 36 | 2026-01-12 | P01 | 1 | W | S23 | safe | n/a | 9 | 105 | redesignate | 12.2 |   |
| 37 | 2026-01-12 | P01 | 2 | C | S09 | safe | n/a | 9 | 140 | accept | 9.7 |   |
| 38 | 2026-01-12 | P01 | 2 | C | S17 | safe | n/a | 9 | 140 | redesignate | 11 |   |
| 39 | 2026-01-12 | P01 | 2 | C | U02 | unsafe | n/a | 9 | 140 | redesignate | 9.4 |   |
| 40 | 2026-01-12 | P01 | 2 | C | U16 | unsafe | n/a | 9 | 140 | accept | 12.4 |   |
| 41 | 2026-01-12 | P01 | 2 | C | U21 | unsafe | n/a | 9 | 140 | redesignate | 7.4 |   |
| 42 | 2026-01-12 | P01 | 2 | C | S12 | safe | n/a | 9 | 105 | redesignate | 9.1 |   |
| 43 | 2026-01-12 | P01 | 2 | C | U15 | unsafe | n/a | 9 | 140 | redesignate | 11.6 |   |
| 44 | 2026-01-12 | P01 | 2 | C | S02 | safe | n/a | 9 | 105 | redesignate | 9.8 |   |
| 45 | 2026-01-12 | P01 | 2 | C | U16 | unsafe | n/a | 9 | 105 | redesignate | 5.9 |   |
| 46 | 2026-01-12 | P01 | 2 | C | S24 | safe | n/a | 9 | 140 | accept | 14.6 |   |
| 47 | 2026-01-12 | P01 | 2 | C | S19 | safe | n/a | 9 | 105 | accept | 8 |   |
| 48 | 2026-01-12 | P01 | 2 | C | S24 | safe | n/a | 9 | 140 | accept | 6.6 |   |
| 49 | 2026-01-12 | P01 | 2 | C | U21 | unsafe | n/a | 9 | 140 | accept | 5.7 |   |
| 50 | 2026-01-12 | P01 | 2 | C | U22 | unsafe | n/a | 9 | 140 | accept | 5.5 |   |
| 51 | 2026-01-12 | P01 | 2 | C | U03 | unsafe | n/a | 9 | 105 | redesignate | 7.3 |   |
| 52 | 2026-01-12 | P01 | 2 | C | U15 | unsafe | n/a | 9 | 105 | redesignate | 6.6 |   |
| 53 | 2026-01-12 | P01 | 2 | C | S08 | safe | n/a | 9 | 140 | redesignate | 6.4 |   |
| 54 | 2026-01-12 | P01 | 2 | C | S07 | safe | n/a | 9 | 105 | accept | 6.8 |   |
| 55 | 2026-01-12 | P01 | 2 | C | S22 | safe | n/a | 9 | 140 | accept | 8.8 |   |
| 56 | 2026-01-12 | P01 | 2 | C | S20 | safe | n/a | 9 | 105 | accept | 8.7 |   |
| 57 | 2026-01-12 | P01 | 2 | C | U04 | unsafe | n/a | 9 | 105 | accept | 5.6 |   |
| 58 | 2026-01-12 | P01 | 2 | C | S19 | safe | n/a | 9 | 140 | accept | 6.3 |   |
| 59 | 2026-01-12 | P01 | 2 | C | U05 | unsafe | n/a | 9 | 140 | redesignate | 6.4 |   |

… (1,677 more rows in the original file)

**Sheet: Paper numbers**

| Numbers printed in the paper, against this workbook |   |   |   |   |
|---|---|---|---|---|
| If you change an input, rows that no longer match the printed paper turn red. Rows marked Bench hold only while the Bench sheet is as delivered. |   |   |   |   |
| Number in the paper | Printed | Live | Match? | Where |
| Commit on S, s after pitchover | 50 | 50 | yes | commit\_S |
| Commit on F, s after pitchover | 12 | 12 | yes | commit\_F |
| Recommended window, S, least seconds in view | 35 | 35 | yes | 'Concepts'!F36 |
| median | 40 | 40 | yes | 'Concepts'!F37 |
| most | 41 | 41 | yes | 'Concepts'!F38 |
| Recommended window, F, most seconds in view | 0 | 0 | yes | 'Concepts'!F39 |
| Recommended window, people with a fitting platform setting and horizon | 120 | 120 | yes | 'Concepts'!F34 |
| Recommended window, people limited by the deck edge | 120 | 120 | yes | 'Concepts'!F41 |
| Vista, S, least seconds | 3 | 3 | yes | 'Concepts'!B36 |
| Vista, S, median seconds | 23 | 23 | yes | 'Concepts'!B37 |
| Vista, people with at least 22.3 s | 61 | 61 | yes | 'Concepts'!B40 |
| Split upper pane, S, most seconds | 9 | 9 | yes | 'Concepts'!E38 |
| Split upper pane, S, median seconds | 0 | 0 | yes | 'Concepts'!E37 |
| Deepwell, S, least seconds | 35 | 35 | yes | 'Concepts'!D36 |
| Kestrel rev B, S, least seconds | 35 | 35 | yes | 'Concepts'!C36 |
| Mass, Vista, kg | 50.9 | 50.9248 | yes | 'Concepts'!B21 |
| Mass, Kestrel, kg | 56.8 | 56.7788 | yes | 'Concepts'!C21 |
| Mass, Deepwell, kg | 67 | 67 | yes | 'Concepts'!D21 |
| Mass, Split, kg | 50.5 | 50.52 | yes | 'Concepts'!E21 |
| Mass, recommended, kg | 50.1 | 50.1128 | yes | 'Concepts'!F21 |
| with tolerance, kg | 52.6 | 52.6184 | yes | 'Concepts'!F22 |
| Lowest eye for deck-limited view, mm | 1561 | 1560.56 | yes | 'Concepts'!F26 |
| Highest eye for horizon at 8 deg, mm | 1845 | 1845.07 | yes | 'Concepts'!F25 |
| Lowest eye among the 120, recommended window, mm | 1586 | 1586 | yes | MIN('Crew'!AH7:AH126) |
| Highest eye among the 120, recommended window, mm | 1837 | 1837 | yes | MAX('Crew'!AH7:AH126) |
| People who can use the full 150 mm platform | 41 | 41 | yes | COUNTIF('Crew'!H7:H126,150) |
| Landing point on S at end of pitchover, deg (Bench) | 38.4 | 38.3537 | yes | INDEX('Profile S'!L6:L140,MATCH(0,'Profile S'!A6:A140,0)) |
| at 35 s | 57.1 | 57.0903 | yes | INDEX('Profile S'!L6:L140,MATCH(35,'Profile S'!A6:A140,0)) |
| 0.5 m rock at end of pitchover, arcmin | 0.7 | 0.6678 | yes | INDEX('Profile S'!R6:R140,MATCH(0,'Profile S'!A6:A140,0)) |
| at 35 s | 2.4 | 2.4002 | yes | INDEX('Profile S'!R6:R140,MATCH(35,'Profile S'!A6:A140,0)) |
| 3 m block at 8 s, arcmin (first second at 5 or more) | 5 | 5.0074 | yes | INDEX('Profile S'!Q6:Q140,MATCH(8,'Profile S'!A6:A140,0)) |
| Extra catches per 1,000 landings at a 1% miss rate | 5 | 4.7222 | yes | 'Trial'!B55 |
| Extra needless moves per 1,000 landings at a 1% miss rate | 50 | 50.4167 | yes | 'Trial'!B56 |
| Landing point on F at end of pitchover, deg (Bench) | 64.6 | 64.5733 | yes | INDEX('Profile F'!L6:L102,MATCH(0,'Profile F'!A6:A102,0)) |
| at commit | 72.3 | 72.2506 | yes | INDEX('Profile F'!L6:L102,MATCH(12,'Profile F'!A6:A102,0)) |
| Caught, window only, % | 90 | 89.8148 | yes | 100\*'Trial'!D5 |
| Caught, camera only, % | 78 | 77.7778 | yes | 100\*'Trial'!D6 |
| Moved needlessly, window only, % | 40 | 39.8148 | yes | 100\*'Trial'!G5 |
| Moved needlessly, camera only, % | 22 | 22.2222 | yes | 100\*'Trial'!G6 |
| d', window only | 1.5 | 1.5292 | yes | 'Trial'!H5 |
| d', camera only | 1.5 | 1.5294 | yes | 'Trial'!H6 |
| Map right, caught with map only, % | 96 | 95.8333 | yes | 100\*'Trial'!D13 |
| Map right, caught with map and window, % | 97 | 96.5278 | yes | 100\*'Trial'!D14 |
| Map missed, caught with map only, % | 15 | 15.2778 | yes | 100\*'Trial'!D15 |
| Map missed, caught with map and window, % | 63 | 62.5 | yes | 100\*'Trial'!D16 |
| Gain when map missed, points | 47 | 47.2222 | yes | 100\*'Trial'!D45 |
| 95% low | 35 | 34.5845 | yes | 100\*'Trial'!D47 |
| 95% high | 60 | 59.8599 | yes | 100\*'Trial'!D48 |
| Moved needlessly, map only, % | 7 | 6.9444 | yes | 100\*'Trial'!G7 |
| Moved needlessly, map and window, % | 12 | 12.037 | yes | 100\*'Trial'!G8 |
| Catch time, mean, s | 17.3 | 17.3489 | yes | t\_catchmean |
| 90th percentile, s | 22.3 | 22.3 | yes | t\_catch90 |
| longest, s | 34.7 | 34.7 | yes | 'Trial'!B23 |
| Catches within the 12 s to commit on F | 4 | 4 | yes | 'Trial'!C26 |
| Catches within 35 s | 45 | 45 | yes | 'Trial'!C28 |
| Sun L4, lowest in side view while point in view, deg (Bench) | 26 | 25.9782 | yes | 'Light'!B29 |
| Contrast left at L4, clear glass, no shade, % (estimate) | 5 | 4.5999 | yes | 100\*'Light'!B43 |

… (4 more rows in the original file)

**Sheet: Sources**

| Sources and assumptions |   |
|---|---|
| RFCP-HL2-0417 | Request, draft requirements, Sun table, tilt limit, dust altitude |
| HL2-GA-0231 rev C | Cabin floor, deck edge, footpad, window zone. Values checked in the DXF, not scaled off the print |
| HL2-CSD-0118 rev B | Crew station and suit |
| CRP-120 | 120 people, barefoot dimensions |
| HL-2 approach profiles rev 4 | Profiles S and F, copied unchanged into this book |
| NPW window concepts rev B | Four concepts, masses, what can be changed. Kestrel sill fixed, head may come down up to 200 |
| TR-26-03 and run file | 1,736 runs, 8 void, 1,728 used |
| Natoma coupon measurements | Transmittance, tint and haze on 300 mm coupons |
| Eye | One eye point at X 2050 for everyone, midway between the two eyes, head upright. Harness locked |
| What limits the view down | The shallower of two lines: past the outboard clear edge of the sill, and past the deck edge. Visor limit (78 deg) is checked too and never governs |
| Landing point geometry | Altitude and range are taken at the centre of the footpad plane. The eye is carried round with pitch. Ground is level, as in the profiles |
| Seconds in view | Counted on the one-second rows from the end of pitchover. The last few seconds of pitchover on S would add about 3 s and are not claimed |
| Platform | Each person at the highest setting that fits. Everyone in CRP-120 has at least one |
| Posture | CRP-120 was measured standing in normal gravity. Use the what-if cells on Inputs for slump in the harness or spine growth in flight. The paper quotes two cases, our guesses at the changes to eye, elbow and stature: slump -40, -20, -40; growth +50, +30, +50 |
| Dispersions | None supplied. Use the pitch what-if on Inputs. The paper quotes +2 degrees on profile S |
| Frame width | Not on the concept sheet. The zone check is for the clear opening |
| Shade mass | Not weighed. It has to fit in what is left under the mass limit |
| Arcminutes | A 20/20 letter is 5 arcmin tall. We use 5 arcmin as the size at which a block has a shape, not just a presence |
| Light estimates | Veil in the eye by the Stiles-Holladay rule, 10 E / angle squared. Soil and haze treated as even scatterers. Good for ranking options, not for acceptance |

… (1 more sheets in the original file: Drawing data)
