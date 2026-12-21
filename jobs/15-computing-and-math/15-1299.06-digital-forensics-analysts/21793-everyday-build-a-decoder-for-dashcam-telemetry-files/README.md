# Build a decoder for dashcam telemetry files

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › everyday assignment for O\*NET task 21793

> **O\*NET task:** Identify or develop reverse-engineering tools to improve system capabilities or detect vulnerabilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out an undocumented fleet-camera file format from test recordings, build a decoding tool, document the format, and decode two clips from a truck crash. |
|:---|:---|
| Employer (invented) | Lakemont Collision Engineering, LLC, Cleveland, OH |
| To hand over | Python decoder, Word format sheet, and folder of decoded CSVs and logs |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ama Woods <awoods@lakemontcollision.com>  
> **To:** Arjun Gordon <agordon@lakemontcollision.com>  
> **Cc:** Sharon Ellis; Carol White  
> **Date:** Friday, October 16, 2026, 8:12 AM  
> **Subject:** FX-20 decoder, job 26-118
>
> Arjun,
>
> We need our own decoder for the Rovecam FX-20. The vendor is gone, and their player gives us GPS and nothing else. It won't open the crash clip at all. The .RVT telemetry file the camera writes beside each video has accelerometer data in it, and Sharon needs that for the box truck job.
>
> Carol bought a used FX-20 on the same firmware and ran it on the bench and down E 55th. Her notes, the three test files and the player's export of the road run are attached. So are the two clips from the truck, the one before the crash and the crash itself. Work the format out from the test files, then build the tool.
>
> Send me:
>
> 1. The decoder, fx20_decode.py. It has to run on any FX-20 file, not just these. We have two more of these cameras coming in from other carriers.
> 2. The format sheet, in Word.
> 3. The decoded output for both truck clips, in a folder called 26-118_decoded.
>
> Follow the bench tool sheet for how it runs, axes, time, column names and what goes in the format sheet. Sharon's workbook reads those columns by name, so don't change them.
>
> The crash clip is damaged. Get what's there, and have the log show what isn't. No opinions on the crash, that's Sharon's end.
>
> I need it Tuesday by noon. Sharon starts her speed work that afternoon.
>
> Ama

Files that came with it ([all of them as text](inputs-as-text.md)):

- [20260917\_064431\_F.RVT](inputs/20260917_064431_F.RVT) · RVT file, 66 KB
- [20260917\_064731\_F.RVT](inputs/20260917_064731_F.RVT) · RVT file, 54 KB
- [20261013\_101240\_F.RVT](inputs/20261013_101240_F.RVT) · RVT file, 66 KB
- [20261013\_103105\_F.RVT](inputs/20261013_103105_F.RVT) · RVT file, 52 KB
- [20261014\_094718\_F.RVT](inputs/20261014_094718_F.RVT) · RVT file, 66 KB
- [20261014\_094718\_F\_viewer.csv](inputs/20261014_094718_F_viewer.csv) · CSV table, 10 KB
- [Bench\_tool\_sheet\_rev4.docx](inputs/Bench_tool_sheet_rev4.docx) · Word document, 38 KB
- [FX20\_bench\_notes.xlsx](inputs/FX20_bench_notes.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_decoded/20260917\_064431\_F\_accel.csv](output/26-118_decoded/20260917_064431_F_accel.csv) · CSV table, 511 KB
- [26-118\_decoded/20260917\_064431\_F\_events.csv](output/26-118_decoded/20260917_064431_F_events.csv) · CSV table, 1 KB
- [26-118\_decoded/20260917\_064431\_F\_gps.csv](output/26-118_decoded/20260917_064431_F_gps.csv) · CSV table, 14 KB
- [26-118\_decoded/20260917\_064431\_F\_log.txt](output/26-118_decoded/20260917_064431_F_log.txt) · text, 2 KB
- [26-118\_decoded/20260917\_064431\_F\_status.csv](output/26-118_decoded/20260917_064431_F_status.csv) · CSV table, 1 KB
- [26-118\_decoded/20260917\_064431\_F\_unknown.csv](output/26-118_decoded/20260917_064431_F_unknown.csv) · CSV table, 1 KB
- [26-118\_decoded/20260917\_064731\_F\_accel.csv](output/26-118_decoded/20260917_064731_F_accel.csv) · CSV table, 411 KB
- [26-118\_decoded/20260917\_064731\_F\_events.csv](output/26-118_decoded/20260917_064731_F_events.csv) · CSV table, 1 KB
- [26-118\_decoded/20260917\_064731\_F\_gps.csv](output/26-118_decoded/20260917_064731_F_gps.csv) · CSV table, 11 KB
- [26-118\_decoded/20260917\_064731\_F\_log.txt](output/26-118_decoded/20260917_064731_F_log.txt) · text, 3 KB
- [26-118\_decoded/20260917\_064731\_F\_status.csv](output/26-118_decoded/20260917_064731_F_status.csv) · CSV table, 1 KB
- [26-118\_decoded/20260917\_064731\_F\_unknown.csv](output/26-118_decoded/20260917_064731_F_unknown.csv) · CSV table, 1 KB
- [fx20\_decode.py](output/fx20_decode.py) · Python code, 29 KB
- [FX20\_format\_sheet.docx](output/FX20_format_sheet.docx) · Word document, 43 KB

FX20\_format\_sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FX20_format_sheet.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FX20_format_sheet.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ama,
>
> The decoder, the format sheet and both truck clips are done. Road-run GPS matches the player's export on all 180 rows, within the player's rounding. The bench positions read 1 g on the right axis and sign. I ran it on Python 3.11 under Linux, not on the bench PC, so run it there once before relying on it.
>
> **Crash clip (20260917_064731_F)**
>
> The clip did not close normally. Everything outside these two stretches passed its checksum:
>
> | Where | Length | What's missing |
> |---|---|---|
> | Offset 15864 | 581 bytes | 80 accelerometer samples (42.000 to 43.580 s) and one GPS row |
> | Offset 55314 to end of file | 46 bytes | Everything after 146.980 s; a full clip runs 180 s |
>
> The first stretch is exactly the size of those missing records, so there is no room in it for a lost event. The impact event is at 128.460 s, well clear of both. The clip before the crash is complete.
>
> **For Sharon, before she starts**
> - **Forward axis at its limit:** X sits at −4 g, the sensor's limit on the HIGH setting, for five samples from 128.480 to 128.560 s. Those rows have `clipped` = 1, and the true values could be larger.
> - **Event value:** the impact event's 3775 is thousandths of a g at the sample that set off the trigger. It is not the peak.
> - **GPS timing:** on the road run, GPS speed trails the accelerometer by about 0.2 s. That is an estimate from one run, and the decoder does not correct it.
> - **Bias:** the bench bias figures in the format sheet are for Carol's camera. The truck camera's bias has not been measured.
>
> **For the next two cameras**
> - **Firmware:** I have only seen 2.14. The tool decodes other versions but flags them in the log, so check that output before using it.
> - **Destroyed header:** the G-sensor range is lost with it, so the tool leaves acceleration out. I added one option for that case, `--range 4` or `--range 8`, set from the camera's menu.
> - **Unidentified record:** the camera writes one 8-byte record a minute that I could not identify. Those are in the unknown files, untouched.
>
> I named the events `save_button`, `impact` and `power_loss`, since the tool sheet doesn't set names. Check that Sharon's workbook accepts them. "Prepared by" and the date on the format sheet are blank for you to fill in.
>
> Files are in output/:
> - fx20_decode.py
> - FX20_format_sheet.docx
> - 26-118_decoded/ (six files per clip)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The tool runs on all five files and reproduces the delivered output exactly. Directions, units and times agree with the bench notes, the damage is clearly logged, and the format sheet covers what the house rules ask for.
- **Nothing** (counts). The tool runs on all five recordings and reproduces the delivered files exactly. Columns, axes and times follow the house rules, the crash clip's damage is fully logged, and the format sheet is complete and candid about its limits.
- **Nothing**. The tool runs, reproduces the delivered files exactly, matches the vendor's GPS export where checked and the bench positions, and recovers the crash clip with its gaps logged. Columns and format sheet follow the house rules.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The decoder reads all five camera files correctly, matches the vendor player's GPS export and the bench tests, and copes with damaged or foreign files. It recovers the crash clip and logs exactly what is missing. The format sheet is accurate; no mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | better |
| What it does best | It recovers all readable accelerometer data from the damaged crash clip, with correct axes and scale, and logs exactly what is missing. | The decoder recovers correctly scaled, correctly signed acceleration from the damaged crash clip and logs exactly what is missing on each side of the damage. | The decoder gets scale, axes, checksum and damage handling right, and its output for both truck clips reproduces exactly when the tool is rerun. |
| What holds it back | The format sheet is dense, and no cover note points Sharon to the clipped crash samples or the possible GPS lag. | The format sheet is dense and terse, and nothing sent with the files tells Ama the main results or cautions up front. | The format sheet is dense, and no short note tells Sharon up front about the 1.6-second gap or the five clipped crash samples. |
| Why this grade | The tool ran cleanly on every file and reproduced the submitted output exactly. It handled extra damage I added, follows the house rules closely, and its format sheet backs each field with test evidence. Few professionals would be this thorough. | I ran the tool on all five files; it reproduced the delivered output exactly. Scale, axes, time and checksums match the bench tests and house rules, damage is fully logged, and the format sheet states its limits honestly. | The tool ran cleanly on all five files, skipped a wrong file politely and followed the house rules. It logs exactly what the damaged crash clip lost, and the format sheet backs each finding with test evidence. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The decoder runs, reproduces the delivered files and matches the player's GPS export. Crash-clip gaps are logged clearly. The folder-check gap needs an unusual command, and even then only adds new files without touching the evidence.
- **Nothing** (counts). The tool reproduces the delivered truck files exactly, follows the house rules, and logs the crash clip's damage clearly. The folder-check gap only matters in an unusual mixed-folder run and cannot alter the original recordings.
- **Nothing**. The decoder reproduces the delivered truck files exactly, reports the crash clip's damage clearly, and follows the office rules. Its one flaw needs an unusual choice of output folder, and even then no evidence file is altered.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The decoder promises never to write into a folder holding a source file, but it checks only the file being decoded. If a batch draws on two folders and one is the output folder, results land beside original evidence. It should check every source folder first. *(does not work)*

The verdict: The decoder reads both truck clips correctly, matches the player's GPS export and the bench tests, and reports the crash clip's damage accurately. Its one flaw is a gap in the safeguard against writing beside source files, which appears only in an unusual multi-folder run.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It decodes every field correctly, checks the results against the player export and bench positions, and accounts for every lost byte in the crash clip. | It decodes the whole format correctly, recovers the damaged crash clip, and states exactly which samples are missing and which hit the sensor's limit. | It recovers everything readable from the damaged crash clip, with correct axes, scale and time, and logs exactly which bytes and samples are missing. |
| What holds it back | The folder safeguard checks only the file being decoded, so a batch drawn from two folders could write results beside original evidence. | The guard against writing beside source files checks one file at a time, so a batch from two folders could put output beside evidence. | The check against writing beside source files looks at one file at a time, so a batch from two folders could put output beside evidence. |
| Why this grade | The tool runs, reproduces the delivered files exactly, and copes with damaged and junk files. The format sheet is complete and honest about unknowns, and the message warns Sharon about sensor limits and timing. The one slip is minor. | I ran the tool and it reproduced every delivered file exactly. It follows the house rules, accounts for all damage, and warns the speed analyst about sensor limits and timing. The only flaw found is a rare, harmless case. | The tool ran cleanly on all five files and reproduced the delivered output exactly. It also coped with a header I destroyed on purpose. The format sheet is complete and honest, and the cover note warns Sharon about the sensor limit. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own parser (header, A5 framing, CRC-16/CCITT-FALSE): record counts, types, damaged stretches and the SHA-256 values all match the logs and Carol's notes.
- Re-ran fx20\_decode.py under Python 3.11 and 3.13: output for both truck clips is byte-for-byte the same as 26-118\_decoded.
- Compared the road run with the viewer CSV: all 180 rows match on time, satellites and the 24 blank rows; largest differences are 0.0000048 deg, 0.0000050 deg, 0.05 mph, 0.5 deg and 0.5 ft, as the format sheet says.
- Averaged the still periods in both bench runs: axes, signs, scale and bias match the section 6 table, and they follow the tool sheet's axis rules.
- Checked the events: times match the notes, and values 1641, 2576 and 3775 equal the vector size at the trigger sample; later samples go higher where the sheet says they do.
- Crash clip: the 581-byte gap equals 8 accelerometer blocks plus 1 GPS row (80 samples, 42.000 to 43.580 s); the 46-byte tail is a cut-off block; X is at -32768 for five samples, 128.480 to 128.560 s.
- GPS lag: my own fit of speed against integrated X acceleration on the road run is best at about 0.2 s, as stated.
- Format sheet: checked the header bytes, worked examples, 4,181-record total, 13 type 06 records, status values and closing counts; all are right. It runs three pages and all page images are legible.
- Stress cases: zeroed header, flipped bits, removed bytes, zero-filled tail, other firmware, range and rate, unknown type and event code, fix code 2, empty and junk files, missing file, folder, wildcards, and output into the source folder. All were decoded, flagged or skipped sensibly and the batch kept running.
- Column names, decimals, time order, blank no-fix rows, UTC anchor and file names match the bench tool sheet; all three deliverables are present.

Inspector 2:

- Wrote an independent parser for all five .RVT files. Record counts, checksums, event records and the crash clip's gap at 15864 to 16444 all match the submission.
- Re-ran fx20\_decode.py on the inputs. All 12 truck clip files came out byte-identical to 26-118\_decoded, and the SHA-256 values match the bench notes.
- Compared Road GPS with the player export: 180 rows, same 24 no-fix rows. Largest differences are 0.0000048/0.0000050 deg, 0.05 mph, 0.5 deg and 0.5 ft, as stated.
- Recalculated gravity means for every bench position. The axes, signs and scale are right at both +/-8 g and +/-4 g, and the section 6 table is correct.
- Checked event values against the vector size at the event sample: 1641, 2576 and 3775 all match. X sits at -4 g for five samples, 128.480 to 128.560 s, as stated.
- Checked the missing data in stretch 1: 8 accelerometer blocks of 69 bytes plus one 29-byte GPS record is 581 bytes, so 80 samples and 1 GPS row is right.
- Checked the GPS lag on the road run: best fit is 0.20 s, as claimed. Display minus UTC is +3.4 s for the exemplar and +372.7 s for the truck, which agrees with the phone checks.
- Checked the format sheet's worked byte examples, offsets, record totals (4,181) and page images. No errors, and nothing unreadable.
- Ran the tool on files with a destroyed header, bit errors, truncation, several damaged areas, new record types and events, other firmware and range, and non-FX-20 or empty files. It handled and logged them sensibly and the batch kept running.
- Ran the tool on source files from two folders with OUTDIR set to one of those folders. It wrote output beside a source file.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Structure (little-endian): 64-byte header, then records of A5 + type(1) + payload length(1) + payload + CRC(2). Header: 'RVT2' @0, u16 header length 64 @4, u16 firmware 0x020E = 2.14 @6, 16-byte serial @8, u32 local display-clock start in seconds since 2000-01-01 @24, u16 accel rate 50 Hz @28, u8 range in g @30, u8 probably GPS rate @31, u16 clip number @32, u8 trigger in 0.1 g @34, zeros, u16 CRC @62. CRC is CRC-16/CCITT-FALSE (poly 1021, init FFFF) over header bytes 0-61, and over type+length+payload in each record.
   - The work **agrees**
2. Type 01 GPS (24 bytes): u32 ms, u32 UTC seconds since 2000-01-01, i32 lat and i32 lon as signed ddmm.mmmmm x 1e5, u16 speed in 0.01 knot, u16 heading 0.01 deg, i16 altitude 0.1 m, u8 fix (0 none, 3 fix), u8 sats. Road run: 180 rows, 156 with fix, 24 without (19 cold start, 5 under the bridge, where stale positions are held). Decode agrees with the viewer export within its rounding (0.00001 deg, 0.05 mph).
   - The work **agrees**
3. Type 02 accelerometer (64 bytes): u32 ms of first sample, then 10 samples 20 ms apart of 3 x i16; scale is header range/32768 g per count (4096 counts/g at 8 g, 8192 at 4 g). Raw order is up, forward, left, so X = raw2, Y = -raw3, Z = -raw1. The bench positions then read about +/-1 g on the right axis, and braking reads negative X.
   - The work **agrees**
4. Other types: 03 event = u32 ms, u8 code (1 save button, 2 G-sensor, 3 power lost), u8 zero, u16 value (resultant of the triggering sample in mg, zero otherwise). 04 status = u32 ms, u16 supply mV, i16 temperature 0.1 C, u8 card percent free, u8 zero. 7F clean close = u32 clip length ms, u32 count of preceding records. 06 = u32 ms + 8 bytes that cannot be identified; goes to the unknown file.
   - The work **agrees**
5. Clip 20260917\_064431\_F: no damage, closes normally, 1,101 records plus the end record: 180 GPS rows (all with fix), 9,000 accel samples, 18 status, 3 unknown, 0 events, 0 clipped. First fix 2026-09-17T10:38:19Z at t 0.657. Display clock minus UTC is -14,027.3 s, which is EDT plus about 6 min 13 s fast.
   - The work **agrees**
6. Clip 20260917\_064731\_F: 146 GPS rows (all with fix), 7,270 accel samples, 15 status, 2 unknown, 1 event, no end record. Damaged stretch at offset 15,864, 581 bytes, next good record at 16,445: no accel samples between t 41.980 and 43.600 and the GPS row near 42.66 is lost. The last 46 bytes (from 55,314) are a cut-off record.
   - The work **agrees**
7. Crash clip event: G-sensor at t 128.460 = 2026-09-17T10:43:26.800Z, value 3775. Five samples from t 128.480 to 128.560 are clipped at X = -4.0 g (the unit was set to HIGH, +/-4 g). GPS speed reads 56.38 mph at t 125.665, 33.99 mph at t 128.663 and about zero from t 131.655. First fix 10:41:19Z at t 0.660.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
