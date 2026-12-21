# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HP1\_as\_built\_SG-2604-01.pdf

[Open the file](inputs/HP1_as_built_SG-2604-01.pdf) · PDF, 38 KB

```
ITEM
DESCRIPTION
QTY
WEIGHT
PRISM CONSTANT
A
62 mm round prism in tilting yoke (P-1)
1
.99 lb
-30 mm
B
25 mm mini round prism, plain collar, from the old peanut kit
1
.99 lb all in
-30 mm per sticker
T-1
Tube, 6061-T6, 1.25 OD x .083 wall
9.3 ft
.36 lb/ft
C-1
Stud and shoulder joint
1
.30 lb
F-1
Hardened point, 60 deg
1
.12 lb
H-1
Bipod clamp
1
.65 lb
B
A
5.750
6.000  (EXTENSION)
3.000  (SPACING)
9.600 OVERALL
.33
JOINT C-1
5/8-11 stud and shoulder
POINT F-1
TUBE T-1, 1.25 OD x .083 WALL
6061-T6, 2 PIECES
BIPOD CLAMP H-1
25 mm MINI
62 mm, YOKE
HP-1  HIDDEN POINT ROD, PROTOTYPE  -  AS BUILT
Lengths in decimal feet, taped on the bench 30 Jan 2026. Point on the left. Not to scale across the tube.
NOTES
1. In use the point sits on the mark and the bipod holds the rod at H-1.
    Nothing touches the rod in between.
2. Index line scribed on the upper tube, used for roll.
3. Joint broken for transport. Longest piece 5.75 ft.
4. Spacing checked A to B with the gun, agrees with the tape.
SELAH GAP INSTRUMENT SERVICE   Yakima, Washington
DRAWN  I. Espinoza   30 JAN 2026
CUSTOMER  Cowiche Bench Irrigation Dist.
DRAWING  SG-2604-01   REV A
SHEET 1 OF 1   SCALE NONE
```

## HP1\_trial\_notes.docx

[Open the file](inputs/HP1_trial_notes.docx) · Word document, 37 KB

#### HP-1 range trials, 3 and 5 February 2026

Emeka Hill. Raw shots are in HP1_trial_raw.csv.

##### Set-up

- Gun on the concrete pillar behind the shop, forced centering, so it never moved between days. Pillar N 5000.000, E 5000.000, center of the gun at elevation 105.312. Circle set so zero is grid north.

- Cowiche Bench's own 5 second gun, serial 1734862, the one Pedro tested in January. Standard distance mode, -30 set for the job, face 1 only, because that is how the district crew will do it.

- Two hardened seats set in concrete, a small cone the point drops into. Their positions were fixed ahead of time by levelling and repeat sets and are good to about a thousandth.

- Rod held by the bipod at the clamp, point in the seat. Lean set with a digital level. All leans were to the east, straight across the line of sight.

- Roll means turning the whole rod about its own length. 000 is the index line facing up, then clockwise looking down the rod toward the point. Both prisms were turned back to the gun after each roll.

| Seat | Northing (ft) | Easting (ft) | Elevation (ft) |
|------|---------------|--------------|----------------|
| 80   | 5080.214      | 5000.137     | 100.482        |
| 200  | 5200.067      | 4999.842     | 99.871         |

Point names read seat, lean in degrees, roll, repeat, prism. 80-40-270-1A is the 80 ft seat, 40 degree lean, roll 270, first repeat, upper prism. 3 repeats of everything, both days, 144 tips in all.

Tuesday I used the rod exactly as Igor handed it over Monday night. It had to come apart to go in the truck after, so on Thursday it was screwed back together fresh.

Tuesday 200-20-090-2: I kicked a bipod leg between the prisms. Shot it again as 2R, use that one.

##### What I got

| Computed tip minus seat, all 144 | North  | East   | Elevation |
|----------------------------------|--------|--------|-----------|
| Average (ft)                     | -0.020 | +0.008 | -0.011    |
| Standard deviation (ft)          | 0.019  | 0.017  | 0.010     |

- Standing plumb, all 48 elevations were inside 0.02 ft. At 20 degrees, 47 of 48. At 40 degrees only 26 of 48.

- The spacing check was inside the 0.010 default on 131 of 144. The misses go both ways and average out to nothing, so the rod itself is straight and the prisms are where the drawing says.

- So I put the rest down to the gun. A 5 second gun is going to scatter, and anything you throw six feet past the prisms gets blown up.

##### What I would do

1.  Talk the district into a 1 second gun.

2.  Open the spacing up to 6 ft so there is less throw.

3.  Make the next one a single size that reaches everything on their list. 6 ft spacing and 11 ft extension would do it.

4.  Put 360 prisms on so nobody has to aim them.

## HP1\_trial\_raw.csv

[Open the file](inputs/HP1_trial_raw.csv) · CSV table, 19 KB

| Rec | Date | Time | Pt | Hz\_dms | Zen\_dms | SD\_ft | Face |
|---|---|---|---|---|---|---|---|
| 1 | 02/03/2026 | 09:12:08 | 80-00-000-1A | 000-04-47 | 087-01-38 | 80.337 | F1 |
| 2 | 02/03/2026 | 09:12:35 | 80-00-000-1B | 000-05-11 | 089-10-01 | 80.225 | F1 |
| 3 | 02/03/2026 | 09:13:47 | 80-00-000-2A | 000-05-40 | 087-01-51 | 80.333 | F1 |
| 4 | 02/03/2026 | 09:14:04 | 80-00-000-2B | 000-05-44 | 089-10-20 | 80.226 | F1 |
| 5 | 02/03/2026 | 09:15:09 | 80-00-000-3A | 000-05-38 | 087-01-48 | 80.336 | F1 |
| 6 | 02/03/2026 | 09:15:23 | 80-00-000-3B | 000-05-38 | 089-09-57 | 80.229 | F1 |
| 7 | 02/03/2026 | 09:16:43 | 80-00-090-1A | 000-04-48 | 087-01-40 | 80.316 | F1 |
| 8 | 02/03/2026 | 09:17:05 | 80-00-090-1B | 000-04-49 | 089-10-04 | 80.209 | F1 |
| 9 | 02/03/2026 | 09:18:04 | 80-00-090-2A | 000-04-23 | 087-01-40 | 80.314 | F1 |
| 10 | 02/03/2026 | 09:18:23 | 80-00-090-2B | 000-04-31 | 089-10-01 | 80.204 | F1 |
| 11 | 02/03/2026 | 09:19:49 | 80-00-090-3A | 000-03-52 | 087-01-45 | 80.313 | F1 |
| 12 | 02/03/2026 | 09:20:15 | 80-00-090-3B | 000-04-18 | 089-10-07 | 80.208 | F1 |
| 13 | 02/03/2026 | 09:21:08 | 80-00-180-1A | 000-05-00 | 087-01-46 | 80.301 | F1 |
| 14 | 02/03/2026 | 09:21:24 | 80-00-180-1B | 000-05-35 | 089-10-02 | 80.202 | F1 |
| 15 | 02/03/2026 | 09:22:28 | 80-00-180-2A | 000-05-56 | 087-01-44 | 80.310 | F1 |
| 16 | 02/03/2026 | 09:22:55 | 80-00-180-2B | 000-06-12 | 089-10-00 | 80.203 | F1 |
| 17 | 02/03/2026 | 09:24:10 | 80-00-180-3A | 000-07-03 | 087-01-33 | 80.309 | F1 |
| 18 | 02/03/2026 | 09:24:33 | 80-00-180-3B | 000-06-43 | 089-10-05 | 80.206 | F1 |
| 19 | 02/03/2026 | 09:25:26 | 80-00-270-1A | 000-06-03 | 087-01-30 | 80.333 | F1 |
| 20 | 02/03/2026 | 09:25:43 | 80-00-270-1B | 000-06-09 | 089-10-05 | 80.226 | F1 |
| 21 | 02/03/2026 | 09:27:00 | 80-00-270-2A | 000-05-36 | 087-01-43 | 80.336 | F1 |
| 22 | 02/03/2026 | 09:27:30 | 80-00-270-2B | 000-05-51 | 089-10-01 | 80.232 | F1 |
| 23 | 02/03/2026 | 09:28:53 | 80-00-270-3A | 000-06-02 | 087-01-49 | 80.334 | F1 |
| 24 | 02/03/2026 | 09:29:11 | 80-00-270-3B | 000-06-07 | 089-10-13 | 80.222 | F1 |
| 25 | 02/03/2026 | 09:36:35 | 80-20-000-1A | 002-15-15 | 087-24-13 | 80.371 | F1 |
| 26 | 02/03/2026 | 09:36:53 | 80-20-000-1B | 001-32-03 | 089-25-04 | 80.258 | F1 |
| 27 | 02/03/2026 | 09:38:27 | 80-20-000-2A | 002-16-18 | 087-24-40 | 80.369 | F1 |
| 28 | 02/03/2026 | 09:38:56 | 80-20-000-2B | 001-32-41 | 089-25-18 | 80.257 | F1 |
| 29 | 02/03/2026 | 09:39:58 | 80-20-000-3A | 002-19-20 | 087-25-33 | 80.375 | F1 |
| 30 | 02/03/2026 | 09:40:27 | 80-20-000-3B | 001-35-00 | 089-25-56 | 80.264 | F1 |
| 31 | 02/03/2026 | 09:41:56 | 80-20-090-1A | 002-16-52 | 087-24-54 | 80.338 | F1 |
| 32 | 02/03/2026 | 09:42:20 | 80-20-090-1B | 001-33-22 | 089-25-27 | 80.232 | F1 |
| 33 | 02/03/2026 | 09:43:46 | 80-20-090-2A | 002-14-28 | 087-23-44 | 80.349 | F1 |
| 34 | 02/03/2026 | 09:44:03 | 80-20-090-2B | 001-31-39 | 089-24-45 | 80.231 | F1 |
| 35 | 02/03/2026 | 09:45:08 | 80-20-090-3A | 002-17-00 | 087-24-48 | 80.349 | F1 |
| 36 | 02/03/2026 | 09:45:33 | 80-20-090-3B | 001-33-15 | 089-25-24 | 80.228 | F1 |
| 37 | 02/03/2026 | 09:46:43 | 80-20-180-1A | 002-18-37 | 087-25-43 | 80.350 | F1 |
| 38 | 02/03/2026 | 09:47:01 | 80-20-180-1B | 001-34-41 | 089-26-00 | 80.226 | F1 |
| 39 | 02/03/2026 | 09:48:00 | 80-20-180-2A | 002-20-53 | 087-26-07 | 80.349 | F1 |
| 40 | 02/03/2026 | 09:48:26 | 80-20-180-2B | 001-36-16 | 089-26-33 | 80.234 | F1 |
| 41 | 02/03/2026 | 09:49:55 | 80-20-180-3A | 002-20-18 | 087-25-58 | 80.345 | F1 |
| 42 | 02/03/2026 | 09:50:23 | 80-20-180-3B | 001-35-52 | 089-26-25 | 80.227 | F1 |
| 43 | 02/03/2026 | 09:51:24 | 80-20-270-1A | 002-18-54 | 087-25-36 | 80.371 | F1 |
| 44 | 02/03/2026 | 09:51:51 | 80-20-270-1B | 001-35-00 | 089-26-04 | 80.255 | F1 |
| 45 | 02/03/2026 | 09:52:33 | 80-20-270-2A | 002-23-44 | 087-27-25 | 80.370 | F1 |
| 46 | 02/03/2026 | 09:52:55 | 80-20-270-2B | 001-38-06 | 089-27-09 | 80.250 | F1 |
| 47 | 02/03/2026 | 09:53:47 | 80-20-270-3A | 002-22-00 | 087-26-43 | 80.369 | F1 |
| 48 | 02/03/2026 | 09:54:12 | 80-20-270-3B | 001-37-08 | 089-26-41 | 80.250 | F1 |
| 49 | 02/03/2026 | 10:01:43 | 80-40-000-1A | 004-09-07 | 088-28-46 | 80.463 | F1 |
| 50 | 02/03/2026 | 10:02:10 | 80-40-000-1B | 002-48-27 | 090-08-11 | 80.317 | F1 |
| 51 | 02/03/2026 | 10:03:46 | 80-40-000-2A | 004-09-32 | 088-29-16 | 80.473 | F1 |
| 52 | 02/03/2026 | 10:04:11 | 80-40-000-2B | 002-48-34 | 090-08-09 | 80.316 | F1 |
| 53 | 02/03/2026 | 10:05:34 | 80-40-000-3A | 004-13-22 | 088-32-02 | 80.479 | F1 |
| 54 | 02/03/2026 | 10:06:02 | 80-40-000-3B | 002-51-03 | 090-10-24 | 80.322 | F1 |
| 55 | 02/03/2026 | 10:07:07 | 80-40-090-1A | 004-17-25 | 088-35-45 | 80.456 | F1 |
| 56 | 02/03/2026 | 10:07:32 | 80-40-090-1B | 002-53-46 | 090-12-43 | 80.296 | F1 |
| 57 | 02/03/2026 | 10:09:04 | 80-40-090-2A | 004-12-59 | 088-31-35 | 80.450 | F1 |
| 58 | 02/03/2026 | 10:09:30 | 80-40-090-2B | 002-50-35 | 090-10-02 | 80.295 | F1 |
| 59 | 02/03/2026 | 10:10:37 | 80-40-090-3A | 004-12-53 | 088-31-45 | 80.452 | F1 |

… (231 more rows in the original file)

## collector\_hidden\_point\_help.pdf

[Open the file](inputs/collector_hidden_point_help.pdf) · PDF, 3 KB

```
Hidden point rod
Field software help, section 7.4. Version 5.2
What it does
Works out the position of a point you cannot see by measuring two prisms on a straight rod whose point
rests on it. Measure prism 1 (upper, A), then prism 2 (lower, B). The program stores the tip as a normal
point.
Settings
Setting
Meaning
Limits / default
Spacing A-B
Distance between the two prism centers
0.5 to 10 ft
Extension B-Tip
Distance from the lower prism center to the end of the rod
0.1 to 15 ft
Spacing tolerance
Warns if the measured spacing differs from the entered
spacing by more than this
default 0.010 ft
Height offset
Subtracted straight down from the computed tip elevation
default 0.000 ft
Prism constant
One value, applied to both prisms. The program has no
way to hold a second one
job setting
Rod profiles
Spacing, Extension, Spacing tolerance and Height offset
can be saved under a name
up to 12
How the tip is computed
Positions of A and B come from angle and distance in the usual way. Then:
unit vector u = (B - A) / measured length of (B - A)
Tip = B + Extension x u
Tip elevation = Tip elevation - Height offset
The measured spacing is used for the warning and for direction only. The distance laid off past B is always
the Extension you entered. The program treats the rod as perfectly straight, with both prism centers and
the tip on one line.
Measuring
Each prism is measured once in the current face. To use both faces or more than one set, store each tip
as its own point and use Average Points (section 4.2), which takes the plain mean of the coordinates.
Warnings
Message
What to do
Spacing out of tolerance
Check you measured A first and B second. Check the rod did not
move. Re-measure or accept
Extension not set
Enter a value in the rod profile
Prisms too close
The two points are within 0.5 ft of each other
```

## district\_request\_2026-01-26.eml

[Open the file](inputs/district_request_2026-01-26.eml) · email, 2 KB

```
From: Tammy Bishop <tbishop@cowichebench-id.org>
To: Nancy Hansen <nancy@selahgapinstrument.com>
Cc: George Bowman <gbowman@cowichebench-id.org>
Date: Mon, 26 Jan 2026 15:42:10 -0800
Subject: Hidden point rods, what we need

Hi Nancy,

Good talking Friday. Here is what I promised, in writing. The structure list (Rev 2) and Aisha and John's sketch are with this.

We are rebuilding the canal model this spring and I need inverts at places nobody can see from the bank without climbing in. I would like three identical kits, one per crew.

What I need from them:

- Elevation of the invert good to 0.02 ft at 95 percent, so no more than one shot in twenty outside. Horizontal only has to be 0.10 ft at 95 percent. That is for the finished number against our control, so it has to include our control and the gun set-up. Figure those at 0.005 ft in elevation and 0.01 ft each way in horizontal, one sigma.
- One kit that does every structure on the list. If it takes more than one length of rod that is fine as long as it is one kit in one box.
- It has to ride in the truck side box, which is 78 inches inside.
- One person carries it and sets it up. Nothing over 9 lb put together, not counting the bipod legs.
- Parts no more than $1,250 a kit. Your shop time is separate, per the quote.
- We keep our own total stations. They are all the same 5 second model as the one Pedro just serviced, and the crews shoot one face.

George would like a flat foot on it. There is usually some silt on the floors, half an inch or so, and he does not want a point sinking into a soft joint. He would also like it to be one shot and move on. If you need more than that at some of them, tell us which ones and why and I will sell it to him.

The canal is dry until water-up on March 23, so the crews would like to start the first week of March. I will sign off on whatever you settle as the spec and it goes in our file, so please make it something I can read too.

Thanks for taking this on. Nobody else would even call me back.

Tammy

Tammy Bishop, PE
District Engineer, Cowiche Bench Irrigation District
```

## igor\_bench\_notes.txt

[Open the file](inputs/igor_bench_notes.txt) · text, 2 KB

```
HP-1 and the next rod - bench notes for Dana
Igor, Fri 6 Feb 2026

HP-1 ON THE BENCH, MON 2 FEB
- Set it on rollers right under the A and B stations, dial indicator at the
  point, turned it one full turn. Needle swung 0.41 in total, high to low.
- I was not happy with that so I touched up the point on the grinder after. Took
  a hair off the end. Drawing dims are from Friday, before I did it.
- Handed it to Emeka that night made up, joint tight.
- He says nothing in his shots was ever out 0.41, so maybe my rollers are no good.

WHAT I CAN HOLD ON NEW ONES
- Straightness: with the ground spigot joints (C-3) I will sign for 0.060 in
  total needle swing at the foot, rollers under A and B, any length you give me
  up to 11 ft past B. That is new, pins in. With C-1 I will not sign for anything.
- Prism centers on the tube centerline within 0.005 in. The swivel collars let
  you turn and tip the prism without its center moving.
- A to B and B to foot: measure on the length bench to 0.002 ft (about half a mm).
- Prism constants: Pedro's baseline gets each one to 0.3 mm. I have about twenty
  minis in the drawer to pick from.
- Can load a rod laid flat, held at the foot and the clamp, and read how far
  it bends, to 0.01 in. Never did it on HP-1.
- Pillar range: can lean a rod any direction now, I poured two more pads.

OTHER THINGS
- Tube comes in 8 ft sticks. Carbon has to have end fittings glued in. I have
  done it twice, they were dry indoor jobs.
- On the new ones I would leave the bipod clamp just above A, same as HP-1
  (.33 ft up). Allow .5 ft of tube above A altogether.
- My vote is stainless tube, T-3. Aluminum bends if you look at it.
- What I need from you: spacing, how many pieces and how long, what tube, joints,
  prisms and foot, how true each thing has to be and how I check it before it
  leaves here. If you put it on a drawing I will build it to the drawing.
```

## measurement\_sketch.pdf

[Open the file](inputs/measurement_sketch.pdf) · PDF, 31 KB

```
anything overhead: deck, hoist, beam, limb
lower prism center, lowest position
that can be seen from the gun
upper prism center, highest position
invert point
C
V
gun
D
gun to opening
Section shown through the plane the rod
leans in. For "Square" structures the gun
is really out of the page. For "In line" it
is where it is drawn here.
H
How V, H, C and D were measured at each structure
Cowiche Bench Irrigation District, January 2026. Not to scale.
```

## parts\_and\_prices\_feb2026.xlsx

[Open the file](inputs/parts_and_prices_feb2026.xlsx) · Excel workbook, 9 KB

**Sheet: Tube**

| Tube prices, quoted week of 2 Feb 2026. Stock lengths 8 ft, cut to suit. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Item | Material | OD (in) | Wall (in) | Bending modulus along tube (Msi) | Density (lb/in3) | Expansion (millionths per deg F) | Price per ft | Lead time | Igor says |
| T-1 | 6061-T6 aluminum | 1.25 | 0.083 | 10 | 0.0975 | 13.1 | 4.1 | in stock | Same as HP-1 |
| T-2 | 6061-T6 aluminum | 1.5 | 0.083 | 10 | 0.0975 | 13.1 | 4.9 | 2 days |   |
| T-3 | 304 stainless | 1.25 | 0.065 | 28 | 0.289 | 9.6 | 9.8 | 4 days | My pick. Stiff stuff |
| T-4 | Pultruded fiberglass | 1.5 | 0.125 | 2.8 | 0.067 | 5 | 6.2 | 3 days |   |
| T-5 | Carbon fiber, roll wrapped | 1.25 | 0.06 | 15 | 0.056 | 0.3 | 21 | 6 days | Needs bonded end fittings |
| T-6 | Carbon fiber, roll wrapped | 1.5 | 0.06 | 15 | 0.056 | 0.3 | 26 | 6 days | Needs bonded end fittings |
| T-7 | Carbon fiber, roll wrapped | 2 | 0.06 | 15 | 0.056 | 0.3 | 34 | 6 days | Needs bonded end fittings |

**Sheet: Joints**

| Joint sets. One set = male and female for one break in the rod. Repeat figure is how far off straight it can seat each time it is made up. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Item | Type | Body | Seats to within (deg) | OD | Weight per set (lb) | Price per set | Notes |
| C-1 | 5/8-11 stud and shoulder | Plated steel | 0.15 | 1-1/4 in | 0.3 | 18 | On HP-1 now |
| C-2 | Quick-release taper | Anodized aluminum | 0.05 | flush with tube | 0.28 | 64 | Fast |
| C-3A | Ground spigot, index pin, draw screw | 6061 aluminum | 0.015 | flush with tube | 0.26 | 96 | Pin means it only goes together one way |
| C-3S | Ground spigot, index pin, draw screw | 303 stainless | 0.015 | flush with tube | 0.34 | 118 | Same as C-3A in stainless |

**Sheet: Prisms**

| Prisms and mounts. Constant is in the sense the collector uses. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Item | Prism | Nominal constant (mm) | Maker tolerance on constant (mm) | Weight with mount (lb) | Price each | Notes |
| P-1 | 62 mm round in tilting yoke | -30 | +/- 2 | 0.99 | 95 | On HP-1, upper |
| P-2 | 25 mm mini round in swivel collar, collar turns on the tube and prism tips about its own center | -30 | +/- 2 | 0.35 | 78 | Plain collar version is on HP-1, lower |
| P-3 | 30 mm precision round in swivel collar, as P-2 | -30 | +/- 0.5 | 0.38 | 265 |   |
| P-4 | 360 degree prism, tube mount | -30 | +/- 5 depending on which face you hit | 0.95 | 310 | Emeka likes these, nobody has to aim it |
| S-1 | Bench measurement of prism constant, our baseline |   | +/- 0.3 |   | 25 | Per prism, shop time included |

**Sheet: Feet and hardware**

| Feet and other hardware. Feet screw into the bottom of the last tube. |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | What | Size | Weight (lb) | Price each | Notes |
| F-1 | Hardened point | 60 deg cone | 0.12 | 26 | On HP-1 |
| F-2 | Flat steel shoe, rigid | 1-1/2 in dia flat face | 0.25 | 22 | What George asked for |
| F-3 | Hardened ball | 1 in dia | 0.18 | 58 |   |
| F-4 | Swivel pad on ball joint | 2-1/2 in dia pad, ball center 5/8 in above sole | 0.45 | 74 | Swings 45 deg any way |
| H-1 | Bipod clamp, fits just above upper prism |   | 0.65 | 45 | Bipod itself is from district stock |
| G-1 | 1 second total station, used, with case |   |   | 14800 | Emeka asked for the price |

## structure\_schedule\_rev2.xlsx

[Open the file](inputs/structure_schedule_rev2.xlsx) · Excel workbook, 10 KB

**Sheet: Structures**

| Cowiche Bench Irrigation District |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hidden invert list for spring survey - Rev 2, 22 Jan 2026 |   |   |   |   |   |   |   |   |   |   |   |
| All lengths in US ft. See sheet "Read me" and the measurement sketch for V, H, C and D. |   |   |   |   |   |   |   |   |   |   |   |
| Structure | Location | Type | V (ft) | H (ft) | C (ft) | D (ft) | Clear gap at opening (in) | Gun position | Measured | By | Remarks |
| LM-03 | Lower Main 0+18 | Turnout box | 4.6 | 1.2 | 5.5 | 85 |   | Square | 2026-01-12 | A. Simmons |   |
| LM-07 | Lower Main 14+60 | Turnout box | 5.2 | 1.5 | 5 | 110 |   | In line | 2026-01-12 | A. Simmons |   |
| LM-11 | Lower Main 31+05 | Trash rack / turnout | 5.8 | 2.6 | 5.2 | 95 | 1.75 | Square | 2026-01-12 | A. Simmons | Bars 2 in on 1-3/4 clear |
| LM-12 | Lower Main 33+40 | Check | 4.1 | 0.6 | 6 | 140 |   | Square | 2026-01-12 | A. Simmons | Stop logs out |
| LM-16 | Lower Main 52+75 | Siphon inlet | 8.9 | 0.9 | 6.5 | 120 | 2 | Square | 2026-01-12 | A. Simmons | Rack bars 2 in clear |
| LM-17 | Lower Main 58+10 | Siphon outlet | 9.6 | 1.1 | 6 | 150 | 2 | In line | 2026-01-12 | A. Simmons | Rack bars 2 in clear |
| LM-21 | Lower Main 77+20 | Turnout box | 5 | 3 | 4.8 | 75 |   | In line | 2026-01-13 | A. Simmons | Canal road on one side only |
| LM-24 | Lower Main 90+95 | Turnout box | 4.4 | 2.2 | 4.6 | 130 |   | Square | 2026-01-13 | A. Simmons |   |
| LM-28 | Lower Main 112+30 | Pipe drop | 6.4 | 3.9 | 5.4 | 105 |   | Square | 2026-01-13 | A. Simmons |   |
| LM-30 | Lower Main 118+00 | Trash rack / pump sump | 6.9 | 4.1 | 5.2 | 80 | 1.75 | Square | 2026-01-13 | A. Simmons | 1-3/4 clear. Sump is cleaned each fall |
| LM-33 | Lower Main 131+45 | Turnout box | 3.8 | 1 | 4.4 | 160 |   | In line | 2026-01-13 | A. Simmons | Orchard road, watch for sprayers |
| LM-35 | Lower Main 140+10 | Road culvert inlet | 7.4 | 5.3 | 1.3 | 90 |   | In line | 2026-01-13 | A. Simmons | County bridge deck right overhead |
| A-02 | Lateral A 2+10 | Weir box | 3.2 | 0.4 | 5 | 65 |   | Square | 2026-01-14 | J. Harrison |   |
| A-05 | Lateral A 9+85 | Turnout box | 4 | 1.8 | 4.7 | 100 |   | In line | 2026-01-14 | J. Harrison |   |
| A-06 | Lateral A 13+30 | Turnout box | 4.2 | 2.9 | 4.6 | 115 |   | Square | 2026-01-14 | J. Harrison | Moss on the sill |
| A-09 | Lateral A 24+70 | Pipe drop | 6.1 | 3.6 | 5.6 | 125 |   | In line | 2026-01-14 | J. Harrison | Steep bank, gun only fits on the road |
| A-10 | Lateral A 26+15 | Weir box | 3 | 0.5 | 4.4 | 60 |   | Square | 2026-01-14 | J. Harrison |   |
| A-12 | Lateral A 33+20 | Turnout box |   |   |   |   |   |   |   |   | Piped over in 2023. Off the list, row kept for numbering |
| A-14 | Lateral A 41+00 | Turnout box | 4.7 | 1.4 | 5.2 | 135 |   | Square | 2026-01-15 | J. Harrison |   |
| A-15 | Lateral A 44+60 | Trash rack / turnout | 5.5 | 3.4 | 5 | 90 | 1.75 | In line | 2026-01-15 | J. Harrison | 1-3/4 clear. Fence line |
| A-19 | Lateral A 60+25 | Siphon inlet | 10.2 | 0.8 | 6.2 | 110 | 2 | Square | 2026-01-15 | J. Harrison | Rack bars 2 in clear. Deepest on Lateral A |
| A-20 | Lateral A 66+90 | Siphon outlet | 10.6 | 1.4 | 6 | 140 | 2 | Square | 2026-01-15 | J. Harrison | Rack bars 2 in clear |
| B-01 | Lateral B 0+35 | Turnout box | 4.9 | 1.1 | 4.9 | 70 |   | Square | 2026-01-16 | A. Simmons |   |
| B-04 | Lateral B 11+50 | Pump sump | 8.2 | 6 | 1.4 | 115 |   | In line | 2026-01-16 | A. Simmons | Hoist beam and motor mount over the opening |
| B-06 | Lateral B 18+20 | Turnout box | 4.3 | 2.4 | 4.5 | 120 |   | In line | 2026-01-16 | A. Simmons |   |
| B-08 | Lateral B 25+75 | Weir box | 2.9 | 0.3 | 4.6 | 95 |   | Square | 2026-01-16 | A. Simmons | Staff gauge here is off, see George |
| B-11 | Lateral B 37+40 | Trash rack / turnout | 6.2 | 3.7 | 5.1 | 85 | 1.75 | Square | 2026-01-19 | A. Simmons | 1-3/4 clear |
| B-12 | Lateral B 39+00 | Turnout box | 5.1 | 2 | 4.4 | 145 |   | Square | 2026-01-19 | A. Simmons | Silt about 1/2 in |
| B-15 | Lateral B 52+65 | Pipe drop | 6.6 | 2.7 | 5.5 | 100 |   | Square | 2026-01-19 | A. Simmons |   |
| B-17 | Lateral B 61+30 | Road culvert inlet | 6.3 | 4.6 | 1.1 | 110 |   | In line | 2026-01-19 | A. Simmons | Low headwall, box culvert |
| B-18 | Lateral B 64+05 | Turnout box | 3.9 | 0.9 | 5.3 | 155 |   | Square | 2026-01-19 | A. Simmons |   |
| C-02 | Lateral C 4+40 | Turnout box | 4.5 | 1.6 | 4.6 | 80 |   | Square | 2026-01-20 | J. Harrison |   |
| C-03 | Lateral C 8+95 | Check | 3.6 | 0.5 | 5.8 | 170 |   | Square | 2026-01-20 | J. Harrison |   |
| C-07 | Lateral C 21+10 | Turnout box | 5.3 | 3.2 | 4.9 | 105 |   | Square | 2026-01-20 | J. Harrison |   |
| C-08 | Lateral C 24+85 | Trash rack / turnout | 6 | 3 | 5 | 130 | 1 | Square | 2026-01-20 | J. Harrison | Old style rack, bars 1 in clear, welded |
| C-10 | Lateral C 30+75 | Pump sump |   |   |   |   |   |   |   | J. Harrison | Snowed in, could not get to it. Will measure when the road opens |
| C-12 | Lateral C 39+50 | Siphon inlet | 8.4 | 1.8 | 5.8 | 90 | 2 | In line | 2026-01-21 | J. Harrison | Rack bars 2 in clear |
| C-13 | Lateral C 45+15 | Siphon outlet | 9.1 | 1.2 | 5.6 | 100 | 2 | Square | 2026-01-21 | J. Harrison | Rack bars 2 in clear |
| C-16 | Lateral C 58+70 | Turnout box | 4.8 | 2.7 | 5 | 95 |   | In line | 2026-01-21 | J. Harrison |   |
| C-18 | Lateral C 66+20 | Weir box | 3.3 | 0.6 | 4.5 | 125 |   | Square | 2026-01-21 | J. Harrison |   |

**Sheet: Read me**

- What the columns mean (A. Simmons, J. Harrison)
- V: vertical drop from the lowest place the LOWER prism center can sit and still be seen from the gun, down to the invert point.
- H: horizontal distance from the opening over to the invert point. The rod has to lean by this much over the drop V.
- C: clear height, measured straight up, from that lowest lower-prism position to the highest place the UPPER prism center can go before something overhead stops the rod. Room for the top of the rod above the upper prism is already taken off.
- V, H and C were taken with a tape and plumb bob, to the nearest 0.1 ft.
- D: distance from the gun position we would use to the opening. These are the closest workable positions, we walked every one.
- Clear gap: narrowest way through for the rod, between rack bars. Blank means the opening is 6 in or wider.
- Gun position, Square: the rod leans across the line of sight. In line: the rod leans toward or away from the gun and there is nowhere else to stand.
- The lower prism can sit higher than the lowest position if the rod is longer. It just uses up some of C.
- 40 rows. Canal stays dry until water-up on 23 March 2026.

## total\_station\_service\_certificate.pdf

[Open the file](inputs/total_station_service_certificate.pdf) · PDF, 3 KB

```
Selah Gap Instrument Service
Yakima, Washington
Service and test certificate SG-26-0117
Owner
Cowiche Bench Irrigation District
Instrument
Total station, 5 second class, manual pointing. Serial 1734862
Received / tested
19 January 2026 / 22 January 2026
Work done
Cleaned, tribach adjusted, compensator and collimation checked, laser plummet
centered
Conditions
Indoor collimators and outdoor baseline, 34 to 41 deg F, overcast, light wind
Test results
Test
Method
Result
Maker figure
Horizontal direction, standard deviation
ISO 17123-3, full test
3.9"
5"
Zenith angle, standard deviation
ISO 17123-3, full test
4.6"
5"
Distance to prism, standard deviation,
standard mode
ISO 17123-4, full test
1.2 mm
1.5 mm + 2
ppm
Distance zero offset with -30 mm round
prism
Baseline
+0.1 mm, not
significant
-
Distance scale
Frequency check
+0.8 ppm
-
Horizontal collimation after adjustment
Collimator
1"
-
Vertical index after adjustment
Collimator
2"
-
The instrument meets the maker's figures. Prism used for all distance tests: our reference round prism,
constant measured as -30.0 mm in this instrument's convention. Lent back to the shop 2 to 6 February for
the HP-1 rod trials with the owner's agreement.
Pedro Webb, calibration technician
22 January 2026
Next service due January 2027
```
