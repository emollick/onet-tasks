# Specify the DW8 control box power supply

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › everyday assignment for O\*NET task 7403

> **O\*NET task:** Specify power supply requirements and configuration, drawing on system performance expectations and design specifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the power supply specification, and the power budget behind it, for a fishing-boat camera recorder that must run on 12 V and 24 V vessels. |
|:---|:---|
| Employer (invented) | Shilshole Marine Data, Inc., Seattle, WA |
| To hand over | Word power supply specification and Excel power budget |
| Time a person needs from scratch | **22 hours** (three estimates: 18, 22, 24) |
| Left for a person after the AI | **62 minutes**, so 95.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 57 minutes, 62 minutes, 67 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket HW-1187: DW8 power supply spec**  
> Opened by: Kimberly Yang, DW8 program  
> Queue: Hardware Engineering  
> Opened: Mon Jan 12, 2026  
> Due: Tue Jan 20
>
> Hi hardware folks!
>
> We need the power supply spec for the DW8 control box. Nicole is sending it to two power supply houses for quotes on Thursday the 22nd, and they'll quote exactly what it says. The DW4 supply is too small, and this time the backup is going inside the supply. No more external UPS, yay.
>
> Two things please:
>
> 1. The spec, as a Word doc, laid out like the DW4 one (SMD-PS-0041, attached). Sophia has reserved SMD-PS-0058 for it, rev A, and the part number is 310-0058. Joe will sign it off. Include a block diagram of the supply configuration and the pinouts for J2 and J3. You can pick the pin order.
> 2. The power budget behind it, in Excel with live formulas. Emma's load list will change again (the stereo camera is still pre-production), and Joe wants to see where each number came from.
>
> One supply has to cover both builds, 8 cameras on 24 V boats and 4 cameras on 12 V boats.
>
> Oh, and Raymond needs the breaker size for each kind of boat so he can warn the installers. The DW4 spec has a line for that, so just put it in the same spot.
>
> Attached:
> - Emma's power and thermal requirements
> - her load list, r5
> - Joe's budgeting guide, HDG-07
> - Raymond's boat survey from last season
> - Pamela's power-on capture from last week, since the drives and the compute module both jump at startup
> - the DW4 spec
>
> If you have to make a call on something, make it and say so in the workbook. The spec itself should read clean for the vendors.
>
> Thank you!! Kimberly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DW8-SRD-012\_Power\_and\_Thermal\_r0.7.pdf](inputs/DW8-SRD-012_Power_and_Thermal_r0.7.pdf) · PDF, 152 KB
- [DW8\_EVT2\_PowerOn\_Capture\_2026-01-07.csv](inputs/DW8_EVT2_PowerOn_Capture_2026-01-07.csv) · CSV table, 134 KB
- [DW8\_Load\_List\_r5.xlsx](inputs/DW8_Load_List_r5.xlsx) · Excel workbook, 12 KB
- [HDG-07\_Power\_Budgets\_and\_PSU\_Ratings\_iss4.pdf](inputs/HDG-07_Power_Budgets_and_PSU_Ratings_iss4.pdf) · PDF, 52 KB
- [SMD-PS-0041\_revC\_DW4\_Power\_Supply\_Spec.docx](inputs/SMD-PS-0041_revC_DW4_Power_Supply_Spec.docx) · Word document, 71 KB
- [Vessel\_Power\_Survey\_2025.xlsx](inputs/Vessel_Power_Survey_2025.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SMD-PS-0058\_revA\_DW8\_Power\_Budget.xlsx](output/SMD-PS-0058_revA_DW8_Power_Budget.xlsx) · Excel workbook, 256 KB
- [SMD-PS-0058\_revA\_DW8\_Power\_Supply\_Spec.docx](output/SMD-PS-0058_revA_DW8_Power_Supply_Spec.docx) · Word document, 255 KB

SMD-PS-0058\_revA\_DW8\_Power\_Supply\_Spec.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SMD-PS-0058_revA_DW8_Power_Supply_Spec.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SMD-PS-0058_revA_DW8_Power_Supply_Spec.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Kimberly,
>
> The DW8 power supply spec (SMD-PS-0058 rev A, five pages, laid out like the DW4 one) and the power budget workbook are ready for Joe.
>
> **Breakers, for Raymond: 40 A on 12 V boats, 25 A on 24 V boats.** DW4 was 20 A and 10 A, so a boat moving up from DW4 needs a new breaker and probably heavier cable. On the weakest 12 V boat in his survey, battery and cable together can't be more than about 33 milliohm, or the box sees less than 10 V.
>
> | | 24 V boats, 8 cameras | 12 V boats, 4 cameras |
> |---|---|---|
> | Total output | 300 W | 220 W |
> | Lowest steady input | 20 V | 10 V |
> | Minimum efficiency | 89 % | 85 % |
>
> The supply rides through a 2.0 s loss of input, then has 45 s to shut down cleanly.
>
> **Calls Joe should look at first** (all 23 are on the Decisions sheet):
> - **Two ratings, one part.** Asking for 300 W at 10 V would mean a bigger, dearer supply that no boat needs.
> - **Input isolated from all outputs.** DW4 wasn't, but Emma's requirements need it.
> - **Overvoltage faults clear by themselves.** The DW4 wording left the supply off until it was reset, which doesn't suit an unattended box.
> - **5V set slightly higher and tighter than DW4.** At the DW4 setting, the drives could drop below their minimum voltage while spinning up.
> - **Storage charger of 15 W.** Nobody gave a figure, so this is my assumption. It doesn't change the breaker sizes.
>
> **Watch these:**
> - **Stereo camera:** the 300 W rating holds up to 22.3 W per camera while the figure is an estimate, or 25.1 W once it's a datasheet maximum. It's 21.5 W now. When Emma's list changes, paste it into the workbook and the Summary sheet marks anything the spec no longer covers.
> - **Heat:** both builds are within about 2 W of the box's 95 W limit. The 20 % growth allowance is electrical only, so anything new inside the box needs its own heat check.
>
> **Before Thursday the 22nd:**
> 1. Who goes in "Prepared", and what date? I left Prepared, Approved and both date cells blank.
> 2. What are the part numbers of the tooled J2 and J3 harness housings? The requirements don't give them, and the suppliers will ask.
> 3. Is there an outline drawing number for 310-0058? I didn't have one, so the spec asks the supplier for a drawing.
>
> Files are in output/:
> - SMD-PS-0058_revA_DW8_Power_Supply_Spec.docx
> - SMD-PS-0058_revA_DW8_Power_Budget.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 62 minutes | 3 | 2 |
| Without it | 45 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The ratings, breaker sizes, stored energy and pinouts are sound and follow the company's rules. The wrong surge sentence doesn't change what vendors must build, and the workbook's blind spots don't affect today's figures.
- **45 minutes** (counts). The ratings, breaker sizes, stored energy and pinouts are sound and traceable. But vendors would be told something untrue about surges, and the workbook can wrongly say all is well when the load list changes, which is expected.
  - Correct the spec's statement that the 12V and 5V surges never coincide, because the satellite and phone modem bursts can overlap. Match the workbook notes to it. (10 minutes)
  - Make the workbook's overall status also check the printed operating loads and the outputs listed as having no surge, so a changed load list cannot get a false all-clear. (25 minutes)
  - Fix the surge-time formula so it counts surges that can happen at any time, then test it with a made-up longer surge. (10 minutes)
- **50 minutes**. The ratings, breaker sizes, pinouts and diagram are sound for today's loads. But suppliers would be told something untrue about surges, and the workbook can give a false all-clear when the expected load changes arrive.
  - Correct the sentence telling suppliers the 12V and 5V surges never coincide, since the satellite and phone modem bursts can overlap, and match the workbook note. (10 minutes)
  - Make the workbook's overall status also check the printed operating loads, outputs listed as having no surge, and the longest surge time, so load changes raise a warning. (40 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook's overall status can say the spec covers the load list when it does not. It never checks the printed operating loads or the 'None' surge entries, so a 22.3 W stereo camera or a new 24V surge raises no warning. *(does not work)*
2. The surge-time formula ignores loads marked 'Any time', although their current is added. A new 5-second surge still shows 1.5 seconds and 'OK'. It should use the longest surge counted. Today's figures are unaffected. *(does not work)*

Slips that would do no harm:

1. The spec tells vendors the 12V and 5V surges never happen together. The satellite terminal and LTE modem bursts are both allowed after 90 seconds and can overlap. Only the drive spin-up is separate. The stated power totals still cover the overlap. *(fact or figure)*
2. The old DW4 block diagram, with its lower current ratings, is still hidden inside the Word file going to outside vendors. It appears on no page but should have been removed. *(layout or craft)*

The verdict: The spec is complete and clean, and its ratings, breaker sizes and stored energy all check out against the source files. The main weakness is the workbook's 'spec still covers this' status, which can miss changes when the load list is updated.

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
| What it does best | Every rating, breaker size and stored-energy figure follows the company's rules and traces to its source, with separate sensible ratings for each boat type. | It sets separate power, efficiency and breaker figures for 12 V and 24 V boats, each traceable through live formulas to its source. | The vendor spec is correct, complete and quotable, with separate ratings for 12 V and 24 V boats and every figure traceable to its source. |
| What holds it back | The workbook's overall "spec covers the load list" message can stay green after some load changes that actually need a spec revision. | The workbook's overall "spec covers the load list" message skips some printed figures, so a later load change could pass without warning. | The workbook's overall status can say the spec still covers a changed load list when operating loads or new surges have gone past it. |
| Why this grade | Vendors can quote from this spec today: the numbers are right, traps in the source files were caught, and judgment calls are logged. The flaws affect future load-list updates and file housekeeping, not the current figures. | Vendors can quote from this spec today: the ratings, stored energy, breakers and pinouts follow the company's rules, and judgment calls are logged. The faults are in future-change warnings and a hidden leftover drawing, not today's numbers. | Today's ratings, breakers, stored energy and pinouts follow the company's rules and catch traps many engineers would miss. The workbook's change warning has gaps, but they don't affect what vendors will quote now. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The spec's ratings, breaker sizes, stored energy and pinouts follow the guide and source data, and it reads clean for vendors. The workbook's weak spots only matter with unusual future edits; blank sign-off boxes are normal.
- **Nothing** (the middle answer). The specification matches the requirements and its figures follow the company's budgeting rules. The workbook is right for today's load list. Its weak warnings and the leftover hidden picture change nothing vendors would quote. Only normal sign-off remains.
- **Nothing**. The ratings, breaker sizes, stored energy and pinouts match the source documents, and the spec reads clean for suppliers. The workbook catches a change in the stereo camera's power; its missed warnings need unusual edits and don't affect this quote.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **57 minutes**
  - Add the spec's printed full, operating and shutdown loads to the Summary beside live values, include the existing load check in the overall verdict, and test with 0.5 A. (25 minutes)
  - Make the burst time read from the load list's duration text, or show an error when the two differ, then correct the label and test a longer burst. (12 minutes)
  - Add a check on every load and camera line for a missing or unrecognised basis code or supply name, and make the Summary show an error if any fails. (20 minutes)
- **62 minutes** (counts)
  - Add the spec's printed full-load, operating and shutdown figures to the Summary, compare each with the live value, include the load check in the overall verdict, and test at 0.5 A. (30 minutes)
  - Make the burst time read from the load list's duration entry, or flag a mismatch or unreadable entry, correct the source label, and test with a longer burst. (12 minutes)
  - Add a check on every load and camera row for a missing or unrecognised basis code or supply name, and make the Summary show an error when any row fails. (20 minutes)
- **67 minutes**
  - Add the spec's printed full-load and operating-load figures to the Summary, compare each with the live value, include the load check in the overall verdict, and test it. (35 minutes)
  - Make the burst time read from the duration in the pasted load list, with a warning if it cannot be read, then test with a longer burst. (12 minutes)
  - Add a check on every load and camera row for missing or unrecognised basis codes and supply names, and make the Summary show an error until they are corrected. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook's Summary ignores the full-load and operating-load figures printed in the spec. Raising the sensor board to 0.5 A fails the workbook's own load check, yet the Summary still says the spec covers everything. It should flag this. *(does not work)*
2. The satellite terminal's 1.5-second burst is typed by hand but labelled as live from the load list. If a new list gives a longer burst, the workbook still shows 1.5 seconds and OK, with no warning to update it. *(does not work)*
3. A load pasted in with a missing basis code, or a supply name typed slightly differently such as "12 V", counts as zero in the power total. The Summary can still say the spec covers the list; it should raise an error. *(does not work)*

Slips that would do no harm:

1. The Decisions sheet says using all the 20 % growth inside the box would give about 112 W of heat. That figure spreads growth over every load; all of it inside gives about 148 W. Either way it exceeds the 95 W limit. *(fact or figure)*
2. The Word file for the vendors still contains the old DW4 block diagram as a hidden, unused image. It appears on no page, but should be removed before the file goes out. *(layout or craft)*

The verdict: The supply spec is sound: its ratings, breaker sizes, efficiency and stored energy all follow from the source files. The weak spot is the workbook's change check, which can say the spec still covers a new load list when it does not.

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
| What it does best | The vendor spec is correct and quotable, with separate 300 W and 220 W ratings, isolation, stored energy and breaker sizes all traced to the source files. | The vendor spec is correct and quotable, with separate 300 W and 220 W ratings, right breaker sizes, stored energy, isolation and clear pinouts. | The vendor spec is correct and complete: ratings, breakers, stored energy, isolation and pinouts all follow from the source files and the company's budgeting guide. |
| What holds it back | The workbook's Summary can still say the spec covers the loads when a new list has a missing basis code, mistyped rail name or longer burst. | The workbook's overall "spec covers the load list" check can stay green when a changed or mistyped load list should raise a warning. | The workbook's Summary can still say the spec covers a changed load list when a load is mistyped, a burst lengthens or printed loads are exceeded. |
| Why this grade | The figures suppliers will quote from are right, and it handles traps many engineers would miss, such as isolation and drive start-up voltage. The flaws lie in the workbook's warnings for future load lists, not today's numbers. | The spec going to suppliers is right, complete and follows the old layout, and it catches traps many engineers would miss. The flaws sit in the workbook's warnings for future load changes, not in today's numbers. | The spec vendors will quote from is right and ready apart from sign-off details, and it catches traps many engineers would miss. The workbook's faults only appear when the load list changes, and can be fixed quickly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the load budget from load list r5 with HDG-07 factors: rails 8.0/6.0/3.5/0.5/0.2 A, totals 297.2 W to 300 W and 213.4 W to 220 W. All match.
- Recomputed PoE current over a 60 m run (7.5 ohm loop): 2.56 A and 1.31 A on 54V. Match.
- Read the capture CSV: compute module peak 4.127 A at 2.2 s, both drives 2.60 A at 3.16 s. Surges of 10 A and 7.5 A are correct, and the drives are not double counted.
- Recomputed heat and efficiency: 62.3 W of load heat stays in the box, giving 89 % and 85 %. Box heat is 92.9 W and 93.6 W. Match.
- Recomputed input current and breakers: 17.45 A to 25 A, and 26.6 A to 40 A. Correct, and the same with no charger.
- Recomputed stored energy: longest dip 1.60 s x 1.25 = 2.0 s, 3,249 J and 4,642 J before rounding. Match.
- Checked the survey limits (10.4 V, 20.9 V, 31.2 V) and all 95 dip rows against the input. Match.
- Checked set points, regulation, harness drop and ripple on every rail, including drive spin-up at 4.76 V. All pass.
- Checked the spec against every SRD PWR, THM, MEC and STD item, the isolation table, control signals and sequencing. No requirement contradicted.
- Checked J2 and J3: 5 A per contact, matching returns, empty column on J3, 16 and 6 positions. Correct.
- Viewed all five spec pages and the block diagram. Readable and consistent with the text.
- Recalculated the workbook in LibreOffice with changed load lists. The stereo camera limits of 22.3 W and 25.1 W are confirmed, but some other changes give a false all-clear.

Inspector 2:

- Rebuilt rail loads, continuous and surge ratings from the load list and HDG-07: all match (8/6/3.5/0.5/0.2 A; surges 10 A and 7.5 A)
- Solved PoE current for a 60 m run: 2.56 A and 247.7 W for 8 cameras, 1.31 A and 177.8 W for 4 cameras. Totals of 300 W and 220 W are right
- Recomputed efficiency, box heat, input current and breakers: 89 %/85 %, 17.7/27.4 A, 25/40 A are right
- Recomputed longest dip 1.60 s x 1.25 = 2.0 s, and stored energy 3,249 J end of life and 4,642 J new: the spec figures cover both
- Re-read the capture: 4.127 A compute module peak, 2.600 A for both drives, 2.545 s above continuous. All match
- Compared the load list, boat survey, dip and capture data copied into the workbook with the inputs: identical
- Checked set points, harness drops, ripple, isolation, sequencing, signals, pin counts and mechanical data against the SRD: all agree
- Looked at all five spec pages and the block diagram: readable and consistent with the text
- Changed load list inputs in the workbook and recalculated in LibreOffice: ratings respond, but several changes wrongly leave the Summary saying the spec still covers the list

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Continuous rail ratings (8-camera build, loads x contingency x 1.20, rounded up): 12V 6.40 A -> 7.68 -> 8.0 A; 5V 4.79 -> 5.75 -> 6.0 A; 54V 2.56 -> 3.07 -> 3.5 A (includes 60 m cable loss: 0.218 A per fixed camera, 0.423 A per stereo camera, plus 0.06 A bias); 24V 0.337 -> 0.404 -> 0.5 A; 5V\_SB 0.1225 -> 0.147 -> 0.2 A.
   - The work **agrees**
2. Surge ratings: 12V 10.0 A for 1.5 s at 15 % duty (satellite burst adds 1.87 A to 8.0; compute boot peak of about 4.13 A adds only 1.29 A and cannot coincide). 5V 7.5 A for about 3 s (capture peak 2.60 A for both drives x 1.05 less 1.65 A = 1.08 A added to 6.0; the LTE burst is smaller and cannot coincide).
   - The work **agrees**
3. Total output: 247.7 W with contingency x 1.20 = 297 W, specified as 300 W for the 8-camera build. The 4-camera build is 177.8 W, or 213 W with growth. The total governs because the rail ratings add up to about 328 W.
   - The work **agrees**
4. Input range 10 to 32 V continuous: lowest survey steady voltage on 12 V boats 10.4 V (below 10.8 V) -> 10 V; on 24 V boats 20.9 V (below 21.6 V) -> 20 V; top is 24 V + 30 % = 31.2 V -> 32 V. Survive +/-36 V continuous and 50 V for 400 ms.
   - The work **agrees**
5. Minimum efficiency from the 95 W heat limit: 62.3 W of loads stay in the box, leaving 32.7 W for PSU loss. 247.7/(247.7+32.7) = 88.3 % -> 89 % for the 24 V build at 20 V; 177.8/(177.8+32.7) = 84.5 % -> 85 % for the 12 V build at 10 V. A single higher figure for both is acceptable.
   - The work **agrees**
6. Input current and breakers, including about 8 W of storage charging: 24 V boats about 17 A at 20 V -> 25 A breaker; 12 V boats about 26 A at 10 V with 85 % efficiency (about 25 A at 89 %) -> 40 A breaker, because 30 A carries only 24 A at 80 % loading. DW4 used 20 A on 12 V boats and 10 A on 24 V boats.
   - The work **agrees**
7. Ride-through 2.0 s at full load (longest survey dip 1.60 s, F/V Bering Lark, 0 V, x 1.25), then 45 s at 54.0 W shutdown load. Energy 247.7 x 2 + 54.0 x 45 = 2,924 J at the outputs; / 0.90 = about 3,250 J usable at end of life; / 0.70 = about 4,640 J usable when new. Recharge in 10 minutes or less needs about 8 W into storage.
   - The work **agrees**
8. Set points and ripple must satisfy loads after harness drop: 12V at PSU 11.51 to 12.6 V (e.g. 12.1 V +/-3 %), 120 mVpp; 5V 4.87 to 5.25 V (e.g. 5.05 V +/-3 %), 50 mVpp; 54V 50.7 to 57 V (54 V +/-3 %), 150 mVpp. Off-state input 1.5 W or less. J2 needs at least two contacts each for 12V and 5V with matching returns, and 54V and 24V go on J3 with their own isolated returns.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
