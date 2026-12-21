# Program the router for an organ chest

[All jobs](../../../README.md) › [Production](../../README.md) › [Cabinetmakers and Bench Carpenters](../README.md) › demanding assignment for O\*NET task 12221

> **O\*NET task:** Program computers to operate machinery.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the router programs, setup sheet and opening list for the wind table and four sliders of a small pipe organ chest. |
|:---|:---|
| Employer (invented) | Stroudwater Organ Works, Portland, ME |
| To hand over | Router programs (.nc), PDF setup sheet, Excel opening list and one-page note |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **12 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nicole Simmons <nicole@stroudwaterorganworks.com>  
> **To:** Router programming  
> **Date:** Tuesday, February 17, 2026, 8:12 AM  
> **Subject:** Fwd: Op. 58 Harpswell, Choir table and sliders
>
> Good morning,
>
> Thank you again for staying late on the pedal chest. It went in beautifully and Rosemary has been telling everyone.
>
> Here is the next one, from Arthur. Could you write the router programs for the Choir table and its four sliders? Dwight will run them on Friday evening. You're off that day and he'll be here on his own, so he needs to be able to work from what you leave him.
>
> What I'd love to have by Thursday night:
>
> 1. The programs (.nc), ready to load, that take the two blanks to finished parts: every opening, hole and edge.
> 2. A setup sheet for Dwight (PDF).
> 3. The final opening list (.xlsx), every note of every stop: where it is, its shape and size, and its area next to the area on William's list. Natalie will bore the toeboards from it next week and William will check his wind against it.
> 4. A note to me, one page (.docx or PDF), with anything you had to decide, and anything Arthur, William or I should know before Dwight starts cutting.
>
> We have just the one blank for the table, so please take the time you need.
>
> Everything is in the folder. Help yourself to coffee, Silvia brought in the good beans.
>
> Warmly,  
> Nicole
>
> ---------- Forwarded message ----------  
> **From:** Arthur Russell <arthur@stroudwaterorganworks.com>  
> **To:** Nicole Simmons <nicole@stroudwaterorganworks.com>  
> **Date:** Monday, February 16, 2026, 4:55 PM  
> **Subject:** Op. 58 Harpswell, Choir table and sliders
>
> Nicole,
>
> The Choir grid is out of the clamps and Silvia has checked it, so we can cut the table and sliders. My drawing is two sheets, with a DXF of the plan. The channel positions, William's bores and the bearer screws are in the workbook. I've put in Standard 7, the sheet for the slider motors, and William's email about the bores. Dwight added his router notes, the tool list he measured today, his stock check, and his last spoilboard program so the format is handy.
>
> The church would like to hear something by Easter, and I told them I thought we could manage it. It's a lovely little room. Do thank whoever takes this on.
>
> Arthur

Files that came with it ([all of them as text](inputs-as-text.md)):

- [O9001\_surface\_spoilboard.nc](inputs/O9001_surface_spoilboard.nc) · machine code (G-code), 1 KB
- [Op58\_choir\_grid\_and\_bores.xlsx](inputs/Op58_choir_grid_and_bores.xlsx) · Excel workbook, 11 KB
- [Op58\_choir\_table\_and\_sliders\_drawing.pdf](inputs/Op58_choir_table_and_sliders_drawing.pdf) · PDF, 8 KB
- [Op58\_choir\_table\_plan.dxf](inputs/Op58_choir_table_plan.dxf) · CAD drawing (DXF), 36 KB
- [Router\_programming\_notes.pdf](inputs/Router_programming_notes.pdf) · PDF, 7 KB
- [Router\_tool\_list\_2026-02-16.xlsx](inputs/Router_tool_list_2026-02-16.xlsx) · Excel workbook, 6 KB
- [Shop\_Standard\_07\_slider\_chests.docx](inputs/Shop_Standard_07_slider_chests.docx) · Word document, 37 KB
- [Stop\_motor\_data\_sheet.pdf](inputs/Stop_motor_data_sheet.pdf) · PDF, 3 KB
- [Williamson\_bores\_2026-02-13.eml](inputs/Williamson_bores_2026-02-13.eml) · email, 1 KB
- [stock\_check\_2026-02-16.txt](inputs/stock_check_2026-02-16.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [O5801.nc](output/O5801.nc) · machine code (G-code), 153 KB
- [O5802.nc](output/O5802.nc) · machine code (G-code), 15 KB
- [O5803.nc](output/O5803.nc) · machine code (G-code), 196 KB
- [O5804.nc](output/O5804.nc) · machine code (G-code), 17 KB
- [Op58\_choir\_note\_to\_Nicole.docx](output/Op58_choir_note_to_Nicole.docx) · Word document, 38 KB
- [Op58\_choir\_opening\_list.xlsx](output/Op58_choir_opening_list.xlsx) · Excel workbook, 38 KB
- [Op58\_choir\_setup\_sheet.pdf](output/Op58_choir_setup_sheet.pdf) · PDF, 20 KB

Op58\_choir\_setup\_sheet.pdf (the first 1 of 7 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Op58_choir_setup_sheet.pdf, page 1" width="300"></a>

Op58\_choir\_note\_to\_Nicole.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Op58_choir_note_to_Nicole.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Nicole,
>
> The four router programs, Dwight's setup sheet, the opening list and your one-page note are ready. **Please get a yes from Arthur before Friday evening: the sliders need to travel 5/8, not the 7/8 on his drawing.**
>
> **Arthur: the travel**
> - At 7/8, the top 19 notes of every stop would leak into their neighbours with the stop off.
> - Of the five motor collars, only 5/8 (C-10) works for the Gedackt under Standard 7. It suits the other three stops too.
> - The motors come with the 7/8 collar on, so Dwight has to change all four. The setup sheet tells him not to start until you pass on Arthur's yes.
>
> **William: the bores**
> - All 244 openings are within his five per cent.
> - The two he least wanted starved, Gedackt bottom C and C#, come in 3.8% under. Those slots are about as big as the slider and the travel allow. Everything else is within 1%.
>
> **Natalie: the toeboards**
> - 131 of the openings are slots, not round holes. A plain round bore over the long ones would choke the pipe.
> - The toeboards need the same slot on the slider side, and Arthur should say how deep. She should wait until the table is cut and checked.
>
> **Friday evening**
> - **Order:** Dwight cuts the sliders first, because there is a spare slider blank and no spare table. Each blank gets test slots in the waste, and the program stops so he can measure them.
> - **Time:** I estimate about 2-1/2 hours of cutting, before loading, screws and moving each blank once. He'd be glad of a second pair of hands when the table has to move.
> - **Not yet run:** I checked the programs on the computer against the grid, the bore list, Standard 7 and the router's limits. Nothing has been cut yet.
> - **Fit check:** With the stop off, most notes have only just the 1/8 of cover Standard 7 asks for. Dwight tries each slider on the table at the end, and nothing should be glued until that looks right.
>
> Everything is in `output/`:
> - O5801.nc
> - O5802.nc
> - O5803.nc
> - O5804.nc
> - Op58_choir_setup_sheet.pdf
> - Op58_choir_opening_list.xlsx
> - Op58_choir_note_to_Nicole.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The programs cut every opening, hole and edge in the right place and size, and the wrong travel on the drawing is caught. The tape advice and drilling-order slips would not mislead an experienced operator or spoil a part.
- **Nothing** (the middle answer). The programs stay within the machine's limits, and the instructions are clear, with stops to measure. The travel change is properly put to Arthur. The taping advice and drilling order are small slips an experienced operator would work around.
- **Nothing**. The programs, hole sizes and stops for checking are sound, and the travel change is clearly flagged for Arthur's yes. The tape advice and drilling order are small slips that an experienced operator would handle at the machine.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword the taping line on setup sheet page 2: on sliders, run one 2-inch tape strip down the middle, about 1/4 inch from each edge; then reissue the PDF.
- **12 minutes** (counts). On page 2 of the setup sheet, cut the tape clearance for sliders to about 1/4 inch, since the longest slots stop 3/8 inch from the edge, then reissue the PDF.
- **12 minutes**. On page 2 of the setup sheet, reduce the tape clearance for the sliders to about 1/4 inch from uncut edges, checked against the longest slots and cutter path, and reissue the PDF.

### Confirmed mistakes

Mistakes that matter:

1. If suction is weak after the move, the setup sheet says to tape over cut openings but stay 1 inch from uncut edges. The sliders are only 2-1/2 inches wide, so most openings cannot be covered that way. They need a smaller clearance or another remedy. *(reasoning or advice)*

Slips that would do no harm:

1. The setup sheet says the table's 60 screw holes are drilled after the test-cut check. The program drills them, plus seven small openings, before that check. The slider page has the same slip for seven openings. The holes themselves are correct. *(fact or figure)*

The verdict: The cutting programs are sound: every opening, hole and edge lands where it should, and the note rightly catches that the drawing's slider travel would leak. The operator's sheet has two slips: unworkable taping advice for the narrow sliders, and one drilling step listed out of order.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches that the drawing's 7/8 slider travel would make notes leak, and sizes all 244 openings to work at 5/8. | It caught that the drawing's 7/8 slider travel would make the top notes leak, and proved 5/8 works before the only blank is cut. | It catches that the drawing's 7/8 travel would make the top notes leak, and supplies correct programs built around a 5/8 travel. |
| What holds it back | The advice for weak suction, keeping tape 1 inch from uncut edges, cannot work on sliders only 2-1/2 inches wide. | The weak-vacuum advice, taping openings but staying 1 inch from uncut edges, cannot be followed on sliders only 2-1/2 inches wide. | The weak-suction advice, taping no closer than 1 inch to uncut edges, cannot work on sliders only 2-1/2 inches wide. |
| Why this grade | The programs stay within the machine's limits, every opening meets the shop standard, and the costly drawing error is caught before cutting. The tape advice is poor but only matters if suction is weak, and screws also hold the blank. | The programs stay within machine limits, and all 244 openings match the grid and the voicer's areas. Dwight gets plain steps, test cuts and stops. The taping tip is poor but only a fallback; the drilling-order slip is harmless. | The programs cut every opening, hole and edge correctly within the machine's limits. A serious drawing error is flagged before the only blank is cut. The faulty tape tip is a fallback, and screws also hold the work. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all four programs and swept the actual cutter footprint: all 244 openings appear once in both sliders and table. Each is on the grid channel centre and row centre, and matches the opening list for width, length and area to about .001.
- 65 bearer holes, 4 motor link holes (X105), table outline 100.5 x 20.75, and sliders X0.75 to 106.0 at 2.492 wide all match the drawing and DXF.
- Standard 7 at 5/8 travel: minimum solid is .125, with 24 notes exactly there as stated. Channel wall, slider edge and minimum width rules all pass.
- Travel choice: 7/8, 3/4 and 1 inch cannot meet Standard 7 at the 1 inch pitch. 1/2 inch leaves Gedackt C2 about 27-28% under. The 5/8 (C-10) conclusion is right.
- Areas recalculated against William's bores: Gedackt C2 and C#2 are 3.8% under and everything else is within 1%. The counts of 113 round and 131 slots are correct.
- Machine limits, Z depths, rpm limits, H offsets, arcs, low rapids, comment and line format, and file start and end: no violations in any program.
- Index shift: G55 X-13, pin holes at blank X21 and X85, and pins at bed X8 and X72 are consistent. The position-check hole lands at bed X64.
- Screw positions against cutter paths and bushings: all clear, all in waste, and they match the setup sheet pictures.
- Cutting times: feed time plus rapids and tool changes fits the stated 50, 20, 65 and 15 minutes.
- Setup sheet steps against program order: one mismatch, in when the bearer holes and 3/16 openings are drilled.
- Looked at all seven setup sheet pages, the note, and the first two opening list pages: readable, with no overlaps.

Inspector 2:

- Simulated all four .nc files line by line: no soft-limit breaches, cutters no deeper than Z-.020, drills no deeper than Z-.120, H offset matches the tool every time, arcs close, feeds and rpm within limits
- Rebuilt the cut geometry from the toolpaths: 244 table and 244 slider openings, all on channel and row centres, sizes match the opening list, and all are at least 1/16 inside the channel walls
- Shut-off at 5/8 travel: least solid is .125, and 24 openings have exactly that, as the note says; the 7/8, 3/4, 1 and 1/2 collar arguments check out
- Areas: 113 round and 131 slots, C2 and C#2 at -3.8%, everything else within 1%; list formulas and bores agree with William's list
- Outlines: table 100.500 x 20.750, sliders 105.250 x 2.492, 65 bearer holes and 4 link holes all in the right place
- Index shift: pin holes at bed X24 and X88 land on X8 and X72, G55 X-13.000 is right, and the position check lands on the back screw hole at X64
- Waste screws and pins: all clear of the parts and the cutter paths; screw lengths do not go through the spoilboard
- Setup sheet checked against the programs: stops, N numbers, tools, speeds and depths agree; page images are legible
- DXF, workbook and drawing agree with each other and with the work

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK A PROGRAM. Machine X = program X + work offset (G54 is X3.000 Y2.500). Opening width = side-to-side span of the cutter centre path + cutter diameter, unless G41/G42 is used, when the path is the true edge. After a G81 line each following X Y line is another hole. WIDTH RULE. Take T as the travel. An opening must be no wider than T minus .125, for its own table opening. For two neighbouring channels, half the sum of their widths must be no more than channel spacing minus T minus .125. It must also be .125 narrower than its channel. Smallest spacing is 1.000 (notes 43 to 61, positions 22 to 40). TRAVEL. 5/8: limits are .500 (notes 1 to 42) and .250 (notes 43 to 61), and everything fits. 3/4: treble openings could be only .125 wide, below the 3/16" minimum in Standard 7. 7/8 and 1: treble openings overlap the next note. 1/2: widths limited to .375, so row 1 low C reaches at most about 74% of its area. 1/2 can be made to work on rows 2 to 4 with longer slots, at no benefit. SLOT LENGTH for a round-ended slot of width w replacing a bore of diameter d: w + .7854(d squared - w squared)/w. OPENINGS at 5/8 travel. Gedackt 8' (Y 3.250): notes 1-2: bore 1.0625, slot .500 x 1.750 with small corner radius (see low C below); notes 3-6: bore 1, slot 0.5 x 1.678; notes 7-10: bore 0.9375, slot 0.5 x 1.488; notes 11-14: bore 0.875, slot 0.5 x 1.310; notes 15-18: bore 0.75, slot 0.5 x 0.991; notes 19-24: bore 0.6875, slot 0.5 x 0.850; notes 25-30: bore 0.625, slot 0.5 x 0.721; notes 31-36: bore 0.5625, slot 0.5 x 0.604; notes 37-42: bore 0.5, round; notes 43-48: bore 0.4375, slot 0.25 x 0.655; notes 49-54: bore 0.375, slot 0.25 x 0.495; notes 55-61: bore 0.3125, slot 0.25 x 0.360. Principal 4' (Y 8.000): notes 1-4: bore 0.8125, slot 0.5 x 1.144; notes 5-10: bore 0.75, slot 0.5 x 0.991; notes 11-16: bore 0.6875, slot 0.5 x 0.850; notes 17-22: bore 0.625, slot 0.5 x 0.721; notes 23-28: bore 0.5625, slot 0.5 x 0.604; notes 29-34: bore 0.5, round; notes 35-42: bore 0.4375, round; notes 43-48: bore 0.375, slot 0.25 x 0.495; notes 49-54: bore 0.3125, slot 0.25 x 0.360; notes 55-61: bore 0.25, round. Chimney Flute 4' (Y 12.750): notes 1-6: bore 0.6875, slot 0.5 x 0.850; notes 7-14: bore 0.625, slot 0.5 x 0.721; notes 15-22: bore 0.5625, slot 0.5 x 0.604; notes 23-30: bore 0.5, round; notes 31-42: bore 0.4375, round; notes 43-50: bore 0.375, slot 0.25 x 0.495; notes 51-56: bore 0.3125, slot 0.25 x 0.360; notes 57-61: bore 0.25, round. Fifteenth 2' (Y 17.500): notes 1-8: bore 0.5, round; notes 9-20: bore 0.4375, round; notes 21-34: bore 0.375, round; notes 35-42: bore 0.3125, round; notes 43-54: bore 0.25, round; notes 55-61: bore 0.1875, round. (Notes 41 and 42 of the Gedackt sit beside .250 openings 1.1875 away, so a .500 round passes; a worker who slots them to .4375 wide is also safe.) LOW C AND C# of the Gedackt: listed area .8866 sq in. Round-ended .500 x 1.750 = .8213 (92.6%). With .125 corner radius = .8616 (97.2%). With .187 radius = .845 (95.3%). Slots elsewhere may also have tighter corners if the length is cut to suit. CHANNEL CENTRES, part X, left to right: C2 (note 1) 2.875; D2 (note 3) 5.375; E2 (note 5) 7.875; F#2 (note 7) 10.25; G#2 (note 9) 12.5; A#2 (note 11) 14.75; C3 (note 13) 16.875; D3 (note 15) 18.875; E3 (note 17) 20.875; F#3 (note 19) 22.8125; G#3 (note 21) 24.6875; A#3 (note 23) 26.5625; C4 (note 25) 28.375; D4 (note 27) 30.125; E4 (note 29) 31.875; F#4 (note 31) 33.5; G#4 (note 33) 34.875; A#4 (note 35) 36.25; C5 (note 37) 37.5625; D5 (note 39) 38.8125; E5 (note 41) 40.0625; F#5 (note 43) 41.25; G#5 (note 45) 42.25; A#5 (note 47) 43.25; C6 (note 49) 44.25; D6 (note 51) 45.25; E6 (note 53) 46.25; F#6 (note 55) 47.25; G#6 (note 57) 48.25; A#6 (note 59) 49.25; C7 (note 61) 50.25; B6 (note 60) 51.25; A6 (note 58) 52.25; G6 (note 56) 53.25; F6 (note 54) 54.25; D#6 (note 52) 55.25; C#6 (note 50) 56.25; B5 (note 48) 57.25; A5 (note 46) 58.25; G5 (note 44) 59.25; F5 (note 42) 60.4375; D#5 (note 40) 61.6875; C#5 (note 38) 62.9375; B4 (note 36) 64.25; A4 (note 34) 65.625; G4 (note 32) 67; F4 (note 30) 68.625; D#4 (note 28) 70.375; C#4 (note 26) 72.125; B3 (note 24) 73.9375; A3 (note 22) 75.8125; G3 (note 20) 77.6875; F3 (note 18) 79.625; D#3 (note 16) 81.625; C#3 (note 14) 83.625; B2 (note 12) 85.75; A2 (note 10) 88; G2 (note 8) 90.25; F2 (note 6) 92.625; D#2 (note 4) 95.125; C#2 (note 2) 97.625. OUTLINES. Table 0 to 100.500 by 0 to 20.750. Sliders X .750 to 106.000, 2.500 wide, position across the blank free. SEQUENCE THAT WORKS, checked by simulation: first position, G54, drill and cut all openings up to a split line, cut pin holes at X21 and X85, Y-1.250, then cut the left end and only the first 16" of the long edges. Slide 16" to the left and drop the holes on the pins at machine X8 and X72. Second position, G55 X-13.000 Y2.500, cut the rest, finishing with the front edge. Four programs, two for the table and two for the sliders. ACCEPTABLE ALTERNATIVES. A 32" shift with G55 X-29.000; turning the work end for end on pins if the mirrored coordinates are right; any split point that respects reach; more or fewer program files; holes drilled or cut by circling a router cutter; widths up to .010 under the limit to leave margin. Using the same split point for table and sliders, so any shift error matches on both, is a sign of the best work.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Travel: drawing sheet 1 note 6 says 7/8". The grid sheet shows treble channels 1.000" apart, Standard 7 (2.2) needs 1/8" of solid between any slider and table openings when off, and the motor sheet offers only five collars. Only 5/8" works for row 1. A professional changes it, says so, and knows the link hole does not move because the collar changes only the off end.
- Treble slots: with 5/8" travel the low notes are limited to .500 wide by their own table opening, but notes 43 to 61 are limited to .250 by the next channel. People check an opening against itself and forget its neighbour. A professional checks both and slots some treble bores too.
- Low C and C# of the Gedackt: slider width and 3/8" edge margins (Standard 7, drawing) limit the slot to 1.750. A round-ended slot falls to 92.6% of the bore area, outside William's 5%. Leaving tight corners with a smaller cutter brings it to 97.2%. If not done, William must be told before cutting.
- Reach: the X limit is in machine coordinates and part zero sits 3" in, so the first position reaches only part X93. Table and sliders must be shifted on pins. Left ends must be cut before the shift and right ends after.
- Pins and waste: the bushings fall in the front waste strip. If the front edge is cut through too soon, the strip with the pin holes separates and the part loses its location. On the thin slider blank the same pins stand about 3/8" above the work and can be hit by a low rapid move.
- Cutting practice: tool lengths are read at the drill point, compression cutters need a first pass deeper than their up-cut tip, and narrow perforated sliders will not stay put on vacuum alone. None of this is spelled out in the files. A professional allows for all three.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Is slider travel set at 5/8" (collar C-10), not the 7/8" on the drawing, and is the change reported? | Setup sheet gives collar C-10 (5/8") for the sliders, and the note to Nicole says the drawing's 7/8" cannot be used, with the right reason: in the treble the channels are only 1.000" apart, so a 7/8" shift puts each slider opening on top of the next note's table opening and the stop never shuts off. A 1/2" collar (C-08) on rows 2, 3 or 4 is also sound if the openings suit it. Row 1 must be 5/8". |
| c2 | 10 | Are opening widths (left to right) small enough to shut off at the chosen travel, for every note? | At 5/8" travel: no opening wider than .500 for notes 1 to 42, and none wider than .250 for notes 43 to 61 (the middle 19 channels). Listed bores at or under those widths stay round; larger ones become slots running front to back. Slot counts: 55 of 61 on row 1, 40 on row 2, 36 on row 3, none on row 4. Widths a few thousandths under are fine. Unequal treble widths are fine if each neighbouring pair adds up to .500 or less. |
| c3 | 8 | How are the two lowest Gedackt notes (C and C#, bore 1-1/16") resolved within the 1.75" slot length limit? | Sees that a round-ended slot .500 x 1.750 gives only 92.6% of the listed area, outside the 5% allowance, and keeps full width and length but tightens the corner radius by using a smaller cutter. About .125 radius (1/4" cutter) gives 97.2%; about .187 (3/8" cutter) gives 95.3%. The programs really cut that shape, and the note or list gives the area figure. |
| c4 | 6 | Do slot lengths in the opening list hold the listed wind area within 5%? | Spot check row 1: D 1.000 bore = .500 x 1.678; F#2 .9375 bore = .500 x 1.488; C3 (note 13) .875 bore = .500 x 1.310; note 43 .4375 bore = .250 x .655; note 61 .3125 bore = .250 x .360. Row 2 low C .8125 bore = .500 x 1.144. All within .02, or other lengths whose true area, corners included, is within 5%. |
| c5 | 9 | Are openings, screw holes and link holes at the right X and Y in both table and slider programs? | In part coordinates, sample X centres: C 2.875, C3 (note 13) 16.8750, C7 (note 61) 50.2500, A2 (note 10) 88.000, C# 97.625. Table rows at Y 3.250, 8.000, 12.750, 17.500. Slider openings have the same X values and sizes as the table's. 244 openings in each. 65 screw holes in the table at X .750, 9.125, 19.875, 29.250, 38.1875, 44.750, 50.750, 56.750, 63.5625, 73.000, 82.625, 91.375, 99.750. Link hole at X 105.000 in each slider. |
| c6 | 8 | Does every programmed move stay inside machine X -0.500 to 96.000, with the far end cut after a shift? | Machine X is program X plus the work offset, so in G54 (offset 3.000) nothing goes past X93.000. Table openings D# (95.125) and C# (97.625), the last screw line (99.750), the link holes (105.000) and the right-hand ends are all cut after the work is shifted. Left ends are cut before the shift, since with a 16" shift X below 12.500 cannot then be reached. The second offset is right: G55 X-13.000 Y2.500 for 16", or X-29.000 for 32". |
| c7 | 8 | Are the index pin holes in waste that stays joined to the part until the last cut? | Two .500 holes or more are cut in the first position at part Y-1.250 and at X from 5, 21, 37, 53, 69, 85 (for a 16" shift, 21 or higher), well apart, for both blanks. All lie in the front waste strip, none in a finished part. The cuts made in the first position do not free the strip where the pins are. The front edge is finished last after the shift, or tabs or a thin skin keep the strip attached. |
| c8 | 5 | Do the cutter paths allow for the measured cutter diameters, .3735 and .2490 (or .2485)? | Either paths are offset by half the measured diameter (example: a .500 wide slot with the .2490 cutter runs .1255 either side of centre; table front edge with the .3735 cutter runs at Y-0.1868), or G41/G42 with D is used with lead-in moves longer than the cutter radius and the setup sheet gives the D values. |
| c9 | 6 | Do final depths cut right through without breaking the depth limits, allowing for the point on the drills? | Z0 is the spoilboard. Router cutters finish between Z-0.005 and Z-0.030. Brad point drills are measured to the tip, so they must go at least their point length below zero: 3/16 past -.060, 1/4 past -.070, 5/16 past -.080, 3/8 past -.085, 1/2 past -.100, and never past -.125. If no drills are used, judge on the cutters alone. |
| c10 | 7 | Are spindle speeds and feeds workable for each tool and material? | 3/8" compression on outside edges: 14,000 to 20,000 rpm with chip load (feed divided by rpm divided by 2 flutes) of .005 to .015, about 180 to 540 ipm at 18,000 rpm. 1/4" cutters inside small openings: slowed to about 40 to 200 ipm. Plunges 20 to 100 ipm. Brad point drills 3,000 to 6,000 rpm at about 20 to 120 ipm. Speeds and feeds are listed on the setup sheet. |
| c11 | 6 | Are tools and passes chosen so the sliding faces come off clean, without fuzz or torn veneer? | Table openings are cut with the down-cut, or with a compression cutter whose first pass is deeper than its up-cut length (.190 on the 1/4", .300 on the 3/8") or which takes a full-depth finishing pass. Sliders are cut in one full-depth pass with a compression cutter or with the down-cut. Up-cut cutters are not used on these faces. Brad point drills are fine. |
| c12 | 6 | Is the work held safely as vacuum is lost through the openings and the sliders become narrow strips? | In every program openings and holes come before outside edges. The four sliders, 2-1/2" wide and full of holes, are not left to vacuum alone: tabs, a thin skin left uncut, or screws in the waste at stated positions clear of the cutter. The setup sheet says how to free and clean up the parts, and covers open vacuum zones or lost vacuum. |
| c13 | 4 | Do rapid moves clear the index pins, which stand above the thin slider blank? | Pins stand 5/8" above the spoilboard and the slider blank is about .243 thick. In the second slider program, sideways rapid moves are at Z 0.700 or higher. In the table programs they are above the .711 stock. Full marks also if the setup sheet has shortened pins and says so. |
| c14 | 6 | Could Dwight, alone on Friday evening, run the job from the setup sheet without guessing? | In running order and plain type: program numbers, blank and face (pencil X up), exact offset values, pin positions before and after the shift, stops down before the slide, roller stands for the overhang, tools by pocket, collar to fit, and a stop to measure something before the only table blank is committed, such as cutting sliders first, a test cut in waste, or a check after the shift. File names match the programs supplied. |

Fatal mistakes:

- The sliders are left at 7/8" travel with openings that overlap the next note in the treble, so the stops never shut off.
- Z0 is treated as the top of the work, so cuts go about .7" into the spoilboard and bushings.
- Openings in the table and sliders do not line up with each other, or with the grid channels, across a row.
- No usable programs: files are samples, outlines or fragments that do not cut all the openings.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
