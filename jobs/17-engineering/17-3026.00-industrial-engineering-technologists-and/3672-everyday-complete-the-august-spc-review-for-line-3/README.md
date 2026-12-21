# Complete the August SPC review for Line 3

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 3672

> **O\*NET task:** Compile and evaluate statistical data to determine and maintain quality and reliability of products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a month of beverage can measurements into control charts, capability figures and updated control limits, and fill in the customer's monthly capability form. |
|:---|:---|
| Employer (invented) | Stannard Container Corporation, Jacksonville Can Plant, Jacksonville, FL |
| To hand over | Excel SPC workbook with a one-page summary, and the customer's completed capability form |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 11) |
| Left for a person after the AI | **15 minutes**, so 97.7% of a person's time is saved (three judges: nothing, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ashley Hunter <ashley.hunter@stannardcontainer.com>  
> **To:** Jesse Wagner <jesse.wagner@stannardcontainer.com>  
> **Date:** Tuesday, September 8, 2026, 8:12 AM  
> **Subject:** August SPC for Line 3, plus the Palmetto Ridge form
>
> Hi Jesse,
>
> Hope you got the long weekend off, or most of it. Time for the August review on Line 3. Everything is attached: necker gauge file, Tamika's lab sheet, the line's event log, and our limits and history file. I put QP-07-14 in too so you don't have to go digging for it. We follow it as written.
>
> Two things back from you, please:
>
> 1. The August SPC workbook (.xlsx). I need X-bar and R charts for the five measured characteristics, the list of signals with what the log says about each, and August capability. Then the limits: what August gives, and which ones we replace. Set out the limits that will apply from now on the same way as the sheet in the limits file, because Emily's crew types them into the line screens from that. New ones go live Monday the 14th. Oh, and carry the history table on through August.
>
> 2. Palmetto Ridge's SQ-112, filled in (also .xlsx, their form, please don't rearrange it). It goes to Debra Reid by the 15th. Leave the signature for me. Axial is still on CAR-26-057, if you need the number.
>
> Put a one-page summary at the front of the workbook. Rosemary has it up on the screen at Thursday's quality meeting, and she'll want to see in a minute what was in control, what's capable and what isn't, and what changes on the line. She doesn't need the formulas, but I'd like them live in the sheets behind so I can follow your numbers.
>
> No need to get into fixes for axial, Guadalupe's team has that.
>
> If you can get both to me by end of day tomorrow I'll have time to read them before Thursday.
>
> Thanks so much!  
> Ashley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [L3\_event\_log\_2026-08.xlsx](inputs/L3_event_log_2026-08.xlsx) · Excel workbook, 11 KB
- [L3\_lab\_tests\_2026-08.xlsx](inputs/L3_lab_tests_2026-08.xlsx) · Excel workbook, 13 KB
- [L3\_limits\_and\_history.xlsx](inputs/L3_limits_and_history.xlsx) · Excel workbook, 8 KB
- [L3\_necker\_gauge\_2026-08.csv](inputs/L3_necker_gauge_2026-08.csv) · CSV table, 48 KB
- [Palmetto\_Ridge\_SQ-112\_Line3.xlsx](inputs/Palmetto_Ridge_SQ-112_Line3.xlsx) · Excel workbook, 8 KB
- [QP-07-14\_rev6.pdf](inputs/QP-07-14_rev6.pdf) · PDF, 70 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [L3\_SPC\_2026-08.xlsx](output/L3_SPC_2026-08.xlsx) · Excel workbook, 233 KB
- [Palmetto\_Ridge\_SQ-112\_Line3\_2026-08.xlsx](output/Palmetto_Ridge_SQ-112_Line3_2026-08.xlsx) · Excel workbook, 9 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Ashley,
>
> The August workbook and the Palmetto Ridge SQ-112 are both ready. The form is filled in except for your signature and date.
>
> **August on Line 3**
>
> | | In control? | Cpk | Ppk | 1.33? | Limits from 9/14 |
> |---|---|---|---|---|---|
> | Can height | No, 1 signal | 1.97 | 1.87 | Yes | **New** |
> | Flange width | No, 2 signals | 1.82 | 1.46 | Yes | **New** |
> | Plug diameter | No, 2 signals | 1.89 | 1.90 | Yes | Keep |
> | Axial load | No, 1 signal | 1.23 | 1.20 | **No** | Keep |
> | Dome reversal | Yes | 1.62 | 1.69 | Yes | Keep |
>
> - **Metal exposure:** it meets Palmetto Ridge's limits. The mean was 3.0 mA, and 1 can of 348 was over 25 mA.
> - **Height limits:** these change because R-bar fell 19%. Two August ranges (8/17 and 8/18) would fall just over the new R limit, so an occasional range signal is likely.
> - **Flange limits:** these change because the new flanger heads moved the centre from .0812 to .0838. They use only the 72 samples taken after the 8/19 change.
> - **No cause found:** the 8/6 flange range and the 8/27 low axial average have nothing in the log. Both stay in, per 3.4.
> - **Samples left out:** the two 8/12 samples from the scrapped pallets are out of capability and the new limits for all three gauge dimensions. The 8/9 gauge-fault set is replaced by its re-run, and the incomplete 8/28 set is out.
>
> **Before you send the form**
> 1. Section C tells Debra about the flanger head change, because it caused a run on the chart. I found nothing showing Palmetto Ridge has been told, so you may want to check first.
> 2. I put Jesse Wagner as preparer and 09/08/2026 as the date prepared. Change either if needed.
>
> **Also worth knowing**
> - Flange now runs about .0018 above nominal. Since the change, Cpk is 1.52 and Ppk 1.51, so expect figures nearer those in September.
> - Until Monday, flange averages will keep plotting above the old upper limit on the line screens.
> - I kept the 8/12 17:30 lab sample in, assuming those cans were made after the 16:10 restart.
>
> Emily's crew should type from the "Limits in force" sheet.
>
> Files are in output/:
> - L3_SPC_2026-08.xlsx
> - Palmetto_Ridge_SQ-112_Line3_2026-08.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | 15 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated capability and new limits from the raw readings, and they match. Signals, scrapped product and the customer form follow the procedure. The charts are set up to space samples properly in Excel; one loosely worded summary sentence changes no decision.
- **Nothing** (the middle answer). I recalculated the gauge figures and new limits, and they match. Signals fit the log, and the customer form is complete. The charts' file settings suggest Excel will space samples properly. The loose flange sentence changes nobody's action.
- **15 minutes**. The figures I recalculated, the new limits and the customer form are right and follow the procedure. But six of the ten charts can stack each day's samples on one line, hiding the order a control chart must show.
  - Change the date axis on the six can height, flange and plug charts so each sample gets its own place in time order, then check them in Excel. (15 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. On the six height, flange and plug charts, make the bottom axis treat each sample as a separate label instead of a calendar date, then check the order and labels.
- **15 minutes** (counts). On all six height, flange and plug charts, label the bottom axis by individual sample instead of date, thin out the labels, and check every point stands separately.
- **20 minutes**. On all six height, flange and plug charts, set the bottom axis to one evenly spaced position per sample instead of calendar dates, then check the labels and display.

**Confirmed mistakes**

Mistakes that matter:

1. The can height, flange and plug charts promise one point per sample in time order. When rendered in LibreOffice, each day's samples stack on one vertical line, hiding their order and any runs. Each sample needs its own position; Excel was not tested. *(layout or craft)*

Slips that would do no harm:

1. The summary says flange width will keep plotting above the old upper limit until Monday. Only 39 of the 72 averages since the head change did so; what all 72 did was plot above the old centre line. *(fact or figure)*

The verdict: The signals, capability figures, new limits and customer form are all correct and follow the plant procedure. The weak spot is six of the ten control charts, which can display each day's samples stacked together; one summary sentence about flange width also overstates.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | worse | about the same |
| What it does best | It applies the plant procedure correctly to every awkward sample, so the capability figures, new limits and customer form can be trusted. | It applies the plant procedure's exclusion and limit-replacement rules correctly, so capability, new limits and the customer form all agree and can be traced. | It applies the procedure correctly throughout, so the capability figures, replacement limits and customer form can all be used as they stand. |
| What holds it back | In some viewers the three gauge charts stack each day's samples on one vertical line, which hides their time order. | The three gauge charts can draw each day's samples on one vertical line, which hides the time order a control chart exists to show. | The three gauge charts can stack each day's samples on one vertical line, hiding their order and any runs. |
| Why this grade | The numbers, replaced limits and customer form are right and traceable, and the front page reads in a minute. The chart stacking depends on the viewer, and signals are still flagged and listed. Most professionals would slip somewhere more costly. | The figures, signals, new limits and customer form are right and ready to use, and the front page reads in a minute. Some charts may display badly and need a quick fix, but no conclusion depends on that. | The numbers, excluded samples, signals and new limits follow the company procedure, and the summary reads in a minute. The customer form is ready to sign. Charts that may bunch each day's points keep it from the top grade. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The gauge figures, limits and signals match my recalculation, and the customer form is complete. The charts' file settings give each sample its own position in Excel; the stacked points come from another program's rendering.
- **15 minutes** (counts). The figures I recalculated, the new limits and the customer form are sound. But the control charts, a main item requested, stack each day's samples on one line, so the order of samples cannot be followed.
  - Change the horizontal axis on all ten control charts so each sample has its own position in time order, instead of stacking a day's samples on one line. (15 minutes)
- **15 minutes**. The figures, signals, new limits and customer form match the source data and the plant's procedure. But the control charts, a main item requested, stack each day's samples together, so the sequence cannot be read until fixed.
  - Change the bottom axis on all ten control charts so each sample has its own place in time order, instead of a day's samples stacking on one line. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The control charts are labelled one point per sample in time order, but as rendered every sample from a day sits on one vertical line. Order within a day and the length of a run cannot be read; each sample needs its own position. *(layout or craft)*

The verdict: The signals, capability figures, new control limits and customer form are all correct and follow the plant procedure, with a clear one-page summary. The weak point is the control charts, which stack each day's samples on one line and hide their order.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | worse | worse |
| What it does best | It applies the plant procedure exactly, so signals, capability, new limits and the customer form are correct and agree with each other. | Every capability figure, signal and new limit I recalculated matches the source data and the plant's procedure, including the awkward exclusions. | Capability figures, new limits and sample exclusions follow the plant procedure exactly, with live formulas and a reason given for every sample left out. |
| What holds it back | The control charts can stack a day's samples on one vertical line, hiding the order of points and the length of runs. | The control charts, as rendered, stack each day's samples on one vertical line, so order within a day and runs cannot be read. | The control charts stack each day's samples on one vertical line, so order within a day and run length cannot be read. |
| Why this grade | The numbers, exclusions and limit decisions are right, the summary reads in a minute, and the customer form is ready to sign. The chart spacing may need a quick fix, but the signal list covers what it hides. | The numbers, limits, signal list, one-page summary and customer form are correct and usable as sent. The charts need a quick axis fix, but out-of-limit points are still marked and the tables behind them are right. | The gauge figures I recalculated matched, the new limits are right, and the customer form and one-page summary are ready to use. The charts bunch each day's points together and need a quick fix, though signals still show. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed X-bar, R, R-bar, means, Cp/Cpk/Pp/Ppk for all five characteristics from the raw gauge CSV and lab sheet: all match the Capability sheet, History row and SQ-112
- Re-ran the three signal rules with the limits in force: the same 6 signals, including the 72-sample flange run with 39 averages above the UCL
- Checked sample handling (GF set replaced by its re-run, NR set out, two scrapped 8/12 samples out, 8/22 sample out of the height limits only, flange limits from the 72 samples after the change): follows QP-07-14
- Recomputed the August limits and the 5.3 replacement test: height and flange are replaced and the other three kept, and all rounded values match
- Compared the Gauge data and Lab data sheets with inputs cell by cell: no differences in readings
- Compared the Limits in force and History sheets with the originals: layout kept, and only the height and flange limits changed
- Compared SQ-112 with the blank form: no original text, merges or sizes changed, signature and date left blank, CAR number and hold numbers correct
- Recomputed metal exposure: 348 cans, mean 3.0, max 27.4, 1 can over 25 mA, 0.29%: correct
- Checked the event-log wording, times, HFI and WO numbers in Signals and SQ-112 section C: correct
- Viewed the rendered chart pages for height, flange and plug, and read the chart XML for all ten charts: samples from the same day are stacked on one x position

Inspector 2:

- Rebuilt all samples from the gauge CSV: 173 sets, less the GF set and the NR set, gives 171 charted. Matches the workbook.
- Compared Gauge data and Lab data with the input files: no reading differs.
- Re-ran the signal rules (average outside limits, range above UCL, run of 8 or more) against the August limits: found the same six signals, including the 72-sample flange run with 39 averages above the UCL.
- Checked each signal's cause, time, work order, hold number and product outcome against the event log and lab remarks: all agree.
- Recalculated Cp, Cpk, Pp and Ppk for all five characteristics under 4.1 and 4.2, leaving out only the two scrapped 8/12 samples: all match to two decimals.
- Recalculated the flange before and after figures (97 and 72 samples; after: Cpk 1.52, Ppk 1.51): they match.
- Recalculated metal exposure: 348 cans, mean 3.0, highest 27.4, 1 can over 25 (0.29%). Matches.
- Recalculated the August limits under 5.1 and 5.2 (168, 72, 169, 58 and 58 samples) and the 5.3 replacement tests: replace height and flange, keep the other three. Matches.
- Checked the Limits in force sheet against the original: same cells and columns, correct rounding, correct dates, the three kept rows unchanged.
- Checked the history table: January to July unchanged, August added correctly, axial under 1.33 for the fourth month in a row.
- Recalculated the whole workbook in LibreOffice: no errors and no changed values. Formulas are live.
- Looked at the rendered summary, charts, signals, capability, limits and history pages: readable, with the right points flagged. The summary fits one page.
- Compared SQ-112 with the blank form: layout and printed text unchanged, values match the workbook, CAR-26-057 entered, signature and date left blank.
- Checked the form's statement that all cans gauged after the flanger change were in spec: true.
- Checked the figures and claims in the covering message against the files: they hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Samples: 171 complete necker-gauge samples (use re-run L3-0809-22R instead of the GF set; drop incomplete L3-0828-10) and 58 lab samples. Capability and limits leave out L3-0812-10 and L3-0812-14 for all three gauge dimensions (HFI-26-0412, scrapped), so 169 samples / 845 cans; lab 58 samples / 348 cans.
   - The work **agrees**
2. Six signals against limits in force: can height X-bar high at L3-0822-14 (4.8173; base pad spacing after jam, HFI-26-0431 released); flange range high at L3-0806-18 (0.0101, no cause found); flange run above centre from L3-0819-18 to L3-0831-22, 72 samples (planned flanger head change, WO 88214); plug diameter X-bar low at L3-0812-10 (2.0583) and L3-0812-14 (2.0564) (worn, loose knockouts, HFI-26-0412 scrapped); axial X-bar low at 8/27 05:30 (214.8, no cause found, stays in). Dome reversal: none.
   - The work **agrees**
3. August capability, two-sided: can height mean 4.8126, Cp 2.08, Cpk 1.97, Pp 1.98, Ppk 1.87; flange width mean 0.0822, Cp 1.87, Cpk 1.82, Pp 1.49, Ppk 1.46; plug diameter mean 2.0625, Cp 1.90, Cpk 1.89, Pp 1.91, Ppk 1.90. The height sample of 8/22 14:00 stays in because its product was released.
   - The work **agrees**
4. August capability, one-sided: axial load mean 226.0 lbf, Cpk 1.23, Ppk 1.20, below 1.33, so N on the form with CAR-26-057; dome reversal mean 97.7 psi, Cpk 1.62, Ppk 1.69. All others meet 1.33.
   - The work **agrees**
5. Replace can height limits: R-bar fell about 19% (0.0046 to 0.0037), over the 10% test. New limits from 168 samples: X-bar 4.8125, UCL 4.8147, LCL 4.8104; R-bar 0.0037, R UCL 0.0079, R LCL 0.
   - The work **agrees**
6. Replace flange width limits: centre moved 0.0026, about the full centre-to-UCL distance, over the one-quarter test. New limits from the 72 samples after the 8/19 head change: X-bar 0.0838, UCL 0.0862, LCL 0.0813; R-bar 0.0042, R UCL 0.0089, R LCL 0.
   - The work **agrees**
7. Keep limits in force for plug diameter (R-bar -5%, centre shift 3% of the distance to UCL), axial load (R-bar -1%, shift 7%) and dome reversal (R-bar +5%, shift 5%).
   - The work **agrees**
8. Metal exposure: 348 cans, mean 3.0 mA, highest 27.4 mA, 1 can over 25 mA = 0.29%; meets both customer requirements. No Cpk is calculated.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
