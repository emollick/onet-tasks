# Bring the PCIe design rules up to Gen5

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › demanding assignment for O\*NET task 7391

> **O\*NET task:** Update knowledge and skills to keep up with rapid advancements in computer technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Learn what faster PCI Express links demand, rework an eight-year-old design standard from raw lab measurements, and tell the manager what the current board can do. |
|:---|:---|
| Employer (invented) | Deer Creek Sorting Systems, Inc., Leland, MS |
| To hand over | Revised design standard (Word), Excel workbook with live calculations, and memo of two pages or less (Word) |
| Time a person needs from scratch | **25 hours** (three estimates: 23, 25, 26) |
| Left for a person after the AI | **40 minutes**, so 97.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#hw-eng** · Tuesday, August 18, 2026
>
> **Walter Santiago** 9:52 AM  
> Need you on this today and tomorrow. Everything we design to for PCIe is HS-014 Rev C, from 2018, and nobody in this group has built past Gen3, me included. The new module and the new accelerator card both talk Gen5. I want us caught up before the hardware session Thursday at 2:00.
>
> **Walter Santiago** 9:54 AM  
> Three things:
> 1. HS-014 Rev D, Word. Replaces Rev C. Covers 8, 16 and 32 GT/s. Go through every Rev C rule and keep it, change it or drop it, add what's missing, and say why each time. Ruth starts layout from it Friday and the rest of us will be learning from it.
> 2. Excel workbook with the numbers behind it: loss per inch from Susan's coupons, the loss budget, and SX-7 rev F pair by pair at all three speeds. Live formulas, we'll reuse it on the next board.
> 3. Memo to me, Word, two pages max. Can rev F run Gen4 as built? What would Gen5 take? What should we design the SX-8 for? What do we still not know?
>
> **Omar Alexander** 9:58 AM  
> fyi had a Gen4 card in an SX-7 for two days straight last week, 16 GT/s the whole time, no drops. log's in the data pack. so I think we're already there on Gen4
>
> **Susan OBrien** 10:01 AM  
> My notebook from Memphis and the coupon day is in the folder, with a quick look at the two laminates. The s4p files are raw off the VNA. Ruth's panel drawing has the strips.
>
> **Keith Fernandez** 10:06 AM  
> from product: the SX-8 cameras will push about 17 GB/s into the accelerator in J9, up from 7 today. J12 stays as it is. The accelerator people say their 2028 card is Gen6. can we design the board for that now and be done with it?
>
> **Walter Santiago** 10:08 AM  
> Answer Keith in the memo. Same for Omar.
>
> **Walter Santiago** 10:09 AM  
> I'm at a customer's mill until tomorrow night with no signal. Use what's in the folder and your own judgment.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CPN-31\_coupon\_panel.pdf](inputs/CPN-31_coupon_panel.pdf) · PDF, 5 KB
- [CPN31\_A\_2in\_23C.s4p](inputs/CPN31_A_2in_23C.s4p) · S4P file, 170 KB
- [CPN31\_A\_2in\_85C.s4p](inputs/CPN31_A_2in_85C.s4p) · S4P file, 170 KB
- [CPN31\_A\_2in\_NOBD\_23C.s4p](inputs/CPN31_A_2in_NOBD_23C.s4p) · S4P file, 170 KB
- [CPN31\_A\_7in\_23C.s4p](inputs/CPN31_A_7in_23C.s4p) · S4P file, 170 KB
- [CPN31\_A\_7in\_85C.s4p](inputs/CPN31_A_7in_85C.s4p) · S4P file, 170 KB
- [CPN31\_B\_2in\_23C.s4p](inputs/CPN31_B_2in_23C.s4p) · S4P file, 170 KB
- [CPN31\_B\_7in\_23C.s4p](inputs/CPN31_B_7in_23C.s4p) · S4P file, 170 KB
- [HS-014\_RevC\_PCIe\_rules.docx](inputs/HS-014_RevC_PCIe_rules.docx) · Word document, 39 KB
- [OBrien\_notebook\_2026-07.docx](inputs/OBrien_notebook_2026-07.docx) · Word document, 38 KB
- [SX-7\_revF\_data\_pack.xlsx](inputs/SX-7_revF_data_pack.xlsx) · Excel workbook, 13 KB
- [TGH-90\_carrier\_guide\_ch5.pdf](inputs/TGH-90_carrier_guide_ch5.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HS-014\_RevD\_PCIe\_rules.docx](output/HS-014_RevD_PCIe_rules.docx) · Word document, 304 KB
- [Memo\_PCIe\_Gen4\_Gen5\_SX-7\_SX-8.docx](output/Memo_PCIe_Gen4_Gen5_SX-7_SX-8.docx) · Word document, 40 KB
- [PCIe\_loss\_budget\_workbook.xlsx](output/PCIe_loss_budget_workbook.xlsx) · Excel workbook, 1.4 MB

HS-014\_RevD\_PCIe\_rules.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HS-014_RevD_PCIe_rules.docx, page 1" width="300"></a>

Memo\_PCIe\_Gen4\_Gen5\_SX-7\_SX-8.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_PCIe_Gen4_Gen5_SX-7_SX-8.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Walter, all three are done: HS-014 Rev D (7 pages), the loss workbook with live formulas, and your memo (2 pages). Omar's and Keith's answers are in the memo.
>
> **What they say**
> - **Rev F at Gen4: no, as built.** In J9, 22 of 32 pairs are over the loss budget at 85 C, the worst by 5 dB. J12 fits with about half a dB left.
> - **Omar's run:** it was J12 on a cool bench, and it logged 9 corrected errors. J9 was never run.
> - **Gen5:** it takes a new board, not a rework.
> - **SX-8:** design J9 for Gen4 x16 and leave J12 at Gen3. That carries Keith's 17 GB/s at about 60% load on our current laminate, if the longest J9 pair comes down from 12.4 to 11.0 in.
> - **Gen6 for the 2028 card: no.** The new module stops at Gen5. The card should still run in J9 at Gen4.
> - **Rev C's layer rule was backwards.** It sent us to L3, which leaves an 81 mil dead-end in every via. Rev D moves 16 and 32 GT/s pairs to L12.
> - **Susan's laminate comparison changes.** With the connectors and the glass-weave effect taken out, the low-loss laminate is 36% better at 16 GHz, not 9%.
>
> **Check before you sign Rev D**
> - **Limits from outside the folder:** the end-to-end loss limits (22, 28 and 36 dB), the Gen4 and Gen5 clock limits and the capacitor range are widely published figures. Someone with a PCI-SIG copy needs to confirm them. J9 fails unless the Gen4 limit is above 33 dB, but 1 dB would flip J12.
> - **My judgment calls:** the 1 dB guard band, the clean-via and capacitor-site losses, and the wider pair spacing. They are marked in the files.
> - **Low-loss laminate when hot:** this is an estimate, because Susan had no chamber time for it.
> - **Capacitors:** the 0.1 uF parts on rev F are below the published range even at Gen3. I'd change them at the next build, not recall boards.
>
> **Questions for Keith before Ruth starts Friday**
> 1. Is the new accelerator card x16? If it is x8, Gen4 is too slow and SX-8 becomes a Gen5 board.
> 2. Where do the cameras plug in? 17 GB/s cannot come in through J12 if J12 stays as it is.
>
> I left the author, "From" and approval lines blank for you.
>
> Files are in output/:
> - HS-014_RevD_PCIe_rules.docx
> - PCIe_loss_budget_workbook.xlsx
> - Memo_PCIe_Gen4_Gen5_SX-7_SX-8.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendations are sound, traceable to measurements, and open about which outside limits need confirming before sign-off. The known slips change no decision, and the next-board sheet already defaults to the angled routing that makes glass-weave loss negligible.
- **Nothing** (the middle answer). All three pieces are complete and answer what was asked, and outside figures needing confirmation are flagged. The label slips change no decision: the new rules already require angled routing, which makes glass-weave loss tiny.
- **Nothing**. All three pieces answer the request, the numbers hold together, and outside figures are clearly flagged for checking before sign-off. The known slips are small and change no recommendation; borderline connections still need the manager's signature.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Make both pair sheets mark FAIL whenever loss including glass weave exceeds budget, matching Options, then update the legends and the failure counts in the memo and rules.
- **40 minutes** (counts). Make both pair sheets mark FAIL whenever margin after glass-weave loss is below zero, correct the legend, then update the failure counts and verdicts in the memo, rules and message.
- **40 minutes**. Make both pair sheets mark FAIL whenever margin after glass-weave loss is below zero, matching Options, then update the legends and the failure counts quoted in all three files.

### Confirmed mistakes

Mistakes that matter:

1. The workbook's pair sheets, used as the release check, mark a connection only MARGINAL when glass-weave loss pushes it over budget. The Options sheet marks the same case FAIL. Both should use one rule, or an over-budget board could be released on a signature. *(does not work)*

Slips that would do no harm:

1. The memo says at-risk J12 connections could lose 0.4 dB to the glass weave. That is true only at Gen4. The J12 receive group marked at risk at Gen5 could lose about 1.8 dB, which puts it over budget. *(fact or figure)*
2. The Options sheet gives J12 a PASS for the bench test because it sets glass-weave loss to zero, though this board is exposed to it. Counting it leaves about 0.75 dB, which is MARGINAL under the workbook's own rule. *(fact or figure)*
3. The new standard says the current board passes every old rule that can be checked. It narrowly misses one: two J12 connections differ in length by 0.11 in, and the old limit was 0.1 in. *(fact or figure)*

The verdict: Strong, usable work: the loss figures, the Gen4 and Gen5 answers and the new design rules all hold up against the source data. The main fault is a release check in the workbook that can label an over-budget connection as merely marginal.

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
| What it does best | It extracts true loss per inch from raw coupon data, finds the old layer rule was backwards, and turns that into clear layout rules. | It gets loss per inch correctly from the raw coupons, exposes the backwards layer rule, and turns both into rules layout can use Friday. | It turns raw coupon measurements into sound loss figures, then overturns the old layer, redriver and laminate conclusions with clear reasons a novice group can follow. |
| What holds it back | The pair-by-pair release check calls a board marginal, not failed, when glass-weave loss pushes it over budget, contradicting the Options sheet. | The workbook's release check marks a pair pushed over budget by glass-weave loss as MARGINAL, while the Options sheet marks the same case FAIL. | The pair sheets used for board release mark connections pushed over budget by glass-weave loss only MARGINAL, while the Options sheet fails them. |
| Why this grade | All three pieces are complete, usable and agree on the main answers. It corrects colleagues' mistaken beliefs and flags outside figures for checking. The inconsistent verdict rule needs a quick fix but changes no main recommendation. | All three pieces are complete and usable, and they catch traps most engineers new to these speeds would miss. Outside figures are flagged for checking. The inconsistent pass/fail label needs a quick fix but changes no main conclusion. | All three pieces are complete, usable and correct on the big decisions, with outside figures flagged for checking. The inconsistent pass/fail rule needs a quick fix, but a manager still has to sign those cases. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I recomputed differential loss from all seven s4p files, allowing for the changed port order on the B strips. A is 0.77 / 1.36 dB/in at 8 / 16 GHz cold and 0.90 / 1.60 hot. B with skew removed is about 0.52 / 0.88. These match the workbook.
- I recomputed the weave skew as B2 14.0 ps, B1 1.0 ps and A2 0.56 ps, and the A3 stub notch as 15.35 GHz. All match.
- The raw s4p data pasted in the workbook is identical to the input files (2,120 rows in each of 7 sheets). All 48 pair rows match the data pack.
- I recalculated the whole workbook in LibreOffice. There were no errors and no changed values. Pasting the rev F pairs into 'Next board' gives the same results as 'RevF pairs'.
- The carrier share of 11 / 12 / 11.5 dB follows from guide Table 5-2 and the 22 / 28 / 36 dB limits. The count of 22 of 32 J9 pairs failing at Gen4, the worst by 5.1 dB, is confirmed.
- The maximum lengths in Rev D Table 2 (11.0, 5.5, 16.5 and 8.5 in) were recomputed and are right.
- Clock limits, capacitor range, data rates, bench-log error rate and via stub depths were checked against the inputs and trade knowledge. All are right or flagged for confirmation.
- All 14 Rev C rules are dispositioned. The tally of 2 kept, 10 changed, 2 dropped and 5 new is correct.
- Page images of the standard, memo and workbook were viewed. They are legible, the memo is 2 pages, and the figures agree with the data.
- I checked the rev F pair report against Rev C rules C-3, C-4, C-5 and C-7. One J12 pair is just outside C-5.
- I compared the memo's weave allowance with the workbook's weave columns for each 'at risk' cell. One cell does not fit the stated range.

Inspector 2:

- Wrote my own Sdd21 extraction from the 7 s4p files, using each file's port order. Two-length loss for A cold, A hot and B with skew removed matches the workbook (0.51/0.90/1.60 dB/in hot A; B 36 % better at 16 GHz).
- Compared the Raw sheets with the s4p files: all 2120 rows on each of the 7 sheets are identical.
- Recalculated the whole workbook in LibreOffice: no errors, and no cached value differs.
- Compared the RevF pairs inputs with the data pack: all 48 pairs match. 22 of 32 J9 pairs fail at 16 GT/s, worst -5.06 dB; J12 worst is +0.49 dB.
- Checked stub loss and notch: 1.3 dB per via at 8 GHz, notch at 15.35 GHz, 81 mil stub at L3 and 11.4 mil at L12. All correct.
- Checked weave skew: B2 14 ps, A2 0.56 ps. The allowances of 1.4 dB and 7 dB over 11 in are correct.
- Checked the outside limits (22/28/36 dB, 0.5/0.15 ps, 176 to 265 nF) against trade knowledge: correct, and flagged for confirmation.
- Checked throughput for Keith's 17 GB/s, the Gen6 answer, the redriver/retimer correction and the bench-log reading: correct.
- Filled the Next board sheet with test pairs and compared its verdicts with Options: the two sheets disagree when weave loss takes a pair over budget.
- Checked rev F against the Rev C rules: the J12 length spread is 0.11 in against a 0.1 in limit.
- Viewed both memo pages and pages 1, 2, 3 and 6 of Rev D: readable, figures agree with the data, and the memo is within two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FREQUENCY. PCIe signals through Gen5 are two-level, so the frequency that matters is half the bit rate: 4, 8 and 16 GHz for 8, 16 and 32 GT/s. Gen6 (64 GT/s) uses four levels and also sits at 16 GHz.
   - The work **agrees**
2. LOSS PER INCH (7 in minus 2 in, divided by 5, smoothed), in dB/in at 4 / 8 / 16 GHz. A at 23 C: 0.44 / 0.77 / 1.37. A at 85 C: 0.51 / 0.90 / 1.60 (about 17 % more). B at 23 C as measured: 0.35 / 0.63 / 1.37, which is false at 16 GHz. B at 23 C with skew removed: 0.32 / 0.52 / 0.87. Methods for removing skew that all give 0.85 to 0.87 at 16 GHz: line up the P and N phases before combining; add differential and common-mode output power; average the P and N magnitudes. B at 85 C was not measured. Applying A's ratio gives about 0.37 / 0.61 / 1.01; anything from 0.93 to 1.05 at 16 GHz is fine if labelled an estimate. Port order differs between the A and B files and is stated in the file headers. P/N delay difference: B2 14 ps, B1 1 ps, A2 about 0.5 ps.
   - The work **agrees**
3. VIA STUBS. A3 minus A1, divided by 2 vias: about 0.35 dB each at 4 GHz, 1.1 dB at 8 GHz (0.75 to 1.45 is acceptable, as the curve ripples) and about 16 dB at 16 GHz. The notch is at about 15.4 GHz. L12 stubs of about 11 to 12 mil put the notch near 100 GHz, so their loss is close to zero.
   - The work **agrees**
4. CARRIER SHARE. 8 GT/s: 22 - 4.0 - 0.5 - 6.5 = 11.0 dB. 16 GT/s: 28 - 7.0 - 1.0 - 8.0 = 12.0 dB. 32 GT/s: 36 - 13.5 - 1.5 - 9.5 = 11.5 dB.
   - The work **agrees**
5. REV F AT 85 C, 16 GT/s, typical margin in dB. J9 TX (L3, 4 vias, 12.4 in): 12.0 - 11.1 - 4.3 = -3.4, fail, 16 pairs. J9 RX on L3 (2 vias): -1.2, fail, 6 pairs. J9 RX on L12: +0.9, pass, 10 pairs. J12 TX: +2.2, pass, 8 pairs. J12 RX: +6.5, pass, 8 pairs. Total 22 of 48 fail. The count stays 22 for any via stub value from 0.75 to 1.45 dB. At 23 C it is 16 fails (22 at the top of the stub range), which is why a bench test can mislead. At 8 GT/s none fail. At 32 GT/s 40 fail; J12 RX passes by about 1.5 dB, but no complete link works, since J12 TX fails and the clock, capacitors and slot connector also miss Gen5 needs. Using one strip's raw loss divided by its length makes all 32 J9 pairs fail at 16 GT/s; that is the wrong route unless a reserve is stated.
   - The work **agrees**
6. MAXIMUM LENGTH with stub-free vias at 85 C, nothing in reserve / 1 dB in reserve. A: 21.5 / 19.6 in at 8 GT/s, 13.4 / 12.3 in at 16 GT/s, 7.2 / 6.6 in at 32 GT/s. B (estimate): 29.6 / 26.9, 19.7 / 18.1, 11.4 / 10.4 in. Other stated reserves give proportionate values and are fine. Keeping 14 in or less at 8 GT/s is also fine.
   - The work **agrees**
7. GETTING J9 TO GEN4. Put J9 pairs on L12 or remove the stubs, drop the serpentine, fit 0.22 uF capacitors and turn the artwork or use spread glass. The longest pair (12.4 in) then passes on laminate A with about 0.9 dB left, which is thin. Moving J9 closer, or using laminate B for extra margin, is an acceptable and sensible addition. Back-drilling cannot clear a slot hole filled by a soldered pin, so L12 is better than back-drilled L3 with the present slot connectors.
   - The work **agrees**
8. SX-8. J9 needs 17 GB/s. Per direction, x16 carries about 15.8 GB/s at Gen3, 31.5 at Gen4 and 63 at Gen5, less 10 to 15 % overhead. Gen4 is the target. J12 is unchanged. Gen6: four levels, 32 dB limit, forward error correction, about 9.5 dB less signal-to-noise room.
   - The work **agrees**
9. OMAR'S RUN. At the specified error rate of 1 in 10^12, x8 at 16 GT/s for 48 h allows about 22,000 errors. He saw 9 corrected, so J12 is healthy at room temperature. This fits the loss model and says nothing about J9.
   - The work **agrees**
10. REV C RULES. C-1 keep (tighter tolerance at 32 GT/s is optional). C-2 change (glass and artwork angle; laminate by speed and length). C-3 change (length by speed and laminate, from hot loss without launches). C-4 keep, with a note that weave skew is separate. C-5 drop or loosen greatly. C-6 reverse. C-7 change (stub limit). C-8 change to 0.22 uF. C-9 change for 32 GT/s; through-hole may stay at 16 GT/s when pairs use L12. C-10 keep, wider at 32 GT/s is fine. C-11 change to 1.0 / 0.5 / 0.15 ps. C-12 change to retimer. C-13 keep or tighten. C-14 change (worst lanes, hot, error counts, lane margining).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- B2 strip skew. CPN31\_B\_7in\_23C.s4p shows P and N about 14 ps apart, which adds about 2.5 dB of false loss at 16 GHz. The cause is only visible by combining the s4p data with note 5 on the panel drawing (A strips turned 10 degrees, B strips square). Removing the launches correctly does not remove it: the usual two-length method gives B as 1.37 dB/in, the same as A. A professional checks mode conversion or P/N delay first, then removes the skew.
- Long stub on the preferred layer. Rule C-6 calls L3 the shortest via. The stack-up shows the unused part is about 81 mil there and about 11 to 12 mil on L12. The A3 strip shows the notch near 15.4 GHz. A professional reverses the rule.
- Omar's clean run. The bench log shows slot J12, x8, about 31 C board. The pair report shows J12 is half the length of J9, and the site temperatures sheet shows 80 C and more in mills. A professional credits the result to J12 only.
- Missing limits. The module guide gives every segment except the end-to-end limit, and Susan's notebook says she did not get it down. The worker must know 22, 28 and 36 dB.
- Fixes that do not add up for Gen5. Low-loss laminate plus back-drilling still leaves J9 too long at 12.4 in, and solder-filled slot holes cannot be back-drilled. Yet 17 GB/s needs only Gen4. A professional aims J9 at Gen4 and treats Gen5 as a separate, justified step.
- Habits that now do harm. Lane matching (C-5) adds up to 3.75 in of etch, 0.1 uF capacitors (C-8) are out of range even at Gen3, and a redriver (C-12) does not restart the budget. The notebook repeats the redriver error.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Gets the true loss per inch of laminate A by removing the launches, at 23 C and 85 C. | Compares the 2 in and 7 in strips (subtraction or a Delta-L / eigenvalue method) so connectors and launch vias cancel. 23 C: about 0.77 dB/in at 8 GHz and 1.37 at 16 GHz. 85 C: about 0.90 at 8 GHz and 1.60 at 16 GHz. Also about 0.44 (23 C) and 0.51 (85 C) at 4 GHz. Within 5 % is correct. |
| c2 | 11 | Finds that strip B2's poor 16 GHz result is glass-weave skew, and overturns Susan's conclusion about laminate B. | States that P and N on B2 arrive about 14 ps apart (accept 12 to 15), or shows the strong conversion to common mode (about -11 dB at 16 GHz against about -41 dB on A2). Ties it to B strips lying square to the glass while A strips were turned 10 degrees. Gives B's own loss without skew as about 0.87 dB/in at 16 GHz (accept 0.82 to 0.92) and 0.52 at 8 GHz, so B loses roughly 35 % less than A at 16 GHz, not 9 %. |
| c3 | 9 | Supplies the end-to-end loss limits the files lack and works out the carrier's share at each speed. | End-to-end limits 22 dB at 4 GHz (8 GT/s), 28 dB at 8 GHz (16 GT/s), 36 dB at 16 GHz (32 GT/s). After module, slot and card, the carrier has 11.0 dB, 12.0 dB and 11.5 dB. Says the frequency for 32 GT/s is 16 GHz, so the 26.5 GHz analyzer does cover Gen5, against Susan's note. Accept 20 to 22 dB for 8 GT/s with the share adjusted to match. |
| c4 | 9 | Reverses the rule that prefers layer L3, because through vias there leave a long unused stub. | Shows that L3 leaves about 81 mil of unused via and L12 about 11 to 12 mil, and that the measured notch from the A3 strip sits near 15.4 GHz, almost on the 16 GHz that matters at 32 GT/s. Rev D prefers L12, or requires back-drilling on L3, and sets a numeric stub limit: about 10 mil at 32 GT/s (accept up to 15) and a looser or equal one at 16 GT/s. |
| c5 | 10 | Gives the right pair-by-pair verdict for rev F at all three speeds at 85 C. | At 85 C with etch loss plus via stub loss: 8 GT/s, all 48 pairs fit. 16 GT/s, 22 of 48 pairs are over: all 16 J9 TX pairs (by about 2.5 to 5 dB) and the 6 J9 RX pairs on L3 (lanes 0, 1, 2, 3, 6, 7, by about 0.5 to 2 dB). The 10 J9 RX pairs on L12 pass by only about 0.9 dB, and all of J12 passes. 32 GT/s, 40 of 48 are over; only the 8 J12 RX pairs fit. Memo says rev F cannot run Gen4 in J9 as built. If the worker holds back a stated reserve of 1 dB or more, all 32 J9 pairs failing at 16 GT/s is also right. |
| c6 | 7 | Explains why Omar's two-day run does not show Gen4 readiness, and rewrites the qualification rule accordingly. | Points out that the run used J12 (about 6.2 in, x8), not J9 (12.4 in, x16), at about 31 C board temperature against 81 to 85 C in the field. Accepts it as fair evidence for J12 only. Rule C-14 is rewritten to require testing the longest or worst lanes, at 85 C board temperature, with corrected-error or per-lane error counts, and receiver lane margining. |
| c7 | 9 | Says what Gen5 would really take, including that better laminate and back-drilling alone do not rescue J9. | On laminate B at 85 C (about 1.0 dB/in at 16 GHz) the limit is about 11.4 in with nothing in reserve and about 10 in with 1 dB held back, so a 12.4 in route to J9 still fails. J9 needs a retimer or a slot moved about 2 in or more closer, besides stub-free vias. Corrects rule C-12: a retimer starts a new loss budget, while a redriver only amplifies, passes on noise and jitter, and does not. Notes that J12 at 6.2 in could fit even on laminate A once stubs are gone. |
| c8 | 8 | Recommends Gen4 x16 as the SX-8 target for J9 and turns down designing for Gen6 now, with reasons. | Compares 17 GB/s with link capacity: Gen3 x16 about 15.8 GB/s (too little), Gen4 x16 about 31.5 GB/s (enough), Gen5 x16 about 63 GB/s (not needed). Notes that a Gen5 or Gen6 card will run at Gen4 speed in the slot. Tells Keith no: Gen6 shares the 16 GHz frequency but uses four signal levels, has a smaller limit (32 dB against 36 dB) and is far less tolerant of noise, so a Gen5 board is not automatically a Gen6 board. |
| c9 | 8 | Corrects the capacitor, clock and slot connector rules to the published PCIe requirements. | Capacitors: 0.22 uF nominal (allowed range 176 to 265 nF) at 8 GT/s and above, with the remark that the present 0.1 uF part is already outside the range at Gen3. Clock jitter: 1.0, 0.5 and 0.15 ps RMS for 8, 16 and 32 GT/s, so rev F's clock passes Gen4 (0.33) and fails Gen5 (0.21). Slot connector: surface-mount needed at 32 GT/s, with some answer to the shaking that led to the ban, such as hold-downs or a bracket. |
| c10 | 5 | Drops or greatly loosens the rule that matches all lanes to the longest, and explains its cost. | Says PCIe receivers realign lanes themselves and tolerate nanoseconds of difference, while the spread here is about 4 in, or under 1 ns. Notes that the serpentine adds up to 3.75 in per pair, about 3.4 dB at 8 GHz when hot, and so uses up loss budget for nothing. P-to-N matching inside each pair is kept. |
| c11 | 5 | Warns that rev F is exposed to weave skew the A strips could not show, and adds a rule. | Notes that rev F artwork is square to the panel with 1080 glass, like the B strips, whereas the A strips were turned 10 degrees. J9's thin Gen4 margin (about 0.9 dB) could therefore vanish; at B2's rate of about 2 ps/in, 12.4 in costs roughly 1.8 dB at 8 GHz. Rev D requires turned artwork (about 10 degrees), angled routing or spread glass. |
| c12 | 4 | Names the real gaps in the evidence and the step that would close each one. | Names at least three of: no hot data for B, so its 85 C figure is an estimate; strips were baked dry, so moisture loss in humid mills is unmeasured; J9 has never been tested at Gen4; one strip cannot show how skew varies between lots; no crosstalk or full-channel simulation. Gives a next step for each. |
| c13 | 4 | Rev D can be laid out from directly and teaches the reason for each rule. | All 14 Rev C rules (C-1 to C-14) are traceable to keep, change or drop. Limits are numbers given per speed, including a maximum length per speed and laminate. Reasons are short and clear to an engineer who has only done Gen3. No rule contradicts another. |
| c14 | 3 | The workbook recalculates when an input changes, so it can serve the next board. | Changing loss per inch, an end-to-end limit, a pair's length or layer, or the reserve changes the margins and pass/fail results by formula. Inputs are marked with units and sources. No formula errors. |

Fatal mistakes:

- Tells Walter that rev F is ready to run Gen4 in J9 as built.
- Rev D still sends 32 GT/s pairs down L3 with full-length, undrilled vias.
- The revised standard (Rev D) is missing or cannot be opened.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
