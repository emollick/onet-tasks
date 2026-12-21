# Determine whether the DR-8 recorder fits a new payload

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › demanding assignment for O\*NET task 7401

> **O\*NET task:** Store, retrieve, and manipulate data for analysis of system capabilities and requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Load two weeks of recorder test logs into a database, work out what the recorder can sustain in flight, and say what the customer must give up. |
|:---|:---|
| Employer (invented) | Woodley Airborne Instruments, Los Angeles (Van Nuys), CA |
| To hand over | SQLite database with load script, Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **29 hours** (three estimates: 27, 29, 30) |
| Left for a person after the AI | **60 minutes**, so 96.6% of a person's time is saved (three judges: 50 minutes, 60 minutes, 75 minutes) |
| Mistakes that matter | **5**, and 4 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wanda Daniels, Director of Engineering, Woodley Airborne Instruments  
> **To:** Gabriel Yoshida  
> **Date:** Tuesday, August 11, 2026, 8:52 AM  
> **Subject:** DR-8 for High Divide, can we say yes?
>
> Morning Gabriel,
>
> Hope the weekend was good. I've got a call with Patricia Hoffman at High Divide on Friday at 10, and I need to tell her whether the DR-8 does the job on their new payload. They're adding a hyperspectral scanner to 417HD for the fall fire contract, and the acceptance flight is September 14.
>
> Eric had the recorder in the chamber for two weeks in July. Nobody has pulled it together, it's a pile of raw files. Could you take it from here? Everything is in the folder: his logs, chamber export and run sheet, his quick read, our ICD, the drive notice, High Divide's requirements, their payload and sortie workbook, and Patricia's note on what they could give up.
>
> What I'd like by end of day Thursday:
>
> 1. A SQLite database (.db) with all the July runs in it, and the script that loads it, so Eric can add runs later and we can stop digging through CSVs.
> 2. An Excel workbook (.xlsx) that takes R-01 to R-07 one at a time, for the payload as they asked for it and for whatever you'd have us offer. I want to see it leg by leg where the leg matters, with the working. Also the most the recorder can take on each of the two heavy legs, in MB/s on disk.
> 3. A memo to me in Word (.docx), two pages tops. Can we say yes? If not, what's the least they have to give up, and what can't we promise yet? If there's more testing to do before the 14th, tell me what and how long. I'll be working from this on the call, and Patricia will probably want a copy, so keep it readable for someone who doesn't live in our logs.
>
> We're not changing the hardware for this one. It's the DR-8 as it ships.
>
> Shout if you need coffee, I'm buying.
>
> Wanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-05\_Moore\_DR8\_July\_runs.eml](inputs/2026-08-05_Moore_DR8_July_runs.eml) · email, 2 KB
- [2026-08-06\_Hoffman\_what\_can\_move.eml](inputs/2026-08-06_Hoffman_what_can_move.eml) · email, 2 KB
- [DR8\_char\_logs\_2026-07.zip](inputs/DR8_char_logs_2026-07.zip) · ZIP archive, 1,000 KB
- [DR8\_run\_sheet\_2026-07.xlsx](inputs/DR8_run_sheet_2026-07.xlsx) · Excel workbook, 8 KB
- [HDA-REC-014\_revC\_recorder\_requirements.pdf](inputs/HDA-REC-014_revC_recorder_requirements.pdf) · PDF, 5 KB
- [Kettleman\_PCN-2614\_KX720I.pdf](inputs/Kettleman_PCN-2614_KX720I.pdf) · PDF, 4 KB
- [N417HD\_payload\_and\_sortie\_rev4.xlsx](inputs/N417HD_payload_and_sortie_rev4.xlsx) · Excel workbook, 7 KB
- [WAI-ICD-0082\_revF\_DR8\_storage.docx](inputs/WAI-ICD-0082_revF_DR8_storage.docx) · Word document, 38 KB
- [chamber\_TC27\_export\_2026-07.csv](inputs/chamber_TC27_export_2026-07.csv) · CSV table, 128 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DR8\_High\_Divide\_memo.docx](output/DR8_High_Divide_memo.docx) · Word document, 39 KB
- [DR8\_N417HD\_R01-R07\_workbook.xlsx](output/DR8_N417HD_R01-R07_workbook.xlsx) · Excel workbook, 45 KB
- [dr8\_runs.db](output/dr8_runs.db) · SQLite database, 5.4 MB
- [load\_dr8\_runs.py](output/load_dr8_runs.py) · Python code, 22 KB

DR8\_High\_Divide\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DR8_High_Divide_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DR8_High_Divide_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Wanda,
>
> I've done the memo, the workbook, and the database with its loader script. We can't say yes to the payload as they asked for it. We can say yes if High Divide gives up two things:
> - **High grid:** both IR cameras at 75 Hz instead of 150.
> - **Low pass:** RGB overlap at 60% instead of 80%.
>
> That yes rests on calculation from the July runs. Don't ask for 12-bit IR, because it saves nothing on disk. Lidar off isn't needed, and it isn't enough to replace the RGB change.
>
> | On disk, MB/s | As asked | Most it can take | With the two changes | What sets the limit |
> |---|---|---|---|---|
> | High grid | 1,368 | 978 | 935 | Drive heat in thin air |
> | Low pass | 1,651 | 1,458 | 1,408 | Ring buffer during a drive pause |
>
> **Two things we can't promise yet:**
> - **Drive temperature at 16,500 ft.** With the changes I calculate 69.4 °C against a limit of 70.9. That uses the safest assumption about thin air, but nothing has been tested at altitude.
> - **The loss rate (R-07).** July gives 42.5 usable hours with no recorder loss, and the requirement needs about 230.
>
> **Before Friday:** please have someone book Santa Susana, since they need a week's notice. The loss-rate soak should start Friday afternoon to finish before our chamber is taken on the 19th. That timing assumes both recorders fit in the chamber together, so please check with Eric.
>
> **For you only.** The memo is safe to send Patricia, but it doesn't say that these points differ from Eric's quick read:
> - **Ring "never over 50%":** the log skips rows once the ring is about half full. Rebuilt from the byte counts, it reached 75% at 1,500 MB/s.
> - **Run 7 (no drops at 50 °C):** that cartridge has older drives that slow down at a higher temperature. High Divide's cartridges have the newer ones.
> - **Run 8:** this was heat, not the latch. The drive's own counters show it slowed itself six times, so keep the run.
> - **2.25 GB/s:** that average includes the fast start of a new cartridge. The field figure is 2.09.
>
> I dated the memo Thursday the 13th. To add runs, Eric numbers on from R17 and reruns the script. The steps are at the top of the file.
>
> Files are in /work/output:
> - DR8_High_Divide_memo.docx
> - DR8_N417HD_R01-R07_workbook.xlsx
> - dr8_runs.db
> - load_dr8_runs.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The answer, the limits and the two concessions are sound and clearly explained. But the test dates may be impossible, the customer is asked to credit hours without full disclosure, and the loader could hide a real crash.
  - Check with Eric whether a second data source exists for the long two-recorder test; if not, change its dates and say so in the memo. (15 minutes)
  - Tell the customer in the memo that the 42.5 clean hours leave out an overheated run with five losses and include 10.5 hours on older software. (10 minutes)
  - Change the loader so an unexplained recorder restart is flagged for review, not automatically excused as a power failure, then reload and check the July runs. (25 minutes)
- **60 minutes** (counts). The answer, the two concessions and the limits are sound and clearly explained. But the long test's dates may be impossible, the customer isn't told what was left out, and the script could hide a real crash.
  - Check with Eric whether a second data source exists for running both recorders at once; state the need in the memo, or re-plan the long test's dates on one recorder. (25 minutes)
  - Tell the customer in the memo that the 42.5 clean hours leave out an overheated run with five losses, and include 10.5 hours on older software. (10 minutes)
  - Change the loading script so a recorder restart is flagged for someone to judge, not automatically blamed on lab power, then reload and check the July runs. (25 minutes)
- **75 minutes**. The answer, the two concessions and the limits are sound and well worked. But the test dates may be impossible, the customer is asked to credit hours without full disclosure, and the loader could hide a real crash.
  - Check with Eric whether a second data source exists for running both recorders together; if not, rewrite the memo's long-test dates and length around one recorder at a time. (30 minutes)
  - Tell the customer in the memo that the 42.5 hours leave out the overheated run with five losses, and that 10.5 hours used older software. (10 minutes)
  - Change the database loader so an unexplained recorder restart is flagged for review, not automatically blamed on lab power and counted as clean hours, then reload and check. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo schedules both recorders to run at 1,410 MB/s together from August 14 to 18. The lab's only listed data source tops out at 1,500 MB/s in total. The memo never says a second source is needed, so the dates may be impossible. *(reasoning or advice)*
2. The memo asks the customer to credit 42.5 loss-free test hours. It does not say that a run with five recorder-caused losses was left out, or that 10.5 of those hours used older software. Only the workbook says so. *(missing)*
3. The memo's table states as fact that the original payload loses frames on the high grid. That depends on its worst-case guess about cooling in thin air. Over much of the range its workbook quotes, the drive never slows and nothing is lost. *(reasoning or advice)*
4. The database loader labels every recorder restart as a lab power failure, not the recorder's fault, and still counts the hours. A genuine crash in the coming long test would be hidden and could produce a false pass on loss rate. *(does not work)*
5. The workbook says changing the cooling assumption updates everything. Entering a milder value puts an error on the Answer sheet and leaves text such as 'fills' and 'would lose data every sortie' beside results that now pass. *(does not work)*

Slips that would do no harm:

1. The memo's opening says two tests remain and names two unproven items. Its own later sections list a third, the real mix of small and very large frames, with a separate test. *(wording)*
2. The memo says one loss in the long test would mean about 160 more hours. After its planned 200 hours the figure is about 147. It also calls the same test 200 hours in one place and about 190 in another. *(fact or figure)*
3. The loader adds at most one day to a run's stop time, so the planned 100-hour test would be stored with the wrong stop time and no warning. The recorded hours stay correct. *(does not work)*
4. The memo says the drive slows about 12 minutes into the high grid. Thin air also makes the drive warm up more slowly, so on the memo's own assumption it is about 22 minutes. The conclusion does not change. *(fact or figure)*

The verdict: The central answer is sound and well worked: no as asked, yes with two specific concessions. But the main test schedule may need equipment the lab lacks, the memo leaves out unfavorable test facts, and it states some high-altitude losses too firmly.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It sees past the engineer's hopeful quick read, finds the real heat and buffer limits, and names the two smallest concessions that work. | It finds the right smallest set of changes and the true limit on each heavy leg, correcting several errors in the engineer's quick read. | It finds the true limits, drive heat in thin air and buffer pauses, and names the smallest two concessions that fix them. |
| What holds it back | The long loss-rate test may be impossible on its dates with one data source, and the memo leaves out which July hours were excluded. | The first long test may be impossible as dated, because one 1,500 MB/s source cannot feed two recorders at 1,410 each. | The long test plan needs more data than the lab's one known source can supply, and the memo omits the excluded failed run. |
| Why this grade | The answer, limits and concessions are right and traceable, and it catches data traps many engineers would miss. The test schedule, some memo disclosures and the loader's restart labelling need fixing, but the call can go ahead on it. | The central answer is right, traceable and ready for the call, and catches traps many engineers would miss. The test schedule, undisclosed excluded run and restart labelling need fixing, but none changes what the customer must give up. | The answer, limits and concessions are right and usable on Friday's call, and it corrects several wrong readings of the raw logs. The test schedule and disclosure gaps need fixing but do not change the advice. |

<details>
<summary>1 report that did not hold when checked</summary>

- R-07 as asked is marked 'Not shown', while the same cell says the high grid would lose data every sortie. On that basis the verdict should be 'Not met'. One formula, based only on clean July hours, is used for both payloads.
  - Dropped: R-07 must be shown by test and no altitude test exists, so 'Not shown' is defensible. The cell openly warns of loss every sortie.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt record sizes and data rates from the ICD and Rev 4 payload: 1,367.7 / 1,651.0 MB/s as asked and 935.1 / 1,408.2 as offered. All agree.
- Recomputed the limits: heat 978 MB/s on leg 3, ring 1,458 MB/s on leg 5. Both agree, and B + C is the smallest passing set of the 16.
- Checked sortie fill (86% / 63%), endurance (70% / 52%) and the 230 h / 389 h / 18 h chi-square figures. All agree.
- Re-ran the loader on inputs/. All 10 tables match the submitted database, and a second run leaves the run count unchanged.
- Checked the R08 logs and SMART data: drive B at 76 C, 6 slow-downs, 2,939 s, about 1,015 MB/s while slowed, 376,660 frames lost, no link errors. The heat diagnosis is right.
- Checked the ring rebuild: longest stall 10.5 s, peak about 75% at 1,500 MB/s, with log rows missing above about 50%. Agrees.
- Added a made-up R17 containing a recorder reboot that was not a power loss. The loader recorded it as a supply loss, with no recorder fault, and counted the hours as clean.
- Checked the soak plan against the run sheet: it needs 2 x 1,410 MB/s at once, and the only generator listed tops out at 1,500 MB/s.
- Memo renders at 2 pages with no layout faults. The workbook has no error values, and its verdict formulas trace to the inputs.

Inspector 2:

- Record sizes and leg rates from ICD and Rev 4: 1,367.7 / 1,651.0 MB/s as asked and 935.1 / 1,408.2 with B+C. All match.
- Most per leg: 978 MB/s (heat, n=1) and 1,458 MB/s (ring, 10.5 s stall plus one RGB frame). Reproduced. All 16 give-up combinations checked; B+C is the smallest set that passes.
- R-05 (86% / 63%), R-06 (70% / 52%, host-write basis agrees with SMART wear) and R-07 (42.5 h, 230 h, 389 h, one per 18 h). All reproduced.
- Reran the loader on inputs/: every data table is identical to the submitted .db. Units, clocks, the R12 overlap and the R16 reboot are handled correctly.
- Checked R08 in the raw log: drive B at 76 C, about 1,015 MB/s, 376,660 frames lost, no link errors, 6 TMT1 entries in SMART. The memo's reading is right.
- Added a synthetic R17 to a copy of the .db: it loads and the old runs stay. A 100-hour run loads with the wrong stop time.
- Recalculated the workbook in LibreOffice: no differences as delivered. Changing n on sheet Heat to 0.7 or 0.5 gives errors and stale text.
- Fitted the drive warm-up time constant from five runs: 7.9 to 8.1 min at ground level.
- Looked at every memo and workbook page image: the memo is two pages and everything is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DATA RATES ON DISK. Record = 4,096-byte header + samples at 2 bytes each, padded up to a multiple of 262,144 bytes. IR 1280x1024 = 2,883,584 bytes. HSI line 1600x480 = 1,572,864. RGB 11608x8708 = 202,375,168. Lidar 64 MB/s, navigation 0.3 MB/s. Leg 3 = 2x150 IR + 150 HSI + 1.0 RGB + lidar + nav = 1,368 MB/s; with B 935. Leg 5 = the same with 2.4 RGB = 1,651; with C (1.2 fps) 1,408; with D 1,587. Legs 1, 2, 4 and 6 = 173 MB/s each and pass everything easily. Concession A changes nothing.
   - The work **agrees**
2. WHAT THE LOGS SHOW. On a used cartridge the stripe writes at about 2.3 GB/s. After every 180 GB or so it falls to about 0.25 GB/s for 6.5 to 10.5 s (mean about 8.5) while the drives move data internally. Long-run average 2.09 GB/s. A new cartridge runs at 2.6 GB/s with no stalls for about the first 5.1 TB. The whole-cartridge average in run 1 is 2.25 GB/s. Runs at 1000 MB/s never pass 50% ring, so they show whole stalls with no missing rows.
   - The work **agrees**
3. RING (16 GiB = 17.18 GB). Peak = (data rate - 0.25) x longest stall. Rebuilt peaks: 1200 MB/s about 56 to 58%, 1400 about 68 to 70%, 1500 about 74 to 75%. Leg 5 as requested about 85%; with C about 70%; with D about 81%. Leg 3 as requested about 68% if the drives do not slow; with B about 42%. The 75% limit is reached at about 1,490 MB/s.
   - The work **differs, and the work is right**: Adds one whole RGB frame to the ring peak, as the ICD implies: 87% and 72%, limit 1,458 MB/s.
4. DRIVE TEMPERATURE. Drive B is the hotter one. Its steady rise over chamber air is about 3 + 18 x rate in GB/s: 21 C at 1.0, 24.6 at 1.2, 28.2 at 1.4, 30 at 1.5. Use the chamber reading, not the set point: run 5 was set to 35 C but ran at 38.4. Firmware 2.1.4 slows at 349 K = 75.85 C, so the R-04 limit is 70.85 C. Leg 3 as requested at sea level: 32 + 27.6 = 59.6 C. Altitude factor at 16,500 ft against Van Nuys: 1.48 (standard density ratio to the power 0.8), 1.64 (standard density ratio), 1.84 (pressure ratio). Result 73 to 83 C. The ASHRAE-style derating of 1 C per 300 m above 900 m gives about 73 C. With B: 61 to 68 C. Leg 5 as requested: 67 to 69 C, passes narrowly; with C: 62 to 64 C. Leg 1 at 41 C bay air: about 47 C. Highest rate on leg 3 is about 1,150 MB/s, range 1,010 to 1,290.
   - The work **differs, and the work is right**: Uses a stated safe-side altitude factor of 1.88, giving 84 C, 69 C with B, and 978 MB/s.
5. REQUIREMENTS AS REQUESTED. R-01: not met, or at risk, on leg 3, because above 76 C the drives fall to 45% of normal (about 1 GB/s against 1.37 needed), the ring fills in under a minute and records are lost, as run 8 shows. R-02: met while the drives are cool (1.53 on leg 3, 1.27 on leg 5), not met on leg 3 if they slow. R-03: not met on leg 5. R-04: not met on leg 3. R-05: met, 12.26 TB of 14.28 = 86%. R-06: met, 1,961 TB per drive of 2,800 = 70%. R-07: not shown.
   - The work **agrees**
6. REQUIREMENTS WITH B AND C. R-01: met by calculation. R-02: met, 2.24 and 1.49. R-03: met, about 42% and 70%. R-04: met by calculation, to be confirmed at altitude. R-05: 9.05 TB, 63%. R-06: 1,448 TB, 52%. R-07: not shown. B alone leaves leg 5 failing R-03. C alone leaves leg 3 failing R-04.
   - The work **agrees**
7. R-07. Zero events in T hours gives a 90% upper limit of 2.303/T. July hours on firmware 2.1.4 with used cartridges, excluding run 8, are about 42.5, which gives 5.4 per 100 hours. Counting only runs at 1400 MB/s and above gives about 15 hours and 15 per 100 hours. To show 1 per 100 takes 230 hours with no loss, or 389 hours if one event occurs. On two recorders 230 hours is about 4.8 days nonstop. Both are free from August 12, and the lab chamber is taken on August 19 and 20. Run 8 (6 slowdowns, about 377,000 to 386,000 records lost) was outside flight bay temperatures but is a valid recorder failure. The run 13 loss (1,872 records) has link errors and an empty ring: it was the fiber and is not counted against the recorder, but it is to be reported.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Any stated altitude method with a factor of 1.3 to 1.9. If a low factor puts leg 3 just under 71 C and the worker still asks for B because the margin is too thin and untested, give full marks on c1 and c4. Using a high percentile of stall length (95th or above) in place of the maximum is fine if stated; leg 5 as requested still fails. Offering an RGB rate of up to about 1.5 fps (75% overlap) on the low pass as a milder form of C is good extra insight if C is also given as the fallback; 70% overlap (1.6 fps, about 1,489 MB/s) sits right on the limit.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Missing log rows. The housekeeping task stops whenever the ring is above about 50%, so the worst moments are absent from the logs and the logged maximum is always 50% or less. Eric's email takes 50% as the true peak and scales it to 55%. A professional sees the time gaps and rebuilds the peak from the cumulative byte counters (logs and ICD section 5).
- Chamber without altitude. The sortie workbook puts the high grid at 16,500 ft in an unpressurized pod, the ICD describes a fixed-speed fan, and the chamber header and Eric's email show there was no pressure control. The files do not say what to do. A professional knows that thin air raises drive heating by roughly 1.5 to 1.8 times at that height. The hottest bay reading (41 C on the ramp) is not the worst case.
- Run 7 against run 8. The hotter run was clean and the slightly cooler one lost data. The firmware revision appears only in the SMART files, and the drive notice gives the two thresholds. Run 7 used old firmware that High Divide's cartridges cannot have. Eric's advice to discard run 8 is wrong.
- New and used cartridges. Run 4 and the first 5 TB or so of run 1 show no stalls because the cartridge was new. High Divide clears cartridges without formatting them and the DR-8 never sends TRIM, so the stalls seen in the other runs are the normal field state.
- The concession that looks free. Patricia's first choice, 12-bit IR, saves nothing because the recorder stores every sample in 16 bits (ICD section 3). Lidar off is too small to help enough.
- Zero losses read as proof. R-07 asks for 90% confidence. The method is not in the files. About 230 loss-free hours are needed, and July gives about 42 usable ones.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Memo says no to the payload as requested and offers exactly concessions B and C. | Clear answer: not as asked. Ask High Divide for B (both IR cameras at 75 Hz on the high grid) and C (RGB overlap 60%, 1.2 fps, on the low pass), and nothing else. B is tied to the high grid (leg 3) and C to the low pass (leg 5). |
| c2 | 8 | Finds that logs go silent when the ring passes about 50%, and recovers the true peaks. | States that housekeeping rows are missing whenever the ring is above about 50%, so the logged maximum of 50% is not the real peak. Rebuilds the peak from the byte counters on either side of the gaps, or from stall length times rate. True peaks: about 74 to 75% at 1500 MB/s (accept 71 to 78) and about 70% at 1400 (accept 66 to 73). |
| c3 | 9 | Low pass as requested fails R-03, with ring peak near 85%; with C it passes near 70%. | Leg 5 at about 1651 MB/s peaks at about 85% (accept 81 to 89), over the 75% limit: not met. With C at about 1408 MB/s it peaks at about 70% (accept 66 to 74): met. Based on the worst stall, about 10 to 10.5 s at about 0.25 GB/s. |
| c4 | 11 | Corrects drive heating for thin air on the high grid and finds R-04 fails there as requested. | Says the July chamber ran at ground pressure and that a fixed-speed fan cools less at 16,500 ft. Raises the measured heating (about 27.6 C at 1368 MB/s) by a stated factor between about 1.3 and 1.9, or uses a standard altitude derating of about 14 C. Leg 3 as requested comes to roughly 72 to 83 C, over the 70.85 C limit (accept 71): not met. With B it comes to roughly 61 to 69 C: met by calculation. |
| c5 | 8 | Explains runs 7 and 8 by drive firmware and keeps run 8 as valid evidence. | Run 7 used cartridge C4 on firmware 2.0.9 (slows at 355 K, 82 C). Run 8 used C1 on 2.1.4 (slows at 349 K, about 76 C) and logged 6 thermal slowdowns on drive B in SMART. Rejects the loose-latch explanation. Says High Divide's cartridges (date codes 2618 and 2619) ship with 2.1.4, so they behave like run 8 and the R-04 limit is about 71 C. |
| c6 | 8 | On-disk data rates are right for both heavy legs, as requested and with the concessions. | As requested: leg 3 about 1368 MB/s, leg 5 about 1651 MB/s. With B, leg 3 about 935. With C, leg 5 about 1408. All within 1%. These need 16-bit storage, the 4,096-byte header and padding to 256 KiB (IR record 2,883,584 bytes, HSI 1,572,864, RGB 202,375,168). |
| c7 | 5 | Shows that concession A saves nothing and that D alone does not fix the low pass. | A (12-bit IR) changes the disk rate by zero, because samples are stored in 16-bit words either way. D (lidar off) only brings leg 5 to about 1587 MB/s, with a ring peak of about 81% (accept 77 to 85), still over 75%. |
| c8 | 9 | R-07 is reported as not shown, with the test hours needed at 90% confidence. | States that zero loss events in the July hours does not show one per 100 hours at 90% confidence. About 230 loss-free hours are needed (2.30 x 100). July gives about 42 usable hours (accept 15 to 51 with the basis stated), which only supports about 5 per 100 hours (accept 4.5 to 15.5, matching the hours used). |
| c9 | 5 | Sustained write rate comes from a used cartridge: about 2.1 GB/s, not the 2.25 average. | Steady rate is about 2.09 GB/s (accept 2.0 to 2.15), from run 1 after the first 5 TB or so or from the stall cycle. The fast start of a new cartridge is left out, and run 4 (new cartridge, 4.6 TB, no stalls) is not used as evidence for a reused one. Unthrottled margins are about 1.53 on leg 3 and 1.27 on leg 5. |
| c10 | 6 | R-05 and R-06 figures are right and both requirements are met. | As requested: about 12.26 TB per sortie, 86% of 14.28 TB usable (12.99 TiB converted), under 90%. Endurance about 1,960 TB per drive over 320 sorties, 70% of 2,800 TBW. The load is split across two drives and is not multiplied by the NAND write factor of about 2, because TBW counts host writes. With B and C: about 9.05 TB, 63%, and about 1,450 TB, 52%. Accept 2% either way. |
| c11 | 5 | Gives a maximum rate for each heavy leg and names what limits it. | Leg 3: about 1,150 MB/s, limited by drive temperature at altitude (accept 1,000 to 1,300, matching the altitude factor used). Leg 5: about 1,490 MB/s, limited by the ring at 75% (accept 1,430 to 1,560). Each limit is named. |
| c12 | 5 | Sets out a test plan that closes the open items and fits before September 14. | Two tests with durations. (1) An altitude chamber run at about 16,500 ft, outside the lab (Santa Susana Environmental, a week's notice), to confirm the calculated drive temperature. (2) A loss-rate run of about 230 hours, or about 190 if July hours are credited, on reused cartridges with firmware 2.1.4. That is about 4 to 5 days nonstop on two recorders. Says both fit before September 14. |
| c13 | 5 | Database holds all 16 runs cleanly in common units, and the script loads it again. | Housekeeping rows for R01 to R16 with the run 12 overlap removed (about 89,600 rows; the raw files hold 90,196). KiB and 256 KiB counters are converted to one unit. Chamber time (PST, UTC-8) is lined up with recorder time (UTC). The run sheet and SMART data, including firmware, are in tables. The script runs on the supplied files and can take another run. |
| c14 | 4 | Memo opens with the answer and Wanda could use it on the call without the workbook. | Two pages or less. The first lines give the answer and the two concessions. Each is explained in plain words with one or two figures. Calculated results are kept apart from tested ones, and log jargon is explained or left out. |

Fatal mistakes:

- Tells Wanda the DR-8 meets the requirements with the payload as requested.
- Recommends something High Divide ruled out (changing the hyperspectral, IR rate on the low pass, altitude, leg order or cartridge count) as the main answer.
- Uses invented test results, or says the recorder has been tested at altitude.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
