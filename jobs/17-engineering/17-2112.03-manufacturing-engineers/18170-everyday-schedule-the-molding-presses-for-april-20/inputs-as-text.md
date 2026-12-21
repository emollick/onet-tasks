# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## compound\_stock\_2026-04-16.csv

[Open the file](inputs/compound_stock_2026-04-16.csv) · CSV table, 1 KB

| Compound | Description | Cure\_System | Source | Lot | Mixed\_or\_Recd | Use\_By | Lb\_Avail\_After\_Fri\_0417 | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|
| E-70B | EPDM 70 black | Sulfur | Mix | E26-044 | 2026-04-13 | 2026-05-11 | 140 | OK |   |
| N-70B | Nitrile 70 black | Sulfur | Mix | N26-029 | 2026-04-08 | 2026-05-06 | 150 | OK |   |
| N-70B | Nitrile 70 black | Sulfur | Mix | N26-031 | 2026-04-14 | 2026-05-12 | 90 | OK |   |
| C-60B | Neoprene 60 black | Sulfur | Mix | C26-018 | 2026-04-03 | 2026-04-24 | 150 | OK |   |
| NR-60B | Natural rubber 60 black | Sulfur | Mix | R26-033 | 2026-03-02 | 2026-03-30 | 75 | HOLD | Past use-by. Nicholas to disposition, do not pull |
| NR-60B | Natural rubber 60 black | Sulfur | Mix | R26-041 | 2026-04-14 | 2026-05-12 | 180 | OK |   |
| S-50W | Silicone 50 white, FDA | Platinum | Buy | KS-88213 | 2026-03-30 | 2026-06-30 | 260 | OK |   |
| S-60R | Silicone 60 red | Peroxide | Buy | KS-87960 | 2026-03-11 | 2026-06-11 | 65 | OK |   |
| S-60R | Silicone 60 red | Peroxide | Buy | PO 7731 |   |   | 250 | ON ORDER | Delivers Tue 4/21 PM. On the floor Wed 4/22 first shift |
| F-75B | FKM 75 black | Bisphenol | Buy | V-40177 | 2026-03-24 | 2026-07-24 | 110 | OK |   |

## floor\_handoff\_friday.eml

[Open the file](inputs/floor_handoff_friday.eml) · email, 1 KB

```
From: Marcus Stevens <mstevens@wagnerspointrubber.com>
To: Thomas Hernandez <thernandez@wagnerspointrubber.com>
Cc: Andrew Hicks <ahicks@wagnerspointrubber.com>, Olga Jimenez <ojimenez@wagnerspointrubber.com>
Date: Thu, 16 Apr 2026 08:47:00 -0400
Subject: What will be hanging Monday morning

Tom,

Here's where Andrew and I figure the presses will be when we shut down
Friday.

P1  M-118 hanging, last job done. Empty.
P2  M-409 hanging, last job done. Empty.
P3  stripped and empty for Joe.
P4  M-207 hanging, still on WO 40771. 38 heats left to go.
P5  M-310 hanging, still on WO 40779. 20 heats left to go.

Those heat counts already have scrap in them.

Oven will be empty. M-233 is still over in Dundalk. Kenneth has the date in
the mold book.

Andrew has his three press operators Monday through Thursday, nobody out.
I've got all five.

Marcus
```

## how\_we\_load\_the\_presses.docx

[Open the file](inputs/how_we_load_the_presses.docx) · Word document, 37 KB

#### How we load the presses

Wagners Point Rubber Co. O. Jimenez Rev 3/2/2026

##### Hours and crew

- First shift 6:00 to 14:30, Monday to Friday. Second shift 14:30 to 23:00, Monday to Thursday. No Friday nights, no weekends.

- Figure 7.5 press hours per shift after lunch, breaks and cleanup.

- First shift has an operator for all five presses. Second shift has three press operators, one press each. Pick the presses for each night. A press can sit out a night with its mold hanging and pick up again in the morning.

##### Mold changes

- Hours are in the press list. Changes are done on first shift only and are started and finished in the same shift.

- If the next job uses the mold already hanging, there is no change.

- There is one of each mold. Two orders for the same part due within a week of each other run back to back.

##### What goes where

- Clamp tons, platen size and process have to fit. Molds can be turned 90 degrees. Do not run a mold under the press’s minimum tons.

- P2 is the clean side. Silicone and FKM run on P2 and nowhere else, and nothing sulfur-cured ever goes on P2.

##### How many to run

- Take finished stock off first. The FG count in the order report is for the part, so use it once, against the earliest date.

- Add standard scrap, then round up to whole heats. Overrun goes to stock.

- A heat that will not finish before the end of the shift waits for the next one.

##### After the press

- Finishing days are trim, inspect and pack. Pressed Tuesday on either shift with 1 finishing day ships Wednesday. With 2 it ships Thursday.

- Silicone and FKM go through the post-cure oven first. Their finishing days count from the day they come out of the oven.

- There is one oven. One compound per load, one work order per load, and any order we normally run fits in one load. It shuts itself off, so it can run unattended overnight, but somebody has to be here to load and unload.

- Ship Due in the order report is the day it leaves our dock.

##### Compound

- Compounds marked Mix are ours. The mill runs first shift, Monday to Friday, up to seven batches a day, 120 lb a batch, full batches only. A batch mixed today can be molded from first shift the next working day.

- Allow 5% over the mold book weight for mill ends and preform trim, on everything.

- Compounds marked Buy only need preforming. Use the oldest good lot first. Nothing past its use-by date.

##### When it does not all fit

- Priority codes: A is contract customers, B is everybody else, S is distributor shelf stock. S gives first, then B, then A.

- Whatever slips goes first on that press the next week. Assume the same crew next week.

- Orders on hold stay off the board until customer service releases them.

- If Ship Complete is N, the customer will take a partial.

## open\_orders\_2026-04-16.csv

[Open the file](inputs/open_orders_2026-04-16.csv) · CSV table, 3 KB

| WO | SO | Customer | Cust\_PO | Part | Description | Order\_Qty | FG\_On\_Hand\_Part | Ship\_Due | Pri | Ship\_Complete | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40768 | 22914 | Back River Boat &amp; Dock | BR-3307 | DB-2380 | Ladder foot pad | 300 | 20 | 2026-04-17 | B | Y | IN TRIM | Pressed 4/15. All 300 in trim, not in FG count. Ships 4/17 |
| 40771 | 22921 | Linwood Engine &amp; Generator | L26-0418 | MM-2070 | Motor mount, bonded, 300 lb | 480 | 0 | 2026-04-22 | A | Y | IN PRESS | Running P4. Balance per floor handoff |
| 40779 | 22930 | Sparrows Creek Marine Supply | SC-11862 | HG-3100 | Hatch gasket frame, 30 in | 60 | 0 | 2026-04-21 | A | Y | IN PRESS | Running P5. Balance per floor handoff |
| 40783 | 22934 | Severn Tide Valve Works | 4500071962 | CV-1180 | Check valve disc, 3 in | 1200 | 150 | 2026-04-23 | A | Y | OPEN |   |
| 40785 | 22936 | Canton Line Food Machinery | CLF-20771 | FS-4090 | Filler bowl gasket, white FDA | 320 | 20 | 2026-04-23 | A | Y | OPEN | Lot cert w/ shipment |
| 40786 | 22937 | Severn Tide Valve Works | 4500071988 | CV-2330 | Butterfly valve seat, 6 in | 40 | 8 | 2026-04-24 | A | Y | OPEN | See mold status |
| 40788 | 22939 | Linwood Engine &amp; Generator | L26-0431 | MM-2120 | Isolator bushing, bonded | 625 | 25 | 2026-04-24 | A | Y | OPEN | Inserts in house, primed |
| 40790 | 22941 | Key Highway Dry Dock | KH-DD2-0915 | FB-3010 | Fender block, type D | 44 | 4 | 2026-04-24 | A | Y | OPEN | Dock crew installs Sat 4/25 |
| 40791 | 22942 | Jones Falls Mechanical | JFM-6620 | EJ-2880 | Expansion joint arch sleeve, 10 in | 24 | 0 | 2026-04-24 | A | Y | OPEN |   |
| 40793 | 22945 | Bush River Pump Service | P-8841 | PL-2260 | Pump wear plate, molded | 30 | 0 | 2026-04-24 | B | Y | OPEN |   |
| 40794 | 22946 | Jones Falls Mechanical | JFM-6633 | HV-0310 | Vibration pad, 4 x 4 x 3/4 | 200 | 0 | 2026-04-24 | B | Y | OPEN |   |
| 40795 | 22947 | Carroll Yard Rail Products | CY-50217 | GR-0225 | Cable grommet, 2-1/4 in | 300 | 640 | 2026-04-22 | B | Y | OPEN |   |
| 40797 | 22950 | Severn Tide Valve Works | 4500072015 | CV-1152 | Seat ring, 2 in lug valve | 800 | 80 | 2026-04-27 | A | Y | OPEN |   |
| 40798 | 22951 | Jones Falls Mechanical | JFM-6641 | CV-2210 | Flange gasket, 4 in full face | 400 | 0 | 2026-04-27 | B | Y | OPEN |   |
| 40800 | 22954 | Canton Line Food Machinery | CLF-20790 | FS-4150 | Conveyor bumper, red | 500 | 20 | 2026-04-27 | B | Y | OPEN |   |
| 40801 | 22955 | Highlandtown Dairy Equipment | 26-118 | FS-4090 | Filler bowl gasket, white FDA | 200 | 20 | 2026-04-27 | B | Y | OPEN | Lot cert w/ shipment |
| 40802 | 22956 | Back River Boat &amp; Dock | BR-3321 | HG-3100 | Hatch gasket frame, 30 in | 60 | 0 | 2026-04-27 | B | Y | OPEN |   |
| 40804 | 22958 | Old Forge Safety Supply | OF-STK-0426 | WC-2750 | Wheel chock, 10 in | 200 | 0 | 2026-04-27 | S | N | OPEN | Shelf stock for distributor, spring order |
| 40805 | 22960 | Bush River Pump Service | P-8856 | VD-4220 | Pump diaphragm, FKM | 160 | 0 | 2026-04-28 | A | Y | OPEN | 100% visual |
| 40807 | 22963 | Fells Point Generator Rental | 1093 | MM-2120 | Isolator bushing, bonded | 240 | 25 | 2026-04-29 | B | Y | HOLD - CREDIT | Accounting has it. NM |
| 40808 | 22964 | Back River Boat &amp; Dock | BR-3330 | DB-2380 | Ladder foot pad | 500 | 20 | 2026-05-01 | B | Y | OPEN |   |
| 40810 | 22967 | Carroll Yard Rail Products | CY-50244 | GR-0225 | Cable grommet, 2-1/4 in | 1500 | 640 | 2026-05-01 | B | Y | OPEN |   |
| 40811 | 22969 | Jones Falls Mechanical | JFM-6658 | HV-0310 | Vibration pad, 4 x 4 x 3/4 | 160 | 0 | 2026-05-06 | B | Y | OPEN |   |
| 40812 | 22970 | Key Highway Dry Dock | KH-DD2-0931 | FB-3010 | Fender block, type D | 24 | 4 | 2026-05-06 | A | Y | OPEN |   |
| 40814 | 22973 | Severn Tide Valve Works | 4500072090 | CV-1180 | Check valve disc, 3 in | 1400 | 150 | 2026-05-07 | A | Y | OPEN | Blanket release 5 |
| 40815 | 22975 | Linwood Engine &amp; Generator | L26-0467 | MM-2070 | Motor mount, bonded, 300 lb | 640 | 0 | 2026-05-08 | A | Y | OPEN |   |

## press3\_heaters.eml

[Open the file](inputs/press3_heaters.eml) · email, 1 KB

```
From: Joseph Chavez <jchavez@wagnerspointrubber.com>
To: Olga Jimenez <ojimenez@wagnerspointrubber.com>
Cc: Marcus Stevens <mstevens@wagnerspointrubber.com>, Andrew Hicks <ahicks@wagnerspointrubber.com>, Thomas Hernandez <thernandez@wagnerspointrubber.com>
Date: Wed, 15 Apr 2026 14:22:00 -0400
Subject: Press 3 platen heaters

Olga,

Heater kit for P3 came in this morning, so we're good for next week.

Plan is lock it out Monday 4/20 at 6:00, pull both platens, swap the
cartridges and the two bad thermocouples. Tuesday I wire it back up and run
the platen temperature survey, which will go into second shift. You get the
press back Wednesday 4/22 at start of first shift. Please have it empty when
I get there Monday.

Nothing else down for maintenance next week. Oven had its burner check in
March and is fine.

Joe
```

## press\_and\_mold\_book.xlsx

[Open the file](inputs/press_and_mold_book.xlsx) · Excel workbook, 10 KB

**Sheet: Presses**

| Wagners Point Rubber Co.   Press list   rev 3/9/2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Press | Make / year | Type | Clamp min, tons | Clamp max, tons | Platen, in | Max open daylight, in | Max platen temp, °F | Mold change incl. heat soak, hr | Notes |
| P1 | Wabash 75T, 1998 | Compression | 15 | 75 | 18 x 18 | 14 | 350 | 1.5 | General, small molds |
| P2 | Carver 100T, 2014 | Compression | 25 | 100 | 20 x 20 | 16 | 425 | 1.5 | Clean side. Silicone and FKM only |
| P3 | Dake 150T, 1987 | Compression | 50 | 150 | 24 x 24 | 18 | 350 | 1.5 | General |
| P4 | PHI 200T, 2006 | Compression / transfer | 60 | 200 | 26 x 26 | 20 | 350 | 1.5 | Only press with the transfer cylinder |
| P5 | French 300T, 1979 | Compression | 100 | 300 | 36 x 36 | 24 | 350 | 2.5 | Big platens. Mold change needs the crane |

**Sheet: Molds**

| Wagners Point Rubber Co.   Mold book   rev 4/14/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mold | Part | Description | Compound | Process | Cavities | Mold L x W, in | Shut height, in | Clamp needed, tons | Cure temp, °F | Cure, min | Load / unload, min | Compound per heat, lb | Std scrap | Post-cure, hr door to door | Finishing, working days |
| M-109 | CV-1090 | Check valve disc, 2 in | N-70B | Comp | 16 | 14 x 14 | 3 | 55 | 325 | 6 | 2.5 | 1.9 | 0.03 |   | 1 |
| M-118 | CV-1180 | Check valve disc, 3 in | N-70B | Comp | 9 | 14 x 14 | 3 | 55 | 325 | 7 | 2 | 2 | 0.03 |   | 1 |
| M-126 | GR-0175 | Cable grommet, 1-3/4 in | E-70B | Comp | 25 | 14 x 14 | 2.5 | 55 | 330 | 5 | 3.5 | 2 | 0.03 |   | 1 |
| M-131 | HV-0310 | Vibration pad, 4 x 4 x 3/4 | C-60B | Comp | 4 | 15 x 15 | 3.5 | 60 | 320 | 10 | 2 | 2.6 | 0.02 |   | 1 |
| M-140 | GR-0225 | Cable grommet, 2-1/4 in | E-70B | Comp | 16 | 14 x 16 | 2.75 | 50 | 330 | 6 | 3 | 2.4 | 0.03 |   | 1 |
| M-145 | HV-0220 | Vibration pad, 2 x 2 x 1/2 | C-60B | Comp | 16 | 15 x 15 | 3 | 60 | 320 | 8 | 2.5 | 2.4 | 0.02 |   | 1 |
| M-152 | CV-1152 | Seat ring, 2 in lug valve | E-70B | Comp | 12 | 15 x 15 | 3 | 65 | 330 | 6.5 | 2.5 | 2.2 | 0.04 |   | 2 |
| M-201 | MM-2010 | Motor mount, bonded, 150 lb | NR-60B | Transfer | 12 | 22 x 20 | 6 | 125 | 305 | 10 | 4.5 | 5.5 | 0.05 |   | 2 |
| M-207 | MM-2070 | Motor mount, bonded, 300 lb | NR-60B | Transfer | 8 | 22 x 22 | 6.5 | 140 | 305 | 12 | 4 | 6.8 | 0.04 |   | 2 |
| M-212 | MM-2120 | Isolator bushing, bonded | NR-60B | Transfer | 12 | 20 x 22 | 6 | 125 | 305 | 9 | 4.5 | 4.6 | 0.04 |   | 2 |
| M-221 | CV-2210 | Flange gasket, 4 in full face | E-70B | Comp | 4 | 22 x 22 | 2.5 | 120 | 330 | 6 | 2 | 1.4 | 0.02 |   | 1 |
| M-226 | PL-2260 | Pump wear plate, molded | N-70B | Comp | 1 | 22 x 20 | 4 | 135 | 325 | 15 | 3 | 7.4 | 0.02 |   | 1 |
| M-230 | CV-2300 | Butterfly valve seat, 4 in | E-70B | Comp | 4 | 20 x 22 | 5 | 110 | 330 | 11 | 4 | 4.6 | 0.05 |   | 2 |
| M-233 | CV-2330 | Butterfly valve seat, 6 in | E-70B | Comp | 2 | 20 x 22 | 5.5 | 110 | 330 | 14 | 4 | 4.4 | 0.05 |   | 2 |
| M-238 | DB-2380 | Ladder foot pad | C-60B | Comp | 6 | 22 x 20 | 4.5 | 115 | 320 | 11 | 2.5 | 5.4 | 0.02 |   | 1 |
| M-262 | BP-2620 | Dock bumper, 12 in | NR-60B | Comp | 1 | 30 x 24 | 9.5 | 150 | 305 | 35 | 4 | 15.5 | 0.02 |   | 1 |
| M-275 | WC-2750 | Wheel chock, 10 in | NR-60B | Comp | 2 | 28 x 24 | 9 | 105 | 305 | 21 | 3 | 11 | 0.02 |   | 1 |
| M-281 | EJ-2810 | Expansion joint arch sleeve, 8 in | E-70B | Comp | 1 | 28 x 28 | 9 | 190 | 330 | 21 | 5 | 9.8 | 0.06 |   | 2 |
| M-288 | EJ-2880 | Expansion joint arch sleeve, 10 in | E-70B | Comp | 1 | 30 x 30 | 10 | 220 | 330 | 23 | 5 | 12.6 | 0.06 |   | 2 |
| M-295 | HG-2950 | Hatch gasket frame, 24 in | C-60B | Comp | 1 | 28 x 28 | 3 | 170 | 320 | 10 | 3 | 4 | 0.03 |   | 1 |
| M-301 | FB-3010 | Fender block, type D | NR-60B | Comp | 2 | 32 x 28 | 8.5 | 240 | 305 | 30 | 4 | 21 | 0.02 |   | 1 |
| M-310 | HG-3100 | Hatch gasket frame, 30 in | C-60B | Comp | 1 | 34 x 34 | 3 | 210 | 320 | 10 | 3 | 5.2 | 0.03 |   | 1 |
| M-404 | FS-4040 | Filler bowl gasket, 6 in, white FDA | S-50W | Comp | 9 | 18 x 18 | 2.5 | 75 | 335 | 5 | 2.5 | 1.6 | 0.03 | 6 | 1 |
| M-409 | FS-4090 | Filler bowl gasket, white FDA | S-50W | Comp | 4 | 18 x 18 | 2.5 | 70 | 335 | 5 | 2 | 1.5 | 0.03 | 6 | 1 |
| M-415 | FS-4150 | Conveyor bumper, red | S-60R | Comp | 8 | 18 x 16 | 3 | 75 | 335 | 6 | 2.5 | 2.8 | 0.03 | 6 | 1 |
| M-420 | VD-4200 | Pump diaphragm, small, FKM | F-75B | Comp | 9 | 16 x 18 | 2.5 | 80 | 360 | 9 | 3.5 | 2 | 0.06 | 20 | 2 |
| M-422 | VD-4220 | Pump diaphragm, FKM | F-75B | Comp | 4 | 16 x 18 | 3 | 80 | 360 | 10 | 3.5 | 1.9 | 0.06 | 20 | 2 |

… (more columns in the original file)
