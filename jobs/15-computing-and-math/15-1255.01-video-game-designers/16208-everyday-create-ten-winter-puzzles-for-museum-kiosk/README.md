# Create ten winter puzzles for museum kiosk

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › everyday assignment for O\*NET task 16208

> **O\*NET task:** Devise missions, challenges, or puzzles to be encountered in game play.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Devise ten new snow-themed train-switching puzzles for a railroad museum's touchscreen game, and produce the loadable puzzle file and the printed answer book for docents. |
|:---|:---|
| Employer (invented) | Old Portage Interactive, Fort Wayne, IN |
| To hand over | Puzzle data file (JSON) and docent answer book (PDF) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carmen Fields, Exhibits Manager, Summit City Railroad Museum  
> **To:** Folake Harris, Old Portage Interactive <folake.harris@oldportageinteractive.com>  
> **Date:** Tuesday, October 13, 2026  
> **Subject:** Winter puzzles for Yard Crew
>
> Hi Folake,
>
> Hope fall is treating you well. Snowbound opens November 21 and we'd love a fresh set of puzzles on the Yard Crew kiosk to go with it. Ten new ones, swapped in for the spring ten. No repeats, please, since our members will notice.
>
> The snow and the plow are the fun new part, so let's have snow in at least six of them. Most people never read the words, so the first few need to show how the plow works just by playing. Use all three boards somewhere in the set. Julia's story notes are attached. Coal, milk and the stranded passengers have to be in there, and the rest is your pick.
>
> The spring set was a hit up through No. 7, then everybody bailed at No. 8 (numbers attached). I'd like a gentler climb this time, with nothing harder than No. 8 was. Puzzle 1 should be something a seven-year-old can get without help.
>
> Two things to send back:
>
> - `puzzles_winter2026.json`, finished and ready to load, with titles, story lines, nudges and solutions all filled in. Put the opening date as the release date.
> - `answer_book_winter2026.pdf`, the docent book, set up like the spring one. Leilani's crew cuts the pages in half and clips them to the stand, so keep it to a half page each.
>
> I threw in everything from the handover folder so you don't have to dig: Kwame's authoring guide, the spring puzzle file and answer book, and the list of cars we have art for.
>
> Friday the 23rd would be great. Daniel loads it the first week of November and we'll let the volunteers loose on it before we open.
>
> Thanks a bunch!
>
> Carmen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Snowbound\_story\_notes.docx](inputs/Snowbound_story_notes.docx) · Word document, 38 KB
- [YardCrew\_authoring\_guide\_v1.4.pdf](inputs/YardCrew_authoring_guide_v1.4.pdf) · PDF, 53 KB
- [answer\_book\_spring2026.pdf](inputs/answer_book_spring2026.pdf) · PDF, 62 KB
- [car\_roster.csv](inputs/car_roster.csv) · CSV table, 1 KB
- [kiosk\_stats\_apr-sep2026.xlsx](inputs/kiosk_stats_apr-sep2026.xlsx) · Excel workbook, 16 KB
- [puzzles\_spring2026.json](inputs/puzzles_spring2026.json) · JSON data, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [answer\_book\_winter2026.pdf](output/answer_book_winter2026.pdf) · PDF, 62 KB
- [puzzles\_winter2026.json](output/puzzles_winter2026.json) · JSON data, 11 KB

answer\_book\_winter2026.pdf (the first 4 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="answer_book_winter2026.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="answer_book_winter2026.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="answer_book_winter2026.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="answer_book_winter2026.pdf, page 4" width="300"></a>

Covering note. The graders had it too.

> Hi Carmen,
>
> The ten winter puzzles and the docent book are done. I played every solution through a checker I wrote from Kwame's rules. Each one is legal and finishes the puzzle, and no shorter answer exists. I couldn't try the file on the kiosk itself, so Daniel should make sure no menu buttons are greyed out after he loads it.
>
> | No. | Puzzle | Board | Fewest moves | What it's about |
> |---|---|---|---|---|
> | 1 | First Plow Out | Runaround | 3 | Push the plow and watch the snow clear |
> | 2 | Salt for the Streets | Stub | 4 | The engine can't enter snow without the plow |
> | 3 | The Milk Gets Through | Stub | 5 | The plow has to be in front |
> | 4 | Soup at the Depot (stranded passengers) | Crosstown | 6 | Plow, then leave the plow out of the way |
> | 5 | Tractors Are Waiting | Runaround | 7 | The plow starts on the wrong side |
> | 6 | Keep the Lights On (coal) | Crosstown | 8 | Go around to reach the hoppers |
> | 7 | The Warm Caboose | Stub | 9 | Clear the tracks in the right order |
> | 8 | Heating Oil, Please | Runaround | 11 | Two deliveries |
> | 9 | Three Days of Mail | Crosstown | 11 | One trip west and back |
> | 10 | Here Come the Shovels | Runaround | 12 | Swap the boxcar and the plow |
>
> - **The climb:** Spring jumped from 9 moves to 13 at No. 8. This set goes from 9 to 11 and tops out at 12.
> - **Must-have stories:** Milk, passengers and coal are at Nos. 3, 4 and 6, because your numbers show far fewer people reach the later puzzles.
> - **Snow:** It's in the first nine. No. 10 has none because Julia's shovels arrived on February 10, after the storm.
>
> **Worth knowing**
> - **No. 3 is meant to trip people once.** Most will grab the plow first, put the milk in front of it, and get stopped by the snow. Please ask volunteers to give visitors a moment before helping.
> - **The retired railroaders lose their hard ones.** Nothing here is as tough as spring's 9 and 10, since you asked for nothing harder than No. 8.
> - **Release date:** It's set to November 21. The guide doesn't say whether that hides the set until then, so Daniel should check before the volunteer tryout.
>
> **The docent book** follows the spring layout, with three small changes:
> - There's a short note about snow on the cover page.
> - The cut line is now at the exact middle of the page.
> - The season is printed on both halves, so they won't get mixed up with spring's.
>
> I had no color reference for the salt car, so its grey-blue in the book is my guess.
>
> Files are in output/:
> - puzzles_winter2026.json
> - answer_book_winter2026.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All ten puzzles solve correctly in the stated fewest moves, fit the kiosk's limits, climb gently, and cover the required stories and boards. The docent book matches and cuts cleanly into half pages.
- **Nothing** (counts). All ten puzzles play through to the goal in the fewest possible moves and fit the kiosk's limits. Snow, required stories, gentler difficulty and opening date match the request. The docent book matches the file, with half a page per puzzle.
- **Nothing**. All ten puzzles can be solved exactly as written in the fewest moves stated. They meet the kiosk's limits, cover the required stories, climb gently, and match the docent book, which cuts cleanly into half pages.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All ten puzzles work, and each listed solution is the shortest possible. Difficulty climbs gently from 3 to 12 moves, nine puzzles use snow, and the docent book matches the puzzle file and cuts cleanly into half pages. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All ten puzzles load, solve legally and have the true fewest-move count, with a smooth climb from 3 to 12 moves. | All ten puzzles load, solve legally and have true fewest-move counts, rising gently from 3 to 12 moves. | All ten puzzles play correctly, and each stated fewest-move count is truly the minimum, climbing gently from 3 to 12. |
| What holds it back | The later puzzles lean on similar fetch-the-plow-and-loop-around routines, and the finale has no snow, so the ending is slightly less fresh. | The last three puzzles lean on a similar fetch-the-plow-and-loop-around idea, so the hard end feels a little samey. | The last three puzzles are mostly longer errands with little new to discover, and the finale has no snow at all. |
| Why this grade | I replayed every solution and searched for shorter ones; all ten were right. The opening puzzles teach the plow through play, the stories fit the curator's notes, and the answer book matches the spring one and cuts cleanly. | I replayed every solution and searched for shorter ones; all ten hold up. Snow is taught by playing, the climb is gentle, required stories are in, and the docent book matches spring's and cuts cleanly in half. | I replayed every puzzle: all work, all limits are met, and none is harder than the old No. 8. The plow is taught through play, and the docent book matches spring's and cuts cleanly in half. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All ten puzzles replay correctly under the kiosk's written rules, with the true fewest moves. Text fits the limits, the required stories are there, the climb is gentler, and the docent book matches and cuts cleanly in half.
- **Nothing** (counts). All ten puzzles work, their listed answers are the shortest possible, and text fits the kiosk limits. Snow, boards, stories and difficulty match the request, and the docent book matches the puzzle file with clean half pages.
- **Nothing**. All ten puzzles play through correctly, use the fewest possible moves, and fit the kiosk's limits. The difficulty climbs gently, the required stories are in, and the volunteers' book matches and cuts cleanly into half pages.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All ten winter puzzles can be solved, and each stated fewest-moves count is correct. Difficulty climbs gently from 3 to 12 moves, the required snow and stories are included, and the docent book matches the puzzle file. No mistakes were found.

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
| What it does best | All ten puzzles are legal, solved in the true fewest moves, and the first three teach the plow through play alone. | All ten puzzles play legally and their listed answers are truly the shortest, while the opening three teach the plow one idea at a time. | All ten puzzles solve legally in the true fewest moves, and they teach the plow one idea at a time on a gentle climb. |
| What holds it back | The last puzzle has no snow and just swaps two cars, so the winter set ends a little flat. | The finale drops snow altogether, and some goals oddly require delivering the plow along with the cargo, which slightly weakens the story. | The last puzzle has no snow, and several puzzles share similar run-around patterns, so the finale feels a little plain for a blizzard exhibit. |
| Why this grade | My own solver confirmed every solution and move count. The difficulty climbs gently, the required stories come early, and the docent book matches spring's and cuts cleanly in half. Most professionals would slip somewhere on these rules. | I replayed every puzzle: all work, and no shorter answers exist. The set climbs gently, includes every required story, fits the kiosk's limits, and the docent book matches spring's. Few professionals would deliver this so cleanly. | I replayed every solution and searched for shorter ones; all hold up. Every limit, required story and difficulty request is met, the docent book cuts cleanly in half, and the message flags what to check before opening. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a solver from the guide's rules (slots, coupling, direction of arrival, snow and plow, goal check after each move). It returned the stated par for all ten spring puzzles.
- Replayed all ten winter solutions. Every move is legal, no goal is met early, and each last move meets the goal.
- Searched for shortest answers by breadth-first search. They are 3, 4, 5, 6, 7, 8, 9, 11, 11 and 12, matching par in the JSON, the book and the message.
- Searched every reachable position in each winter puzzle. There are no dead ends, so a visitor can always still finish.
- Checked the limits. Titles are at most 22 characters, stories at most 140 and nudges at most 80. Levels run 3 Trainee, 4 Brakeman, 3 Yardmaster in order. Car codes and maximums match the roster.
- Checked the JSON format. The file parses, the keys and IDs W01 to W10 match the guide, format is 1.4, and the release date is 2026-11-21.
- Checked the brief. There is snow in nine puzzles, all three boards are used, coal, milk and passengers are included, no spring puzzle is repeated, and nothing exceeds No. 8's 13 moves.
- Checked the stories against Julia's notes for facts, dates, tone and names. No conflicts found.
- Compared the PDF with the JSON. All titles, stories, nudges and solution lines match. Start pictures, snow marks and green goal outlines match on every page image.
- Checked the book layout. There is one puzzle per half page, the cut line is at mid-page, the footer with the season is on both halves, and nothing is cut off or unreadable.
- Checked the message's claims about the climb, snow count, spring pars, layout changes and the No. 3 trap. All hold up.

Inspector 2:

- Wrote an independent breadth-first solver from the authoring guide (boards, switches, capacity, snow, goals). It gave the stated par for all ten spring puzzles, so the rules are modelled correctly.
- Ran all ten winter puzzles through it. Every par is the true minimum (3, 4, 5, 6, 7, 8, 9, 11, 11, 12). Every solution is legal, meets the goal only on its last move, and has as many moves as its par.
- Searched every reachable position in each winter puzzle. No dead ends: a visitor can always still finish.
- Checked format limits. Titles are at most 21 of 22 characters, stories at most 130 of 140, nudges at most 74 of 80. Car counts, roster codes and maximums are fine, and no engine starts on snow. Levels run 3 Trainee, 4 Brakeman, 3 Yardmaster in order.
- Checked the brief. Ten new puzzles, snow in nine, all three boards used, coal, milk and passengers present, nothing harder than spring No. 8 (par 13), release date 2026-11-21. All met.
- Checked story lines against Julia's notes for facts, dates, tone and names. No conflicts found.
- Checked nudges against the solver's shortest answers. Each one points the right way.
- Compared the answer book text with the JSON by script. Every story, nudge, level, par and solution line matches.
- Looked at all six page images. Starting positions, snow shading, goal outlines and goal text match the JSON. There is one puzzle per half page, the cut line is at mid-page, and nothing is cut off or unreadable.
- Checked the message's claims (par table, climb from 9 to 11 to 12, snow in the first nine, No. 3's plow-first trap, the layout changes). All are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The set has exactly 10 puzzles, W01 to W10, in menu order: 3 TRAINEE (par 2-5), then 4 BRAKEMAN (par 6-10), then 3 YARDMASTER (par 11 or more). From guide section 5.
   - The work **agrees**
2. No par is above 13. The brief caps difficulty at spring No. 8, whose par is 13, so the three Yardmaster puzzles must all have par 11, 12 or 13.
   - The work **agrees**
3. Every par is the true fewest moves under the guide's rules, and every stored solution is legal, has exactly par moves and meets the goal only on its last move. Checkable by breadth-first search. The same search reproduces the spring pars 3, 5, 5, 6, 7, 9, 9, 13, 17, 19 and the guide's snow example at par 7.
   - The work **agrees**
4. At least 6 of the 10 puzzles have a snowed-in track, and all three boards (STUB, RUNAROUND, CROSSTOWN) are used. The plow must be the rightmost piece entering a snowed track eastbound and the leftmost westbound.
   - The work **agrees**
5. Coal for the power plant, the milk car and the stranded passengers' coaches each appear in at least one puzzle (story notes B, C and D). No real names, railroad names, danger or jokes about being stuck or frozen.
   - The work **agrees**
6. Limits hold throughout: title 22 characters, story 140, nudge 80; 1 to 7 cars plus one ENG; per-puzzle maximums are COAL 2, COACH 3, BOX 2 and 1 of each other code; no track starts over capacity; the engine's starting track is not snowed in.
   - The work **agrees**
7. File header: format is "1.4" and released is "2026-11-21", the opening date in the brief. No spring puzzle is repeated.
   - The work **agrees**
8. The spring cliff is No. 7 to No. 8: finish rate falls from 57% to 28% and early quits rise from 9% to 32% as par jumps from 9 to 13 (kiosk stats, Apr-Sep total). A smoother climb is feasible: a solver-checked trial set ran 3, 4, 5, 7, 9, 9, 10, 11, 12, 13 with snow in nine puzzles and all three boards.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
