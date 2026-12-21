# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 75\_series\_blank\_dimensions.pdf

[Open the file](inputs/75_series_blank_dimensions.pdf) · PDF, 13 KB

```
1.500 DIA
C150  CONCHO 1-1/2 RD  (REV B)
NS .050, domed .10 high. Screw post on back.
1.000 DIA
C100  CONCHO 1 RD  (REV B)
NS .050, domed .07 high. Screw post on back.
1.560
.820
1.300
.600
.240 tongue rest
.200
R .250 x 4
B075  BUCKLE FRAME, 3/4 STRAP  (REV D)
NS .090. Opening corners R .060. Front bar (tongue rest) shown down.
Heel bar and tongue added at assembly.
1.120
1.020 between bend lines
.380
K075  KEEPER FACE, 3/4 STRAP  (REV A)
NS .040. Face only shown; engraved flat, legs fold back at bend lines.
.800
1.600
.850
.270
.300 DIA screw head clearance
Hole .140 DIA, on centreline
R .903, both sides, tangent to side
T075  STRAP TIP, 3/4 STRAP  (REV C)
NS .050. Hangs point down. Rev B had two rivet holes.
Strawberry Range Silver & Bit Co.
75 series headstall blanks
TITLE
2:1 on 11 x 17. Dimensions in inches, +/- .005
SCALE
18% nickel silver (NS)
MATL
75-000  Rev F   03/12/2025   drawn E. Le
DWG
datum 0,0
keep-out
bend line
```

## 75\_series\_blanks.dxf

[Open the file](inputs/75_series_blanks.dxf) · CAD drawing (DXF), 19 KB

```
Drawing with 35 objects on the layers 0, Defpoints, BLANK, HOLE, KEEPOUT, BEND, DATUM, NOTES
Text in the drawing:
C150  CONCHO 1-1/2 RD  REV B
NS .050  DOMED .10  SCREW POST ON BACK
C100  CONCHO 1 RD  REV B
NS .050  DOMED .07  SCREW POST ON BACK
B075  BUCKLE FRAME 3/4 STRAP  REV D
NS .090  TONGUE REST ON FRONT BAR (SHOWN DOWN)
HEEL BAR + TONGUE ADDED AT ASSY
K075  KEEPER FACE 3/4 STRAP  REV A
NS .040  FACE ONLY SHOWN, ENGRAVE FLAT
LEGS FOLD BACK AT BEND LINES
T075  STRAP TIP 3/4 STRAP  REV C
NS .050  ONE .140 HOLE, WAS 2 RIVETS ON REV B
STRAWBERRY RANGE SILVER & BIT CO.   75 SERIES HEADSTALL BLANKS   FULL SIZE, INCHES
DATUM CROSS = 0,0 FOR EACH PIECE
```

## ES-04\_engraving\_files\_and\_proofs.docx

[Open the file](inputs/ES-04_engraving_files_and_proofs.docx) · Word document, 39 KB

#### ES-04 Engraving files and proofs

Rev E, 09/22/2025. B. Tanaka. Applies to the CNC engraver, flat and low-domed work in nickel silver, sterling overlay and brass. All dimensions in inches.

##### 1. Files

- One DXF per piece. Where the lettering changes through a run, one DXF for each version.

- Name: work order, blank code, then the lettering if it varies. Example: 25-1163-K075-SENIOR.dxf. Use a hyphen for a space in the lettering.

- Full size, inches, piece in the position shown on the blank drawing, with the datum cross of the blank at 0,0.

- The controller reads LINE, ARC, CIRCLE and LWPOLYLINE only. Convert splines, ellipses and text to polylines, chord error .001 or better. No blocks, hatch entities or live text.

- Close every closed shape. No doubled lines; the machine cuts them twice.

##### 2. Layers and tools

The controller picks the tool by layer name.

| **Layer** | **Colour** | **Tool**         | **Cut width** | **Feed, in/min** | **Use**                                                  |
|-----------|------------|------------------|---------------|------------------|----------------------------------------------------------|
| BORDER    | 1 red      | T2, 90° V cutter | .012          | 20               | Rope edge, border and ring lines                         |
| SCROLL    | 3 green    | T2, 90° V cutter | .012          | 20               | Leaf, stem and flower outlines                           |
| SHADE     | 5 blue     | T1, diamond drag | .006          | 40               | Background shade, veins, petal lines                     |
| LETTER    | 6 magenta  | T1, diamond drag | .006          | 40               | Lettering and brands, outline and fill                   |
| BLANK     | 8 grey     | none             |               |                  | Blank outline, holes, keep-outs, for reference. Not cut. |

##### 3. Clearances

- Measured to the centre of the cut.

- No cut closer than .045 to the edge of the blank, to the edge of an opening, or to a bend line.

- Nothing inside a keep-out: tongue rests, screw head clearances.

- Side by side T2 cuts: .020 apart or more. Side by side T1 cuts: .010 or more, except solid fill. Closer than that the burr folds over and the metal looks torn.

- Lines may run into one another, as a vein into a stem or a leaf into its tip. They do not cross.

##### 4. Rope edge

- Outer rim line .045 in from the edge of the blank, inner rim line .105 in, following the outline of the blank.

- Strands slant between the two rim lines, all leaning the same way right round the piece. Do not mirror the rope.

- Strand pitch .050, measured along the middle of the band. Adjust between .045 and .055 to get a whole number of strands, evenly spaced, so the rope closes with no short or fat strand.

##### 5. Scroll and leaf

- Leaves grow out of a stem and curl; no loose leaves floating in the field. Stem and leaf outlines are on SCROLL, with veins on SHADE.

- Round pieces: the scroll repeats a whole number of times around the centre. Buckles and tips: the scroll mirrors left to right about the centreline.

- Carry the scroll around buckle corners. Do not stop it at the corner and start again.

- Background shade is parallel lines in one direction, .010 to .016 apart, stopping .008 or more short of the leaf outlines and border lines.

- Fill the field evenly. Leaves should take up more of it than the background does.

##### 6. Lettering and brands

- Capitals, upright serif, outlined. Cap height .100 or more. No stem thinner than .015. No scripts.

- Keep lettering .025 or more from a border line.

- Solid fill is parallel lines .005 to .006 apart inside the outline. Leave the counters open.

- Customer brands are scaled evenly from the customer's art and never redrawn.

##### 7. Machine time

- Cutting time = length cut at the feed for that layer + 0.5 second for each lift. Count one lift for each separate line or polyline.

- Fill and shade lines joined end to end as one polyline count as one lift. The joining moves have to stay inside the area being filled or shaded.

##### 8. Proof sheet

- One PDF, letter size, as many pages as it takes. Each piece shown actual size and again at 2x or larger, marked with the scale.

- Show every version of the lettering.

- Blank outline in grey, cuts in black at their true width, so the customer sees what the piece will look like.

- Title block: our name, customer, work order, piece codes and names, metal, quantity, date and revision. Spelling of all lettering written out in plain type. Lines for approval signature and date.

## Kaplan\_order\_email.eml

[Open the file](inputs/Kaplan_order_email.eml) · email, 37 KB

```
From: Janice Kaplan <jkaplan@silviesriverstockhorse.org>
To: Kwame Stone <kstone@strawberryrangesilver.com>
Date: Wed, 08 Apr 2026 19:22:00 -0700
Subject: Year-end award headstalls - silver for six

Hello Kwame,

The board met last night and said yes to your quote, so please go ahead with six sets of headstall silver for our 2026 year-end awards. Each set is the buckle, keeper and tip plus four conchos, two big and two small, the same as you showed me at the shop.

Here is what we settled on for the engraving:

- Rope edge and leaf scroll, the good old-fashioned western look. Leaves, please, and not a lot of flowers. Clyde's words were "it should look like it came off a saddle and not a wedding cake."
- The club brand, Rafter SR, in the middle of the big conchos. I have attached the art from our trailer decals. The brand is recorded, so please do not let anyone restyle it or stretch it.
- A wild rose on the small conchos. It is on our banner. Just the one, five petals, with leaves around it.
- The year, 2026, on the tip.
- The class on the keeper. The six classes are Open, Non Pro, Limited, Novice, Two Rein and Youth. All capitals is fine. Non Pro and Two Rein are two words each, no hyphen. Last time our other supplier made the long names tiny and the short ones huge, and it looked odd when the winners stood side by side, so please keep the letters one size.

We like the background dark behind the leaves, as on the sample buckle you had on the counter.

No winners' names on anything, as we will not know them until May 30.

I would like to see a drawing before you cut anything. Clyde Matthews (our president) and I both sign off on it. A PDF I can print at home is best, and please show the pieces at their real size as well as blown up, because my eyes are not what they were.

The awards supper is Saturday, June 13. The saddler needs the silver about ten days before that.

Thank you,
Janice Kaplan
Awards chair, Silvies River Stock Horse Club

[Attachments: rafter_SR_brand.dxf]
```

## WO\_26-0417.pdf

[Open the file](inputs/WO_26-0417.pdf) · PDF, 4 KB

```
Strawberry Range Silver & Bit Co.
South Main Street, Prairie City, Oregon 97869
WORK ORDER 26-0417
Opened 04/14/2026 by K. Stone
Customer
Silvies River Stock Horse Club, Seneca, OR
Contact
Janice Kaplan, awards chair
Job
2026 year-end award headstall silver, 6 sets
Cust. ref
Email of 04/08/2026
Proof to cust.
Mon 04/20/2026
On engraver
Mon 05/04/2026 (E. Le)
Ship
Fri 05/29/2026, to saddler
Event
Sat 06/13/2026
Pieces
Ln
Code
Description
Per
set
Total
Engraving
1
C150
Concho 1-1/2 rd, NS, domed
2
12
Rope edge. Club brand, .480 tall, centred in a plain round field .760 dia with
a single ring line around it. Leaf scroll in the band between ring and rope.
2
C100
Concho 1 rd, NS, domed
2
12
Rope edge. One five-petal wild rose centred, leaves out from behind it to fill
to the rope. No lettering.
3
B075
Buckle frame, 3/4 strap, NS
1
6
Rope edge at the outside. Plain line around the opening, broken at the
tongue rest. Leaf scroll on all four bars. No lettering.
4
K075
Keeper, 3/4 strap, NS
1
6
One single-line border, no rope. Class name, one keeper each: OPEN,
NON PRO, LIMITED, NOVICE, TWO REIN, YOUTH. All six at the same
cap height. Leaf sprig either side of the name where there is room.
5
T075
Strap tip, 3/4 strap, NS
1
6
Rope edge. 2026 below the screw, .140 cap height, reading across with the
point down. Leaf scroll from there to the point.
Engraving notes
1. All engraving from computer files on the CNC engraver. No hand work quoted.
2. Darkened background: shade behind the scroll and leaves on C150, C100, B075 and T075 so that the leaves stand bright. No
shade in the brand field, behind 2026, or on K075.
3. Brand, class names and 2026 filled solid.
4. Same leaf and same rope on every piece; the set is sold as matching.
5. Blanks are 75 series stock, dwg 75-000.
6. Machine time quoted for engraving: 5.0 hours for the whole order (42 pieces), cutting time only, per Standard ES-04 section 7.
Loading is quoted separately.
Routing
Op
Operation
By
Due
Hrs quoted
Done
10
Pull / blank stock. Dome C150, C100
Shop
04/24
3.0
20
Engraving design, files and proof
C. Dominguez
04/20
7.0
30
Customer sign-off on proof
K. Stone
04/27
40
Engrave
E. Le
05/08
5.0 + load 2.5
50
Fold keepers; buckle heel bars and tongues
Shop
05/13
4.0
60
Blacken cuts, relieve, polish
Shop
05/20
5.0
70
Screw posts, inspect, bag by class
D. Hudson
05/27
2.0
Sets are bagged by class: one keeper name per bag. Saddler is supplying and stitching the headstalls; no leather on this order.
```

## rafter\_SR\_brand.dxf

[Open the file](inputs/rafter_SR_brand.dxf) · CAD drawing (DXF), 25 KB

```
Drawing with 6 objects on the layers 0, Defpoints, BRAND, NOTES
Text in the drawing:
RAFTER SR  SILVIES RIVER STOCK HORSE CLUB
ART HEIGHT 3.000  HOLD PROPORTIONS
```
