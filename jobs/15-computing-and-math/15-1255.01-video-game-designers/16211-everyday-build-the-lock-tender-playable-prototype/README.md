# Build the Lock Tender playable prototype

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › everyday assignment for O\*NET task 16211

> **O\*NET task:** Create gameplay prototypes for presentation to creative and technical staff and management.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a rough playable browser version of a canal lock museum game so the owner, art and technical leads can try it and decide on full production. |
|:---|:---|
| Employer (invented) | Kettle Brook Exhibits, Worcester, MA |
| To hand over | Playable game prototype as one self-contained HTML file |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **20 minutes**, so 98.5% of a person's time is saved (three judges: nothing, 20 minutes, 25 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Jerry Kealoha, Game Designer  
> **From:** Beverly Spencer, Creative Director  
> **Date:** Friday, June 12, 2026  
> **Re:** Lock Tender, playable prototype for Thursday's review (job 26-014)
>
> Jerry,
>
> Welcome back! We missed you at Wednesday's kickoff, but it went well, and everyone left wanting to play this thing. So I have the fun part for you.
>
> Please build the playable prototype of Lock Tender for the review on Thursday the 18th at 10:00. Gregory, Robert, Eric, Jose, Sean, Joan and I will each take a turn on the big screen, and Gregory will decide from that whether we go to full production. It's a rough version to play and argue over, so plain shapes are just right. What matters is that the lock works the way Sean describes it, a newcomer can pick it up, and we can switch things around in the room while we talk.
>
> You'll find in the folder:
>
> - Sean's concept sheet, with the rules of the lock
> - his starting values, including the boat list
> - Joan's notes from Wednesday, which say what we agreed the prototype should and shouldn't have
> - Robert's screen block-in
> - Jose's sheet for the K22 control deck
> - a kind note from Fatima at the museum
>
> Please send me one self-contained HTML file, LockTender_prototype.html, that opens with a double-click in Chrome on the conference room laptop and needs no internet. Wednesday noon would be perfect, so Jose can try it with the real deck that afternoon.
>
> Where the sheets leave something open, go with your own judgment; that's why I asked you. Do play a few full shifts in both seasons before you send it over.
>
> Thank you, Jerry. I can't wait to keep a lock.
>
> Beverly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [K22\_control\_deck\_sheet\_revD.pdf](inputs/K22_control_deck_sheet_revD.pdf) · PDF, 5 KB
- [LockTender\_concept\_sheet\_v3.docx](inputs/LockTender_concept_sheet_v3.docx) · Word document, 38 KB
- [LockTender\_kickoff\_notes\_2026-06-10.docx](inputs/LockTender_kickoff_notes_2026-06-10.docx) · Word document, 38 KB
- [LockTender\_screen\_block-in.png](inputs/LockTender_screen_block-in.png) · picture, 233 KB
- [LockTender\_starting\_values.xlsx](inputs/LockTender_starting_values.xlsx) · Excel workbook, 9 KB
- [Re\_Lock\_Tender\_next\_steps.eml](inputs/Re_Lock_Tender_next_steps.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LockTender\_prototype.html](output/LockTender_prototype.html) · web page, 43 KB

LockTender\_prototype.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LockTender_prototype.html, page 1" width="420"></a>

Covering note. The graders had it too.

> Beverly,
>
> `LockTender_prototype.html` is ready. Double-click it, press **F** for full screen, and WAVE starts a shift. It loads nothing from the internet.
>
> **Keys**
> - **Deck or keyboard:** A is the left lever, L the right lever and Space is wave.
> - **S** switches the season and **O** the lookout.
> - **T** opens the tuning panel with the live readout. **R** shows the readout alone.
> - **Q** shows the three-question card.
> - **N** starts a new round at any time.
> - **H** lists all of these.
>
> **What has and hasn't been tested**
> - I ran full shifts in both seasons in Chrome, using scripted key presses at several speeds. No newcomer has tried it, so your first question (can someone pick it up in 20 seconds?) is still open.
> - It hasn't met the real deck yet. If the right lever does nothing on Jose's spare, check its revision: older decks send K instead of L.
>
> **Worth knowing before Thursday**
>
> | August, seconds before each move | Turn the lock around at once | Wait for the up boat |
> |---|---|---|
> | About 0.5 (quick) | 7 boats, mill stops 3 s, two stars | 7 boats, mill never stops, three stars |
> | 1 | 7 boats, three stars | 6 boats, two stars |
> | 1.5 (slow) | 6 boats, two stars | 6 boats, two stars |
>
> - For quick hands, August is a real choice. At a second or slower the mill never stops either way, so August may feel like spring.
> - If that happens, set **Mill line** to 1.5 in the tuning panel. The slower player's mill then stops for 9 to 22 seconds if they turn at once, and not at all if they wait.
> - With Sean's boat list, the turn-or-wait moment came only once per shift in these runs, about 30 to 45 seconds in. Watch for it.
>
> **My calls where the sheets were open**
> - The pond is drawn as a tank under the canal. You can see it drop while "full" in the lock stays full.
> - Gates stay open until a boat has finished its whole move.
> - Each waiting boat has a bar that runs down, and a moon appears for its last 10 seconds.
> - The end card ignores the wave button for 2 seconds, so nobody skips it by accident.
> - Tuning changes and mid-shift season switches wait for the next round. The question card and key list pause the shift.
> - Changing the fill time also changes the run-through rate, because Sean's sheet says they match. You can still set the run-through separately.
> - The star targets can be tuned too, but the boat list is fixed so rounds can be compared. Closing or reloading the page brings back Sean's values.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 3 | 0 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The game plays properly from start to finish, follows the lock rules and has every switch requested. But a typed setting can vanish when the next round starts, so the review team could judge a change that never happened.
  - Make a number typed in the tuning panel save when the next key starts a round or switches season, then check it; now the old number quietly returns. (10 minutes)
- **10 minutes** (counts). The game plays correctly start to finish, with every agreed switch, card and readout. But a number typed during the review can be dropped without warning, so the team could judge a change that never happened.
  - Make the tuning panel save a typed number when the next key pressed is N, Space or S, so the new round really uses it. (10 minutes)
- **10 minutes**. The game plays properly in both seasons and has every switch agreed. But typing a new setting and starting a round straight away discards it, so the review could judge a change that never happened.
  - Make the tuning panel save a typed number when the next key pressed is N, Space or S, then check that the new round really uses it. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. A number typed into a tuning box is silently lost if the next key is N, Space or S, not Enter. The round runs on the old value, so the team could judge a change that never happened. The typed value should be saved first. *(does not work)*

Slips that would do no harm:

1. On the play screen and end card, the word WAVE is slightly too wide for its round button, so the first and last letters run into the ring. Smaller lettering or a larger button would fix it. *(layout or craft)*

The verdict: A complete, playable prototype that follows the lock rules, boat list, seasons and deck keys accurately and reads clearly on the big screen. Its one real fault is that numbers typed in the tuning panel can be silently lost when a new round starts.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The lock follows Sean's rules closely, and water, gates and boat direction read clearly from across the room in both seasons. | The lock follows Sean's rules closely, and the water, gates and boat directions read clearly from across a room. | The lock follows the concept sheet's rules closely, and water level, gates, stuck levers and boat direction all read clearly from across a room. |
| What holds it back | A number typed in the tuning panel is dropped without warning if someone presses N, Space or S before Enter. | A number typed in the tuning panel is silently lost unless Enter is pressed or the box is left before starting a round. | A number typed in the tuning panel is silently dropped if N, Space or S is pressed before Enter, which could mislead the team. |
| Why this grade | It ran full shifts in both seasons without errors and includes every switch, card and readout the team agreed. The lost typed value could mislead a tuning round, but pressing Enter or using the sliders avoids it. | Everything agreed at kickoff is there and works: both seasons, lookout switch, tuning, readout, question card and deck keys. Full simulated shifts ran correctly. The lost typed value is a real nuisance, but sliders or Enter avoid it. | Full shifts ran cleanly in both seasons, and every switch, card, readout and tuning value the team agreed is there. The lost typed number is a real annoyance, but pressing Enter or using the slider avoids it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The game runs offline, follows the lock rules, and has every switch the team agreed. A typed setting can be dropped, but the panel visibly shows the old number. The August wording is loose, and Thursday's play will test it.
- **20 minutes** (counts). The game plays properly and has everything the team agreed. But typed setting changes can vanish when a new round starts, and the note misreports one of the three questions the review must answer. Both are quick fixes.
  - Make the tuning panel keep a typed number when the next key is N, Space or S, then check that the new round uses it. (10 minutes)
  - Correct the note on August: for quick players waiting simply wins, and it means holding the lock before the next boat shows on screen. (10 minutes)
- **25 minutes**. The game runs, follows the lock rules and has every agreed switch. But typed setting changes can vanish unnoticed during the review, and the note wrongly answers one of the three questions the review must settle.
  - Make the tuning panel keep a typed number when the next key is N, Space or S, instead of quietly going back to the old value, and retest it. (15 minutes)
  - Correct the note's claim that August is a real choice for quick players: waiting is simply better, and means holding for a boat not yet on screen. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. A number typed into the tuning panel is silently lost if the next key is N, Space or S. The round runs on the old value, so the group could judge a change that never happened. It should be applied, or the panel should say to press Enter. *(does not work)*
2. The message says August is "a real choice" for quick players. Its own table shows waiting moves the same seven boats and earns an extra star, so one answer is simply better. That is exactly what the review's third question asks. *(reasoning or advice)*
3. The message does not say that the quick player's winning wait means holding the lock for a boat not yet on screen. The player must decide at about 32 seconds, but the boat first shows at 36. Waiting only for visible boats gains nothing. *(missing)*

The verdict: The prototype is complete, follows the lock rules and starting values accurately, and is easy to read on the big screen. However, typed tuning changes can vanish without warning, and the message overstates how real the August turn-or-wait choice is.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The lock follows Sean's rules faithfully, and water, gates, stuck levers and boat directions read clearly from across the room. | The lock follows Sean's rules faithfully, and water, gates, boat direction and stuck levers all read clearly from across the room. | The lock follows every rule in Sean's sheet, and water, gates, boat direction and stuck levers read clearly from across a room. |
| What holds it back | The message calls August a real choice when its own table favours waiting, and typed tuning values can be silently lost. | Typed tuning values vanish unless Enter is pressed, and the message wrongly calls August a real choice when its own table shows waiting wins. | Typed tuning numbers vanish if N, Space or S is pressed next, and the message wrongly calls August a real choice. |
| Why this grade | A complete, playable prototype with every agreed switch, panel and card working, plus useful balance testing. One misread finding and a tuning-box slip need a quick warning, but the review could run on it as delivered. | Everything agreed at the kickoff is there, works and is easy to read on a big screen. The lost typed values and one overclaim in the message need a quick fix, but the review could run on this. | It is a complete, playable game with every agreed switch, readout and card working, ready for Thursday. The lost typed values and one overstated claim could mislead the discussion, but sliders or Enter avoid the first. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every built-in value, season, boat time and direction, and star target with the spreadsheet: all match
- Stepped the lock through filling, emptying, both levers held, the stuck lever, a boat in the gateway, a dry pond, the waste weir, lost boats, and the mill line: all follow Sean's rules
- Played a full August shift in Chrome at 1920 x 1080 with key presses: start, shift, end card and 2-second hold worked, with no errors and no outside requests
- Re-ran the message's August table with my own scripted player at 0.4 to 1.5 s: the same boats, stars and pattern came out, including the effect of Mill line 1.5
- Looked at screenshots of the start, play, stuck lever, run-through, lookout off, dry pond, question card, key list, tuning panel, readout and end cards: all readable, with nothing important hidden
- Checked the keys against the K22 rev D sheet: A, L and Space are right, repeats are ignored, F9 is left alone and staff keys do not clash
- Typed a new value in the tuning panel, then started a round in different ways: N and Space lose the typed value; Enter, Tab or the on-screen button keep it

Inspector 2:

- Compared every starting value, season value, star rule and all 12 boats in the code with the spreadsheet: all match.
- Ran the lock logic in Node against Sean's rules (part fills, run-through, stuck lever, gates waiting for a boat, dry pond, weir, lost boats, bell): no rule broken.
- Simulated full shifts in both seasons at 0 to 3 s per move, turning at once or waiting. The message's August table can be reproduced (0.5 s: 7 boats and 3.6 s stopped against 7 boats and 0 s; 1 s: 7 against 6; 1.5 s: 6 against 6).
- Checked the Mill line 1.5 claim: the slower player's mill stops about 10 to 18 s when turning at once and 0 s when waiting, in line with the message.
- Opened the file in Chromium at 1920 x 1080: no script errors and no network requests. Start, play, end card, replay, season, lookout, question card, key list, tuning and readout all appear.
- Looked at screenshots of play, stuck lever, run-through, low pond, weir, waiting lines, tuning panel and end cards: readable, with direction shown by shape as well as colour.
- Typed a new Mill line in the tuning panel, then pressed N, Space, S, Enter or T: the value is lost with N, Space and S, and kept with Enter and T.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lock timing at starting values: from gates fully open, a boat takes 3 s in + 1 s gates shut + 5 s fill or empty + 1 s gates open + 3 s out = 13 s. An up boat followed by a down boat is 26 s. Turning the lock around empty adds 1 + 5 + 1 = 7 s, so 20 s per boat when all run the same way.
   - The work **agrees**
2. Water: each full fill takes exactly 1.0 lockful from the upper pond and emptying takes none, so an up then down pair costs 1 lockful. Letting go part way keeps the level; both levers held with gates shut drains 0.2 lockfuls/s, with the chamber level unchanged and no gates opening.
   - The work **agrees**
3. Controls follow the K22 sheet rev D: left lever = A (held), right lever = L (held), button = Space, key repeats ignored. Space also starts and restarts a round. F9 is left alone and the team's own switches use other keys.
   - The work **agrees**
4. Seasons: Spring starts at 5 lockfuls with one added every 30 s; August starts at 3 with one added every 45 s. Capacity 6 and mill line 1 in both. The same 12 boats (5 up, 7 down, at 2, 6, 22, 30, 48, 56, 60, 74, 82, 88, 100, 106 s) come in every round, with the lookout on or off.
   - The work **agrees**
5. Strictly alternating up/down with prompt play (simulated from the rules): 7 boats through in 120 s, 1 lost, 4.0 lockfuls drawn, mill never stopped, in both seasons; pond ends near 5.0 in Spring and 1.67 in August. That is three stars in both.
   - The work **agrees**
6. Third question, August: 8 boats are possible only with a fifth fill, and 3 + 120/45 - 5 = 0.67 is under the mill line of 1, so the mill must stop (about 10 to 22 s in simulation). In Spring 8 boats can be had with no stop. Serving whoever has waited longest gives 6 to 7 boats in August with the mill stopped roughly 20 to 40 s; taking only down boats gives 5, with over 50 s stopped. So the choice is real in August and loose in Spring.
   - The work **agrees**
7. Agreed contents from the 10 June notes: start, full 120 s shift, end card (boats through, mill stopped time, stars at 4 / 6 / 7 with no mill stop), season switch, lookout switch, hidden tuning panel with one-press reset and live readout, hidden card with the three review questions, list of staff keys. Left out: sound, finished art, attract loop, Spanish, saved scores, packet boats.
   - The work **agrees**
8. Display: 1920 x 1080, uphill (Worcester) on the left and downhill (Providence) on the right, 48 px safe area, player text at least 36 px and key numbers or symbols at least 64 px, states not shown by color alone, no failure message, nothing loaded from the internet, and the water-saving trick not told to the player.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
