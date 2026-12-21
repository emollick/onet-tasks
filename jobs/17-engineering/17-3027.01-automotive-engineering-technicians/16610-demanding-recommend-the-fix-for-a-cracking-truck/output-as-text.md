# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 44710\_carrier\_recommendation.docx

[Open the file](output/44710_carrier_recommendation.docx) · Word document, 269 KB

**44710 battery/air carrier: what to build**

To: Wayne Vasquez, Halyard Terminal Tractors. From: Jordan Begay, Blakeley Vehicle Test & Engineering.  
For the June 29, 2026 drawing freeze. Follows test report BVT-26-0417.

**Don't build Rev B as drawn. Build its tube and its gusset on the 8 mm plate you have now, in ordinary 50 ksi steel, and fix the bolted joint.** I call that Rev C here. It is the only package I looked at that meets the life, weight and space rules with both boxes and gets parts on your dock by August 10. It costs **\$37.00 a truck, \$2.00 over the target**.

| **What changes**           | **Rev A now**              | **Rev C**                                                 | **\$/truck** | **kg/truck** |
|----------------------------|----------------------------|-----------------------------------------------------------|--------------|--------------|
| Arm tube                   | HSS 3x2x3/16               | HSS 3x3x1/4, same 50 ksi stock                            | 12.60        | 5.9          |
| Gusset                     | 160 long, square end       | 230 long, soft toe                                        | 7.20         | 0.9          |
| Bolted joint, faces        | Powder on both plate faces | Masked, zinc primer 25 um max                             | 9.40         | 0            |
| Bolted joint, hardware     | 1-3/4 bolts, flat washers  | 2-3/4 flange bolts, 25 mm sleeves, hard washers, locknuts | 7.80         | 0.7          |
| Plate, welds, hole pattern | 8 mm, 3/16 fillets         | No change                                                 | 0            | 0            |
| **Total**                  |                            | One-time \$4,850 from the pilot budget                    | **37.00**    | **7.5**      |

What it should do. Worst of front and rear carrier, bolts tight or settled:

|                                       | **You need** | **Rev A**           | **Rev B** | **Rev C**   |
|---------------------------------------|--------------|---------------------|-----------|-------------|
| Ride, standard box, YS-3 hours        | 2,500        | 388 to 655 (tested) | 690       | **8,200**   |
| Ride, reefer box, YS-3 hours          | 2,500        | 300 at best         | 1,290     | **4,300**   |
| Couplings, standard box (90% survive) | 250,000      | 75,000              | 890,000   | **720,000** |
| Couplings, reefer box (90% survive)   | 250,000      | 40,000              | 480,000   | **380,000** |
| Added cost per truck                  | \$35         |                     | \$59.90   | **\$37.00** |
| Added weight per truck                | 8.0 kg       |                     | 9.6 kg    | **7.5 kg**  |
| Longest lead item                     | 6 weeks      |                     | 14 weeks  | **4 weeks** |

**These are projections. Nobody has run this bracket.** The standard box still makes 2,500 hours with every one of my guesses wrong at once. The reefer box makes it with any one of them off by what I'd call a fair miss, but not with two. So I'd release for the standard box now and hold reefer trucks until a pilot set has been on the track (section 5).

**What I need from you by Monday:**

- Yes to \$37.00. The extra \$2.00 is \$840 a year at 420 trucks.

- Your signature on a deviation to ES-2208 para 4.6, so the bolted faces get thin zinc primer and no powder.

- Emma to run the FE on this exact mix. She hasn't, and I put it together from her separate runs.

- **Sean: the five stay parked, no fishplates, and 18 of his other trucks need a crack check before their next shift** (section 6). That one should go today.

#### 1. Why they break

There are two different cracks, and the new bracket has to stop both.

(picture)

*Figure 1. Left, the two cracks. Right, what loose bolts do: unit 1, left alone as a customer would run it.*

**Crack 1, end of the gusset.** The box bounces and the stress piles up where the gusset stops. This is the one I broke three times.

**Crack 2, arm at the plate.** The kingpin hits, the box swings fore and aft, and the side walls of the tube work at the plate. We measured 282 MPa of swing per hit, and it grows with every coupling. **My track test could never have shown it**, because YS-3 only couples once a shift. Four of Sean's five are this crack. From his 38 trucks I get 10% of carriers cracked by about 75,000 couplings, three years in a busy yard. You want ten.

**The loose joint speeds up crack 1.** The bolts clamp on paint. About 0.1 mm of it squeezed out, and a short bolt only stretches about 0.09 mm, so the clamp goes with the paint. Torque fell from 105 to about 35 ft-lb. As it falls, the box slows from 19.6 Hz toward 12 Hz, where the rail shakes hardest. When I run that through the numbers, all three test carriers used up the same damage within 14%. The two loose ones just got there sooner. That agreement is why I trust the ride method.

#### 2. Why not Rev B

Rev B gets the tube and gusset right. The thick plate is what hurts it. Emma's model bolts the bracket to something that can't move. Our tap test had the rail in it and came out at 19.6 Hz against her 22.3. That gap is the rail and joint flexing, and it doesn't shrink when the bracket gets stiffer. Put it back in and Rev B drops from 36.5 Hz to 27.3 with the standard box, right on the 28 Hz rail mode it was meant to clear.

(picture)

*Figure 2. Where each bracket lands on the two rail peaks. The 8 mm plate keeps Rev C in between.*

So the stress per g drops 60%, as Emma says, but the box shakes more than twice as hard. Rev B comes out at 690 hours with tight bolts. If its bolts loosen the way Rev A's did, it slides off the peak and the standard box does fine, but the reefer box still falls short at about 2,400. I wouldn't count on loose bolts to save a bracket that carries a brake air tank. It is also 1.6 kg overweight, \$24.90 over budget, and the 80 ksi tube is a 14-week mill order, which lands October 5.

#### 3. The options side by side

Red misses the requirement. Life is the worst case with the reefer box. Full math is in the workbook, Options sheet.

| **Package**                            | **Ride, h** | **Couplings** | **\$**    | **kg**  | **What kills it**                 |
|----------------------------------------|-------------|---------------|-----------|---------|-----------------------------------|
| **Rev C**                              | **4,300**   | **380,000**   | **37.00** | **7.5** | Nothing but \$2.00                |
| Rev B                                  | 1,290\*     | 480,000       | 59.90     | 9.6     | 28 Hz, weight, cost, 14 weeks     |
| Rev C, short bolts kept                | 2,400       | 380,000       | 29.20     | 6.8     | Joint still settles               |
| Rev C, no masking                      | 1,900       | 380,000       | 27.60     | 7.5     | Bolts still on paint              |
| Rev C with 3x3x3/16 tube               | 2,100       | 180,000       | 30.70     | 4.0     | Good for the standard box only    |
| Rev C with 4x2x3/16 tube               | 4,600       | 84,000        | 29.60     | 4.0     | 12.6 mm to the air tank, needs 25 |
| Rev C, old gusset                      | 960         | 380,000       | 29.80     | 6.6     | Crack 1 comes back                |
| Rev A tube + tie tube + gusset + joint | 1,190       | 170,000       | 43.90     | 6.2     | Too thin at both cracks           |
| Rev C with 10 mm plate                 | 1,390       | 430,000       | 42.40     | 8.8     | Rear carrier lands on 28 Hz       |

\*Rev B is worst with the standard box, 690 h.

##### Where the numbers come from

- **Ride.** I take the rail shake we recorded, run it through the box on its bracket with the rail flex in, and get g at the box. Emma's FE turns that into stress, and her number at the gusset end matches my gauge within about 1%. The weld's strength comes from your own three failures. As a check, it gives Rev A 580 hours with tight bolts, and unit 3 made 655.

- **Couplings.** I start from Gulfgate's 38 trucks and scale by stress cubed, the usual rule for welds. The reefer box puts 23% more weight on the front bracket, so I give it 23% more stress.

- **Rev C's stress.** 7.3 at the gusset end is Emma's Rev B number. Her runs 7 and 8 show plate thickness doesn't change it. 17.6 at the plate is her run 5, and run 6 shows the gusset doesn't change that.

- YS-3 hours are test hours. They are much rougher than the engine hours on Sean's sheet, so don't compare the two.

#### 4. Everybody's idea, yes or no

| **Idea**                                                                | **Answer**        | **Why, in words you can repeat**                                                                                                                                           |
|-------------------------------------------------------------------------|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Rev B: everything thicker, better steel (Wayne)                         | **Half**          | Yes to the tube and gusset. No to the thick plate, the 80 ksi and the threadlocker.                                                                                        |
| Get up over 28 Hz (Emma)                                                | **No**            | Once the rail is in it, Rev B is at 24.6 to 27.3 Hz in front. Stay below 28 and above 12.                                                                                  |
| 80 ksi tube (Wayne, Rev B)                                              | **No**            | Stronger steel bends later but a welded joint in it cracks just as soon. \$21 and 14 weeks for nothing.                                                                    |
| The crack is a welding problem, since G is in compression at 1 g (Emma) | **No**            | Cut up, all three had full fusion and good size. Welds cool with tension locked in, so it is the swing that cracks them, whichever way the 1 g load points.                |
| Throw out unit 2, new guy's welds (Pedro)                               | **No**            | It went 388 hours against 412 for its twin, and the welds passed. He can relax.                                                                                            |
| Two more bolts in the bottom flange (Pedro)                             | **No**            | The flange is the hardest-working part of a heat-treated rail. A hole there can crack the rail, and it doesn't touch either of our cracks. The hole pattern is frozen too. |
| Weld the plate to the rail (Pedro)                                      | **No**            | Welding softens a 110 ksi rail and gives a crack a way into the frame. You also lose a bracket you can unbolt.                                                             |
| TIG the gusset end smooth (Pedro)                                       | **No**            | Good trick. On Rev A it gets about 1,300 hours, and it does nothing at the plate. The soft toe does more for \$7.20 than TIG for \$14.                                     |
| Red Loctite (Pedro, Rev B)                                              | **No**            | It stops a nut turning. Our joint is getting thinner, and glue can't fix that.                                                                                             |
| Rubber pads (Frances)                                                   | **No**            | 14 Hz is on a steel bench. On a truck it is about 11, next to the 12 Hz peak. About 380 hours on Rev A, for \$46.                                                          |
| Leave it and re-torque every 250 h (the boss)                           | **No**            | We did it every 50 hours on unit 3 and it still broke at 655. Every 250 I get about 525. It does nothing for crack 2, which is most of what Gulfgate has.                  |
| One bracket for both boxes (Wayne)                                      | **Yes**           | Rev C is sized for it. The reefer box is the reason for the 1/4 wall.                                                                                                      |
| Reefer box in January (sales)                                           | **Yes, on Rev C** | Never on Rev A. That is 300 hours at best and half the couplings. Finish the pilot run first.                                                                              |
| Hold it to \$35 (Frances)                                               | **Not quite**     | \$37.00. See section 5.                                                                                                                                                    |
| 1/4 in fillets everywhere (Rev B)                                       | **No**            | The test cracks started in the tube, next to the weld. One exception to check in section 5.                                                                                |
| Fishplate over the cracks (Sean's shop)                                 | **No**            | The crack stays underneath and the new weld ends sit in the same hot spot. This holds a brake air tank.                                                                    |

#### 5. What gives, and what I am guessing at

##### What gives

**Two dollars, and the powder on the bolted faces.** To get under \$35 you have to take out something that is doing a job. Drop the long bolts (\$29.20) or the masking (\$27.60) and the reefer box drops to about 2,400 or 1,900 hours by my estimate. Go to the 3/16 wall tube (\$30.70) and you have a good standard-box bracket, but you need a second one for the reefer trucks. The long bolts and the masking only work as a pair. If \$35 is a hard wall, the 3/16 tube is the honest way to hit it, and you stock two brackets. I'd pay the \$2.

##### Guesses, biggest first

- **How well the new joint holds.** I figure the upper bolts settle near 76 ft-lb. Nobody has run it. The reefer box needs them to stay above about 52. If they went all the way down to 35 like Rev A, it would make only about 950 hours.

- **Stress and damping.** If the FE is 15% low, the reefer box makes about 2,800 hours. If damping is 3% and not 4.2%, about 2,950. Both together, about 1,900. Everything wrong at once, about 700, against 2,900 for the standard box.

- **Coupling life** hangs on four cracked trucks. Taking the low side of that, the reefer box still makes about 320,000.

- **Where the plate crack starts.** Sean describes three in the tube wall and one, YT-317, "in the weld". If it did start in the weld, a 3/16 weld on the new tube is good for only about 170,000 couplings with the reefer box. Then the arm-to-plate weld (W1) goes to 1/4 in, for around \$2 more (my guess, nobody has quoted it). **If nobody has looked at that bracket before production welding starts, use the 1/4.**

##### Before and after the freeze

| **Who** | **What**                                                                                                                                                                                                                              | **When**   |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| Emma    | Run Rev C as drawn in the sketch, with rail flex in it. Look for G at or under 7.3, B at or under 17.6, and about 20.7 Hz with the standard box. Check plate stress at the upper holes with 174 kg. Nobody has.                       | By 6/29    |
| Frances | Order tube and bolt kit. Start the fixture rework the day the drawing releases, it is the long item at 4 weeks. Spacer sleeves 27 mm OD max. Crush sleeves drop from 66 to 63 long to fit the thicker tube, not priced.               | 6/29       |
| Pedro   | Sample set off the sketch. Sleeves go on the outboard side. Inboard puts the bolts 12 mm from the air lines, and the spec wants 25.                                                                                                   | July       |
| BVT     | Section the YT-317 bracket when it gets here.                                                                                                                                                                                         | On arrival |
| BVT     | Pilot set with the reefer box: one day of gauged couplings, then 1,000 h on YS-3 (what the spec asks of a tested design), reading torque every 50 h. That is about 10 weeks at the pace unit 3 ran, so it can be done before January. | From 8/10  |

#### 6. What to tell Sean

**This part is bigger than Gulfgate.** ES-2208 para 4.8 calls loss of support a safety defect, because this bracket holds a brake air tank, and YT-323 broke halfway round. As far as I can tell, every HT-60 you have shipped has this carrier. I'd get your product safety people and your lawyer on it this week. Whether it has to be reported is their call, not mine.

Something like this for Sean, once you and your safety people are happy with it:

[TABLE]

The monthly recheck is my judgment. On test, a crack took 55 to 88 hours from first sight to the end, 8% of the life at the quickest. On Sean's trucks 8% is about 5,000 locks, so monthly (about 2,000) gives two looks. If all 33 keep running unchecked, I'd expect about one more plate crack in the next three months.

## 44710\_carrier\_sketch.pdf

[Open the file](output/44710_carrier_sketch.pdf) · PDF, 12 KB

```
44710 CARRIER, BATTERY / AIR MODULE, HT-60.  MARKED-UP SKETCH FOR SAMPLE SET
Works from 44710-01 Rev A. Red = changed from Rev A. Gray dashed = Rev A outline. Black = same as Rev A. Dimensions in mm. Front and rear are the same part, 2 per truck.
NOT A RELEASED DRAWING
1
Tube wider and thicker
2
Gusset longer, soft toe
3
Crush sleeves cut shorter
4
No powder in the bolted joint
5
Long bolts with spacer sleeves, hard washers, locknuts
RAIL (REF) 260 x 89 x 7.9
NO DRILL, NO WELD,
NO GRINDING
MODULE CG (REF), 395 FROM RAIL
620
120
440
TUBE 612 LG
76.2
240
230
60
160 (REV A)
150
10
30 at start of taper
20
1
TUBE HSS 3 x 3 x 1/4, 50 ksi
2
GUSSET 8 PL, 230 LONG, SOFT TOE
3
CRUSH
SLEEVE 63
4
MASK BACK OF PLATE AND BOLT SEATS
5
LONG BOLT, SPACER SLEEVE, HARD WASHERS, LOCKNUT
W1
W2
W3
ELEVATION, LOOKING REARWARD, LH SIDE SHOWN
170
120
76.2
35
170
5, plate top to tube top
(scaled off Rev A dxf,
never dimensioned)
4X DIA 14.3 THRU
hole pattern frozen
4
MASK DIA 30
AROUND EACH HOLE
AND ALL OF THE
BACK (RAIL) FACE
PLATE FROM OUTBOARD
RAIL
PLATE 8
25
25.5 max 27
SLEEVE ON THE
OUTBOARD SIDE ONLY
WASHER + LOCKNUT
INBOARD
HEAD + WASHER
OUTBOARD
5
BOLT STACK, 4 PER CARRIER
Sleeve inboard leaves 12 to the air lines. Needs 25.
60
10
30
weld goes all the way around nose
blend R50
GUSSET TOE (1:3 taper)
ITEM
QTY
CUT LIST, PER CARRIER
MATERIAL
1
1
PLATE 8 x 170 x 240 (no change)
A572 GR 50
2 (#1)
1
TUBE HSS 3 x 3 x 1/4 x 612 LG
A500 GR C, 50 KSI, STOCK
3 (#2)
1
GUSSET 8 x 150 x 230, SOFT TOE
A572 GR 50
4 (#3)
2
CRUSH SLEEVE 18 OD x 12.5 ID x 63 LG (was 66)
1018 CD
5 (#5)
4
FLANGE BOLT 1/2-13 x 2-3/4 GR 8
F2 KIT
6 (#5)
8
HARDENED WASHER 1/2, UNDER HEAD AND NUT
F2 KIT
7 (#5)
4
SPACER SLEEVE 25 LG, 27 OD MAX, 13.5 TO 14 ID
STEEL, F2 KIT
8 (#5)
4
FLANGE LOCKNUT 1/2-13
F2 KIT
For a sample set (one truck) cut 2 of everything above. Numbers with # are the red balloons.
CHECK BEFORE IT GOES TO PAINT
1. Back of plate flat within 0.5 under a straightedge after welding (my number, not on Rev A).
2. Gusset nose 10 high, weld all the way round it, no crater, undercut 0.25 max.
3. Tube top 5 below plate top, tube centered on the holes within 1.5.
WELDS. GMAW, ER70S-6, AWS D1.1. ALL 3/16 FILLET
W1  Arm to plate, all around. Keep the leg under 7 on the fwd and aft sides
     so the spacer sleeves clear.
     Start and stop on top or bottom of tube. Never on the fwd or aft face or a corner.
W2  Gusset to arm, both sides, full length.
     Carry it around the 10 mm nose in one pass. No start or stop in the last 60.
W3  Gusset to plate, both sides, full length.
If W1 is called out at 1/4 later, only this line changes. See write-up, section 5.
PAINT (NEEDS A DEVIATION TO ES-2208 PARA 4.6)
Mask the whole back of the plate and DIA 30 at each bolt hole, outboard side.
Zinc-rich primer on the masked areas, 25 um max. No powder there.
Everywhere else zinc phosphate + powder, 75 to 100 um. Leave the rail paint alone.
BOLT-UP
Order from outboard: head, washer, spacer sleeve, plate, rail, washer, locknut.
All four sleeves between washer and plate. None on the harness side.
105 ft-lb, threads dry, turning the nut. Add the locknut drag on top of 105.
Two passes, crisscross: 50, then 105. Paint-mark bolt and nut. No threadlocker.
Put a wrench on them once: 50 test hours, or the first PM on a customer truck.
Write down what you find, then reset to 105.
SPACE WITH THIS BUILD (MINIMUM)
Arm to reservoir 38 (25).  Front arm to fuel hose 31 (25).  Gusset to strap 38 (25).
Fastener to air lines 36 (25).  Fastener to module 31 (15).
Inboard module bolt sits over the gusset as on Rev A. Gusset is 17 deeper there.
Try your wrench on the first one.
SOURCE
44710-01 REV A
REVISION
HALYARD TO ASSIGN
DRAWN
____________
CHECKED
____________
```

## 44710\_option\_math.xlsx

[Open the file](output/44710_option_math.xlsx) · Excel workbook, 97 KB

**Sheet: Options**

| 44710 carrier: options side by side |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything below is live. 1 = item is in the package. Change a 1 or 0, or anything on Inputs, and the answers follow. FE stress rows need a look if you build a mix that is not here. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Limit | Rev A<br>as released | Rev B<br>as drawn | REV C<br>recommended | Rev C without<br>long bolts | Rev C without<br>masking | Rev C with<br>3x3x3/16 tube | Rev C with<br>4x2x3/16 tube | Rev C without<br>new gusset | Rev A tube,<br>gusset + joint | Rev A tube,<br>gusset + joint<br>+ tie tube | Rev C +<br>10 mm plate |
| WHAT IS IN IT |   |   |   |   |   |   |   |   |   |   |   |   |
| A1  HSS 3x2x1/4 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2  HSS 4x2x3/16 |   | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| A3  HSS 3x3x3/16 |   | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| A4  HSS 3x3x1/4 |   | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| A5  80 ksi upgrade |   | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| B1  230 mm soft-toe gusset |   | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| C1  10 mm plate |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| C2  12 mm plate |   | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D1  1/4 fillets, all joints |   | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D2  TIG dress gusset end |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E1  Tie tube |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| F1  Mask joint, zinc primer |   | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| F2  Long-bolt hardware kit + sleeves |   | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| F3  Red threadlocker |   | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| G1  2 bolts in rail bottom flange |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| G2  Weld plate to rail |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H1  Rubber pads |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| STRESS AND STIFFNESS (from FE runs) |   |   |   |   |   |   |   |   |   |   |   |   |
| G, gusset end, MPa per kN vertical |   | 18.2 | 7.3 | 7.3 | 7.3 | 7.3 | 9.1632 | 7.1868 | 11.9 | 10.9 | 10.9 | 7.3 |
| B, arm at plate, MPa per kN fore-aft |   | 37.5 | 16.3797 | 17.6 | 17.6 | 17.6 | 22.5 | 29.2 | 17.6 | 37.5 | 23.2 | 16.896 |
| Carrier give at CG, mm per kN (no rail) |   | 0.362 | 0.135 | 0.315 | 0.315 | 0.315 | 0.322 | 0.305 | 0.327 | 0.343 | 0.343 | 0.193 |
| Upper bolt torque once settled, ft-lb (Joint sheet) |   | 35 | 35 | 75.9479 | 50.3414 | 45.6853 | 75.9479 | 75.9479 | 75.9479 | 75.9479 | 75.9479 | 75.9479 |
| First mode on the truck, standard box, tight, Hz |   | 19.6 | 27.3231 | 20.666 | 20.666 | 20.666 | 20.4962 | 20.9161 | 20.3774 | 20.0107 | 20.0107 | 24.5267 |
| First mode on the truck, reefer box, tight, Hz |   | 17.6438 | 24.596 | 18.6034 | 18.6034 | 18.6034 | 18.4505 | 18.8285 | 18.3436 | 18.0135 | 18.0135 | 22.0787 |
| RIDE LIFE, YS-3 HOURS (Ride sheet) |   |   |   |   |   |   |   |   |   |   |   |   |
| std front, bolts tight | 2500 | 583.356 | 687.542 | 8153.23 | 8153.23 | 8153.23 | 4209.51 | 8255.03 | 1948.17 | 2630.04 | 2630.04 | 2511.16 |
| std front, joint settled | 2500 | 207.12 | 7824.74 | 9351.3 | 7760.79 | 6887.78 | 4736.95 | 9747.93 | 2163.43 | 2802.81 | 2802.81 | 6867.06 |
| reefer front, bolts tight | 2500 | 304.409 | 1291.01 | 4986.12 | 4986.12 | 4986.12 | 2515.94 | 5218.69 | 1145.32 | 1465.01 | 1465.01 | 3323.94 |
| reefer front, joint settled | 2500 | 53.0405 | 2419.89 | 4312.96 | 2377.92 | 1895.66 | 2136.82 | 4644.04 | 960.818 | 1185.85 | 1185.85 | 4839.67 |
| std rear, bolts tight | 2500 | 824.255 | 3226.35 | 8324.89 | 8324.89 | 8324.89 | 4557.38 | 7697.4 | 2193.61 | 3315.48 | 3315.48 | 1390.62 |
| std rear, joint settled | 2500 | 1099.53 | 21088.4 | 15745 | 21138.2 | 21444.3 | 8211.36 | 15718.3 | 3827.06 | 5275.79 | 5275.79 | 4820.44 |
| reefer rear, bolts tight | 2500 | 794.837 | 1430.42 | 9274.86 | 9274.86 | 9274.86 | 4946.08 | 8932.55 | 2339.31 | 3362.27 | 3362.27 | 1388.72 |
| reefer rear, joint settled | 2500 | 652.67 | 15912.2 | 13981.6 | 15886.5 | 15285.5 | 7191.97 | 14253.4 | 3321.04 | 4460.31 | 4460.31 | 6300.69 |
| Worst of the eight | 2500 | 53.0405 | 687.542 | 4312.96 | 2377.92 | 1895.66 | 2136.82 | 4644.04 | 960.818 | 1185.85 | 1185.85 | 1388.72 |
| COUPLING LIFE, B10 (Coupling sheet) |   |   |   |   |   |   |   |   |   |   |   |   |
| standard box, front | 250000 | 74501.3 | 893999 | 720642 | 720642 | 720642 | 344913 | 157801 | 720642 | 74501.3 | 314625 | 814527 |
| reefer box, front | 250000 | 39643.6 | 475715 | 383468 | 383468 | 383468 | 183535 | 83968.9 | 383468 | 39643.6 | 167418 | 433426 |
| COST, MASS, LEAD, SPACE |   |   |   |   |   |   |   |   |   |   |   |   |
| Adder, \$ per truck | 35 | 0 | 59.9 | 37 | 29.2 | 27.6 | 30.7 | 29.6 | 29.8 | 24.4 | 43.9 | 42.4 |
| Added mass, kg per truck | 8 | 0 | 9.6 | 7.5 | 6.8 | 7.5 | 4 | 4 | 6.6 | 1.6 | 6.2 | 8.8 |
| Longest lead item, weeks from release | 6 | 0 | 14 | 4 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | 4 |
| One-time cost, \$ (pilot budget) |   | 0 | 4250 | 4850 | 4850 | 4250 | 4850 | 4850 | 4400 | 1050 | 1950 | 4850 |
| Reservoir clearance under the arm, mm | 25 | 38 | 38 | 38 | 38 | 38 | 38 | 12.6 | 38 | 38 | 38 | 38 |
| Fuel hose clearance, mm | 25 | 44 | 31.3 | 31.3 | 31.3 | 31.3 | 31.3 | 44 | 31.3 | 44 | 44 | 31.3 |
| Gusset end to reservoir strap, mm | 25 | 108 | 34 | 38 | 38 | 38 | 38 | 38 | 108 | 38 | 38 | 36 |
| MEETS IT? |   |   |   |   |   |   |   |   |   |   |   |   |
| Ride, both boxes |   | NO | NO | yes | NO | NO | NO | yes | NO | NO | NO | NO |
| Ride, standard box only |   | NO | NO | yes | yes | yes | yes | yes | NO | yes | yes | NO |
| Coupling, both boxes |   | NO | yes | yes | yes | yes | NO | NO | yes | NO | NO | yes |
| Coupling, standard box only |   | NO | yes | yes | yes | yes | yes | NO | yes | NO | yes | yes |
| Mass |   | yes | NO | yes | yes | yes | yes | yes | yes | yes | yes | NO |
| Space |   | yes | yes | yes | yes | yes | yes | NO | yes | yes | yes | yes |
| Parts on the dock 8/10 |   | yes | NO | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| \$35 target |   | yes | NO | NO | yes | yes | yes | yes | yes | yes | NO | NO |
| Requirements missed (both boxes, budget included) |   | 2 | 4 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 3 | 3 |
| NOTES |   |   |   |   |   |   |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue = typed-in number from the source named. Black = formula. Yellow = my assumption or guess, change it and everything follows. |   |   |   |   |   |   |
| Constant | Value |   |   |   |   | Where it comes from |
| Gravity, m/s2 | 9.81 |   |   |   |   |   |
| Vertical damping, fraction of critical | 0.042 |   |   |   |   | Test report Table 3, front, hour 0. Used for every design. Nobody has measured a new one. |
| Damping with loose bolts (unit 1, 350 h, 15.0 Hz) | 0.049 |   |   |   |   | Test report Table 3. Used only in Calibration. |
| Slope of the stress-life line, m | 3 |   |   |   |   | Standard for as-welded steel joints. No endurance limit taken, which is the cautious side when stress comes down. |
| Gamma(1 + m/2) | 1.3293 |   |   |   |   | Narrow-band random damage |
| Front first mode measured, Hz | 19.6 |   |   |   |   | Test report Table 3, 105 ft-lb, 141 kg |
| Gauge S1, MPa per g | 24.9 |   |   |   |   | Test report Table 4 |
| FE G for Rev A, MPa per kN | 18.2 |   |   |   |   | FE summary run 1 |
| FE B for Rev A, MPa per kN | 37.5 |   |   |   |   | FE summary run 1 |
| FE deflection for Rev A, mm per kN | 0.362 |   |   |   |   | FE summary run 1 |
| Gauge / FE stress ratio at G | 0.9891 |   |   |   |   | 24.9 measured against 25.2 from FE. The FE stress is good. |
| Rail + joint give the FE left out, tight, mm per kN | 0.1056 |   |   |   |   | From 19.6 Hz measured against 22.3 Hz in the FE |
| Ride requirement for a projected design, YS-3 h | 2500 |   |   |   |   | ES-2208 para 4.1 |
| Coupling requirement, B10, couplings | 250000 |   |   |   |   | ES-2208 para 4.2 |
| Added mass limit, kg per truck | 8 |   |   |   |   | ES-2208 para 4.4 |
| Cost target, \$ per truck | 35 |   |   |   |   | Frances's sheet |
| Weeks from release (6/29) to dock (8/10) | 6 |   |   |   |   | Frances's sheet |
| Trucks per year | 420 |   |   |   |   | Frances's sheet |
| Couplings per year, busy yard | 25000 |   |   |   |   | ES-2208 section 3 |
| Module (ES-2208 Table 1) | Front kg | Rear kg |   |   |   |   |
| 44700-01 standard | 141 | 107 |   |   |   |   |
| 44700-05 reefer power | 174 | 118 |   |   |   |   |
| YS-3 surface | Share of time | PSD rail g rms | Report rail g rms | CG g rms calc | Report CG g rms | Check that the method reproduces the report |
| Belgian block | 0.15 | 0.2865 | 0.29 | 0.6272 | 0.62 |   |
| Crane-rail crossings | 0.1 | 0.3524 | 0.35 | 0.7671 | 0.76 |   |
| Broken concrete | 0.25 | 0.2363 | 0.24 | 0.5213 | 0.53 |   |
| Haul loop | 0.5 | 0.0742 | 0.07 | 0.1697 | 0.17 |   |
| FE table (issue 2) | G MPa/kN | B MPa/kN | Defl mm/kN | 1st mode Hz (FE) |   | Note |
| Run 1 Rev A | 18.2 | 37.5 | 0.362 | 22.3 |   | FE holds the bolt holes rigid, no rail. Runs 2 to 9 change one thing from run 1. |
| Run 2 HSS 3x2x1/4 | 15.1 | 31.9 | 0.347 | 22.8 |   |   |
| Run 3 HSS 4x2x3/16 | 12 | 29.2 | 0.324 | 23.5 |   |   |
| Run 4 HSS 3x3x3/16 | 15.3 | 22.5 | 0.341 | 23 |   |   |
| Run 5 HSS 3x3x1/4 | 11.9 | 17.6 | 0.327 | 23.4 |   |   |
| Run 6 230 soft-toe gusset | 10.9 | 37.5 | 0.343 | 22.9 |   |   |
| Run 7 10 mm plate | 18.2 | 36 | 0.24 | 27.4 |   |   |
| Run 8 12 mm plate | 18.2 | 34.9 | 0.182 | 31.4 |   |   |
| Run 9 Tie tube | 18.2 | 23.2 | 0.362 | 22.3 |   |   |
| Run 10 Rev B | 7.3 | 16.4 | 0.135 | 36.5 |   |   |
| Adders (F. Crawford, 06/11/26) | \$ / truck | kg / truck | Weeks | One-time \$ |   | Item |
| A1  HSS 3x2x1/4 | 4.1 | 2.8 | 1 | 0 |   | A1 |
| A2  HSS 4x2x3/16 | 5.2 | 2.4 | 4 | 3800 |   | A2   Tube is 1 week, fixture nest rework is the 4 |
| A3  HSS 3x3x3/16 | 6.3 | 2.4 | 4 | 3800 |   | A3   Tube is 1 week, fixture nest rework is the 4 |
| A4  HSS 3x3x1/4 | 12.6 | 5.9 | 4 | 3800 |   | A4   Tube is 1 week, fixture nest rework is the 4 |
| A5  80 ksi upgrade | 21 | 0 | 14 | 0 |   | A5 |
| B1  230 mm soft-toe gusset | 7.2 | 0.9 | 2 | 450 |   | B1 |
| C1  10 mm plate | 5.4 | 1.3 | 2 | 0 |   | C1 |
| C2  12 mm plate | 10.6 | 2.6 | 2 | 0 |   | C2 |
| D1  1/4 fillets, all joints | 6.9 | 0.2 | 0 | 0 |   | D1 |
| D2  TIG dress gusset end | 14 | 0 | 0 | 0 |   | D2 |
| E1  Tie tube | 19.5 | 4.6 | 3 | 900 |   | E1 |
| F1  Mask joint, zinc primer | 9.4 | 0 | 1 | 600 |   | F1 |
| F2  Long-bolt hardware kit + sleeves | 7.8 | 0.7 | 3 | 0 |   | F2 |
| F3  Red threadlocker | 1.6 | 0 | 0 | 0 |   | F3 |
| G1  2 bolts in rail bottom flange | 6.5 | 1.1 | 2 | 0 |   | G1 |
| G2  Weld plate to rail | -3 | -0.8 | 0 | 0 |   | G2 |
| H1  Rubber pads | 46 | 1.8 | 5 | 0 |   | H1 |

**Sheet: Ride**

| Ride: gusset-end life on YS-3, every option, box and carrier |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rail PSD x response of box on carrier + rail + joint = g at the box. g x MPa per g = stress. Damage against the Calibration value = life. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Case | Box kg on this carrier | G MPa/kN | Carrier mm/kN | Upper bolts ft-lb | Rail + joint mm/kN | First mode Hz | Damping | MPa per g | CG g rms BB | CR | BC | HL | Cycles/s BB | CR |
| Rev A as released | std front, bolts tight | 141 | 18.2 | 0.362 | 105 | 0.1056 | 19.6 | 0.042 | 24.9 | 0.6272 | 0.7671 | 0.5213 | 0.1697 | 18.5218 | 18.4406 |
| Rev A as released | std front, joint settled | 141 | 18.2 | 0.362 | 35 | 0.5023 | 14.4168 | 0.042 | 24.9 | 0.9733 | 1.2172 | 0.8011 | 0.2466 | 13.7352 | 13.747 |
| Rev A as released | reefer front, bolts tight | 174 | 18.2 | 0.362 | 105 | 0.1056 | 17.6438 | 0.042 | 30.7277 | 0.6519 | 0.8135 | 0.5425 | 0.1737 | 16.4218 | 16.3782 |
| Rev A as released | reefer front, joint settled | 174 | 18.2 | 0.362 | 35 | 0.5023 | 12.9779 | 0.042 | 30.7277 | 1.2712 | 1.5725 | 1.071 | 0.3164 | 12.7233 | 12.7218 |
| Rev A as released | std rear, bolts tight | 107 | 18.2 | 0.362 | 105 | 0.1056 | 22.4995 | 0.042 | 18.8957 | 0.6971 | 0.8586 | 0.5684 | 0.1865 | 22.0559 | 21.9991 |
| Rev A as released | std rear, joint settled | 107 | 18.2 | 0.362 | 35 | 0.5023 | 16.5496 | 0.042 | 18.8957 | 0.7046 | 0.8819 | 0.5872 | 0.1874 | 15.3935 | 15.3791 |
| Rev A as released | reefer rear, bolts tight | 118 | 18.2 | 0.362 | 105 | 0.1056 | 21.4252 | 0.042 | 20.8383 | 0.6518 | 0.8001 | 0.5384 | 0.1763 | 20.6988 | 20.6345 |
| Rev A as released | reefer rear, joint settled | 118 | 18.2 | 0.362 | 35 | 0.5023 | 15.7594 | 0.042 | 20.8383 | 0.7705 | 0.9691 | 0.6409 | 0.2027 | 14.7281 | 14.731 |
| Rev B as drawn | std front, bolts tight | 141 | 7.3 | 0.135 | 105 | 0.1056 | 27.3231 | 0.042 | 9.9874 | 1.3228 | 1.6062 | 1.0621 | 0.3216 | 27.0843 | 27.0213 |
| Rev B as drawn | std front, joint settled | 141 | 7.3 | 0.135 | 35 | 0.5023 | 16.7891 | 0.042 | 9.9874 | 0.6895 | 0.8631 | 0.5756 | 0.1837 | 15.607 | 15.5902 |
| Rev B as drawn | reefer front, bolts tight | 174 | 7.3 | 0.135 | 105 | 0.1056 | 24.596 | 0.042 | 12.3248 | 0.8916 | 1.1028 | 0.7123 | 0.226 | 24.5875 | 24.5483 |
| Rev B as drawn | reefer front, joint settled | 174 | 7.3 | 0.135 | 35 | 0.5023 | 15.1134 | 0.042 | 12.3248 | 0.8515 | 1.0713 | 0.7078 | 0.2208 | 14.2314 | 14.2461 |
| Rev B as drawn | std rear, bolts tight | 107 | 7.3 | 0.135 | 105 | 0.1056 | 31.3651 | 0.042 | 7.5791 | 1.0137 | 1.2387 | 0.8083 | 0.2567 | 29.2125 | 29.1871 |
| Rev B as drawn | std rear, joint settled | 107 | 7.3 | 0.135 | 35 | 0.5023 | 19.2728 | 0.042 | 7.5791 | 0.6275 | 0.7667 | 0.522 | 0.1694 | 18.1547 | 18.0655 |
| Rev B as drawn | reefer rear, bolts tight | 118 | 7.3 | 0.135 | 105 | 0.1056 | 29.8674 | 0.042 | 8.3582 | 1.2232 | 1.4818 | 0.9649 | 0.3001 | 28.5579 | 28.5313 |
| Rev B as drawn | reefer rear, joint settled | 118 | 7.3 | 0.135 | 35 | 0.5023 | 18.3525 | 0.042 | 8.3582 | 0.6354 | 0.7828 | 0.5277 | 0.1701 | 17.1521 | 17.0672 |
| REV C recommended | std front, bolts tight | 141 | 7.3 | 0.315 | 105 | 0.1056 | 20.666 | 0.042 | 9.9874 | 0.6346 | 0.7791 | 0.5268 | 0.1721 | 19.7654 | 19.6961 |
| REV C recommended | std front, joint settled | 141 | 7.3 | 0.315 | 75.9479 | 0.1896 | 18.8688 | 0.042 | 9.9874 | 0.6294 | 0.77 | 0.5236 | 0.1694 | 17.7082 | 17.613 |
| REV C recommended | reefer front, bolts tight | 174 | 7.3 | 0.315 | 105 | 0.1056 | 18.6034 | 0.042 | 12.3248 | 0.632 | 0.7754 | 0.5252 | 0.1696 | 17.4201 | 17.3272 |
| REV C recommended | reefer front, joint settled | 174 | 7.3 | 0.315 | 75.9479 | 0.1896 | 16.9855 | 0.042 | 12.3248 | 0.6788 | 0.8497 | 0.5669 | 0.1809 | 15.787 | 15.7679 |
| REV C recommended | std rear, bolts tight | 107 | 7.3 | 0.315 | 105 | 0.1056 | 23.7233 | 0.042 | 7.5791 | 0.7914 | 0.9729 | 0.6329 | 0.2064 | 23.5765 | 23.533 |
| REV C recommended | std rear, joint settled | 107 | 7.3 | 0.315 | 75.9479 | 0.1896 | 21.6602 | 0.042 | 7.5791 | 0.6595 | 0.81 | 0.5436 | 0.178 | 20.993 | 20.9317 |
| REV C recommended | reefer rear, bolts tight | 118 | 7.3 | 0.315 | 105 | 0.1056 | 22.5905 | 0.042 | 8.3582 | 0.7025 | 0.8651 | 0.5718 | 0.1877 | 22.1715 | 22.1142 |
| REV C recommended | reefer rear, joint settled | 118 | 7.3 | 0.315 | 75.9479 | 0.1896 | 20.6259 | 0.042 | 8.3582 | 0.634 | 0.7783 | 0.5264 | 0.1719 | 19.7171 | 19.6478 |
| Rev C without long bolts | std front, bolts tight | 141 | 7.3 | 0.315 | 105 | 0.1056 | 20.666 | 0.042 | 9.9874 | 0.6346 | 0.7791 | 0.5268 | 0.1721 | 19.7654 | 19.6961 |
| Rev C without long bolts | std front, joint settled | 141 | 7.3 | 0.315 | 50.3414 | 0.3256 | 16.7468 | 0.042 | 9.9874 | 0.692 | 0.8662 | 0.5775 | 0.1843 | 15.5688 | 15.5524 |
| Rev C without long bolts | reefer front, bolts tight | 174 | 7.3 | 0.315 | 105 | 0.1056 | 18.6034 | 0.042 | 12.3248 | 0.632 | 0.7754 | 0.5252 | 0.1696 | 17.4201 | 17.3272 |
| Rev C without long bolts | reefer front, joint settled | 174 | 7.3 | 0.315 | 50.3414 | 0.3256 | 15.0753 | 0.042 | 12.3248 | 0.8572 | 1.0783 | 0.7124 | 0.2221 | 14.2034 | 14.2182 |
| Rev C without long bolts | std rear, bolts tight | 107 | 7.3 | 0.315 | 105 | 0.1056 | 23.7233 | 0.042 | 7.5791 | 0.7914 | 0.9729 | 0.6329 | 0.2064 | 23.5765 | 23.533 |
| Rev C without long bolts | std rear, joint settled | 107 | 7.3 | 0.315 | 50.3414 | 0.3256 | 19.2242 | 0.042 | 7.5791 | 0.6276 | 0.7669 | 0.5222 | 0.1694 | 18.1006 | 18.0103 |
| Rev C without long bolts | reefer rear, bolts tight | 118 | 7.3 | 0.315 | 105 | 0.1056 | 22.5905 | 0.042 | 8.3582 | 0.7025 | 0.8651 | 0.5718 | 0.1877 | 22.1715 | 22.1142 |
| Rev C without long bolts | reefer rear, joint settled | 118 | 7.3 | 0.315 | 50.3414 | 0.3256 | 18.3063 | 0.042 | 8.3582 | 0.6361 | 0.7844 | 0.5282 | 0.1702 | 17.1032 | 17.0203 |
| Rev C without masking | std front, bolts tight | 141 | 7.3 | 0.315 | 105 | 0.1056 | 20.666 | 0.042 | 9.9874 | 0.6346 | 0.7791 | 0.5268 | 0.1721 | 19.7654 | 19.6961 |
| Rev C without masking | std front, joint settled | 141 | 7.3 | 0.315 | 45.6853 | 0.3667 | 16.234 | 0.042 | 9.9874 | 0.7276 | 0.9117 | 0.6052 | 0.1927 | 15.1211 | 15.111 |
| Rev C without masking | reefer front, bolts tight | 174 | 7.3 | 0.315 | 105 | 0.1056 | 18.6034 | 0.042 | 12.3248 | 0.632 | 0.7754 | 0.5252 | 0.1696 | 17.4201 | 17.3272 |
| Rev C without masking | reefer front, joint settled | 174 | 7.3 | 0.315 | 45.6853 | 0.3667 | 14.6138 | 0.042 | 12.3248 | 0.935 | 1.1721 | 0.7721 | 0.2384 | 13.8724 | 13.8863 |
| Rev C without masking | std rear, bolts tight | 107 | 7.3 | 0.315 | 105 | 0.1056 | 23.7233 | 0.042 | 7.5791 | 0.7914 | 0.9729 | 0.6329 | 0.2064 | 23.5765 | 23.533 |
| Rev C without masking | std rear, joint settled | 107 | 7.3 | 0.315 | 45.6853 | 0.3667 | 18.6356 | 0.042 | 7.5791 | 0.6316 | 0.7746 | 0.525 | 0.1696 | 17.4549 | 17.3614 |
| Rev C without masking | reefer rear, bolts tight | 118 | 7.3 | 0.315 | 105 | 0.1056 | 22.5905 | 0.042 | 8.3582 | 0.7025 | 0.8651 | 0.5718 | 0.1877 | 22.1715 | 22.1142 |
| Rev C without masking | reefer rear, joint settled | 118 | 7.3 | 0.315 | 45.6853 | 0.3667 | 17.7458 | 0.042 | 8.3582 | 0.6488 | 0.8084 | 0.5396 | 0.1729 | 16.5242 | 16.4741 |
| Rev C with 3x3x3/16 tube | std front, bolts tight | 141 | 9.1632 | 0.322 | 105 | 0.1056 | 20.4962 | 0.042 | 12.5364 | 0.6323 | 0.7762 | 0.5251 | 0.1715 | 19.5616 | 19.4923 |
| Rev C with 3x3x3/16 tube | std front, joint settled | 141 | 9.1632 | 0.322 | 75.9479 | 0.1896 | 18.7393 | 0.042 | 12.5364 | 0.6305 | 0.7723 | 0.5243 | 0.1694 | 17.5671 | 17.4722 |
| Rev C with 3x3x3/16 tube | reefer front, bolts tight | 174 | 9.1632 | 0.322 | 105 | 0.1056 | 18.4505 | 0.042 | 15.4705 | 0.6339 | 0.7796 | 0.5266 | 0.1699 | 17.2563 | 17.1676 |
| Rev C with 3x3x3/16 tube | reefer front, joint settled | 174 | 9.1632 | 0.322 | 75.9479 | 0.1896 | 16.8689 | 0.042 | 15.4705 | 0.685 | 0.8574 | 0.572 | 0.1825 | 15.6796 | 15.6619 |
| Rev C with 3x3x3/16 tube | std rear, bolts tight | 107 | 9.1632 | 0.322 | 105 | 0.1056 | 23.5283 | 0.042 | 9.5135 | 0.7733 | 0.9495 | 0.6194 | 0.2027 | 23.3406 | 23.2929 |
| Rev C with 3x3x3/16 tube | std rear, joint settled | 107 | 9.1632 | 0.322 | 75.9479 | 0.1896 | 21.5115 | 0.042 | 9.5135 | 0.6545 | 0.8036 | 0.5402 | 0.1769 | 20.8067 | 20.7435 |
| Rev C with 3x3x3/16 tube | reefer rear, bolts tight | 118 | 9.1632 | 0.322 | 105 | 0.1056 | 22.4048 | 0.042 | 10.4915 | 0.6919 | 0.8521 | 0.5651 | 0.1854 | 21.9353 | 21.8788 |
| Rev C with 3x3x3/16 tube | reefer rear, joint settled | 118 | 9.1632 | 0.322 | 75.9479 | 0.1896 | 20.4843 | 0.042 | 10.4915 | 0.6321 | 0.776 | 0.525 | 0.1715 | 19.5474 | 19.4781 |
| Rev C with 4x2x3/16 tube | std front, bolts tight | 141 | 7.1868 | 0.305 | 105 | 0.1056 | 20.9161 | 0.042 | 9.8325 | 0.639 | 0.7843 | 0.5298 | 0.1731 | 20.0693 | 20.0003 |
| Rev C with 4x2x3/16 tube | std front, joint settled | 141 | 7.1868 | 0.305 | 75.9479 | 0.1896 | 19.0586 | 0.042 | 9.8325 | 0.6283 | 0.7678 | 0.5228 | 0.1693 | 17.9169 | 17.8235 |
| Rev C with 4x2x3/16 tube | reefer front, bolts tight | 174 | 7.1868 | 0.305 | 105 | 0.1056 | 18.8285 | 0.042 | 12.1337 | 0.6298 | 0.7707 | 0.5238 | 0.1694 | 17.6642 | 17.569 |
| Rev C with 4x2x3/16 tube | reefer front, joint settled | 174 | 7.1868 | 0.305 | 75.9479 | 0.1896 | 17.1564 | 0.042 | 12.1337 | 0.6705 | 0.8394 | 0.5598 | 0.1786 | 15.9472 | 15.9249 |
| Rev C with 4x2x3/16 tube | std rear, bolts tight | 107 | 7.1868 | 0.305 | 105 | 0.1056 | 24.0104 | 0.042 | 7.4615 | 0.8209 | 1.0113 | 0.6555 | 0.2121 | 23.9182 | 23.8787 |
| Rev C with 4x2x3/16 tube | std rear, joint settled | 107 | 7.1868 | 0.305 | 75.9479 | 0.1896 | 21.8781 | 0.042 | 7.4615 | 0.6676 | 0.8206 | 0.5492 | 0.1799 | 21.2672 | 21.2084 |
| Rev C with 4x2x3/16 tube | reefer rear, bolts tight | 118 | 7.1868 | 0.305 | 105 | 0.1056 | 22.8639 | 0.042 | 8.2286 | 0.7203 | 0.8861 | 0.5831 | 0.1915 | 22.5179 | 22.4596 |
| Rev C with 4x2x3/16 tube | reefer rear, joint settled | 118 | 7.1868 | 0.305 | 75.9479 | 0.1896 | 20.8334 | 0.042 | 8.2286 | 0.6374 | 0.7824 | 0.5287 | 0.1727 | 19.9683 | 19.8991 |
| Rev C without new gusset | std front, bolts tight | 141 | 11.9 | 0.327 | 105 | 0.1056 | 20.3774 | 0.042 | 16.2808 | 0.6309 | 0.7744 | 0.5241 | 0.1712 | 19.4203 | 19.3508 |

… (31 more rows and more columns in the original file)

**Sheet: Coupling**

| Coupling: arm-to-plate life, from the 24 recorded hits and the Gulfgate trucks |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| YS-3 hardly couples, so the test could not break this joint. Gulfgate did it four times. I scale from Gulfgate, using stress cubed. |   |   |   |   |   |   |   |   |   |   |
| Event | Trailer | mph | g swing | S3 swing, MPa | S1 swing, MPa | Field life of the Rev A plate joint (standard box) | Value |   |   |   |
| 1 | MSC 40 ft box | 2.5 | 4.99 | 259 | 22 | Trucks looked at | 38 |   |   |   |
| 2 | MSC 40 ft box | 3.1 | 5.87 | 304 | 26 | Cracked at the plate (mode B) | 4 |   |   |   |
| 3 | MSC 40 ft box | 2.6 | 5.32 | 276 | 25 | Weibull slope used | 4 |   |   |   |
| 4 | MSC 40 ft box | 3.8 | 6.22 | 323 | 30 | Characteristic life, couplings | 130766 |   |   |   |
| 5 | MSC 40 ft box | 2.8 | 5.14 | 267 | 18 | B10 of Rev A, couplings (10% cracked) | 74501.3 |   |   |   |
| 6 | MSC 40 ft box | 3.3 | 6.29 | 326 | 21 | Same, years in a busy yard | 2.9801 |   |   |   |
| 7 | MSC 40 ft box | 2.9 | 5.41 | 281 | 22 | B10 on the low side (90% confidence) | 62660.4 |   |   |   |
| 8 | MSC 40 ft box | 3.3 | 5.97 | 309 | 22 | Mean S3 swing, MPa (report says 282) | 281.625 |   |   |   |
| 9 | CMA 20 ft box | 4.1 | 6.14 | 318 | 21 | MPa per g, gauge | 51.8567 |   |   |   |
| 10 | CMA 20 ft box | 2.5 | 4.82 | 250 | 20 | MPa per g, FE run 1 | 51.8704 |   |   |   |
| 11 | CMA 20 ft box | 3.3 | 5.07 | 263 | 23 | Damage coupling does at the gusset end, share of Rev A capacity in 250,000 hits | 0.0029 |   |   |   |
| 12 | CMA 20 ft box | 4.7 | 7.15 | 371 | 28 |   |   |   |   |   |
| 13 | CMA 20 ft box | 2.2 | 4.69 | 243 | 24 |   |   |   |   |   |
| 14 | CMA 20 ft box | 5.1 | 6.56 | 340 | 21 | How much does the slope guess matter? (only 4 cracks to fit) | Slope | Rev A B10 | Rev C, reefer | Fit score (higher = better) |
| 15 | CMA 20 ft box | 3.5 | 5.06 | 263 | 25 |   | 2 | 68079.6 | 350415 | -54.4082 |
| 16 | CMA 20 ft box | 2.3 | 4.57 | 237 | 21 |   | 3 | 71651.4 | 368800 | -53.0655 |
| 17 | empty bombcart | 3.9 | 5.61 | 291 | 21 |   | 4 | 74501.3 | 383468 | -52.4088 |
| 18 | empty bombcart | 4.7 | 5.4 | 280 | 28 |   | 5.5 | 77832.2 | 400613 | -52.1364 |
| 19 | empty bombcart | 3.6 | 5.59 | 290 | 22 |   | 7 | 80399.8 | 413829 | -52.3821 |
| 20 | empty bombcart | 3.1 | 5.15 | 267 | 29 | Rev C with the reefer box, starting from the low-side B10 |   |   | 322521 |   |
| 21 | empty bombcart | 4 | 4.71 | 244 | 27 | Rev A with the reefer box |   |   | 39643.6 |   |
| 22 | empty bombcart | 2.7 | 4.66 | 242 | 28 |   |   |   |   |   |
| 23 | empty bombcart | 3.4 | 5.34 | 276 | 23 |   |   |   |   |   |
| 24 | empty bombcart | 3 | 4.61 | 239 | 17 | Cross-check: what if the crack starts in the weld, not the tube wall? | Rev A | Rev C, W1 3/16 | Rev C, W1 1/4 |   |
|   |   |   |   |   |   | Tube width in the fore-aft direction, mm | 50.8 | 76.2 | 76.2 |   |
|   |   |   |   |   |   | Tube height, mm | 76.2 | 76.2 | 76.2 |   |
|   |   |   |   |   |   | Weld leg, mm | 4.76 | 4.76 | 6.35 |   |
|   |   |   |   |   |   | Weld section modulus, mm3 | 15921.9 | 26054 | 34757 |   |
|   |   |   |   |   |   | Weld stress, MPa per kN fore-aft | 24.3061 | 14.8537 | 11.1345 |   |
|   |   |   |   |   |   | B10 standard box, if the field cracks started in the weld | 74501.3 | 326440 | 775003 |   |
|   |   |   |   |   |   | B10 reefer box, if the field cracks started in the weld | 39643.6 | 173705 | 412395 |   |
|   |   |   |   |   |   | Arm alone, gusset ignored. Three of the four plate cracks are described in the tube wall. YT-317 is described "in the weld". If it did start in the weld, W1 goes to 1/4 in. |   |   |   |   |
|   |   |   |   |   |   | Assumptions: the same g at the box whatever it weighs (cautious, a heavier box rings slower), lock counts are at the day the crack was found, not the day it started (not cautious), and a truck marked "no cracks seen" has none. |   |   |   |   |

**Sheet: Calibration**

| Calibration: what did units 1, 2 and 3 actually use up? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Front carriers. Each line is one interval in the inspection log. Damage = sum of cycles x stress range^m. The three totals should agree if the method is right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | From h | To h | Upper bolts at start, ft-lb | Upper bolts found at end, ft-lb | f1 at start, Hz | f1 at end, Hz | Mean f, Hz | Damping | MPa per g | CG g rms BB | CR | BC | HL | Cycles/s BB | CR |
| 1 | 0 | 50 | 105 | 72.5 | 19.6 | 17.9 | 18.75 | 0.0433 | 24.9 | 0.6239 | 0.7644 | 0.5188 | 0.1675 | 17.5547 | 17.4594 |
| 1 | 50 | 100 | 72.5 | 62.5 | 17.9 | 17.1 | 17.5 | 0.0452 | 24.9 | 0.6406 | 0.8003 | 0.5336 | 0.1704 | 16.2223 | 16.1842 |
| 1 | 100 | 150 | 62.5 | 55.5 | 17.1 | 16.4 | 16.75 | 0.0463 | 24.9 | 0.6691 | 0.8372 | 0.5581 | 0.1777 | 15.4999 | 15.4816 |
| 1 | 150 | 200 | 55.5 | 48.5 | 16.4 | 16 | 16.2 | 0.0472 | 24.9 | 0.7013 | 0.8787 | 0.5833 | 0.1851 | 15.0129 | 15.0027 |
| 1 | 200 | 250 | 48.5 | 44 | 16 | 15.7 | 15.85 | 0.0477 | 24.9 | 0.7276 | 0.9137 | 0.6052 | 0.191 | 14.7197 | 14.7187 |
| 1 | 250 | 300 | 44 | 41.5 | 15.7 | 15.3 | 15.5 | 0.0482 | 24.9 | 0.7597 | 0.9554 | 0.6322 | 0.1983 | 14.4406 | 14.4489 |
| 1 | 300 | 350 | 41.5 | 36.5 | 15.3 | 15 | 15.15 | 0.0488 | 24.9 | 0.7987 | 1.0036 | 0.6638 | 0.2067 | 14.1763 | 14.1891 |
| 1 | 350 | 400 | 36.5 | 35 | 15 | 14.6 | 14.8 | 0.0493 | 24.9 | 0.8445 | 1.0589 | 0.6996 | 0.2163 | 13.9242 | 13.9376 |
| 1 | 400 | 412 | 35 | 33.5 | 14.6 | 13.1 | 13.85 | 0.0508 | 24.9 | 0.9963 | 1.239 | 0.8236 | 0.25 | 13.2778 | 13.2819 |
| 2 | 0 | 50 | 105 | 69 | 19.5 | 17.6 | 18.55 | 0.0436 | 24.9 | 0.6245 | 0.7673 | 0.519 | 0.1674 | 17.3331 | 17.241 |
| 2 | 50 | 100 | 69 | 58 | 17.6 | 16.7 | 17.15 | 0.0457 | 24.9 | 0.6518 | 0.8155 | 0.5439 | 0.1733 | 15.8767 | 15.8516 |
| 2 | 100 | 150 | 58 | 51.5 | 16.7 | 16.1 | 16.4 | 0.0469 | 24.9 | 0.6884 | 0.8618 | 0.5731 | 0.1822 | 15.1861 | 15.1724 |
| 2 | 150 | 200 | 51.5 | 44.5 | 16.1 | 15.7 | 15.9 | 0.0476 | 24.9 | 0.7235 | 0.9082 | 0.6017 | 0.1901 | 14.7608 | 14.7583 |
| 2 | 200 | 250 | 44.5 | 42.5 | 15.7 | 15.3 | 15.5 | 0.0482 | 24.9 | 0.7597 | 0.9554 | 0.6322 | 0.1983 | 14.4406 | 14.4489 |
| 2 | 250 | 300 | 42.5 | 37 | 15.3 | 15.1 | 15.2 | 0.0487 | 24.9 | 0.7927 | 0.9963 | 0.659 | 0.2054 | 14.2133 | 14.2257 |
| 2 | 300 | 350 | 37 | 32.5 | 15.1 | 14.6 | 14.85 | 0.0492 | 24.9 | 0.8375 | 1.0506 | 0.6942 | 0.2148 | 13.9596 | 13.9731 |
| 2 | 350 | 388 | 32.5 | 31.5 | 14.6 | 12.9 | 13.75 | 0.0509 | 24.9 | 1.013 | 1.2591 | 0.839 | 0.2538 | 13.2106 | 13.2138 |
| 3 | 0 | 50 | 105 | 74 | 19.6 | 17.933 | 18.7665 | 0.0433 | 24.9 | 0.6238 | 0.7642 | 0.5188 | 0.1676 | 17.5731 | 17.4777 |
| 3 | 50 | 100 | 105 | 84.5 | 19.4 | 18.5066 | 18.9533 | 0.043 | 24.9 | 0.6238 | 0.763 | 0.519 | 0.1679 | 17.7827 | 17.6876 |
| 3 | 100 | 150 | 105 | 90 | 19.5 | 18.7712 | 19.1356 | 0.0427 | 24.9 | 0.6243 | 0.763 | 0.5194 | 0.1683 | 17.9892 | 17.8966 |
| 3 | 150 | 200 | 105 | 92 | 19.6 | 18.8621 | 19.2311 | 0.0426 | 24.9 | 0.6247 | 0.7634 | 0.5197 | 0.1686 | 18.0979 | 18.0074 |
| 3 | 200 | 250 | 105 | 93 | 19.5 | 18.9066 | 19.2033 | 0.0426 | 24.9 | 0.6246 | 0.7633 | 0.5196 | 0.1685 | 18.0663 | 17.9751 |
| 3 | 250 | 300 | 105 | 89 | 19.6 | 18.7247 | 19.1624 | 0.0427 | 24.9 | 0.6244 | 0.7631 | 0.5195 | 0.1684 | 18.0196 | 17.9276 |
| 3 | 300 | 350 | 105 | 91.5 | 19.5 | 18.8396 | 19.1698 | 0.0427 | 24.9 | 0.6244 | 0.7631 | 0.5195 | 0.1684 | 18.0281 | 17.9363 |
| 3 | 350 | 400 | 105 | 90.5 | 19.6 | 18.7942 | 19.1971 | 0.0426 | 24.9 | 0.6245 | 0.7633 | 0.5196 | 0.1685 | 18.0592 | 17.9679 |
| 3 | 400 | 450 | 105 | 92.5 | 19.5 | 18.8844 | 19.1922 | 0.0426 | 24.9 | 0.6245 | 0.7632 | 0.5196 | 0.1684 | 18.0536 | 17.9622 |
| 3 | 450 | 500 | 105 | 93 | 19.5 | 18.9066 | 19.2033 | 0.0426 | 24.9 | 0.6246 | 0.7633 | 0.5196 | 0.1685 | 18.0663 | 17.9751 |
| 3 | 500 | 550 | 105 | 91 | 19.6 | 18.817 | 19.2085 | 0.0426 | 24.9 | 0.6246 | 0.7633 | 0.5196 | 0.1685 | 18.0722 | 17.9812 |
| 3 | 550 | 600 | 105 | 94 | 19.4 | 18.9504 | 19.1752 | 0.0426 | 24.9 | 0.6244 | 0.7632 | 0.5195 | 0.1684 | 18.0343 | 17.9425 |
| 3 | 600 | 650 | 105 | 91 | 19.1 | 18.817 | 18.9585 | 0.043 | 24.9 | 0.6238 | 0.763 | 0.519 | 0.1679 | 17.7885 | 17.6935 |
| 3 | 650 | 655 | 105 | 93 | 18.3 | 18.9066 | 18.6033 | 0.0435 | 24.9 | 0.6243 | 0.7664 | 0.5188 | 0.1674 | 17.3919 | 17.2986 |
| Unit | Life h |   | Damage used up |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 412 |   | 2,044,228,151,602.83 |   | The loose trucks and the tight truck used up about the same damage. Loose bolts drop the frequency toward the 12 Hz peak in the rail, and that accounts for units 1 and 2 dying early. |   |   |   |   |   |   |   |   |   |   |
| 2 | 388 |   | 2,128,695,829,436.24 |   | That includes unit 2, the one welded by the new man. His welds cost nothing you can see in the numbers. |   |   |   |   |   |   |   |   |   |   |
| 3 | 655 |   | 2,322,357,293,007.23 |   | Unit 3: f1 was read after the re-torque, so the end-of-interval frequency is worked back from the torque found (Joint sheet line). |   |   |   |   |   |   |   |   |   |   |
| Design value (geometric mean) |   |   | 2,162,008,200,166.54 |   |   |   |   |   |   |   |   |   |   |   |   |
| Spread, highest / lowest |   |   | 1.1361 |   |   |   |   |   |   |   |   |   |   |   |   |
| Equivalent class at 2 million cycles, MPa |   |   | 102.63 |   | Published design class for this kind of weld end is 90 to 100 MPa (low side of scatter), so the answer is where it should be. |   |   |   |   |   |   |   |   |   |   |
| Re-torque every 250 h (the PM book idea), Rev A, standard box |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Damage used in the first 250 h, mean of units 1 and 2 |   |   | 1,029,989,699,785.77 |   |   |   |   |   |   |   |   |   |   |   |   |
| Life if every 250 h goes like the first one, YS-3 h |   |   | 524.764 |   | Measured ceiling: unit 3, done every 50 h, 655 h. And it does nothing for the crack at the plate. |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Joint**

| Joint: how bolt torque changes the stiffness, and what each joint should hold |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Units 1 and 2 front carriers, readings before any crack. |   |   |   |   |   |   |   |
| Unit | Hours | Upper bolts mean, ft-lb | f1, Hz | 1 / torque | Rail + joint give, mm/kN | Line fit |   |
| 1 | 0 | 105 | 19.6 | 0.0095 | 0.1056 | 0.1156 |   |
| 1 | 50 | 72.5 | 17.9 | 0.0138 | 0.1987 | 0.2023 |   |
| 1 | 100 | 62.5 | 17.1 | 0.016 | 0.2524 | 0.2471 |   |
| 1 | 150 | 55.5 | 16.4 | 0.018 | 0.3059 | 0.2881 |   |
| 1 | 200 | 48.5 | 16 | 0.0206 | 0.3397 | 0.3409 |   |
| 1 | 250 | 44 | 15.7 | 0.0227 | 0.3668 | 0.3837 |   |
| 1 | 300 | 41.5 | 15.3 | 0.0241 | 0.4054 | 0.4115 |   |
| 2 | 0 | 105 | 19.5 | 0.0095 | 0.1104 | 0.1156 |   |
| 2 | 50 | 69 | 17.6 | 0.0145 | 0.218 | 0.2165 |   |
| 2 | 100 | 58 | 16.7 | 0.0172 | 0.2822 | 0.2723 |   |
| 2 | 150 | 51.5 | 16.1 | 0.0194 | 0.3311 | 0.3165 |   |
| 2 | 200 | 44.5 | 15.7 | 0.0225 | 0.3668 | 0.3785 |   |
| 2 | 250 | 42.5 | 15.3 | 0.0235 | 0.4054 | 0.4 |   |
| Slope (J\_slope) | 20.3025 |   |   |   |   |   |   |
| Intercept (J\_icept) | -0.0777 |   |   |   |   |   |   |
| Correlation | 0.9948 |   |   |   |   |   |   |
| Bolt stretch against paint thickness |   |   |   |   |   |   |   |
|   | Old joint (measured) | Masked only (F1) | Long bolts only (F2) | Both (F1 + F2) |   |   | Basis |
| Plate, mm | 8 | 8 | 8 | 8 |   |   | Drawing |
| Rail web, mm | 7.9 | 7.9 | 7.9 | 7.9 |   |   | ES-2208 4.7 |
| Washers, two, mm | 4.8 | 4.8 | 7 | 7 |   |   | SAE flat 2.4 each, hardened 3.5 each (catalogue sizes, guess) |
| Spacer sleeve, mm | 0 | 0 | 25 | 25 |   |   | F2 |
| Grip, mm | 20.7 | 20.7 | 47.9 | 47.9 |   |   |   |
| Length that stretches, mm | 30.86 | 30.86 | 58.06 | 58.06 |   |   | Grip plus 0.4 diameter into head and nut |
| Clamp per bolt at 105 ft-lb dry, kN | 56.0469 | 56.0469 | 56.0469 | 56.0469 |   |   | Nut factor 0.20, dry |
| Bolt stretch, um | 92.2088 | 92.2088 | 173.482 | 173.482 |   |   | Tensile stress area 91.5 mm2 |
| Paint lost at plate faces, um | 75 | 25 | 75 | 25 |   |   | Test report Table 5. Masked: assumes all 25 um of primer is lost, cautious |
| Paint lost at rail faces, um | 23 | 23 | 23 | 23 |   |   | Test report Table 5. Rail keeps its paint |
| Share of the stretch lost | 1.0628 | 0.5206 | 0.5649 | 0.2767 |   |   | Old joint works out near zero clamp. Measured was 31 to 37 ft-lb at 400 h, so this method is on the cautious side |
| Upper bolt torque I use for a settled joint, ft-lb | 35 | 50.3414 | 45.6853 | 75.9479 |   |   | Old joint = measured. The other three are my estimate. Nobody has run these joints. |
| Unit 3 says paint is not the only thing: after 150 h, with the paint already squeezed out, the uppers still lost 11 to 16 ft-lb every 50 h on the short bolts. |   |   |   |   |   |   |   |
| A long bolt has about twice the stretch, so the same settling costs it about half as much clamp. That is why I want the masking and the long bolts together. |   |   |   |   |   |   |   |

**Sheet: Fit**

| Fit: space and bolt stack, recommended package |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev A gaps and minimums from ES-2208 Table 2. |   |   |   |   |   |   |
| Gap | Rev A, mm | Change, mm | Rev C, mm | Minimum, mm | OK? | How |
| Underside of arm to reservoir | 38 | 0 | 38 | 25 | yes | Tube is still 76 high, top face stays put. A 4x2 tube would take 25.4 and leave 12.6. |
| Forward face of front arm to fuel hose | 44 | -12.7 | 31.3 | 25 | yes | Tube is 25.4 wider, half each side |
| Outboard end of gusset to reservoir strap | 108 | -70 | 38 | 25 | yes | 230 gusset against 160 |
| Bolt stack, 1/2-13 x 2-3/4 |   |   |   |   |   |   |
| Bolt length under head, mm | 69.85 |   |   |   |   | 2-3/4 in |
| Hardened washer, mm | 3.5 |   |   |   |   | Catalogue middle, guess. 2.5 to 4.5 allowed, all still fit. |
| Sleeve, mm | 25 |   |   |   |   | F2 kit |
| Plate, mm | 8 |   |   |   |   | Drawing |
| Rail web, mm | 7.9 |   |   |   |   | ES-2208 4.7 |
| Flange locknut height, mm | 14.5 |   |   |   |   | Catalogue, guess |
| Flange bolt head height, mm | 10 |   |   |   |   | Catalogue, guess |
| Result | Sleeve outboard (use this) | Sleeve inboard (do not) |   | Minimum, mm |   | How |
| Reach past inboard face of rail web | 25.45 | 50.45 |   |   |   | Bolt length less everything outboard of that face |
| Fastener to harness and air lines | 36.55 | 11.55 |   | 25 |   | 62 mm today. Sleeve on the inboard side fails. |
| Fastener to back of module | 31.5 | 56.5 |   | 15 |   | 70 mm today |
| Thread past the nut | 7.45 | 7.45 |   | 3.9 |   | Two threads = 3.9 mm |
| Bolt center to tube side wall | 21.9 |   |   |   |   | Holes are 120 apart, tube is 76.2 wide |
| Sleeve edge to W1 weld toe, 27 OD sleeve, 3/16 weld | 3.64 |   |   | 1 |   | Sleeve OD is not on the quote. 27 max. Still clears with a 1/4 in W1 (2.0 mm). |
| Crush sleeve length, module bolts | 63 |   |   |   |   | Was 66 in the 3/16 wall tube. The old part will not go in the 1/4 wall tube. |

**Sheet: WhatIf**

| What if I am wrong? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Recommended package, same engine as the Ride sheet. Change the yellow cells. Last line is yours to play with. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Change | Box kg | G MPa/kN | Carrier mm/kN | Upper bolts ft-lb | Extra give mm/kN | First mode Hz | Damping | MPa per g | CG g rms BB | CR | BC | HL | Cycles/s BB | CR |
| Base, reefer, joint settled |   | 174 | 7.3 | 0.315 | 75.9479 | 0 | 16.9855 | 0.042 | 12.3248 | 0.6788 | 0.8497 | 0.5669 | 0.1809 | 15.787 | 15.7679 |
| FE stress 15% low | G x 1.15 | 174 | 8.395 | 0.315 | 75.9479 | 0 | 16.9855 | 0.042 | 14.1736 | 0.6788 | 0.8497 | 0.5669 | 0.1809 | 15.787 | 15.7679 |
| Damping 3% instead of 4.2% |   | 174 | 7.3 | 0.315 | 75.9479 | 0 | 16.9855 | 0.03 | 12.3248 | 0.765 | 0.9591 | 0.6408 | 0.2056 | 16.026 | 16.0151 |
| Bolts settle to 55 instead |   | 174 | 7.3 | 0.315 | 55 | 0 | 15.4941 | 0.042 | 12.3248 | 0.8001 | 1.0077 | 0.6661 | 0.2095 | 14.5185 | 14.529 |
| Rail softer, +0.08 mm/kN |   | 174 | 7.3 | 0.315 | 75.9479 | 0.08 | 15.7806 | 0.042 | 12.3248 | 0.7683 | 0.9662 | 0.6391 | 0.2022 | 14.7452 | 14.7474 |
| Rail stiffer, -0.08 mm/kN |   | 174 | 7.3 | 0.315 | 75.9479 | -0.08 | 18.5167 | 0.042 | 12.3248 | 0.633 | 0.7777 | 0.5259 | 0.1697 | 17.3271 | 17.2363 |
| Weakest of the three test carriers |   | 174 | 7.3 | 0.315 | 75.9479 | 0 | 16.9855 | 0.042 | 12.3248 | 0.6788 | 0.8497 | 0.5669 | 0.1809 | 15.787 | 15.7679 |
| Two wrong at once: stress 15% low and damping 3% |   | 174 | 8.395 | 0.315 | 75.9479 | 0 | 16.9855 | 0.03 | 14.1736 | 0.765 | 0.9591 | 0.6408 | 0.2056 | 16.026 | 16.0151 |
| All of the bad ones at once |   | 174 | 8.395 | 0.315 | 55 | 0.08 | 14.5632 | 0.03 | 14.1736 | 1.0915 | 1.3708 | 0.8988 | 0.2782 | 13.9833 | 13.9983 |
| Base, standard box, joint settled |   | 141 | 7.3 | 0.315 | 75.9479 | 0 | 18.8688 | 0.042 | 9.9874 | 0.6294 | 0.77 | 0.5236 | 0.1694 | 17.7082 | 17.613 |
| All of the bad ones at once, standard box |   | 141 | 8.395 | 0.315 | 55 | 0.08 | 16.1779 | 0.03 | 11.4855 | 0.8281 | 1.0376 | 0.6874 | 0.2209 | 15.2927 | 15.2839 |
| Rev C with the OLD joint, reefer |   | 174 | 7.3 | 0.315 | 35 | 0 | 13.3458 | 0.042 | 12.3248 | 1.2025 | 1.4919 | 1.0062 | 0.3 | 12.9896 | 12.9914 |
| Torque where the reefer box just makes 2,500 h |   | 174 | 7.3 | 0.315 | 52 | 0 | 15.229 | 0.042 | 12.3248 | 0.8348 | 1.0509 | 0.6945 | 0.2172 | 14.3171 | 14.3312 |
| Pads on Rev A, standard box (H1) | 14 Hz, 8% | 141 | 18.2 | 0.362 | 105 | 0.9166 | 11.3923 | 0.08 | 24.9 | 0.8437 | 1.0446 | 0.7056 | 0.2098 | 11.6079 | 11.6012 |
| Pads on Rev A, reefer box (H1) | 14 Hz, 8% | 174 | 18.2 | 0.362 | 105 | 0.9166 | 10.2552 | 0.08 | 30.7277 | 0.6564 | 0.8177 | 0.548 | 0.1651 | 10.8638 | 10.8463 |
| TIG dress Rev A gusset end, standard box (D2) | stress / 1.3 | 141 | 14 | 0.362 | 105 | 0 | 19.6 | 0.042 | 19.1538 | 0.6272 | 0.7671 | 0.5213 | 0.1697 | 18.5218 | 18.4406 |
| TIG dress Rev A gusset end, reefer box (D2) | stress / 1.3 | 174 | 14 | 0.362 | 105 | 0 | 17.6438 | 0.042 | 23.6367 | 0.6519 | 0.8135 | 0.5425 | 0.1737 | 16.4218 | 16.3782 |
| YOUR CASE | type here | 174 | 7.3 | 0.315 | 76 | 0 | 16.9886 | 0.042 | 12.3248 | 0.6786 | 0.8495 | 0.5668 | 0.1808 | 15.7899 | 15.7707 |
| TIG: published practice credits about 1.3 on stress for a properly dressed weld end. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pads: vendor says 14 Hz on a rigid base with 141 kg, so pad give = 1/(141 x (2 pi 14)^2). Put that on a real arm and rail and the box lands at about 11 Hz, on the 12 Hz rail peak. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirement is 2,500 h projected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gulfgate**

| Gulfgate HT-60 carriers, May 2026, with where each crack is and who to look at first |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet by S. Tidwell. Columns G to K are mine, the rest is his. Lock counts are from May, so I rolled them forward to June 25. B = at the plate, G = gusset end. |   |   |   |   |   |   |   |   |   |   |   |
| Yard no. | VIN (last 6) | In service | Engine h | Locks | What they found | Crack at (B / G) | Locks per month | Locks by 6/25/26, estimated | Chance of a plate crack in next 3 months | Inspect | Upper bolts, ft-lb |
| YT-301 | 417201 | 2021-12-03 | 14189 | 91830 | Front bracket, tube cracked at plate both sides, not the bottom | B | 1725.5 | 91830 | parked | parked, replace | 32 / 42 |
| YT-302 | 417212 | 2021-12-25 | 17691 | 93301 | No cracks seen | - | 1783.97 | 96289.9 | 0.0686 | 1 before next shift |   |
| YT-303 | 417219 | 2022-03-05 | 16805 | 88048 | No cracks seen | - | 1759.8 | 90938.6 | 0.0575 | 1 before next shift |   |
| YT-304 | 417224 | 2022-03-26 | 15283 | 96057 | No cracks seen | - | 1940.26 | 98925.3 | 0.0807 | 1 before next shift | 68 / 79 |
| YT-305 | 417233 | 2022-04-26 | 15562 | 101390 | No cracks seen | - | 2098.1 | 104836 | 0.1028 | 1 before next shift |   |
| YT-306 | 417235 | 2022-06-19 | 13318 | 80070 | No cracks seen | - | 1722.5 | 83012.5 | 0.0434 | 1 before next shift |   |
| YT-307 | 417246 | 2022-07-15 | 17579 | 98605 | No cracks seen | - | 2137.85 | 101204 | 0.0951 | 1 before next shift | 48 / 45 |
| YT-308 | 417249 | 2022-08-19 | 14412 | 84310 | Front bracket cracked across the bottom of tube out at the end of the gusset | G | 1882.9 | 84310 | parked | parked, replace | 44 / 37 |
| YT-309 | 417261 | 2022-08-14 | 14291 | 90774 | No cracks seen | - | 2028.75 | 94039.7 | 0.0734 | 1 before next shift |   |
| YT-310 | 417265 | 2022-09-22 | 16273 | 104023 | No cracks seen | - | 2371.88 | 106906 | 0.1231 | 1 before next shift | 35 / 34 |
| YT-311 | 417273 | 2022-10-06 | 14149 | 82753 | No cracks seen | - | 1918.51 | 85589.2 | 0.0531 | 1 before next shift |   |
| YT-312 | 417278 | 2022-10-24 | 15697 | 85446 | No cracks seen | - | 2005.38 | 88278.8 | 0.0608 | 1 before next shift |   |
| YT-313 | 417289 | 2022-11-26 | 11991 | 77402 | No cracks seen | - | 1877.38 | 80609.1 | 0.0438 | 1 before next shift | 37 / 36 |
| YT-314 | 417297 | 2023-01-05 | 12752 | 74751 | No cracks seen | - | 1872.77 | 77950.2 | 0.0397 | 1 before next shift |   |
| YT-315 | 417300 | 2023-02-07 | 11119 | 72145 | No cracks seen | - | 1842.36 | 74687 | 0.0346 | 1 before next shift |   |
| YT-316 | 417306 | 2023-03-13 | 10719 | 69495 | No cracks seen | - | 1837.9 | 72453.5 | 0.0316 | 1 before next shift | 40 / 50 |
| YT-317 | 417313 | 2023-05-02 | 13825 | 77450 | Crack in the weld where tube meets frame plate, fwd side, 1-1/4 in. Front bracket | B | 2118.22 | 77450 | parked | parked, replace | 42 / 47 |
| YT-318 | 417319 | 2023-06-09 | 12459 | 66802 | No cracks seen | - | 1902.2 | 69489.1 | 0.0292 | 1 before next shift |   |
| YT-319 | 417329 | 2023-07-25 | 10954 | 64132 | No cracks seen | - | 1921.44 | 67288.1 | 0.0269 | 1 before next shift | 43 / 32 |
| YT-320 | 417334 | 2023-08-17 | 9260 | 56190 | No cracks seen | - | 1712.14 | 58664.8 | 0.016 | 2 within two weeks |   |
| YT-321 | 417346 | 2023-08-27 | 9374 | 58822 | No cracks seen | - | 1825.22 | 61940 | 0.0201 | 1 before next shift |   |
| YT-322 | 417349 | 2023-09-11 | 9551 | 61240 | LH front bracket. Crack at the frame plate, runs up the forward side of the square tube, about 2 in | B | 1911.94 | 61240 | parked | parked, replace | 49 / 35 |
| YT-323 | 417357 | 2023-11-15 | 11785 | 68910 | Front bracket broke half way round at the plate, started on aft side wall of tube by the look of it. Strapped and towed in | B | 2322.95 | 68910 | parked | parked, replace | 41 / 44 |
| YT-324 | 417367 | 2023-12-03 | 9630 | 61507 | No cracks seen | - | 2084.94 | 64041.3 | 0.0257 | 1 before next shift |   |
| YT-325 | 417372 | 2023-12-18 | 8420 | 53560 | No cracks seen | - | 1873.98 | 56638.2 | 0.0161 | 2 within two weeks | 37 / 31 |
| YT-326 | 417378 | 2024-05-10 | 7017 | 42989 | No cracks seen | - | 1782.81 | 45448.9 | 0.0081 | 2 within two weeks |   |
| YT-327 | 417385 | 2024-07-21 | 7341 | 45540 | No cracks seen | - | 2100.36 | 48576 | 0.0119 | 2 within two weeks |   |
| YT-328 | 417391 | 2024-07-26 | 8371 | 50861 | No cracks seen | - | 2367.29 | 54360.6 | 0.0188 | 2 within two weeks | 33 / 35 |
| YT-329 | 417399 | 2024-08-17 | 7720 | 48223 | No cracks seen | - | 2311.67 | 51412.6 | 0.0156 | 2 within two weeks |   |
| YT-330 | 417403 | 2024-08-31 | 6572 | 40261 | No cracks seen | - | 1999.26 | 43544.9 | 0.0083 | 3 next PM |   |
| YT-331 | 417416 | 2024-09-11 | 6942 | 37539 | No cracks seen | - | 1876.33 | 40189.5 | 0.0061 | 3 next PM | 43 / 44 |
| YT-332 | 417418 | 2024-11-06 | 5174 | 32239 | No cracks seen | - | 1758.7 | 34434.5 | 0.0037 | 3 next PM | 72 / 70 |
| YT-333 | 417430 | 2025-01-12 | 5898 | 34945 | No cracks seen | - | 2184.24 | 37958.7 | 0.0063 | 3 next PM |   |
| YT-334 | 417432 | 2025-02-25 | 4166 | 26943 | No cracks seen | - | 1859.74 | 29631.2 | 0.0026 | 3 next PM | 46 / 45 |
| YT-335 | 417441 | 2025-03-05 | 4627 | 29608 | No cracks seen | - | 2115.65 | 33152.6 | 0.0042 | 3 next PM |   |
| YT-336 | 417449 | 2025-06-14 | 4626 | 24390 | No cracks seen | - | 2243 | 27705.9 | 0.0028 | 3 next PM |   |
| YT-337 | 417458 | 2025-07-21 | 4060 | 21686 | No cracks seen | - | 2193.1 | 24423.8 | 0.0019 | 3 next PM | 45 / 38 |
| YT-338 | 417461 | 2025-08-02 | 3249 | 19076 | No cracks seen | - | 2009.25 | 21584.3 | 0.0012 | 3 next PM |   |
|   |   |   |   |   | Uncracked, 60,000 locks or more by now |   | 18 |   |   |   |   |
|   |   |   |   |   | Uncracked, 45,000 to 60,000 |   | 6 |   |   |   |   |
|   |   |   |   |   | Rest |   | 9 |   |   |   |   |
|   |   |   |   |   | Plate cracks to expect in the next 3 months if all 33 run |   | 1.1338 |   |   |   |   |
|   |   |   |   |   | Fleet locks per month, mean |   | 1981.06 |   |   |   |   |

**Sheet: PSD**

| Rail PSD at the front carrier, unit 3, g^2/Hz |   |   |   |   |
|---|---|---|---|---|
| BVT-26-0417\_rail\_PSD.csv. 0.25 Hz steps. BB Belgian block, CR crane-rail crossings, BC broken concrete, HL haul loop. |   |   |   |   |
| Hz | BB | CR | BC | HL |
| 1 | 0 | 0 | 0 | 0 |
| 1.25 | 0 | 0 | 0 | 0 |
| 1.5 | 0 | 0 | 0 | 0 |
| 1.75 | 0.0001 | 0.0001 | 0 | 0 |
| 2 | 0.0001 | 0.0001 | 0.0001 | 0 |
| 2.25 | 0.0001 | 0.0002 | 0.0001 | 0 |
| 2.5 | 0.0002 | 0.0003 | 0.0001 | 0 |
| 2.75 | 0.0003 | 0.0004 | 0.0002 | 0 |
| 3 | 0.0003 | 0.0004 | 0.0002 | 0 |
| 3.25 | 0.0004 | 0.0006 | 0.0002 | 0 |
| 3.5 | 0.0004 | 0.0006 | 0.0003 | 0 |
| 3.75 | 0.0005 | 0.0007 | 0.0003 | 0 |
| 4 | 0.0005 | 0.0007 | 0.0003 | 0 |
| 4.25 | 0.0005 | 0.0008 | 0.0004 | 0 |
| 4.5 | 0.0006 | 0.0009 | 0.0004 | 0.0001 |
| 4.75 | 0.0006 | 0.0009 | 0.0004 | 0.0001 |
| 5 | 0.0006 | 0.0009 | 0.0004 | 0.0001 |
| 5.25 | 0.0006 | 0.001 | 0.0005 | 0.0001 |
| 5.5 | 0.0007 | 0.0011 | 0.0005 | 0.0001 |
| 5.75 | 0.0007 | 0.0011 | 0.0005 | 0.0001 |
| 6 | 0.0007 | 0.0011 | 0.0005 | 0.0001 |
| 6.25 | 0.0007 | 0.0012 | 0.0005 | 0.0001 |
| 6.5 | 0.0008 | 0.0013 | 0.0006 | 0.0001 |
| 6.75 | 0.0008 | 0.0014 | 0.0006 | 0.0001 |
| 7 | 0.0008 | 0.0015 | 0.0007 | 0.0001 |
| 7.25 | 0.0009 | 0.0016 | 0.0007 | 0.0001 |
| 7.5 | 0.001 | 0.0017 | 0.0007 | 0.0001 |
| 7.75 | 0.001 | 0.0018 | 0.0008 | 0.0001 |
| 8 | 0.0011 | 0.002 | 0.0008 | 0.0001 |
| 8.25 | 0.0013 | 0.0022 | 0.0009 | 0.0001 |
| 8.5 | 0.0016 | 0.0026 | 0.0011 | 0.0001 |
| 8.75 | 0.0017 | 0.0029 | 0.0012 | 0.0001 |
| 9 | 0.0019 | 0.0032 | 0.0013 | 0.0001 |
| 9.25 | 0.0023 | 0.0037 | 0.0016 | 0.0002 |
| 9.5 | 0.0027 | 0.0042 | 0.0019 | 0.0002 |
| 9.75 | 0.0031 | 0.0047 | 0.0022 | 0.0002 |
| 10 | 0.0038 | 0.0057 | 0.0027 | 0.0002 |
| 10.25 | 0.0047 | 0.0072 | 0.0031 | 0.0003 |
| 10.5 | 0.0053 | 0.0087 | 0.0037 | 0.0003 |
| 10.75 | 0.0062 | 0.0101 | 0.0045 | 0.0004 |
| 11 | 0.0076 | 0.0116 | 0.0053 | 0.0005 |
| 11.25 | 0.0091 | 0.0132 | 0.0061 | 0.0005 |
| 11.5 | 0.0101 | 0.0147 | 0.0068 | 0.0006 |
| 11.75 | 0.0103 | 0.016 | 0.0075 | 0.0006 |
| 12 | 0.0103 | 0.0162 | 0.0075 | 0.0006 |
| 12.25 | 0.0099 | 0.0157 | 0.007 | 0.0006 |
| 12.5 | 0.0092 | 0.0145 | 0.0065 | 0.0006 |
| 12.75 | 0.0087 | 0.0125 | 0.0062 | 0.0005 |
| 13 | 0.0077 | 0.0113 | 0.0057 | 0.0005 |
| 13.25 | 0.0065 | 0.0104 | 0.0048 | 0.0004 |
| 13.5 | 0.0056 | 0.0088 | 0.0038 | 0.0004 |
| 13.75 | 0.0048 | 0.0072 | 0.0029 | 0.0003 |
| 14 | 0.0039 | 0.0061 | 0.0024 | 0.0002 |
| 14.25 | 0.0033 | 0.0051 | 0.0021 | 0.0002 |
| 14.5 | 0.0027 | 0.0043 | 0.0018 | 0.0002 |
| 14.75 | 0.0022 | 0.0037 | 0.0016 | 0.0002 |
| 15 | 0.002 | 0.0032 | 0.0014 | 0.0001 |

… (180 more rows in the original file)
