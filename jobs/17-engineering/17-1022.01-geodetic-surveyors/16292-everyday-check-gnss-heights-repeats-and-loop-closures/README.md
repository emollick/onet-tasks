# Check GNSS heights, repeats and loop closures

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Geodetic Surveyors](../README.md) › everyday assignment for O\*NET task 16292

> **O\*NET task:** Verify the mathematical correctness of newly collected survey data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check the antenna heights and baseline vectors from a week of GNSS fieldwork, correct the vectors affected by wrong heights, and prepare a clean file for network adjustment. |
|:---|:---|
| Employer (invented) | Agua Salada Water & Power District, Phoenix, AZ |
| To hand over | Excel check workbook and corrected vector CSV |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Yasmin Foster <yfoster@aguasalada-wpd.org>  
> **To:** Kimberly Vargas <kvargas@aguasalada-wpd.org>  
> **Cc:** Dennis Howard; Teresa Dixon  
> **Date:** Tuesday, July 14, 2026, 7:42 AM  
> **Subject:** WV26 - math check on last week's GNSS data
>
> Kimberly,
>
> The West Valley crew finished Friday and Teresa processed the baselines yesterday. Please check the math on all of it before Dennis runs the adjustment Thursday morning.
>
> 1. **Antenna heights.** Recompute all 32 setups from the occupation logs. Compare yours with the crew's abstract and with the heights Teresa entered in processing.
> 2. **Vectors.** Compare the three repeated lines and close loops through the network, using the checks and limits in section 6 of the observation plan. You pick the loops.
> 3. **Corrections.** Where the logs show a wrong height went into processing, correct the vectors it touches. Don't have Teresa reprocess for that. Then rerun the repeats and loops on the corrected set.
>
> If something misses and the logs don't explain it, leave the vector as it is, set Use to N, and tell me which one and why.
>
> I need two files back by end of day Wednesday:
>
> - **WV26_Data_Check.xlsx**, with the height check, the repeated lines, the loops before and after correction, and a list of everything you changed or held out with the reason for each. Keep the formulas live so Dennis can follow the numbers. Put the list of changes on the first sheet, since that is what I'll read.
> - **WV26_Vectors_Checked.csv**, all 24 vectors in the same layout as Teresa's file, header lines included, ready for Dennis to load. Update the heights and slope distances along with the components. Leave the sigmas and correlations alone.
>
> No adjustment and no coordinates at this stage. Dennis will do those from your file.
>
> Attached:
> - WV26_Observation_Plan.pdf
> - WV26_Occupation_Logs.pdf
> - WV26_Antenna_Height_Abstract.xlsx
> - WV26_Vectors_2026-07-13.csv
> - WV26_Stations.csv (approximate positions, for the N/E/U rotation)
>
> Thanks,  
> Yasmin
>
> Yasmin Foster, Geodetic Survey Supervisor  
> Agua Salada Water & Power District

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WV26\_Antenna\_Height\_Abstract.xlsx](inputs/WV26_Antenna_Height_Abstract.xlsx) · Excel workbook, 7 KB
- [WV26\_Observation\_Plan.pdf](inputs/WV26_Observation_Plan.pdf) · PDF, 178 KB
- [WV26\_Occupation\_Logs.pdf](inputs/WV26_Occupation_Logs.pdf) · PDF, 23 KB
- [WV26\_Stations.csv](inputs/WV26_Stations.csv) · CSV table, 2 KB
- [WV26\_Vectors\_2026-07-13.csv](inputs/WV26_Vectors_2026-07-13.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WV26\_Data\_Check.xlsx](output/WV26_Data_Check.xlsx) · Excel workbook, 58 KB
- [WV26\_Vectors\_Checked.csv](output/WV26_Vectors_Checked.csv) · CSV table, 4 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Yasmin,
>
> The checks are done and both files are ready. Four setups went into processing with wrong antenna heights, so I corrected the seven vectors they touch. I held out one vector, V17. The other 16 are unchanged.
>
> **Corrected**
>
> | Setup | Vectors | Height in processing (m) | Checked height (m) | What happened |
> |---|---|---|---|---|
> | JKCB 188B | V04, V05 | 1.4865 | 1.4393 | The abstract lists the slant as the vertical height |
> | CTCA 189A | V08, V09 | 1.6553 | 1.5653 | Digits were transposed going into processing; the abstract is right |
> | SRMC 189B | V10, V11 | 1.4541 | 1.5044 | The "before" slants are 0.100 m short, and the abstract averaged them in |
> | SRCB 191A | V20 | 1.5715 | 1.5664 | The abstract has a digit slip in the slant |
>
> **Held out: V17, SRMC to LUKE, session 190B**
> - **Misclosure:** Both loops that use it miss by 41 to 47 mm in N and 67 to 75 mm in E, against a 20 mm limit. The other vectors in those loops close without it.
> - **Solution:** It is a float solution with a ratio of 1.4.
> - **Logs:** The heights at both ends match the logs. The SRMC log notes a new block wall and palo verde 12 m NW of the mark. That is a likely cause, but it gives me nothing to correct.
> - **Effect on the network:** SRMC and LUKE each keep three other vectors.
>
> **Checks before and after correction**
>
> | Check | Within limits before | Within limits after |
> |---|---|---|
> | Repeated lines | 2 of 3 | 3 of 3 |
> | Loops without V17 | 4 of 11 | 11 of 11 |
> | Loops with V17 | 0 of 2 | 0 of 2 |
>
> Three of the four loops that passed before correction contained a wrong height that cancelled out, because both vectors at the bad setup were in the loop.
>
> **Two corrections to know about**
> - **SRMC 189B is my call.** I rejected the "before" slants because both foot checks (5.11 ft) agree with the "after" set. The loop JKMC-CTMC-SRMC supports this: its U misclosure drops from 47 mm to 4 mm. Please have J. Rice confirm the misreading before Thursday. If he disagrees, V10 and V11 need another look.
> - **SRCB 191A rests on the log alone.** At 5 mm it is too small for the loops to confirm.
>
> The crew's abstract still needs fixing at JKCB 188B, SRMC 189B and SRCB 191A; I did not edit it.
>
> **For Dennis:** the CSV keeps Teresa's layout and header lines, and the sigmas and correlations are untouched. V17 is still in the file with Use = N, so please confirm his software honors that flag when it loads.
>
> Files are in output/:
> - WV26_Data_Check.xlsx
> - WV26_Vectors_Checked.csv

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

- **Nothing**. All four wrong antenna heights were found and correctly fixed, and the one unexplained bad measurement was held out with reasons. My recalculation matches, the formulas are live, and the data file is ready to load.
- **Nothing** (counts). All 32 heights were rechecked, the four wrong ones found and explained, and seven measured lines corrected properly. The one unexplained bad line is held out with reasons. Both files match the request and are ready to load.
- **Nothing**. My own recalculation from the field logs matched all 32 heights and all 24 delivered lines. The four wrong heights are fixed, the one unexplained line is held out with reasons, and the file is ready to load.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work finds all four wrong antenna heights, corrects the seven affected lines properly, and holds out the one unreliable line with clear reasons. The formulas are live, the data file is ready to load, and checking turned up no mistakes.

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
| What it does best | It finds all four wrong antenna heights, including an easily missed 5 mm slip, and corrects exactly the seven vectors they touch. | It finds all four wrong antenna heights, including a 5 mm slip the loops cannot show, and corrects the seven affected vectors properly. | It finds all four wrong antenna heights, including a 5 mm slip too small for the loops to show, and corrects exactly the seven affected vectors. |
| What holds it back | The wide height and vector sheets are small and split across pages when printed, and some table cells are crowded. | The wide height and vector sheets are dense and print small, so tracing one setup across them takes patience. | The workbook is dense, with a very wide height sheet and small print that takes effort to follow across pages. |
| Why this grade | Every height error is traced to its source and corrected properly, the one bad vector is held out with sound reasons, thirteen loops prove the result, and the data file is ready to load. | Every height error is found, explained and corrected, and the one unexplained bad measurement is held out with solid evidence. The data file is ready to load, and the first page tells the supervisor what she asked to know. | Every height error is caught, traced to its source and corrected with the right sign. The one bad vector is held out with solid evidence, and the data file is ready to load. Many professionals would miss something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recomputed all 32 antenna heights and 24 vectors from the logs, and they match. The four height errors are found and correctly fixed, the one bad vector is held out with reasons, and the file is ready to load.
- **Nothing** (counts). All four wrong antenna heights were found and correctly fixed in seven measured lines. The one bad line is held out with reasons. My recalculation matched, and the data file keeps the original layout, ready to load.
- **Nothing**. I recomputed all 32 antenna heights and all 24 measured lines, and they match. The four height errors are correctly fixed, the one unreliable line is held out with reasons, and the data file is ready to load.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work finds all four wrong antenna heights, corrects the seven affected lines properly, and holds out the one unreliable line with sound reasons. The figures hold up when recalculated, the formulas are live, and the data file is ready to load. Nothing is wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Finds all four wrong antenna heights, corrects exactly the seven affected vectors, and proves it with loops that close afterward. | Finds all four wrong antenna heights, traces each to its source, and proves the corrections with live loop and repeat closures. | It finds all four wrong antenna heights, corrects exactly the seven affected vectors properly, and proves it with before-and-after loop closures. |
| What holds it back | The height sheet is very wide and dense, so following one setup across it takes some effort. | The height-check sheet is very wide and dense, so following one setup across it takes some effort. | The height and vector sheets are wide and dense, so they print small and take effort to follow. |
| Why this grade | Every error in the field data was found, explained and corrected properly. The one unexplained bad measurement was held out with solid reasons. The load file is ready, formulas are live, and judgment calls are openly flagged. | Every height error was found and corrected properly, and the one bad measurement was held out with clear evidence. The data file is ready to load, and the judgment calls are flagged openly. Few professionals would be this thorough. | Every wrong height was found and fixed correctly, and the one bad measurement was held out with sound reasons. The file is ready to load, formulas are live, and the judgment calls are openly flagged for confirmation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 32 antenna heights from the logs by script: all agree with the workbook to 0.0001 m. The same four setups come out wrong (JKCB 188B, CTCA 189A, SRMC 189B, SRCB 191A).
- Compared every slant, foot check, antenna number and abstract value in the Heights sheet with the logs and abstract: no transcription errors.
- Applied the section 6 slant limits: only SRMC 189B misses (before 1.458 m, after 1.558 m, foot checks 1.5575 m). Using the after set is supported.
- Recomputed the seven corrected vectors with the up vector at the affected station: components agree within 0.05 mm, slope distances within 0.1 mm, and the sign is right.
- Compared the delivered CSV with Teresa's file: only V04, V05, V08, V09, V10, V11, V20 and the V17 Use flag differ. Headers, sigmas, correlations and CRLF line endings are kept.
- Checked the Vectors sheet 'as delivered' values against the CSV: all 24 rows match.
- Recomputed all 13 loops before and after correction from the two CSVs: N, E and U agree with the Loops sheet. 4 of 11 pass before and 11 of 11 after; both V17 loops miss.
- Checked the repeated lines: 2 of 3 pass before and 3 of 3 after. CTNO-CTCA goes from 95 mm to 5 mm in U.
- Checked loop rules: every vector is used, each loop has at least two sessions and no more than six vectors, and loops plus repeats give rank 13, which is full independent coverage.
- Checked the V17 hold-out: Float, ratio 1.4, heights match the logs, and the SRMC log notes the wall and palo verde. The N and E misses are as stated.
- Read the formulas on each sheet: they are live and correctly referenced, with no error values. The list of changes is on the first sheet.
- Viewed all page images: nothing unreadable or inconsistent with the cell values.
- Checked the message's figures and claims against the files: all hold.

Inspector 2:

- Recomputed all 32 antenna heights from the log PDF with the plan's R and V constants: the same four wrong setups came out (JKCB 188B, CTCA 189A, SRMC 189B, SRCB 191A), with the same checked heights to 0.0001 m.
- Compared the Heights sheet with the sources: every slant, foot check and antenna number matches the logs, and every abstract value matches the abstract.
- Corrected the seven affected vectors independently, checking sign and direction at each end: components, slope distances and heights in the CSV agree to rounding.
- Compared the checked CSV with Teresa's file line by line: only V04, V05, V08, V09, V10, V11, V20 and the V17 Use flag differ. Header lines, sigmas, correlations, layout and line endings are unchanged.
- Recomputed the three repeated lines: 2 of 3 are within limits before correction and 3 of 3 after. CTNO-CTCA goes from 95 mm to 5 mm in U.
- Recomputed all 13 loops before and after correction in N, E, U, total and ppm: all match the sheet to within 0.1 mm. Loops without V17 go from 4 of 11 to 11 of 11; loops with V17 are 0 of 2 both times.
- Checked the loop rules: at least two sessions, at most six vectors, all 24 vectors used, legs join head to tail. Loops plus repeats have rank 13, which is full independent closure for 24 vectors and 12 stations.
- Checked the V17 hold-out: float solution, ratio 1.4, heights match the logs, misses of 41-47 mm N and 67-75 mm E, SRMC log note quoted correctly, and SRMC and LUKE keep three vectors each.
- Recalculated the workbook in LibreOffice: formulas are live, there are no errors, and no value differs from the saved ones. The Vectors sheet agrees with the CSV.
- Checked the message's tables and statements against the files, including the cancelled-error loops and the L01 U drop from 47 mm to 4 mm: all hold.
- Looked at page images of the Changes, Heights, Vectors, Loops and Loop legs sheets: readable, with the list of changes on the first sheet as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Of 32 setups, four have a wrong height in processing; the other 28 agree within 0.001 m. HI = sqrt(S^2-R^2)-V with GP-34 (0.1698, 0.0443) or CR-38 (0.1900, 0.0350); pole setups are 2.000 m.
   - The work **agrees**
2. 188B JKCB: the crew's abstract carried the mean slant 1.4865 as the ARP height, never reduced. Correct HI 1.4393 (CR-38), so 0.0472 m too high. Affects V04 and V05.
   - The work **agrees**
3. 189A CTCA: the abstract is right at 1.5653, but 1.6553 was entered in processing (transposed digits), 0.0900 m too high. Affects V08 and V09. The repeat V09/V23 differs by about 95 mm in U before and 5 mm after correction.
   - The work **agrees**
4. 189B SRMC: the 'before' slants (1.459/1.458/1.457) are 0.100 m low against the 5.11 ft check (1.5575 m) and the 'after' set (1.558). The crew averaged all six to 1.5080. Correct slant 1.5580, HI 1.5044 against 1.4541 used, 0.0503 m too low. Affects V10 and V11.
   - The work **agrees**
5. 191A SRCB: the six slants average 1.6127, not 1.6177 as in the abstract. Correct HI 1.5664 against 1.5715 used, 0.0051 m too high. Affects V20. Too small for the loops to show; found only by recomputing from the log.
   - The work **agrees**
6. Each vector shifts along the ellipsoid normal at the bad setup: add (used minus correct) times the up vector if that station is To, subtract if From. Corrected dX, dY, dZ, slope distance (m): V04 2914.5711, -1250.8311, -88.0633, 3172.8628; V05 890.8862, 2477.0966, 4021.0091, 4806.0587; V08 5980.3364, -2034.4185, 464.8470, 6333.9849; V09 942.7919, 2482.6057, 4043.2459, 4837.3572; V10 3047.1755, -1198.1057, 65.5019, 3274.9086; V11 942.5201, 2447.3474, 3993.9245, 4778.0003; V20 5943.4723, -2456.8291, -50.5328, 6431.4404. Allow about 0.0003 m for rounding.
   - The work **agrees**
7. V17 (190B SRMC-LUKE) is held out: Use = N, components unchanged. It is a float solution, ratio 1.4, RMS 0.031 m. Loop V11+V14-V17 misses by N +47, E -75, U -9 mm after the height correction; both heights check, and V16 and V18 from the same session close. The log notes a new wall and tree blocking SRMC. The other 23 vectors stay Use = Y.
   - The work **agrees**
8. After correction all three repeats and every loop of up to 6 vectors without V17 are within 20 mm N/E and 30 mm U. Sample loops, U before to after in mm: V01+V10-V16 46.5 to -3.8; V04+V13-V20 53.1 to 0.8; V05+V07+V19 34.3 to -12.9; V08+V24-V21 -92.6 to -2.6. Repeats after, N/E/U mm: V03-V12 4.4/2.3/12.8; V06+V15 (opposite directions) -6.6/-4.3/2.9; V09-V23 2.2/2.4/-5.2.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
