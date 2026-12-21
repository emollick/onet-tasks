# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## K22\_control\_deck\_sheet\_revD.pdf

[Open the file](inputs/K22_control_deck_sheet_revD.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
K22 control deck
Kettle Brook Exhibits, Worcester MA. Standard kiosk hardware.
Sheet K22-04, rev D
J. Yazzie, 17 March 2026. Page 1 of 2
Deck, seen from above
LEFT LEVER
rest (sprung)
pulled
RIGHT LEVER
rest (sprung)
pulled
BUTTON, 60 mm
210 mm
210 mm
680 mm overall
screen side
player side
What the computer sees
Control
USB keyboard output
Behavior
Left lever
A
Key goes down when pulled, comes up when released.
Held as long as the lever is held.
Right lever
L
Same as left lever.
Button
Space
Key goes down on press, comes up on release.
Staff key switch (inside cabinet
door)
F9
Used by our launcher to restart the kiosk. Leave it alone.
Notes
The encoder shows up as a plain USB keyboard. No driver. All controls can be held at the same time.
A held control repeats its key the way any keyboard does (about 500 ms, then roughly 30 a second). Software should act on
the first key-down and ignore the repeats.
Lever travel is 40 mm. Pull force 9 N, light enough for a six-year-old and within reach and force limits for accessible controls.
Levers do not latch.

--- page 2 of 2 ---
K22 control deck
Kettle Brook Exhibits, Worcester MA. Standard kiosk hardware.
Sheet K22-04, rev D
J. Yazzie, 17 March 2026. Page 2 of 2
Screen and cabinet
Item
Value
Display
43 in. LCD, 1920 x 1080, 60 Hz, landscape, not a touch screen
Player to screen
About 750 mm. Onlookers stand up to 3 m back
Smallest text a player must read
36 px high at 1920 x 1080
Smallest number or symbol read from 3 m
64 px high
Color
Never use color alone to tell two states apart. Add shape, position or
motion
Flashing
Nothing faster than 3 flashes a second
Safe area
Keep 48 px clear on all sides. The bezel covers the edge on some units
Deck height
790 mm to top of deck, knee space 690 mm
Revisions
Rev
Date
Change
A
11 Sep 2023
First issue
B
6 Feb 2024
Button up from 45 to 60 mm
C
22 Oct 2024
Right lever moved from K to L; two of our bench laptops were dropping A + K + Space
D
17 Mar 2026
Display changed from 32 to 43 in. Text sizes updated to suit
```

## LockTender\_concept\_sheet\_v3.docx

[Open the file](inputs/LockTender_concept_sheet_v3.docx) · Word document, 38 KB

Concept sheet, v3. Sean Butler, 8 June 2026. Job 26-014, Water Street Canal Museum, Gallery 2 kiosk.

#### The idea

You keep a lock on the Blackstone Canal for one shift. Boats come down from Worcester and up from Providence, and every one of them needs you. Work the gates, wave them through, and try not to drain the pond, because the mill next door runs on the same water.

The canal ran from 1828 to 1848, and boatmen and mill owners argued over water for most of it. We want a visitor to walk away having felt that argument in their hands.

#### What we hope players find out for themselves

Raising a boat takes one lockful out of the upper pond. That water stays in the chamber, so the next boat going down can ride it out for free. One up, one down: one lockful for two boats. Two boats running the same way: the lock has to be turned around empty in between, and that costs time and, sooner or later, another lockful. So when a boat is waiting and the lock is set the wrong way for it, do you turn the lock around now, or hold on for the boat that is coming the other way?

We never tell the player this. The game has to show it.

#### Controls

Two levers and one button. One person can play; two people can take a lever each.

| **Control**         | **What it does**                                                                                                                                                                                                        |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Left lever (hold)   | Works the upper end. If the chamber is below the upper level, the paddles open and water runs in from the upper pond. Once the levels match, the upper gates swing open and stay open for as long as the lever is held. |
| Right lever (hold)  | Works the lower end. If the chamber is above the lower level, the paddles open and water runs out to the lower pond. Once the levels match, the lower gates swing open and stay open for as long as the lever is held.  |
| Let go of a lever   | Paddles drop and the chamber stays at whatever level it had reached. Open gates swing shut. If a boat is in the gateway the gates wait until it is clear.                                                               |
| Wave button (press) | Waves a boat through gates that are fully open. If there is a boat in the chamber and the gates on its way out are open, it leaves. If the chamber is empty, the first boat waiting at the open gates comes in.         |

#### Rules of the lock

- The chamber holds one boat.

- Boats wait in line at their own end, first come first served. A boat coming down always leaves by the lower gates and a boat going up by the upper gates. Nobody backs out.

- Both levers held with all gates shut: the paddles at both ends are open, water runs straight through from pond to pond, the chamber level stays put and no gates open. Nothing breaks. You have just wasted water.

- While one pair of gates is open or moving, the lever at the other end does nothing. It should look and feel stuck, so the player knows why.

- If the upper pond runs dry, the chamber only fills as fast as the brook feeds the pond.

- A lockful is the same amount of water whatever the pond is at, and full is always full, even if the pond is drawn low. How to draw that is open.

- If the upper pond is over capacity the extra goes over the waste weir and is gone.

- A boat that waits too long at the landing ties up for the night. It is lost, with no other penalty. A boat stops counting its wait once it is waved in.

- A boat counts as through when it is fully out of the far gates. A boat still in the lock at the end of the shift does not count.

- The mill wheel turns while the upper pond is at or above the mill line and stops while it is below.

#### One shift

The shift starts with the chamber empty (at the lower level), all gates shut and nobody in the lock. It ends on the bell. The end card shows boats through, how long the mill stood still, and up to three stars. Numbers are in LockTender_starting_values.xlsx.

#### Feel

Heavy, wet, slow to start and satisfying to finish. Water is the star: the player should be able to read the chamber level and the pond from the other side of the gallery. No failing, no scolding. A slow keeper still gets boats through.

#### Later, maybe

Packet boats with passengers in a hurry. Ice in December. A second lock downstream. A mill owner who comes out and shouts.

## LockTender\_kickoff\_notes\_2026-06-10.docx

[Open the file](inputs/LockTender_kickoff_notes_2026-06-10.docx) · Word document, 38 KB

Wednesday 10 June 2026, 1:30 to 2:20, small conference room. Job 26-014.  
There: Gregory Papadakis, Beverly Spencer, Robert Weaver, Eric Guzman, Jose Yazzie, Sean Butler, Joan Fernandez (notes).

#### Where we are

Museum likes the concept. Gregory has to tell them by 30 June whether we go ahead to full production on this one or fall back to the map table. He wants to play something before he decides. Review is Thursday 18 June at 10:00, 45 minutes, same people, on the big screen.

#### What the prototype is for

Three questions we want to be able to answer after everyone has had a turn:

1.  Can a new player work two levers and a button within the first 20 seconds or so, without anyone explaining?

2.  Do players notice that alternating up and down boats saves water, without being told?

3.  When the pond is low, is "turn the lock around or wait for the other boat" a real choice, or is one answer always right?

Beverly would like these on a card we can bring up before and after we play, and put away again so that they do not give the game away.

#### Agreed

- **One screen, playable start to finish.** Start, one full shift, end card, straight into another go. The wave button should start a round and restart one, since people will be handing the deck along.

- **Plain shapes.** Robert: flat boxes and a few colors. If it looks finished everyone will talk about the art. But the water, the gates and which way a boat is headed have to read from the back of the room.

- **Two seasons, switchable on the spot.** Spring has plenty of water, August does not. Gregory wants to play one and then the other.

- **Lookout on and off.** Sean thinks players need to see who is coming. Beverly is not sure. Make it a switch so we can try a round each way. Boats still arrive at the same times either way.

- **Same boats every round.** Use the list in the spreadsheet so that rounds can be compared.

- **Tuning panel.** Eric wants to change the starting values on the spot, without opening the code, and get back to the originals with one press. Changes can take effect at the next round. He also wants a live readout: what the lock is doing, chamber level, pond in lockfuls, lockfuls drawn, boats through and lost, seconds the mill has been stopped. All of it hidden unless called up.

- **Real controls.** Jose will have a spare K22 deck on the bench. It looks like a keyboard to the computer, so use its keys and it will just work. Put our own switches on keys the deck does not use, and list them somewhere we can find them.

- **No reading needed to play.** A word or a number here and there is fine.

#### Not in this one

Sound, finished art, animation polish, attract loop, Spanish, saved scores, packet boats or anything else from the "later, maybe" list. Not a build for the gallery either; Eric will start clean if we go ahead.

#### Other

- Review runs on the conference room laptop: Windows, current Chrome, 1920 x 1080 to the wall display. The wifi in there is bad, so nothing should load from the internet.

- Jose: cabinet drawings for Gallery 2 are waiting on the museum's outlet locations. Joan to chase.

- Robert out Friday 19 June.

## LockTender\_screen\_block-in.png

[Open the file](inputs/LockTender_screen_block-in.png) · picture, 233 KB

Picture, 1600 x 900 pixels (233 KB).

## LockTender\_starting\_values.xlsx

[Open the file](inputs/LockTender_starting_values.xlsx) · Excel workbook, 9 KB

**Sheet: Values**

| Lock Tender: starting values |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-014. S. Butler, 9 June 2026. First guesses, meant to be changed. Low and high are the range worth trying. |   |   |   |   |   |
| Value | Start | Unit | Low | High | Notes |
| Shift length | 120 | s | 60 | 180 | Museum asked for about two minutes a turn |
| Fill, empty to full | 5 | s | 2 | 10 | Steady rate. Part fills take part of the time |
| Empty, full to empty | 5 | s | 2 | 10 | Steady rate |
| Gates swing open | 1 | s | 0.5 | 3 | After the levels match |
| Gates swing shut | 1 | s | 0.5 | 3 |   |
| Boat moves in | 3 | s | 1 | 6 | Landing to chamber |
| Boat moves out | 3 | s | 1 | 6 | Chamber to clear of the gates |
| Boat will wait at landing | 45 | s | 15 | 90 | Then ties up for the night |
| Lookout warning | 12 | s | 0 | 20 | How long a boat shows on the lookout before it reaches the landing. Boats 1 and 2 are already on it when the shift starts |
| Upper pond capacity | 6 | lockfuls | 4 | 10 | Over this goes down the waste weir |
| Mill line | 1 | lockfuls | 0 | 4 | Wheel stops while the pond is below this |
| Run-through, both levers held | 0.2 | lockfuls/s | 0.1 | 0.5 | Same rate as filling |

**Sheet: Seasons**

| Seasons |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Only these two values change between seasons. |   |   |   |   |   |   |
| Value | Spring | August | Unit | Low | High | Notes |
| Upper pond at start of shift | 5 | 3 | lockfuls | 0 | 10 |   |
| Brook adds one lockful every | 30 | 45 | s | 10 | 120 | Runs steadily all shift, not in lumps |

**Sheet: Boats**

| Boats in one shift |   |   |   |   |   |
|---|---|---|---|---|---|
| Same list for both seasons. Names and cargo are for color and do not have to show in the prototype. |   |   |   |   |   |
| No. | Reaches landing (s from start) | Headed | Waits at | Name | Cargo |
| 1 | 2 | Up | Lower | Reaper | Coal |
| 2 | 6 | Down | Upper | Blackstone Lass | Chairs |
| 3 | 22 | Down | Upper | Two Brothers | Cider barrels |
| 4 | 30 | Down | Upper | Uxbridge | Granite |
| 5 | 48 | Up | Lower | Providence Trader | Flour |
| 6 | 56 | Up | Lower | Quick Return | Cotton bales |
| 7 | 60 | Down | Upper | Olive Branch | Paper |
| 8 | 74 | Up | Lower | Mary Alden | Salt fish |
| 9 | 82 | Down | Upper | Mendon | Hay |
| 10 | 88 | Down | Upper | Good Intent | Cotton cloth |
| 11 | 100 | Up | Lower | Narragansett | Molasses |
| 12 | 106 | Down | Upper | Last Load | Shoes |

**Sheet: Stars**

| End card stars |   |
|---|---|
| Same for both seasons. |   |
| Stars | Needs |
| 1 | 4 or more boats through |
| 2 | 6 or more boats through |
| 3 | 7 or more boats through and the mill never stopped |
| Fewer than 4 boats: no stars, still a friendly card. |   |

## Re\_Lock\_Tender\_next\_steps.eml

[Open the file](inputs/Re_Lock_Tender_next_steps.eml) · email, 2 KB

```
From: Fatima Myers <fmyers@waterstreetcanal.org>
To: Beverly Spencer <bspencer@kettlebrookexhibits.com>
Cc: Joan Fernandez <jfernandez@kettlebrookexhibits.com>
Date: Thu, 11 Jun 2026 09:22:41 -0400
Subject: Re: Lock Tender, next steps

Hi Beverly,

Thank you for the note, and please tell Sean the concept sheet made
our director laugh out loud at the mill owner coming out to shout.

A few things from our side while you are trying it out:

- Gallery 2 gets a lot of school groups, mostly grades 2 to 5, and
  grandparents with one or two kids. On a busy day there is a line,
  so about two minutes a turn is right for us.
- Please don't let anybody lose. The old map game told children they
  had failed and we took it out after a month.
- Our docents get asked which way is which all day long. Worcester
  is the high end and Providence is the low end. If uphill is on the
  left and downhill is on the right, it will match the big model
  next to the kiosk.
- The thing our visitors never believe is how little water there was
  in August. If they leave knowing the boats and the mills were
  drinking from the same cup, I will be very happy.

I don't need to see the test version, but I would love to hear how
it goes. Outlet locations are with our facilities person and I will
send them to Joan this week.

Warmly,
Fatima

Fatima Myers
Exhibits and Education
Water Street Canal Museum, Worcester, MA


On Wed, Jun 10, 2026 at 4:33 PM Beverly Spencer wrote:
> Hi Fatima,
>
> Good news, everyone here wants to see Lock Tender on its feet. We
> are going to build a rough playable version in-house over the next
> week and try it on ourselves before we come back to you with a
> plan. Is there anything we should keep in mind about your visitors?
>
> Beverly
```
