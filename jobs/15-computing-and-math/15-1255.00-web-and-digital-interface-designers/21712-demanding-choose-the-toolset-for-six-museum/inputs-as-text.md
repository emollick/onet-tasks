# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-041\_planning.xlsx

[Open the file](inputs/26-041_planning.xlsx) · Excel workbook, 13 KB

**Sheet: Estimates**

| 26-041 Caniff Street Museum: development estimates by toolset |   |   |   |   |   |
|---|---|---|---|---|---|
| M. Ortiz, 10/8/2026, after the spikes. Hours are development only, what it should take somebody who knows the tool cold. |   |   |   |   |   |
| Work package | Web (TypeScript + Svelte) | Unity 6 (C#) | Flutter (Dart) | Paneo Studio | Notes |
| Core: language switch, layout direction, keypad focus, speech, idle reset, content loader, logging | 84 | 124 | 128 | 28 | Once per toolset. Paneo figure leaves out keypad and speech, it has neither. |
| S1 Who Lived on This Block | 62 | 80 | 88 | 40 | Map with 24 houses |
| S2 Shop Floor Voices | 38 | 52 | 56 | 22 | Audio + timed captions |
| S3 Names in the Ledger | 74 | 98 | 84 | 90 | Search, 3 on-screen keyboards. Paneo needs scripting |
| S4 Set the Table | 46 | 44 | 56 | 24 | Drag and match |
| S5 The Stamping Press | 58 | 40 | 110 | 36 | 3D. Flutter would mean embedding something else. Paneo would be a web page in a frame |
| S6 Leave Your Story | 78 | 76 | 84 | 66 | Recording, consent, moderation queue, delete |
| Acceptance test fixes and soak | 36 | 40 | 44 | 30 |   |
| Total | 476 | 554 | 650 | 336 |   |
| If a second toolset is used for one station only, its own cut-down core: | 52 | 76 | 80 | 22 | Language switch, keypad, speech and idle reset still have to exist in it and match |
| Design and media hours (same whichever tool): interface design 212 needed / 236 free; J. Li media and 3D 168 needed / 190 free. |   |   |   |   |   |
| Cost rate for development time: \$58/h (TI, FY26) |   |   |   |   |   |

**Sheet: Availability**

| Development hours free for 26-041, build start to code complete (Fri Jan 29, 2027) |   |   |   |
|---|---|---|---|
| T. Ivanova, 10/9/2026. Already net of other jobs, leave and shop time. Both are fixed, I have nothing left to move. |   |   |   |
| Week of | M. Ortiz | J. Vasquez | Note |
| 2026-10-26 | 32 | 8 |   |
| 2026-11-02 | 32 | 8 |   |
| 2026-11-09 | 28 | 8 | MO dentist, Novi trade show load-in |
| 2026-11-16 | 32 | 8 |   |
| 2026-11-23 | 20 | 4 | Thanksgiving |
| 2026-11-30 | 32 | 8 |   |
| 2026-12-07 | 32 | 10 |   |
| 2026-12-14 | 28 | 10 | Ypsilanti punch list |
| 2026-12-21 | 12 | 4 | Shop closes noon 12/23 |
| 2026-12-28 | 0 | 0 | Shop closed |
| 2027-01-04 | 28 | 10 |   |
| 2027-01-11 | 32 | 10 |   |
| 2027-01-18 | 24 | 8 | MLK Day |
| 2027-01-25 | 32 | 10 |   |
| Total | 364 | 106 |   |
| Jordan: HTML, CSS, Svelte components, some Paneo. Not C# or Dart. Minh: TypeScript daily, C# when he has to, no Dart. |   |   |   |
| Feb 1-19 is museum acceptance testing and fixes on site, install starts Mon Feb 22, opening Sat Mar 20. No development hours in there. |   |   |   |

**Sheet: Job history**

| Closed jobs with development hours, 2022 to date (from timesheets) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Job | Client / piece | Closed | Built in | Lead developer | Dev hours estimated | Dev hours actual | Comment |
| 22-014 | Toledo press hall, 3 tables | 2022-11 | Unity | R.H. | 320 | 338 | Won the regional award |
| 22-031 | Shop website | 2022-12 | WordPress | freelance | 60 | 118 | Change of freelancer halfway |
| 23-009 | Port Huron lock simulator | 2023-08 | Unity | R.H. | 410 | 447 |   |
| 23-018 | Ypsilanti bomber plant timeline | 2023-10 | Web | M. Ortiz | 180 | 205 |   |
| 24-006 | Donor wall, hospital lobby | 2024-03 | Web | M. Ortiz | 96 | 112 |   |
| 24-015 | Flint engine cutaway | 2024-07 | Unity | R.H. | 260 | 278 |   |
| 24-022 | Monroe fur trade, 4 kiosks | 2024-11 | Web | M. Ortiz | 240 | 271 | English + French |
| 25-011 | Saginaw lumber map | 2025-04 | Web | M. Ortiz | 150 | 176 |   |
| 25-019 | Dearborn foundry pour | 2025-08 | Unity | M. Ortiz | 140 | 214 | R.H. left in May |
| 25-027 | Library local history, 3 kiosks | 2025-10 | Web | M. Ortiz | 210 | 243 |   |
| 25-030 | Trade show spinner | 2025-11 | Paneo Studio | J. Vasquez | 80 | 104 | Trial licence |
| 26-003 | Alpena shipwreck table | 2026-03 | Unity | M. Ortiz | 180 | 266 | Late, 9 days on site |
| 26-008 | Brewery visitor wall | 2026-06 | Web | M. Ortiz | 124 | 143 |   |

**Sheet: Outside costs**

| 26-041 allowance: software, licences and outside services |   |   |   |
|---|---|---|---|
| Line | Amount | Status | Note |
| Allowance in the contract price | 6500 |   | Fixed price job. Over this comes out of our pocket. |
| Photogrammetry processing, press scan | -760 | paid |   |
| Arabic and Bangla translation top-up (ledger keyboards, help text) | -420 | committed | PO 1187 |
| Left to spend | 5320 |   |   |
| Not in here: kiosk units, panels, keypads (museum owns them), cabinets (shop budget). |   |   |   |

## Exhibit\_B\_Technical\_Requirements.pdf

[Open the file](inputs/Exhibit_B_Technical_Requirements.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
Agreement CSM-2026-07, Exhibit B (executed August 28, 2026)
B-1
EXHIBIT B
TECHNICAL REQUIREMENTS FOR THE INTERACTIVES
To the Agreement between Caniff Street Museum of Work and Migration, Hamtramck, Michigan (the
"Museum") and Dequindre Exhibit Works LLC, Detroit, Michigan (the "Contractor"), for the gallery Second
Shift: Who Built This City.
B.1 Definitions
"Interactives" means Stations 1 through 6 as described in the Interactive Schedule. "Opening" means March
20, 2027. "Service Life" means the period from Opening through March 31, 2032. "Units" means the seven
kiosk computers owned by the Museum and lent to the Contractor for the work.
B.2 Access for visitors with disabilities
(a) Every Interactive shall be fully usable by a visitor who cannot see the screen, and by a visitor who
cannot use a touchscreen, by means of the navigation pad and headphone jack fitted to each cabinet.
(b) Speech output shall be provided, in whichever of the three languages the visitor has chosen, for
everything needed to operate the Interactive and to understand its content. Speech shall be readily
understood by a native speaker of that language. Recorded oral histories need not be spoken again, but
shall carry synchronized captions.
(c) The Interactives shall meet WCAG 2.2 Level AA in every respect that can apply to a fixed, closed
device.
(d) Access features may not be deferred, reduced or delivered after the Interactive to which they
belong.
B.3 Languages
(a) Each Interactive shall be offered in English, Arabic and Bangla, with no language receiving less
content or function than another.
(b) Text shall be correctly composed in each script. In Arabic the layout as well as the text shall run
right to left.
(c) Ledger entries and personal names are historical records and stay as written. The labels and
controls around them are translated.
B.4 Picture and response
(a) Text shall be drawn at the native resolution of the panel.
(b) Three-dimensional and full-screen moving content shall run at not less than 45 frames per second,
taken as the fifth percentile of one-minute averages over a ten-hour day on the installed Unit in its
closed cabinet.
(c) At Station 5 the visitor shall be able to turn the press freely through 360 degrees and to zoom.
(d) The Interactive shall respond visibly to a touch within 100 milliseconds.
B.5 Network
(a) The Interactives shall operate fully with no internet connection.

--- page 2 of 3 ---
Agreement CSM-2026-07, Exhibit B (executed August 28, 2026)
B-2
(b) Any connection to the Museum's internal network shall be on terms accepted by the Museum's
information technology contractor.
B.6 Software and continuing cost
(a) The operating system edition on each Unit shall be one for which its publisher is committed to
providing security updates throughout the Service Life.
(b) No part of an Interactive may depend, in order to keep running, on a subscription, a renewal, a
periodic activation or contact with any outside service.
(c) The Contractor shall hand over all source files, build instructions and project files, in a form that
another competent firm could maintain. The Museum employs no developers.
(d) The Contractor's warranty runs twelve months from Opening. The Museum has no budget for paid
support after that.
B.7 Changes to content
(a) Museum staff shall be able to correct text and replace images in all three languages themselves,
after Opening, without the Contractor and without specialist software.
(b) A correction shall appear in the gallery no later than the next opening day.
(c) The obligations in B.2 and B.3 apply equally to content changed after Opening.
B.8 Visitor recordings (Station 6)
(a) No recording may be made without recorded consent. Recordings by visitors under 18 require the
consent of an accompanying adult.
(b) Recordings shall be heard and approved by Museum staff, at their own desks, before any public
use, and shall be deletable on request.
B.9 Delivery
(a) The Interactives shall be ready for acceptance testing on February 1, 2027 and installed and
accepted before Opening.
(b) The Museum may, by written consent, allow either Station 4 or Station 6, but not both, to be
delivered after Opening and no later than June 30, 2027, with no change in price. The Contractor's
written request shall state its reason and shall reach the Museum not fewer than 120 days before
Opening.
(c) Until a deferred station is delivered the Contractor shall provide a finished graphic panel in its
place.
B.10 Units
The Contractor may reconfigure and re-image the Units. Replacement of any Unit with different hardware
requires the Museum's written approval and is at the Contractor's cost.

--- page 3 of 3 ---
Agreement CSM-2026-07, Exhibit B (executed August 28, 2026)
B-3
Agreed as Exhibit B to the Agreement.
For the Museum
For the Contractor
L. Simpson, Director of Exhibitions
S. Carter, Principal
August 28, 2026
August 28, 2026
```

## FW\_questions\_before\_toolset.eml

[Open the file](inputs/FW_questions_before_toolset.eml) · email, 3 KB

```
From: Theresa Ivanova <tivanova@dequindreexhibitworks.com>
To: Steven Carter <scarter@dequindreexhibitworks.com>
Cc: Minh Ortiz <mortiz@dequindreexhibitworks.com>
Date: Thu, 08 Oct 2026 16:41:00 -0400
Subject: FW: Re: Questions before we pick a toolset (26-041)

All three answered. Filing with the job.
T

-----Original Message-----
From: Tunde Wallace <twallace@caniffmuseum.org>
Sent: Thursday, October 8, 2026 2:17 PM
To: Theresa Ivanova; Grace Wang; Laura Simpson
Subject: Re: Questions before we pick a toolset

Hi Theresa, IT side.

1. Network. Gallery PCs sit on their own segment. From there they can see two
things: the update relay and one file share, \\csm-fs1\gallery, which is read
only to them. No internet, in or out, and that won't change, our insurer wrote
it into the cyber policy last year. Nothing on the gallery side can write to the
office side either.

2. Patching. The relay pushes Windows and Edge updates the week after the second
Tuesday. That's all it does. If you bring another runtime or a database, I'm not
the one patching it. I'm a contractor, four hours a month, for the whole building.

3. Servers. There's the file server and that's it.

4. Windows only please. My management tool doesn't do anything else. If you need
to re-image the units that's fine by me, send me the image and I'll keep a copy.
Licences would be on your side.

5. Power. Gallery PCs shut down at 7:30 pm with the lights and come up at 8:45.
I can give you a pull from the share any time after that, opens at 9:30.

Tunde

-----Original Message-----
From: Grace Wang <gwang@caniffmuseum.org>
Sent: Wednesday, October 7, 2026 10:52 AM
To: Theresa Ivanova; Laura Simpson
Cc: Tunde Wallace
Subject: Re: Questions before we pick a toolset

Hi Theresa,

How many changes: I counted what we did to the old panels. 43 text fixes in the
last twelve months, plus maybe a dozen photo swaps. Mostly a family writes in to
correct a name or a date. I'd want to make those the same day, in all three
languages, without calling anyone.

Who: me, and Nadia's old job when they fill it. I'm comfortable in Excel, the
ledger lives in Excel, so does the translation list. The website has an admin
panel but nobody has logged in to it since the spring.

Languages: two of our front desk staff grew up reading Bangla and are happy to
help with proofing or whatever else you need. Dr. Saleh on the advisory board
reads Arabic for us. Please do send things past them before they go up.

Ledger: 4,812 cards, all typed up. We are not translating the cards themselves,
only the labels around them.

Grace

-----Original Message-----
From: Laura Simpson <lsimpson@caniffmuseum.org>
Sent: Tuesday, October 6, 2026 5:33 PM
To: Theresa Ivanova
Cc: Grace Wang; Tunde Wallace
Subject: Re: Questions before we pick a toolset

Theresa,

March 20 is fixed. The mayor and the consul are both confirmed. We have three
school groups in the first week and the teachers' packet is built around Set the
Table and the press, so those two have to be there and have to work.

If anything about what's on the floor for opening is going to change I'd take it
to the board. They meet Tuesday, November 17 and papers close a week ahead.

We can supply people's time. We can't supply money, the grant is spent.

The stories station matters to me but I'd want a written answer on who hears a
recording before the public does.

Laura
```

## Interactive\_Schedule\_RevC.docx

[Open the file](inputs/Interactive_Schedule_RevC.docx) · Word document, 37 KB

#### Interactive Schedule, rev C

26-041 Caniff Street Museum, Second Shift: Who Built This City  
Issued September 11, 2026. Replaces rev B (station 5 was a video).

| **Station**                   | **Panel**                       | **What the visitor does**                                                                                                                                                                                                                                                                                      |
|-------------------------------|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1 Who Lived on This Block** | 55 in, 3840 x 2160, upright     | A drawn street of 24 houses. Touch one, meet the household, hear and read its story. Slider moves through twelve dates from 1901 to 2013 and the street changes.                                                                                                                                               |
| **2 Shop Floor Voices**       | 32 in, 1920 x 1080              | Twelve oral histories, 4 to 7 minutes each, with a photo and timed captions. Eight recorded in English, two in Bangla, one in Arabic, one in Polish.                                                                                                                                                           |
| **3 Names in the Ledger**     | 32 in, 1920 x 1080              | Search 4,812 union cards by name, birthplace, job or year. Result shows the card scan and its typed fields: name, card number, year of entry, birthplace (212 different), department (14), job (61), clerk's remark (on 1,930 cards, free text). On-screen keyboards. Eight short panels about the collection. |
| **4 Set the Table**           | 32 in, 1920 x 1080, low cabinet | For children. Read a clue, drag one of 18 dishes to the family that brought it. Has to work from the navigation pad too, as pick up, move, put down.                                                                                                                                                           |
| **5 The Stamping Press**      | 55 in, 3840 x 2160, upright     | Scan of the 1936 press that used to stand on the site. Turn it, zoom in, touch any of 14 parts for a label and text. "Run one stroke" animates it. Title, labels and text panel sit on top of the model.                                                                                                       |
| **6 Leave Your Story**        | 32 in, 1920 x 1080, microphone  | Pick a question, agree to the terms, record up to two minutes, listen back, send or throw away. Goes to Grace to listen to before anyone else hears it.                                                                                                                                                        |

##### All stations

- Attract screen after 90 seconds idle, back to language choice.

- Language can be changed at any point without losing your place.

- Navigation pad: four arrows, center, two side keys. Headphone jack with volume wheel.

- Station names, type and color are in the approved graphics package (rev 4). Nothing here changes it.

- Press scan as delivered: 2.1 million triangles, four 4096 px texture sets, real-time lights and shadow. Julia has a 25% version.

## Spike\_Report\_MO.docx

[Open the file](inputs/Spike_Report_MO.docx) · Word document, 424 KB

#### Toolset spikes, 26-041

Minh Ortiz, October 8, 2026. Everything on K7 unless I say otherwise. Per-minute numbers are in bench_minutes.csv by run number.

##### Where I came out

Web (TypeScript and Svelte, full-screen in the browser) for stations 1, 2, 3, 4 and 6. Unity for station 5, because the browser can't push the press. I know that's two toolsets. The press is the thing people will remember and it has to be smooth.

##### The press

| **Run** | **Build**                                                             | **Result**                                                              |
|---------|-----------------------------------------------------------------------|-------------------------------------------------------------------------|
| **R04** | Unity, full mesh, default player settings, full screen                | Locked at 60. Beautiful. Didn't even get warm                           |
| **R07** | Web (three.js), full mesh, full screen, ten hours with the doors shut | Around 17. Started at 19 and sagged as the cabinet heated up            |
| **R08** | Web, Julia's 25% mesh, same cabinet                                   | Around 18. Three quarters of the triangles gone and it bought one frame |
| **R10** | Unity, same build, my desktop                                         | 60 at 4K, this is the one in the demo video                             |

So it isn't the model, it's WebGL. I could keep shaving but we'd be at a cartoon before we got to 45.

##### Languages

Same screen in all four, same text, Noto fonts. English, Arabic, Bangla left to right. These are grabs off K7.

(picture)

*Web. Set the page direction and the layout flips by itself.*

(picture)

*Unity, TextMesh Pro. Arabic came out backwards and unjoined, so I put the right-to-left add-on in and it's good now. Bangla: imported the font, no missing characters, good. Layout not flipped yet, that's by hand.*

(picture)

*Flutter. No trouble.*

(picture)

*Paneo. Text is in, all three. Not flipped.*

##### Speech and the pad

|             | **Pad**                        | **Speech**                                                                                                                                                      |
|-------------|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Web**     | Works. Focus moves, ring shows | Built in to the browser. Tried a sentence in each language on K7 at my desk, all three speak. The Bangla voice is the nicest of the lot. List in voices_K7.json |
| **Unity**   | Have to write it ourselves     | Have to write it ourselves, on top of the Windows voices                                                                                                        |
| **Flutter** | Works                          | Screen reader picks it up, English tried only                                                                                                                   |
| **Paneo**   | No                             | No                                                                                                                                                              |

##### Station 1 and the rest

Street map: web 58 (R01), Unity 60 (R03), Paneo 51 (R05), Flutter 55 (R06). All fine. Ledger search on web (R02) finds a name in under 50 ms with all 4,812 loaded. Oral histories on web (R09) ran overnight, memory creeps up about 40 MB an hour, I haven't looked for why.

##### What I'd put around it

- Electron for the web stations, so we ship our own browser and nothing changes underneath us.

- Strapi (open source content system, Node and a database) on the spare unit for Grace's edits, stations read from it. Gives her a proper admin screen.

- Flutter is nice but I'd be learning Dart on the job and there's no good 3D.

- Paneo is the quickest by miles if somebody wants to argue for it.

## bench\_minutes.csv

[Open the file](inputs/bench_minutes.csv) · CSV table, 175 KB

| time | run | unit | candidate | station | build | location | canvas\_w | canvas\_h | fps\_avg | fps\_low1pct | gpu\_pct | cpu\_pct | mem\_mb | pkg\_c | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-21 10:12 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.2 | 53.8 | 67 | 18 | 509 | 46.5 |   |
| 2026-09-21 10:13 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.0 | 52.3 | 66 | 17 | 515 | 47.9 |   |
| 2026-09-21 10:14 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.7 | 51.1 | 68 | 19 | 508 | 50.3 |   |
| 2026-09-21 10:15 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.5 | 53.9 | 66 | 20 | 512 | 49.9 |   |
| 2026-09-21 10:16 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.1 | 53.7 | 65 | 18 | 503 | 52.1 |   |
| 2026-09-21 10:17 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.3 | 52.7 | 67 | 26 | 515 | 52.4 |   |
| 2026-09-21 10:18 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.9 | 52.5 | 65 | 18 | 514 | 53.9 |   |
| 2026-09-21 10:19 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.2 | 53.1 | 64 | 23 | 506 | 54.2 |   |
| 2026-09-21 10:20 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.1 | 50.2 | 67 | 26 | 516 | 55.9 |   |
| 2026-09-21 10:21 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.6 | 52.2 | 68 | 25 | 511 | 55.3 |   |
| 2026-09-21 10:22 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.4 | 53.2 | 67 | 21 | 519 | 56.6 |   |
| 2026-09-21 10:23 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.4 | 51.2 | 67 | 21 | 517 | 58.1 |   |
| 2026-09-21 10:24 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.6 | 54.1 | 65 | 17 | 521 | 57.9 |   |
| 2026-09-21 10:25 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.4 | 50.0 | 67 | 21 | 515 | 58.3 |   |
| 2026-09-21 10:26 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.9 | 51.2 | 66 | 22 | 522 | 60.3 |   |
| 2026-09-21 10:27 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 59.4 | 54.0 | 65 | 20 | 525 | 59.3 |   |
| 2026-09-21 10:28 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.9 | 54.5 | 66 | 19 | 513 | 59.8 |   |
| 2026-09-21 10:29 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.9 | 53.0 | 67 | 22 | 514 | 60.1 |   |
| 2026-09-21 10:30 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 59.2 | 52.2 | 65 | 24 | 524 | 60.0 |   |
| 2026-09-21 10:31 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.6 | 50.7 | 65 | 20 | 520 | 60.4 |   |
| 2026-09-21 10:32 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.5 | 50.4 | 66 | 22 | 522 | 62.0 |   |
| 2026-09-21 10:33 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.5 | 53.7 | 68 | 23 | 517 | 61.0 |   |
| 2026-09-21 10:34 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.2 | 53.3 | 65 | 20 | 522 | 62.5 |   |
| 2026-09-21 10:35 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 59.1 | 54.4 | 65 | 21 | 516 | 61.8 |   |
| 2026-09-21 10:36 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.4 | 50.3 | 65 | 21 | 513 | 62.3 |   |
| 2026-09-21 10:37 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.4 | 52.6 | 65 | 18 | 514 | 62.5 |   |
| 2026-09-21 10:38 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.4 | 53.3 | 67 | 23 | 512 | 62.3 |   |
| 2026-09-21 10:39 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.5 | 51.9 | 68 | 23 | 526 | 63.2 |   |
| 2026-09-21 10:40 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.6 | 49.9 | 68 | 19 | 523 | 63.6 |   |
| 2026-09-21 10:41 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.0 | 50.2 | 67 | 19 | 524 | 63.4 |   |
| 2026-09-21 10:42 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.6 | 54.4 | 68 | 24 | 517 | 64.7 |   |
| 2026-09-21 10:43 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.5 | 50.6 | 67 | 17 | 520 | 64.2 |   |
| 2026-09-21 10:44 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.6 | 53.1 | 66 | 19 | 522 | 63.8 |   |
| 2026-09-21 10:45 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.6 | 52.4 | 67 | 20 | 524 | 63.4 |   |
| 2026-09-21 10:46 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.5 | 51.4 | 68 | 21 | 530 | 64.3 |   |
| 2026-09-21 10:47 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.4 | 54.3 | 66 | 23 | 516 | 64.2 |   |
| 2026-09-21 10:48 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.0 | 53.6 | 65 | 16 | 528 | 63.9 |   |
| 2026-09-21 10:49 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.4 | 51.1 | 66 | 23 | 525 | 65.1 |   |
| 2026-09-21 10:50 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.0 | 52.5 | 65 | 16 | 516 | 64.6 |   |
| 2026-09-21 10:51 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.5 | 49.8 | 68 | 18 | 526 | 64.1 |   |
| 2026-09-21 10:52 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 59.5 | 54.4 | 65 | 27 | 525 | 64.4 |   |
| 2026-09-21 10:53 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.0 | 51.0 | 68 | 22 | 523 | 64.8 |   |
| 2026-09-21 10:54 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 59.0 | 53.0 | 65 | 19 | 528 | 64.2 |   |
| 2026-09-21 10:55 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 59.1 | 54.5 | 65 | 21 | 524 | 64.7 |   |
| 2026-09-21 10:56 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.6 | 51.5 | 66 | 20 | 525 | 64.9 |   |
| 2026-09-21 10:57 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.2 | 50.3 | 66 | 19 | 527 | 64.4 |   |
| 2026-09-21 10:58 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.9 | 51.2 | 69 | 21 | 526 | 65.1 |   |
| 2026-09-21 10:59 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.2 | 53.9 | 66 | 17 | 536 | 66.1 |   |
| 2026-09-21 11:00 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.5 | 51.5 | 66 | 25 | 524 | 65.6 |   |
| 2026-09-21 11:01 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.7 | 51.5 | 66 | 22 | 523 | 65.4 |   |
| 2026-09-21 11:02 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.7 | 51.2 | 66 | 21 | 525 | 65.9 |   |
| 2026-09-21 11:03 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.5 | 52.3 | 68 | 16 | 531 | 64.5 |   |
| 2026-09-21 11:04 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.1 | 51.1 | 66 | 21 | 531 | 64.9 |   |
| 2026-09-21 11:05 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 59.2 | 54.7 | 64 | 20 | 525 | 65.0 |   |
| 2026-09-21 11:06 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.7 | 50.6 | 65 | 23 | 531 | 65.4 |   |
| 2026-09-21 11:07 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.3 | 50.3 | 65 | 22 | 522 | 66.1 |   |
| 2026-09-21 11:08 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 57.6 | 53.1 | 67 | 20 | 533 | 64.8 |   |
| 2026-09-21 11:09 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.6 | 54.1 | 67 | 24 | 528 | 65.6 |   |
| 2026-09-21 11:10 | R01 | K7 | web | S1 | s1-a3 | bench | 3840 | 2160 | 58.5 | 50.5 | 65 | 18 | 530 | 65.2 |   |

… (2,009 more rows in the original file)

## content\_inventory.xlsx

[Open the file](inputs/content_inventory.xlsx) · Excel workbook, 27 KB

**Sheet: Strings**

| Content inventory - 26-041 Caniff Street Museum |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| TI / export from copy deck 2026-10-06. Words = English source words, final copy. "Read aloud" follows Exhibit B.2. "Museum edits" = Grace Wang wants to change it herself after opening. |   |   |   |   |   |   |   |   |   |
| ID | Station | Screen | Element | English text | Words | Read aloud | Museum edits | Arabic | Bangla |
| SH-001 | SH | all | button / label | Back | 1 | Y | N | in translation | approved |
| SH-002 | SH | all | button / label | Next | 1 | Y | N | in translation | approved |
| SH-003 | SH | all | button / label | Start over | 2 | Y | N | in translation | in translation |
| SH-004 | SH | all | button / label | Choose a language | 3 | Y | N | in translation | approved |
| SH-005 | SH | all | button / label | English | 1 | Y | N | in translation | approved |
| SH-006 | SH | all | button / label | Arabic | 1 | Y | N | approved | not sent |
| SH-007 | SH | all | button / label | Bangla | 1 | Y | N | approved | in translation |
| SH-008 | SH | all | button / label | Home | 1 | Y | N | not sent | in translation |
| SH-009 | SH | all | button / label | Close | 1 | Y | N | not sent | approved |
| SH-010 | SH | all | button / label | Play | 1 | Y | N | not sent | in translation |
| SH-011 | SH | all | button / label | Pause | 1 | Y | N | approved | not sent |
| SH-012 | SH | all | button / label | Replay | 1 | Y | N | approved | in translation |
| SH-013 | SH | all | button / label | Louder | 1 | Y | N | in translation | in translation |
| SH-014 | SH | all | button / label | Quieter | 1 | Y | N | approved | in translation |
| SH-015 | SH | all | button / label | Turn speech on | 3 | Y | N | in translation | in translation |
| SH-016 | SH | all | button / label | Turn speech off | 3 | Y | N | in translation | not sent |
| SH-017 | SH | all | button / label | Show captions | 2 | Y | N | in translation | in translation |
| SH-018 | SH | all | button / label | Hide captions | 2 | Y | N | in translation | in translation |
| SH-019 | SH | all | button / label | Larger text | 2 | Y | N | in translation | in translation |
| SH-020 | SH | all | button / label | Higher contrast | 2 | Y | N | in translation | in translation |
| SH-021 | SH | all | button / label | More | 1 | Y | N | in translation | approved |
| SH-022 | SH | all | button / label | Less | 1 | Y | N | in translation | in translation |
| SH-023 | SH | all | button / label | Touch to begin | 3 | Y | N | not sent | in translation |
| SH-024 | SH | all | button / label | Are you still there? | 4 | Y | N | in translation | in translation |
| SH-025 | SH | all | button / label | Keep going | 2 | Y | N | not sent | in translation |
| SH-026 | SH | all | button / label | Yes | 1 | Y | N | in translation | approved |
| SH-027 | SH | all | button / label | No | 1 | Y | N | in translation | not sent |
| SH-028 | SH | all | button / label | Loading | 1 | Y | N | not sent | in translation |
| SH-029 | SH | all | button / label | Page {n} of {m} | 4 | Y | N | in translation | approved |
| SH-030 | SH | all | button / label | You are at the beginning | 5 | Y | N | in translation | approved |
| SH-031 | SH | all | button / label | You are at the end | 5 | Y | N | approved | approved |
| SH-032 | SH | all | button / label | This station is resting. Please try the next one. | 9 | Y | N | in translation | approved |
| SH-033 | SH | keypad help | help text | Use the round pad below the screen to move between choices. | 11 | Y | N | in translation | not sent |
| SH-034 | SH | keypad help | help text | Press the center of the pad to select. | 8 | Y | N | approved | in translation |
| SH-035 | SH | keypad help | help text | Press the left key to hear the last item again. | 10 | Y | N | not sent | not sent |
| SH-036 | SH | keypad help | help text | Press the right key to hear where you are on the screen. | 12 | Y | N | in translation | in translation |
| SH-037 | SH | keypad help | help text | Plug in headphones at the marked jack to hear this station read aloud. | 13 | Y | N | not sent | in translation |
| SH-038 | SH | keypad help | help text | Turn the wheel beside the jack to change the volume. | 10 | Y | N | approved | in translation |
| SH-039 | SH | keypad help | help text | Hold the center key for two seconds to start over. | 10 | Y | N | in translation | in translation |
| SH-040 | SH | keypad help | help text | Press any key to continue in this language. | 8 | Y | N | approved | in translation |
| SH-041 | SH | welcome | intro body | \[copy deck p.2\] | 58 | Y | Y | in translation | in translation |
| SH-042 | SH | accessibility | intro body | \[copy deck p.2\] | 64 | Y | N | in translation | in translation |
| S1-001 | S1 | house 1 | address | 2310 Caniff St | 3 | Y | Y | in translation | not sent |
| S1-002 | S1 | house 1 | title | The boarders upstairs | 3 | Y | Y | in translation | in translation |
| S1-003 | S1 | house 1 | body | \[copy deck p.4\] | 87 | Y | Y | approved | in translation |
| S1-004 | S1 | house 1 | image description | \[copy deck p.4\] | 13 | Y | Y | not sent | in translation |
| S1-005 | S1 | house 2 | address | 2307 Evaline St | 3 | Y | Y | approved | in translation |
| S1-006 | S1 | house 2 | title | Two kitchens, one stove | 4 | Y | Y | not sent | in translation |
| S1-007 | S1 | house 2 | body | \[copy deck p.4\] | 75 | Y | Y | in translation | approved |
| S1-008 | S1 | house 2 | image description | \[copy deck p.4\] | 16 | Y | Y | not sent | in translation |
| S1-009 | S1 | house 3 | address | 2436 Yemans St | 3 | Y | Y | not sent | in translation |
| S1-010 | S1 | house 3 | title | The tailor in the front room | 6 | Y | Y | in translation | approved |
| S1-011 | S1 | house 3 | body | \[copy deck p.4\] | 68 | Y | Y | in translation | in translation |
| S1-012 | S1 | house 3 | image description | \[copy deck p.4\] | 14 | Y | Y | in translation | not sent |
| S1-013 | S1 | house 4 | address | 2940 Holbrook St | 3 | Y | Y | approved | in translation |
| S1-014 | S1 | house 4 | title | Night shift, day shift | 4 | Y | Y | in translation | not sent |
| S1-015 | S1 | house 4 | body | \[copy deck p.5\] | 78 | Y | Y | in translation | in translation |

… (344 more rows in the original file)

## kiosk\_units.txt

[Open the file](inputs/kiosk_units.txt) · text, 5 KB

```
KIOSK UNITS, 26-041                                   K. Flores, 10/1/2026
Museum's property, on loan to us since 9/14. systeminfo run on each, trimmed.
K1-K6 go to the stations of the same number. K7 is the spare and is what Minh has been testing on.
All fanless Kestrel MK-100, Intel N100, integrated graphics, 8 GB single stick, 128 GB SSD, TPM 2.0 on, Secure Boot on.

---- K1 --------------------------------------------------
Host Name:                 CSM-KIOSK-01
OS Name:                   Microsoft Windows 10 Enterprise LTSC
OS Version:                10.0.19044 N/A Build 19044
Original Install Date:     10/17/2024, 11:44:18 AM
System Model:              MK-100
System Type:               x64-based PC
BIOS Version:              Kestrel MK100.1.14, 7/2/2024
Total Physical Memory:     7,948 MB
Domain:                    GALLERY
Windows activation:        volume (MAK), activated

---- K2 --------------------------------------------------
Host Name:                 CSM-KIOSK-02
OS Name:                   Microsoft Windows 10 Enterprise LTSC
OS Version:                10.0.19044 N/A Build 19044
Original Install Date:     10/21/2024, 11:47:14 AM
System Model:              MK-100
System Type:               x64-based PC
BIOS Version:              Kestrel MK100.1.16, 7/2/2024
Total Physical Memory:     7,910 MB
Domain:                    GALLERY
Windows activation:        volume (MAK), activated

---- K3 --------------------------------------------------
Host Name:                 CSM-KIOSK-03
OS Name:                   Microsoft Windows 10 Enterprise LTSC
OS Version:                10.0.19044 N/A Build 19044
Original Install Date:     10/21/2024, 10:45:24 AM
System Model:              MK-100
System Type:               x64-based PC
BIOS Version:              Kestrel MK100.1.14, 7/2/2024
Total Physical Memory:     7,955 MB
Domain:                    GALLERY
Windows activation:        volume (MAK), activated

---- K4 --------------------------------------------------
Host Name:                 CSM-KIOSK-04
OS Name:                   Microsoft Windows 10 Pro
OS Version:                10.0.19045 N/A Build 19045
Original Install Date:     11/7/2024, 10:44:45 AM
System Model:              MK-100
System Type:               x64-based PC
BIOS Version:              Kestrel MK100.1.14, 7/2/2024
Total Physical Memory:     7,935 MB
Domain:                    GALLERY
Windows activation:        retail

---- K5 --------------------------------------------------
Host Name:                 CSM-KIOSK-05
OS Name:                   Microsoft Windows 10 Enterprise LTSC
OS Version:                10.0.19044 N/A Build 19044
Original Install Date:     10/24/2024, 9:24:50 AM
System Model:              MK-100
System Type:               x64-based PC
BIOS Version:              Kestrel MK100.1.14, 7/2/2024
Total Physical Memory:     7,943 MB
Domain:                    GALLERY
Windows activation:        volume (MAK), activated

---- K6 --------------------------------------------------
Host Name:                 CSM-KIOSK-06
OS Name:                   Microsoft Windows 10 Enterprise LTSC
OS Version:                10.0.19044 N/A Build 19044
Original Install Date:     10/20/2024, 11:10:52 AM
System Model:              MK-100
System Type:               x64-based PC
BIOS Version:              Kestrel MK100.1.14, 7/2/2024
Total Physical Memory:     7,920 MB
Domain:                    GALLERY
Windows activation:        volume (MAK), activated

---- K7 --------------------------------------------------
Host Name:                 CSM-KIOSK-07
OS Name:                   Microsoft Windows 10 Enterprise LTSC
OS Version:                10.0.19044 N/A Build 19044
Original Install Date:     10/23/2024, 9:29:59 AM
System Model:              MK-100
System Type:               x64-based PC
BIOS Version:              Kestrel MK100.1.14, 7/2/2024
Total Physical Memory:     7,927 MB
Domain:                    GALLERY
Windows activation:        volume (MAK), activated

NOTES
- K4 was swapped in by somebody after a failure, different Windows on it. Everything else is the museum's LTSC image.
- LTSC is the long-term one. No feature updates, ten years of patches, so as far as I'm concerned the OS is a non-issue and we leave the image alone. Would just do K4 to match.
- Panels: K1 and K5 drive the 55 inch, 3840 x 2160. K2, K3, K4, K6 drive the 32 inch, 1920 x 1080. All 60 Hz, 10-point touch, USB.
- Nav pads are USB HID, they come through as arrow keys, Enter, F10. Headphone jack and volume wheel are on the pad. Work in anything that takes a keyboard.
- No room in the 55 inch cabinets for a bigger box or a graphics card, I checked. Fan kit is already in.
```

## quotes\_packet.pdf

[Open the file](inputs/quotes_packet.pdf) · PDF, 7 KB

```
--- page 1 of 5 ---
Fort Street Embedded Supply
4410 W Fort St
Detroit, MI 48209
Quote FS-60318    October 2, 2026    Valid 45 days
To: Keoni Flores, Dequindre Exhibit Works
Operating system licences for dedicated devices, Intel N-series, per device, one time.
Part
Description
Each
W10IOT-21-E
Windows 10 IoT Enterprise LTSC 2021, entry tier. Keeps existing
settings and apps
$68.00
W11IOT-24-E
Windows 11 IoT Enterprise LTSC 2024, entry tier. Clean install
$92.00
W11PRO
Windows 11 Pro, OEM
$139.00
No minimum. Licence stickers ship with order. Both IoT editions include Edge and the kiosk lockdown
features. Tax exempt certificate on file.

--- page 2 of 5 ---
Bridgeway Language & Voice
13611 Michigan Ave
Dearborn, MI 48126
Rate card 2026, sent October 5, 2026
To: Theresa Ivanova, Dequindre Exhibit Works
Studio narration by native speakers. Priced per English source word, including direction, edit, cleanup
and one file per string named to your IDs.
Language
Per source word
Session set-up
English
$0.24
$275
Arabic (Modern Standard)
$0.40
$275
Bangla
$0.46
$275
Polish
$0.38
$275
Set-up is charged once per language per booking. Pick-up sessions for later changes: $85, up to 150
words. Delivery 12 working days from final script.

--- page 3 of 5 ---
Paneo Studio
Order desk
orders@paneostudio.com
Proposal PS-22871    September 30, 2026    Valid 60 days
To: Jordan Vasquez, Dequindre Exhibit Works
Build touch experiences without code. Pricing for 6 stations.
Item
Price
Terms
Creator seat
$1,188 per year
1 named user. Needed to open or edit a
project
Player, subscription
$396 per device per year
Checks in with our licence server every 30
days
Player, perpetual
$1,380 per device
One online activation per device. Stays on the
major version bought
Your questions: Keypad navigation and text to speech are on our roadmap, no date yet. Right to
left: Arabic text displays. To mirror a layout, duplicate the scene and move the parts. Scripting in
JavaScript is available for search and data.

--- page 4 of 5 ---
Great Lakes Software Resale
Southfield, MI
Quote 26-10-0077    October 1, 2026    Valid 30 days
To: Steven Carter, Dequindre Exhibit Works
Item
Price
Unity Pro, 1 seat, 12 months prepaid
$2,310
Right-to-left text add-on for Unity, 1 seat, one time
$95
Pro is required at your revenue level. No per-kiosk charge for a finished build. The seat is needed for as
long as anyone is going to open and change the project.

--- page 5 of 5 ---
Halyard Code Co.
Ferndale, MI
October 7, 2026
To: Theresa Ivanova, Dequindre Exhibit Works
One senior contract developer, TypeScript or C#, on site or remote.
Rate
Minimum
Free from
$95 per hour
80 hours
November 9, 2026
First week is usually spent getting to know your code, and is billed. Net 15.
```

## voices\_K7.json

[Open the file](inputs/voices_K7.json) · JSON data, 7 KB

```
{
 "page": "speech-test.html",
 "captured": "2026-09-29T15:22:08-04:00",
 "unit": "K7",
 "browser": "Microsoft Edge, stable channel",
 "api": "speechSynthesis.getVoices()",
 "voices": [
  {
   "voiceURI": "Microsoft David - English (United States)",
   "name": "Microsoft David - English (United States)",
   "lang": "en-US",
   "localService": true,
   "default": true
  },
  {
   "voiceURI": "Microsoft Mark - English (United States)",
   "name": "Microsoft Mark - English (United States)",
   "lang": "en-US",
   "localService": true,
   "default": false
  },
  {
   "voiceURI": "Microsoft Zira - English (United States)",
   "name": "Microsoft Zira - English (United States)",
   "lang": "en-US",
   "localService": true,
   "default": false
  },
  {
   "voiceURI": "Microsoft Naayf - Arabic (Saudi Arabia)",
   "name": "Microsoft Naayf - Arabic (Saudi Arabia)",
   "lang": "ar-SA",
   "localService": true,
   "default": false
  },
  {
   "voiceURI": "Microsoft Adri Online (Natural) - Afrikaans (South Africa)",
   "name": "Microsoft Adri Online (Natural) - Afrikaans (South Africa)",
   "lang": "af-ZA",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Fatima Online (Natural) - Arabic (United Arab Emirates)",
   "name": "Microsoft Fatima Online (Natural) - Arabic (United Arab Emirates)",
   "lang": "ar-AE",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Hamed Online (Natural) - Arabic (Saudi Arabia)",
   "name": "Microsoft Hamed Online (Natural) - Arabic (Saudi Arabia)",
   "lang": "ar-SA",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Zariyah Online (Natural) - Arabic (Saudi Arabia)",
   "name": "Microsoft Zariyah Online (Natural) - Arabic (Saudi Arabia)",
   "lang": "ar-SA",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Salma Online (Natural) - Arabic (Egypt)",
   "name": "Microsoft Salma Online (Natural) - Arabic (Egypt)",
   "lang": "ar-EG",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Maryam Online (Natural) - Arabic (Yemen)",
   "name": "Microsoft Maryam Online (Natural) - Arabic (Yemen)",
   "lang": "ar-YE",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Saleh Online (Natural) - Arabic (Yemen)",
   "name": "Microsoft Saleh Online (Natural) - Arabic (Yemen)",
   "lang": "ar-YE",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Nabanita Online (Natural) - Bangla (Bangladesh)",
   "name": "Microsoft Nabanita Online (Natural) - Bangla (Bangladesh)",
   "lang": "bn-BD",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Pradeep Online (Natural) - Bangla (Bangladesh)",
   "name": "Microsoft Pradeep Online (Natural) - Bangla (Bangladesh)",
   "lang": "bn-BD",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Bashkar Online (Natural) - Bangla (India)",
   "name": "Microsoft Bashkar Online (Natural) - Bangla (India)",
   "lang": "bn-IN",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Tanishaa Online (Natural) - Bangla (India)",
   "name": "Microsoft Tanishaa Online (Natural) - Bangla (India)",
   "lang": "bn-IN",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Xiaoxiao Online (Natural) - Chinese (Mainland)",
   "name": "Microsoft Xiaoxiao Online (Natural) - Chinese (Mainland)",
   "lang": "zh-CN",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Natasha Online (Natural) - English (Australia)",
   "name": "Microsoft Natasha Online (Natural) - English (Australia)",
   "lang": "en-AU",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Sonia Online (Natural) - English (United Kingdom)",
   "name": "Microsoft Sonia Online (Natural) - English (United Kingdom)",
   "lang": "en-GB",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Ryan Online (Natural) - English (United Kingdom)",
   "name": "Microsoft Ryan Online (Natural) - English (United Kingdom)",
   "lang": "en-GB",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Neerja Online (Natural) - English (India)",
   "name": "Microsoft Neerja Online (Natural) - English (India)",
   "lang": "en-IN",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Aria Online (Natural) - English (United States)",
   "name": "Microsoft Aria Online (Natural) - English (United States)",
   "lang": "en-US",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Guy Online (Natural) - English (United States)",
   "name": "Microsoft Guy Online (Natural) - English (United States)",
   "lang": "en-US",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Jenny Online (Natural) - English (United States)",
   "name": "Microsoft Jenny Online (Natural) - English (United States)",
   "lang": "en-US",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Denise Online (Natural) - French (France)",
   "name": "Microsoft Denise Online (Natural) - French (France)",
   "lang": "fr-FR",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Katja Online (Natural) - German (Germany)",
   "name": "Microsoft Katja Online (Natural) - German (Germany)",
   "lang": "de-DE",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Swara Online (Natural) - Hindi (India)",
   "name": "Microsoft Swara Online (Natural) - Hindi (India)",
   "lang": "hi-IN",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Zofia Online (Natural) - Polish (Poland)",
   "name": "Microsoft Zofia Online (Natural) - Polish (Poland)",
   "lang": "pl-PL",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Marek Online (Natural) - Polish (Poland)",
   "name": "Microsoft Marek Online (Natural) - Polish (Poland)",
   "lang": "pl-PL",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Elvira Online (Natural) - Spanish (Spain)",
   "name": "Microsoft Elvira Online (Natural) - Spanish (Spain)",
   "lang": "es-ES",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Dalia Online (Natural) - Spanish (Mexico)",
   "name": "Microsoft Dalia Online (Natural) - Spanish (Mexico)",
   "lang": "es-MX",
   "localService": false,
   "default": false
  },
  {
   "voiceURI": "Microsoft Uzma Online (Natural) - Urdu (Pakistan)",
   "name": "Microsoft Uzma Online (Natural) - Urdu (Pakistan)",
   "lang": "ur-PK",
   "localService": false,
   "default": false
  }
 ],
 "spoken": [
  {
   "lang": "en-US",
   "picked": "Microsoft Aria Online (Natural) - English (United States)",
   "started_ms": 212,
   "ended": true,
   "error": null
  },
  {
   "lang": "ar-SA",
   "picked": "Microsoft Hamed Online (Natural) - Arabic (Saudi Arabia)",
   "started_ms": 240,
   "ended": true,
   "error": null
  },
  {
   "lang": "bn-BD",
   "picked": "Microsoft Nabanita Online (Natural) - Bangla (Bangladesh)",
   "started_ms": 233,
   "ended": true,
   "error": null
  }
 ]
}
```
