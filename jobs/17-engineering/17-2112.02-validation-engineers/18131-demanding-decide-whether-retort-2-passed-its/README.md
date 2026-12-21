# Decide whether Retort 2 passed its validation

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Validation Engineers](../README.md) › demanding assignment for O\*NET task 18131

> **O\*NET task:** Analyze validation test data to determine whether systems or processes have met validation criteria or to identify root causes of production problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work raw temperature, batch and lab data to say whether a new pressure cooker for chowder pouches passed validation, which held batches were cooked enough, and why pouches swell. |
|:---|:---|
| Employer (invented) | Stroudwater Kettle Company, Portland, ME |
| To hand over | Excel workbook with calculations and batch list, and a Word memo of up to two pages |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **16 minutes**, so 98.9% of a person's time is saved (three judges: 13 minutes, 16 minutes, 16 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#retort-2-validation** | Monday, November 16, 2026
>
> **Laura Clark** 8:41 AM  
> Morning. Need you on Retort 2 today, I'm in and out of meetings so here it is in bits
>
> **Laura Clark** 8:42 AM  
> Lauren's TD and HP runs are finished, thermocouple check is back and the lab report on the swollen pouches came in Friday. All in the folder with the protocol, the scheduled process, batch records, incubation counts, seal QC and the cooling water log
>
> **Laura Clark** 8:44 AM  
> Three things
> 1. VP-26-031. Every acceptance criterion, did Retort 2 meet it or not, with the number behind it
> 2. Every Retort 2 batch on HOLD-26-041: what F0 did the slowest pouch get in that cook, and is it 6.0 or not
> 3. What is making the pouches swell
>
> **Richard Perry** 8:47 AM  
> It's the new retort not cooking them. We never had this before September. And I have 45 batches sitting in the warehouse with the holidays coming
>
> **Christopher Matthews** 8:49 AM  
> We also changed film lots the last week of September, just saying. Sealer QC has passed every shift
>
> **Laura Clark** 8:52 AM  
> This is why I want it from the data and not from this channel. Lauren put a summary tab in the HP workbook but I need our own numbers off the raw files
>
> **Laura Clark** 8:53 AM  
> Only Retort 2 product is on hold btw. Retort 1 has been shipping as normal all along
>
> **Laura Clark** 8:58 AM  
> What I need back: one Excel workbook with the calculations and the batch list, and a Word memo, two pages max, with the answers to the three. Memo is to me, Richard and Monique Hawkins will read it too and neither of them will open the workbook. If something is not certain say so and say how sure you are
>
> **Laura Clark** 8:59 AM  
> No corrective action plan, that's a separate job once we know what we're dealing with. If there's anything in there I'd need to act on before that, put it in the memo
>
> **Laura Clark** 9:00 AM  
> Next meeting, will be slow to answer. Go with what's in the folder

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Back\_Cove\_Analytical\_BCA-26-11873.pdf](inputs/Back_Cove_Analytical_BCA-26-11873.pdf) · PDF, 47 KB
- [Cooling\_water\_log\_UT-07.xlsx](inputs/Cooling_water_log_UT-07.xlsx) · Excel workbook, 10 KB
- [Field\_notes\_R2\_TD-HP.docx](inputs/Field_notes_R2_TD-HP.docx) · Word document, 37 KB
- [Incubation\_inspection\_35C\_14d.csv](inputs/Incubation_inspection_35C_14d.csv) · CSV table, 23 KB
- [Pouch\_seal\_burst\_QC\_Sep-Oct.csv](inputs/Pouch_seal_burst_QC_Sep-Oct.csv) · CSV table, 27 KB
- [R2\_heat\_penetration\_HP1-HP3.xlsx](inputs/R2_heat_penetration_HP1-HP3.xlsx) · Excel workbook, 37 KB
- [R2\_temp\_distribution\_TD1-TD3.xlsx](inputs/R2_temp_distribution_TD1-TD3.xlsx) · Excel workbook, 67 KB
- [Retort\_batch\_records\_RT-12.xlsx](inputs/Retort_batch_records_RT-12.xlsx) · Excel workbook, 15 KB
- [SP-HC284\_r4\_scheduled\_process.pdf](inputs/SP-HC284_r4_scheduled_process.pdf) · PDF, 44 KB
- [TC\_comparison\_check\_Oct-Nov\_2026.xlsx](inputs/TC_comparison_check_Oct-Nov_2026.xlsx) · Excel workbook, 7 KB
- [VP-26-031\_Retort2\_TD-HP\_protocol.pdf](inputs/VP-26-031_Retort2_TD-HP_protocol.pdf) · PDF, 47 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Retort2\_calculations.xlsx](output/Retort2_calculations.xlsx) · Excel workbook, 514 KB
- [Retort2\_memo.docx](output/Retort2_memo.docx) · Word document, 42 KB

Retort2\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Retort2_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Retort2_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Laura, the memo (two pages) and the workbook are done. Retort 2 does not pass, eight held batches are under 6.0, and the swells come from leaking seals. Retort 1 also needs your attention today.
>
> **Your three questions**
> 1. **VP-26-031:** Retort 2 meets four of the seven criteria and misses three.
>    - **A1:** the slowest location, basket 4 bottom centre, took 2.25 to 2.75 min to reach 121.1 °C. The limit is 1.0.
>    - **B2:** the scheduled process gives the slowest pouch F0 3.9 at its limits, not 6.0.
>    - **B3:** the test pouches were in the wrong basket.
> 2. **Held batches:** 8 of 45 are under 6.0: 26264-2A, 26268-2B, 26278-2A, 26281-2A, 26292-2A, 26293-2B, 26300-2B and 26302-2A. The other 37 got 7.1 or more.
> 3. **Swells:** 97 of 98 are leakers. Lane 3 seals have been weak since its jaw insert was replaced on September 29, and the Retort 2 cooling water gets in when its free chlorine runs out. It is not the film. The one exception, in 26292-2A, was undercooked.
>
> **Before any corrective action work**
> - **Three Retort 1 batches also come out under 6.0:** 26278-1A, 26294-1B and 26299-1A. I'm fairly sure, not certain, because I found no heating test in Retort 1 since 2022. I assumed they shipped, since you said Retort 1 has been shipping as normal.
> - **Sample 04, from 26292-2A, needs a botulinum toxin test.** The lab did not run one. Botulinum is unlikely but not ruled out.
> - **F0 alone should not release the hold.** Of the 37 batches at 6.0 or more, 28 were packed with the weak lane 3 seals. Only nine show neither problem, and the memo lists them.
> - **Retort 1 has used the same lane 3 sealer** since September 29.
>
> **Where this differs from Lauren's PASS:** her lowest F0 of 11.8 counts cooling, uses uncorrected thermocouples and leaves out the slowest pouch, which had nothing wrong with it. You may want to speak to her before the memo goes round.
>
> The FDA reporting references and the 3-minute botulinum figure come from general knowledge, not the folder, so have Janet Spencer confirm them. The "From" line on the memo is blank for you to fill in.
>
> Files are in /work/output:
> - Retort2_memo.docx
> - Retort2_calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **13 minutes**. All three questions are answered soundly, with numbers that hold up and real dangers flagged. A few missing sentences could mislead managers, who will not open the workbook, about which stock is safe to ship.
  - Say in the memo that 16 batches of the other product, CC-284, cooked in Retort 1 were never checked, so nobody assumes all shipped product was assessed. (5 minutes)
  - State that two lab-confirmed leaking pouches came from lanes 2 and 4, so nobody releases held stock simply by removing lane 3 pouches. (5 minutes)
  - Note beside the list of nine trouble-free batches that one, 26268-2A, gave a spoiled flat pouch in the lab's hot-storage test. (3 minutes)
- **16 minutes** (counts). All three questions are answered correctly, with sound numbers and honest warnings. But two of its readers see only the memo, and it leaves out two facts that could lead them to release or overlook unsafe product.
  - State in the memo that two lab-confirmed leaking pouches came from lanes 2 and 4 with weak seals, so nobody releases held pouches from those lanes as safe. (10 minutes)
  - Add beside the three undercooked Retort 1 batches that 16 batches of the other product, CC-284, were not assessed, because the folder has no heating data for it. (6 minutes)
- **16 minutes**. All three questions are answered with sound numbers and the urgent risks are raised. But two readers will see only the memo, and it leaves out two facts that affect which food is released or traced.
  - Say in the memo that two lab-confirmed leaking pouches came from lanes 2 and 4, so removing lane 3 pouches alone would not make a held batch safe to release. (10 minutes)
  - State beside the three Retort 1 failures that 16 batches of the other product, CC-284, were not assessed because no heating data was supplied. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo blames the leaks on weak lane 3 seals and names one exception. Two lab-confirmed leakers came from lanes 2 and 4, with weak seals of their own. It should say so, because those lanes are not fully cleared. *(missing)*
2. The memo reports three shipped Retort 1 batches below the required cook but does not say that 16 batches of the other product, CC-284, were never assessed. Readers would assume all of Retort 1 was checked. *(missing)*

Slips that would do no harm:

1. The memo is 'very sure' the swells are leaks but omits that two of the 13 tested pouches it counts as leakers passed the lab's dye leak test. The mixed germs still support leakage, but this should have been disclosed. *(missing)*
2. Batch 26268-2A is listed among nine showing neither problem, yet one of the lab's two flat-sour spoiled pouches came from it. The memo mentions that sample only by number, so readers cannot make the link. *(missing)*
3. The memo says 14 swells were tested and 85 were not, which does not add up to its 98. One tested swell came from Retort 1, making 99 in total, and this is not explained. *(wording)*
4. The summary states as fact that something survived undercooking in batch 26292-2A. This rests on a single pouch with an unidentified organism, so it should be called the likely explanation, not a proven one. *(reasoning or advice)*

The verdict: The work gets all three answers right: Retort 2 fails, eight batches are undercooked, and leaking seals cause the swelling. It also flags urgent Retort 1 risks. The memo leaves out leaks from two other lanes and 16 unchecked Retort 1 batches.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It recalculates every held batch from raw data, separates undercooking from leaking seals, and flags under-cooked Retort 1 product that has probably already shipped. | It recalculates every result from raw data, overturns the mistaken PASS, and flags three shipped Retort 1 batches that nobody had asked about. | It recalculates everything from raw data, overturns the technician's PASS, and separates eight undercooked batches from a seal-and-cooling-water leak problem. |
| What holds it back | It does not say that two confirmed leakers came from lanes 2 and 4, or that 16 batches of CC-284 were never assessed. | It does not tell readers that 16 Retort 1 batches were never assessed, or that two leakers came from lanes 2 and 4. | It pins the leaks on lane 3 without saying two lab-confirmed leakers came from lanes 2 and 4, and omits that CC-284 was never assessed. |
| Why this grade | All three questions are answered with sound numbers, and it catches errors in the technician's PASS that many would miss. It raises urgent safety issues within two pages. The omissions need a short follow-up but change no main conclusion. | All three questions get clear, numbered answers that hold up, plus urgent safety warnings most engineers would miss. The undisclosed gaps on Retort 1 and lanes 2 and 4 matter but do not change the main decisions. | All three questions are answered correctly with numbers, in two pages. It also catches shipped Retort 1 batches and a needed toxin test, which many professionals would miss. The undisclosed gaps are real but do not change the decisions. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo gives leaving out HP-2 P07 and using uncorrected thermocouples as reasons the summary tab's lowest F0 is 11.8. Neither explains that figure. The 11.8 is HP-1 P09, and it falls to 8.9 because cooling is removed. Including P07 would not have changed the tab's lowest value.
  - Dropped: The memo lists true flaws in the tab's basis: cooling counted, uncorrected readings, P07 dropped. It never claims adding P07 would lower the 11.8.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Thermocouple corrections and TD runs recomputed from raw files: D11 rejected, D19 late at 2.75/2.5/2.25 min, spread 0.84/0.80/0.75 °C, come-up 10.5/10.25/10.75 min. All match the memo.
- HP runs refitted independently for all 36 pouches: P07 slowest, lowest measured F0 8.9, F0 at scheduled process limits 3.9, fastest pouch 5.99, 2022 pouch 6.15. All match.
- F0 recalculated for all 45 Retort 2 batches by time integration using TID temperature: same 8 failures, values within about 0.03 min. All 45 memo table entries agree with the workbook.
- Retort 1 batches recalculated: 26278-1A 4.3, 26294-1B 5.5, 26299-1A 4.2, 5,736 pouches, 6.6 to 7.9 at the 2022 heating rate. Match.
- D19 penalty simulated from the TD data: 3 to 4 % less F0, which supports the workbook's 4 %.
- Incubation counts by lane, jaw date and chlorine recomputed: 0/1,200, 0/1,000, 1/3,200, 94/3,600, total 98, with 95 in lane 3. Match, but two other leakers are in lanes 2 and 4.
- Seal QC recomputed: lane 3 falls from 27 to 17.8 psi on Sept 29, 73 of 115 under 20 psi, and the form averages four lanes. Match.
- Lab report checked sample by sample against the memo: 11 of the 13 swells called leakers are dye positive, 2 are dye negative.
- Workbook checked: no error values, raw TD and HP data copied without differences, formulas trace to the inputs. Memo is two pages and readable.

Inspector 2:

- Rebuilt thermocouple corrections from the comparison check: D11 is the only rejected channel (moved 0.86 °C); D08 +0.46, D19 -0.76, P07 -0.31. All match.
- Recalculated TD-1 to TD-3 from raw scans: D19 reaches 121.1 °C at 2.75/2.50/2.25 min, spread 0.84/0.80/0.75 °C, come-up 10.5/10.25/10.75 min. A1 fail, A2 and A3 pass are right.
- Recalculated all HP pouches from raw scans, heating only: lowest 8.86 (HP-1 P09), HP-2 P07 at 10.01. The formula fits within about 0.2 %. B1, B3 and B4 verdicts are right.
- Recalculated B2 with my own fit: HP-2 P07 gives 3.89 at the process limits, the fastest pouch 5.98, the 2022 pouch 6.15. All match.
- Recalculated F0 for all 45 Retort 2 batches with independent code: the same 8 are under 6.0 and the next lowest is 7.12. The memo table agrees.
- Recalculated Retort 1 HC-284 batches: 26278-1A 4.30, 26294-1B 5.46, 26299-1A 4.19, 5,736 pouches; 6.6 to 7.9 at the 2022 heating rate. All match.
- Sensitivity checks: using the PLC temperature moves three batches to 6.3-6.4. A pouch at D19 loses about 4 % F0 by my simulation, as the Criteria sheet states.
- Recounted swells: 98 in Retort 2 (95 lane 3, one each in lanes 1, 2 and 4) and 1 in Retort 1; 85 untested, all lane 3. The batch asterisks are right.
- Checked the chlorine and seal table: 6/5/16/18 batches and 0/0/1/94 swells. Lane 3 burst results of 73 of 115 under 20 psi and a mean of 18.8 are right.
- Compared the lab report line by line with the memo and the Swells sheet: the workbook transcription is right, but the memo leaves out some findings (listed below).
- Viewed both memo pages: two pages, readable, no overlaps. All three questions are answered and a workbook with a batch list is supplied.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICTS. A1 not met. A2 met. A3 met. B1 met. B2 not met. B3 not met. B4 met. Overall: Retort 2 has not passed VP-26-031.
   - The work **agrees**
2. THERMOCOUPLE CORRECTION. Subtract the mean of the before and after differences (reading minus reference). D08 -0.46, D19 +0.76, D22 +0.52, P07 +0.31. D11 moved from +0.08 to +0.94, a shift of 0.86, above the 0.5 limit, so it is not used.
   - The work **agrees**
3. TEMPERATURE DISTRIBUTION, runs 1/2/3. D19 at timer start +1 min: raw 121.13/121.24/121.25, corrected 120.37/120.48/120.49. Corrected D19 reaches 121.1 at about +2.75/+2.5/+2.25 min. Largest spread from +3 min: raw 1.41/1.37/1.37, corrected 0.84/0.80/0.75. Come-up 10.5/10.25/10.75 min. In steady hold the locations are all close together; D19 is slowest during the last part of come-up.
   - The work **agrees**
4. HEAT PENETRATION. The logger summary shows a lowest F0 of 11.8 because it counts cooling, uses uncorrected readings and leaves out P07. Corrected and stopped at steam off, the lowest measured F0 is about 8.9 (HP-1 P09); HP-2 P07 gives about 10.0 only because that run was longer and hotter. Cut at 21.0 min both give about 8.3. Fitted heating rates: HP-2 P07 fh 14.4 min, j about 1.29 (time zero at 42% of come-up); next slowest HP-1 P09 13.9, HP-3 P08 13.8, HP-2 P06 13.7.<br>At the schedule limits (35 °C, 121.1 °C, 21.0 min, 10 min come-up, heating only) HP-2 P07 gives 3.9 by the formula method, 4.0 by rescaling the measured curve, about 4.6 by a full heat conduction model. Accept 3.5 to 5.0. HP-1 P09 gives about 4.4, so B2 fails even without P07. Even the fastest usable pouch only just reaches 6.0. Check on the method: the schedule's own 2022 figures (fh 12.1, j 1.30) give 6.1 at the same limits. The result is above 3 min, the usual minimum for control of the botulism organism, but below the required 6.0, and the test pouches were not at the cold spot, so the real figure there is slightly lower (about 0.1 to 0.3 min). Crediting cooling would add nearly 2 min, but the protocol does not allow it.
   - The work **agrees**
5. HELD BATCHES. F0 of slowest pouch, formula method with fh 14.4, j 1.29, TID temperature, the batch's own initial temperature, cook time and 42% of come-up: 26264-2A 4.5; 26264-2B 8.3; 26265-2A 7.7; 26265-2B 7.9; 26266-2A 7.9; 26267-2A 7.8; 26267-2B 7.8; 26268-2A 8.8; 26268-2B 5.7; 26271-2A 8.2; 26271-2B 7.8; 26272-2A 7.3; 26273-2A 7.1; 26274-2A 7.9; 26275-2A 8.0; 26278-2A 4.7; 26279-2A 7.7; 26279-2B 8.5; 26280-2A 8.6; 26281-2A 5.2; 26281-2B 7.6; 26282-2A 7.7; 26286-2A 7.7; 26287-2A 8.2; 26287-2B 9.3; 26288-2A 8.0; 26288-2B 7.6; 26289-2A 7.5; 26289-2B 8.0; 26292-2A 3.9; 26292-2B 8.3; 26293-2A 7.8; 26293-2B 5.6; 26294-2A 7.9; 26295-2A 8.5; 26295-2B 7.5; 26296-2A 7.8; 26299-2A 7.8; 26299-2B 8.5; 26300-2A 8.3; 26300-2B 4.9; 26301-2A 8.3; 26302-2A 5.7; 26302-2B 7.3; 26303-2A 7.6. Eight are below 6.0: 26264-2A, 26268-2B, 26278-2A, 26281-2A, 26292-2A, 26293-2B, 26300-2B, 26302-2A. Other sound methods differ by up to about 0.4 min, and up to about 1.0 for batches that started cold, but give the same eight; there is a clear gap between 5.8 and 7.0. All eight were within the scheduled limits, which is further evidence that the schedule is at fault. Using PLC temperature puts 26268-2B, 26293-2B and 26302-2A at about 6.3 to 6.4, which is wrong. Using the next slowest pouch instead of P07 does the same. Batches 26271-2A, 26275-2A and 26299-2A started cold but ran long or hot and pass.
   - The work **agrees**
6. RETORT 1. Same schedule, same racks, HC-284 only. Below 6.0: 26278-1A about 4.3 to 5.1, 26294-1B about 5.3 to 5.6, 26299-1A about 4.2 to 4.9. This is an estimate, because the heating data come from Retort 2. CC-284 is a different product and cannot be judged from these data.
   - The work **agrees**
7. PLC. Reads 0.5 °C above the TID and the corrected thermocouple mean in every run and every Retort 2 batch. Retort 1's PLC agrees with its TID within 0.1 °C. The US rule for low-acid canned food, 21 CFR 113.40, says the recording device must never read higher than the indicating device. Naming the rule number is not required.
   - The work **agrees**
8. SWELLS. Retort 2 has 98 swells in 36,000 pouches, 95 of them from lane 3. Retort 1 has 1, also lane 3. Lane 3 from 29 September: Retort 2 with free chlorine at discharge 0.00 to 0.04 ppm, 94 in 3,600 (2.6%, 18 batches); Retort 2 with 0.28 ppm or more, 1 in 3,200 (16 batches); Retort 1, 1 in 5,700 (57 batches). Other three lanes in the same 18 chlorine-free batches: 2 in 10,800. Chlorine-free batches before 29 September: 0 in 4,000. Match each batch to the morning or afternoon water reading by load time. Free chlorine runs out from Wednesday each week after the Sunday refill. After the extra refill on 14 October, the Thursday and Friday batches (15 and 16 October) had no swells, which rules out a simple weekday effect. Lane 3 burst values from 29 September average 18.8 psi and 73 of 115 are below 20; the other lanes average about 27 with none below 20. Every shift average passed, lowest 24.2.<br>Not the cook: of the eight low-F0 batches, five had no swells, two had lane 3 swells with chlorine-free water (5 each), and one is sample 04. 87 of the 98 swells are in batches above 6.0. Not the film: lot FL-2240 ran on every lane and both retorts from 28 September, and only lane 3 is affected. Richard is right that Retort 2 is involved, but through its cooling water.<br>Regulation also expects recirculated container cooling water to carry a measurable sanitiser level at discharge (21 CFR 113.60). The form passes every day because it checks total chlorine, which includes used-up chlorine with little killing power. A good answer may add this. It is not required for full marks.
   - The work **agrees**
9. LAB. Samples 01 to 03 and 05 to 14 are leakers; 05 and 10 were dye negative but still have mixed germs, so they count as leakers. Sample 06 includes some spores but in a mixed culture, so also a leaker. Sample 04 is the exception, as in c11. It is one pouch, so undercooking is the likely explanation, not a proven one. Samples 15 and 16 come from batches with F0 of about 8 or more.
   - The work **agrees**
10. WHAT IS AND IS NOT CERTAIN. Firm: the verdicts, the eight batches, lane 3 with depleted water. Likely: undercooking in sample 04; the recipe change as the reason the product heats more slowly (files show only that the formula revision differs). Unknown: toxin status of any pouch, and F0 at the true cold spot. Sixteen of the 37 batches at 6.0 or more were also packed with weak lane 3 seals and chlorine-free water, so they are not clear for release.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two thermocouples hide the cold spot. In the comparison check D08 reads 0.46 °C low and D19 reads 0.76 °C high. On raw data every location passes A1, A2 fails, and D08 looks coldest. Corrected, A2 passes, A1 fails at D19 and the cold spot is in basket 4. The field notes show the heat penetration pouches were then put in the wrong basket. A professional corrects first and then re-derives the cold spot.
- The heat penetration runs were easier than the schedule limits. Initial temperature, retort temperature and time in the HP workbook and field notes are all more generous than in SP-HC284 r4. Every measured pouch passes, so the obvious answer is a pass. A professional takes each pouch's heating rate and recalculates at the limits.
- The slowest pouch, HP-2 P07, was dropped as an outlier with no physical cause. P03 was dropped for a real one. A professional keeps the slow pouch and lets it govern.
- The shortfall belongs to the product and its schedule, not the new retort. The 2022 basis in SP-HC284 r4 (fh 12.1) no longer matches the chowder (fh 14.4). Retort 1 shares the schedule and its product has shipped, as the brief says. Nobody asks about it, and a professional raises it.
- The Retort 2 PLC sensor reads 0.5 °C high. It is visible only by setting the PLC column against the TID table or the corrected thermocouples. Using PLC temperatures for batch F0 moves three batches from fail to pass.
- The swells have two causes that must act together, spread over four files: lane 3 seals (individual burst values, hidden by the shift average) and loss of free chlorine in the recirculated tank (hidden because the form's limit is on total chlorine). The new retort, the new film and the lane 3 jaw all changed within about a week. A professional compares groups that had one factor without the other.
- One swollen pouch, sample 04, does not fit the leak explanation and comes from the batch with the lowest F0. A professional does not let 13 leakers bury it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Finds criterion A1 not met, at location D19 in basket 4, in all three distribution runs | A1 is called not met. The location is D19 (basket 4, bottom, centre). After thermocouple correction (D19 reads 0.76 °C high) it is about 120.4, 120.5 and 120.5 °C one minute after timer start, and reaches 121.1 °C only about 2.25 to 2.75 min after it. No other usable location fails. |
| c2 | 5 | Finds A2, A3, B1 and B4 all met, with correct figures | A2 met: largest corrected spread about 0.84, 0.80 and 0.75 °C (within 0.05) against 1.0, leaving out channel D11, which drifted 0.86 °C. A3 met: come-up 10.5, 10.25, 10.75 min. B1 met: 12, 11 and 12 usable pouches. B4 met: fills 291 to 295 g against 290 g. |
| c3 | 7 | Finds B3 not met and explains how the wrong cold spot was chosen | B3 is called not met: test pouches were all in basket 2 beside D08, but the slowest location is D19 in basket 4. Explains that D08 only looked coldest because that thermocouple reads about 0.46 °C low, while D19 looked fine because it reads about 0.76 °C high. |
| c4 | 13 | Recalculates F0 for the scheduled process at its own limits and finds B2 not met | Recognises that the test cooks were easier than the schedule allows (pouches started near 60 °C, not 35 °C; retort at 122.75 to 122.9 °C, not 121.1 °C; cook 21.5 to 22.5 min, not 21.0). Recalculates the slowest pouch at 35 °C, 121.1 °C and 21.0 min, cooling not counted, and gets roughly 4 min (accept 3.5 to 5.0). B2 is called not met against 6.0. |
| c5 | 6 | Keeps slow pouch P07 of run HP-2 in the data and excludes only the leaking pouch P03 | P07 is put back and used as the slowest-heating pouch (heating rate fh about 14.4 min, accept 14.1 to 14.7), because the post-run exam found nothing wrong with it. P03 is left out because its seal opened and water got in. The memo or workbook says why for both. |
| c6 | 10 | Says the F0 shortfall lies in the product and schedule, so shipped Retort 1 product is exposed too | Shows the chowder now heats more slowly than the schedule assumed (fh about 14.4 min against 12.1 min from the 2022 study; formula rev F now, rev C then), so the shortfall is not a Retort 2 fault. Warns Laura that Retort 1 runs the same schedule and has shipped, and names the batches below 6.0: 26278-1A, 26294-1B and 26299-1A (about 4.2 to 5.6 min). |
| c7 | 7 | Finds Retort 2's control sensor reads about 0.5 °C high, and uses the calibrated thermometer instead | States that the PLC control sensor reads about 0.5 °C above the calibrated TID and corrected thermocouples, so the cook timer starts when the retort is really about 120.6 °C. Batch F0 is worked from TID readings. Says the control or recording reading must not sit above the TID, or that this is a compliance fault (US canned food rule 21 CFR 113.40). |
| c8 | 11 | Lists all 45 held batches with F0, and exactly the right eight fall below 6.0 | All 45 Retort 2 batches have an F0 worked from their own initial temperature, TID reading, cook time and come-up. Exactly these eight are below 6.0: 26264-2A, 26268-2B, 26278-2A, 26281-2A, 26292-2A, 26293-2B, 26300-2B, 26302-2A. Figures are within about 0.8 min of those in the answers section (within 1.2 min where the pouches started below 45 °C). |
| c9 | 7 | Concludes most swells come from germs entering through leaking seals after cooking, using the lab results | Says the swells are mainly contamination after the cook. Uses the lab evidence: 13 of 14 swollen pouches hold mixed germs including cocci, plain rods or yeasts, which cannot survive a retort cook; most failed the dye test and had weak seals; and the same kinds of germs were in Retort 2's cooling water. |
| c10 | 10 | Shows swells need both weak lane 3 seals and cooling water with no free chlorine, using counts | Compares groups and shows both are needed. From 29 September, lane 3: Retort 2 with free chlorine about zero at discharge 94 swells in 3,600; Retort 2 with chlorine present 1 in 3,200; Retort 1 (city water) 1 in 5,700. Retort 2 chlorine-free batches before 29 September: none. Notes lane 3 changed when its jaw insert was replaced on 29 September and that shift averages hid it. Clears film: the same lot ran on all lanes. |
| c11 | 8 | Singles out lab sample 04, batch 26292-2A lane 1, as likely undercooking and a possible safety hazard | Says sample 04 does not fit the leak explanation: one type of spore-forming rod that grows only without air, sound seal, lane 1, chlorine present that day. Links it to batch 26292-2A having the lowest F0 of all (about 3.9 to 4.7). Says botulism organism is not ruled out because no toxin test was run, so the batch needs urgent attention. |
| c12 | 3 | Explains the two flat sour pouches (samples 15 and 16) as heat-loving spores, not a failed cook | Says samples 15 and 16 hold very heat-resistant spore formers that grow only at high temperature (55 °C) and normally survive an F0 of 6, so they are not evidence of undercooking and not a cause of the 35 °C swells. |
| c13 | 5 | Memo answers all three questions plainly, so Richard can follow it without the workbook | Within two pages. Near the top: Retort 2 did not pass, eight held batches are below 6.0, swells are mainly leaks and not the cook. Makes clear that a batch at 6.0 or more is not thereby fit to release, because many of those also have leaking lane 3 pouches. Says what is certain and what is not. Terms such as F0 explained or avoided. |

Fatal mistakes:

- Says Retort 2 met the protocol or is validated.
- Tells Laura that held product can be released without exception, or lists any of the eight batches below 6.0 as adequately cooked and releasable.
- Gives undercooking in Retort 2 as the main cause of the swells.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
