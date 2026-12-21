# Map a copper theft crew from phone records

[All jobs](../../../README.md) › [Protective service](../../README.md) › [Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 17546

> **O\*NET task:** Evaluate records of communications, such as telephone calls, to plot activity and determine the size and location of criminal groups and members.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge five phones' carrier records to work out how many people are in a copper theft crew, where each stays, and whose phones were near seven thefts. |
|:---|:---|
| Employer (invented) | Lakehead Case Analysis, Inc., Duluth, MN |
| To hand over | Excel workbook and PDF map set with a one-page summary |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **25 minutes**, so 98.6% of a person's time is saved (three judges: 25 minutes, 25 minutes, 40 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 23 minutes, in 2 goes: the first was broken off because the service did not answer |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hi there,
>
> Thank you for picking up 26-0147 while I'm away. I start leave tomorrow and I feel much better knowing it's with you. It's the copper theft case for Det. Pamela Yang at the Northland Property Crimes Task Force. She's lovely to work with and very patient, but the case meeting is Thursday, July 16 at 10:00, so it does need to be in her hands by then.
>
> She wants to know how many people are in this group, where each of them is staying, and which phones were around for each of the seven thefts. Her questions and the theft list are in the work request. All the carrier returns are in, and I've put the site lists and subscriber information together for you. I haven't started any of the analysis, so there's nothing of mine to untangle.
>
> Two things go to her:
>
> 1. An Excel workbook (.xlsx) with all five phones' records merged in local time, contact counts between the numbers that matter, the overnight locations, what each phone was doing during each theft, and a roster of the people you believe are in the group with the basis for each.
> 2. A map set (PDF, letter size) with one map of where each person stays and one for each theft. Please put a single page at the front that answers her four questions in plain words. She'll print it and hand it around the table.
>
> There's no internet on the exhibit machine, so I drew a simple background file with the shoreline, highways and towns. It's plain, but it does the job.
>
> Gregory is doing the second read Wednesday morning, so please have both files to him by the end of Tuesday.
>
> Thank you again. I owe you a coffee and something from the good bakery.
>
> Luz

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BlueCrest\_CDR\_BC26-40771.csv](inputs/BlueCrest_CDR_BC26-40771.csv) · CSV table, 118 KB
- [Norvane\_CDR\_NV-2026-118834.xlsx](inputs/Norvane_CDR_NV-2026-118834.xlsx) · Excel workbook, 218 KB
- [Work\_request\_26-0147.docx](inputs/Work_request_26-0147.docx) · Word document, 39 KB
- [carrier\_records\_keys.pdf](inputs/carrier_records_keys.pdf) · PDF, 5 KB
- [cell\_site\_lists.xlsx](inputs/cell_site_lists.xlsx) · Excel workbook, 13 KB
- [subscribers\_and\_listed\_numbers.xlsx](inputs/subscribers_and_listed_numbers.xlsx) · Excel workbook, 7 KB
- [twin\_ports\_reference.geojson](inputs/twin_ports_reference.geojson) · map data, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0147\_Map\_Set.pdf](output/26-0147_Map_Set.pdf) · PDF, 768 KB
- [26-0147\_Phone\_Records\_Workbook.xlsx](output/26-0147_Phone_Records_Workbook.xlsx) · Excel workbook, 647 KB

26-0147\_Map\_Set.pdf (the first 2 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0147_Map_Set.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-0147_Map_Set.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Luz, the workbook and the map set are finished and ready for Gregory's second read. Page 1 of the maps answers Det. Yang's four questions.
>
> **What she'll learn**
> - **How many:** five people. Donald Bryant, Tyrone Lee and Anthony Le each have one phone. A fourth, "Person 3", stopped using 715-555-0168 on May 15 and started on 715-555-0131 the next day. The fifth is an unknown user of 218-555-0176.
> - **Where they stay:**
>   - Bryant is in West Duluth, not at his Proctor billing address.
>   - Lee is on the west side of Cloquet.
>   - Person 3 is in the north end of Superior.
>   - Le moved from Two Harbors to Hermantown on May 23.
>   - The fifth person's location is unknown.
> - **The thefts:** at least three of these phones were at or near every scene except Floodwood. Nothing in the records ties this group to Floodwood.
> - **Who else:** she should ask for records on 218-555-0176 first. All 84 of its contacts with our phones fall around the other six thefts. Gibson Salvage (715-555-0154) is second, because Bryant called it the next business day after each of those six. I call it a possible buyer, not a proven one.
>
> **What Gregory should look at hardest**
> - **Two gaps I left as "can't tell":** Lee's phone has no records on the night of Barnum. Bryant's has none from 10:21 p.m. to 3:57 a.m. on the night of Poplar, though it was in east Superior before and after.
> - **Person 3's name:** Beverly Howard is the account holder on the first phone only, so I did not name her as the user.
> - **Saginaw and Poplar:** the scenes sit outside the beam width Norvane lists, but that antenna is still the closest-facing one. This is noted on the Thefts sheet.
>
> **My assumptions**
> - "Night" means 10 p.m. to 7 a.m.
> - The wedges on the maps show direction. Their length is a drawing choice, because neither carrier gave coverage.
> - I took 5 hours off Norvane's UTC times. As a check, all 367 calls and texts between our phones match across both returns within 4 seconds.
>
> All 5,055 carrier rows are in the workbook, each with its source file and row number. Neither file says who prepared it, so add that if you want it shown. I haven't sent anything to Gregory or Det. Yang.
>
> Enjoy your leave.
>
> Files are in /work/output:
> - 26-0147_Phone_Records_Workbook.xlsx
> - 26-0147_Map_Set.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 3 | 1 |
| Without it | 1 hour 32 minutes | 4 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All four questions are answered plainly and correctly, the maps read in black and white, and every count traces back to the carriers' records. The slips are small, mostly disclosed inside, and would not change what the detective does next.
- **Nothing** (the middle answer). All four questions are answered clearly and correctly, and every count traces back to the phone companies' records. The slips are small, mostly disclosed elsewhere in the files, and would not change who is suspected or which records to seek.
- **25 minutes**. The main answers are sound and traceable to the phone company records. But the page handed round the meeting rules Lee out of one theft too firmly, and two statements contradict the case file or records. Fixes are short.
  - On the one-page handout, stop showing Tyrone Lee as simply "elsewhere" for Floodwood; say his phone has a gap of nearly five hours, and match the workbook grid. (10 minutes)
  - Correct the workbook note saying no earlier visit shows for Barnum: Lee's phone used that tower on May 16. Add the record number and say it is one short call. (10 minutes)
  - Correct the handout's closing line that Bryant's truck is the only other sign of a person; the Barnum video also shows three figures. Fix the similar workbook line. (5 minutes)

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **85 minutes**
  - Add the three figures on Barnum's poor video to the front page, Barnum map page and workbook, correct the "only other sign" wording, and say they match three phones but identify nobody. (15 minutes)
  - Change Lee's Floodwood entry on the front page and in the workbook grid to show the gap from 11:52 p.m. to 4:48 a.m., with a short note below. (10 minutes)
  - Correct the workbook's note on earlier visits to list Lee's May 16, 7:22 p.m. call on the Barnum tower, and mention it, with caution, beside his Barnum entries. (15 minutes)
  - Redraw the Norvane shading on every map at the carrier's listed widths, and state on the Saginaw and Poplar pages that the scene lies outside the listed beam. (45 minutes)
- **1 hour 32 minutes** (counts)
  - Correct the front-page statement, then add the three figures on poor video to the Barnum map page and the workbook's Roster and Thefts sheets, noting they identify nobody. (15 minutes)
  - Qualify Lee's Floodwood entry on the front page and in the workbook grid, stating that his phone has no record from 11:52 p.m. to 4:48 a.m. (12 minutes)
  - Recheck earlier use of the scene towers, then replace the Barnum statement with Lee's May 16, 7:22 p.m. call (R2377), and mention it on the Barnum page without overstating it. (15 minutes)
  - Redraw Norvane shading on all maps at the carrier's listed widths, explain on the Saginaw and Poplar pages that the scene falls outside the beam, and match the workbook wording. (50 minutes)
- **1 hour 37 minutes**
  - Rewrite the front-page closing note to add the three figures on Barnum's poor-quality video, and mention them on the Barnum map page and in the workbook's Barnum entries. (12 minutes)
  - Change Lee's Floodwood entry on the front page, and in the workbook grid, to show the gap from about midnight to 4:48 a.m., with a short note beneath. (10 minutes)
  - Recheck all phones for earlier use of the Esko, Allouez and Barnum towers, correct the workbook note, and add Lee's May 16 call to the Barnum entries and map page. (15 minutes)
  - Redraw Norvane's shaded areas at the carrier's listed widths on every map, and state on the Saginaw and Poplar pages that the scene lies outside the listed beam. (60 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The front page says the only other sign of a person is Bryant's truck on camera at Esko. The case file also records three figures on video at Barnum, where exactly three phones were placed. Neither file mentions this. *(fact or figure)*
2. The front page marks Tyrone Lee flatly "elsewhere" for Floodwood. His phone has no record for nearly five hours that night, long enough to drive there and back. Page 6 says so, but the one-page handout does not. *(reasoning or advice)*
3. The workbook says no earlier visit to the scene tower shows for the Barnum theft. Lee's phone did use that tower on May 16, 26 days before, and he is the one person who cannot be placed that night. *(fact or figure)*
4. The maps draw Norvane antenna coverage about 120 degrees wide, though the carrier lists mostly 65. At Saginaw and Poplar this puts the scene inside the shading when it lies outside the listed beam. Only a workbook footnote says so. *(layout or craft)*

Slips that would do no harm:

1. The table headed "Most frequent contacts" for Person 3's two phones shows only numbers both phones used. It leaves out some frequent ones, such as a number with nine contacts on the new phone only. The one-person conclusion still holds. *(missing)*
2. "At or near" is defined as using an antenna facing the scene, but three counted calls were on a neighboring antenna that does not. A footnote admits this, the maps do not show it, and other calls support the placements. *(wording)*

The verdict: The work answers all four of the detective's questions correctly, and its counts trace back to the carrier records. The handout needs fixes first: it overlooks the three people on the Barnum video, overstates Lee's absence from Floodwood, and draws some antenna coverage too wide.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It answers all four questions on one plain page and lets the detective trace every count and placement back to the exact carrier row. | Answers all four questions correctly on one plain page, with every count and placement traceable to the exact row in the phone companies' records. | It answers all four questions on one plain page and lets the detective trace every count and placement back to the carrier rows. |
| What holds it back | The front page overstates two points: it ignores the three figures on Barnum video and marks Lee "elsewhere" for Floodwood despite a five-hour gap. | The front page marks Lee "elsewhere" for Floodwood despite a five-hour gap, and overlooks the three figures on video at Barnum. | The handout overstates a few points, omitting the three figures on video at Barnum and the long gap in Lee's Floodwood record. |
| Why this grade | The main conclusions hold: five people, one phone swap, one move, six linked thefts and one unlinked. The maps read well in black and white. The slips need small wording fixes and don't change the answers. | It gets the group, the swapped phone, the move and the unlinked theft right, and the detective can trace everything for warrants. The missed video clue and some overstated certainty need small fixes, not a redo. | The main answers hold up: five people, one changed phones, one moved, and Floodwood stands apart. The maps print well in black and white. The missed Barnum video and over-wide antenna shading need fixing but change no main conclusion. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The detective's four questions are answered soundly and every count traces back to carrier records. Two statements are wrong, though: one hides a lead on Lee, the other overlooks video evidence. Both are quick wording fixes.
  - Correct the workbook's statement that no phone visited the Barnum area before that theft, and add Tyrone Lee's May 16 call there to the workbook and Barnum page. (15 minutes)
  - Correct page 1, which calls Bryant's truck the only other sign of a person, and mention the video of three figures at Barnum there and on the Barnum page. (10 minutes)
- **25 minutes** (counts). The main answers are sound, clear and traceable to the phone records. But two statements are untrue, one about the only person not placed at Barnum, and investigators will rely on them for warrants. Both are quick to fix.
  - Correct the workbook's statement that no phone visited the Barnum area earlier: Tyrone Lee's phone was there May 16. Add this to his Barnum entries in both files. (15 minutes)
  - Rewrite the front-page line calling Bryant's truck the only other sign of a person, and mention the three figures on video at Barnum there and on the Barnum page. (10 minutes)
- **40 minutes**. The main answers are sound and traceable to the phone records. But two statements are wrong, one hiding a lead on Lee, and two maps overstate how well the antenna covers the scene. All are quick fixes.
  - Correct the workbook's statement that no phone visited Barnum before that theft, and add Tyrone Lee's May 16 call there to the Barnum map page. (15 minutes)
  - Correct page 1's claim that Bryant's truck is the only other sign of a person, and mention the video of three figures there and on the Barnum page. (10 minutes)
  - Say on the Saginaw and Poplar map pages that the shading is wider than one carrier's listed beam, and that the scene lies outside that beam. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says no phone made an earlier visit to the Barnum theft area. Tyrone Lee's phone used the Barnum tower on May 16, 26 days before. He is the one person the work cannot place that night, so the detective misses a lead. *(fact or figure)*
2. Page 1 says the only other sign of a person is Bryant's truck on camera at Esko. The work request also records video of three figures at the Barnum theft, which matches the three phones found there. Neither file mentions it. *(fact or figure)*
3. The maps draw one carrier's antenna beams about 120 degrees wide, though it lists 65 or 90. At Saginaw and Poplar this puts the scene inside the shaded area when it lies outside the listed beam, and the printed pages do not say so. *(layout or craft)*

Slips that would do no harm:

1. The Esko theft map shows Anthony Le's phone on the west-facing Two Harbors antenna, but both times quoted beside it were on the north-facing one. He was 39 miles away either way. *(fact or figure)*

The verdict: The work answers all four of the detective's questions correctly, and its counts trace back to the carrier records. But it misses Lee's earlier visit to Barnum, overlooks the Barnum video, and draws some antenna beams too wide on the maps. Fix these before the meeting.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It answers all four of the detective's questions correctly on one plain page, with every count and placement traceable to carrier rows. | One plain page answers all four questions correctly, and almost every count or placement can be traced to a numbered carrier row. | Page 1 answers all four of the detective's questions in plain words, and every placement traces back to a numbered carrier row. |
| What holds it back | It wrongly says no phone visited the Barnum area earlier, and the maps draw one carrier's antenna beams wider than listed without saying so. | It wrongly says no earlier visit shows at Barnum, missing Lee's May 16 tower use, and draws Norvane's antenna beams wider than listed. | It wrongly says no phone visited the Barnum area beforehand, and the maps draw one carrier's antenna beams wider than listed without saying so. |
| Why this grade | It gets the hard parts right: five people, one who swapped phones, one who moved, and one theft that doesn't fit. Gaps are admitted honestly. The missed lead and wide map beams need fixing but change no main answer. | It gets the hard parts right: one person behind two phones, Le's move, the unlinked theft, and honest "can't tell" gaps. The missed Barnum visit and wide beams need fixing but change none of the main answers. | It gets the hard calls right: one person on two phones, a hidden fifth person, Floodwood unlinked, and gaps admitted. The missed Barnum visit and over-wide beams are real faults but change none of the main answers. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 5,055 carrier rows from the two returns and compared them with the Records sheet: local times, durations, other numbers, cells and source rows all match. The UTC minus 5 hours conversion is right.
- Matched calls and texts between the five phones across both returns: 367 pairs, 1 to 4 seconds apart, as claimed.
- Recalculated the workbook in LibreOffice: no errors and no differences from the saved values. Pair counts, voicemail exclusion, Person 5 counts (84 in all; 11/7/8/0/12/7/8 by theft) and Gibson counts (15) agree with mine.
- Worked out the overnight tower for each night myself: Bryant West Duluth, Lee Cloquet West, Person 3 North End on both phones, Le moved May 23. The nights counts agree once the stated tie rule is applied.
- Placed every phone for all seven thefts from the raw rows: the at or near / elsewhere / cannot place grid, the first and last times and the distances all hold.
- Checked the 0168 to 0131 handover: last handset use May 15 at 8:33 p.m., 13 of the top 15 contacts shared, 88% overlap. All correct.
- Checked Gibson's next-business-day calls and the six South Superior tower days: correct (38 records on 6 days).
- Searched for every use of the scene towers outside the theft nights: found one Lee record at Barnum that the workbook says does not exist.
- Measured the map wedges against the beam widths in the Norvane site list: the Norvane wedges are drawn about 120 degrees wide, but the list gives 65 or 90.
- Looked at all nine map pages: they read in black and white, and labels, scenes and towers are in the right places.

Inspector 2:

- Rebuilt all 5,055 carrier rows from the two returns and matched them to the Records sheet: no missing rows, and no differences in time, duration, other number or cell
- UTC minus 5 hours conversion: correct. All 367 in-group calls and texts pair up across the two returns within 4 seconds
- Theft-window flags and nearest-tower counts for all seven thefts: match my own calculation
- At-or-near / elsewhere / can't-tell grid: agrees with the carrier rows. No phone ever used a Floodwood tower
- Contact counts, parts A, B and D, recomputed: all agree. The Person 5 total of 84 and the Gibson Salvage total of 15 agree
- Overnight counts recomputed (69/73, 19/23, 33/33, 21/25, 39/40, 35/36): all agree. Le's move on May 23 is confirmed
- 0168 to 0131 handover: 13 of the top 15 contacts are shared and the overlap is 88%. Both confirmed
- Distances from scenes to home towers, and bearings from towers to scenes: recomputed and correct
- Scene-tower use outside the theft nights, checked against the Thefts sheet notes: one visit was missed (Lee, Barnum, May 16)
- All nine map pages viewed: readable in black and white. Wedge widths and directions compared with the site list
- Scene notes in the work request compared with both files: the Barnum video is not mentioned in either

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Merged record base: 5,055 carrier rows (Norvane 3,787: 0142=1,768, 0185=1,320, 0168=699; BlueCrest 1,268: 0117=751, 0131=517). Norvane is UTC, so subtract 5 hours; BlueCrest is already local. Removing 1,395 data sessions, 62 voicemail-forward (VMF) rows and 367 second copies of calls/texts between two target phones leaves 3,231 unique calls and texts.
   - The work **agrees**
2. Group size: five people using six phones. (1) 218-555-0142, Donald Bryant, the hub; (2) 218-555-0117, Tyrone Lee; (3) one unnamed user of 715-555-0168 and then 715-555-0131; (4) 218-555-0185, Anthony Le; (5) unidentified user of 218-555-0176. Users are inferred from subscriber names and not confirmed; 0168 is in Beverly Howard's name, which does not show she used it.
   - The work **agrees**
3. Phone change: 715-555-0168 was last located on May 15, 2026 (8:33 p.m.) and 715-555-0131 was activated May 16. 19 of the old phone's top 20 contacts reappear on the new one, and both stay overnight at Superior North End. After May 15 the old phone shows only unanswered inbound calls.
   - The work **agrees**
4. Unique contacts with the hub 0142: 0131=98, 0117=89, 0168=69, 0185=57, 0176=39. First contact between 0142 and 0185 is April 28, after theft 1, so 0185 appears to have joined later.
   - The work **agrees**
5. Overnight areas (10 p.m.-6 a.m., theft nights excluded): 0142 West Duluth/Spirit Valley, about 87% of located events, not his Proctor billing address; 0117 Cloquet, west side (thin overnight data, 16 events); 0168/0131 Superior North End; 0185 Two Harbors through the night of May 22-23, then Hermantown from the night of May 23-24; 0176 unknown because no call detail is held.
   - The work **agrees**
6. Phones on sectors serving the scene: theft 1 Esko 0142, 0117, 0168; theft 2 Knife River 0142, 0168, 0185; theft 3 Allouez 0142, 0117, 0168; theft 5 Saginaw 0142, 0117, 0131, 0185; theft 6 Barnum 0142, 0131, 0185; theft 7 Poplar 0117, 0131, 0185. Elsewhere: 0185 in Two Harbors for thefts 1 and 3; 0117 in Cloquet at 1:47 a.m. for theft 2. Undetermined: 0117 for theft 6 (no activity 9:38 p.m.-6:31 a.m.); 0142 for theft 7 (Allouez 10:21 p.m., silent, East End 3:57 a.m., so travel is consistent but it is not placed at the scene).
   - The work **agrees**
7. Theft 4 (Floodwood, May 21-22) is not supported by the records: all four active phones were in their home areas during the window, with no contacts within the group and none with 0176. It should not be attributed to the group on these records.
   - The work **agrees**
8. Next records: 218-555-0176 first. It has 84 contacts, all on the day of or day after the six linked thefts, with every target phone, including calls while those phones were at the scenes. Second, 715-555-0154 (Gibson Salvage & Hauling, Reggie Gibson): 15 contacts, with 0142 calling one or two days after each of the six thefts and appearing on South Superior sectors those days. This is a possible outlet and not counted as a crew member. Virginia Watkins (0123) is family contact only.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
