# Add a backcross selection command to kaspgrid

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16786

> **O\*NET task:** Develop new software applications or customize existing applications to meet specific scientific project needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Extend a seed company's in-house genotyping script so it ranks backcross cucumber seedlings and produces the breeder's selection workbook for the current batch. |
|:---|:---|
| Employer (invented) | Braddock Bay Seed Co., Rochester, NY |
| To hand over | Updated Python script, project config file, README and Excel selection workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **10 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Randy Baker <randy.baker@braddockbayseed.com>  
> **To:** Ruben Grant <ruben.grant@braddockbayseed.com>  
> **Cc:** Julia Larson <julia.larson@braddockbayseed.com>  
> **Date:** Wednesday, July 15, 2026, 10:12 AM  
> **Subject:** kaspgrid for Julia's cucumber backcross
>
> Hi Ruben,
>
> The genotypes for Julia's BC2F1 cucumbers came back from Cayuga yesterday. She's been doing her backcross selections by hand in a spreadsheet, and with two QTL and 180 plants she's had enough of that. Could you add a command to kaspgrid that goes from the export to the selection workbook she wants? Call it `mabc`.
>
> Her write-up has the rules and the sheets. George's greenhouse list has the mothers, the tray positions and what's died. The rest of the folder is the current script, its README, the v3 panel and the export.
>
> A couple of things from me:
>
> - Keep the project stuff (parents, targets, flanks, cutoffs, how many to pick) in a small config file, not in the code. She has a squash backcross coming in September with other parents, 20 chromosomes and only one target, and I'd like that to be just a new config and a new panel.
> - `grid` and `qc` have to keep working just as they do now. Gloria's nightly job uses both.
> - Keep it one file, with nothing to install beyond pandas and openpyxl.
>
> What I need back:
>
> - the updated `kaspgrid.py`
> - the config file for CU26-041
> - the README with the new command and the config explained
> - the finished workbook for this batch (.xlsx), made by the new command
>
> End of day Friday is fine. Julia transplants Monday morning and will be walking the bench with the picks page, so that's the one that has to be easy to read.
>
> Thanks!  
> Randy
>
> Randy Baker  
> Molecular Breeding, Braddock Bay Seed Co., Rochester, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CU26-041\_greenhouse\_list.xlsx](inputs/CU26-041_greenhouse_list.xlsx) · Excel workbook, 11 KB
- [CU26-041\_results.csv](inputs/CU26-041_results.csv) · CSV table, 1.3 MB
- [CU26-041\_selection\_workbook\_request.docx](inputs/CU26-041_selection_workbook_request.docx) · Word document, 38 KB
- [README.md](inputs/README.md) · text, 2 KB
- [cucumber\_panel\_v3.csv](inputs/cucumber_panel_v3.csv) · CSV table, 4 KB
- [kaspgrid.py](inputs/kaspgrid.py) · Python code, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CU26-041.toml](output/CU26-041.toml) · TOML file, 1 KB
- [CU26-041\_selection.xlsx](output/CU26-041_selection.xlsx) · Excel workbook, 51 KB
- [kaspgrid.py](output/kaspgrid.py) · Python code, 41 KB
- [README.md](output/README.md) · text, 6 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Randy,
>
> `mabc` is in `kaspgrid.py` (now 1.5.0), and the workbook for CU26-041 was made with it. The Picks sheet prints on one landscape page for Julia's clipboard.
>
> **This batch**
>
> | Status | Plants |
> |---|---|
> | Candidate | 37 |
> | No target | 134 |
> | Re-run | 2 |
> | Off-type | 2 |
> | Dead | 5 |
>
> Twelve plants are picked, and 68 of the 92 markers count.
>
> **For Julia before Monday**
> - **Re-test pick 1 (CU26-041-025, T1 C5) at dm5.2.** Both flanks are clean, so its dm5.2 rests on the peak marker alone. The signal sits well inside the het cluster, so I believe it. If it holds, this is the best plant in the batch.
> - **No candidate has more than two clean flanks.** Picks 5 to 12 have one each.
> - **Flanks outrank background, as she asked.** Pick 4 (064) is in at 80.5% P114, while 016 and 082 are out at 92.9% with no clean flanks.
> - **Seven plants were skipped on the way down.** One is under 80% and six are over the limit of four per mother. They are listed under the picks.
> - **She needn't wait for the re-runs (012 and 061).** 012 has no clean flanks, so it can't reach the picks. 061 is clean on both sides of dm5.2, so it most likely doesn't carry it.
> - **P114 reads A:G in all four wells at CsK1_26.72,** and the marker segregates in all five families. It's left out as her rule says, but P114 may not be fixed there.
>
> **Choices her write-up didn't cover**
> - The one or two donor calls treated as no-calls also count toward missing %.
> - Off-types keep their donor calls in the percentages and segments.
> - Exact ties would stay in greenhouse list order; there were none among the candidates.
>
> **Checks**
> - `grid` and `qc` give byte-identical files from the old and new scripts on this export.
> - A separate recalculation from the raw files matched every status, percentage, segment and pick.
> - A made-up squash batch (20 chromosomes, one target) ran with only a new config and panel, plus its own export and greenhouse list.
>
> `mabc` stops with a message if the greenhouse list and export disagree on a plant's DNA well, or if a peak marker can't be used. If George marks more plants dead before Monday, update his list and run it again; the command is in the README.
>
> Files are in output/:
> - kaspgrid.py
> - CU26-041.toml
> - README.md
> - CU26-041_selection.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation matched all 180 plants and the 12 picks. The older commands give identical output, and a one-target trial worked. The blank-well crash only gives an unclear message on faulty input, never a wrong result.
- **Nothing** (counts). An independent recalculation gave the same twelve picks, statuses and percentages. The two older commands give identical output, and the picks page prints clearly. The blank-well crash writes no wrong results and doesn't affect this batch.
- **Nothing**. An independent recalculation matched all 180 plants and the 12 picks. The old commands give identical output, and a one-target, 20-chromosome trial ran with only new files. The blank-well crash doesn't touch this batch.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If a tested plant's DNA well is blank on the greenhouse list, the new command crashes with a raw Python error that doesn't name the plant. The README promises a plain message. This batch has no blank wells, so its workbook is unaffected. *(does not work)*

The verdict: The 12 picks and every plant's status and figures match an independent recalculation, the older commands give unchanged output, and a one-target, 20-chromosome project runs without code changes. The only fault is an unhelpful crash if a DNA well is left blank.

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
| What it does best | Every status, percentage, rank and pick matched my independent recalculation, and the picks page is a clear single landscape sheet ready for the greenhouse. | Every plant's status, flank count and overall recurrent percentage matched an independent recalculation, and the picks fit one clear clipboard page. | Applies every selection rule correctly and gives Julia a clear one-page picks sheet that also explains which higher-ranked plants were skipped and why. |
| What holds it back | A blank DNA well on the greenhouse list crashes the new command with a raw error instead of the plain message the README promises. | A blank DNA well on the greenhouse list crashes the new command with a raw Python error instead of the promised plain message. | A blank DNA well on the greenhouse list crashes the new command with a raw error, though the README promises a plain message. |
| Why this grade | The 12 plants chosen are right under the breeder's rules, the old commands give identical output, and project settings sit in a small, well-explained file. The only fault found does not affect this batch. | The selections are correct, the old commands give identical output, and a one-target config with renamed chromosomes ran without code changes. The picks page is ready for Monday and explains skipped plants. The only flaw doesn't affect this batch. | Rerunning the command reproduced the workbook, and the old commands' output is unchanged. The picks follow the breeder's rules, the page is easy to read, and project settings sit in a config file. Only a harmless rare-case crash was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. An independent recalculation gave the same twelve picks and status counts. The old commands behave identically, and the picks page is clear. Plant 082's unread marker is handled by Julia's own rule and shown in the workbook.
- **Nothing** (the middle answer). Re-running the tool reproduces the workbook, the picks follow Julia's written rules, and the older commands are unchanged. The loose remark about plant 082 doesn't alter the picks, and the workbook shows its missing reading.
- **Nothing**. The picks follow Julia's rules, my recalculated percentages match, the old commands give identical output, and the clipboard page is clear. Plant 082's unread marker is loosely described in the message, but the workbook shows it correctly.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Correct the message: 082 has one unread flanking marker (CsK4\_12.71). Advise re-testing it before Monday, since a clean result makes it pick 5 and pushes out pick 12.
- **10 minutes** (counts). Correct the message: 082 has one unread flanking marker (CsK4\_12.71). Ask for a re-test before Monday, saying a clean result makes it pick 5 and drops 176.
- **10 minutes**. Correct the message: plant 082's right flank at dm4.1 (CsK4\_12.71) gave no reading; recommend re-testing it before Monday, since a clean result makes it pick 5.

### Confirmed mistakes

Mistakes that matter:

1. The message says plant 082 is out because it has no clean flanks. In fact one flanking marker gave no reading. If a re-test showed it clean, 082 would be pick 5, yet the message never suggests re-testing it before Monday. *(reasoning or advice)*

The verdict: The new command follows the breeder's rules exactly, the twelve picks and all figures check out, and the existing commands are unchanged. The one fault is in the message, which treats plant 082 as settled when a failed reading may be hiding a top-five plant.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The new command applies every one of Julia's selection rules correctly, reproduces the delivered workbook exactly, and leaves the existing grid and qc outputs unchanged. | The new command runs cleanly, follows Julia's rules, leaves the nightly commands unchanged, and prints a clear one-page picks sheet for the greenhouse. | The new command reproduces a rule-faithful selection workbook with a clear one-page picks sheet, while the existing commands give identical output. |
| What holds it back | The message says plant 082 has no clean flanks, when one flank gave no reading, and never suggests re-testing it before Monday. | The message says plant 082 has no clean flanks when one flank simply failed to read, so a worthwhile re-test before Monday is missed. | The message says plant 082 has no clean flanks, when one flank simply gave no reading and a re-test could make it pick 5. |
| Why this grade | All four items arrived and work, the twelve picks follow the rules, and the clipboard page is easy to read. One near-miss plant is misdescribed in the message, but the workbook shows its missing reading. | All four files are there and work. The picks follow the written rules, the old commands give identical output, and the next project needs only new settings. One missed re-test suggestion is a small but real loss. | Everything requested is there, runs, and follows the breeder's rules. The picks page is ready for the greenhouse. One overlooked re-test in the message could cost a good plant, but the workbook shows the missing reading. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent recalculation from the raw export, panel and greenhouse list: 68 of 92 markers count; Candidate 37, No target 134, Re-run 2, Off-type 2, Dead 5. All match the workbook.
- All 180 plants compared: status, rank, pick, clean flanks, three percentages, missing % and other chromosomes with donor match. The only difference was percentages for the two off-types, where the README states a different and reasonable convention.
- Donor segments recalculated for all 37 candidates at both QTL: all match.
- Pick order, the 80% floor and the limit of four per mother re-derived: same 12 picks, and the same 7 skipped plants with the same reasons.
- Mother, tray, cell, DNA plate, DNA well, note and flank calls on All plants checked against the greenhouse list and export: no differences.
- Picture sheet: all 37 x 68 cells checked for letter and fill colour, marker order checked, the one-off donor call shows red: no errors.
- Markers sheet: the 24 unused markers, their reasons, parent calls and call rates agree with the raw wells.
- Old and new scripts run for grid and qc: output files identical.
- mabc re-run with the delivered config: cell values on all four sheets identical to the delivered workbook.
- Made-up squash batches (20 chromosomes, named or numbered, one target, two targets on one chromosome, an unusable flank): all ran with only a new config and input files.
- Extra dead plants, a mismatched DNA well and a wrong peak marker: the picks update, or the run stops with a clear message, as the README says.
- Message claims checked: pick 1 signal inside the het cluster, P114 reads A:G in all four wells at CsK1\_26.72, that marker segregates in all five families, no exact ties among candidates, and the remarks on 012, 061, 016, 082 and 064. All true.
- Page images: Picks fits one landscape page and is readable; Picture has no overlaps or cut-off text.

Inspector 2:

- Independent recalculation from the raw export, panel and greenhouse list: all 180 statuses, flanks, clean counts, three percentages, donor segments, missing %, ranks and 12 picks match All plants (0 differences)
- Marker filter: 68 of 92 used, and every call rate matches the Markers sheet; the reasons shown for the 24 unused markers also agree
- Picture sheet: marker order, plant order, codes and fill colours match for all 37 candidates, including the one-off donor call in red
- grid and qc outputs from the old and new scripts are byte-identical on this export
- Re-ran mabc with the submitted config: every cell value equals the submitted workbook
- Two made-up squash batches (20 chromosomes, one target, numeric and Cp names) ran with no code change; the page I rendered (Cp names) fits one landscape page
- Error cases (wrong parent name, unusable peak, unusable flank, too few qualifying plants, an extra dead plant, a blank row in the list) gave sensible stops or warnings
- Message claims checked against the data: status counts, the seven skipped plants, CsK1\_26.72 het in all four P114 wells and segregating in all families, the signal of 025, and the flanks of 012 and 061 all hold; the statement about 082 does not
- Picks page image: one landscape page, readable, nothing cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Markers: 68 of 92 count. The 24 left out are 17 the same in both parents, 3 unplaced (CsKU\_003, CsKU\_008, CsKU\_011), 2 below 80% call rate (CsK2\_11.68 at 63.9%, CsK3\_13.33 at 72.8%) and 2 without clean homozygous parents (CsK1\_26.72, P114 is het; CsK5\_23.65, DM27 never calls).
   - The work **agrees**
2. Plant statuses (180): 5 Dead, 2 Off-type (CU26-041-020 with 9 donor-homozygous calls, -088 with 6), 134 No target, 2 Re-run (-012 and -061), 37 Candidate. Applied in the order in Julia's write-up.
   - The work **agrees**
3. The 12 picks in rank order, with overall recurrent parent %: CU26-041-025 (93.7), CU26-041-075 (89.5), CU26-041-113 (86.4), CU26-041-064 (80.5), CU26-041-121 (90.7), CU26-041-100 (89.9), CU26-041-139 (89.6), CU26-041-048 (88.5), CU26-041-057 (87.0), CU26-041-134 (86.8), CU26-041-059 (84.3), CU26-041-176 (81.1).
   - The work **agrees**
4. Clean flanks: the first 4 picks (-025, -075, -113, -064) have 2 clean flanks and the other 8 have 1. Candidate -043 also has 2 (rank 5) but is under the floor at 75.2%. No candidate has 3 or 4.
   - The work **agrees**
5. Mother cap: CU25-118-52 and CU25-118-19 each reach 4 picks, so -129 and -124 (ranks 12 and 13) and -066, -072, -136, -065 (ranks 15 to 18) are passed over, and the last picks are -059 (rank 14) and -176 (rank 19). Picks per mother: CU25-118-52 4, CU25-118-19 4, CU25-118-23 2, CU25-118-07 1, CU25-118-66 1.
   - The work **agrees**
6. Top plant CU26-041-025: 93.7% overall, 89.7% on chromosomes 4 and 5, 95.3% on the rest; donor segments 33.85 cM at dm4.1 and 6.10 cM at dm5.2; donor still on chromosomes 1, 2 and 3.
   - The work **agrees**
7. CU26-041-047 (2 clean flanks, about 91.6%) would have ranked second but is Dead on the greenhouse list, so it is not a candidate.
   - The work **agrees**
8. grid and qc give output identical to version 1.4.2 (192 wells x 92 markers; 2 markers failed), and mabc runs from a config with one target and any number of chromosomes without code changes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
