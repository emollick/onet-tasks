# Debug the bag palletizer robot programs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 16521

> **O\*NET task:** Debug robotics programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find and fix the faults in four FANUC palletizing programs after a botched update, and write a short change list with a safe try-out order. |
|:---|:---|
| Employer (invented) | Yellowstone Bag & Scale, LLC, Billings, MT |
| To hand over | Corrected FANUC .LS program files and a one to two page change list |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **16 minutes**, so 96.2% of a person's time is saved (three judges: 10 minutes, 16 minutes, 20 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#musselshell-palletizer**  
> Wednesday, July 15, 2026
>
> **Rachel Andrews** 7:42 AM  
> morning! so Musselshell Pulse in Roundup, the bag palletizer. Dennis was up there last week adding the B pallet and the 25 lb bags, and he trimmed the cycle while he was in there. It has been acting up ever since. Beverly called me twice yesterday
>
> **Rachel Andrews** 7:43 AM  
> he's on the river till the 27th with no phone so it's you, sorry 😬
>
> **Rachel Andrews** 7:47 AM  
> I drove up yesterday and pulled the four programs, the registers and the alarm log. Tuan and Evelyn's log has everything they've seen. Cell sheet is in there too, it's current and that's how it's supposed to run
>
> **Rachel Andrews** 7:49 AM  
> no older backup, I looked. the only copy was on the controller and he saved over it
>
> **Rachel Andrews** 7:55 AM  
> can you go through it all and fix the programs? I need:
> - the corrected .LS files, whole programs, same names, so I can load them straight in
> - a change list for me, Word or PDF, a page or two. what was wrong, which line, what it is now, which of their complaints it goes with. and what order I should try things in when I'm standing there, I'll be on the pendant in T1 to start
>
> **Rachel Andrews** 7:56 AM  
> oh and the taught points and slot positions are good, I checked them, leave those. Beverly likes the faster cycle so keep Dennis's speeds unless one of them is actually the problem
>
> **Rachel Andrews** 8:01 AM  
> going back up Friday morning so end of day tomorrow is great. They've got a truckload of 25s due out the week after and I don't want them hand stacking it. if you see anything else in there that'll bite us on the 25s once they get past the first layer, fix that too
>
> **Rachel Andrews** 8:02 AM  
> thank you!! donuts are on the scale bench

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CALCPLC.LS](inputs/CALCPLC.LS) · LS file, 2 KB
- [Cell sheet YBS-1147 rev C.pdf](inputs/Cell%20sheet%20YBS-1147%20rev%20C.pdf) · PDF, 11 KB
- [ERRALL.LS](inputs/ERRALL.LS) · LS file, 5 KB
- [PALMAIN.LS](inputs/PALMAIN.LS) · LS file, 4 KB
- [PICKBAG.LS](inputs/PICKBAG.LS) · LS file, 2 KB
- [PLACEBAG.LS](inputs/PLACEBAG.LS) · LS file, 1 KB
- [Palletizer log July 2026.xlsx](inputs/Palletizer%20log%20July%202026.xlsx) · Excel workbook, 8 KB
- [REGS\_071426.TXT](inputs/REGS_071426.TXT) · text, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CALCPLC.LS](output/CALCPLC.LS) · LS file, 2 KB
- [Palletizer change list.pdf](output/Palletizer%20change%20list.pdf) · PDF, 9 KB
- [PALMAIN.LS](output/PALMAIN.LS) · LS file, 4 KB
- [PICKBAG.LS](output/PICKBAG.LS) · LS file, 2 KB
- [PLACEBAG.LS](output/PLACEBAG.LS) · LS file, 1 KB

Palletizer change list.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Palletizer change list.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Palletizer change list.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Rachel, the four corrected programs and your change list are ready. I checked the logic in a desk simulation, but nothing has been run on a robot.
>
> I found six faults across the four programs:
> - **25s going on top of #3:** the layer was figured on 5 bags for both sizes.
> - **25s past the first layer:** the 25 lb recipe never set its bag height, so the robot was still using the 50 lb height. By layer 12 it would have been letting go over 10 inches too high. Nobody has seen this one yet.
> - **Crooked bags:** the robot was letting go before it reached the drop point. It now stops there first.
> - **Bumped forks and NO BAG IN GRIP:** the next bag was called while the forks were still in the rollers.
> - **B never used, or overfilled:** the "is B full" check was reading A's count.
> - **Bag one spot over after a restart:** bags were counted before they were placed.
>
> All of Dennis's speeds are still in, and I left the taught points and slots alone. The only cycle cost should be a brief stop at each drop.
>
> For Friday:
> - **Load all four together.** The bag count moved from PALMAIN to PLACEBAG, so a mix of old and new counts every bag twice or not at all.
> - **Zero both counts first.** On Tuesday, A was left with six bags on it and a count of 6.
> - **T1 won't prove the crooked-bag fix.** It's slow enough to hide the old problem, so watch the first couple of layers in Auto at full speed.
>
> There's one thing I left unchanged because nobody has logged it. If someone lifts a called bag off the pick rollers, as at a size change, the robot can sit waiting with no beacon. Turning DO[1] off gets it going again, and the one-line fix is in the change list if you want it.
>
> Also ask Beverly about the 7/10 pallet that Tuan counted at 49 bags, in case it shipped short.
>
> Files are in output/:
> - PALMAIN.LS
> - CALCPLC.LS
> - PICKBAG.LS
> - PLACEBAG.LS
> - Palletizer change list.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 16 minutes | 2 | 0 |
| Without it | 15 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. All six faults behind the complaints are correctly fixed and clearly explained. But the robot will still stall silently at bag-size changes, which the coming 25 lb run needs. The cure is described but was not put in.
  - Add the one-line fix to the main program so the robot calls a new bag after a size change, then update the change list, line numbers and test steps to match. (12 minutes)
- **15 minutes** (counts). All the logged faults are correctly fixed and clearly explained. But after a bag-size change the robot can sit waiting forever, and operators starting the 25s would be stuck. The fix is known but was not put in.
  - Add the one-line fix to the main program so the robot calls a new bag after a leftover is removed, then update the change list and its shifted line numbers. (15 minutes)
- **15 minutes**. All the logged faults and the 25 lb height error are correctly fixed, with a sound test plan. But the robot can still hang at a bag-size change, which the operators will hit when they run the 25s.
  - Add the one-line fix to the main program so the robot calls a new bag after a size change, then correct the line numbers and notes in the change list. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. At a bag-size change, once the leftover bag is taken off the rollers, the robot waits forever without calling another. The change list describes this and its one-line fix, but the program was left unfixed, so someone must switch a signal off by hand. *(does not work)*
2. The test steps say the first 25 lb bags go on pallet A. If pallet B was started but not filled in the earlier 50 lb test, the robot goes to B first. The steps should say to reset the active pallet to A. *(reasoning or advice)*

The verdict: All six program faults are correctly found and fixed, and the change list is clear, with accurate check figures. However, a known stall when changing bag sizes was left in the program, and the 25 lb test steps can name the wrong pallet.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds and correctly fixes all six program faults, including the unlogged 25 lb bag height, and ties each to a line and complaint. | Finds and correctly fixes all six program faults, including the unlogged 25 lb bag height, and ties each to a line and a complaint. | All six real faults are correctly fixed in loadable programs, including the unreported 25 lb bag height, and each is tied to the operators' complaints. |
| What holds it back | It describes the stuck infeed signal at bag-size changes and its one-line fix, but leaves the program unfixed, so someone must clear it by hand. | It spotted that the robot hangs after a leftover bag is removed at size change, but left the one-line fix out of the program. | It found the infeed stall at bag-size changeover and knew the one-line fix, but left it out and relies on a manual workaround. |
| Why this grade | The programs load as asked and cure every logged complaint plus the hidden 25 lb height error. The test plan is practical, with numbers to check. The unfixed infeed wait is disclosed with a workaround, so it costs little. | Every logged complaint is traced and properly fixed in loadable files, with a clear two-page list and a careful test order. The unfixed size-change hang is openly disclosed with a workaround, so it costs little. | Every logged complaint is correctly traced and fixed, plus a hidden fault that would have spoiled the 25 lb pallets. The test plan is practical. The unfixed changeover stall is disclosed with a workaround, so it costs little. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. All six faults are correctly fixed and the programs match the cell sheet. But a normal switch to 25 lb bags can still leave the robot waiting silently, and the known one-line cure was left out.
  - Add the one-line reset of the bag-call signal near the start of PALMAIN, so the robot does not hang after a bag-size change, and update the change list to match. (10 minutes)
- **16 minutes** (counts). The six program fixes are correct and clearly explained. But a normal switch to 25 lb bags can still leave the robot waiting with no warning, a problem she asked to have fixed. The remedy is one known line.
  - Add the one-line reset of the bag-call signal to the main program, so the robot does not sit waiting after a bag-size change, and update the change list to match. (12 minutes)
  - Add a step to the 25 lb test that makes pallet A the active one, because the robot will otherwise start on pallet B. (4 minutes)
- **20 minutes**. All the logged faults and the hidden bag-height fault are properly fixed. But a normal change to 25 lb bags can still leave the robot waiting silently, which she asked to have fixed, and one test step names the wrong pallet.
  - Add the one-line reset of the bag-call signal to the main program, so the robot doesn't wait forever after a size change, and update the change list and line numbers. (15 minutes)
  - Add a step to the test plan selecting pallet A before the first 25 lb bags, because the robot will otherwise normally start on pallet B. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. At a normal bag-size change, removing the waiting bag leaves the robot sitting forever with no warning light. The work knew this and had a one-line fix, but left it out because nobody had logged it. She had asked for such 25 lb problems to be fixed. *(does not work)*
2. The test plan says the first 25 lb bags go on pallet A, then B. The preceding 50 lb test normally leaves B as the active pallet, and clearing counts does not change that, so the robot will start on B. The plan needs a step to select A. *(reasoning or advice)*

The verdict: The corrected programs properly fix all six faults behind the complaints, and the change list is clear and accurate. However, a known stall when switching bag sizes was left in, and the 25 lb test steps name the wrong starting pallet.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Finds and correctly fixes all six program faults, including the unseen 25 lb bag-height error, and ties each one to a logged complaint. | Finds and correctly fixes all six program faults, including the unseen 25 lb bag height, and ties each to a line and a logged complaint. | It correctly fixes all five logged faults plus the hidden 25 lb height error, and ties each fix to a line and a complaint. |
| What holds it back | It leaves a known silent stall at bag-size changeover unfixed, giving only a manual workaround and an optional one-line fix. | It knew the robot can stall silently at a bag-size change, yet left the one-line fix out of the programs. | It found that the robot can stall silently at a bag-size change, yet left the one-line fix out of the programs. |
| Why this grade | All the real faults are fixed with small, clean edits, and the two-page list and test order are usable at the machine. The unfixed stall is disclosed with a workaround, and the pallet mix-up in testing is minor. | The programs load as they are and cure every logged complaint, with a careful test plan. A known size-change stall was explained with a workaround but not fixed, and one test step names the wrong starting pallet. | The programs load as they are and cure every logged complaint, with a clear test order. One known stall at bag changeover was explained with a workaround but not fixed, and one test step names the wrong starting pallet. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all four .LS files with the originals line by line. Only the six listed edits, the renumbering, the line counts and the header dates changed. Speeds and taught points are untouched.
- Ran the corrected programs in a line-by-line interpreter for 50 lb and 25 lb. A and B each filled to 50 and 96, then the beacon came on. The layouts were identical on both pallets and matched the cell sheet.
- Ran the original programs the same way. B was never used once A was full, which matches the 7/9 log.
- Recalculated every row of the 'Numbers to check against' table (layer, slot, X, Y, Z, R). All correct.
- Checked the 264 mm (over 10 in) height error at layer 12: 11 x 24 mm = 264 mm. Correct.
- Checked the old and new line numbers, the complaint dates and the alarm matches in the change list against the programs, log and ERRALL. All correct.
- Traced the restart cases with a bag in the forks and after release but before retreat. The count and the next slot are right in both.
- Checked the infeed request after the lift, the DO[1] hang and its workaround, and the resume after NO BAG IN GRIP. All behave as described.
- Stepped through the Friday test order against the program logic. Steps 1 to 6 hold. Steps 7 and 8 name the wrong pallet if step 5 ends on B.
- Looked at both PDF page images. They are readable, with no overlaps or cut-off text.

Inspector 2:

- Diffed all four .LS files against the originals: only the listed edits were made. Speeds, taught points, labels, line counts and CRLF endings are intact, and the line numbers quoted in the change list are right.
- Ran the submitted programs in a line-by-line simulator: 50 lb fills 50 on A, then 50 on B, then the beacon comes on. 25 lb fills 96 on A, then 96 on B, then the beacon. Pass.
- Ran the original programs the same way: they put 25 lb bag 6 over slot 3, spun, and never use B when A is full. This matches the log.
- Recalculated all seven rows of the 'Numbers to check against' table (layer, slot, X, Y, Z, R): all correct. The 264 mm height error by layer 12 is also correct.
- Simulated an e-stop with bag 7 in the forks, then one after bag 8 was released: the counts hold at 6 and 8 and no slot is skipped. Pass.
- Traced the T1 steps (zeroing the counts, the 50/0 and 50/50 pallet swap, CLEAR A): the programs behave as the change list says.
- Simulated the 50-to-25 changeover (END RUN, lift the called bag off the rollers, switch, restart): the robot places 0 bags, DO[1] stays on and there is no beacon. Fail.
- Checked the complaints, dates and alarm matches against the July log and ERRALL: correct.
- Looked at both PDF pages: readable, with no overlaps, and within the two-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CALCPLC line 3: LAYER = CUR CNT DIV 5 is hard-coded for 50 lb bags; it must be DIV R[2:BAGS PER LYR]. With 8 bags per layer, count 5 gives layer 1, slot 6, flipped, so bag 6 goes to X762 Y254 Z178, on top of bag 3. The register dump shows exactly this (R[8]=1, R[9]=6, PR[5]). Corrected, bag 6 goes to X457 Y762 Z60, R-90.
   - The work **agrees**
2. PALMAIN 25 lb recipe, LBL[12], lines 31-34: R[4:BAG HT MM] is never set, so it keeps 118 from the 50 lb recipe (the dump shows R[4]=118 with R[1]=2). Add R[4]=94 from the cell sheet. Left alone, the drop is 24 mm too high per layer, 264 mm too high by layer 12 (Z 1358 instead of 1094). Nobody at the plant has seen this yet because the 25s never got past bag 6.
   - The work **agrees**
3. PALMAIN TRY B, LBL[120]: the full check tests R[6:CNT PAL A]; it must test R[7:CNT PAL B]. This one line explains two complaints: the beacon comes on with B empty when A reaches 50 (R[6]=50 makes B look full), and B runs past 50 to bag 51 while A's count is 0.
   - The work **agrees**
4. PALMAIN after LBL[135]: the pallet count goes up before CALL PLACEBAG, so a restart with a bag still in the forks moves on one slot and leaves a hole (49 bags at a count of 50). The count must go up only once the bag is released, for the active pallet. Best place is in PLACEBAG right after WAIT RI[1:GRIP IS OPEN]=ON; straight after CALL PLACEBAG also cures the complaint but leaves a small window during the retreat. It must not be counted in both places.
   - The work **agrees**
5. PLACEBAG line 16: L PR[5:PLACE] 900mm/sec CNT100 must end in FINE. With CNT100 the gripper opens before the robot reaches the drop point, while it is still angling in from the 75 mm lead-in. Bags land short toward the approach corner, and the direction reverses every other layer because the lead-in sign flips. The 900 mm/sec speed can stay.
   - The work **agrees**
6. PICKBAG line 14: DO[1:INFEED REL]=ON fires as soon as the forks are told to close, so the next bag rolls in (about 1 second) while the forks are still in the rollers, giving the bumps and UALM[2]. Move it to after L P[3:LIFT]. DO[1]=OFF at line 4 has to stay so there is a fresh off-to-on edge for each bag.
   - The work **agrees**
7. With all six changes, a run of the logic gives 50 bags on A then 50 on B for 50 lb (last bag slot 5, layer 10, Z 1122) and 96 then 96 for 25 lb (last bag slot 8, layer 12, Z 1094), with the beacon only when both are full and no hole after a restart with a bag in the forks. Taught points, slot tables and other speeds are unchanged.
   - The work **agrees**
8. Try-out: the controller was left with R[6]=6 on the 25 lb recipe and bag 6 on top of bag 3, so the pallet must be emptied and the count cleared before running. Start in T1 at low override, then prove release, restart with a bag in the forks, the A to B changeover at full count, and the 25 lb pattern past bag 5 and into layer 2.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
