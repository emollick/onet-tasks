# Mark artifacts on a home EEG recording

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Neurodiagnostic Technologists](../README.md) › everyday assignment for O\*NET task 17429

> **O\*NET task:** Indicate artifacts or interferences derived from sources outside of the brain, such as poor electrode contact or patient movement, on electroneurodiagnostic recordings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review 44 clips from a 48-hour home EEG, mark every artifact on the recording, and log which detector flags were artifact and which need the physician. |
|:---|:---|
| Employer (invented) | Kirkwood Home EEG, LLC, Atlanta, GA |
| To hand over | Annotated EDF+ recording and Excel clip log |
| Time a person needs from scratch | **3.5 hours** (three estimates: 3, 3.5, 3.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Pam Smith  
> **From:** Leticia Abernathy  
> **Fri 5/15/2026, 11:50 am**  
> **Re: KH26-0417, Paul Mason, 48-hour ambulatory**
>
> Pam,
>
> Handing you this one. I'm out the door to the Decatur hookup and then in with the billing people, and I won't get back to it. Scott pruned it this morning: 44 clips, just under 10 minutes of tracing. Nobody has marked anything yet.
>
> I need the artifact marked on the recording so Dr. Mensah can read it Monday at 1. The detector went off on everything, as usual, and he doesn't want to work out for himself which ones are the toothbrush.
>
> Go through all 44 clips. Put the marks in the file the way our key says (rev 4, attached), with onset, duration and electrodes. Fill in the clip log as you go, one row per clip, plus the electrode problems box. The diary and Scott's hookup sheet will explain a good bit of what you see. Where a clip isn't artifact, log it for Dr. Mensah and leave the tracing alone. He'll do his own read, so no write-up from you.
>
> Please don't filter, cut or re-reference the file. Same signals in, same signals out, just with your marks added.
>
> Back to me, in the study folder:
>
> 1. `KH26-0417_pruned_MARKED.edf`, the EDF+ with your marks in it
> 2. `KH26-0417_clip_log.xlsx`, the F-12 filled in
>
> In the folder now: the pruned file (zipped, the portal choked on it), the clip index with file times and clock times, hookup sheet, diary, key, blank F-12.
>
> Sorry to dump and run. Thank you!!
>
> Leticia  
> Kirkwood Home EEG  
> leticia@kirkwoodhome-eeg.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Clip\_log\_F-12\_blank.xlsx](inputs/Clip_log_F-12_blank.xlsx) · Excel workbook, 8 KB
- [KH26-0417\_clip\_index.csv](inputs/KH26-0417_clip_index.csv) · CSV table, 2 KB
- [KH26-0417\_diary.pdf](inputs/KH26-0417_diary.pdf) · PDF, 4 KB
- [KH26-0417\_hookup\_sheet.pdf](inputs/KH26-0417_hookup_sheet.pdf) · PDF, 4 KB
- [KH26-0417\_pruned.zip](inputs/KH26-0417_pruned.zip) · ZIP archive, 2.5 MB
- [Marking\_key\_rev4.docx](inputs/Marking_key_rev4.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KH26-0417\_clip\_log.xlsx](output/KH26-0417_clip_log.xlsx) · Excel workbook, 12 KB
- [KH26-0417\_pruned\_MARKED.edf](output/KH26-0417_pruned_MARKED.edf) · EDF file, 5.2 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Leticia,
>
> KH26-0417 is marked, and the log is filled in for all 44 clips. There are 71 artifact marks in the EDF+. I compared it with Scott's file: the header, every signal sample and all the original annotations are unchanged. I haven't opened it in your review software, so please open it there once before Monday.
>
> **For Dr. Mensah to look at first**
> - **Clips 28 and 39:** both have rhythmic activity at F7/T3/A1 that doesn't look like artifact.
>     - Clip 28 is the button Grace pressed on Wednesday at 3:38 pm. The activity starts about 8 seconds before the press.
>     - Clip 39 is Thursday at 3:41 am, when she says he moved around and mumbled.
>     - I marked only the muscle, the movement and one blink in these clips. The activity itself is logged but not marked.
> - **Other flags that weren't artifact:** clips 11, 12, 14, 16, 32, 35, 36, 37 and 41. Times and electrodes are in the log.
>
> **Detector count:** of the 31 spike and seizure flags, 21 were artifact and 10 go to the reader. The toothbrush is clips 8 and 33. The three button presses are logged READER, per the key.
>
> **Electrode problems**
> - **T4:** bad from clip 20 to 26, popping first and then off the scalp. It is clean from clip 27, after Scott re-glued it.
> - **O2:** bad from clip 40 to the end and not fixed. Scott found the cup lifted at takedown.
>
> **Judgment calls**
> - **Walking the dog (clip 4):** I put P for readable because the occipital rhythm shows through. Slow activity can't be judged there.
> - **Electrodes listed:** I named the ones that clearly carry each artifact. Fainter spread isn't listed.
> - **No ART? marks:** nothing was doubtful enough to need one.
> - **Sweat, breathing and roving eyes (clips 15, 38, 10):** these are small at LFF 1 Hz. Lower the LFF to see them.
>
> **Please check:** I entered Pam Smith as "Marked by" and Fri 5/15/2026 as the date marked. Change the date if it should be different. I also set the log to print on two landscape pages.
>
> Both are in the output folder:
> - KH26-0417_pruned_MARKED.edf
> - KH26-0417_clip_log.xlsx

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

- **Nothing**. The brain signals are unchanged, the marks follow the office key and match the tracing, and all 44 log rows are filled in. Possible brain activity, including two seizure-like stretches, is left unmarked and pointed out to the doctor.
- **Nothing** (counts). The recording's signals are unchanged, and the marks follow the office key and fit the tracing where checked. Possible seizure activity is left unmarked and pointed out to the doctor. The log covers all 44 clips.
- **Nothing**. The brain-wave signals are unchanged, all original labels remain, and interference is marked as the office key asks. Possible seizures and spikes are left unmarked and logged for the doctor. The log covers all 44 clips.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 44 clips are logged and the artifact is marked at the right times and electrodes, with the recording itself unchanged. Possible brain activity, including two seizure-like runs, is left unmarked and pointed out to the doctor. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Marks artifact precisely across all 44 clips while leaving both seizure-like runs and every sharp-looking wave unmarked and logged for the doctor. | Every artifact is marked tightly on an untouched recording, while both seizure-like runs and the left temporal sharp waves are left clear and logged for the doctor. | Every artifact is marked tightly and correctly coded, while both seizure-like runs and the sharp waves are left unmarked and flagged for the doctor. |
| What holds it back | Some log notes are dense, and the form prints very small, so the two most important clips do not stand out. | Some log notes are dense and say slightly more about brain activity than the request needed, and the printed form is small. | Some log notes are dense, and a few marks list fewer electrodes than visibly carry the chewing or muscle. |
| Why this grade | The recording's signals are unchanged, the marks follow the office key and match the tracing, and the log separates toothbrushing from possible brain activity. Most technologists would slip somewhere across 44 clips; no mistake that matters was found here. | All 44 clips are logged, the signals are unchanged, and the marks follow the office key and match the tracing. It separates toothbrushing and loose wires from possible seizures more carefully than most technologists would on a Friday afternoon. | All 44 clips are logged, the recorded signals are unchanged, and the marks follow the office key. It separates artifact from possible brain activity even where they overlap, which busy technologists often get partly wrong. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recording is unchanged apart from the added marks. They match the visible artifacts and follow the office key. All 44 clips are logged, and the two likely seizures are left unmarked and pointed out to the doctor.
- **Nothing** (counts). The recording is unchanged apart from the added marks. The marks follow the office key and fit the tracing in the clips I checked. All 44 clips are logged, and the two seizure-like episodes are left for the doctor.
- **Nothing**. All 44 clips are logged, the interference marks follow the office key and match the tracing, the original signals are untouched, and possible brain activity is left unmarked and flagged for the doctor.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 44 clips are logged, the artifact is marked accurately, and the recording itself is unchanged. The two seizure-like runs and the other possible brain activity are left unmarked and pointed out to the doctor. Nothing was found wrong.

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
| What it does best | Every artifact is marked with tight timing and the right electrodes, while both seizure-like events and the sharp waves are left unmarked and logged for the doctor. | All 71 artifact marks are tightly placed and correctly coded, while the seizure-like and spike-like activity is left unmarked and logged for the reader. | It separates artifact from likely brain activity in all 44 clips, leaves the seizure-like runs unmarked, and keeps every original signal sample unchanged. |
| What holds it back | The marked file was never opened in the review software, and the log's notes are dense and print very small. | The marked file was never opened in the review software, and the log prints very small with dense notes. | The marked file was never opened in review software, and some log notes are dense and print very small. |
| Why this grade | I checked all 44 clips against the tracing. The marks fit, the house key is followed, the signals are unchanged, and likely brain activity is left for the doctor. Most technologists would slip somewhere in this much detail. | The signals are unchanged, all 44 clips are logged, and the marks I plotted fit the tracing. It catches subtle traps, such as harmless heartbeat pickup beside a real flag, which many busy technologists would miss. | All 44 clips are logged, and the marks I checked match the tracing in timing and electrodes. The marking key is followed closely, the recording is untouched, and the doctor is pointed straight to the two important clips. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- EDF integrity: header, all 23 signal channels (sample for sample) and all 84 original annotations match Scott's file. Nothing was filtered, cut or re-referenced.
- EDF+ annotations: every record's annotation block parses cleanly. 71 new marks, matching the count in the message.
- Mark rules: every mark has an onset and duration and uses a code from key rev 4. None crosses a clip boundary, and gaps over 3 s are split (clips 20, 31, 41, 43).
- Clip 1 (biocal) has no added marks, as the key requires.
- Plotted all 44 clips referentially at 1-70 Hz, and clips 10, 15, 18 and 38 again with the low filter opened. The marked artifact is there, at the times and on the electrodes given.
- Automated blink search (Fp1/Fp2 against LIO): every clear blink outside the biocal and movement stretches is marked.
- T4: pops in clips 20-22, 60 Hz in 23-25, lead off in 26, clean in 27. This matches the electrode box and the hookup sheet.
- O2: pops in clips 40, 41 and 43, 60 Hz in 43-44. This matches the electrode box and the 41 kOhm reading at takedown.
- Clips 28 and 39: rhythmic F7/T3/A1 activity measured at about 6 Hz slowing to 3 Hz, at the logged times. It is left unmarked and sent to the reader.
- Left-temporal sharp waves (clips 11, 14, 32, 35, 37, 41) and the sleep waves (12, 16, 36): the logged times match the tracing, and they are correctly unmarked and logged READER.
- Slow artifacts: sweat is largest at Fp1, F8 and Fp2 (clip 15). Breathing is at O1/O2 only, about every 3.7 s (clip 38). Roving eyes are opposite at F7/F8 (clip 10).
- Clip log against EDF marks and clip index: clip number, clock start, trigger, codes and electrodes agree on all 44 rows, in paired order.
- Set off by: 31 detector clips, 21 ART and 10 READER, as the message says. Pushbuttons are READER, and biocal, sample and tech check clips have a dash.
- Sources checked against the diary and hookup sheet: times, events and quotes agree.
- Printed log: two landscape pages, all text readable, no cut-off cells. The blank form's headings are unchanged.

Inspector 2:

- EDF integrity: compared the marked file with the zipped original. The header, all 23 signal channels (every sample) and all 84 original annotations are identical. File size and EDF+C structure are valid, and the timekeeping entries are intact in all 585 records.
- Marks: 71 new ART annotations, matching the message. All have an onset and a duration, use valid rev 4 codes and spacing, and none crosses a clip boundary.
- Plotted all 44 clips at LFF 1 Hz / HFF 70 Hz, plus clips 10, 15 and 38 unfiltered. Each marked blink, chew, talking, brushing, walking, EMG, pop, 60 Hz, lead-off, ECG, pulse, sweat and breathing artifact is present at the marked time and on the named electrodes.
- 60 Hz measured per electrode per clip: it appears only at T4 in clips 23-26, on all electrodes in clip 30, and at O2 in clips 43-44, as marked.
- QRS-locked averaging: ECG pickup at T6/A2 only in clips 13 and 14 (trace at T4), and a pulse wave at T6 only in clip 18, as logged.
- 3-second gap rule: pop and chew gaps in clips 20, 21, 22, 31, 41 and 43 are split or joined correctly, and the clip 25 scratching bursts are correctly joined.
- Clips 28 and 39: rhythmic F7/T3/A1 activity measures about 6/s slowing to about 3/s, with the logged start and end times. It was left unmarked and sent to the reader. Only the muscle, movement and one blink are marked.
- F7/T3 sharp waves (clips 11, 14, 32, 35, 37, 41), midline waves (12, 36) and occipital waves (16) were all left unmarked and logged READER.
- Log against the clip index: all 44 clip numbers, clock times and triggers match. The codes and electrodes in each row match the EDF marks, in the same order.
- Set-off-by counts: 31 detector clips, 21 ART and 10 READER. The three pushbuttons are READER, and biocal, sample and tech check clips have a dash, per the key.
- Electrode box: T4 in clips 20-26 (fixed) and O2 in clips 40-44 (not fixed) agree with the tracing and the hookup sheet.
- Diary and hookup sheet facts quoted in the log and message (times, 41 kOhm, names, DOB, recording times) match the inputs.
- Rendered the log: two landscape pages, no clipped or overlapping text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All 44 clips get a log row. Of the 31 detector clips (SPIKE/SZ DETECT), 21 were set off by artifact (ART): clips 2, 3, 4, 7, 8, 9, 13, 15, 18, 19, 20, 21, 22, 23, 25, 26, 30, 31, 33, 38, 43. The other 10 are READER: clips 11, 12, 14, 16, 32, 35, 36, 37, 39, 41. The 3 pushbuttons (6, 28, 42) are READER by the key's rule; biocal, 8 samples and the tech check get a dash.
   - The work **agrees**
2. READER clips, none of which may be marked as artifact at the flagged activity: left temporal sharp waves with a field, maximal F7/T3 (11, 14, 32, 35, 37, 41); vertex waves and spindles (12); POSTS (16); K-complexes with spindles (36); left temporal rhythmic theta slowing to delta at 3.8-24 s of clip 39. Pushbutton clip 28 holds the same evolving rhythm at 5.5-27 s; only its blink and the muscle over it (14.2-24.5 s) are marked.
   - The work **agrees**
3. Clips with no artifact (NONE, no marks): 11, 12, 16, 17, 34, 35, 36, 37. Clip 17 is N3 slow-wave sleep, not sweat. Clip 1 keeps the hookup labels and gets no ART marks.
   - The work **agrees**
4. Electrode problems: T4, first clip 20, last clip 26: pops (20, 21, 22), then 60 Hz (23, 24, 25), then lead off (26); fixed at the Wed 5/13 13:30 visit and clean in clip 27. O2, first clip 40, last clip 44: pops (40, 41, 43) and 60 Hz (43, 44); not fixed, 41 kOhm and cup lifted at takedown.
   - The work **agrees**
5. Cause ties to diary or tracing: chewing at meals 2, 21, 31; dog walk 4; phone call 7; toothbrushing 8 and 33; reading saccades 9; sweat sway 15; rolling over 19; scratching C4/P4 25; heated recliner 60 Hz on all leads 30; breathing with head on O1/O2 38; shirt over leads 42. ECG at A2/T6 in 13 and 14 locks to the QRS; pulse at T6 in 18 follows each QRS by about 0.24 s.
   - The work **agrees**
6. Full mark list, seconds from clip start (add file\_start\_s from the index for file onset; about half a second either way is fine, as is naming an adjacent electrode that also carries it): 1: biocal, left as is; 2: EYE-B Fp1 Fp2 1.3-1.95s, CHEW T3 T4 F7 F8 2.6-13.4s, EYE-B Fp1 Fp2 11.7-12.35s; 3: EYE-B Fp1 Fp2 2.8-6.85s; 4: EMG T3 T4 F7 F8 0-15s, MOVE ALL 0-15s; 5: EYE-B Fp1 Fp2 2-2.65s, EYE-B Fp1 Fp2 6.7-7.35s; 6: EYE-B Fp1 Fp2 2.9-3.55s, EYE-B Fp1 Fp2 8.8-10.15s, EMG T3 T4 F7 F8 9.4-13.6s, EYE-B Fp1 Fp2 15.6-16.25s; 7: TONG Fp1 Fp2 F7 F8 1.6-13.8s, EMG T3 T4 F7 F8 1.6-13.8s; 8: MOVE F8 T4 Fp2 A2 1.9-13.1s, EMG T3 T4 F7 F8 1.9-13.1s; 9: EYE-L F7 F8 0.75-9.4s; 10: EYE-L F7 F8 0-10s; 11: NONE; 12: NONE; 13: ECG A2 T6 0-10s; 14: ECG A2 T6 0-10s; 15: SWEAT Fp1 Fp2 F7 F8 0-15s; 16: NONE; 17: NONE; 18: PULSE T6 0-15s; 19: EMG T3 T4 F7 F8 2-9.2s, MOVE ALL 2.2-7.8s; 20: POP T4 3-3.5s, POP T4 7.9-8.4s; 21: POP T4 1.1-1.6s, CHEW T3 T4 F7 F8 2.2-15s, EYE-B Fp1 Fp2 5.7-6.35s, POP T4 9.6-12.9s; 22: POP T4 1.8-9.3s, EYE-B Fp1 Fp2 6.6-7.25s; 23: 60HZ T4 0-10s; 24: 60HZ T4 0-10s, EYE-B Fp1 Fp2 1.7-2.35s, EYE-B Fp1 Fp2 7.1-7.75s; 25: 60HZ T4 0-15s, MOVE C4 P4 2.4-10.8s, EYE-B Fp1 Fp2 12.5-13.15s; 26: LEAD T4 0-10s, EYE-B Fp1 Fp2 4.8-5.45s; 27: EYE-B Fp1 Fp2 7-7.65s; 28: EYE-B Fp1 Fp2 1.5-2.15s, EMG T3 T4 F7 F8 14.2-24.5s; 29: EMG Fp1 Fp2 0-10s, EYE-B Fp1 Fp2 4.2-4.85s; 30: 60HZ ALL 0-15s, EYE-B Fp1 Fp2 6-6.65s; 31: CHEW T3 T4 F7 F8 1.8-9.4s, EYE-B Fp1 Fp2 10.7-11.35s, CHEW T3 T4 F7 F8 12.6-15s; 32: EYE-B Fp1 Fp2 1.4-2.05s, EYE-B Fp1 Fp2 8.1-8.75s; 33: MOVE F8 T4 Fp2 A2 2.8-14.1s, EMG T3 T4 F7 F8 2.8-14.1s; 34: NONE; 35: NONE; 36: NONE; 37: NONE; 38: RESP O1 O2 0-15s; 39: EMG T3 T4 F7 F8 24.6-30s, MOVE ALL 25-28.6s; 40: POP O2 6.1-6.6s; 41: POP O2 1.5-2s, POP O2 6.2-7.8s; 42: EYE-B Fp1 Fp2 2.2-2.85s, MOVE ALL 6.2-14.8s, EMG T3 T4 F7 F8 6.2-14.8s, EYE-B Fp1 Fp2 17.4-18.05s; 43: 60HZ O2 0-10s, POP O2 2.2-4.9s, POP O2 8.9-9.4s; 44: 60HZ O2 0-10s, EYE-B Fp1 Fp2 2.7-3.35s, EYE-B Fp1 Fp2 8.6-9.25s
   - The work **agrees**
7. The marked EDF+ keeps all 23 signals, 200 Hz, 585 s and the sample values unchanged, keeps the 84 original annotations, and no ART mark crosses a clip boundary.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
