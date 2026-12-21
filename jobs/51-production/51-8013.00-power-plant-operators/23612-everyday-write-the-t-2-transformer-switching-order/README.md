# Write the T-2 transformer switching order

[All jobs](../../../README.md) › [Production](../../README.md) › [Power Plant Operators](../README.md) › everyday assignment for O\*NET task 23612

> **O\*NET task:** Analyze the layout, instrumentation, or function of electrical generation or transmission facilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out how to take one of two main plant transformers safely out of service and back, writing the step-by-step switching order and marking up the electrical diagram. |
|:---|:---|
| Employer (invented) | Kings River Dairymen's Cooperative, Fresno Powerhouse, Fresno, CA |
| To hand over | Switching order (Word) and marked-up one-line diagram (PDF) |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 11) |
| Left for a person after the AI | **30 minutes**, so 95.5% of a person's time is saved (three judges: 29 minutes, 30 minutes, 68 minutes) |
| Judges from other companies say | Gemini 4 Neon: 40 minutes; Muse Ember: 80 minutes; DeepSeek V4.1 Flash: 1 hour 50 minutes |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Powerhouse huddle, Tue July 21, 2026**
>
> Control room, 1:30. Doris West, Virginia Jones, Jacob Burton, Rosa Bell, Kavita Mejia (production), Russell Hamilton by phone. Typed up by Doris.
>
> **T-2 outage, Sunday July 26**
>
> - Russell's crew is opening up the T-2 tap changer and fixing the X0 weep. His email with the scope is in the folder.
> - Plant stays up. T-1 carries everything, GTG-1 and STG-1 stay on line.
> - Kavita says it's a regular sanitation Sunday, Dryer 2 down, same as the 12th and 19th. (The 5th was light because of the holiday.)
> - Jacob figures 90 minutes to switch out and 2 hours to put it all back, soak included. He and Rosa are on at 0500 and will do the switching.
> - Virginia wants to see that T-1 and SST-1 really can carry it, hour by hour if need be, before she signs anything.
>
> **Action item: William Marshall**
>
> William, you've got the switching order for this one. Take T-2 out, clear it for Russell, and bring it back to normal, the whole trip. Use the blank PH-114 and follow SO-14. The next order number is SW-26-041.
>
> Two things to hand over:
>
> 1. The filled-in switching order, Word file. Add rows wherever you need them. Jacob and Rosa will be reading it step by step out in the yard, so write it for them.
> 2. E-101 marked up to show how we'll be sitting while Russell has the clearance, as a PDF. The drawing's in there as PDF and DXF, so mark up whichever is easier.
>
> The July hourly numbers are in the historian file, and Rosa's device index from May is still good.
>
> Get both to Virginia by noon Thursday so she has time to go through them. Thanks, all.
>
> Doris

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E-101\_Powerhouse\_One-Line\_Rev9.dxf](inputs/E-101_Powerhouse_One-Line_Rev9.dxf) · CAD drawing (DXF), 192 KB
- [E-101\_Powerhouse\_One-Line\_Rev9.pdf](inputs/E-101_Powerhouse_One-Line_Rev9.pdf) · PDF, 60 KB
- [Hamilton\_T-2\_LTC\_scope\_WO\_26-11873.eml](inputs/Hamilton_T-2_LTC_scope_WO_26-11873.eml) · email, 2 KB
- [Historian\_hourly\_Jul01-Jul20\_2026.csv](inputs/Historian_hourly_Jul01-Jul20_2026.csv) · CSV table, 41 KB
- [PH-114\_Switching\_Order\_blank.docx](inputs/PH-114_Switching_Order_blank.docx) · Word document, 38 KB
- [SO-14\_Switching\_and\_Clearances\_Rev6.pdf](inputs/SO-14_Switching_and_Clearances_Rev6.pdf) · PDF, 9 KB
- [Switching\_Device\_Index.xlsx](inputs/Switching_Device_Index.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SW-26-041\_E-101\_Rev9\_Marked.pdf](output/SW-26-041_E-101_Rev9_Marked.pdf) · PDF, 261 KB
- [SW-26-041\_T-2\_Switching\_Order.docx](output/SW-26-041_T-2_Switching_Order.docx) · Word document, 50 KB

SW-26-041\_E-101\_Rev9\_Marked.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SW-26-041_E-101_Rev9_Marked.pdf, page 1" width="420"></a>

SW-26-041\_T-2\_Switching\_Order.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SW-26-041_T-2_Switching_Order.docx, page 1" width="420"></a>

Covering note. The graders had it too.

> Doris, I've filled in switching order SW-26-041 (106 steps, isolation through back to normal) and marked up E-101 for Sunday. Both are ready for Virginia. I left initials, times, lock and tag numbers, and the written-by and reviewed-by dates blank.
>
> **Can T-1 and SST-1 carry it?** Yes, from 0500 to 1800, with Dryer 2 down.
>
> | Carrying the load | Highest expected | Limit | Room |
> |---|---|---|---|
> | T-1, both generators counted off | 11.06 MVA, 1500–1600 | 11.5 MVA | 0.44 MVA |
> | SST-1, both 480 V buses | 1,928 kVA, 1700–1800 | 2,000 kVA | 72 kVA |
>
> - **Fans:** Both limits need the fans in HAND and seen running. Without its fans, SST-1 is over its limit at every hour.
> - **Dryer 2:** Before 0500 or after 1800, the recent Sundays go over the T-1 limit when Dryer 2 is running. The hour-by-hour table is at the back of the order.
> - **Planned times:** Start 0500, clearance issued 0630, released 1430, back to normal 1630. If Russell still has the clearance at 1600, the operators call Kavita to keep Dryer 2 down.
>
> **For Virginia to look at**
> 1. **Low amps at step 16.** SO-14 5.5 wants to see amps before 52-M2 opens. With the generators on line I estimate only 10 to 35 A on 52-M1 and 52-MT that early. As written, a needle on zero means stop and call the shift lead. Is she willing to accept the load shift on PQM-1 and PQM-2 instead?
> 2. **Only two regular Sundays.** The historian starts July 1, and July 5 was the light one, so the highs come from July 12 and 19. They are hourly averages, so short peaks don't show.
> 3. **An extra check I added.** Step 41 tests the T-2 aux cabinet dead at 480 V, because Russell's crew will have their hands in the fans and LTC motor. SO-14 doesn't ask for it.
>
> **For Jacob and Rosa**
> - T-2's aux cabinet has two feeds, MCC-2 4D and MCC-1 6B, and both get locked off. MCC-1 4D and MCC-2 6B are T-1's and stay on.
> - DC-1 ckt 18 also stays on, because it trips the whole south lineup.
>
> **Still needed:** the name of Sunday's shift lead, who issues the clearance and takes it back.
>
> Files are in output/:
> - SW-26-041_T-2_Switching_Order.docx
> - SW-26-041_E-101_Rev9_Marked.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 3 | 2 |
| Without it | 31 minutes | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **28 minutes**. The switching sequence, load study and marked drawing are sound. But the emergency fallback could cut power to half the plant if used at the wrong moment, and the hourly overload check can pass when it should not.
  - Rewrite both "if you get stuck" instructions so that, once the last breaker in each transfer has opened, operators cannot follow them and black out half the plant. (12 minutes)
  - Change the hourly load check to add generator output to the transformer reading, and keep it going until the second transformer is carrying load again. (7 minutes)
  - Add a call after the morning transfer telling the dryer and refrigeration control rooms they may make big starts again, and correct any step references this shifts. (6 minutes)
  - Make Section A and step 57 say Dryer 2 stays down until the step 103 call, not until step 91. (3 minutes)
- **31 minutes** (counts). The switching sequence, isolation points, load study and marked drawing are sound. But the emergency back-out instructions could black out half the plant if followed at the wrong moment, and the hourly overload check would miss an overload.
  - Rewrite both "if you get stuck" instructions so that, once the last breaker has opened, nobody following them can black out half the plant. (15 minutes)
  - Change the hourly load check to add generator output to the transformer meter reading, and keep it going until the second transformer is back in service. (8 minutes)
  - Make the order say in every place that Dryer 2 stays off until the final all-clear call at step 103, not step 91. (4 minutes)
  - Add a call after the morning transfer telling the dryer and refrigeration control rooms they can resume normal starts, while Dryer 2 stays off. (4 minutes)
- **32 minutes**. The switching sequence, isolation points, load study and marked drawing are sound. But the emergency back-out wording could cut power to half the plant, and the hourly load check would miss an overload. Both are short wording fixes.
  - Limit both "if you get stuck" instructions to before the last breaker opens, and say what to do after that, so following them cannot black out half the plant. (15 minutes)
  - Change the hourly load check to add generator output to the transformer meter reading, and keep it going until the second transformer is carrying load again at step 91. (8 minutes)
  - Make section A and step 57 say Dryer 2 stays off until the step 103 call, not step 91, so it cannot start mid-transfer. (4 minutes)
  - Tell the dryer and refrigeration control rooms when the morning hold on big starts ends, by adding a release call after step 18. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The "if you get stuck" instructions cover the whole transfer, including after its last breaker opens (steps 17 and 94). Followed at that point, they cut Bus B's only remaining transformer supply and black out half the plant. They need a cut-off or a re-close first. *(reasoning or advice)*
2. The hourly check only asks whether the T-1 meter is under 11.5 MVA. With the generators running it reads about 5, so it passes even when total plant load is too high. It should add generator output and continue until step 91, not stop at 58. *(reasoning or advice)*
3. The order gives two release points for Dryer 2, the load that would overload T-1. Section A and step 57 say step 91, while the transfer is still under way. Step 103 says only after the plant is back on two transformers, which is right. *(reasoning or advice)*
4. Step 11 asks the dryer and refrigeration control rooms to avoid big starts "until we call back", but no step calls them once the morning transfer is done. The next call is step 87, that afternoon. A release call is needed after step 18. *(missing)*

Slips that would do no harm:

1. Several restoration steps, such as 72, 77 and 84, put removing a lock and tag and operating the device under one step and one initial. The plant's standing order calls for one operation per step. The sequence itself is correct. *(layout or craft)*

The verdict: The load figures, safe hours, isolation points, grounding and switching sequence are correct, and the marked drawing matches them. Before use, fix the emergency back-out instructions, which can black out half the plant, the hourly load check, and the conflicting Dryer 2 release point.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The full 106-step sequence is correctly ordered, isolates every feed into T-2, and tells operators exactly what to see before moving on. | A complete, correctly sequenced 106-step order with every backfeed isolated, interlock keys tracked, and loading proved hour by hour. | The full 106-step sequence is correct, with every backfeed path locked, keys tracked, and an hour-by-hour load check showing T-1 can carry the plant. |
| What holds it back | The "if you get stuck" instructions would black out Bus B if followed after the transfer's last breaker has opened. | The "if you get stuck" instructions have no cut-off, so following them after the last breaker opens would black out half the plant. | The "if you get stuck" instructions, followed after the last breaker opens, would black out Bus B, and the hourly load check misses generator output. |
| Why this grade | The switching sequence, isolation points, load study and marked drawing are sound and easy to follow. The flawed back-out note, weak hourly load check and conflicting Dryer 2 release need correcting, but the engineer's review could fix them quickly. | The main switching, grounding and restoration sequence is sound, and the marked drawing matches it. The fallback note, hourly load check and Dryer 2 release need correcting, but the engineer's review could fix them in a few lines. | The switching steps, isolation points, load figures and marked drawing are right and easy to follow in the yard. The fallback note, hourly check and Dryer 2 release need correcting, which Virginia's review could do quickly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **29 minutes**. The sequence, isolation points, load check and marked drawing are sound. But the emergency back-out instructions could black out half the plant if followed late, and the calls to the dryers are incomplete and contradictory. These are short corrections.
  - Limit both "if you get stuck" instructions: the first only while T-2's main breaker is closed, the second only while the 12 kV tie is closed. Otherwise stop and call. (10 minutes)
  - Add a step after step 17 calling the dryers and refrigeration to lift the ban on big starts, with Dryer 2 staying down, then correct the later step numbers and references. (15 minutes)
  - Change Section A and step 57 so Dryer 2 stays down until the final all-clear call, matching steps 87 and 103. (4 minutes)
- **30 minutes** (counts). The sequence, safety isolation, load check and marked drawing are sound. But the emergency back-out instructions could cut power to half the plant if followed too late, and two messages to the dryers are missing or contradictory.
  - Limit both "if you get stuck" instructions to while the breaker in question is still closed, and say what to do after it opens, so following them cannot black out half the plant. (15 minutes)
  - Add a phone call after the morning transfer telling the dryers and refrigeration that big starts are allowed again, with Dryer 2 still held down, and fix the step numbers affected. (10 minutes)
  - Make every mention of Dryer 2's restart say it waits for the final all-clear call, not the earlier moment when the transformers are first joined. (5 minutes)
- **68 minutes**. The switching sequence, load check and marked drawing are sound. But the emergency back-out instructions could black out half the plant if followed late, Dryer 2's restart point is contradictory, and combined steps break the plant's own rule.
  - Limit the morning "if you get stuck" instruction to while T-2's main breaker is still closed, and say what to do once it is open (step 17). (10 minutes)
  - Limit the afternoon "if you get stuck" instruction to while the 12 kV tie is still closed, and say what to do once it is open (step 94). (8 minutes)
  - Make the order say everywhere that Dryer 2 stays down until the call at step 103, correcting section A and step 57, which say step 91. (5 minutes)
  - Add a call after step 17 telling the dryers and refrigeration that big starts are allowed again, with Dryer 2 still staying down. (5 minutes)
  - Split the return steps that combine removing locks, handling keys and operating switches into single-action steps, then renumber and correct every step reference. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The "if you get stuck" instruction for moving the plant onto T-1 has no cut-off. Once T-2's main breaker is open (step 17), following it cuts half the plant off from its transformer supply. It should apply only while that breaker is closed. *(reasoning or advice)*
2. The "if you get stuck" instruction for bringing T-2 back says T-1 keeps the plant. Once the 12 kV tie is open (step 94), following it blacks out half the plant instead. It should apply only while that tie is closed. *(reasoning or advice)*
3. Step 11 asks the dryers and refrigeration to make no big starts "until we call back", but no step makes that call after the morning transfer. The next call, at step 87 in the afternoon, repeats the ban. A release call is needed after step 17. *(missing)*

Slips that would do no harm:

1. The order gives two release points for Dryer 2. Section A and step 57 say step 91, when the transformers have only just been tied together; steps 87 and 103 say wait for the call at step 103. It should say step 103 throughout. *(reasoning or advice)*
2. Several return steps, such as 77 and 84, put removing the lock and tag, returning a key and operating the switch under one set of initials. The plant's standing order requires one operation per step. *(layout or craft)*

The verdict: The load figures, safe hours, isolation points, grounding and switching sequence are sound, and the marked drawing matches them. But both emergency back-out instructions would black out half the plant if followed after the last breaker opens, so they must be fixed before use.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The full switching sequence is correct, isolates every feed including both hidden auxiliary supplies, and proves hour by hour that one transformer can carry the plant. | The switching sequence is right both ways, finds every backfeed including the second aux supply, and proves the loading hour by hour. | The full switching sequence, interlock keys, both hidden auxiliary feeds and hour-by-hour loading are right, with clear expected readings at each step. |
| What holds it back | The two "if you get stuck" instructions have no cut-off, so following them after the last breaker opens would black out half the plant. | The two "if you get stuck" instructions lack a cut-off, so using them after the final breaker opens would black out half the plant. | The two "if you get stuck" instructions lack a cut-off, so following them after the last transfer step could black out half the plant. |
| Why this grade | The main sequence, load check and marked drawing are right and more thorough than usual. The fallback notes and a missing release call need short fixes at review, but the steps followed as written are safe. | The main sequence, isolation, grounding, load check and marked drawing are sound and easy to follow. The fallback notes need a limit and one phone call is missing, but the reviewer could fix these in minutes. | The main sequence safely isolates, grounds and restores the transformer, and the marked drawing matches it. The emergency back-out notes and a missing phone call need fixing at review, but most operators' orders would have more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated gross plant MVA for all 24 hours on July 5, 12 and 19 from the historian: every value in Attachment 1 matches, including the 11.06 MVA peak at 1500-1600.
- Recalculated SST-1 plus SST-2 kVA by hour: matches, including the 1,928 kVA peak at 1700-1800 and 2,319 A at 480 V.
- Checked the 0500-1800 window against the 11.5 MVA and 2,000 kVA limits: correct.
- Estimated the ammeter readings quoted at steps 15-17 and 91-94 from historian data: all reasonable.
- Traced the K1-2, K2-2, K3-2 and K4-2 interlock keys through isolation and restoration: the sequence works.
- Checked the clearance points, grounds, LTC neutral, test-dead, 30-minute utility call and 30-minute soak against SO-14: all present and in order.
- Checked device names, locations and panels against the Switching Device Index: no errors found.
- Traced the 'If you get stuck' instructions from each step they cover: the C2 instruction fails once 52-M2 is open.
- Cross-checked the Dryer 2 release point between section A, step 57, step 87 and step 103: they conflict.
- Viewed the marked E-101 and all 11 order pages: positions, CP and G numbers and yellow highlighting agree with the order, and everything is readable.

Inspector 2:

- Recomputed gross MVA and SST kVA for July 5, 12 and 19 from the historian: all 24 rows of Attachment 1, the 11.06 MVA and 1,928 kVA peaks, the 0500-1800 window and the 10.9 MVA evening figure check out.
- Worked out breaker currents for steps 13-17 and 91-94 from the historian loads: the expected ammeter readings are reasonable.
- Traced the K1-2, K2-2, K3-2 and K4-2 key interlocks through isolation and return against SO-14 Appendix A: the order works.
- Checked CP-1 to CP-7, G-1 and G-2, locations, panels and circuits against the device index and E-101: correct and complete.
- Checked SO-14 sections 4 to 8 (LTCs, 43 switches, 480 V transfer, test dead, grounds, 30-minute soak, calls) against the normal step sequence: followed.
- Walked the two 'If you get stuck' back-out instructions from each step they cover: both fail once the last breaker of the transfer has opened.
- Viewed the marked E-101 and all 11 order pages: legible, and the drawing matches section D and the clearance condition.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Gemini 4 Neon (Google): 40 minutes**. The drawing and load study are solid, but the switching order has flaws that could black out half the plant, miss a transformer overload, restart a major load early, or leave production waiting all day.
  - Limit the fallback instructions in both power transfers so they cannot be used after the last breaker opens and cut power to half the plant. (10 minutes)
  - Update the hourly load check to add generator output to the transformer meter reading and keep checking until the second transformer takes load again. (10 minutes)
  - Fix the conflicting restart rules for Dryer 2 in Section A and step 57 so it stays off until step 103, after both transformers are running. (5 minutes)
  - Add a callback step after step 18 releasing the dryer and refrigeration control rooms from their morning hold on big starts, and update later step numbers. (15 minutes)
- **Muse Ember (Meta): 80 minutes**. The switching sequence and loading analysis are sound, but the abort steps, live load check and Dryer 2 release could mislead operators and risk a blackout, so they must be corrected before signing.
  - Limit the 'if you get stuck' abort steps in both transfers to before the final breaker opens, or require re-closing the tie first. (20 minutes)
  - Rewrite the hourly check to add generator output to the transformer meter, compare the total with the limit, and keep checking until the return transfer starts. (20 minutes)
  - Change the Dryer 2 release in the summary and step 57 from step 91 to step 103, so it is only released after both transformers are back on load. (10 minutes)
  - Insert a call after step 18 releasing Dryer 1, Dryer 2 and refrigeration from the no-big-starts request, and renumber later steps and cross-references. (30 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 1 hour 50 minutes**. Not usable as it stands: followed after the last breaker, the recovery note blacks out Bus B, and the hourly check would pass an overloaded T-1. The sequence, interlocks, load study and marked one-line are otherwise sound.
  - Rewrite both 'if you get stuck' notes (C2 and E5) so they only apply while 52-M2 is still closed; after steps 17 and 94 nothing may open 52-MT and black out Bus B. (20 minutes)
  - Change the hourly check in step 55 to compare gross plant load (PQM-1 + PQM-2 + GTG-1 + STG-1, in MVA) against 11.5 MVA, and keep checking until step 91, not step 58. (20 minutes)
  - Make Dryer 2's release point consistent: section A and step 57 must say it stays down until step 103, not step 91. (10 minutes)
  - Add a step after step 18 calling the three control rooms back to release the 'no big starts' hold taken in step 11 (Dryer 2 still stays down). (10 minutes)
  - Split every step that removes a lock and tag and then operates the device into two steps (72, 77, 84, and also 60, 65, 66, 68, 70, 97, 98), renumbering and updating all step references. (50 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. T-1 loading: gross plant load = PQM1 + PQM2 + GTG1 + STG1, MW and MVAR summed separately (SST load is already inside the PQM readings, so it is not added again). Highest Sunday hour inside the usable window is 11.06 MVA (July 12, 1500) against the 11.5 MVA summer limit, so it fits with about 0.4 MVA to spare, both T-1 fan stages in HAND.
   - The work **agrees**
2. Usable hours: worst of the July 5, 12 and 19 Sundays is under 11.5 MVA only from 0500 to 1800 (0400 hour is 11.64, 1800 hour is 11.86, 1900 hour is 13.02). If the job runs past 1800, Dryer 2 (52-F4) stays down until T-2 is back.
   - The work **agrees**
3. Planned times: start 0500, clearance issued about 0630, released about 1430 (8 hours), normal about 1630, leaving about 90 minutes before 1800. Includes at least 30 minutes of unloaded soak.
   - The work **agrees**
4. SST-1 loading: SST1 + SST2 summed as kW and kVAR peaks at about 1,905 kVA in the planned hours (July 19, 1500) and 1,928 kVA in the whole 0500-1800 window (July 19, 1700). That is over the 1,500 kVA rating without fans and under 2,000 kVA with fans, so SST-1 fans must be in HAND and seen running before the transfer.
   - The work **agrees**
5. Isolation order: 43-MT and 43-ST to MANUAL, both LTCs to MANUAL and voltages matched, then close 52-MT, close 52-ST, open 52-S2, open 52-M2 inside 10 minutes. 52-S2 must open before 52-M2, or the 480 V tie becomes the only link between T-1 and T-2. Then T-1 LTC to AUTO, 89-SS2 open (key K4-2), T-2 LTC run to neutral while unloaded and before its supply is removed, 52-H2 open, 89-H2 open (K1-2), 52-M2 racked to DISCONNECTED (K3-2), PT-2L withdrawn, test dead, ground.
   - The work **agrees**
6. Clearance points: 89-H2 open, 52-M2 racked to DISCONNECTED, 89-SS2 open (with 52-S2 racked out behind it) because SST-2 is tapped ahead of 52-M2 and can backfeed, PT-2L drawer withdrawn, both T-2 auxiliary supplies off (MCC-2 cub 4D and MCC-1 cub 6B), and DC-1 ckt 14 (52-H2 close/trip) off. 52-H2, being only an open breaker, is not a clearance point.
   - The work **agrees**
7. Grounds: 57-H2 closed on the 70 kV side (needs K2-2 and K3-2) and portable set PG-2 at the GS-2 studs, rear of cub 11, on the 12.47 kV side, each after a test for dead.
   - The work **agrees**
8. Restoration order: PG-2 and 57-H2 off and counted first, then 86/T2 reset, PT-2L in, aux and DC supplies on, 52-M2 and 52-S2 racked in open, 89-H2 then 52-H2 closed, 30-minute unloaded soak, 89-SS2 closed, T-1 LTC to MANUAL and T-2 raised from neutral to match, close 52-M2, close 52-S2, open 52-ST, open 52-MT (480 V tie opens while the 12 kV set is still closed). LTCs, fans, 43-MT and 43-ST back to AUTO last.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
