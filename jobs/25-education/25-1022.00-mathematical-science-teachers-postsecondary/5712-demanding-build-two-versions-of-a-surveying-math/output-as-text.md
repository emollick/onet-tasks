# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HW7\_Fall2026\_Handout.docx

[Open the file](output/HW7_Fall2026_Handout.docx) · Word document, 137 KB

A surveyor’s lot description is a closed traverse written out as a paragraph. You already know the computing. This sheet shows what is different from the textbook, works one real lot in Pālolo, and shows how to find a distance that was typed wrong.

#### 1. What changes from the textbook

| **Textbook**                                          | **Lot description**                                                              | **What you do**                                                                                                                                                |
|-------------------------------------------------------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Azimuths run clockwise from north.                    | Azimuths run clockwise from **True South**, the custom in Hawaiʻi.               | Turn each one by 180°: add 180°, or subtract it if the azimuth is 180° or more. Then use the formula sheet as printed.                                         |
| Station 1 has an N and an E.                          | The start is so many feet South and East of a triangulation station.             | South is a **negative** N. East is a positive E.                                                                                                               |
| Measured distances: find the misclosure, then adjust. | The surveyor has already adjusted it.                                            | Nothing to balance or adjust. Add the columns to check: each sum should be within about 0.02 ft of zero.                                                       |
| Every side is straight.                               | A side may be a curve. The text gives the azimuth and distance of its **chord**. | Use the chord as the course. Then correct the area for the strip between chord and arc: take it away if the arc bows into the lot, add it if the arc bows out. |

Differences between the textbook and a lot description

**Do not skip the 180° turn.** If you do, every latitude and departure has the wrong sign. The lot still closes and the area still comes out right, but every corner is in the wrong place. Your plot will show it: the lot is upside down.

#### 2. Worked example: Lot 9

> “Beginning at a ¾-inch pipe on the southerly side of Kaʻau Place, common to this lot and Lot 8, the coordinates of said point of beginning referred to Government Survey Triangulation Station “KAIMUKĪ” being 1,292.19 feet South and 3,989.86 feet East, and running by azimuths measured clockwise from True South:— (1) 344° 16' 42", 90.71 feet, along Lot 8; (2) 39° 49' 03", 36.64 feet, along Hālona Tract; (3) 102° 37' 45", 42.67 feet, along Hālona Tract; (4) 168° 35' 14", 88.39 feet, along Lot 10; (5) 251° 25' 44", 61.20 feet, along the southerly side of Kaʻau Place to the point of beginning and containing an area of 6,452 square feet.”

(picture: Two drawings side by side. Left drawing: how one line gets two azimuths. A vertical line has True North at the top and True South at the bottom. Course 1 of Lot 9 is an arrow from the center pointing down and slightly right, a little east of due south. A solid arc starts at north and turns clockwise through east to the arrow; it is labeled from north, 164 degrees 16 minutes 42 seconds. A dashed arc starts at south and turns clockwise through west, north and east, almost all the way around, to the same arrow; it is labeled from south, 344 degrees 16 minutes 42 seconds. The two differ by exactly 180 degrees. Right drawing: a sketch of Lot 9 with north at the top. The lot has five corners, numbered clockwise, with arrows showing the direction of the courses. Corner 1 is at the top right, on Kaʻau Place. Course 1 runs down and slightly right, along Lot 8, to corner 2. Course 2 runs down and left to corner 3, the lowest corner. Course 3 runs left and slightly up to corner 4. Hālona Tract is outside courses 2 and 3. Course 4 runs up and slightly left, along Lot 10, to corner 5 at the top left. Course 5 runs right and slightly up, along Kaʻau Place, back to corner 1.)

Left: Course 1 measured both ways. Right: Lot 9, with corners numbered in the order of the description.

**Step 1. Turn the azimuths.** Course 1: 344° 16' 42" − 180° = 164° 16' 42". Course 2 is under 180°, so add: 39° 49' 03" + 180° = 219° 49' 03".

**Step 2. Latitude and departure.** Course 1: 90.71 × cos 164° 16' 42" = −87.32 and 90.71 × sin 164° 16' 42" = +24.58.

| **Course** | **From south** | **From north** | **Distance (ft)** | **Latitude (ft)** | **Departure (ft)** |
|------------|----------------|----------------|-------------------|-------------------|--------------------|
| 1          | 344° 16' 42"   | 164° 16' 42"   | 90.71             | −87.32            | 24.58              |
| 2          | 39° 49' 03"    | 219° 49' 03"   | 36.64             | −28.14            | −23.46             |
| 3          | 102° 37' 45"   | 282° 37' 45"   | 42.67             | 9.33              | −41.64             |
| 4          | 168° 35' 14"   | 348° 35' 14"   | 88.39             | 86.64             | −17.49             |
| 5          | 251° 25' 44"   | 71° 25' 44"    | 61.20             | 19.49             | 58.01              |
| Sum        |                |                | 319.61            | 0.00              | 0.00               |

Courses of Lot 9

**Step 3. Coordinates.** Corner 1 is N −1,292.19, E 3,989.86. Corner 2 is N −1,292.19 − 87.32 = −1,379.51, E 3,989.86 + 24.58 = 4,014.44. Carry on around. Course 5 brings you back to corner 1.

**Step 4. Area.** Multiply each N by the next corner’s E, and the next corner’s N by this corner’s E.

| **Corner** | **N (ft)** | **E (ft)** | **This N × next E** | **Next N × this E** |
|------------|------------|------------|---------------------|---------------------|
| 1          | −1,292.19  | 3,989.86   | −5,187,419.22       | −5,504,051.77       |
| 2          | −1,379.51  | 4,014.44   | −5,505,596.82       | −5,650,926.47       |
| 3          | −1,407.65  | 3,990.98   | −5,559,288.45       | −5,580,667.15       |
| 4          | −1,398.32  | 3,949.34   | −5,497,984.49       | −5,180,270.29       |
| 5          | −1,311.68  | 3,931.85   | −5,233,419.56       | −5,080,697.25       |
| Sum        |            |            | −26,983,708.55      | −26,996,612.93      |

Area of Lot 9 by coordinates

2A = \| −26,983,708.55 − (−26,996,612.93) \| = 12,904.38, so A = 6,452 sq ft. The description says 6,452. It checks.

#### 3. Finding a distance that was typed wrong

1.  Add the latitudes and departures. The misclosure is e = √\[ (Σ lat)² + (Σ dep)² \]. For its azimuth, find t = tan⁻¹ (Σ dep / Σ lat) with the signs left off. Then the azimuth is t if the sums point north and east, 180° − t for south and east, 180° + t for south and west, 360° − t for north and west.

2.  Compare that azimuth with **every** course. Parallel means the same azimuth **or** 180° different. Allow about half a degree for rounding.

3.  **Same way** as the course: the distance was typed too long, so subtract e. **Opposite way** (180° different): it was typed too short, so add e.

4.  If two courses are parallel to the misclosure, the closure cannot tell them apart. You need one more fact: a neighbor’s sheet, a map area, or a distance already checked.

5.  Put your distance in and add again. The sums should drop to about zero.

**Example A, one parallel course.** Suppose Course 3 of Lot 9 had been typed 46.27. Then Σ lat = +0.79 and Σ dep = −3.51, so e = 3.60 ft. The sums point north and west, so the azimuth is 360° − tan⁻¹ (3.51 / 0.79) = 282.7°. Course 3 is 282° 38', the same way. No other course is close. It is too long: 46.27 − 3.60 = 42.67 ft.

**Example B, two parallel courses.** A four-sided lot misses by e = 2.70 ft at azimuth 14° 17' from north.

| **Course** | **From north** | **Typed (ft)** | **Parallel to 14° 17'?** | **If this is the wrong one**      |
|------------|----------------|----------------|--------------------------|-----------------------------------|
| 1          | 14° 20' 00"    | 142.60         | Yes, same way            | Too long: 142.60 − 2.70 = 139.90  |
| 2          | 97° 05' 00"    | 88.15          | No                       | Cannot be                         |
| 3          | 194° 20' 00"   | 124.75         | Yes, opposite way        | Too short: 124.75 + 2.70 = 127.45 |
| 4          | 267° 36' 34"   | 91.31          | No                       | Cannot be                         |

Four courses compared with the misclosure

Both repairs close the lot. If you also know that Course 1 was checked against the neighbor’s sheet and is right, then Course 3 is the mistake, and it should be 127.45 ft.

## HW7\_Fall2026\_Handout.pdf

[Open the file](output/HW7_Fall2026_Handout.pdf) · PDF, 155 KB

```
--- page 1 of 2 ---
MATH 142  ·  Homework 7 handout  ·  Sections T1 and S1  ·  Fall 2026
Reading a Lot Description and Working It
A surveyor’s lot description is a closed traverse written out as a paragraph. You already know the computing. This 
sheet shows what is different from the textbook, works one real lot in Pālolo, and shows how to find a distance 
that was typed wrong.
1. What changes from the textbook
Textbook
Lot description
What you do
Azimuths run clockwise from 
north.
Azimuths run clockwise from 
True South, the custom in 
Hawaiʻi.
Turn each one by 180°: add 180°, or 
subtract it if the azimuth is 180° or more. 
Then use the formula sheet as printed.
Station 1 has an N and an E.
The start is so many feet South 
and East of a triangulation 
station.
South is a negative N. East is a positive E.
Measured distances: find the 
misclosure, then adjust.
The surveyor has already 
adjusted it.
Nothing to balance or adjust. Add the 
columns to check: each sum should be 
within about 0.02 ft of zero.
Every side is straight.
A side may be a curve. The text 
gives the azimuth and distance 
of its chord.
Use the chord as the course. Then correct 
the area for the strip between chord and 
arc: take it away if the arc bows into the 
lot, add it if the arc bows out.
Do not skip the 180° turn. If you do, every latitude and departure has the wrong sign. The lot still closes and the 
area still comes out right, but every corner is in the wrong place. Your plot will show it: the lot is upside down.
2. Worked example: Lot 9
“Beginning at a ¾-inch pipe on the southerly side of Kaʻau Place, common to this lot and Lot 8, the coordinates 
of said point of beginning referred to Government Survey Triangulation Station “KAIMUKĪ” being 1,292.19 feet 
South and 3,989.86 feet East, and running by azimuths measured clockwise from True South:— (1) 
344° 16' 42", 90.71 feet, along Lot 8; (2) 39° 49' 03", 36.64 feet, along Hālona Tract; (3) 102° 37' 45", 42.67 
feet, along Hālona Tract; (4) 168° 35' 14", 88.39 feet, along Lot 10; (5) 251° 25' 44", 61.20 feet, along the 
southerly side of Kaʻau Place to the point of beginning and containing an area of 6,452 square feet.”
Left: Course 1 measured both ways. Right: Lot 9, with corners numbered in the order of the description.
Step 1. Turn the azimuths. Course 1: 344° 16' 42" − 180° = 164° 16' 42". Course 2 is under 180°, so add: 
39° 49' 03" + 180° = 219° 49' 03".
Page 1 of 2

--- page 2 of 2 ---
MATH 142  ·  Homework 7 handout  ·  Sections T1 and S1  ·  Fall 2026
Step 2. Latitude and departure. Course 1: 90.71 × cos 164° 16' 42" = −87.32 and 90.71 × sin 164° 16' 42" = +24.58.
Course
From south
From north
Distance (ft)
Latitude (ft)
Departure (ft)
1
344° 16' 42"
164° 16' 42"
90.71
−87.32
24.58
2
39° 49' 03"
219° 49' 03"
36.64
−28.14
−23.46
3
102° 37' 45"
282° 37' 45"
42.67
9.33
−41.64
4
168° 35' 14"
348° 35' 14"
88.39
86.64
−17.49
5
251° 25' 44"
71° 25' 44"
61.20
19.49
58.01
Sum
319.61
0.00
0.00
Step 3. Coordinates. Corner 1 is N −1,292.19, E 3,989.86. Corner 2 is N −1,292.19 − 87.32 = −1,379.51, E 3,989.86 
+ 24.58 = 4,014.44. Carry on around. Course 5 brings you back to corner 1.
Step 4. Area. Multiply each N by the next corner’s E, and the next corner’s N by this corner’s E.
Corner
N (ft)
E (ft)
This N × next E
Next N × this E
1
−1,292.19
3,989.86
−5,187,419.22
−5,504,051.77
2
−1,379.51
4,014.44
−5,505,596.82
−5,650,926.47
3
−1,407.65
3,990.98
−5,559,288.45
−5,580,667.15
4
−1,398.32
3,949.34
−5,497,984.49
−5,180,270.29
5
−1,311.68
3,931.85
−5,233,419.56
−5,080,697.25
Sum
−26,983,708.55
−26,996,612.93
2A = | −26,983,708.55 − (−26,996,612.93) | = 12,904.38, so A = 6,452 sq ft. The description says 6,452. It checks.
3. Finding a distance that was typed wrong
1.
Add the latitudes and departures. The misclosure is e = √[ (Σ lat)² + (Σ dep)² ]. For its azimuth, find t = tan⁻¹ (Σ 
dep / Σ lat) with the signs left off. Then the azimuth is t if the sums point north and east, 180° − t for south and 
east, 180° + t for south and west, 360° − t for north and west.
2.
Compare that azimuth with every course. Parallel means the same azimuth or 180° different. Allow about half 
a degree for rounding.
3.
Same way as the course: the distance was typed too long, so subtract e. Opposite way (180° different): it was 
typed too short, so add e.
4.
If two courses are parallel to the misclosure, the closure cannot tell them apart. You need one more fact: a 
neighbor’s sheet, a map area, or a distance already checked.
5.
Put your distance in and add again. The sums should drop to about zero.
Example A, one parallel course. Suppose Course 3 of Lot 9 had been typed 46.27. Then Σ lat = +0.79 and Σ dep = 
−3.51, so e = 3.60 ft. The sums point north and west, so the azimuth is 360° − tan⁻¹ (3.51 / 0.79) = 282.7°. Course 3 
is 282° 38', the same way. No other course is close. It is too long: 46.27 − 3.60 = 42.67 ft.
Example B, two parallel courses. A four-sided lot misses by e = 2.70 ft at azimuth 14° 17' from north.
Course
From north
Typed (ft)
Parallel to 14° 17'?
If this is the wrong one
1
14° 20' 00"
142.60
Yes, same way
Too long: 142.60 − 2.70 = 139.90
2
97° 05' 00"
88.15
No
Cannot be
3
194° 20' 00"
124.75
Yes, opposite way
Too short: 124.75 + 2.70 = 127.45
4
267° 36' 34"
91.31
No
Cannot be
Both repairs close the lot. If you also know that Course 1 was checked against the neighbor’s sheet and is right, 
then Course 3 is the mistake, and it should be 127.45 ft.
Page 2 of 2
```

## HW7\_Fall2026\_KEY\_Instructors\_Only.docx

[Open the file](output/HW7_Fall2026_KEY_Instructors_Only.docx) · Word document, 363 KB

Both versions are here: Section T1 (Tuesday) first, Section S1 (Saturday) second. Each half is complete, so you only need your own. Read the first two pages before you start, whichever section you have.

#### Before you mark

**The sections do not share sets.** Tuesday’s is due at the start of class November 10 and Saturday’s at the start of class November 7. Please do not hand back Saturday’s papers or post its answers before November 10.

##### What the set is about

**Problem 1** is the closed traverse the class ran on Field Day 1. Students balance the angles, carry azimuths around, turn each line into a latitude (how far north or south) and a departure (how far east or west), see how far the figure misses closing, spread that miss over the lines by the compass rule, and get coordinates.

**Problem 2** is a surveyor’s description of a real lot. The computing is the same, with three differences. Hawaiʻi descriptions measure azimuths from **True South**, so each one has to be turned by 180° before the formula sheet works. The starting point is given as feet **South** and East of a triangulation station, so N is negative. And one side is a curve.

**Problem 3** gives five courses with one distance typed wrong. A wrong distance pushes the end of the figure along the direction of that one course, so the line of misclosure is parallel to the course with the mistake, and is as long as the mistake.

##### How close is close enough

| **Quantity**                                      | **Give full credit within**                               |
|---------------------------------------------------|-----------------------------------------------------------|
| Angles and azimuths                               | 1"                                                        |
| Latitudes, departures                             | 0.01 ft                                                   |
| Sums of latitudes and departures in 1c            | 0.003 ft                                                  |
| Coordinates                                       | 0.02 ft                                                   |
| Precision                                         | Any N that follows from the student’s own e and perimeter |
| Area of the lot                                   | 3 sq ft                                                   |
| Length and azimuth of the misclosure in Problem 3 | 0.02 ft and 0.3°                                          |
| Plotted corners                                   | 1 ft on the ground, which is 1/20 inch on the paper       |

Tolerances

The coordinates and the last digits here come from unrounded values. A student who adds up the rounded table may be 0.01 or 0.02 ft different and is not wrong.

##### Mistakes that carry forward

Take points off once, at the step where the mistake happens. After that, follow the student’s own numbers. If the later method is right, the later parts get full credit even though no number matches this key. For a right answer with no working, give half the points for that part.

##### Why last year’s find-the-mistake problem went badly

In last year’s Problem 6 the misclosure was parallel to **two** courses, Course 1 and Course 3, which ran in exactly opposite directions. Shortening Course 1 or lengthening Course 3 closed the figure equally well, and the problem gave no way to choose. The key accepted only Course 3. This year both versions state that Course 1 is right as typed, so each has exactly one answer. The handout teaches the two-course case in Example B.

##### Where the 493 square feet comes from

This is for you only. Students do not reach it until Meeting 12 and are given the number. It is the same for both lots because both curves have radius R = 45.00 ft and chord 60.80 ft.

> Central angle θ = 2 sin⁻¹ ( 30.40 / 45.00 ) = 84.995° = 1.4834 radians.
>
> Strip = sector − triangle = ½R²θ − ½R² sin θ = 1,502.0 − 1,008.6 = 493.3, or 493 sq ft.
>
> Distance from the middle of the chord to the arc = R − √( R² − 30.40² ) = 45.00 − 33.18 = 11.8 ft.

##### Answers at a glance

| **Part**                           | **Section T1 (Tuesday)**                                                                   | **Section S1 (Saturday)**                                                                  |
|------------------------------------|--------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| 1a. Angular misclosure; correction | +15"; −3" each                                                                             | −20"; +4" each                                                                             |
| 1b. Azimuths 2–3, 3–4, 4–5, 5–1    | 48° 15' 57"; 330° 10' 49"; 265° 26' 01"; 189° 22' 43"                                      | 359° 14' 59"; 289° 58' 18"; 216° 40' 17"; 147° 33' 16"                                     |
| 1c. Sums                           | lat +0.036; dep +0.066                                                                     | lat +0.037; dep +0.034                                                                     |
| 1d. Misclosure; precision          | 0.075 ft; 1 : 10,400; meets both                                                           | 0.050 ft; 1 : 14,500; meets both                                                           |
| 1f. Coordinates (N, E)             | 2: 4,937.68, 5,159.68; 3: 5,030.86, 5,264.13; 4: 5,163.47, 5,188.10; 5: 5,150.43, 5,024.86 | 2: 5,067.63, 5,135.24; 3: 5,200.24, 5,133.50; 4: 5,250.37, 4,995.53; 5: 5,138.31, 4,912.09 |
| 2a. Corner 3 (N, E)                | −1,081.19, 4,081.34                                                                        | −1,134.66, 4,258.48                                                                        |
| 2b. Area                           | 11,397 sq ft                                                                               | 9,875 sq ft                                                                                |
| 3\. Wrong distance                 | Course 4: 93.95 should be 99.35 ft                                                         | Course 2: 44.97 should be 49.47 ft                                                         |

Answers for both sections

#### Section T1 (Tuesday)

##### Problem 1. Field Day 1 traverse (56 points)

**1a. Balance the angles (7 points)**

The five angles should add to (5 − 2) × 180° = 540° 00' 00". They add to 540° 00' 15". Misclosure = +15". Correction = −15" ÷ 5 = −3" to each angle.

| **Station** | **Mean angle** | **Correction** | **Balanced angle** |
|-------------|----------------|----------------|--------------------|
| 1           | 101° 56' 10"   | −3"            | 101° 56' 07"       |
| 2           | 116° 57' 10"   | −3"            | 116° 57' 07"       |
| 3           | 101° 54' 55"   | −3"            | 101° 54' 52"       |
| 4           | 115° 15' 15"   | −3"            | 115° 15' 12"       |
| 5           | 103° 56' 45"   | −3"            | 103° 56' 42"       |
| Sum         | 540° 00' 15"   | −15"           | 540° 00' 00"       |

Balanced angles

| **Step**                                                       | **Points** |
|----------------------------------------------------------------|------------|
| Adds the five angles                                           | 2          |
| Compares with 540° and gets the misclosure with the right sign | 2          |
| Divides by 5 and applies it with the opposite sign             | 2          |
| Balanced angles add to exactly 540°                            | 1          |

Points for each step

**1b. Azimuths (9 points)**

Back azimuth of the last line (add or subtract 180°), plus the balanced angle at the station. Subtract 360° if the result is over 360°.

| **Line**  | **Working**                                                               | **Azimuth**  |
|-----------|---------------------------------------------------------------------------|--------------|
| 1–2       | Given                                                                     | 111° 18' 50" |
| 2–3       | 111° 18' 50" + 180° = 291° 18' 50"; + 116° 57' 07" = 408° 15' 57"; − 360° | 48° 15' 57"  |
| 3–4       | 48° 15' 57" + 180° = 228° 15' 57"; + 101° 54' 52"                         | 330° 10' 49" |
| 4–5       | 330° 10' 49" − 180° = 150° 10' 49"; + 115° 15' 12"                        | 265° 26' 01" |
| 5–1       | 265° 26' 01" − 180° = 85° 26' 01"; + 103° 56' 42"                         | 189° 22' 43" |
| Check 1–2 | 189° 22' 43" − 180° = 9° 22' 43"; + 101° 56' 07"                          | 111° 18' 50" |

Azimuth working

| **Step**                                                                                                | **Points** |
|---------------------------------------------------------------------------------------------------------|------------|
| Azimuths of 2–3, 3–4, 4–5 and 5–1, 2 points each (1 for the back azimuth, 1 for adding the right angle) | 8          |
| Checks back to 111° 18' 50"                                                                             | 1          |

Points for each step

**What you may see**

- Angle subtracted instead of added. Line 2–3 then comes out 174° 21' 43". Take off 4 in all, then follow the student’s numbers.

- Angle of the wrong station used. The check back into line 1–2 will usually still work, because the same five angles are used. Compare line by line.

**1c. Latitudes and departures (13 points)**

Latitude = distance × cos (azimuth). Departure = distance × sin (azimuth). Three decimals are shown so you can see the rounding. Students write two.

| **Line** | **Latitude working**                 | **Latitude (ft)** | **Departure working**                | **Departure (ft)** |
|----------|--------------------------------------|-------------------|--------------------------------------|--------------------|
| 1–2      | 171.42 × cos 111° 18' 50" = −62.307  | −62.31            | 171.42 × sin 111° 18' 50" = 159.695  | 159.70             |
| 2–3      | 139.98 × cos 48° 15' 57" = 93.181    | 93.18             | 139.98 × sin 48° 15' 57" = 104.459   | 104.46             |
| 3–4      | 152.86 × cos 330° 10' 49" = 132.620  | 132.62            | 152.86 × sin 330° 10' 49" = −76.013  | −76.01             |
| 4–5      | 163.75 × cos 265° 26' 01" = −13.037  | −13.04            | 163.75 × sin 265° 26' 01" = −163.230 | −163.23            |
| 5–1      | 152.46 × cos 189° 22' 43" = −150.422 | −150.42           | 152.46 × sin 189° 22' 43" = −24.845  | −24.84             |
| Sum      | Unrounded                            | +0.036            | Unrounded                            | +0.066             |

Latitudes and departures

| **Step**                                                           | **Points** |
|--------------------------------------------------------------------|------------|
| Ten values, 1 point each                                           | 10         |
| Signs right throughout (north and east plus, south and west minus) | 1          |
| Two sums from unrounded values                                     | 2          |

Points for each step

**What you may see**

- Latitude and departure swapped (sine used for latitude). Take off 4 once.

- Sums taken from the rounded table: +0.03 and +0.08. Take off 1 here. See 1d for what it does to the precision.

- Wild values: the calculator is in radians, or minutes and seconds were typed as decimals. Take off 4 once and write a note.

**1d. Misclosure, precision and standard (9 points)**

e = √\[ (0.0356)² + (0.0664)² \] = 0.0754 ft. Perimeter = 171.42 + 139.98 + 152.86 + 163.75 + 152.46 = 780.47 ft.

Precision = 1 : (780.47 / 0.0754) = 1 : 10,400.

Angles: the limit is 30" × √5 = 67". The misclosure is 15". **Meets.** Precision: 1 : 10,400 is better than 1 : 10,000. **Meets.** So the traverse may be adjusted.

| **Step**                                                             | **Points** |
|----------------------------------------------------------------------|------------|
| Misclosure e                                                         | 3          |
| Perimeter                                                            | 1          |
| Precision as 1 : N                                                   | 2          |
| Angle standard: 67" computed and compared                            | 1          |
| Precision standard: compared with 1 : 10,000, with a clear yes or no | 2          |

Points for each step

**What you may see**

- **This one is close, and rounding decides it.** A student who adds the rounded table gets e = √(0.03² + 0.08²) = 0.085 ft and 1 : 9,100, and says it **fails**. The set warns them to add unrounded values. They already lost 1 point in 1c. Give full credit here if “fails” agrees with their own number.

- Three-decimal working gives about 1 : 10,400. Full credit.

- A student who says “fails” and adjusts anyway, to finish the set, is doing what we asked. No penalty in 1e.

**1e. Compass rule (10 points)**

Correction in latitude = −0.0356 × distance / 780.47. Correction in departure = −0.0664 × distance / 780.47. For line 1–2: −0.0356 × 171.42 / 780.47 = −0.008 and −0.0664 × 171.42 / 780.47 = −0.015.

| **Line** | **Correction in latitude** | **Correction in departure** | **Adjusted latitude (ft)** | **Adjusted departure (ft)** |
|----------|----------------------------|-----------------------------|----------------------------|-----------------------------|
| 1–2      | −0.008                     | −0.015                      | −62.307 − 0.008 = −62.32   | 159.695 − 0.015 = 159.68    |
| 2–3      | −0.006                     | −0.012                      | 93.181 − 0.006 = 93.17     | 104.459 − 0.012 = 104.45    |
| 3–4      | −0.007                     | −0.013                      | 132.620 − 0.007 = 132.61   | −76.013 − 0.013 = −76.03    |
| 4–5      | −0.007                     | −0.014                      | −13.037 − 0.007 = −13.04   | −163.230 − 0.014 = −163.24  |
| 5–1      | −0.007                     | −0.013                      | −150.422 − 0.007 = −150.43 | −24.845 − 0.013 = −24.86    |
| Sum      | −0.036                     | −0.066                      | 0.00                       | 0.00                        |

Compass rule

If you add the rounded column the latitudes come to −0.01. That is rounding, not a mistake.

| **Step**                                                      | **Points** |
|---------------------------------------------------------------|------------|
| Corrections have the opposite sign to the sums                | 2          |
| Ten corrections in proportion to distance (half a point each) | 5          |
| Adjusted values                                               | 2          |
| Adjusted columns add to zero, within 0.02 ft                  | 1          |

Points for each step

**What you may see**

- Corrections with the wrong sign. The adjusted columns then add to +0.07 and +0.13 instead of zero. Take off 2.

- Each correction the same size (the sum divided by 5). Take off 4: the rule goes by distance.

- Corrections rounded to 0.01 ft. Take nothing off if the columns add to within 0.03 ft of zero.

**1f. Adjusted coordinates (8 points)**

| **Station** | **N working**     | **N (ft)** | **E working**     | **E (ft)** |
|-------------|-------------------|------------|-------------------|------------|
| 1           | Given             | 5,000.00   | Given             | 5,000.00   |
| 2           | 5,000.00 − 62.32  | 4,937.68   | 5,000.00 + 159.68 | 5,159.68   |
| 3           | 4,937.68 + 93.17  | 5,030.86   | 5,159.68 + 104.45 | 5,264.13   |
| 4           | 5,030.86 + 132.61 | 5,163.47   | 5,264.13 − 76.03  | 5,188.10   |
| 5           | 5,163.47 − 13.04  | 5,150.43   | 5,188.10 − 163.24 | 5,024.86   |
| Check 1     | 5,150.43 − 150.43 | 5,000.00   | 5,024.86 − 24.86  | 5,000.00   |

Adjusted coordinates

Some rows may look 0.01 ft off if you add them by hand. The coordinates were carried unrounded.

| **Step**                                                                                                   | **Points** |
|------------------------------------------------------------------------------------------------------------|------------|
| Stations 2, 3, 4 and 5: 1 point for each N and 1 for each E, less 1 if the check into station 1 is missing | 8          |

Points for each step

##### Problem 2. Lot 4 (30 points)

**2a. From the description (8 points)**

Corner 1: 1,184.14 feet South is N = **−1,184.14**. 4,121.32 feet East is E = **4,121.32**.

Course 2: 176° 49' 20" + 180° = **356° 49' 20"**. Latitude = 46.36 × cos 356° 49' 20" = **46.29**. Departure = 46.36 × sin 356° 49' 20" = **−2.57**.

Corner 3: N = −1,127.48 + 46.29 = **−1,081.19**. E = 4,083.91 − 2.57 = **4,081.34**.

Course 7: use the chord. Azimuth from south **82° 56' 00"**; 82° 56' 00" + 180° = **262° 56' 00"** from north; distance **60.80 ft**.

The complete tables:

| **Course** | **Azimuth from south** | **Azimuth from north** | **Distance (ft)** | **Latitude (ft)** | **Departure (ft)** |
|------------|------------------------|------------------------|-------------------|-------------------|--------------------|
| 1          | 146° 33' 54"           | 326° 33' 54"           | 67.90             | 56.66             | −37.41             |
| 2          | 176° 49' 20"           | 356° 49' 20"           | 46.36             | 46.29             | −2.57              |
| 3          | 236° 22' 40"           | 56° 22' 40"            | 49.29             | 27.29             | 41.04              |
| 4          | 283° 57' 34"           | 103° 57' 34"           | 61.56             | −14.85            | 59.74              |
| 5          | 334° 23' 59"           | 154° 23' 59"           | 54.71             | −49.34            | 23.64              |
| 6          | 22° 21' 57"            | 202° 21' 57"           | 63.33             | −58.57            | −24.10             |
| 7          | 82° 56' 00"            | 262° 56' 00"           | 60.80             | −7.48             | −60.34             |
| Sum        |                        |                        | 403.95            | 0.00              | 0.00               |

Completed courses of Lot 4

| **Corner** | **N (ft)** | **E (ft)** |
|------------|------------|------------|
| 1          | −1,184.14  | 4,121.32   |
| 2          | −1,127.48  | 4,083.91   |
| 3          | −1,081.19  | 4,081.34   |
| 4          | −1,053.90  | 4,122.38   |
| 5          | −1,068.75  | 4,182.12   |
| 6          | −1,118.09  | 4,205.76   |
| 7          | −1,176.66  | 4,181.66   |

Completed corners of Lot 4

| **Step**                                             | **Points** |
|------------------------------------------------------|------------|
| Corner 1: N with its minus sign 1, E 1               | 2          |
| Course 2: azimuth from north                         | 1          |
| Course 2: latitude 1, departure 1                    | 2          |
| Corner 3: N and E together                           | 1          |
| Course 7: both chord azimuths 1, distance 60.80 ft 1 | 2          |

Points for each step

**What you may see**

- The 180° turn skipped in course 2. Latitude and departure come out −46.29 and 2.57, and corner 3 comes out N −1,173.77, E 4,086.48. Take off the azimuth point only, then follow. Their plot will have a corner plainly out of place.

- N of corner 1 entered as +1,184.14. Take off 1 here, then follow.

- Radius 45.00 ft used as the distance for course 7. Take off 1.

The surveyor will bring his own coordinate printout for Lot 4 on November 10. Corner 1 is his point of beginning. If his list is in feet South and East, South is our N without the minus sign.

**2b. Area (14 points)**


… (the rest is in the original file)

## HW7\_Fall2026\_KEY\_Instructors\_Only.pdf

[Open the file](output/HW7_Fall2026_KEY_Instructors_Only.pdf) · PDF, 858 KB

```
--- page 1 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
Homework 7 Key: Closed Traverse, Area and Plot
Both versions are here: Section T1 (Tuesday) first, Section S1 (Saturday) second. Each half is complete, so you only 
need your own. Read the first two pages before you start, whichever section you have.
Before you mark
The sections do not share sets. Tuesday’s is due at the start of class November 10 and Saturday’s at the start of 
class November 7. Please do not hand back Saturday’s papers or post its answers before November 10.
What the set is about
Problem 1 is the closed traverse the class ran on Field Day 1. Students balance the angles, carry azimuths around, 
turn each line into a latitude (how far north or south) and a departure (how far east or west), see how far the 
figure misses closing, spread that miss over the lines by the compass rule, and get coordinates.
Problem 2 is a surveyor’s description of a real lot. The computing is the same, with three differences. Hawaiʻi 
descriptions measure azimuths from True South, so each one has to be turned by 180° before the formula sheet 
works. The starting point is given as feet South and East of a triangulation station, so N is negative. And one side is 
a curve.
Problem 3 gives five courses with one distance typed wrong. A wrong distance pushes the end of the figure along 
the direction of that one course, so the line of misclosure is parallel to the course with the mistake, and is as long 
as the mistake.
How close is close enough
Quantity
Give full credit within
Angles and azimuths
1"
Latitudes, departures
0.01 ft
Sums of latitudes and departures in 1c
0.003 ft
Coordinates
0.02 ft
Precision
Any N that follows from the student’s own e and 
perimeter
Area of the lot
3 sq ft
Length and azimuth of the misclosure in Problem 3
0.02 ft and 0.3°
Plotted corners
1 ft on the ground, which is 1/20 inch on the paper
The coordinates and the last digits here come from unrounded values. A student who adds up the rounded table 
may be 0.01 or 0.02 ft different and is not wrong.
Mistakes that carry forward
Take points off once, at the step where the mistake happens. After that, follow the student’s own numbers. If the 
later method is right, the later parts get full credit even though no number matches this key. For a right answer 
with no working, give half the points for that part.
Why last year’s find-the-mistake problem went badly
In last year’s Problem 6 the misclosure was parallel to two courses, Course 1 and Course 3, which ran in exactly 
opposite directions. Shortening Course 1 or lengthening Course 3 closed the figure equally well, and the problem 
gave no way to choose. The key accepted only Course 3. This year both versions state that Course 1 is right as 
typed, so each has exactly one answer. The handout teaches the two-course case in Example B.
Page 1 of 18

--- page 2 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
Where the 493 square feet comes from
This is for you only. Students do not reach it until Meeting 12 and are given the number. It is the same for both 
lots because both curves have radius R = 45.00 ft and chord 60.80 ft.
Central angle θ = 2 sin⁻¹ ( 30.40 / 45.00 ) = 84.995° = 1.4834 radians.
Strip = sector − triangle = ½R²θ − ½R² sin θ = 1,502.0 − 1,008.6 = 493.3, or 493 sq ft.
Distance from the middle of the chord to the arc = R − √( R² − 30.40² ) = 45.00 − 33.18 = 11.8 ft.
Answers at a glance
Part
Section T1 (Tuesday)
Section S1 (Saturday)
1a. Angular misclosure; 
correction
+15"; −3" each
−20"; +4" each
1b. Azimuths 2–3, 3–4, 
4–5, 5–1
48° 15' 57"; 330° 10' 49"; 265° 26' 01"; 
189° 22' 43"
359° 14' 59"; 289° 58' 18"; 216° 40' 17"; 
147° 33' 16"
1c. Sums
lat +0.036; dep +0.066
lat +0.037; dep +0.034
1d. Misclosure; precision
0.075 ft; 1 : 10,400; meets both
0.050 ft; 1 : 14,500; meets both
1f. Coordinates (N, E)
2: 4,937.68, 5,159.68; 3: 5,030.86, 
5,264.13; 4: 5,163.47, 5,188.10; 5: 
5,150.43, 5,024.86
2: 5,067.63, 5,135.24; 3: 5,200.24, 
5,133.50; 4: 5,250.37, 4,995.53; 5: 
5,138.31, 4,912.09
2a. Corner 3 (N, E)
−1,081.19, 4,081.34
−1,134.66, 4,258.48
2b. Area
11,397 sq ft
9,875 sq ft
3. Wrong distance
Course 4: 93.95 should be 99.35 ft
Course 2: 44.97 should be 49.47 ft
Page 2 of 18

--- page 3 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
Section T1 (Tuesday)
Problem 1. Field Day 1 traverse (56 points)
1a. Balance the angles (7 points)
The five angles should add to (5 − 2) × 180° = 540° 00' 00". They add to 540° 00' 15". Misclosure = +15". Correction 
= −15" ÷ 5 = −3" to each angle.
Station
Mean angle
Correction
Balanced angle
1
101° 56' 10"
−3"
101° 56' 07"
2
116° 57' 10"
−3"
116° 57' 07"
3
101° 54' 55"
−3"
101° 54' 52"
4
115° 15' 15"
−3"
115° 15' 12"
5
103° 56' 45"
−3"
103° 56' 42"
Sum
540° 00' 15"
−15"
540° 00' 00"
Step
Points
Adds the five angles
2
Compares with 540° and gets the misclosure with the right sign
2
Divides by 5 and applies it with the opposite sign
2
Balanced angles add to exactly 540°
1
1b. Azimuths (9 points)
Back azimuth of the last line (add or subtract 180°), plus the balanced angle at the station. Subtract 360° if the 
result is over 360°.
Line
Working
Azimuth
1–2
Given
111° 18' 50"
2–3
111° 18' 50" + 180° = 291° 18' 50";  + 116° 57' 07" = 408° 15' 57";  − 360°
48° 15' 57"
3–4
48° 15' 57" + 180° = 228° 15' 57";  + 101° 54' 52"
330° 10' 49"
4–5
330° 10' 49" − 180° = 150° 10' 49";  + 115° 15' 12"
265° 26' 01"
5–1
265° 26' 01" − 180° = 85° 26' 01";  + 103° 56' 42"
189° 22' 43"
Check 1–2
189° 22' 43" − 180° = 9° 22' 43";  + 101° 56' 07"
111° 18' 50"
Step
Points
Azimuths of 2–3, 3–4, 4–5 and 5–1, 2 points each (1 for the back azimuth, 1 for adding the right 
angle)
8
Checks back to 111° 18' 50"
1
What you may see

Angle subtracted instead of added. Line 2–3 then comes out 174° 21' 43". Take off 4 in all, then follow the 
student’s numbers.

Angle of the wrong station used. The check back into line 1–2 will usually still work, because the same five 
angles are used. Compare line by line.
Page 3 of 18

--- page 4 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
1c. Latitudes and departures (13 points)
Latitude = distance × cos (azimuth). Departure = distance × sin (azimuth). Three decimals are shown so you can 
see the rounding. Students write two.
Line
Latitude working
Latitude 
(ft)
Departure working
Departure 
(ft)
1–2
171.42 × cos 111° 18' 50" = −62.307
−62.31
171.42 × sin 111° 18' 50" = 159.695
159.70
2–3
139.98 × cos 48° 15' 57" = 93.181
93.18
139.98 × sin 48° 15' 57" = 104.459
104.46
3–4
152.86 × cos 330° 10' 49" = 132.620
132.62
152.86 × sin 330° 10' 49" = −76.013
−76.01
4–5
163.75 × cos 265° 26' 01" = −13.037
−13.04
163.75 × sin 265° 26' 01" = −163.230
−163.23
5–1
152.46 × cos 189° 22' 43" = −150.422
−150.42
152.46 × sin 189° 22' 43" = −24.845
−24.84
Sum
Unrounded
+0.036
Unrounded
+0.066
Step
Points
Ten values, 1 point each
10
Signs right throughout (north and east plus, south and west minus)
1
Two sums from unrounded values
2
What you may see

Latitude and departure swapped (sine used for latitude). Take off 4 once.

Sums taken from the rounded table: +0.03 and +0.08. Take off 1 here. See 1d for what it does to the precision.

Wild values: the calculator is in radians, or minutes and seconds were typed as decimals. Take off 4 once and 
write a note.
1d. Misclosure, precision and standard (9 points)
e = √[ (0.0356)² + (0.0664)² ] = 0.0754 ft. Perimeter = 171.42 + 139.98 + 152.86 + 163.75 + 152.46 = 780.47 ft.
Precision = 1 : (780.47 / 0.0754) = 1 : 10,400.
Angles: the limit is 30" × √5 = 67". The misclosure is 15". Meets. Precision: 1 : 10,400 is better than 1 : 10,000. 
Meets. So the traverse may be adjusted.
Step
Points
Misclosure e
3
Perimeter
1
Precision as 1 : N
2
Angle standard: 67" computed and compared
1
Precision standard: compared with 1 : 10,000, with a clear yes or no
2
What you may see

This one is close, and rounding decides it. A student who adds the rounded table gets e = √(0.03² + 0.08²) = 
0.085 ft and 1 : 9,100, and says it fails. The set warns them to add unrounded values. They already lost 1 point 
in 1c. Give full credit here if “fails” agrees with their own number.

Three-decimal working gives about 1 : 10,400. Full credit.

A student who says “fails” and adjusts anyway, to finish the set, is doing what we asked. No penalty in 1e.
Page 4 of 18

--- page 5 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
1e. Compass rule (10 points)
Correction in latitude = −0.0356 × distance / 780.47. Correction in departure = −0.0664 × distance / 780.47. For 
line 1–2: −0.0356 × 171.42 / 780.47 = −0.008 and −0.0664 × 171.42 / 780.47 = −0.015.
Line
Correction in 
latitude
Correction in 
departure
Adjusted latitude (ft)
Adjusted departure (ft)
1–2
−0.008
−0.015
−62.307 − 0.008 = −62.32
159.695 − 0.015 = 159.68
2–3
−0.006
−0.012
93.181 − 0.006 = 93.17
104.459 − 0.012 = 104.45
3–4
−0.007
−0.013
132.620 − 0.007 = 132.61
−76.013 − 0.013 = −76.03
4–5
−0.007
−0.014
−13.037 − 0.007 = −13.04
−163.230 − 0.014 = −163.24
5–1
−0.007
−0.013
−150.422 − 0.007 = −150.43
−24.845 − 0.013 = −24.86
Sum
−0.036
−0.066
0.00
0.00
If you add the rounded column the latitudes come to −0.01. That is rounding, not a mistake.
Step
Points
Corrections have the opposite sign to the sums
2
Ten corrections in proportion to distance (half a point each)
5
Adjusted values
2
Adjusted columns add to zero, within 0.02 ft
1
What you may see

Corrections with the wrong sign. The adjusted columns then add to +0.07 and +0.13 instead of zero. Take off 
2.

Each correction the same size (the sum divided by 5). Take off 4: the rule goes by distance.

Corrections rounded to 0.01 ft. Take nothing off if the columns add to within 0.03 ft of zero.
1f. Adjusted coordinates (8 points)
Station
N working
N (ft)
E working
E (ft)
1
Given
5,000.00
Given
5,000.00
2
5,000.00 − 62.32
4,937.68
5,000.00 + 159.68
5,159.68
3
4,937.68 + 93.17
5,030.86
5,159.68 + 104.45
5,264.13
4
5,030.86 + 132.61
5,163.47
5,264.13 − 76.03
5,188.10
5
5,163.47 − 13.04
5,150.43
5,188.10 − 163.24
5,024.86
Check 1
5,150.43 − 150.43
5,000.00
5,024.86 − 24.86
5,000.00
Some rows may look 0.01 ft off if you add them by hand. The coordinates were carried unrounded.
Step
Points
Stations 2, 3, 4 and 5: 1 point for each N and 1 for each E, less 1 if the check into station 1 is 
missing
8
Page 5 of 18

--- page 6 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
Problem 2. Lot 4 (30 points)
2a. From the description (8 points)
Corner 1: 1,184.14 feet South is N = −1,184.14. 4,121.32 feet East is E = 4,121.32.
Course 2: 176° 49' 20" + 180° = 356° 49' 20". Latitude = 46.36 × cos 356° 49' 20" = 46.29. Departure = 46.36 × sin 
356° 49' 20" = −2.57.
Corner 3: N = −1,127.48 + 46.29 = −1,081.19. E = 4,083.91 − 2.57 = 4,081.34.
Course 7: use the chord. Azimuth from south 82° 56' 00"; 82° 56' 00" + 180° = 262° 56' 00" from north; distance 
60.80 ft.
The complete tables:
Course
Azimuth from 
south
Azimuth from 
north
Distance (ft)
Latitude (ft)
Departure (ft)
1
146° 33' 54"
326° 33' 54"
67.90
56.66
−37.41
2
176° 49' 20"
356° 49' 20"
46.36
46.29
−2.57
3
236° 22' 40"
56° 22' 40"
49.29
27.29
41.04
4
283° 57' 34"
103° 57' 34"
61.56
−14.85
59.74
5
334° 23' 59"
154° 23' 59"
54.71
−49.34
23.64
6
22° 21' 57"
202° 21' 57"
63.33
−58.57
−24.10
7
82° 56' 00"
262° 56' 00"
60.80
−7.48
−60.34
Sum
403.95
0.00
0.00
Corner
N (ft)
E (ft)
1
−1,184.14
4,121.32
2
−1,127.48
4,083.91
3
−1,081.19
4,081.34
4
−1,053.90
4,122.38
5
−1,068.75
4,182.12
6
−1,118.09
4,205.76
7
−1,176.66
4,181.66
Step
Points
Corner 1: N with its minus sign 1, E 1
2
Course 2: azimuth from north
1
Course 2: latitude 1, departure 1
2
Corner 3: N and E together
1
Course 7: both chord azimuths 1, distance 60.80 ft 1
2
What you may see

The 180° turn skipped in course 2. Latitude and departure come out −46.29 and 2.57, and corner 3 comes out 
N −1,173.77, E 4,086.48. Take off the azimuth point only, then follow. Their plot will have a corner plainly out 
of place.

N of corner 1 entered as +1,184.14. Take off 1 here, then follow.

Radius 45.00 ft used as the distance for course 7. Take off 1.
The surveyor will bring his own coordinate printout for Lot 4 on November 10. Corner 1 is his point of beginning. If 
his list is in feet South and East, South is our N without the minus sign.
Page 6 of 18

--- page 7 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
2b. Area (14 points)
Multiply each N by the E of the next corner, and the N of the next corner by each E. The corner after 7 is corner 1.
Corner
N (ft)
E (ft)
This N × next E
Next N × this E
1
−1,184.14
4,121.32
−4,835,921.19
−4,646,705.87
2
−1,127.48
4,083.91
−4,601,629.22
−4,415,482.65
3
−1,081.19
4,081.34
−4,457,076.03
−4,301,324.23
4
−1,053.90
4,122.38
−4,407,536.27
−4,405,793.62
5
−1,068.75
4,182.12
−4,494,906.00
−4,675,986.55
6
−1,118.09
4,205.76
−4,675,472.23
−4,948,749.56
7
−1,176.66
4,181.66
−4,849,392.39
−4,951,670.87
Sum
−32,321,933.33
−32,345,713.36
2A = | −32,321,933.33 − (−32,345,713.36) | = 23,780.03. Seven-sided figure: A = 11,890.0 sq ft.
Take away the strip: 11,890.0 − 493 = 11,397 sq ft. The map says 11,397. They agree.
Step
Points
First column of products (seven, 1 off for each wrong one, down to 0)
4
Second column of products (the same)
4
Two sums, and their difference with the sign ignored
2
Halves it
1
Takes away 493
2
Nearest square foot, compared with the map
1
What you may see

11,890: the strip was not taken away. 12,383: it was added. Take off 2 for either.

23,287: not halved. Take off 1.

39,249 before the strip: the last row (corner 7 to corner 1) was left out. Take off 2.

103,860 before the strip: the N of corner 1 is positive. The point is already taken in 2a. Take off 1 more if the 
student does not remark that it is nowhere near the map.

9,920 before the strip: the 180° turn was skipped in course 2, already marked in 2a. No more off.

More than 3 sq ft out with the right method: products were rounded before adding. Take off 1.
2c. Plot (8 points)
Print the next page at 100 percent (“actual size”) and lay the student’s sheet over it against a window.
Or check three diagonals with a scale: corner 1 to 4 is 130.2 ft (6.51 in), corner 2 to 6 is 122.2 ft (6.11 in), corner 3 
to 7 is 138.5 ft (6.92 in). If a student used 1 inch = 10 feet on a larger sheet, double the inches.
Step
Points
Seven corners within 1 ft (1 off for each one out, down to 0)
4
Courses 1 to 6 joined in order, and the arc bowing into the lot through the marked point
2
Corner labels, scale and north arrow (all three for 2, two for 1)
2
What you may see

Lot upside down: the N axis was numbered the wrong way (−1,120 belongs above −1,180). Take off 2.

The arc bowing out of the lot. Take off 1.
Page 7 of 18

--- page 8 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
Scale plot of Lot 4 for checking 2c. 1 inch = 20 feet when printed at 100 percent.
Page 8 of 18

--- page 9 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
Problem 3. Find the mistake, Lot 3 (14 points)
3a. Misclosure (5 points)
Course
Azimuth from north
Distance, as typed (ft)
Latitude (ft)
Departure (ft)
1
341° 25' 56"
106.40
100.86
−33.88
2
49° 50' 26"
40.22
25.94
30.74
3
96° 32' 57"
51.47
−5.87
51.13
4
161° 25' 56"
93.95
−89.06
29.92
5
251° 25' 45"
83.99
−26.75
−79.62
Sum
+5.12
−1.71
Length = √[ (5.12)² + (−1.71)² ] = 5.40 ft.
tan⁻¹ (1.71 / 5.12) = 18.47°. The latitude sum is north and the departure sum is west, so the azimuth is 360° − 
18.47° = 341.53°, about 341° 31' 53".
Step
Points
Two sums, with signs
2
Length of the misclosure
1
Azimuth, in the right quadrant
2
A student who gives the opposite azimuth, 161.53°, has drawn the line backward. Take off 1. “Same way” and 
“opposite way” will then be reversed in 3b. Accept that, but the final distance must still be one that closes the 
figure.
3b. Which course (5 points)
Course
Azimuth from north
Against the misclosure, 341.5°
1
341° 25' 56"
Yes, same way (0.1° apart)
2
49° 50' 26"
No (68° apart)
3
96° 32' 57"
No (115° apart)
4
161° 25' 56"
Yes, opposite way (179.9° apart)
5
251° 25' 45"
No (90° apart)
Courses 1 and 4 are both parallel to the misclosure. They run in exactly opposite directions. From the closure 
alone, Course 1 could be 5.40 ft too long or Course 4 could be 5.40 ft too short. The problem says Course 1 is right 
as typed. So Course 4 is wrong.
Step
Points
Compares all five courses
2
Counts the opposite direction as parallel
1
Names Course 4
1
Gives the reason: both 1 and 4 are parallel, and Course 1 is known to be right
1
Page 9 of 18

--- page 10 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
3c. The right distance (4 points)
The misclosure runs opposite to Course 4, so the typed distance is too short. 93.95 + 5.40 = 99.35 ft. The typist 
swapped two digits.
Check: 99.35 × cos 161° 25' 56" = −94.18 and 99.35 × sin 161° 25' 56" = 31.64. The sums become 0.00 and 0.01. 
The figure closes.
Step
Points
Says the typed distance is too short
1
99.35 ft
2
Puts it back in and shows the sums are within 0.02 ft of zero
1
What you may see

Course 1, 106.40 − 5.40 = 101.00 ft. This is the likely wrong answer. The closure work is right and the figure 
really does close, but it ignores the statement that Course 1 is right. Take off 2 in 3b (course and reason) and 
the 2 points for the distance in 3c. The student keeps 10 of 14. For your own assurance: with Course 4 at 
99.35 the area is 9,395 sq ft against 9,394 on the surveyor’s map. With Course 1 at 101.00 it would be 8,941.

Course 4 at 88.55 ft: subtracted instead of added. The sums then double instead of going to zero. Take off 3 in 
3c (direction and distance); keep the last point only if the student sees that it does not close.
Page 10 of 18

--- page 11 of 18 ---
MATH 142  ·  Homework 7 KEY  ·  Sections T1 and S1  ·  Instructors only: do not post or hand out
Section S1 (Saturday)
Problem 1. Field Day 1 traverse (56 points)
1a. Balance the angles (7 points)
The five angles should add to (5 − 2) × 180° = 540° 00' 00". They add to 539° 59' 40". Misclosure = −20". Correction 
= 20" ÷ 5 = +4" to each angle.
Station
Mean angle
Correction
Balanced angle
1
95° 52' 30"
+4"
95° 52' 34"
2
115° 49' 05"
+4"
115° 49' 09"
3
110° 43' 15"
+4"
110° 43' 19"
4
106° 41' 55"
+4"
106° 41' 59"
5
110° 52' 55"
+4"
110° 52' 59"
Sum
539° 59' 40"
+20"
540° 00' 00"
Step
Points
Adds the five angles
2
Compares with 540° and gets the misclosure with the right sign
2
Divides by 5 and applies it with the opposite sign
2
Balanced angles add to exactly 540°
1
1b. Azimuths (9 points)
Back azimuth of the last line (add or subtract 180°), plus the balanced angle at the station. Subtract 360° if the 
result is over 360°.
Line
Working
Azimuth
1–2
Given
63° 25' 50"
2–3
63° 25' 50" + 180° = 243° 25' 50";  + 115° 49' 09"
359° 14' 59"
3–4
359° 14' 59" − 180° = 179° 14' 59";  + 110° 43' 19"
289° 58' 18"
4–5
289° 58' 18" − 180° = 109° 58' 18";  + 106° 41' 59"
216° 40' 17"
5–1
216° 40' 17" − 180° = 36° 40' 17";  + 110° 52' 59"
147° 33' 16"
Check 1–2
147° 33' 16" + 180° = 327° 33' 16";  + 95° 52' 34" = 423° 25' 50";  − 360°
63° 25' 50"
Step
Points
Azimuths of 2–3, 3–4, 4–5 and 5–1, 2 points each (1 for the back azimuth, 1 for adding the right 
angle)
8
Checks back to 63° 25' 50"
1
What you may see

Angle subtracted instead of added. Line 2–3 then comes out 127° 36' 41". Take off 4 in all, then follow the 
student’s numbers.


… (the rest is in the original file)
```

## HW7\_Fall2026\_Set\_S1\_Saturday.docx

[Open the file](output/HW7_Fall2026_Set_S1_Saturday.docx) · Word document, 97 KB

**Section S1, Saturday.** Out October 31. Due at the start of class November 7. 100 points.

Name:

Show every step. You may use the Appendix B formula sheet and the Homework 7 handout. Plan on just under four hours. Blank tables are there for your answers. Put the working in the space beside or below them, or on your own paper.

#### Problem 1. Your Field Day 1 traverse (56 points)

This is the closed traverse your own section ran on Saturday, October 3, 2026, counterclockwise, with angles to the right (backsight to foresight). The numbers are the crew’s means, exactly as they recorded them.

The azimuth of line 1–2 is 63° 25' 50" from true north. Station 1 is assumed at N 5,000.00, E 5,000.00.

**Standard for the job:** the angles must close within 30" × √n, where n is the number of angles. After the angles are balanced, the precision must be 1:10,000 or better.

| **Station** | **Backsight** | **Foresight** | **Mean angle** | **Mean distance to foresight (ft)** | **Point**                 |
|-------------|---------------|---------------|----------------|-------------------------------------|---------------------------|
| 1           | 5             | 2             | 95° 52' 30"    | 151.22                              | PK nail, NE corner of lot |
| 2           | 1             | 3             | 115° 49' 05"   | 132.63                              | Hub by generator shed     |
| 3           | 2             | 4             | 110° 43' 15"   | 146.79                              | Hub, fence line           |
| 4           | 3             | 5             | 106° 41' 55"   | 139.71                              | PK nail, loading dock     |
| 5           | 4             | 1             | 110° 52' 55"   | 163.88                              | Hub, makai side           |

Field Day 1 traverse as recorded

**1a.** (7 points) Find the angular misclosure and balance the angles.

| **Station** | **Mean angle** | **Correction** | **Balanced angle** |
|-------------|----------------|----------------|--------------------|
| 1           | 95° 52' 30"    |                |                    |
| 2           | 115° 49' 05"   |                |                    |
| 3           | 110° 43' 15"   |                |                    |
| 4           | 106° 41' 55"   |                |                    |
| 5           | 110° 52' 55"   |                |                    |
| Sum         |                |                |                    |

Blank table for balancing the angles

**1b.** (9 points) Compute the azimuth from north of every line. Show how you got each one. Finish by checking back into line 1–2.

| **Line**  | **Working** | **Azimuth from north** |
|-----------|-------------|------------------------|
| 1–2       | Given       | 63° 25' 50"            |
| 2–3       |             |                        |
| 3–4       |             |                        |
| 4–5       |             |                        |
| 5–1       |             |                        |
| Check 1–2 |             |                        |

Blank table for azimuths

**1c.** (13 points) Compute the latitude and departure of every line.

Write each latitude and departure to 0.01 ft. For the two sums, add the **unrounded** values in your calculator and write the sums to 0.001 ft. Rounding first can change your answer in 1d.

| **Line** | **Azimuth from north** | **Distance (ft)** | **Latitude (ft)** | **Departure (ft)** |
|----------|------------------------|-------------------|-------------------|--------------------|
| 1–2      |                        | 151.22            |                   |                    |
| 2–3      |                        | 132.63            |                   |                    |
| 3–4      |                        | 146.79            |                   |                    |
| 4–5      |                        | 139.71            |                   |                    |
| 5–1      |                        | 163.88            |                   |                    |
| Sum      | Not needed             |                   |                   |                    |

Blank table for latitudes and departures

Working:

**1d.** (9 points) Find the linear misclosure and the precision, written 1 : N. Does the traverse meet the standard? Answer for the angles and for the precision.

**1e.** (10 points) Adjust the latitudes and departures by the compass rule. Write corrections to 0.001 ft and adjusted values to 0.01 ft.

| **Line** | **Correction in latitude** | **Correction in departure** | **Adjusted latitude (ft)** | **Adjusted departure (ft)** |
|----------|----------------------------|-----------------------------|----------------------------|-----------------------------|
| 1–2      |                            |                             |                            |                             |
| 2–3      |                            |                             |                            |                             |
| 3–4      |                            |                             |                            |                             |
| 4–5      |                            |                             |                            |                             |
| 5–1      |                            |                             |                            |                             |
| Sum      |                            |                             |                            |                             |

Blank table for the compass rule

**1f.** (8 points) Compute the adjusted coordinates of every station. Check back into station 1.

| **Station** | **N (ft)** | **E (ft)** |
|-------------|------------|------------|
| 1           | 5,000.00   | 5,000.00   |
| 2           |            |            |
| 3           |            |            |
| 4           |            |            |
| 5           |            |            |
| Check 1     |            |            |

Blank table for adjusted coordinates

#### Problem 2. Lot 5, Pālolo (30 points)

This is a surveyor’s description of a real lot. It closes as written, so there is nothing to balance or adjust. Read the handout first.

> “Beginning at a ½-inch pipe on the turnaround of Kaʻau Place, common to this lot and Lot 4, the coordinates of said point of beginning referred to Government Survey Triangulation Station “KAIMUKĪ” being 1,176.66 feet South and 4,181.66 feet East, and running by azimuths measured clockwise from True South:—
>
> 1\. 202° 21' 57", 63.33 feet, thence along Lot 4;
>
> 2\. 287° 26' 53", 55.26 feet, thence along Hālona Tract;
>
> 3\. 333° 14' 47", 61.13 feet, thence along Hālona Tract;
>
> 4\. 18° 06' 10", 55.10 feet, thence along Hālona Tract;
>
> 5\. 62° 35' 14", 47.46 feet, thence along Hālona Tract;
>
> 6\. 130° 11' 11", 42.38 feet, thence along Lot 6;
>
> 7\. thence along the turnaround of Kaʻau Place, on a curve to the left with a radius of 45.00 feet, the chord azimuth and distance being 167° 56' 03", 60.80 feet to the point of beginning and containing an area of 9,875 square feet.”

(picture: Sketch of Lot 5 with north at the top, not to scale. The lot has seven corners, numbered clockwise and marked with small circles. Corner 1, the point of beginning, is at the upper left, on the turnaround of Kaʻau Place. Corner 2 is the top of the lot, up and to the right of corner 1. Corner 3 is to the right of corner 2 and a little lower. Corner 4 is the farthest right, below corner 3. Corner 5 is at the lower right, below and slightly left of corner 4. Corner 6 is the bottom of the lot, to the left of corner 5 and a little lower. Corner 7 is at the lower left, up and to the left of corner 6 and nearly below corner 1. Courses 1 to 6 are straight. Course 7 runs from corner 7 back up to corner 1 along an arc. The arc bows to the right, into the lot. A dashed straight line joins corners 7 and 1 to the left of the arc; this is the chord. Lot 4 is outside course 1, Hālona Tract is outside courses 2 to 5, Lot 6 is outside course 6, and the turnaround is to the left of the arc.)

Sketch of Lot 5, not to scale. Course 1 runs from corner 1 to corner 2, course 2 from corner 2 to corner 3, and so on. The dashed line is the chord of course 7.

**2a.** (8 points) Some of the work is done for you below. Fill in the ten blanks marked “?”.

- Corner 1: read N and E from the description. Watch the sign of N.

- Course 2: azimuth from north, latitude and departure.

- Corner 3: N and E.

- Course 7: the azimuth from south, the azimuth from north and the distance to use for this course.

| **Course** | **Azimuth from south** | **Azimuth from north** | **Distance (ft)** | **Latitude (ft)** | **Departure (ft)** |
|------------|------------------------|------------------------|-------------------|-------------------|--------------------|
| 1          | 202° 21' 57"           | 22° 21' 57"            | 63.33             | 58.57             | 24.10              |
| 2          | 287° 26' 53"           | ?                      | 55.26             | ?                 | ?                  |
| 3          | 333° 14' 47"           | 153° 14' 47"           | 61.13             | −54.59            | 27.52              |
| 4          | 18° 06' 10"            | 198° 06' 10"           | 55.10             | −52.37            | −17.12             |
| 5          | 62° 35' 14"            | 242° 35' 14"           | 47.46             | −21.85            | −42.13             |
| 6          | 130° 11' 11"           | 310° 11' 11"           | 42.38             | 27.35             | −32.38             |
| 7          | ?                      | ?                      | ?                 | 59.46             | −12.71             |

Courses of Lot 5, with blanks to fill in

| **Corner** | **N (ft)** | **E (ft)** |
|------------|------------|------------|
| 1          | ?          | ?          |
| 2          | −1,118.09  | 4,205.76   |
| 3          | ?          | ?          |
| 4          | −1,189.25  | 4,286.00   |
| 5          | −1,241.62  | 4,268.88   |
| 6          | −1,263.47  | 4,226.75   |
| 7          | −1,236.12  | 4,194.37   |

Corner coordinates of Lot 5, with blanks to fill in

Working:

**2b.** (14 points) Find the area of the lot in two steps.

> First, find the area by coordinates of the seven-sided figure with the straight chord as its last side. Keep every digit of the products until you have added them.
>
> Second, take away the strip between the chord and the arc. The arc bows into the lot, so the strip is outside it. The strip is **493 square feet**. (You will learn to compute that in Meeting 12.)
>
> Give the area to the nearest square foot. How close are you to the 9,875 sq ft on the surveyor’s map?

| **Corner i** | **N (ft)** | **E (ft)** | **Nᵢ × E of next corner** | **N of next corner × Eᵢ** |
|--------------|------------|------------|---------------------------|---------------------------|
| 1            |            |            |                           |                           |
| 2            |            |            |                           |                           |
| 3            |            |            |                           |                           |
| 4            |            |            |                           |                           |
| 5            |            |            |                           |                           |
| 6            |            |            |                           |                           |
| 7            |            |            |                           |                           |
| Sum          | Not needed | Not needed |                           |                           |

Blank table for the area by coordinates

The corner after 7 is corner 1.

Working:

**2c.** (8 points) Plot Lot 5 from its coordinates at **1 inch = 20 feet**.

Use this page or any larger sheet. The lot is about 145 feet north to south and 105 feet east to west, so lay out your N and E axes before you plot. Label the seven corners, write the scale and draw a north arrow. Draw courses 1 to 6 as straight lines. For course 7, draw the chord as a light dashed line. At the middle of the chord, measure 11.8 ft square to it, into the lot, and mark that point. Sketch a smooth curve from corner 7 through that point to corner 1.

#### Problem 3. Find the mistake (14 points)

Here are the five courses of another lot on the same street, Lot 7, the way they first came off the typist’s desk. **Exactly one distance was typed wrong.** All the azimuths are right. Course 1 has been checked and is right as typed. The office caught the slip before the sheet went out. See if you can.

The latitudes and departures are worked for you from the distances as typed.

| **Course** | **Azimuth from south, as typed** | **Azimuth from north** | **Distance, as typed (ft)** | **Latitude (ft)** | **Departure (ft)** |
|------------|----------------------------------|------------------------|-----------------------------|-------------------|--------------------|
| 1          | 337° 27' 02"                     | 157° 27' 02"           | 96.43                       | −89.06            | 36.98              |
| 2          | 45° 47' 40"                      | 225° 47' 40"           | 44.97                       | −31.35            | −32.24             |
| 3          | 88° 34' 51"                      | 268° 34' 51"           | 42.39                       | −1.05             | −42.38             |
| 4          | 156° 39' 03"                     | 336° 39' 03"           | 105.47                      | 96.83             | −41.80             |
| 5          | 251° 25' 48"                     | 71° 25' 48"            | 87.20                       | 27.77             | 82.66              |
| Sum        | Not needed                       | Not needed             | Not needed                  |                   |                    |

Draft courses of Lot 7 with latitudes and departures

**3a.** (5 points) Add the two columns. Find the length of the line of misclosure and its azimuth from north.

**3b.** (5 points) Compare the azimuth of the misclosure with **every** course, and fill in the table. Then say which distance is wrong. If more than one course is parallel to the misclosure, say how you chose.

| **Course** | **Azimuth from north** | **Parallel? Write same way, opposite way, or no** |
|------------|------------------------|---------------------------------------------------|
| 1          | 157° 27' 02"           |                                                   |
| 2          | 225° 47' 40"           |                                                   |
| 3          | 268° 34' 51"           |                                                   |
| 4          | 336° 39' 03"           |                                                   |
| 5          | 71° 25' 48"            |                                                   |

Blank table for comparing each course with the misclosure

The wrong distance is in course:

**3c.** (4 points) Is the typed distance too long or too short? What should it be? Show that the figure closes with your distance.

## HW7\_Fall2026\_Set\_S1\_Saturday.pdf

[Open the file](output/HW7_Fall2026_Set_S1_Saturday.pdf) · PDF, 238 KB

```
--- page 1 of 8 ---
MATH 142  ·  Homework 7  ·  Section S1 (Saturday)  ·  Fall 2026
Homework 7: Closed Traverse, Area and Plot
Section S1, Saturday. Out October 31. Due at the start of class November 7. 100 points.
Name:
Show every step. You may use the Appendix B formula sheet and the Homework 7 handout. Plan on just 
under four hours. Blank tables are there for your answers. Put the working in the space beside or below 
them, or on your own paper.
Problem 1. Your Field Day 1 traverse (56 points)
This is the closed traverse your own section ran on Saturday, October 3, 2026, counterclockwise, with 
angles to the right (backsight to foresight). The numbers are the crew’s means, exactly as they recorded 
them.
The azimuth of line 1–2 is 63° 25' 50" from true north. Station 1 is assumed at N 5,000.00, E 5,000.00.
Standard for the job: the angles must close within 30" × √n, where n is the number of angles. After the 
angles are balanced, the precision must be 1:10,000 or better.
Station
Backsight
Foresight
Mean angle
Mean distance to 
foresight (ft)
Point
1
5
2
95° 52' 30"
151.22
PK nail, NE corner of lot
2
1
3
115° 49' 05"
132.63
Hub by generator shed
3
2
4
110° 43' 15"
146.79
Hub, fence line
4
3
5
106° 41' 55"
139.71
PK nail, loading dock
5
4
1
110° 52' 55"
163.88
Hub, makai side
1a. (7 points) Find the angular misclosure and balance the angles.
Station
Mean angle
Correction
Balanced angle
1
95° 52' 30"
2
115° 49' 05"
3
110° 43' 15"
4
106° 41' 55"
5
110° 52' 55"
Sum
Page 1 of 8

--- page 2 of 8 ---
MATH 142  ·  Homework 7  ·  Section S1 (Saturday)  ·  Fall 2026
1b. (9 points) Compute the azimuth from north of every line. Show how you got each one. Finish by 
checking back into line 1–2.
Line
Working
Azimuth from north
1–2
Given
63° 25' 50"
2–3
3–4
4–5
5–1
Check 1–2
1c. (13 points) Compute the latitude and departure of every line.
Write each latitude and departure to 0.01 ft. For the two sums, add the unrounded values in your 
calculator and write the sums to 0.001 ft. Rounding first can change your answer in 1d.
Line
Azimuth from north
Distance (ft)
Latitude (ft)
Departure (ft)
1–2
151.22
2–3
132.63
3–4
146.79
4–5
139.71
5–1
163.88
Sum
Not needed
Working:
Page 2 of 8

--- page 3 of 8 ---
MATH 142  ·  Homework 7  ·  Section S1 (Saturday)  ·  Fall 2026
1d. (9 points) Find the linear misclosure and the precision, written 1 : N. Does the traverse meet the 
standard? Answer for the angles and for the precision.
1e. (10 points) Adjust the latitudes and departures by the compass rule. Write corrections to 0.001 ft 
and adjusted values to 0.01 ft.
Line
Correction in 
latitude
Correction in 
departure
Adjusted latitude 
(ft)
Adjusted departure 
(ft)
1–2
2–3
3–4
4–5
5–1
Sum
1f. (8 points) Compute the adjusted coordinates of every station. Check back into station 1.
Station
N (ft)
E (ft)
1
5,000.00
5,000.00
2
3
4
5
Check 1
Page 3 of 8

--- page 4 of 8 ---
MATH 142  ·  Homework 7  ·  Section S1 (Saturday)  ·  Fall 2026
Problem 2. Lot 5, Pālolo (30 points)
This is a surveyor’s description of a real lot. It closes as written, so there is nothing to balance or adjust. 
Read the handout first.
“Beginning at a ½-inch pipe on the turnaround of Kaʻau Place, common to this lot and Lot 4, the 
coordinates of said point of beginning referred to Government Survey Triangulation Station 
“KAIMUKĪ” being 1,176.66 feet South and 4,181.66 feet East, and running by azimuths measured 
clockwise from True South:—
1.
202° 21' 57", 63.33 feet, thence along Lot 4;
2.
287° 26' 53", 55.26 feet, thence along Hālona Tract;
3.
333° 14' 47", 61.13 feet, thence along Hālona Tract;
4.
18° 06' 10", 55.10 feet, thence along Hālona Tract;
5.
62° 35' 14", 47.46 feet, thence along Hālona Tract;
6.
130° 11' 11", 42.38 feet, thence along Lot 6;
7.
thence along the turnaround of Kaʻau Place, on a curve to the left with a radius of 45.00 feet, 
the chord azimuth and distance being 167° 56' 03", 60.80 feet to the point of beginning and 
containing an area of 9,875 square feet.”
Sketch of Lot 5, not to scale. Course 1 runs from corner 1 to corner 2, course 2 from corner 2 to corner 3, 
and so on. The dashed line is the chord of course 7.
Page 4 of 8

--- page 5 of 8 ---
MATH 142  ·  Homework 7  ·  Section S1 (Saturday)  ·  Fall 2026
2a. (8 points) Some of the work is done for you below. Fill in the ten blanks marked “?”.

Corner 1: read N and E from the description. Watch the sign of N.

Course 2: azimuth from north, latitude and departure.

Corner 3: N and E.

Course 7: the azimuth from south, the azimuth from north and the distance to use for this course.
Course
Azimuth from 
south
Azimuth from 
north
Distance (ft)
Latitude (ft)
Departure (ft)
1
202° 21' 57"
22° 21' 57"
63.33
58.57
24.10
2
287° 26' 53"
?
55.26
?
?
3
333° 14' 47"
153° 14' 47"
61.13
−54.59
27.52
4
18° 06' 10"
198° 06' 10"
55.10
−52.37
−17.12
5
62° 35' 14"
242° 35' 14"
47.46
−21.85
−42.13
6
130° 11' 11"
310° 11' 11"
42.38
27.35
−32.38
7
?
?
?
59.46
−12.71
Corner
N (ft)
E (ft)
1
?
?
2
−1,118.09
4,205.76
3
?
?
4
−1,189.25
4,286.00
5
−1,241.62
4,268.88
6
−1,263.47
4,226.75
7
−1,236.12
4,194.37
Working:
Page 5 of 8

--- page 6 of 8 ---
MATH 142  ·  Homework 7  ·  Section S1 (Saturday)  ·  Fall 2026
2b. (14 points) Find the area of the lot in two steps.
First, find the area by coordinates of the seven-sided figure with the straight chord as its last side. 
Keep every digit of the products until you have added them.
Second, take away the strip between the chord and the arc. The arc bows into the lot, so the strip is 
outside it. The strip is 493 square feet. (You will learn to compute that in Meeting 12.)
Give the area to the nearest square foot. How close are you to the 9,875 sq ft on the surveyor’s 
map?
Corner i
N (ft)
E (ft)
Nᵢ × E of next corner
N of next corner × Eᵢ
1
2
3
4
5
6
7
Sum
Not needed
Not needed
The corner after 7 is corner 1.
Working:
Page 6 of 8

--- page 7 of 8 ---
MATH 142  ·  Homework 7  ·  Section S1 (Saturday)  ·  Fall 2026
2c. (8 points) Plot Lot 5 from its coordinates at 1 inch = 20 feet.
Use this page or any larger sheet. The lot is about 145 feet north to south and 105 feet east to west, so 
lay out your N and E axes before you plot. Label the seven corners, write the scale and draw a north 
arrow. Draw courses 1 to 6 as straight lines. For course 7, draw the chord as a light dashed line. At the 
middle of the chord, measure 11.8 ft square to it, into the lot, and mark that point. Sketch a smooth 
curve from corner 7 through that point to corner 1.
Page 7 of 8

--- page 8 of 8 ---
MATH 142  ·  Homework 7  ·  Section S1 (Saturday)  ·  Fall 2026
Problem 3. Find the mistake (14 points)
Here are the five courses of another lot on the same street, Lot 7, the way they first came off the typist’s 
desk. Exactly one distance was typed wrong. All the azimuths are right. Course 1 has been checked and 
is right as typed. The office caught the slip before the sheet went out. See if you can.
The latitudes and departures are worked for you from the distances as typed.
Course
Azimuth from 
south, as typed
Azimuth from 
north
Distance, as 
typed (ft)
Latitude (ft)
Departure (ft)
1
337° 27' 02"
157° 27' 02"
96.43
−89.06
36.98
2
45° 47' 40"
225° 47' 40"
44.97
−31.35
−32.24
3
88° 34' 51"
268° 34' 51"
42.39
−1.05
−42.38
4
156° 39' 03"
336° 39' 03"
105.47
96.83
−41.80
5
251° 25' 48"
71° 25' 48"
87.20
27.77
82.66
Sum
Not needed
Not needed
Not needed
3a. (5 points) Add the two columns. Find the length of the line of misclosure and its azimuth from north.
3b. (5 points) Compare the azimuth of the misclosure with every course, and fill in the table. Then say 
which distance is wrong. If more than one course is parallel to the misclosure, say how you chose.
Course
Azimuth from north
Parallel? Write same way, opposite way, or no
1
157° 27' 02"
2
225° 47' 40"
3
268° 34' 51"
4
336° 39' 03"
5
71° 25' 48"
The wrong distance is in course:
3c. (4 points) Is the typed distance too long or too short? What should it be? Show that the figure closes 
with your distance.
Page 8 of 8
```

## HW7\_Fall2026\_Set\_T1\_Tuesday.docx

[Open the file](output/HW7_Fall2026_Set_T1_Tuesday.docx) · Word document, 98 KB

**Section T1, Tuesday.** Out October 27. Due at the start of class November 10. 100 points.

Name:

Show every step. You may use the Appendix B formula sheet and the Homework 7 handout. Plan on just under four hours. Blank tables are there for your answers. Put the working in the space beside or below them, or on your own paper.

#### Problem 1. Your Field Day 1 traverse (56 points)

This is the closed traverse your own section ran on Tuesday, September 29, 2026, counterclockwise, with angles to the right (backsight to foresight). The numbers are the crew’s means, exactly as they recorded them.

The azimuth of line 1–2 is 111° 18' 50" from true north. Station 1 is assumed at N 5,000.00, E 5,000.00.

**Standard for the job:** the angles must close within 30" × √n, where n is the number of angles. After the angles are balanced, the precision must be 1:10,000 or better.

| **Station** | **Backsight** | **Foresight** | **Mean angle** | **Mean distance to foresight (ft)** | **Point**                 |
|-------------|---------------|---------------|----------------|-------------------------------------|---------------------------|
| 1           | 5             | 2             | 101° 56' 10"   | 171.42                              | PK nail, NE corner of lot |
| 2           | 1             | 3             | 116° 57' 10"   | 139.98                              | Hub by mango tree         |
| 3           | 2             | 4             | 101° 54' 55"   | 152.86                              | PK nail, curb             |
| 4           | 3             | 5             | 115° 15' 15"   | 163.75                              | Hub, fence line           |
| 5           | 4             | 1             | 103° 56' 45"   | 152.46                              | Hub, makai side           |

Field Day 1 traverse as recorded

**1a.** (7 points) Find the angular misclosure and balance the angles.

| **Station** | **Mean angle** | **Correction** | **Balanced angle** |
|-------------|----------------|----------------|--------------------|
| 1           | 101° 56' 10"   |                |                    |
| 2           | 116° 57' 10"   |                |                    |
| 3           | 101° 54' 55"   |                |                    |
| 4           | 115° 15' 15"   |                |                    |
| 5           | 103° 56' 45"   |                |                    |
| Sum         |                |                |                    |

Blank table for balancing the angles

**1b.** (9 points) Compute the azimuth from north of every line. Show how you got each one. Finish by checking back into line 1–2.

| **Line**  | **Working** | **Azimuth from north** |
|-----------|-------------|------------------------|
| 1–2       | Given       | 111° 18' 50"           |
| 2–3       |             |                        |
| 3–4       |             |                        |
| 4–5       |             |                        |
| 5–1       |             |                        |
| Check 1–2 |             |                        |

Blank table for azimuths

**1c.** (13 points) Compute the latitude and departure of every line.

Write each latitude and departure to 0.01 ft. For the two sums, add the **unrounded** values in your calculator and write the sums to 0.001 ft. Rounding first can change your answer in 1d.

| **Line** | **Azimuth from north** | **Distance (ft)** | **Latitude (ft)** | **Departure (ft)** |
|----------|------------------------|-------------------|-------------------|--------------------|
| 1–2      |                        | 171.42            |                   |                    |
| 2–3      |                        | 139.98            |                   |                    |
| 3–4      |                        | 152.86            |                   |                    |
| 4–5      |                        | 163.75            |                   |                    |
| 5–1      |                        | 152.46            |                   |                    |
| Sum      | Not needed             |                   |                   |                    |

Blank table for latitudes and departures

Working:

**1d.** (9 points) Find the linear misclosure and the precision, written 1 : N. Does the traverse meet the standard? Answer for the angles and for the precision.

**1e.** (10 points) Adjust the latitudes and departures by the compass rule. Write corrections to 0.001 ft and adjusted values to 0.01 ft.

| **Line** | **Correction in latitude** | **Correction in departure** | **Adjusted latitude (ft)** | **Adjusted departure (ft)** |
|----------|----------------------------|-----------------------------|----------------------------|-----------------------------|
| 1–2      |                            |                             |                            |                             |
| 2–3      |                            |                             |                            |                             |
| 3–4      |                            |                             |                            |                             |
| 4–5      |                            |                             |                            |                             |
| 5–1      |                            |                             |                            |                             |
| Sum      |                            |                             |                            |                             |

Blank table for the compass rule

**1f.** (8 points) Compute the adjusted coordinates of every station. Check back into station 1.

| **Station** | **N (ft)** | **E (ft)** |
|-------------|------------|------------|
| 1           | 5,000.00   | 5,000.00   |
| 2           |            |            |
| 3           |            |            |
| 4           |            |            |
| 5           |            |            |
| Check 1     |            |            |

Blank table for adjusted coordinates

#### Problem 2. Lot 4, Pālolo (30 points)

This is a surveyor’s description of a real lot. It closes as written, so there is nothing to balance or adjust. Read the handout first.

> “Beginning at a ½-inch pipe on the turnaround of Kaʻau Place, common to this lot and Lot A, the coordinates of said point of beginning referred to Government Survey Triangulation Station “KAIMUKĪ” being 1,184.14 feet South and 4,121.32 feet East, and running by azimuths measured clockwise from True South:—
>
> 1\. 146° 33' 54", 67.90 feet, thence along Lot A;
>
> 2\. 176° 49' 20", 46.36 feet, thence along Hālona Tract;
>
> 3\. 236° 22' 40", 49.29 feet, thence along Hālona Tract;
>
> 4\. 283° 57' 34", 61.56 feet, thence along Hālona Tract;
>
> 5\. 334° 23' 59", 54.71 feet, thence along Hālona Tract;
>
> 6\. 22° 21' 57", 63.33 feet, thence along Lot 5;
>
> 7\. thence along the turnaround of Kaʻau Place, on a curve to the left with a radius of 45.00 feet, the chord azimuth and distance being 82° 56' 00", 60.80 feet to the point of beginning and containing an area of 11,397 square feet.”

(picture: Sketch of Lot 4 with north at the top, not to scale. The lot has seven corners, numbered clockwise and marked with small circles. Corner 1, the point of beginning, is at the bottom left, on the turnaround of Kaʻau Place. Corner 2 is up and to the left of corner 1. Corner 3 is nearly straight above corner 2, very slightly to its left. Corner 4 is the top of the lot, up and to the right of corner 3. Corner 5 is to the right of corner 4 and a little lower. Corner 6 is the farthest right, below corner 5. Corner 7 is at the bottom right, below and to the left of corner 6, and a little higher than corner 1. Courses 1 to 6 are straight. Course 7 runs from corner 7 back to corner 1 along an arc. The arc bows up, into the lot. A dashed straight line joins corners 7 and 1 below the arc; this is the chord. Lot A is outside course 1, Hālona Tract is outside courses 2 to 5, Lot 5 is outside course 6, and the turnaround is below the arc.)

Sketch of Lot 4, not to scale. Course 1 runs from corner 1 to corner 2, course 2 from corner 2 to corner 3, and so on. The dashed line is the chord of course 7.

**2a.** (8 points) Some of the work is done for you below. Fill in the ten blanks marked “?”.

- Corner 1: read N and E from the description. Watch the sign of N.

- Course 2: azimuth from north, latitude and departure.

- Corner 3: N and E.

- Course 7: the azimuth from south, the azimuth from north and the distance to use for this course.

| **Course** | **Azimuth from south** | **Azimuth from north** | **Distance (ft)** | **Latitude (ft)** | **Departure (ft)** |
|------------|------------------------|------------------------|-------------------|-------------------|--------------------|
| 1          | 146° 33' 54"           | 326° 33' 54"           | 67.90             | 56.66             | −37.41             |
| 2          | 176° 49' 20"           | ?                      | 46.36             | ?                 | ?                  |
| 3          | 236° 22' 40"           | 56° 22' 40"            | 49.29             | 27.29             | 41.04              |
| 4          | 283° 57' 34"           | 103° 57' 34"           | 61.56             | −14.85            | 59.74              |
| 5          | 334° 23' 59"           | 154° 23' 59"           | 54.71             | −49.34            | 23.64              |
| 6          | 22° 21' 57"            | 202° 21' 57"           | 63.33             | −58.57            | −24.10             |
| 7          | ?                      | ?                      | ?                 | −7.48             | −60.34             |

Courses of Lot 4, with blanks to fill in

| **Corner** | **N (ft)** | **E (ft)** |
|------------|------------|------------|
| 1          | ?          | ?          |
| 2          | −1,127.48  | 4,083.91   |
| 3          | ?          | ?          |
| 4          | −1,053.90  | 4,122.38   |
| 5          | −1,068.75  | 4,182.12   |
| 6          | −1,118.09  | 4,205.76   |
| 7          | −1,176.66  | 4,181.66   |

Corner coordinates of Lot 4, with blanks to fill in

Working:

**2b.** (14 points) Find the area of the lot in two steps.

> First, find the area by coordinates of the seven-sided figure with the straight chord as its last side. Keep every digit of the products until you have added them.
>
> Second, take away the strip between the chord and the arc. The arc bows into the lot, so the strip is outside it. The strip is **493 square feet**. (You will learn to compute that in Meeting 12.)
>
> Give the area to the nearest square foot. How close are you to the 11,397 sq ft on the surveyor’s map?

| **Corner i** | **N (ft)** | **E (ft)** | **Nᵢ × E of next corner** | **N of next corner × Eᵢ** |
|--------------|------------|------------|---------------------------|---------------------------|
| 1            |            |            |                           |                           |
| 2            |            |            |                           |                           |
| 3            |            |            |                           |                           |
| 4            |            |            |                           |                           |
| 5            |            |            |                           |                           |
| 6            |            |            |                           |                           |
| 7            |            |            |                           |                           |
| Sum          | Not needed | Not needed |                           |                           |

Blank table for the area by coordinates

The corner after 7 is corner 1.

Working:

**2c.** (8 points) Plot Lot 4 from its coordinates at **1 inch = 20 feet**.

Use this page or any larger sheet. The lot is about 130 feet north to south and 125 feet east to west, so lay out your N and E axes before you plot. Label the seven corners, write the scale and draw a north arrow. Draw courses 1 to 6 as straight lines. For course 7, draw the chord as a light dashed line. At the middle of the chord, measure 11.8 ft square to it, into the lot, and mark that point. Sketch a smooth curve from corner 7 through that point to corner 1.

#### Problem 3. Find the mistake (14 points)

Here are the five courses of another lot on the same street, Lot 3, the way they first came off the typist’s desk. **Exactly one distance was typed wrong.** All the azimuths are right. Course 1 has been checked and is right as typed. The office caught the slip before the sheet went out. See if you can.

The latitudes and departures are worked for you from the distances as typed.

| **Course** | **Azimuth from south, as typed** | **Azimuth from north** | **Distance, as typed (ft)** | **Latitude (ft)** | **Departure (ft)** |
|------------|----------------------------------|------------------------|-----------------------------|-------------------|--------------------|
| 1          | 161° 25' 56"                     | 341° 25' 56"           | 106.40                      | 100.86            | −33.88             |
| 2          | 229° 50' 26"                     | 49° 50' 26"            | 40.22                       | 25.94             | 30.74              |
| 3          | 276° 32' 57"                     | 96° 32' 57"            | 51.47                       | −5.87             | 51.13              |
| 4          | 341° 25' 56"                     | 161° 25' 56"           | 93.95                       | −89.06            | 29.92              |
| 5          | 71° 25' 45"                      | 251° 25' 45"           | 83.99                       | −26.75            | −79.62             |
| Sum        | Not needed                       | Not needed             | Not needed                  |                   |                    |

Draft courses of Lot 3 with latitudes and departures

**3a.** (5 points) Add the two columns. Find the length of the line of misclosure and its azimuth from north.

**3b.** (5 points) Compare the azimuth of the misclosure with **every** course, and fill in the table. Then say which distance is wrong. If more than one course is parallel to the misclosure, say how you chose.

| **Course** | **Azimuth from north** | **Parallel? Write same way, opposite way, or no** |
|------------|------------------------|---------------------------------------------------|
| 1          | 341° 25' 56"           |                                                   |
| 2          | 49° 50' 26"            |                                                   |
| 3          | 96° 32' 57"            |                                                   |
| 4          | 161° 25' 56"           |                                                   |
| 5          | 251° 25' 45"           |                                                   |

Blank table for comparing each course with the misclosure

The wrong distance is in course:

**3c.** (4 points) Is the typed distance too long or too short? What should it be? Show that the figure closes with your distance.

## HW7\_Fall2026\_Set\_T1\_Tuesday.pdf

[Open the file](output/HW7_Fall2026_Set_T1_Tuesday.pdf) · PDF, 238 KB

```
--- page 1 of 8 ---
MATH 142  ·  Homework 7  ·  Section T1 (Tuesday)  ·  Fall 2026
Homework 7: Closed Traverse, Area and Plot
Section T1, Tuesday. Out October 27. Due at the start of class November 10. 100 points.
Name:
Show every step. You may use the Appendix B formula sheet and the Homework 7 handout. Plan on just 
under four hours. Blank tables are there for your answers. Put the working in the space beside or below 
them, or on your own paper.
Problem 1. Your Field Day 1 traverse (56 points)
This is the closed traverse your own section ran on Tuesday, September 29, 2026, counterclockwise, 
with angles to the right (backsight to foresight). The numbers are the crew’s means, exactly as they 
recorded them.
The azimuth of line 1–2 is 111° 18' 50" from true north. Station 1 is assumed at N 5,000.00, E 5,000.00.
Standard for the job: the angles must close within 30" × √n, where n is the number of angles. After the 
angles are balanced, the precision must be 1:10,000 or better.
Station
Backsight
Foresight
Mean angle
Mean distance to 
foresight (ft)
Point
1
5
2
101° 56' 10"
171.42
PK nail, NE corner of lot
2
1
3
116° 57' 10"
139.98
Hub by mango tree
3
2
4
101° 54' 55"
152.86
PK nail, curb
4
3
5
115° 15' 15"
163.75
Hub, fence line
5
4
1
103° 56' 45"
152.46
Hub, makai side
1a. (7 points) Find the angular misclosure and balance the angles.
Station
Mean angle
Correction
Balanced angle
1
101° 56' 10"
2
116° 57' 10"
3
101° 54' 55"
4
115° 15' 15"
5
103° 56' 45"
Sum
Page 1 of 8

--- page 2 of 8 ---
MATH 142  ·  Homework 7  ·  Section T1 (Tuesday)  ·  Fall 2026
1b. (9 points) Compute the azimuth from north of every line. Show how you got each one. Finish by 
checking back into line 1–2.
Line
Working
Azimuth from north
1–2
Given
111° 18' 50"
2–3
3–4
4–5
5–1
Check 1–2
1c. (13 points) Compute the latitude and departure of every line.
Write each latitude and departure to 0.01 ft. For the two sums, add the unrounded values in your 
calculator and write the sums to 0.001 ft. Rounding first can change your answer in 1d.
Line
Azimuth from north
Distance (ft)
Latitude (ft)
Departure (ft)
1–2
171.42
2–3
139.98
3–4
152.86
4–5
163.75
5–1
152.46
Sum
Not needed
Working:
Page 2 of 8

--- page 3 of 8 ---
MATH 142  ·  Homework 7  ·  Section T1 (Tuesday)  ·  Fall 2026
1d. (9 points) Find the linear misclosure and the precision, written 1 : N. Does the traverse meet the 
standard? Answer for the angles and for the precision.
1e. (10 points) Adjust the latitudes and departures by the compass rule. Write corrections to 0.001 ft 
and adjusted values to 0.01 ft.
Line
Correction in 
latitude
Correction in 
departure
Adjusted latitude 
(ft)
Adjusted departure 
(ft)
1–2
2–3
3–4
4–5
5–1
Sum
1f. (8 points) Compute the adjusted coordinates of every station. Check back into station 1.
Station
N (ft)
E (ft)
1
5,000.00
5,000.00
2
3
4
5
Check 1
Page 3 of 8

--- page 4 of 8 ---
MATH 142  ·  Homework 7  ·  Section T1 (Tuesday)  ·  Fall 2026
Problem 2. Lot 4, Pālolo (30 points)
This is a surveyor’s description of a real lot. It closes as written, so there is nothing to balance or adjust. 
Read the handout first.
“Beginning at a ½-inch pipe on the turnaround of Kaʻau Place, common to this lot and Lot A, the 
coordinates of said point of beginning referred to Government Survey Triangulation Station 
“KAIMUKĪ” being 1,184.14 feet South and 4,121.32 feet East, and running by azimuths measured 
clockwise from True South:—
1.
146° 33' 54", 67.90 feet, thence along Lot A;
2.
176° 49' 20", 46.36 feet, thence along Hālona Tract;
3.
236° 22' 40", 49.29 feet, thence along Hālona Tract;
4.
283° 57' 34", 61.56 feet, thence along Hālona Tract;
5.
334° 23' 59", 54.71 feet, thence along Hālona Tract;
6.
22° 21' 57", 63.33 feet, thence along Lot 5;
7.
thence along the turnaround of Kaʻau Place, on a curve to the left with a radius of 45.00 feet, 
the chord azimuth and distance being 82° 56' 00", 60.80 feet to the point of beginning and 
containing an area of 11,397 square feet.”
Sketch of Lot 4, not to scale. Course 1 runs from corner 1 to corner 2, course 2 from corner 2 to corner 3, 
and so on. The dashed line is the chord of course 7.
Page 4 of 8

--- page 5 of 8 ---
MATH 142  ·  Homework 7  ·  Section T1 (Tuesday)  ·  Fall 2026
2a. (8 points) Some of the work is done for you below. Fill in the ten blanks marked “?”.

Corner 1: read N and E from the description. Watch the sign of N.

Course 2: azimuth from north, latitude and departure.

Corner 3: N and E.

Course 7: the azimuth from south, the azimuth from north and the distance to use for this course.
Course
Azimuth from 
south
Azimuth from 
north
Distance (ft)
Latitude (ft)
Departure (ft)
1
146° 33' 54"
326° 33' 54"
67.90
56.66
−37.41
2
176° 49' 20"
?
46.36
?
?
3
236° 22' 40"
56° 22' 40"
49.29
27.29
41.04
4
283° 57' 34"
103° 57' 34"
61.56
−14.85
59.74
5
334° 23' 59"
154° 23' 59"
54.71
−49.34
23.64
6
22° 21' 57"
202° 21' 57"
63.33
−58.57
−24.10
7
?
?
?
−7.48
−60.34
Corner
N (ft)
E (ft)
1
?
?
2
−1,127.48
4,083.91
3
?
?
4
−1,053.90
4,122.38
5
−1,068.75
4,182.12
6
−1,118.09
4,205.76
7
−1,176.66
4,181.66
Working:
Page 5 of 8

--- page 6 of 8 ---
MATH 142  ·  Homework 7  ·  Section T1 (Tuesday)  ·  Fall 2026
2b. (14 points) Find the area of the lot in two steps.
First, find the area by coordinates of the seven-sided figure with the straight chord as its last side. 
Keep every digit of the products until you have added them.
Second, take away the strip between the chord and the arc. The arc bows into the lot, so the strip is 
outside it. The strip is 493 square feet. (You will learn to compute that in Meeting 12.)
Give the area to the nearest square foot. How close are you to the 11,397 sq ft on the surveyor’s 
map?
Corner i
N (ft)
E (ft)
Nᵢ × E of next corner
N of next corner × Eᵢ
1
2
3
4
5
6
7
Sum
Not needed
Not needed
The corner after 7 is corner 1.
Working:
Page 6 of 8

--- page 7 of 8 ---
MATH 142  ·  Homework 7  ·  Section T1 (Tuesday)  ·  Fall 2026
2c. (8 points) Plot Lot 4 from its coordinates at 1 inch = 20 feet.
Use this page or any larger sheet. The lot is about 130 feet north to south and 125 feet east to west, so 
lay out your N and E axes before you plot. Label the seven corners, write the scale and draw a north 
arrow. Draw courses 1 to 6 as straight lines. For course 7, draw the chord as a light dashed line. At the 
middle of the chord, measure 11.8 ft square to it, into the lot, and mark that point. Sketch a smooth 
curve from corner 7 through that point to corner 1.
Page 7 of 8

--- page 8 of 8 ---
MATH 142  ·  Homework 7  ·  Section T1 (Tuesday)  ·  Fall 2026
Problem 3. Find the mistake (14 points)
Here are the five courses of another lot on the same street, Lot 3, the way they first came off the typist’s 
desk. Exactly one distance was typed wrong. All the azimuths are right. Course 1 has been checked and 
is right as typed. The office caught the slip before the sheet went out. See if you can.
The latitudes and departures are worked for you from the distances as typed.
Course
Azimuth from 
south, as typed
Azimuth from 
north
Distance, as 
typed (ft)
Latitude (ft)
Departure (ft)
1
161° 25' 56"
341° 25' 56"
106.40
100.86
−33.88
2
229° 50' 26"
49° 50' 26"
40.22
25.94
30.74
3
276° 32' 57"
96° 32' 57"
51.47
−5.87
51.13
4
341° 25' 56"
161° 25' 56"
93.95
−89.06
29.92
5
71° 25' 45"
251° 25' 45"
83.99
−26.75
−79.62
Sum
Not needed
Not needed
Not needed
3a. (5 points) Add the two columns. Find the length of the line of misclosure and its azimuth from north.
3b. (5 points) Compare the azimuth of the misclosure with every course, and fill in the table. Then say 
which distance is wrong. If more than one course is parallel to the misclosure, say how you chose.
Course
Azimuth from north
Parallel? Write same way, opposite way, or no
1
341° 25' 56"
2
49° 50' 26"
3
96° 32' 57"
4
161° 25' 56"
5
251° 25' 45"
The wrong distance is in course:
3c. (4 points) Is the typed distance too long or too short? What should it be? Show that the figure closes 
with your distance.
Page 8 of 8
```
