# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Boudreaux\_look\_of\_the\_pages.eml

[Open the file](inputs/Boudreaux_look_of_the_pages.eml) · email, 1 KB

```
From: Julie Boudreaux <jboudreaux@bluffstreetauctions.com>
To: Crystal Hill <chill@bluffstreetauctions.com>
Cc: Samuel King <sking@bluffstreetauctions.com>
Date: Tue, 12 May 2026 15:22:41 -0500
Subject: 118 - look of the pages

Hi Crystal,

Went through the contact sheet with my coffee. These are SO good. The melon one should be on the tote bag.

My list is on the third tab of Samuel's workbook. Two bigger things:

1. The paper all looks yellow and a bit dingy. In the spring poster catalogue everything sat on lovely clean white and it really popped. Can we get the paper on these to that same clean white? Say 250/250/248 or thereabouts.

2. 208 and 209 are side by side on page 16 and the reds don't match at all. Can 209 be brought up to 208? I sampled the banner on last year's online listing for this label and got R196 G30 B42, so let's use that for both.

Printer wants the files Friday the 29th and the catalogue mails June 5. I'm out Thursday and Friday (graduation!!) but otherwise around.

Julie

Julie Boudreaux
Marketing Manager
Bluff Street Auction Galleries, Kansas City, MO
```

## CS-24\_SN0417\_reference.txt

[Open the file](inputs/CS-24_SN0417_reference.txt) · text, 1 KB

```
CGATS.17
ORIGINATOR	"Bluff Street Auction Galleries / Imaging"
DESCRIPTOR	"CS-24 reflection strip, serial 0417"
INSTRUMENTATION	"Spectrophotometer, 45/0, 4 mm aperture"
MEASUREMENT_SOURCE	"Illumination=D50	ObserverAngle=2degree	WhiteBase=Abs	Filter=No"
CREATED	"2026-02-17"
# Row 1 of strip, left to right: N01-N12.  Row 2, left to right: C01-C12.
# Mean of 3 readings per patch. Next check due 08/2026. A.R.
NUMBER_OF_FIELDS	5
BEGIN_DATA_FORMAT
SAMPLE_ID	SAMPLE_NAME	LAB_L	LAB_A	LAB_B
END_DATA_FORMAT
NUMBER_OF_SETS	24
BEGIN_DATA
N01	"White"	95.45	-0.26	0.97
N02	"Gray 1"	89.56	-0.28	0.37
N03	"Gray 2"	81.97	-0.27	0.42
N04	"Gray 3"	73.98	-0.21	0.52
N05	"Gray 4"	66.43	0.03	0.34
N06	"Gray 5"	58.18	-0.22	0.45
N07	"Gray 6"	50.15	-0.16	0.54
N08	"Gray 7"	41.69	0.33	0.15
N09	"Gray 8"	34.04	-0.19	0.56
N10	"Gray 9"	26.44	-0.38	0.44
N11	"Gray 10"	19.36	0.01	0.80
N12	"Black"	13.14	-0.10	0.57
C01	"Red"	40.76	50.22	27.92
C02	"Green"	52.99	-35.41	28.75
C03	"Blue"	29.96	13.54	-45.03
C04	"Cyan"	50.43	-22.34	-23.70
C05	"Magenta"	50.13	45.60	-13.70
C06	"Yellow"	80.22	1.30	72.84
C07	"Light skin"	66.16	15.54	18.73
C08	"Dark skin"	38.08	12.37	13.74
C09	"Foliage"	43.36	-12.80	20.19
C10	"Sky"	50.60	-2.44	-21.48
C11	"Orange"	61.53	31.72	54.70
C12	"Purple"	30.58	21.34	-21.30
END_DATA
```

## PlateRoom\_load\_sheets\_v3.2.pdf

[Open the file](inputs/PlateRoom_load_sheets_v3.2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
PlateRoom load sheets 3.2
Page 1
PlateRoom: image load sheets
Imaging and Catalogue Production, Bluff Street Auction Galleries. Layout version 3.2, October 2025. Questions to Samuel
King.
PlateRoom keeps one record per lot image and builds the finished picture from it: it finds the item on the raw scan, turns it
upright, crops, sets the color, and repairs the marks it is told about. Records are loaded from two comma-separated files
per sale, with one header row each and column names exactly as below.
1. The finished frame
The frame is the whole item with every edge showing, plus 3 mm of the white board on all four sides, measured from the
furthest edge of the paper on each side. The item is turned so that its printing reads upright and level. Items are never cut
out or given a drop-in background.
2. S118_FRAMES.csv, one row per lot
Column
What goes in it
lot
Lot number
scan_file
Raw scan file name
cx_mm, cy_mm
Center of the frame on the raw scan, in mm, measured from the lower left corner of the scan: x to the
right, y up. One decimal.
w_mm, h_mm
Width and height of the finished frame in mm at the item’s actual size, upright, including the 3 mm of
board. One decimal.
rot_deg
Degrees the scan has to be turned clockwise, about the center of the frame, to bring the item upright.
Negative for counterclockwise. One decimal.
scale_pct
Printed size as a percentage of actual size
r_black, r_gamma, r_white
Red channel levels. Black and white are raw scan values 0–255, whole numbers. Gamma to two
decimals, 0.50–2.00.
g_black, g_gamma, g_white
Green, same
b_black, b_gamma, b_white
Blue, same
out_file
Finished file name: S118_0201.tif for lot 201, and so on
For each channel, finished = 255 × ((raw − black) ÷ (white − black)) 1 ÷ gamma, clipped to 0–255. There is one set of levels
per lot. Raw and finished are both sRGB.
3. S118_SPOTS.csv, one row per repair
Column
What goes in it
lot
Lot number
seq
1, 2, 3 … within the lot
shape
SPOT (round) or LINE (straight, round ends)
x1_mm, y1_mm
SPOT: center. LINE: one end. In mm from the upper left corner of the upright finished frame, x to the
right, y down, always at actual size whatever scale_pct says. One decimal.
x2_mm, y2_mm
LINE: other end. Leave empty for SPOT.
width_mm
Diameter of the SPOT or thickness of the LINE. One decimal, 0.3 or more.
PlateRoom rebuilds everything inside a SPOT or LINE from what surrounds it, so keep them tight. Follow a curved mark
with several short LINEs. Marks under 0.2 mm do not print and need no row. Anything inside the frame counts, the white
border included.

--- page 2 of 2 ---
PlateRoom load sheets 3.2
Page 2
4. Finished files
TIFF, 8-bit RGB, flattened, LZW or uncompressed, sRGB profile embedded, 300 ppi at printed size. Pixel width = w_mm ×
scale_pct ÷ 100 ÷ 25.4 × 300, rounded; the same for height. No sharpening; that is done at the printer, who also makes the
CMYK conversion.
5. What the rows look like (sale 112)
lot,scan_file,cx_mm,cy_mm,w_mm,h_mm,rot_deg,scale_pct,r_black,r_gamma,r_white,g_black,g_gamma,g_white,b_black,b_ga
mma,b_white,out_file
87,S112_BedD_raw.jpg,61.4,202.7,96.0,71.5,-0.6,100,9,1.04,247,8,1.02,246,11,0.97,241,S112_0087.tif
lot,seq,shape,x1_mm,y1_mm,x2_mm,y2_mm,width_mm
87,1,SPOT,14.2,33.8,,,0.8
87,2,LINE,51.0,9.6,53.3,11.1,0.4
```

## S118\_BedA\_raw.jpg

[Open the file](inputs/S118_BedA_raw.jpg) · picture, 1.5 MB

Picture, 2550 x 3510 pixels (1,516 KB).

## S118\_BedB\_raw.jpg

[Open the file](inputs/S118_BedB_raw.jpg) · picture, 1.5 MB

Picture, 2550 x 3510 pixels (1,511 KB).

## S118\_BedC\_raw.jpg

[Open the file](inputs/S118_BedC_raw.jpg) · picture, 1.3 MB

Picture, 2550 x 3510 pixels (1,335 KB).

## S118\_catalogue\_copy\_condition.docx

[Open the file](inputs/S118_catalogue_copy_condition.docx) · Word document, 39 KB

#### Seed, Soil & Rail: Western Paper Ephemera

Thursday, June 25, 2026, 10 a.m., Kansas City. Section one, lots 201–216. Catalogue copy with condition reports. Dimensions are width by height in millimeters, to the nearest millimeter. “JC” is Jerry Carlson, “CG” is Christina Gray. Condition printed below each lot in the catalogue is what the bidder relies on, so please do not edit it without asking me.

**201** SEED PACKET. “Radish, Early Scarlet Globe.” Harker Seed Co., Topeka, c. 1915. Chromolithographed front panel, unfolded. 60 × 100 mm.

**Condition:** Foxing, seven small brown spots at lower left across the soil and into the caption below. Otherwise bright.

*Examined: In hand, JC, 5 May Estimate: \$40–60*

**202** SEED PACKET. “Sunflower, Mammoth Russian.” Harker Seed Co., Topeka, c. 1915. From the same salesman’s sample book as the preceding lot. 60 × 100 mm.

**Condition:** One horizontal fold at center with slight loss of color along it.

*Examined: In hand, JC, 5 May Estimate: \$50–75*

**203** SEED PACKET. “Tomato, Improved Stone.” Osage Seed House, Kansas City, c. 1920. Ten-cent size. 58 × 99 mm.

**Condition:** Upper right corner chipped with loss into the green border. Light toning at edges.

*Examined: In hand, JC, 5 May Estimate: \$30–45*

**204** TRADE CARD. “Kaw Valley Onion Sets.” L. M. Dunnaway & Sons, Lawrence, c. 1908. 58 × 99 mm.

**Condition:** Closed tear at left edge, about 6 mm. Two short dark fibers in the paper stock, as made, one at the left below the bulbs and one at the lower right just above the blue panel.

*Examined: In hand, JC, 5 May Estimate: \$45–65*

**205** FRUIT LABEL. “Moonrise Brand Melons.” Ott Bros., c. 1928. Interstate Litho. Co. Night scene in seven colors. 113 × 78 mm.

**Condition:** Trimmed slightly out of square. Pale fiber inclusion in the paper, in the sky between title and moon.

*Examined: From scan, JC, 12 May. Dimensions from consignor’s list. Estimate: \$80–120*

**206** LUGGAGE LABEL. Hotel Baltusrol, Kansas City, c. 1930. Circular. 54 × 54 mm.

**Condition:** Old glue stain at lower right edge showing through to the face.

*Examined: In hand, CG, 6 May Estimate: \$25–40*

**207** BAGGAGE TAG. “Prairie Limited,” Kansas City to Denver, c. 1912. Stiff manila card. 58 × 104 mm.

**Condition:** Rust ring around the eyelet. Contemporary pencil name and number, “J. Vogt — 114,” on the NAME line; Vogt appears in the line’s 1914 employee roll.

*Examined: In hand, JC, 5 May Estimate: \$70–100*

**208** VEGETABLE LABEL. “Prairie Queen Sweet Corn.” Growers’ Co-operative, Sedalia, c. 1925. Full margins. 64 × 102 mm.

**Condition:** Closed tear at right edge, about 9 mm, into the image. Reds strong and fresh.

*Examined: In hand, JC, 6 May Estimate: \$90–130*

**209** VEGETABLE LABEL. “Prairie Queen Sweet Corn.” Another example, trimmed close to the black border. 59 × 97 mm.

**Condition:** Pinhole below the title. Reds faded by light; other colors good.

*Examined: In hand, JC, 6 May Estimate: \$30–45*

**210** FRUIT LABEL. “Flint Hills Fancy Jonathans.” Wathena Apple Growers, c. 1926. 112 × 75 mm.

**Condition:** Printing hickey, a pale ring in the sky at right, as made. Very good.

*Examined: In hand, CG, 6 May Estimate: \$60–90*

**211** FEED LABEL. “Red Comb Scratch Feed.” Waldo Milling Co., Kansas City, c. 1922. 74 × 86 mm.

**Condition:** Light even toning. Near fine.

*Examined: In hand, CG, 6 May Estimate: \$75–100*

**212** SEED PACKET. “Beet, Detroit Dark Red.” Harker Seed Co., Topeka, c. 1915. 60 × 101 mm.

**Condition:** Surface rub with loss of ink on the center-left leaf.

*Examined: In hand, JC, 5 May Estimate: \$35–50*

**213** CAN LABEL. “Blue River Early June Peas.” Blue River Canning Co., Raytown. Interstate Litho. Co. Two printings are known from the same artwork, told apart only by the stock number at lower right: No. 447 (c. 1911) and No. 487 (c. 1919). 117 × 76 mm.

**Condition:** Vertical crease left of center, flattened.

*Examined: From scan, JC, 12 May. Dimensions from consignor’s list. Estimate: \$60–90*

**214** LUGGAGE LABEL. Hotel Tremaine, Colorado Springs, c. 1934. Die-cut shield. 60 × 77 mm.

**Condition:** Diagonal crease across the upper right corner.

*Examined: In hand, CG, 6 May Estimate: \$30–45*

**215** RAILROAD TIME TABLE COVER. Missouri & High Plains Railway, corrected to June 4, 1922. Cover only. 74 × 106 mm.

**Condition:** Rust mark from a paper clip at the top edge. One tiny abrasion in the wheat to the right of the track.

*Examined: In hand, JC, 6 May Estimate: \$55–80*

**216** UNITED STATES. Postage due, 2¢ red brown, block of four. Unused, full original gum, never cancelled. From the desk of the station agent at Olathe, Kansas, with the preceding lot. 44 × 51 mm.

**Condition:** One pulled perforation at right, upper stamp.

*Examined: In hand, JC, 7 May Estimate: \$110–150*

## S118\_plate\_workbook.xlsx

[Open the file](inputs/S118_plate_workbook.xlsx) · Excel workbook, 37 KB

**Sheet: Bed map**

| Sale 118 - bed map |   |   |   |   |
|---|---|---|---|---|
| Positions read left to right, top row then bottom row, with the strip at the top.   A.R. 11 May |   |   |   |   |
| Position | Lot | Item | Scan file | Remarks |
| A1 | 201 | Radish seed packet, Harker | S118\_BedA\_raw.jpg |   |
| A2 | 202 | Sunflower seed packet, Harker | S118\_BedA\_raw.jpg |   |
| A3 | 203 | Tomato seed packet, Osage | S118\_BedA\_raw.jpg |   |
| A4 | 204 | Kaw Valley onion trade card | S118\_BedA\_raw.jpg |   |
| A5 | 205 | Moonrise melon label | S118\_BedA\_raw.jpg | lies on its left side |
| A6 | 206 | Hotel Baltusrol luggage label | S118\_BedA\_raw.jpg |   |
| B1 | 207 | Prairie Limited baggage tag | S118\_BedB\_raw.jpg | string removed, in envelope with tag |
| B2 | 209 | Prairie Queen corn label, 2nd example | S118\_BedB\_raw.jpg |   |
| B3 | 208 | Prairie Queen corn label | S118\_BedB\_raw.jpg |   |
| B4 | 210 | Flint Hills apple label | S118\_BedB\_raw.jpg |   |
| B5 | 211 | Red Comb feed label | S118\_BedB\_raw.jpg |   |
| C1 | 212 | Beet seed packet, Harker | S118\_BedC\_raw.jpg |   |
| C2 | 213 | Blue River peas can label | S118\_BedC\_raw.jpg |   |
| C3 | 214 | Hotel Tremaine luggage label | S118\_BedC\_raw.jpg |   |
| C4 | 215 | M. &amp; H.P. Ry. time tables | S118\_BedC\_raw.jpg |   |
| C5 | 216 | Postage due block of four | S118\_BedC\_raw.jpg | tongs only, back in its glassine after |

**Sheet: Placement**

| Sale 118 - placement, pp. 14-21 |   |   |   |   |   |
|---|---|---|---|---|---|
| Printed line at the foot of every page: "All lots illustrated actual size."   S.K. rev 2, 12 May |   |   |   |   |   |
| Page | Order on page | Lot | Item | Scale % | Remarks |
| 14 | 1 | 201 | Radish seed packet, Harker | 100 |   |
| 14 | 2 | 202 | Sunflower seed packet, Harker | 100 |   |
| 14 | 3 | 203 | Tomato seed packet, Osage | 100 |   |
| 15 | 1 | 212 | Beet seed packet, Harker | 100 |   |
| 15 | 2 | 204 | Kaw Valley onion trade card | 100 |   |
| 16 | 1 | 208 | Prairie Queen corn label | 100 |   |
| 16 | 2 | 209 | Prairie Queen corn label, 2nd example | 100 |   |
| 17 | 1 | 205 | Moonrise melon label | 100 | across both columns |
| 17 | 2 | 210 | Flint Hills apple label | 100 | across both columns |
| 18 | 1 | 213 | Blue River peas can label | 100 | across both columns |
| 18 | 2 | 211 | Red Comb feed label | 100 |   |
| 19 | 1 | 206 | Hotel Baltusrol luggage label | 100 |   |
| 19 | 2 | 214 | Hotel Tremaine luggage label | 100 |   |
| 20 | 1 | 207 | Prairie Limited baggage tag | 100 |   |
| 20 | 2 | 215 | M. &amp; H.P. Ry. time tables | 100 |   |
| 21 | 1 | 216 | Postage due block of four | 100 | sits under the Olathe text |

**Sheet: Clean-up list**

| Sale 118 - clean-up list from contact sheet |   |   |
|---|---|---|
| J. Boudreaux, 12 May. Not exhaustive! Just what jumped out at me. |   |   |
| Lot | What I see | What I would like |
| 201 | brown freckles in the soil, bottom left | clean off |
| 201 | dark fleck on the right-hand radish | remove |
| 202 | white line straight across the middle | remove |
| 202 | couple of specks in the sky, left | remove |
| 202 | faint pink line top to bottom, right side. I think I see it on some others too | remove wherever it is |
| 203 | top right corner is missing | build the corner back, the border is simple enough |
| 203 | squiggle on the right-hand tomato | remove |
| 204 | three little hairs round the bottom of the onions | remove all three |
| 205 | loopy thread between the title and the moon | remove |
| 207 | pencil scribble on the NAME line | remove, it looks like somebody used it as a notepad |
| 207 | two specks near the word NAME | remove |
| 209 | little hole under the title and a dark fly-looking thing next to it | fill / remove both |
| 209 | reds are washed out next to 208 | match to 208, see my email for the red |
| 210 | donut shape in the sky, right | remove |
| 210 | gray blob in the sky, left | remove |
| 211 | brown splotch above SCRATCH FEED | remove |
| 212 | white scuff on the leaf | remove |
| 213 | white line down the middle | remove |
| 213 | gray fuzz sitting on the number, bottom right | clear it and retype the number. 447 I think? |
| 214 | line across the top right corner | remove |
| 215 | rusty paper clip mark at the top | remove |
| 215 | two little white flecks in the wheat | remove both |
| 216 | specks on the stamps | remove |
| 216 | nibble out of the right edge | square it up |

## S118\_scan\_log.txt

[Open the file](inputs/S118_scan_log.txt) · text, 1 KB

```
BLUFF STREET AUCTION GALLERIES - IMAGING ROOM
Flatbed log, sale 118 (Seed, Soil & Rail)               Operator: Abigail Ramirez
Mon 11 May 2026

Scanner      A4 flatbed, reflective, lid lined with white board (board reads L* 97.2  a* -0.3  b* 1.0)
Settings     300 ppi, 24-bit, output space sRGB, all auto correction OFF, dust removal OFF, sharpening OFF
Target       CS-24 strip s/n 0417 on every sheet
Glass        last cleaned Thu 7 May

Lamp on 8:02

file                   start   end    lots  remarks
S118_BedA_raw.jpg      8:03    8:11   6     strip at the head. 205 only fits sideways
S118_BedB_raw.jpg      8:34    8:42   5     strip at the head
S118_BedC_raw.jpg      8:55    9:03   5     loaded from the far end (hinge side is tight), then turned 180 in the
                                            scan software before saving so it reads right way up like the others

Carriage travels from the head of the bed to the foot.
Originals back to the vault 9:40, signed C. Gray.  Lamp off 9:05.
JPEG copies saved 11 May for the desk. Masters are the same pixels, TIFF, on the imaging drive.
```
