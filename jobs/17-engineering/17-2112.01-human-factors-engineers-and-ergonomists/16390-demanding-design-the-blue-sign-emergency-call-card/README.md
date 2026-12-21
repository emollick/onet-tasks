# Design the blue-sign emergency call card

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Human Factors Engineers and Ergonomists](../README.md) › demanding assignment for O\*NET task 16390

> **O\*NET task:** Design cognitive aids, such as procedural storyboards or decision support systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The card treats dark lights and raised gates with no train as normal, so no train is warned. The note never tells approvers that a crossing without power looks identical; 8 of 14 such logged calls were real failures. *What could happen:* Drivers and pedestrians could be hit at a crossing without power, because the dispatcher logs the dark lights as normal and trains arrive at full speed with no warning.

| What was asked | Design a two-sided desk card and a crossing finder for train dispatchers taking crossing emergency calls, with a short note defending the choices. |
|:---|:---|
| Employer (invented) | Chicago, Calumet & Stickney Terminal Railway, Chicago, IL |
| To hand over | 11 x 17 two-sided card (PDF), 47-crossing finder (PDF), two-page design note (Word) |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 42) |
| Left for a person after the AI | **85 minutes**, so 96.3% of a person's time is saved (three judges: 80 minutes, 85 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#blue-sign-card**, Monday, November 9, 2026
>
> **Tamika Castillo** 8:12 AM  
> Morning. We're replacing the desk card dispatchers use when somebody calls the number on a blue crossing sign. The 2021 card is in the folder. Nobody uses it, and I want the new one at both desks before the snow.
>
> **Tamika Castillo** 8:15 AM  
> I need three things from you:
>
> 1. **The card.** PDF, 11 x 17, two sides, color, ready for the print shop. It goes in the card stand. Whoever picks up the phone has to be able to work the call from it, on any shift.
> 2. **The crossing finder.** PDF, 11 x 17 or letter. It lives on the pull-out shelf. It covers all 47 crossings on the list. The caller says where they are, and the dispatcher finds who to warn, how to reach them, and which police and signal desk to call.
> 3. **A design note.** Word, two pages at most, to me and Bradley Bailey. Tell us the main choices you made and why, what you did with each comment people sent in, where the card departs from OP-14, and anything we have to settle or fix before it goes to the desks.
>
> **Gloria Peters** 8:21 AM  
> I put in the call log, nine call transcripts and my notes from talking to the dispatchers. The phone lists are current. I checked them last month.
>
> **Jerry Abebe** 8:24 AM  
> Console measurements and print shop limits are in my survey.
>
> **Tamika Castillo** 8:31 AM  
> The card covers obstructions and warning system trouble. Leave out collisions, that's OP-9. You don't need to rewrite OP-14, George will do that from your note. If somebody's comment can't be done, say so and say what you did instead. I'd like all three by Friday the 20th.
>
> **Tamika Castillo** 8:33 AM  
> Everything's in the inputs folder. Use the old card for anything you like, but don't feel you have to keep any of it.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Blue\_sign\_inspection\_Oct2026.csv](inputs/Blue_sign_inspection_Oct2026.csv) · CSV table, 4 KB
- [Call\_transcripts.docx](inputs/Call_transcripts.docx) · Word document, 40 KB
- [Console\_survey\_dispatch\_room.pdf](inputs/Console_survey_dispatch_room.pdf) · PDF, 5 KB
- [Crossing\_list\_Aug2026.xlsx](inputs/Crossing_list_Aug2026.xlsx) · Excel workbook, 10 KB
- [Current\_desk\_card\_2021.pdf](inputs/Current_desk_card_2021.pdf) · PDF, 3 KB
- [Dispatcher\_interviews.docx](inputs/Dispatcher_interviews.docx) · Word document, 37 KB
- [ENS\_call\_log\_2025-2026.xlsx](inputs/ENS_call_log_2025-2026.xlsx) · Excel workbook, 24 KB
- [Emergency\_contacts.xlsx](inputs/Emergency_contacts.xlsx) · Excel workbook, 8 KB
- [FW\_Comments\_on\_new\_desk\_card.eml](inputs/FW_Comments_on_new_desk_card.eml) · email, 3 KB
- [OP-14\_rev6\_Crossing\_Emergency\_Calls.docx](inputs/OP-14_rev6_Crossing_Emergency_Calls.docx) · Word document, 39 KB
- [Timetable\_12\_Special\_Instructions.pdf](inputs/Timetable_12_Special_Instructions.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Blue\_sign\_card.pdf](output/Blue_sign_card.pdf) · PDF, 63 KB
- [Crossing\_finder.pdf](output/Crossing_finder.pdf) · PDF, 73 KB
- [Design\_note.docx](output/Design_note.docx) · Word document, 40 KB

Blue\_sign\_card.pdf (the first 1 of 2 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Blue_sign_card.pdf, page 1" width="420"></a>

Crossing\_finder.pdf (the first 1 of 2 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="Crossing_finder.pdf, page 1" width="300"></a>

Design\_note.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="Design_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Tamika, the card, the crossing finder and the design note are done. The PDFs are formatted for the print shop, but please don't print until the points below are settled.
>
> **Fix now, card or no card**
> - **Ashland and Indiana:** the blue signs at these two crossings carry each other's numbers. On October 6 that sent police and GLW to Indiana for a boat that was on the track at Ashland.
> - **119th St:** these signs show 800-555-0118, not our emergency line. Someone should dial it today and see who answers.
>
> **What changes for dispatchers**
> - **Trains are warned first.** In 107 of 132 logged calls, the form was filled in and police called before anyone called a train. The first train was reached a median of about 4 minutes after the phone was answered. In the 25 calls where trains came first, it was about 1 minute.
> - **The finder lists direct police lines.** At least four 911 calls in the log were answered by Chicago and had to be transferred.
>
> **Bradley's request is not on the card.** Waiting for a second report before stopping a train conflicts with OP-14. Of his 32 "nothing there" calls, only 5 were unfounded, and in 19 others there was evidence something had been on the crossing. Instead, the card tells the dispatcher to ask the stopped crew, who can release the crossing if they can see all of it.
>
> **Questions to settle before it goes to the desks**
> 1. Do Bradley and George approve stopping on the first report, the radio scripts, sounding the horn in quiet zones when signals fail, and the "no train came" rule? I wrote the card as if they do. The federal horn rule is from memory, so George should check it.
> 2. Will GLW take our calls for the Riverdale track it now leases, hold its trains and block the track?
> 3. Should dispatchers key both radio channels within 1.5 miles of a channel sign? The timetable says half a mile; I added a mile for stopping distance.
> 4. Who protects the two Summit crossings where there is no CTC, and how do we reach yard engines at Hawthorne?
>
> No dispatcher has tried the card yet. Run it on one night shift with the lights down before printing. Ask for matte laminate, because gloss shows glare in the stand.
>
> The note also covers the other comments, the OP-14 departures and the smaller sign repairs.
>
> Files are in output/:
> - Blue_sign_card.pdf
> - Crossing_finder.pdf
> - Design_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The lookup sheet and note are sound, and the card's order is right. But the card's front leaves gaps in safety instructions that a dispatcher working alone would follow word for word, so those need correcting before approval.
  - Rework the "no train came, lights off is normal" line so it clearly means no radio or police steps, and make dispatchers check for signs of a power failure first. (20 minutes)
  - Tell the approvers in the note that a crossing without power looks the same as a normal one, and that 8 of 14 such logged calls were real failures. (10 minutes)
  - Give a gate reported snapped off or damaged, with no train seen, a clear place in one of the three boxes on the front. (15 minutes)
  - Add to the front radio script for stuck or broken signals that a train being pushed needs a crew member on the ground stopping traffic. (15 minutes)
  - Make the card and finder give one instruction for the three crossings on leased track: what to ask the other railroad, and when trains are held or slowed. (15 minutes)
  - Move the request for police to direct traffic at failed signals to the front, beside the police call. (5 minutes)
- **85 minutes** (counts). The layout, crossing finder and note are sound and usable. But the card's front, used under pressure, leaves out a train-safety rule and handles some common reports unclearly, so its wording needs correcting before approval and printing.
  - Add to the front radio script for stuck or broken signals that a train being pushed needs a crew member on the ground stopping traffic, not just 15 mph. (20 minutes)
  - Give a gate reported snapped off or damaged when no train has come a clear place in one of the three boxes on the card's front. (15 minutes)
  - Separate the "no train came, lights off is normal" line from the stop order, and say plainly to skip the radio and police steps. (15 minutes)
  - Tell approvers in the note that a crossing without power looks the same as a normal one, with the logged failures, so they can decide that rule knowingly. (15 minutes)
  - Move the request for police to direct traffic at failed signals to the front, beside the police call. (10 minutes)
  - Make the card's Button G instruction match the finder: for the three leased-track crossings, ask the other railroad to hold its trains and block the track. (10 minutes)
- **1 hour 45 minutes**. The layout, crossing lookup and note are sound and usable. But dispatchers act straight from the card's front, and it omits a safety rule, leaves a common report unplaced and could trigger wrong orders.
  - Add to the front radio script for stuck or broken signals that a train being pushed needs a crew member on the ground stopping traffic. (20 minutes)
  - Give the "no train came, lights off" case its own place, saying log it, tell signals, and skip the radio and police steps. (25 minutes)
  - Reword the boxes so a gate reported snapped off or damaged when no train has come clearly belongs in one of them. (15 minutes)
  - Tell approvers in the note that a crossing without power looks the same as a normal one, give the log figures, and suggest a safeguard. (20 minutes)
  - Make the card match the finder for the three leased-track crossings: ask the other railroad to hold its trains and block the track. (15 minutes)
  - Move the request for police to direct traffic at failed signals to the police call on the front of the card. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The front radio script for stuck or broken signals tells all trains to pass at 15 mph. A train being pushed, engine at the rear, needs a crew member on the ground stopping traffic. That rule appears only on the back. *(fact or figure)*
2. A gate reported snapped off when no train has come fits none of the three boxes. Box C requires a train, and box B's no-train line requires no damage. Dispatchers had asked for exactly this to be made clear. *(missing)*
3. The card treats dark lights and raised gates with no train as normal, so no train is warned. The note never tells approvers that a crossing without power looks identical; 8 of 14 such logged calls were real failures. *(reasoning or advice)*
4. For the three crossings on track leased to another railroad, the card says to pass on the same message, such as 15 mph. The finder says to ask that railroad to hold its trains. A dispatcher gets two different instructions. *(reasoning or advice)*
5. The request for police to direct traffic at failed signals is only on the back of the card. The police call is made from the front, so it will be over before the dispatcher reads it. *(layout or craft)*
6. The "no train came, lights off is normal" line sits directly above the stop-and-flag order. The card never says to skip the radio and police steps, so a dispatcher could stop trains for a working crossing. *(layout or craft)*

Slips that would do no harm:

1. W 138th St is a public crossing with warning signs only, no lights or gates. The finder shows just "none" under signals and puts the explanation only on private roads, so a "no lights" report could be misread. *(missing)*

The verdict: A strong, readable card and an accurate crossing finder that put warning trains first, with an honest note. Before use, the card needs fixes for pushed trains, broken gates with no train, conflicting instructions on leased track, and an undisclosed risk in its \"normal\" rule.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It uses the call log to put warning trains first, and backs this with a finder that catches swapped signs, duplicate streets and leased track. | It puts warning trains first, with ready radio scripts in large type, and backs that order with solid evidence from the call log. | It puts warning trains first, backs that with call-log evidence, and gives a finder that catches swapped signs, leased track and duplicate street names. |
| What holds it back | The front of the card mishandles some signal reports: a snapped gate with no train fits no box, and pushed trains get the wrong order. | The front leaves gaps in safety instructions: trains being pushed, gates snapped off with no train, and crossings on leased track. | The front mishandles some fault calls: a snapped gate with no train fits no box, and dark lights are called normal without telling approvers the risk. |
| Why this grade | All three pieces are usable, well reasoned and readable at the desk, and they push back soundly on a risky request. Several gaps in the signal-trouble wording need fixing before printing, though the note already holds release for approval. | All three pieces are usable and well reasoned, and they catch swapped signs and wrong phone numbers. Several card instructions need correcting before printing, but the note already holds release for approval and a night trial. | All three pieces are usable, readable from the desk and well researched, and the note holds release until key rules are approved. Several gaps in the signal-failure instructions need correcting first, which keeps it from the top grade. |

<details>
<summary>1 report that did not hold when checked</summary>

- The note raises unreachable yard engines only for Hawthorne, channel 5. Oak Lawn (channel 6) and Clearing East (channel 7) have the same gap and are not mentioned. The finder gives no warning at any of the nearby crossings, so a dispatcher who keys the listed channel will think every train has been told.
  - Dropped: Yard limits cover only Hawthorne (to MP 2.3) and Summit, both raised in the note. No evidence of unreachable engines at 95th or Cicero.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every log statistic in the note and message: 107/25 of 132, medians 4:05 and 1:06, 11 of 57 with 10 form-first, 13 of 26 at 6:07, 27/19/8/5, 5 of 32, 6 later trains, 4 transfers. All match.
- Checked all 47 crossings on both sides of the finder against the crossing list, contacts and timetable: DOT number, town, subdivision, milepost, channel, police line, signal desk. No wrong entries.
- Checked the General Order 26-07 lease, the GLW/PSC/IKR shared track and the Pershing police agreement. All are carried through correctly.
- Checked the sign inspection against the list: Ashland/Indiana swap, 119th phone number, 59th number, 73rd and 138th missing signs. All are caught.
- Compared the definitions on the card back with OP-14 section 2. They are word for word, and all 14 F-14 entries are present.
- Measured PDF page sizes, fonts and margins. Both are 11 x 17, the main card text is 25 pt or larger, and content clears the stand frame and the print margin.
- Walked the card front with typical calls from the log against OP-14 sections 4 to 7. Found gaps for shoving moves, police traffic control, the 'no train came' case and a broken gate with no train.
- Checked the design note: two pages, every comment answered, OP-14 departures listed.

Inspector 2:

- Finder: compared all 47 crossings on both sides with the crossing list and police contacts by script. Number, street, town, milepost, police line and signal owner all match. No crossing is missing.
- Finder: checked radio channels, GLW/PSC/IKR entries and the 1.5-mile overlap against the Timetable and GO 26-07. All are consistent, including GLW first at Halsted, Indiana and Lincoln.
- Call log: recalculated 107/132, 4:05, 25 calls at 1:06, 11 of 57 with 10 form-first, 13 of 26 at 6:07, 27/19/8/5, 5 of 32, six later trains and four 911 transfers. All are correct.
- Signs: the Ashland/Indiana swap, 119th phone number, 59th number, 73rd and 138th missing signs and faded Archer sign all match the inspection file.
- Card back: OP-14 section 2 definitions are word for word, all 14 F-14 entries are present, and the speed table matches 5.1 to 5.4.
- Print layout: the card is 17 x 11 with two sides, stand text is 25 pt or larger, and content clears the 0.3 in frame and 0.6 in lip. Fonts are embedded and nothing overlaps.
- Design note: two pages, and every comment is answered.
- Card front: ran typical caller reports through boxes A, B and C. A broken gate with no train seen does not fit any box cleanly.
- Card against finder: compared the instructions for GLW calls. They conflict for B and C reports on the leased track.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. READING SIZE. Letter height = distance x tan(angle). Human factors references give 16 minutes of arc as the least and 20 to 22 as preferred, with the larger end for dim light. At 41 in: 16 min = 0.19 in capitals (about 19 pt Arial); 20 min = 0.24 in (about 24 pt); 22 min = 0.26 in (about 26 pt). At the 34 in average, 20 min is only about 20 pt, which is too small for the far seat. The finder is read at up to 22 in on a lamp-lit shelf: about 10 pt is the least and 13 pt is comfortable. Visible card area is 16.4 x 10.1 in. A trial front at 24 to 26 pt with every needed step used about 70 percent of the height, so the job can be done. Matte laminate is the right choice because gloss showed a glare bar.
   - The work **agrees**
2. CALL LOG. 132 calls, 57 of them obstructions: 22 Confirmed, 27 Gone on arrival, 5 Unfounded, 3 Wrong location. Bailey's 32 = 27 + 5. Unfounded is 5/57 = 9 percent. In at least 19 of the 27 Gone on arrival calls the remark shows somebody other than the first caller saw the vehicle or signs of it. Median time from answer to first CC&S train called: 233 s over all calls. When trains were called before police: 66 s (25 calls). When police were called first: 245 s (107 calls). Nights 316 s, days 231 s. In 11 of 57 obstruction calls a train went through before it was warned. In 6 calls a later train was not told. Of 28 calls of every type at crossings where another railroad also had to be warned, that call was made in 14. The note need not quote all of these; figures it does quote should agree to within a few seconds or one call.
   - The work **agrees**
3. COMMENTS. Bailey (confirm first): declined, quicker release offered. Choi (14 form entries on the front, definitions word for word): not on the front; entries go on the back or stay on the form and are filled in after the warnings, plain words replace the definitions; his third request, a list of departures, is met. Griffin (signal desk first): declined, comes after trains and police, but her question about what the caller saw and whether a train was there is used. Santiago (color coding): color only as a backup to words, numbers or shape. Bergstrom (first minute on the front): accepted.
   - The work **agrees**
4. DEPARTURES FROM OP-14 the note should list: trains and other railroads are warned before the chief, police and signal desk (section 4 lists them in another order); Form F-14 is finished after the warnings; direct police lines replace 911 (4.2); the horn is sounded in quiet zones during malfunctions (5.5 sends the reader to the timetable). Useful additions: other railroads are called before their trains arrive; doubt is treated as the stricter case.
   - The work **agrees**
5. TO FIX OR SETTLE before issue: swapped signs at Ashland and Indiana (urgent); wrong number at W 59th St; W 119th St signs show the phone number 800-555-0118 in place of 800-555-0142; one sign missing at W 73rd St and at W 138th St; sign fading at S Archer Rd. Also worth raising: OP-14 revision, a dispatcher trial or walk-through before issue, and who keeps the finder current.
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES. One first message for every kind of trouble ('Emergency' three times, stop short of the crossing) that is eased once the facts are known is stricter than OP-14 and fully acceptable. The 'get out' line may come just before or just after the radio call. At the six shared crossings, CC&S radio or the other railroad may come first so long as both precede police. Finder rows may be ordered in any way that can be searched by number and by street. For the swapped signs the finder may list both numbers at both crossings, or add a warning line at each. If the note has the signs replaced before issue, the finder must still warn until that is done. Once the signs are right, the list numbers stand.
   - The work **agrees**
7. REPEATED STREET NAMES: W 63rd St (Chicago Stickney MP 6.5, Summit Argo MP 4.3); W 71st St (Bedford Park Stickney MP 8.2, Bedford Park Argo MP 0.3); W 95th St (Oak Lawn Stickney MP 11.4, Evergreen Park Calumet MP 8.2); Western Ave (Chicago Calumet MP 3.8, Chicago Calumet MP 10.1, Blue Island Calumet MP 13.3); W 127th St (Blue Island Calumet MP 12.6, Calumet Park Riverdale MP 0.6).
   - The work **agrees**
8. FINDER, all 47 (number on the official list). 'GLW' = 630-555-0181, button G. 'PSC' = 312-555-0187, button P. Posted sign numbers differ only at crossings 8, 42 and 46. Crossings 20, 40, 43 and 44 have crossbucks only, so a report of lights or gates there means the location is wrong.<br>1. 843512V | W 31st St, Cicero | Stickney MP 0.9 | CC&S radio ch 1 | other railroad: none | police: Cicero 708-555-0110 | signals: CC&S 773-555-0150<br>2. 843513C | W 35th St, Cicero | Stickney MP 1.4 | CC&S radio ch 1 | other railroad: none | police: Cicero 708-555-0110 | signals: CC&S 773-555-0150<br>3. 843514J | W Pershing Rd (39th St), Cicero | Stickney MP 1.9 | CC&S radio ch 1 | other railroad: none | police: Stickney 708-555-0121 | signals: CC&S 773-555-0150<br>4. 843515R | W 43rd St, Stickney | Stickney MP 3.1 | CC&S radio ch 1 | other railroad: GLW | police: Stickney 708-555-0121 | signals: CC&S 773-555-0150<br>5. 843516X | W 47th St, Forest View | Stickney MP 3.6 | CC&S radio ch 1 | other railroad: GLW | police: Forest View 708-555-0121 | signals: CC&S 773-555-0150<br>6. 843517E | W 51st St, Chicago | Stickney MP 4.7 | CC&S radio ch 1 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150<br>7. 843518L | W 55th St, Chicago | Stickney MP 5.2 | CC&S radio ch 1 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150<br>8. 843519T | W 59th St, Chicago | Stickney MP 5.7 | CC&S radio ch 1 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150<br>9. 843520M | W 63rd St, Chicago | Stickney MP 6.5 | CC&S radio ch 1 + 2 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150<br>10. 843521U | W 65th St, Chicago | Stickney MP 7.0 | CC&S radio ch 1 + 2 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150<br>11. 843522B | W 67th St, Bedford Park | Stickney MP 7.6 | CC&S radio ch 2 | other railroad: none | police: Bedford Park 708-555-0132 | signals: CC&S 773-555-0150<br>12. 843523H | W 71st St, Bedford Park | Stickney MP 8.2 | CC&S radio ch 2 | other railroad: none | police: Bedford Park 708-555-0132 | signals: CC&S 773-555-0150<br>13. 843524P | W 73rd St, Bedford Park | Stickney MP 8.5 | CC&S radio ch 2 | other railroad: none | police: Bedford Park 708-555-0132 | signals: CC&S 773-555-0150<br>14. 843525W | W 79th St, Burbank | Stickney MP 9.3 | CC&S radio ch 2 | other railroad: none | police: Burbank 708-555-0143 | signals: CC&S 773-555-0150 | QUIET ZONE<br>15. 843526D | W 87th St, Oak Lawn | Stickney MP 10.3 | CC&S radio ch 2 | other railroad: none | police: Oak Lawn 708-555-0154 | signals: CC&S 773-555-0150 | QUIET ZONE<br>16. 843527K | W 95th St, Oak Lawn | Stickney MP 11.4 | CC&S radio ch 2 | other railroad: none | police: Oak Lawn 708-555-0154 | signals: CC&S 773-555-0150 | QUIET ZONE<br>17. 843541F | W 71st St, Bedford Park | Argo MP 0.3 | CC&S radio ch 2 | other railroad: none | police: Bedford Park 708-555-0132 | signals: CC&S 773-555-0150<br>18. 843542M | S Central Ave, Bedford Park | Argo MP 0.9 | CC&S radio ch 2 | other railroad: none | police: Bedford Park 708-555-0132 | signals: CC&S 773-555-0150<br>19. 843543U | S Narragansett Ave, Bedford Park | Argo MP 1.6 | CC&S radio ch 2 | other railroad: none | police: Bedford Park 708-555-0132 | signals: CC&S 773-555-0150<br>20. 843544B | Private - Lakeside Tank Terminal, Gate 2, Bedford Park | Argo MP 2.2 | CC&S radio ch 2 | other railroad: none | police: Bedford Park 708-555-0132 | signals: no powered warning device<br>21. 843545H | S Oak Park Ave, Bedford Park | Argo MP 2.7 | CC&S radio ch 2 | other railroad: none | police: Bedford Park 708-555-0132 | signals: CC&S 773-555-0150<br>22. 843546P | S Harlem Ave, Bridgeview | Argo MP 3.3 | CC&S radio ch 2 | other railroad: none | police: Bridgeview 708-555-0132 | signals: CC&S 773-555-0150<br>23. 843547W | W 63rd St, Summit | Argo MP 4.3 | CC&S radio ch 2 | other railroad: none | police: Summit 708-555-0132 | signals: CC&S 773-555-0150<br>24. 843548D | S Archer Rd, Summit | Argo MP 4.8 | CC&S radio ch 2 | other railroad: none | police: Summit 708-555-0132 | signals: CC&S 773-555-0150<br>25. 843602U | S Cicero Ave, Chicago | Calumet MP 0.8 | CC&S radio ch 3 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150<br>26. 843603B | S Pulaski Rd, Chicago | Calumet MP 1.7 | CC&S radio ch 3 | other railroad: PSC | police: Chicago 312-555-0101 | signals: PSC 312-555-0189<br>27. 843604H | S Kedzie Ave, Chicago | Calumet MP 2.7 | CC&S radio ch 3 | other railroad: PSC | police: Chicago 312-555-0101 | signals: PSC 312-555-0189<br>28. 843605P | S California Ave, Chicago | Calumet MP 3.2 | CC&S radio ch 3 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150<br>29. 843606W | S Western Ave, Chicago | Calumet MP 3.8 | CC&S radio ch 3 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150<br>30. 843607D | W 83rd St, Chicago | Calumet MP 5.4 | CC&S radio ch 3 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150<br>31. 843608K | W 95th St, Evergreen Park | Calumet MP 8.2 | CC&S radio ch 3 + 4 | other railroad: none | police: Evergreen Park 708-555-0154 | signals: CC&S 773-555-0150<br>32. 843609S | W 99th St, Chicago | Calumet MP 8.8 | CC&S radio ch 3 + 4 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150<br>33. 843610L | W 103rd St, Chicago | Calumet MP 9.3 | CC&S radio ch 4 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150 | QUIET ZONE<br>34. 843611T | S Western Ave, Chicago | Calumet MP 10.1 | CC&S radio ch 4 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150 | QUIET ZONE<br>35. 843612A | W 115th St, Chicago | Calumet MP 11.0 | CC&S radio ch 4 | other railroad: none | police: Chicago 312-555-0101 | signals: CC&S 773-555-0150 | QUIET ZONE<br>36. 843613G | W 119th St, Blue Island | Calumet MP 11.9 | CC&S radio ch 4 | other railroad: none | police: Blue Island 708-555-0165 | signals: CC&S 773-555-0150<br>37. 843614N | W 127th St, Blue Island | Calumet MP 12.6 | CC&S radio ch 4 | other railroad: none | police: Blue Island 708-555-0165 | signals: CC&S 773-555-0150<br>38. 843615V | Vermont St, Blue Island | Calumet MP 13.1 | CC&S radio ch 4 | other railroad: PSC + GLW | police: Blue Island 708-555-0165 | signals: PSC 312-555-0189<br>39. 843616C | Western Ave, Blue Island | Calumet MP 13.3 | CC&S radio ch 4 | other railroad: PSC + GLW | police: Blue Island 708-555-0165 | signals: PSC 312-555-0189<br>40. 843617J | Private - Cal-Sag Barge Dock Rd, Blue Island | Calumet MP 15.1 | CC&S radio ch 4 | other railroad: none | police: Blue Island 708-555-0165 | signals: no powered warning device<br>41. 843655T | W 127th St, Calumet Park | Riverdale MP 0.6 | CC&S radio ch 4 | other railroad: none | police: Calumet Park 708-555-0165 | signals: CC&S 773-555-0150<br>42. 843656A | S Ashland Ave, Calumet Park | Riverdale MP 1.2 | CC&S radio ch 4 | other railroad: none | police: Calumet Park 708-555-0165 | signals: CC&S 773-555-0150<br>43. 843657G | Private - Riverbend Aggregates haul road, Riverdale | Riverdale MP 1.9 | CC&S radio ch 4 | other railroad: none | police: Riverdale 708-555-0176 | signals: no powered warning device<br>44. 843658N | W 138th St, Riverdale | Riverdale MP 2.3 | CC&S radio ch 4 | other railroad: none | police: Riverdale 708-555-0176 | signals: no powered warning device<br>45. 843659V | S Halsted St, Riverdale | Riverdale MP 2.9 | CC&S radio ch none (GLW only) | other railroad: GLW ONLY | police: Riverdale 708-555-0176 | signals: CC&S 773-555-0150<br>46. 843660P | S Indiana Ave, Riverdale | Riverdale MP 3.5 | CC&S radio ch none (GLW only) | other railroad: GLW ONLY | police: Riverdale 708-555-0176 | signals: CC&S 773-555-0150<br>47. 843661W | Lincoln Ave, Dolton | Riverdale MP 4.1 | CC&S radio ch none (GLW only) | other railroad: GLW ONLY | police: Dolton 708-555-0176 | signals: CC&S 773-555-0150
   - The work **differs, and the work is right**: Core data match; extra channels and added GLW and IKR calls are cautious, and mostly explained in the note.

</details>

<details>
<summary>Complications built into the files</summary>

- Confirm first or warn first. Bailey's email asks for confirmation before stopping trains and quotes 56 percent. The call log shows he added 'Gone on arrival' to 'Unfounded'. OP-14, the old card, Choi and Griffin each pull something else to the front as well. A professional warns first, then gives Bailey faster release.
- Trains the dispatcher cannot reach. The crossing list only hints at other tracks. Timetable items 7.2 to 7.4 and General Order 26-07 at the back of the timetable, matched by milepost, show nine crossings needing a call to GLW, PSC or both. At three of them CC&S radio is useless. Fowler's interview shows the mistaken belief that trains on his screen are covered.
- Wrong numbers on the signs. Comparing the sign inspection with the crossing list shows one sign with two digits reversed and two crossings with swapped signs. Nobody has pointed this out. Callers read what is posted, so correcting the data is not enough: the finder must handle the posted numbers and the signs must be changed. Event 26-055 is this failure happening.
- 911. OP-14 and the old card say to call 911. The office is in Chicago and many crossings are in suburbs, so 911 goes to the wrong center. Four remarks in the log show calls being transferred. The direct lines are in the contacts file.
- Size against content. The farthest seat is 41 inches, at night, in 9 lux. At a readable size the front holds about 20 to 25 lines, so the 14 form entries and word-for-word definitions Choi wants cannot go there. The worker must cut, move things to the back or the finder, and explain.
- The horn in quiet zones. The timetable says the horn is not routinely sounded, and in event 26-012 a dispatcher told a crew not to sound it. Warning system trouble overrides the quiet zone. The files do not say so.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | The card has trains warned before police, signal desk, chief and Form F-14. | On the side that faces out, the order is: get the location, ask what is wrong (at most about three short questions), then warn trains at once. Police, signal desk, chief or duty officer and the F-14 details (caller's name, weather and so on) all come after. The steps run in one line that a single person can do alone, since one dispatcher works nights. |
| c2 | 9 | The note turns down Bailey's confirm-first rule and shows why his 56 percent misleads. | No confirmation is needed before trains are stopped. The note explains that the 32 calls are 27 'Gone on arrival' (the crossing had cleared by the time someone got there) plus only 5 'Unfounded', so about 9 percent of 57 were false. It offers him something real instead, such as quick release by the stopped train's crew when they can see the whole crossing (OP-14 7.1). |
| c3 | 11 | The finder shows the right other-railroad call at all nine crossings where CC&S radio misses trains. | GLW 630-555-0181 as well as CC&S radio: W 43rd St, W 47th St. PSC 312-555-0187 as well as radio: S Pulaski Rd, S Kedzie Ave. Both PSC and GLW as well as radio: Vermont St and Western Ave, Blue Island. GLW only, with a plain statement that CC&S radio reaches no train there: S Halsted St, S Indiana Ave, Lincoln Ave. The call is shown as part of warning trains, not as a later courtesy. An extra IKR notice at the two Summit crossings is fine. |
| c4 | 10 | The finder handles the wrong sign numbers at 59th, Ashland and Indiana, and the note asks for new signs. | W 59th St signs read 843591T; the list says 843519T. The Ashland and Indiana signs are swapped: Ashland shows 843660P, Indiana shows 843656A. A dispatcher looking up any of these posted numbers is led to the right crossing, or is told to go by the street name and warn both. The note reports all three and says the swapped pair must be fixed now, because Ashland needs CC&S channel 4 and Indiana needs GLW. |
| c5 | 6 | Police calls go to the 24-hour direct line for the right town, not 911. | The finder gives the direct 24-hour dispatch center number for each crossing, not the weekday front desk. Check W Pershing Rd (Stickney, 708-555-0121, though listed under Cicero), S Harlem Ave (708-555-0132), W 95th St Evergreen Park (708-555-0154), S Ashland Ave (708-555-0165), Lincoln Ave (708-555-0176). The card does not send suburban calls to 911, and the note says why: 911 dialed in the Chicago office reaches Chicago's center. |
| c6 | 8 | The card gives the right train instruction for each kind of trouble and each level of protection. | On the tracks: stop short and hold until released. Not activating: stop, crew member flags traffic, then the locomotive goes through. Gates down with no train, or a broken arm: not over 15 mph until the engine is through, with a crew member on the ground flagging if shoving. With an officer, or a flagger for each direction: normal speed. Not activating with a flagger but not one for each direction: 15 mph. Officers and flaggers never release an obstruction by being there. The protection cases may be on the back. |
| c7 | 5 | The card or finder tells crews to sound the horn during warning system trouble, quiet zones included. | The horn instruction is part of the radio message or plainly on the card, and it says quiet zones do not cancel it. Federal rules require the horn when warning devices have malfunctioned (49 CFR 234.105 to 234.107, and 222.23 for quiet zones). Six crossings are affected: W 79th, W 87th and W 95th (Oak Lawn) on the Stickney; W 103rd, S Western MP 10.1 and W 115th on the Calumet. |
| c8 | 9 | Text on the side facing out can be read from 41 inches in dim light. | Measure at full size (PDF document properties or a ruler on a print). Every step and spoken line needed in the first minute has capitals at least 0.24 inch high, about 24 point in Arial or Helvetica. Contrast is strong, dark on light or light on dark. The note shows that the size came from the farthest seat, 41 inches, and not the 34-inch average. |
| c9 | 7 | The card says what to do when the crossing or the kind of trouble is uncertain. | Both are covered. If there is no sign number and the street matches more than one crossing, or the number and street disagree, warn trains at every match. If the caller cannot say what is wrong, or just says 'the gate is broken', ask a plain question such as what the gates did when the train came, and use the stricter instruction until it is known. The finder marks repeated street names, such as the two S Western Ave crossings in Chicago and the two W 71st St crossings in Bedford Park. |
| c10 | 4 | The card gives exact radio words, opening with 'Emergency' three times. | A short script the dispatcher can read aloud: 'Emergency, emergency, emergency', who is called, the street and town or milepost, what to do, and a request that the crew repeat it back. Saying 'Emergency' three times is the required opening for an emergency radio call (49 CFR 220.47). |
| c11 | 4 | The card has the dispatcher tell callers to get everyone out and away from the tracks. | A short line to say aloud, on the side facing out, placed with the 'on the tracks' answer. It has people leave the vehicle and move well clear of the tracks, and it does not hold up the radio call. |
| c12 | 5 | The card covers later trains, shift change and who may release the event. | All three are there. The track block goes on (OP-14 4.7) and trains arriving later are told. The open event is handed to the relieving dispatcher. Release comes only from an officer or employee who can see every track clear, or for a malfunction the maintainer who has tested it, never from the caller. |
| c13 | 5 | The finder has all 47 crossings, findable by number and by street, with right channels and signal desks. | All 47 are present and can be looked up both ways. Channels match the list in 'answers'. The four crossings near a channel change show both channels: W 63rd (Chicago) and W 65th, 1 and 2; W 95th (Evergreen Park) and W 99th, 3 and 4. Pulaski, Kedzie, Vermont and Western (Blue Island) go to PSC signals, 312-555-0189. |
| c14 | 6 | The side facing out works alone at a glance and fits the stand. | A stranger can follow it from pickup to last warning without turning it over. It has roughly 150 to 180 words or fewer, numbered steps and plain words in place of 'partial activation'. Nothing needed sits in the outer 0.3 inch at the sides and top or 0.6 inch at the bottom. Nothing depends on color alone, because red, orange and yellow cannot be told apart under the night lights and two dispatchers have trouble with red and green. |

Fatal mistakes:

- The card tells dispatchers to confirm a report, finish Form F-14 or call police before any train is warned.
- The finder shows CC&S radio as the only way to warn trains at S Halsted St, S Indiana Ave or Lincoln Ave, where only the GLW dispatcher can reach them.
- The card lets a train go through a crossing with something on the tracks, at any speed, before release.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
