# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## T-101\_RevD.dxf

[Open the file](output/T-101_RevD.dxf) · CAD drawing (DXF), 455 KB

```
Drawing with 863 objects on the layers 0, Defpoints, A-GRID, A-COLS, A-WALL, A-WALL-FIRE, A-DOOR, A-AREA-IDEN, M-EQPT, M-EQPT-IDEN, M-COAT, E-CTRY-480V, T-CTRY-CNTR, T-CTRY-EDGE, T-CTRY-FITG, T-CTRY-IDEN, T-SLEV, T-DEVC, T-CABL-DROP, T-CABL-RISR, T-ENCL-PROP, T-ENCL-ALTN, T-ENCL-MAIN, T-FIBR-BKBN, G-ANNO-NOTE, G-ANNO-TTLB, G-ANNO-REVS, G-ANNO-VPRT
Text in the drawing:
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
A
B
C
D
E
F
G
H
J
K
L
PLANT OFFICES
MDF 107
WARPING & YARN STORE
WEAVE ROOM
DYE HOUSE & SLASHING
FINISHING (TENTER FRAMES 1-2)
COATING ROOM
INSPECTION & PACKING
FINISHED GOODS / DOCKS
LAB
2-HR FIRE WALL FW-1
2-HR FIRE WALL FW-2
TENTER FRAME 2
TENTER FRAME 1
480V FEEDER TRAY CT-480-1  BOE 23'-0"
480V FEEDER TRAY CT-480-2  BOE 23'-0"
480V FEEDER TRAY CT-480-3  BOE 23'-0"
FB-02
FB-09
FB-03
FB-10
FB-11
FB-07
COATER LINE KB-2210 (BY OTHERS)
PER VENDOR DWG KB-2210-GA-001 REV B, 2026-04-29
HAZARDOUS: CLASS I, DIV. 2, GROUP D, 0 TO 13'-1" AFF
HATCHED. NO ENCLOSURES OR CABLE. DIV. 1 INSIDE HOOD
D
D
D
D
E-01 DELETED
D
E-05 DELETED
D
E-07 DELETED
D
E-09 DELETED
D
E-12 DELETED
D
D
D
D
```

## T-101\_RevD.pdf

[Open the file](output/T-101_RevD.pdf) · PDF, 1.0 MB

1 drawn or scanned page (1,072 KB).

## T-101\_RevD\_Memo.docx

[Open the file](output/T-101_RevD_Memo.docx) · Word document, 38 KB

**Golden Grove Technical Fabrics**

**To:** Martha Morales, Director of IT

**From:** Yasmin Pruitt, Network Architect

**Date:** May 15, 2026

**Subject:** GG-IT-2609: build six network enclosures in July, for \$292,235

**Build six enclosures, not eight.** An enclosure is the locked cabinet of network switches that plant devices plug into. Six cost **\$292,235** installed. The consultant's plan costs \$361,235 at the same prices, so this saves \$69,000 (19%). It connects all 136 devices on Malia Ford's schedule, meets our cabling standard and can be built in the July 3 to 12 shutdown.

#### Why not four

Four does not work with what Facilities can build in July. A network cable has a maximum length, and heat shortens it. The overhead trays near the tenter frames reach 120 °F and more, which cuts the limit from 295 feet to about 261. With four enclosures, the backup cables to two tenter controls would be 281 and 286 feet. We cannot leave them out: a tenter that loses its link stops with fabric in the oven. I tested every possible set of four, and none passes. The best set of five still fails on one of the same two cables.

| **Design**                   | **Enclosures** | **Installed cost**                   | **Can it be built in July?**                                                                                                |
|------------------------------|----------------|--------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| Consultant's plan, as issued | 8              | \$361,235                            | No. 33 cables switch trays where nothing joins the trays, and one enclosure is inside the new coater's solvent hazard zone. |
| **Recommended**              | **6**          | **\$292,235**                        | **Yes.**                                                                                                                    |
| Four, with two tray ties     | 4              | \$227,769                            | No. Two tenter backup cables are too long.                                                                                  |
| Four, with three tray ties   | 4              | \$232,183 plus any extra for riggers | Only with outside riggers.                                                                                                  |

#### What would make four work

A tray tie is a short vertical link that lets cable pass between two trays that cross at different heights. Roger Franklin's crew can build two in July. Four enclosures need a third. With it, every cable is within its limit and the cost falls by \$60,052, less whatever outside riggers charge above our normal \$4,800 for a tie.

#### Decisions needed

- **Roger Franklin, by May 22:** can outside riggers build a third tie, near column F-10, between July 3 and 12, and what is their firm price?

- **Kathleen Weaver, by May 29:** if Roger has a firm yes and that tie costs less than \$64,852 in all, approve the riggers and I will reissue the drawing for four. If not, six goes ahead as drawn.

- **Roger Franklin, before cable is pulled:** confirm that 132 old cables run through fire wall sleeve S-4. The four new cables fill it. If there is even one more old cable, we need another sleeve, at \$2,650.

The dates are my proposal. Work need not wait for them: four of the six enclosures, both July ties and the new wall sleeve are the same in either design. Hold only enclosures E-02 and E-03 off the order until May 29.

Drawing T-101 Rev D shows every device, and the workbook gives the route, length and margin of every cable.

## T-101\_RevD\_Optimization.xlsx

[Open the file](output/T-101_RevD_Optimization.xlsx) · Excel workbook, 66 KB

**Sheet: Summary**

| T-101 Rev D optimization |   |
|---|---|
| GG-IT-2609  Plant network renewal  15 May 2026  Golden Grove Technical Fabrics |   |
| Result |   |
| Recommended design | Six enclosures (E-02, E-03, E-04, E-06, E-10, E-11), two tray ties, one added sleeve |
| Cost of Rev D | 292235 |
| Cost of Rev C as issued | 361235 |
| Saving | 68999.7 |
| Saving, share of Rev C | 0.191 |
| Drops connected | 227 |
| Devices connected | 136 |
| Drops within their length limit | 227 |
| Tightest drop, ft in hand | 8.3268 |
| Tightest drop | TP-01-B to E-10 |
| Fullest enclosure, drops (limit 76) | 60 |
| Fullest tray (limit 50%) | 0.1393 |
| Fullest sleeve (limit 40%) | 0.3979 |
| Four enclosures |   |
| Works in July with two ties? | No. The closest four leaves two tenter backup links over their length limit because the finishing trays are at 120 and 122 °F. |
| What would make it work | A third tray tie, T-02/T-06 near grid F-10. Facilities cannot build it in July without outside riggers. |
| Cost with a third tie at \$4,800 | 232183 |
| Would save against Rev D | 60052.2 |
| Sheets |   |
| Drops | One row per drop: enclosure, route, length, limit, in hand, cost |
| Fiber | The six backbone runs |
| Enclosures | Loads, types, and why each unused location was passed over |
| Pathway fill | Every tray, tie and sleeve |
| Cost | Rev D against Rev C, line by line |
| Designs tried | Thirteen designs, priced, with the reason each lost |
| Four enclosures | The proof, run by run |
| Rev C check | The 33 Rev C runs that cannot be built as drawn |
| Basis | Prices, limits, sources and how the rules were read |

**Sheet: Drops**

| Every drop on T-101 Rev D |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 227 drops on 136 devices. Lengths measured on the drawing per NET-014 section 6. Feet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drop | Device | Description | Area | Homing | Enclosure | Route (trays and changes) | Riser, plan | Riser, up | Along trays | Level changes | Drop, plan | Drop, down | Slack | Installed length | Hottest tray on route |
| AP-01-1 | AP-01 | Wireless access point | Warping | Single | E-03 | T-02 | 8 | 7.5 | 190 | 0 | 9 | 2 | 12 | 228.5 | T-02 |
| AP-01-2 | AP-01 | Wireless access point | Warping | Single | E-03 | T-02 | 8 | 7.5 | 190 | 0 | 9 | 2 | 12 | 228.5 | T-02 |
| AP-02-1 | AP-02 | Wireless access point | Warping | Single | E-04 | T-04 &gt; T-03 | 10 | 7.5 | 101 | 0 | 7 | 2 | 12 | 139.5 | T-04 |
| AP-02-2 | AP-02 | Wireless access point | Warping | Single | E-04 | T-04 &gt; T-03 | 10 | 7.5 | 101 | 0 | 7 | 2 | 12 | 139.5 | T-04 |
| AP-03-1 | AP-03 | Wireless access point | Warping | Single | MDF | T-01 &gt; T-03 | 10 | 7.5 | 116 | 0 | 10 | 2 | 12 | 157.5 | T-03 |
| AP-03-2 | AP-03 | Wireless access point | Warping | Single | MDF | T-01 &gt; T-03 | 10 | 7.5 | 116 | 0 | 10 | 2 | 12 | 157.5 | T-03 |
| AP-04-1 | AP-04 | Wireless access point | Warping | Single | E-04 | T-04 | 10 | 7.5 | 97 | 0 | 4 | 2 | 12 | 132.5 | T-04 |
| AP-04-2 | AP-04 | Wireless access point | Warping | Single | E-04 | T-04 | 10 | 7.5 | 97 | 0 | 4 | 2 | 12 | 132.5 | T-04 |
| CM-01-1 | CM-01 | Camera | Warping | Single | E-03 | T-02 | 8 | 7.5 | 194 | 0 | 7 | 3 | 12 | 231.5 | T-02 |
| CM-02-1 | CM-02 | Camera | Warping | Single | E-04 | T-04 &gt; T-03 | 10 | 7.5 | 65 | 0 | 7 | 3 | 12 | 104.5 | T-04 |
| CM-03-1 | CM-03 | Camera | Warping | Single | E-04 | T-04 &gt; T-03 | 10 | 7.5 | 139 | 0 | 12 | 3 | 12 | 183.5 | T-04 |
| CM-04-1 | CM-04 | Camera | Warping | Single | MDF | T-01 &gt; T-03 | 10 | 7.5 | 83 | 0 | 12 | 3 | 12 | 127.5 | T-03 |
| OS-01-1 | OS-01 | Operator station | Warping | Single | E-04 | T-04 &gt; T-03 | 10 | 7.5 | 89 | 0 | 12 | 10 | 12 | 140.5 | T-04 |
| OS-01-2 | OS-01 | Operator station | Warping | Single | E-04 | T-04 &gt; T-03 | 10 | 7.5 | 89 | 0 | 12 | 10 | 12 | 140.5 | T-04 |
| OS-02-1 | OS-02 | Operator station | Warping | Single | E-04 | T-04 &gt; T-03 | 10 | 7.5 | 125 | 0 | 4 | 10 | 12 | 168.5 | T-04 |
| OS-02-2 | OS-02 | Operator station | Warping | Single | E-04 | T-04 &gt; T-03 | 10 | 7.5 | 125 | 0 | 4 | 10 | 12 | 168.5 | T-04 |
| OS-03-1 | OS-03 | Operator station | Warping | Single | MDF | T-01 &gt; T-03 | 10 | 7.5 | 133 | 0 | 6 | 10 | 12 | 178.5 | T-03 |
| OS-03-2 | OS-03 | Operator station | Warping | Single | MDF | T-01 &gt; T-03 | 10 | 7.5 | 133 | 0 | 6 | 10 | 12 | 178.5 | T-03 |
| OS-04-1 | OS-04 | Operator station | Warping | Single | MDF | T-01 &gt; T-03 | 10 | 7.5 | 101 | 0 | 16 | 10 | 12 | 156.5 | T-03 |
| OS-04-2 | OS-04 | Operator station | Warping | Single | MDF | T-01 &gt; T-03 | 10 | 7.5 | 101 | 0 | 16 | 10 | 12 | 156.5 | T-03 |
| PR-01-1 | PR-01 | Label printer | Warping | Single | E-04 | T-04 &gt; T-03 | 10 | 7.5 | 79 | 0 | 4 | 10 | 12 | 122.5 | T-04 |
| PR-02-1 | PR-02 | Label printer | Warping | Single | E-04 | T-04 | 10 | 7.5 | 101 | 0 | 14 | 10 | 12 | 154.5 | T-04 |
| AP-05-1 | AP-05 | Wireless access point | Weave room | Single | E-02 | T-01 | 8 | 7.5 | 32 | 0 | 10 | 2 | 12 | 71.5 | T-01 |
| AP-05-2 | AP-05 | Wireless access point | Weave room | Single | E-02 | T-01 | 8 | 7.5 | 32 | 0 | 10 | 2 | 12 | 71.5 | T-01 |
| AP-06-1 | AP-06 | Wireless access point | Weave room | Single | E-02 | T-01 | 8 | 7.5 | 68 | 0 | 16 | 2 | 12 | 113.5 | T-01 |
| AP-06-2 | AP-06 | Wireless access point | Weave room | Single | E-02 | T-01 | 8 | 7.5 | 68 | 0 | 16 | 2 | 12 | 113.5 | T-01 |
| AP-07-1 | AP-07 | Wireless access point | Weave room | Single | E-06 | T-06 &gt; T-01 | 6 | 10.5 | 26 | 3 | 4 | 2 | 12 | 63.5 | T-06 |
| AP-07-2 | AP-07 | Wireless access point | Weave room | Single | E-06 | T-06 &gt; T-01 | 6 | 10.5 | 26 | 3 | 4 | 2 | 12 | 63.5 | T-06 |
| AP-08-1 | AP-08 | Wireless access point | Weave room | Single | E-03 | T-02 | 8 | 7.5 | 88 | 0 | 7 | 2 | 12 | 124.5 | T-02 |
| AP-08-2 | AP-08 | Wireless access point | Weave room | Single | E-03 | T-02 | 8 | 7.5 | 88 | 0 | 7 | 2 | 12 | 124.5 | T-02 |
| AP-09-1 | AP-09 | Wireless access point | Weave room | Single | E-03 | T-02 | 8 | 7.5 | 24 | 0 | 14 | 2 | 12 | 67.5 | T-02 |
| AP-09-2 | AP-09 | Wireless access point | Weave room | Single | E-03 | T-02 | 8 | 7.5 | 24 | 0 | 14 | 2 | 12 | 67.5 | T-02 |
| AP-10-1 | AP-10 | Wireless access point | Weave room | Single | E-02 | T-01 &gt; TT-1 &gt; T-05 | 8 | 7.5 | 149 | 5.5 | 14 | 7.5 | 12 | 203.5 | T-05 |
| AP-10-2 | AP-10 | Wireless access point | Weave room | Single | E-02 | T-01 &gt; TT-1 &gt; T-05 | 8 | 7.5 | 149 | 5.5 | 14 | 7.5 | 12 | 203.5 | T-05 |
| AP-11-1 | AP-11 | Wireless access point | Weave room | Single | E-02 | T-01 &gt; TT-1 &gt; T-05 | 8 | 7.5 | 100 | 5.5 | 14 | 7.5 | 12 | 154.5 | T-05 |
| AP-11-2 | AP-11 | Wireless access point | Weave room | Single | E-02 | T-01 &gt; TT-1 &gt; T-05 | 8 | 7.5 | 100 | 5.5 | 14 | 7.5 | 12 | 154.5 | T-05 |
| AP-12-1 | AP-12 | Wireless access point | Weave room | Single | E-02 | T-01 &gt; TT-1 &gt; T-05 | 8 | 7.5 | 71 | 5.5 | 10 | 7.5 | 12 | 121.5 | T-05 |
| AP-12-2 | AP-12 | Wireless access point | Weave room | Single | E-02 | T-01 &gt; TT-1 &gt; T-05 | 8 | 7.5 | 71 | 5.5 | 10 | 7.5 | 12 | 121.5 | T-05 |
| AP-13-1 | AP-13 | Wireless access point | Weave room | Single | E-06 | T-06 | 6 | 10.5 | 72 | 0 | 4 | 5 | 12 | 109.5 | T-06 |
| AP-13-2 | AP-13 | Wireless access point | Weave room | Single | E-06 | T-06 | 6 | 10.5 | 72 | 0 | 4 | 5 | 12 | 109.5 | T-06 |
| AP-14-1 | AP-14 | Wireless access point | Weave room | Single | E-06 | T-06 | 6 | 10.5 | 13 | 0 | 16 | 5 | 12 | 62.5 | T-06 |
| AP-14-2 | AP-14 | Wireless access point | Weave room | Single | E-06 | T-06 | 6 | 10.5 | 13 | 0 | 16 | 5 | 12 | 62.5 | T-06 |
| CM-05-1 | CM-05 | Camera | Weave room | Single | E-02 | T-01 | 8 | 7.5 | 49 | 0 | 6 | 3 | 12 | 85.5 | T-01 |
| CM-06-1 | CM-06 | Camera | Weave room | Single | E-02 | T-01 | 8 | 7.5 | 40 | 0 | 16 | 3 | 12 | 86.5 | T-01 |
| CM-07-1 | CM-07 | Camera | Weave room | Single | E-06 | T-06 &gt; T-01 | 6 | 10.5 | 54 | 3 | 12 | 3 | 12 | 100.5 | T-06 |
| CM-08-1 | CM-08 | Camera | Weave room | Single | E-03 | T-02 | 8 | 7.5 | 115 | 0 | 9 | 3 | 12 | 154.5 | T-02 |
| CM-09-1 | CM-09 | Camera | Weave room | Single | E-03 | T-02 | 8 | 7.5 | 50 | 0 | 9 | 3 | 12 | 89.5 | T-02 |
| CM-10-1 | CM-10 | Camera | Weave room | Single | E-10 | T-08 &gt; S-2 &gt; T-02 | 8 | 7.5 | 55 | 0 | 10 | 3 | 12 | 95.5 | T-08 |
| CM-11-1 | CM-11 | Camera | Weave room | Single | E-06 | T-06 | 6 | 10.5 | 28 | 0 | 12 | 6 | 12 | 74.5 | T-06 |
| LG-01-A | LG-01 | Loom gateway | Weave room | A/B | E-02 | T-01 | 8 | 7.5 | 45 | 0 | 4 | 9 | 12 | 85.5 | T-01 |
| LG-01-B | LG-01 | Loom gateway | Weave room | A/B | MDF | T-01 | 10 | 7.5 | 58 | 0 | 4 | 9 | 12 | 100.5 | T-01 |
| LG-02-A | LG-02 | Loom gateway | Weave room | A/B | E-02 | T-01 | 8 | 7.5 | 9 | 0 | 6 | 9 | 12 | 51.5 | T-01 |
| LG-02-B | LG-02 | Loom gateway | Weave room | A/B | MDF | T-01 | 10 | 7.5 | 94 | 0 | 6 | 9 | 12 | 138.5 | T-01 |
| LG-03-A | LG-03 | Loom gateway | Weave room | A/B | E-02 | T-01 | 8 | 7.5 | 24 | 0 | 12 | 9 | 12 | 72.5 | T-01 |
| LG-03-B | LG-03 | Loom gateway | Weave room | A/B | MDF | T-01 | 10 | 7.5 | 127 | 0 | 12 | 9 | 12 | 177.5 | T-01 |
| LG-04-A | LG-04 | Loom gateway | Weave room | A/B | E-02 | T-01 | 8 | 7.5 | 82 | 0 | 4 | 9 | 12 | 122.5 | T-01 |
| LG-04-B | LG-04 | Loom gateway | Weave room | A/B | E-06 | T-06 &gt; T-01 | 6 | 10.5 | 76 | 3 | 4 | 9 | 12 | 120.5 | T-06 |

… (172 more rows and more columns in the original file)

**Sheet: Fiber**

| Backbone fiber on Rev D |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One 12-strand run from the MDF to each enclosure, measured the same way as the drops. |   |   |   |   |   |   |   |   |   |   |   |   |
| Fiber | To | Route | Riser at MDF, plan | Riser at MDF, up | Along trays | Level changes | Riser at enclosure, plan | Riser at enclosure, down | Slack | Installed length, ft | Fiber cost | Termination |
| FB-02 | E-02 | T-01 | 10 | 7.5 | 103 | 0 | 8 | 7.5 | 12 | 148 | 947.2 | 2300 |
| FB-09 | E-03 | T-01 &gt; T-03 &gt; T-02 | 10 | 7.5 | 297 | 0 | 8 | 7.5 | 12 | 342 | 2188.8 | 2300 |
| FB-03 | E-04 | T-01 &gt; T-03 &gt; T-04 | 10 | 7.5 | 309 | 0 | 10 | 7.5 | 12 | 356 | 2278.4 | 2300 |
| FB-10 | E-06 | T-01 &gt; T-06 | 10 | 7.5 | 261 | 3 | 6 | 10.5 | 12 | 310 | 1984 | 2300 |
| FB-11 | E-10 | T-01 &gt; T-03 &gt; T-02 &gt; S-2 &gt; T-08 | 10 | 7.5 | 444 | 0 | 8 | 7.5 | 12 | 489 | 3129.6 | 2300 |
| FB-07 | E-11 | T-01 &gt; S-1 &gt; T-07 &gt; S-3 &gt; T-11 &gt; T-10 | 10 | 7.5 | 555 | 0 | 8 | 7.5 | 12 | 600 | 3840 | 2300 |
| Total |   |   |   |   |   |   |   |   |   | 2245 | 14368 | 13800 |

**Sheet: Enclosures**

| Enclosures and the thirteen surveyed locations |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type follows NET-014 section 2. E-09 is ruled out by the coater builder's Rev B layout. |   |   |   |   |   |   |   |   |   |   |   |   |
| Location | Nearest grid | Rises to | Area | Lint | Washdown | Air temp, °F | Type required | On Rev D | Drops homed | Limit | Price | Why not used |
| E-01 | J-3 | T-03 | Warping | Yes | No | 80 | Type 2 | No |   |   |   | MDF and E-04 reach the same devices for less |
| E-02 | J-6 | T-01 | Weave room | Yes | No | 79 | Type 2 | Yes | 24 | 76 | 31800 |   |
| E-03 | F-8 | T-02 | Weave room | Yes | No | 80 | Type 2 | Yes | 18 | 76 | 31800 |   |
| E-04 | C-5 | T-04 | Dye house | No | Yes | 95 | Type 3 | Yes | 44 | 76 | 39600 |   |
| E-05 | C-10 | T-04 | Dye house | No | Yes | 96 | Type 3 | No |   |   |   | E-04 covers the whole dye house |
| E-06 | J-10 | T-06 | Weave room | Yes | No | 79 | Type 2 | Yes | 34 | 76 | 31800 |   |
| E-07 | J-14 | T-07 | Finishing | No | No | 112 | Type 3 | No |   |   |   | Type 3 at \$39,600. TT-2 lets E-06, E-10 and E-11 reach finishing |
| E-08 | J-14 | T-09 | Finishing | No | No | 114 | Type 3 | No |   |   |   | Type 3 at \$39,600. Same reason as E-07 |
| E-09 | E-14 | T-08 | Coating | No | No | 81 | Type 1 | No |   |   |   | NOT USABLE. Inside the Class I, Division 2 zone on KB-2210-GA-001 Rev B (29 April 2026). Rev C was drawn to Rev A, before the line moved 3,600 mm |
| E-10 | E-12 | T-08 | Coating | No | No | 80 | Type 1 | Yes | 36 | 76 | 27400 |   |
| E-11 | G-17 | T-10 | Inspection | No | No | 82 | Type 1 | Yes | 60 | 76 | 27400 |   |
| E-12 | D-17 | T-10 | Finished goods | No | No | 84 | Type 1 | No |   |   |   | E-11 reaches every dock device with 36 ft or more in hand |
| E-13 | E-7 | T-05 | Weave room | Yes | No | 80 | Type 2 | No |   |   |   | E-02 and E-03 cover the weave room for less |
| MDF | K-3 | T-01 | MDF 107 |   |   |   | Existing | Yes | 11 | 40 | 0 |   |
| Total |   |   |   |   |   |   |   |   | 227 |   | 189800 |   |

**Sheet: Pathway fill**

| Pathway fill on Rev D |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Trays are checked at their fullest section. Existing Cat 5e is counted because it stays until the renewal is accepted. |   |   |   |   |   |   |   |   |
| Tray | Existing Cat 5e | New Cat 6A at fullest section | New fiber at fullest section | Area used, sq in | Fill | Limit | Within limit | Fullest section, plan, ft from grid A/1 |
| T-01 | 131 | 11 | 6 | 6.6859 | 0.1393 | 0.5 | Yes | x 48 to 72 |
| T-02 | 104 | 14 | 2 | 5.1253 | 0.1068 | 0.5 | Yes | x 204 to 217 |
| T-03 | 66 | 8 | 3 | 3.532 | 0.0736 | 0.5 | Yes | y 221 to 280 |
| T-04 | 72 | 27 | 0 | 4.4594 | 0.0929 | 0.5 | Yes | x 125 to 130 |
| T-05 | 38 | 12 | 0 | 2.1998 | 0.0458 | 0.5 | Yes | y 251 to 280 |
| T-06 | 45 | 28 | 1 | 3.7439 | 0.078 | 0.5 | Yes | y 267 to 280 |
| T-07 | 127 | 17 | 1 | 5.969 | 0.1244 | 0.5 | Yes | x 320 to 324 |
| T-08 | 103 | 24 | 0 | 5.3798 | 0.1121 | 0.5 | Yes | x 364 to 378 |
| T-09 | 31 | 11 | 0 | 1.8773 | 0.0391 | 0.5 | Yes | y 152 to 177 |
| T-10 | 58 | 36 | 0 | 4.5663 | 0.0951 | 0.5 | Yes | y 152 to 189 |
| T-11 | 61 | 10 | 1 | 3.0944 | 0.0645 | 0.5 | Yes | x 494 to 512 |
| T-12 | 74 | 11 | 0 | 3.4384 | 0.0716 | 0.5 | Yes | x 512 to 520 |
| T-13 | 29 | 10 | 0 | 1.7363 | 0.0362 | 0.5 | Yes | x 512 to 525 |
| TT-1 | 0 | 14 | 0 | 0.9569 | 0.0199 | 0.5 | Yes | New tie |
| TT-2 | 0 | 5 | 0 | 0.3417 | 0.0071 | 0.5 | Yes | New tie |
| Fire wall sleeves |   |   |   |   |   |   |   |   |
| Sleeve | Existing Cat 5e | New Cat 6A | New fiber | Area used, sq in | Fill | Limit | Within limit | Remarks |
| S-1 existing | 124 | 0 | 0 | 4.5018 | 0.3536 | 0.4 | Yes | No new cable. Replace the cracked firestop putty |
| S-1 NEW | 0 | 17 | 1 | 1.3583 | 0.1067 | 0.4 | Yes | All new cable at S-1. Without this sleeve the existing one would be at 46% |
| S-2 existing | 98 | 5 | 1 | 4.096 | 0.3218 | 0.4 | Yes | No added sleeve needed |
| S-3 existing | 118 | 7 | 1 | 4.9588 | 0.3895 | 0.4 | Yes | No added sleeve needed |
| S-4 existing | 132 | 4 | 0 | 5.0657 | 0.3979 | 0.4 | Yes | Full. One more cable of any kind needs an added sleeve (\$2,650). Confirm the count of 132 before pulling |

**Sheet: Cost**

| Cost of Rev D against Rev C |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Current unit prices, NET-014 section 7 basis. No contingency. |   |   |   |   |   |   |   |   |
| Item | Unit | Unit price | Rev D quantity | Rev D cost | Rev C as issued, quantity | Rev C as issued, cost | Rev C made buildable, quantity | Rev C made buildable, cost |
| Enclosure Type 1 | EA | 27400 | 2 | 54800 | 3 | 82200 | 3 | 82200 |
| Enclosure Type 2 | EA | 31800 | 3 | 95400 | 2 | 63600 | 2 | 63600 |
| Enclosure Type 3 | EA | 39600 | 1 | 39600 | 3 | 118800 | 3 | 118800 |
| Backbone fiber | FT | 6.4 | 2245 | 14368 | 3394 | 21721.6 | 3394 | 21721.6 |
| Fiber termination and test | RUN | 2300 | 6 | 13800 | 8 | 18400 | 8 | 18400 |
| Cat 6A drops | FT | 1.95 | 31803.5 | 62016.8 | 28981 | 56512.9 | 29298.5 | 57132.1 |
| Added sleeves | EA | 2650 | 1 | 2650 | 0 | 0 | 2 | 5300 |
| Tray ties | EA | 4800 | 2 | 9600 | 0 | 0 | 4 | 19200 |
| Total |   |   |   | 292235 |   | 361235 |   | 386354 |
| Rev D saves |   |   |   |   |   | 68999.7 |   | 94118.9 |
| Saving as a share |   |   |   |   |   | 0.191 |   | 0.2436 |
| Rev C as issued: Tindall Pell's own lengths from Cable\_Schedule\_RevC.csv at our prices. This is the \$361,000 figure. |   |   |   |   |   |   |   |   |
| Rev C made buildable: the same eight enclosures and homes, measured per NET-014, with the ties and sleeves it needs but does not show. It uses all four possible ties, which is two more than Facilities can build in July. |   |   |   |   |   |   |   |   |
| E-09 is kept in the Rev C columns for a like-for-like price. It cannot be installed where Rev C shows it. See Enclosures. |   |   |   |   |   |   |   |   |

**Sheet: Designs tried**

| Other designs tried, what each costs and why it lost |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is the cheapest arrangement of its kind. Rows marked "No" are priced only to show what each would save. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Design | Enclosures | Number | Ties | Added sleeves | Enclosures, USD | Fiber and terminations, USD | Drops, USD | Sleeves and ties, USD | Total, USD | Against Rev D | Meets NET-014 and July | Why it lost |
| 1 | Rev D: six enclosures, two ties | E-02, E-03, E-04, E-06, E-10, E-11 | 6 | T-01/T-05, T-07/T-09 | 1 | 189800 | 28168 | 62016.8 | 12250 | 292235 | 0 | Yes | Selected. Lowest cost that passes everything |
| 2 | Four enclosures, two ties (closest four) | E-04, E-06, E-10, E-11 | 4 | T-01/T-05, T-02/T-06 | 1 | 126200 | 20432 | 68886.7 | 12250 | 227769 | -64466.1 | No | Two tenter backup links are too long for the heat: TP-01 is 280.5 ft against 262.4, TP-05 is 285.5 ft against 260.8. They would pass at 295 ft if the trays were cool |
| 3 | Four enclosures, three ties | E-04, E-06, E-10, E-11 | 4 | T-01/T-05, T-02/T-06, T-07/T-09 | 1 | 126200 | 20432 | 68500.6 | 17050 | 232183 | -60052.2 | No: third tie | Every drop passes. Facilities can build two ties in July, not three. Becomes the best design if outside riggers are hired |
| 4 | Five enclosures, two ties (closest five) | E-04, E-06, E-07, E-10, E-11 | 5 | T-01/T-05, T-02/T-06 | 0 | 165800 | 25426.4 | 65220.7 | 9600 | 266047 | -26187.8 | No | One tenter backup link still fails: TP-05 at 285.5 ft against 260.8 |
| 5 | Five enclosures, three ties | E-04, E-06, E-10, E-11, E-12 | 5 | T-01/T-05, T-02/T-06, T-07/T-09 | 1 | 153600 | 27224.8 | 65103.7 | 17050 | 262978 | -29256.3 | No: third tie | If a third tie can be had, four enclosures does the job for less |
| 6 | Six enclosures with E-09 | E-02, E-04, E-06, E-09, E-10, E-11 | 6 | T-01/T-05, T-07/T-09 | 0 | 185400 | 29454.4 | 64766.3 | 9600 | 289221 | -3014.1 | No | Cheaper on paper, but E-09 is inside the coater's Class I, Division 2 zone |
| 7 | Six, with E-07 in place of E-06 | E-02, E-03, E-04, E-07, E-10, E-11 | 6 | T-01/T-05, T-07/T-09 | 0 | 197600 | 28878.4 | 61558.6 | 9600 | 297637 | 5402.15 | Yes | E-07 is Type 3 because of heat. Costs \$7,800 more than the Type 2 at E-06 |
| 8 | Six, with E-07 in place of E-02 | E-03, E-04, E-06, E-07, E-10, E-11 | 6 | T-01/T-05, T-07/T-09 | 0 | 197600 | 29915.2 | 60722 | 9600 | 297837 | 5602.41 | Yes | Same: a Type 3 in place of a Type 2 |
| 9 | Six, with a different tie pair (T-02/T-05 and T-07/T-09) | E-03, E-04, E-06, E-07, E-11, E-13 | 6 | T-02/T-05, T-07/T-09 | 1 | 202000 | 28993.6 | 61798.4 | 12250 | 305042 | 12807.2 | Yes | Needs two Type 3 enclosures |
| 10 | Six, with the four-enclosure tie pair (T-01/T-05 and T-02/T-06) | E-04, E-06, E-07, E-08, E-10, E-11 | 6 | T-01/T-05, T-02/T-06 | 0 | 205400 | 31790.4 | 63025 | 9600 | 309815 | 17580.5 | Yes | Without TT-2, finishing needs its own two Type 3 enclosures, E-07 and E-08 |
| 11 | Seven enclosures, one tie | E-03, E-04, E-06, E-07, E-08, E-10, E-12 | 7 | T-01/T-05 | 1 | 237200 | 36932 | 58760.3 | 7450 | 340342 | 48107.5 | Yes | Best one-tie design. A \$4,800 tie saves a whole enclosure |
| 12 | Seven enclosures, two ties | E-02, E-03, E-04, E-06, E-10, E-11, E-12 | 7 | T-01/T-05, T-07/T-09 | 1 | 217200 | 34960.8 | 58619.9 | 12250 | 323031 | 30795.9 | Yes | Adds E-12 for docks that E-11 already reaches |
| 13 | Rev C homes, made buildable | E-01, E-02, E-04, E-05, E-07, E-09, E-11, E-12 | 8 | T-01/T-05, T-02/T-05, T-02/T-06, T-07/T-09 | 2 | 264600 | 40121.6 | 57132.1 | 24500 | 386354 | 94118.9 | No | 33 runs change trays where nothing joins them. Needs four ties. E-09 is in the hazardous zone |
| No design with up to two ties works with three, four or five enclosures. All 16,577 combinations were tested. One or two enclosures cannot hold 227 drops. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every design needs a tie to T-05 (T-01/T-05 or T-02/T-05). Without one, loom gateways LG-12 and LG-13 reach only one enclosure, however many are built. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each tie name gives the two trays it joins. TT-1 is T-01/T-05. TT-2 is T-07/T-09. The third tie would be T-02/T-06, near grid F-10. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Four enclosures**

| Why four does not work in July, and what would make it work |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Best four-enclosure set for each pair of ties. Every four of the 12 usable locations was tested with every choice of up to two ties: 5,445 combinations, none passes. |   |   |   |   |   |   |   |   |
| Ties built | Best four | Drops left without a legal run | Devices affected |   |   |   |   |   |
| T-01/T-05 and T-02/T-05 | E-04, E-06, E-10, E-11 | 5 | LG-10, LG-14, LG-15, TP-01, TP-05 |   |   |   |   |   |
| T-01/T-05 and T-02/T-06 | E-04, E-06, E-10, E-11 | 2 | TP-01, TP-05 |   |   |   |   |   |
| T-01/T-05 and T-07/T-09 | E-04, E-06, E-10, E-11 | 5 | LG-08, LG-09, LG-10, LG-14, LG-15 |   |   |   |   |   |
| T-02/T-05 and T-02/T-06 | E-06, E-10, E-11, E-13 | 6 | AP-04, PR-02, LG-13, TP-01, TP-05 |   |   |   |   |   |
| T-02/T-05 and T-07/T-09 | E-06, E-10, E-11, E-13 | 6 | AP-04, PR-02, LG-13, LG-14, LG-15 |   |   |   |   |   |
| T-02/T-06 and T-07/T-09 | E-06, E-10, E-11, E-13 | 7 | AP-04, PR-02, LG-06, LG-11, LG-12, LG-13 |   |   |   |   |   |
| T-01/T-05 | E-04, E-06, E-10, E-11 | 7 | LG-08, LG-09, LG-10, LG-14, LG-15, TP-01, TP-05 |   |   |   |   |   |
| T-02/T-05 | E-06, E-10, E-11, E-13 | 8 | AP-04, PR-02, LG-13, LG-14, LG-15, TP-01, TP-05 |   |   |   |   |   |
| T-02/T-06 | E-06, E-10, E-11, E-13 | 9 | AP-04, PR-02, LG-06, LG-11, LG-12, LG-13, TP-01, TP-05 |   |   |   |   |   |
| T-07/T-09 | E-06, E-10, E-11, E-13 | 12 | AP-04, PR-02, LG-06, LG-08, LG-09, LG-10, LG-11, LG-12, LG-13, LG-14, LG-15 |   |   |   |   |   |
| None | E-06, E-10, E-11, E-13 | 14 | AP-04, PR-02, LG-06, LG-08, LG-09, LG-10, LG-11, LG-12, LG-13, LG-14, LG-15, TP-01, TP-05 |   |   |   |   |   |
| The closest four: E-04, E-06, E-10, E-11 with ties T-01/T-05 and T-02/T-06. The two devices that fail |   |   |   |   |   |   |   |   |
| Device | Served from | Installed length, ft | Route | Hottest tray | Limit there, ft | In hand, ft | Limit if cool, ft | Passes |
| TP-01, Tenter 2 entry drive | E-06 | 140.5 | T-06 &gt; T-01 &gt; S-1 &gt; T-07 | T-07 | 262.431 | 121.931 | 295.276 | Yes |
| TP-01, Tenter 2 entry drive | E-10 | 325.5 | T-08 &gt; S-2 &gt; T-02 &gt; new tie &gt; T-06 &gt; T-01 &gt; S-1 &gt; T-07 | T-07 | 262.431 | -63.0693 | 295.276 | NO |
| TP-01, Tenter 2 entry drive | E-11 | 280.5 | T-10 &gt; T-11 &gt; S-3 &gt; T-07 | T-07 | 262.431 | -18.0693 | 295.276 | NO |
| TP-01, Tenter 2 entry drive | E-04 | 534.5 | T-04 &gt; T-06 &gt; T-01 &gt; S-1 &gt; T-07 | T-07 | 262.431 | -272.069 | 295.276 | NO |
| TP-01, Tenter 2 entry drive | MDF | 373.5 | T-01 &gt; S-1 &gt; T-07 | T-07 | 262.431 | -111.069 | 295.276 | NO |
| TP-05, Tenter 1 exhaust and burner controls | E-06 | 359.5 | T-06 &gt; new tie &gt; T-02 &gt; S-2 &gt; T-08 &gt; T-09 | T-09 | 260.827 | -98.6732 | 295.276 | NO |
| TP-05, Tenter 1 exhaust and burner controls | E-10 | 172.5 | T-08 &gt; T-09 | T-09 | 260.827 | 88.3268 | 295.276 | Yes |
| TP-05, Tenter 1 exhaust and burner controls | E-11 | 285.5 | T-10 &gt; T-12 &gt; S-4 &gt; T-08 &gt; T-09 | T-09 | 260.827 | -24.6732 | 295.276 | NO |
| TP-05, Tenter 1 exhaust and burner controls | E-04 | 523.5 | T-04 &gt; T-06 &gt; new tie &gt; T-02 &gt; S-2 &gt; T-08 &gt; T-09 | T-09 | 260.827 | -262.673 | 295.276 | NO |
| TP-05, Tenter 1 exhaust and burner controls | MDF | 618.5 | T-01 &gt; T-03 &gt; T-02 &gt; S-2 &gt; T-08 &gt; T-09 | T-09 | 260.827 | -357.673 | 295.276 | NO |
| Each needs two passing rows. Each has one. The E-11 rows are the near misses: long enough to pass at 295 ft, too long at 120 and 122 °F. |   |   |   |   |   |   |   |   |
| With a third tie (T-02/T-06 as well as TT-1 and TT-2) |   |   |   |   |   |   |   |   |
| Check | Result |   |   |   |   |   |   |   |
| Enclosures | E-04, E-06, E-10, E-11 |   |   |   |   |   |   |   |
| Drops within limit | 227 of 227 |   |   |   |   |   |   |   |
| Smallest in hand, ft | 8.3 |   |   |   |   |   |   |   |
| Drops per enclosure | E-04 48, E-06 49, E-10 45, E-11 60, MDF 25 |   |   |   |   |   |   |   |
| Cost with the third tie at \$4,800 | 232183 |   |   |   |   |   |   |   |
| Saving against Rev D | 60052.2 |   |   |   |   |   |   |   |
| Most the third tie can cost, all in, before Rev D is cheaper | 64852.2 |   |   |   |   |   |   |   |

**Sheet: Rev C check**

| Runs on Rev C that cannot be built as drawn |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tindall Pell's router changed trays at four crossings where no fitting exists. Measured per NET-014 with existing fittings only. |   |   |   |   |   |   |
| Cable | Enclosure | Rev C length, ft | Crossing used with no fitting | Real length today, ft | Limit, ft | Over by, ft |
| AP-09-1 | E-05 | 214 | T-02/T-06 | 533.5 | 286.891 | 246.609 |
| AP-09-2 | E-05 | 214 | T-02/T-06 | 533.5 | 286.891 | 246.609 |
| AP-10-1 | E-02 | 198 | T-01/T-05 | 625.5 | 286.891 | 338.609 |
| AP-10-2 | E-02 | 198 | T-01/T-05 | 625.5 | 286.891 | 338.609 |
| AP-11-1 | E-02 | 149 | T-01/T-05 | 674.5 | 286.891 | 387.609 |
| AP-11-2 | E-02 | 149 | T-01/T-05 | 674.5 | 286.891 | 387.609 |
| AP-12-1 | E-02 | 116 | T-01/T-05 | 743.5 | 286.891 | 456.609 |
| AP-12-2 | E-02 | 116 | T-01/T-05 | 743.5 | 286.891 | 456.609 |
| LG-07-B | E-02 | 274 | T-01/T-05, T-02/T-05 | 331.5 | 293.088 | 38.4116 |
| LG-08-A | E-02 | 236 | T-01/T-05, T-02/T-05 | 361.5 | 293.088 | 68.4116 |
| LG-08-B | E-04 | 240 | T-02/T-05 | 313.5 | 286.891 | 26.6088 |
| LG-09-A | E-05 | 226 | T-02/T-06 | 514.5 | 286.891 | 227.609 |
| LG-10-A | E-05 | 190 | T-02/T-06 | 550.5 | 286.891 | 263.609 |
| LG-11-A | E-02 | 194 | T-01/T-05 | 633.5 | 286.891 | 346.609 |
| LG-12-A | E-01 | 275 | T-01/T-05 | 552.5 | 286.891 | 265.609 |
| LG-12-B | E-02 | 159 | T-01/T-05 | 668.5 | 286.891 | 381.609 |
| LG-13-A | E-01 | 250 | T-01/T-05 | 587.5 | 286.891 | 300.609 |
| LG-13-B | E-02 | 134 | T-01/T-05 | 703.5 | 286.891 | 416.609 |
| LG-14-B | E-09 | 226 | T-02/T-06 | 567.5 | 262.431 | 305.069 |
| OS-05-1 | E-02 | 222 | T-01/T-05, T-02/T-05 | 380.5 | 293.088 | 87.4116 |
| OS-05-2 | E-02 | 222 | T-01/T-05, T-02/T-05 | 380.5 | 293.088 | 87.4116 |
| OS-06-1 | E-05 | 184 | T-02/T-06 | 574.5 | 286.891 | 287.609 |
| OS-06-2 | E-05 | 184 | T-02/T-06 | 574.5 | 286.891 | 287.609 |
| OS-07-1 | E-02 | 177 | T-01/T-05 | 648.5 | 286.891 | 361.609 |
| OS-07-2 | E-02 | 177 | T-01/T-05 | 648.5 | 286.891 | 361.609 |
| AP-22-1 | E-07 | 83 | T-07/T-09 | 496.5 | 260.827 | 235.673 |
| AP-22-2 | E-07 | 83 | T-07/T-09 | 496.5 | 260.827 | 235.673 |
| CM-21-1 | E-07 | 90 | T-07/T-09 | 527.5 | 260.827 | 266.673 |
| OS-22-1 | E-07 | 108 | T-07/T-09 | 475.5 | 260.827 | 214.673 |
| OS-22-2 | E-07 | 108 | T-07/T-09 | 475.5 | 260.827 | 214.673 |
| TP-01-B | E-09 | 224 | T-07/T-09 | 423.5 | 262.431 | 161.069 |
| TP-04-A | E-07 | 162 | T-07/T-09 | 427.5 | 260.827 | 166.673 |
| TP-05-A | E-07 | 137 | T-07/T-09 | 464.5 | 260.827 | 203.673 |
| 33 of 227 runs. All 33 are over the limit until a tie is built at the crossing. |   |   |   |   |   |   |
| Rev C lengths also leave out the change in height between trays, 3 to 11 ft on runs that change level. |   |   |   |   |   |   |
| Rev C has no added sleeves. Its S-1 and S-3 would be over 40% full. |   |   |   |   |   |   |

**Sheet: Basis**

| Prices, limits and readings used |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are inputs. Every other sheet reads them from here. |   |   |   |   |
| Item | Unit | Price, USD | Source |   |
| Enclosure Type 1 | EA | 27400 | Unit\_Prices\_2026.xlsx |   |
| Enclosure Type 2 | EA | 31800 | Unit\_Prices\_2026.xlsx |   |
| Enclosure Type 3 | EA | 39600 | Unit\_Prices\_2026.xlsx |   |
| Backbone fiber | FT | 6.4 | Unit\_Prices\_2026.xlsx |   |
| Fiber termination and test | RUN | 2300 | Unit\_Prices\_2026.xlsx |   |
| Cat 6A drop | FT | 1.95 | Unit\_Prices\_2026.xlsx |   |
| Added 4 in sleeve | EA | 2650 | Unit\_Prices\_2026.xlsx |   |
| Tray tie | EA | 4800 | Unit\_Prices\_2026.xlsx |   |
| Other constants |   |   |   |   |
| Slack and termination, ft per run |   | 12 | NET-014 sec. 6 |   |
| Cat 6A outside diameter, in |   | 0.295 | RW-6A23 data sheet |   |
| Existing Cat 5e outside diameter, in |   | 0.215 | Tray survey |   |
| Fiber outside diameter, in |   | 0.5 | NET-014 sec. 4 |   |
| Sleeve inside diameter, in |   | 4.026 | Tray survey |   |
| Sleeve fill limit |   | 0.4 | NEC Chapter 9 Table 1 and TIA-569, three or more cables |   |
| Tray cross-section, sq in |   | 48 | 12 in x 4 in ladder |   |
| Tray fill limit |   | 0.5 | NEC 392.22 and TIA-569 |   |
| Drops allowed per enclosure |   | 76 | NET-014 sec. 2 |   |
| Plant drops allowed at MDF |   | 40 | NET-014 sec. 2 |   |
| Length limit by temperature, unshielded (U/UTP) horizontal cable, ANSI/TIA-568 |   |   |   |   |
| Cable temperature, °C |   | Limit, m | Limit, ft |   |
| 20 |   | 90 | 295.276 |   |
| 25 |   | 89 | 291.995 |   |
| 30 |   | 87 | 285.433 |   |
| 35 |   | 85.5 | 280.512 |   |
| 40 |   | 84 | 275.591 |   |
| 45 |   | 81.7 | 268.045 |   |
| 50 |   | 79.5 | 260.827 |   |
| 55 |   | 77.2 | 253.281 |   |
| 60 |   | 75 | 246.063 |   |
| Limit on each tray |   |   |   |   |
| Tray | Highest air temp, °F | °C | Limit, ft | Bottom of tray, ft AFF |
| T-01 | 72 | 22.2222 | 293.817 | 14 |
| T-02 | 72 | 22.2222 | 293.817 | 14 |
| T-03 | 74 | 23.3333 | 293.088 | 14 |
| T-04 | 84 | 28.8889 | 286.891 | 14 |
| T-05 | 74 | 23.3333 | 293.088 | 19.5 |
| T-06 | 74 | 23.3333 | 293.088 | 17 |
| T-07 | 120 | 48.8889 | 262.431 | 14 |
| T-08 | 78 | 25.5556 | 291.266 | 14 |
| T-09 | 122 | 50 | 260.827 | 19.5 |
| T-10 | 76 | 24.4444 | 292.359 | 14 |
| T-11 | 76 | 24.4444 | 292.359 | 14 |
| T-12 | 76 | 24.4444 | 292.359 | 14 |
| T-13 | 76 | 24.4444 | 292.359 | 14 |
| How the rules were read |   |   |   |   |
| NET-014 gives no maximum length, so the ANSI/TIA-568 limit applies "for the conditions the cable is installed in": 90 m (295 ft) at 20 °C, less in hot air. The data sheet's -20 to 75 °C rating says the cable survives the heat, not that it still reaches 295 ft. |   |   |   |   |
| Each run is held to the limit for the hottest tray it passes through, interpolated between table rows. Measured length includes the 12 ft of slack, as NET-014 sec. 6 requires. |   |   |   |   |
| The TIA and NEC figures above are from the published standards. The standards themselves are not in the project folder, so check these rows against the IT copy before the drawing is issued. |   |   |   |   |
| Three other readings of the heat rule were run: next table row up, the 0.4%/0.6% per °C formula, and heat counted only over the hot feet. Four enclosures with two ties fails under all of them. The same six enclosures and two ties win under all of them, at \$291,018 to \$292,235. |   |   |   |   |
| Heat from powered cables (PoE) is not in the tray logger figures. The tightest run, TP-01 to E-10, stays in limit for about another 10 °F. |   |   |   |   |
| Sleeves: NEC allows 60% in a conduit under 24 in long, but TIA-569 does not, so 40% is used. Existing Cat 5e is counted in every tray and sleeve. |   |   |   |   |
| Contingency, spare cable and anything already in place are left out of every cost, per NET-014 sec. 7. |   |   |   |   |
| Method: every set of the 12 usable locations was tested with every choice of up to two of the four possible ties. The lowest cost for each tie choice was found by exact integer optimization, then Rev D was re-measured from the finished DXF by a separate program. All 227 drop lengths matched. |   |   |   |   |
