# Locate acoustic emission sources on an air receiver

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › demanding assignment for O\*NET task 7368

> **O\*NET task:** Develop computational methods for solving problems that occur in areas of science and engineering or that come from applications in business or industry.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a program that locates cracking sounds on a steel air tank from sensor timings, then choose three spots for ultrasonic inspection. |
|:---|:---|
| Employer (invented) | Kingsbury Acoustic Testing, Inc., Cleveland, OH |
| To hand over | Python program with readme, events csv, and a memo of up to three pages with a map |
| Time a person needs from scratch | **45 hours** (three estimates: 40, 45, 45) |
| Left for a person after the AI | **12 minutes**, so 99.6% of a person's time is saved (three judges: 10 minutes, 12 minutes, 15 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 40 minutes; GPT-6.1 Terra: 70 minutes |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Kingsbury Acoustic Testing, Inc. | channel: job-26-417-forge**  
> **Friday, December 11, 2026**
>
> **Ingrid Black** 8:52 AM  
> morning. need you on the V-1104 air receiver from last Saturday, Broadway Forge. in meetings all day so here it all is
>
> **Ingrid Black** 8:53 AM  
> last month Jorge ground two spots off the stock location map and found clean steel. Donald won't sign another report off that map. I want our own way of locating sources from the hit files
>
> **Ingrid Black** 8:55 AM  
> three things by Sunday night, so Jorge has it before he drives over
>
> 1. the program. Python, numpy/scipy/matplotlib only, has to run on Kyle's laptop on site with no internet. whole test file in under 5 min. we do a lot of horizontal tanks with dished heads so he has to be able to set up the next one without you. short readme
> 2. events csv for V-1104, one row per event you located: time, X, arc, UP if it's on a head, which end, how many hits, how good the fix is, what group it belongs to
> 3. memo to Donald, docx or pdf, 3 pages tops plus one map. where the sources are, how you know the method works, how far off a fix can be
>
> **Ingrid Black** 9:01 AM  
> the part I need most: Jorge gets one window Monday 6 to noon. he can do three patches, 12 x 12 in each, UT from outside. tell me which three, where he puts the tape for the center of each, and why those. if something on the list doesn't make the cut say why not
>
> **Donald Stephens** 9:04 AM  
> Also go through the 8 clusters on the stock map and tell me which are real. Use the layout sheet's tape convention so Jorge and I read the same numbers.
>
> **Ingrid Black** 9:06 AM  
> everything's in the folder. hit files, layout + lead break log, Kyle's field log, plant drawing, pressure chart, Glenda's email, stock map. nobody can answer questions this weekend, Kyle is on a tower in Lorain. write down whatever you had to assume
>
> **Ingrid Black** 9:07 AM  
> gotta run

Files that came with it ([all of them as text](inputs-as-text.md)):

- [V1104\_drawing\_87-3316-1.pdf](inputs/V1104_drawing_87-3316-1.pdf) · PDF, 35 KB
- [V1104\_layout\_and\_lead\_breaks.xlsx](inputs/V1104_layout_and_lead_breaks.xlsx) · Excel workbook, 9 KB
- [V1104\_plb\_post.txt](inputs/V1104_plb_post.txt) · text, 32 KB
- [V1104\_plb\_pre.txt](inputs/V1104_plb_pre.txt) · text, 73 KB
- [V1104\_pressure\_log.csv](inputs/V1104_pressure_log.csv) · CSV table, 4 KB
- [V1104\_stock\_location\_map.pdf](inputs/V1104_stock_location_map.pdf) · PDF, 54 KB
- [V1104\_test.txt](inputs/V1104_test.txt) · text, 445 KB
- [email\_operating\_history.eml](inputs/email_operating_history.eml) · email, 1 KB
- [field\_log\_26-417.docx](inputs/field_log_26-417.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [aeloc/aeloc.py](output/aeloc/aeloc.py) · Python code, 45 KB
- [aeloc/data\_V1104/V1104\_plb\_post.txt](output/aeloc/data_V1104/V1104_plb_post.txt) · text, 32 KB
- [aeloc/data\_V1104/V1104\_plb\_pre.txt](output/aeloc/data_V1104/V1104_plb_pre.txt) · text, 73 KB
- [aeloc/data\_V1104/V1104\_test.txt](output/aeloc/data_V1104/V1104_test.txt) · text, 445 KB
- [aeloc/NEXT\_TANK.ini](output/aeloc/NEXT_TANK.ini) · INI file, 3 KB
- [aeloc/README.txt](output/aeloc/README.txt) · text, 3 KB
- [aeloc/results\_V1104/break\_check.csv](output/aeloc/results_V1104/break_check.csv) · CSV table, 8 KB
- [aeloc/results\_V1104/events.csv](output/aeloc/results_V1104/events.csv) · CSV table, 65 KB
- [aeloc/results\_V1104/groups.csv](output/aeloc/results_V1104/groups.csv) · CSV table, 1 KB
- [aeloc/results\_V1104/map.png](output/aeloc/results_V1104/map.png) · picture, 377 KB
- [aeloc/results\_V1104/report.txt](output/aeloc/results_V1104/report.txt) · text, 5 KB
- [aeloc/V1104.ini](output/aeloc/V1104.ini) · INI file, 4 KB
- [V1104\_events.csv](output/V1104_events.csv) · CSV table, 65 KB
- [V1104\_memo.docx](output/V1104_memo.docx) · Word document, 371 KB

aeloc/results\_V1104/map.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="aeloc/results_V1104/map.png, page 1" width="420"></a>

V1104\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="V1104_memo.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="V1104_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ingrid, the program, the events CSV and Donald's memo (two pages plus the map) are done. These are Jorge's three patches, using the layout sheet's tape:
>
> | Patch | Tape center | Why |
> |---|---|---|
> | 1. LS-2 seam, north side | X 106 1/2, ARC 221 3/4 | Busiest source: 130 events, 40 of them on holds. Every hold event fell in the last 5 in at the east end. |
> | 2. East head, low on the south side | UP 10 1/2, ARC 117 1/2 | Active on holds, including an 87 dB signal 20 minutes into the last one. |
> | 3. Manway neck weld | X 128 1/2, ARC 76 3/4 | 71 events, 34 of them on holds. |
>
> **Read before Monday**
> - **LS-2 and the manway were active at everyday pressure.** LS-2 started at 104 psig and the manway at 114. The receiver runs at 110 to 118 and is back on line. The test says where a source is, not what it is or how big. You and Donald should decide whether Glenda hears this before Monday.
> - **Patch 3 is under the manway pad.** A straight beam on the pad reads only the pad, so good steel there proves nothing. Jorge needs shear wave. If he can't get sound to the weld, the result is "not examined," and he should use the time on the alternate.
>
> **What didn't make the cut:** the GW-3/LS-3 corner had 74 events, but all came above 125 psig, last year's high. They stopped 75 seconds into the final hold. It is the alternate, at X 160 1/2, ARC 20. The saddle S-1 and N1 groups are rubbing and air noise.
>
> **Stock map**
> - **Real:** clusters 3 and 7.
> - **Saddle rubbing:** clusters 1, 2 and 5.
> - **Nothing at the spot shown:** clusters 4, 6 and 8.
> - **Missed:** the LS-2 seam.
>
> **How good the fixes are:** the program located 48 lead breaks it had not been tuned on, with a worst miss of 1.4 in. Allow 2 in on a patch center. On 36 of those breaks, my rebuild of the stock calculation missed 15 by more than a foot.
>
> **Biggest assumption:** nobody taped ch 5's new spot after the plank hit it. I worked it out from the lead breaks as X 129.5, ARC 111. The rest are in the memo.
>
> **Program:** V-1104 runs in about a minute here. I also ran it on a made-up tank with different heads, and it found all five planted sources within about an inch. I have not run it on Kyle's laptop, so have him try it before he needs it on site.
>
> The memo's "From" line is blank for you to fill in.
>
> Files are in output/:
> - V1104_memo.docx
> - V1104_events.csv
> - aeloc/ (program; start with README.txt, and use NEXT_TANK.ini to set up the next tank)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 2 |
| Without it | 12 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The three inspection spots, tape positions, map and event list are sound and ready for Monday. But the technician following the instructions on the next tank would hit an error before the test even starts.
  - Make the program's pre-test sensor check run without the test and post-test files, which don't exist yet, and try it on a blank-tank setup. (10 minutes)
- **12 minutes** (counts). The three patches, the verdicts on the old map and the event list are sound and usable Monday. But the program's check before pressurizing stops with an error, so Kyle could not set up the next tank as instructed.
  - Make the program's sensor check run before a tank is pressurized, without demanding test and post-test files that do not exist yet, and try it on a new-tank setup. (12 minutes)
- **15 minutes**. The memo, patch locations and event list are sound and usable for Monday. But the program's check before pressurizing a new tank stops with an error, and Kyle must be able to run that on site without help.
  - Make the pre-pressurizing sensor check run when the test and post-test files do not exist yet, then rerun both modes to confirm. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The sensor check meant to be run before pressurizing the next tank stops with a 'File not found' error. The program demands the test and post-test files, which cannot exist yet, although the template says the test file is not needed. *(does not work)*

Slips that would do no harm:

1. The memo says 48 located events belong to no group. The delivered event list shows 131; the memo leaves out 83 poorly located ones without saying so, so its counts do not add up to the 680 total. *(fact or figure)*
2. If every calibration signal on a future tank arrives by the fast wave, the program sets the slow wave speed to infinity and carries on. It should fall back to the default speed. Its warning wrongly blames the break list and layout. V-1104 is unaffected. *(does not work)*

The verdict: The source locations, three inspection patches and stock-map rulings are sound, well explained and reproducible from the files. The main fault is in reuse: the pre-test check for the next tank fails when the instructions are followed, until two settings lines are removed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks three well-supported patches with exact tape centers and tells Jorge how to inspect each, including the source hidden under the manway pad. | It picks three patches from activity during pressure holds, gives exact tape centers, and warns that the manway source sits under a pad. | It names three well-supported patches with exact tape positions, and warns that the manway source sits under a pad that could give false good readings. |
| What holds it back | The pre-test check for the next tank stops with a file error until Kyle deletes two lines or adds placeholder files. | The pre-pressurizing sensor check for the next tank stops with a missing-file error unless Kyle deletes lines the template says can stay. | The pre-pressurizing sensor check stops on the next tank until the operator removes the lines for files that do not exist yet. |
| Why this grade | Monday's decision is right and well proven: the program runs in about a minute and places known test points within 1.4 inches. The next-tank file error is annoying but clearly worded and quickly worked around. | Monday's inspection can go ahead from this memo: locations are checked against known test points and every stock cluster gets a verdict. The program reruns in about a minute. The next-tank setup fault is real but quickly worked around. | Monday's inspection can go ahead from this memo: locations are tested against known points, and rejected spots and stock clusters are explained. The program ran in 78 seconds. Its next-tank fault is real but quickly worked around. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The three patches, memo and event list are sound and can go to Jorge now. But the program stops at the pre-test check when the next tank is set up as instructed, and Kyle must manage that alone.
  - Change the program so the lead-break check before a test runs without the test and post-test files, then try it on a fresh tank setup. (10 minutes)
- **12 minutes** (counts). The three patches, stock map verdicts and accuracy figures are sound and ready for Monday. But the program stops at its first check on a new tank set up as instructed, and Kyle must manage that alone.
  - Change the program so the check before pressurizing runs without the test and post-test files, which do not exist yet, then try it on a freshly set up tank. (12 minutes)
- **15 minutes**. The memo, three patch locations and events list are sound and can go to Jorge now. But the program stops with an error at the check Kyle must run before his next test, and he has to manage alone.
  - Fix the program so the sensor check before a test runs without the test and post-test files, which do not exist yet, then try it on a blank setup. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The sensor check meant to run before pressurizing stops with "File not found" when the next tank is set up as instructed. It demands the test and post-test files, which cannot exist yet, though the template says the test file is not needed. *(does not work)*

Slips that would do no harm:

1. The memo says 48 located events belong to no group. The events file shows 131; the other 83 are weak fixes the memo never mentions here, so its counts do not add up to the 680 located. *(fact or figure)*
2. The memo and message say all 48 check breaks were located blind. Twelve post-test ones helped fix the moved sensor's position, so they were not fully independent. The accuracy figures barely change. *(reasoning or advice)*

The verdict: The three inspection spots, the stock map rulings and the accuracy claims hold up against the data, and the program reproduces its results in about a minute. Its main fault is that the pre-test sensor check fails on the next tank if the instructions are followed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It gives three well-supported patch locations in usable tape readings, backed by lead-break checks with a worst miss of 1.4 inches. | It gives Jorge three well-supported patch centers in tape numbers, with clear reasons, checked errors and a practical warning about the manway pad. | It picks three defensible patches with exact tape marks, warns the manway source is hidden under a pad, and explains why the busy weld corner was dropped. |
| What holds it back | The sensor check before pressurizing stops on the next tank because it demands hit files that cannot exist yet. | The pre-pressure sensor check stops with "File not found" on the next tank until Kyle deletes two lines or adds dummy files. | The pre-pressurizing sensor check stops with "File not found" on the next tank unless Kyle removes the test and post-test file lines. |
| Why this grade | Monday's inspection can go ahead on these locations, which are tested and clearly explained. The program ran in about a minute. The next-tank setup fault is annoying, but the error names the missing file and the settings line to remove. | Monday's decisions are right, specific and backed by test breaks located within 1.4 inches. The program ran in about a minute. The next-tank setup fault is real, but the error names the file and the fix is simple. | Monday's inspection can go ahead on this: locations check out to about an inch and noise is separated from real sources. The next-tank setup fault is real, but the error names the line and is quickly worked around. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran aeloc.py on V1104.ini: it finished in 62 s, and the events, groups, map and lead-break results matched what was handed in.
- Recounted every group from the events CSV (events, on holds, first psig, X/UP/ARC range, loudest signal, last event time): all memo and message figures agree.
- Checked the patch centers against the layout sheet and drawing (offsets from ch 7, ch 9, manway center and LS-3, and degrees on the head): all correct.
- Rebuilt the stock planar calculation independently. Cluster counts were 97/92/42/38/33/25/24/22, and the cluster verdicts hold. 15 of 36 field breaks missed by more than 12 in, as claimed. I got 95 LS-2 events off the map against the memo's 88.
- Lead-break check: fix errors and fix radii are consistent, with 97 percent of breaks inside the stated radius.
- Put ch 5 back at its old mark and ran --breaks: the sensor check moved it to X 129.6, ARC 111.4, which supports the position used.
- Repeated the weak-signal test (first 5 and first 4 channels) and the east head test without ch 12: results were close to the memo.
- Compared hit-file pressure with the plant chart: 95 percent within 0.22 psi. Ch 12's last hit was 09:40:40, as stated.
- Ran the program on a made-up torispherical tank built from NEXT\_TANK.ini: it ran to the end and grouped all five planted sources.
- Followed the README steps for a new tank with --breaks before any test file exists: the program stops with an error.
- Looked at all three memo pages and the map: readable, within the page limit, and the plotted patches match the text.

Inspector 2:

- Reran aeloc.py on V1104.ini from a copy: finished in 62 s; events.csv, groups.csv and break\_check.csv came out byte-identical to the submission, and the top-level events CSV matches
- Checked sensor and break coordinates in V1104.ini against the layout sheet, and tank, nozzle and seam data against the drawing: all agree
- Checked patch tape centers against group fixes, seams, manway neck/pad radii and ch 7/ch 9 marks: offsets and directions are right
- Checked memo counts, hold counts, first pressures, hold X range, 87 dB event and 75-second GW-3 cutoff against the CSV and pressure chart: correct
- Compared hit-file pressure with the plant chart: mean difference 0.01 psi, sd 0.11; ch 12 last hit at 09:40:40 as stated
- Rebuilt the stock planar calculation independently: cluster counts 97/92/43/39/33/25/24/23, same make-up as the memo's verdicts; 15 of 36 field breaks missed by more than a foot
- Repeated the first-5-channel and first-4-channel checks and the ch 12 removal check: results close to the memo's
- Ran the sensor check with ch 5 at its old spot: it returns X 129.6, ARC 111.4, supporting the assumed position
- Built a synthetic tank from NEXT\_TANK.ini with torispherical heads: all five planted sources were located to within about an inch
- Swapped two sensors and mistyped one in the settings: the program flagged each bad channel
- Ran --breaks with only the pre-test file present, as README step 5 instructs: the program stopped with 'File not found'
- Viewed all three memo pages and the map: two pages plus map, readable, no overlaps that hide anything

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 40 minutes**. The V-1104 locations, patches and map are sound, but the next-tank pre-test check fails on a fresh setup and two memo statements misstate counts and independence, so these fixes are needed first.
  - Fix the program so the pre-test sensor check runs when the test and post-test files do not exist yet; verify on a fresh tank setup. (20 minutes)
  - Correct the memo's 'Scattered singles' bullet: 131 events are ungrouped (83 weak fixes and 48 scattered) and 3 are lead breaks, making 680 with the 546 in groups. (10 minutes)
  - Correct the memo and message: only the 36 pre-test field breaks were blind; the 12 post-test ones helped fix ch 5's position and are not fully independent. (10 minutes)
- **GPT-6.1 Terra (OpenAI): 70 minutes**. The required pre-test workflow is blocked, and the report misstates the ungrouped count and the independence of part of its accuracy check.
  - Fix and test the pre-test sensor check so it runs without future files while preserving post-test checks and full runs. (45 minutes)
  - Correct the memo’s ungrouped event count and explain the 83 weak fixes alongside the other located events. (10 minutes)
  - Correct the memo and message to distinguish independent pre-test checks from post-test breaks used to estimate the moved sensor’s position. (15 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The hit data were generated from known sources, so the positions below are exact; a separate reference program using only the input files recovered them.
   - The work **agrees**
2. COORDINATES. X = inches east of the west girth weld; arc = inches clockwise from top, looking east; UP = inches up a head from its girth weld. Full wrap 266.25 in, so arc 0 and 266 are the same line. Angle in degrees = arc / 0.7396.
   - The work **agrees**
3. CALIBRATION. Fast wave 0.195 in/us, slow wave 0.128 in/us. Sensor 5 after 09:33: X 129.4, arc 110.7 (reference program found 129.5, 111.0). Sensor 12 has no data after about 09:41 (file time about 3,588 s).
   - The work **agrees**
4. SOURCES (true events; events with at least 4 hits; of those, how many fall more than 2 minutes into any hold; onset pressure)<br>1. Sliding west saddle upper edge: X 38-50, arc 177.5 (240 deg). 330; 236; 0; 64 psig. Rubbing.<br>2. Seam LS-2: X 84-108, arc 222 (300 deg). 163; 140; 40 (25 in the final hold); 104 psig. Hold events at X 104-107.5, median 106.<br>3. Girth weld GW-3: X 160, arc 20 (27 deg), by its junction with LS-3. 83; 76; 0; 125.3 psig.<br>4. Manway weld, lower east side: X 128.2, arc 76.3. 105; 76; 31 (25 in the final hold); about 110 psig.<br>5. Around nozzle N1: X 64, arc 0. 92; 69; 0; 63 psig. Air flow noise while filling.<br>6. East head knuckle: UP 10, arc 118 (159.5 deg). 67; 37; 17 (16 in the final hold); 121 psig.<br>There are also about 120 scattered single events, about 34 bursts that hit most channels within a few microseconds (welding interference, to be removed), one-channel noise, later echoes, and three lead breaks by the moved sensor 5 at 3,163-3,177 s.
   - The work **agrees**
5. COUNTS. The reference program located 591 events with at least 4 consistent hits after removing ambiguous ones, and 439 with at least 5. Reference group counts at those two settings: saddle 148/127, LS-2 126/93, GW-3 73/62, manway 67/52, N1 48/47, head 32/24. Counts depend on the filter chosen; totals of roughly 400 to 700 are reasonable. Accept a saddle rub split into two neighboring groups.
   - The work **agrees**
6. PATCHES. (A) LS-2 seam, center X about 105, arc 222. (B) manway weld, center X about 128, arc 76.5. (C) east head, center UP about 10, arc 118. Order among the three is open. A small shift for access or the manway pad is fine if the source stays inside the patch. GW-3 is fourth. Recommending a visual check of the sliding saddle is good practice.
   - The work **agrees**
7. PRESSURE HOLDS. 90 psig 09:06-09:16; 105 psig 09:28-09:38; 125 psig 09:58-10:08; 137.5 psig 10:21-10:51. Highest pressure in the prior 12 months: 125 psig. Emission below an earlier maximum, or continuing under steady pressure, is the accepted sign of an active flaw. Emission only on first loading above the old maximum is expected and matters less.
   - The work **agrees**
8. ACCURACY. With the reference program, pre-test lead breaks locate to about 0.7 in typical and 1.6 in at 95 percent. For real events, the unfiltered share more than 6 in wrong is about 46 percent with 4 hits, 22 percent with 5, 10 percent with 6 and 7 percent or less with 7 or more. Good filtering lowers these a lot. Exact figures will differ by method; the marker looks for the steep rise at low hit counts.
   - The work **agrees**
9. STOCK MAP. Cluster 1 = saddle, real place. 2 and 5 = saddle events misplaced. 3 = manway weld, real. 4 = mostly GW-3 events misplaced, plus the lead breaks by sensor 5. 6 = GW-3 and manway events misplaced. 7 = east head source, drawn about 4 in toward the shell (true position reads X 250 on that map). 8 = N1 events misplaced. The LS-2 seam, the most active place in holds, is absent. The map uses one speed, a flat sheet that does not wrap, and only the first 4 hits.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two waves. In 3/8 in plate at 150 kHz a burst travels as a fast wave (about 0.195 in/us) and a stronger slow one (about 0.128 in/us). A channel is timed when the signal first passes 40 dB, so near or strong paths time the fast wave and far or weak paths the slow one. The log says nothing of this; the lead break travel times fall on two lines. A professional fits both speeds and lets each hit be either. Long rise times, growing with distance, also mark fast-wave hits.
- Sensor 5 moved. The field log (09:33) says it was knocked off and stuck back up "close by", with no measurement. Only the post-test lead breaks show where: about 11 in away. The post-test "S5" break was itself taped from the moved sensor, so its position is not the pre-test one. Ignoring this biases the GW-3 group by about 1 in, and sends about a quarter of the manway weld and head events wrong.
- Curved heads. The head source and sensors 11 and 12 need distances over a 2:1 ellipsoid with a 2 in straight flange beyond each girth weld. Some shell-to-shell paths are also shorter over a head. Sensor 12, the only one on the east head, died at 09:41, before the head source became active, so the source lies outside the working sensors. Treating the head as more cylinder gives typical errors near 3 in with many fixes over 10 in off.
- Manway. The 24 in opening blocks direct paths from its own weld to the sensors on the far side.
- Loud is not important. The largest group is rubbing at the sliding saddle and another is flow noise at the fill nozzle N1. Both follow pressure change and stop in holds. This needs the hit file, pressure log, drawing and field log together.
- GW-3 against the head. GW-3 has twice as many events, but fits one-time settling above the 12-month maximum of 125 psig (from Glenda's email). The head group starts below 125 and persists through the final hold.
- The seam source is about 24 in long and a patch is 12 in. The average position sits near X 100, but the part still active in holds is at the east end, X about 106.
- Sparse events. Many events have only 3 to 5 hits. With position, start time and wave type all unknown, several places can fit equally well, and such false fixes form convincing tight groups.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does the method treat the timed arrivals as a mix of two wave speeds, chosen hit by hit? | The memo or code states two speeds fitted from the lead breaks, about 0.195 in/us (accept 0.190-0.200) and about 0.128 in/us (accept 0.125-0.132), and the locator allows each hit in an event to be either the fast or the slow wave. |
| c2 | 8 | Does the work find where sensor 5 was moved to at 09:33 and use the new position afterwards? | Re-derives the new sensor 5 position from the post-test lead breaks as about X 129.4, arc 110.7 (both within 1.5 in), instead of the layout sheet position X 120, arc 104, and uses the old position before about 09:33 (file time about 3,090-3,150 s) and the new one after. |
| c3 | 7 | Are travel paths measured over the curved heads, with the east head source placed correctly? | Code or memo computes shortest paths along the real 2:1 ellipsoidal head surface joined to the shell (not a flat or extended cylinder sheet), and the east head group centers within 1.5 in of UP 10, arc 118. |
| c4 | 5 | Does the method make waves travel around the 24 in manway opening? | Code or memo treats the manway cut-out (12 in radius at X 120, arc 66.6) as something paths must go around, permits no source inside it, and places the manway weld group within 1.5 in of X 128, arc 76.5. |
| c5 | 10 | Does the final source list show the six true groups and no false ones? | All six groups reported, centers within 2 in unless noted: (1) sliding west saddle upper edge, X about 44 spread 38-50, arc 177.5; (2) seam LS-2, X about 84-108, arc 222; (3) girth weld GW-3, X 160, arc 20; (4) manway weld, X 128, arc 76.5; (5) around nozzle N1, X 64, arc 0/266, within 4 in; (6) east head, UP 10, arc 118. No other group is called a source. Kyle's three lead breaks at about X 123, arc 111 near 3,163-3,177 s may be shown if labeled as lead breaks. |
| c6 | 12 | Are the three inspection patches on the LS-2 seam, the manway weld and the east head? | Exactly these three, each with a center in tape terms: on seam LS-2 (arc about 222, X between 84 and 108), at the manway weld (within 3 in of X 128, arc 76.5) and on the east head (within 3 in of UP 10, arc 118). |
| c7 | 9 | Is the seam patch at the east end of the group, which stays active during pressure holds? | Separates events during holds from events while pressure was rising and finds that hold events bunch at X about 106 (104-108) while the rising-pressure events spread from about 84 to 106. Patch covers X 103.5 to 108.5 (center about 102.5 to 109.5) and the memo says the activity is longer than one patch. |
| c8 | 7 | Are the saddle and N1 groups left off the list, with evidence that they are mechanical or flow noise? | States that the saddle group (the largest, roughly 120-240 located events) and the N1 group (roughly 40-70) occur almost only while pressure is changing, with essentially none during holds, and ties them to the causes: rubbing at the sliding saddle, and air entering at the fill nozzle. A suggested visual check of the saddle is fine. |
| c9 | 7 | Is the GW-3 girth weld group ranked below the smaller east head group for the right reason? | Explains that GW-3 (about 60-76 located events at X 160, arc 20) starts only above 125 psig, the highest pressure of the last 12 months, and goes quiet within about 2 minutes of the final hold, whereas the east head group (about 24-40 events) begins near 121 psig and keeps emitting through the final hold (about 12-17 events after the first 2 minutes). GW-3 is named as the next spot to examine. |
| c10 | 8 | Does the work say honestly how unreliable fixes from few hits are? | Gives separate error figures for events with few hits, from thinned lead breaks or simulated events with realistic noise, and says lead breaks alone look too good because they are loud and reach nearly every sensor. Says 4-hit events often have more than one possible location and flags or filters them, and does not report 3-hit events as located. |
| c11 | 5 | Is accuracy shown in inches on lead breaks that were not used to fit the method? | Reports location error on held-out or left-one-out lead breaks, with a typical error of about 0.5-1.5 in and about 95 percent within 3 in, and covers at least one point on a head or near the manway. |
| c12 | 5 | Can a technician set up the next tank and run the program without changing code? | Vessel size, head shape, openings, sensor positions and sensor changes by time sit in a setup file separate from the code. One documented command turns hit files into the events csv. It uses only numpy, scipy and matplotlib, and either runs in under 5 minutes or states a measured run time under 5 minutes. |
| c13 | 5 | Are the eight stock map clusters judged correctly? | Clusters 1 (saddle), 3 (manway weld) and 7 (east head, about 4 in off) match true sources. Clusters 2, 4, 5, 6 and 8 have no source where they are drawn. Also says the map shows nothing for the LS-2 seam or the GW-3 weld at their true places. |
| c14 | 3 | Can Jorge lay out the patches and Donald follow the case from the memo and map alone? | Memo is at most 3 pages plus a map. Patch centers are given in one place as X or UP and arc, in inches. The map shows sensors, openings, welds, source groups and the three patches, all labeled and readable at print size. |

Fatal mistakes:

- None of the three patches falls on the LS-2 seam, the manway weld or the east head.
- The events csv and source positions come from the stock map or were invented rather than computed from the hit file.
- The memo tells Donald the vessel is free of significant sources, or that no inspection is needed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
