# Build a decoder for obsolete truck recorders

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › demanding assignment for O\*NET task 21793

> **O\*NET task:** Identify or develop reverse-engineering tools to improve system capabilities or detect vulnerabilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Finish a program that reads memory images from discontinued truck data recorders, document the undocumented format, and decode three trucks including one from a collision. |
|:---|:---|
| Employer (invented) | Sandlake Foodservice Group, Orlando, FL |
| To hand over | Python decoder script, CSV output for three recorder images, and Word format document |
| Time a person needs from scratch | **48 hours** (three estimates: 40, 48, 48) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Choi <ruth.choi@sandlakefoodservice.com>  
> **To:** Vincent Arnold <vincent.arnold@sandlakefoodservice.com>  
> **Cc:** Winona Lynch <winona.lynch@sandlakefoodservice.com>  
> **Date:** Thursday, November 19, 2026, 8:52 AM  
> **Subject:** VR-210 decoder, need by Tuesday 11/24
>
> Vincent,
>
> I need you to finish the decoder for the Marrowby VR-210 truck recorders. Marrowby has closed and FleetView went off on September 30, so we can pull the memory from a recorder but can no longer read it. We have 412 tractors on 3.x firmware and 731 on 4.x, and Claims will keep sending us these.
>
> The first one that matters is SL-5316, the Landstreet Road collision on November 10. Winona has to give the recorder data to the other side. She will work from your CSVs and so will their expert. They will look hardest at the speed, the braking and the clock time in the seconds around the collision.
>
> Otis got partway before he retired. His notes and script are in the folder, along with the images, what we saved from FleetView for two reference trucks, Isabella's drive test, the Marrowby service guide and our output standard, LTS-07.
>
> Please send me:
>
> 1. **vr210_decode.py**. One script that reads any VR-210 image we have, 3.x or 4.x, and writes the LTS-07 files.
> 2. **The LTS-07 CSV files** from your script for all three images: SL-4471, SL-5208 and SL-5316.
> 3. **VR-210_format.docx**. A description of the memory format, complete enough that an examiner at another lab could write their own decoder from it without seeing our code. Say how you established each field, what is still not known, and how you tested the script and what the tests showed. If our output differs from FleetView anywhere, list where and why. Include a short section on SL-5316 covering what a reader of those files needs to know before relying on them.
>
> I don't need a claim report or an opinion on fault. Anna Rice's group handles that.
>
> The images are the working copies. Jeremy has the originals, and the hashes are in the acquisition log.
>
> Thanks,  
> Ruth
>
> Ruth Choi  
> Manager, Digital Forensics Lab, Corporate Risk  
> Sandlake Foodservice Group, Orlando, FL

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LTS-07\_decoder\_output\_standard.docx](inputs/LTS-07_decoder_output_standard.docx) · Word document, 37 KB
- [SL-4471.bin](inputs/SL-4471.bin) · BIN file, 64 KB
- [SL-4471\_viewer\_export.csv](inputs/SL-4471_viewer_export.csv) · CSV table, 184 KB
- [SL-5208.bin](inputs/SL-5208.bin) · BIN file, 128 KB
- [SL-5208\_drive\_test\_2026-09-22.xlsx](inputs/SL-5208_drive_test_2026-09-22.xlsx) · Excel workbook, 6 KB
- [SL-5208\_event5\_viewer\_report.pdf](inputs/SL-5208_event5_viewer_report.pdf) · PDF, 48 KB
- [SL-5208\_viewer\_export.csv](inputs/SL-5208_viewer_export.csv) · CSV table, 373 KB
- [SL-5316.bin](inputs/SL-5316.bin) · BIN file, 128 KB
- [VR-210\_install\_service\_guide\_extract.pdf](inputs/VR-210_install_service_guide_extract.pdf) · PDF, 6 KB
- [VR-210\_working\_notes\_OCrawford.docx](inputs/VR-210_working_notes_OCrawford.docx) · Word document, 38 KB
- [acquisition\_log.xlsx](inputs/acquisition_log.xlsx) · Excel workbook, 6 KB
- [vr210\_parse.py](inputs/vr210_parse.py) · Python code, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [csv/SL-4471\_events.csv](output/csv/SL-4471_events.csv) · CSV table, 15 KB
- [csv/SL-4471\_exceptions.csv](output/csv/SL-4471_exceptions.csv) · CSV table, 1 KB
- [csv/SL-4471\_fixes.csv](output/csv/SL-4471_fixes.csv) · CSV table, 24 KB
- [csv/SL-4471\_periodic.csv](output/csv/SL-4471_periodic.csv) · CSV table, 336 KB
- [csv/SL-5208\_events.csv](output/csv/SL-5208_events.csv) · CSV table, 78 KB
- [csv/SL-5208\_exceptions.csv](output/csv/SL-5208_exceptions.csv) · CSV table, 1 KB
- [csv/SL-5208\_fixes.csv](output/csv/SL-5208_fixes.csv) · CSV table, 24 KB
- [csv/SL-5208\_periodic.csv](output/csv/SL-5208_periodic.csv) · CSV table, 689 KB
- [csv/SL-5316\_events.csv](output/csv/SL-5316_events.csv) · CSV table, 88 KB
- [csv/SL-5316\_exceptions.csv](output/csv/SL-5316_exceptions.csv) · CSV table, 1 KB
- [csv/SL-5316\_fixes.csv](output/csv/SL-5316_fixes.csv) · CSV table, 25 KB
- [csv/SL-5316\_periodic.csv](output/csv/SL-5316_periodic.csv) · CSV table, 931 KB
- [VR-210\_format.docx](output/VR-210_format.docx) · Word document, 130 KB
- [vr210\_decode.py](output/vr210_decode.py) · Python code, 28 KB

VR-210\_format.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="VR-210_format.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="VR-210_format.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ruth,
>
> The decoder is finished and reads all three images. The script, the 12 CSV files and the format document are ready. At FleetView's own rounding, our files match every vehicle value it exported for SL-4471 and SL-5208. Clock times differ, because FleetView's are wrong.
>
> **FleetView clock times are 18 seconds fast.** It shows satellite time without the leap-second correction, and Isabella's drive test confirms this. Our files are corrected and good to about 1 second. FleetView also prints 0.0 mph and brake Off when the recorder had no data, where ours are blank. Any earlier claim that relied on FleetView times or zero speeds may need another look.
>
> **For Winona, on SL-5316** (section 12 of the format document):
> - **Time:** the recorder triggered at 05:47:52.6 EST. That is not necessarily the moment of contact.
> - **Damaged second:** the event samples from 1.0 to 0.06 seconds before the trigger failed their error check, so they are blank. One good record inside the gap shows 37.3 mph with the brake pedal at 66%.
> - **Rebuilt speeds:** the 26 speeds after the gap, from 30.4 down to 14.9 mph, are worked out from a later good record. Each row is marked.
> - **Braking:** the brake switch was reporting a fault on every row with data that day, so it shows "Error". Use the pedal column, which first rises 1.9 seconds before the trigger.
> - **End of data:** vehicle data stops 1.6 seconds after the trigger, at 14.9 mph. The files do not show the truck stopping.
> - **Later session:** the last session in the image has no known date. It fits the yard's jump start, not the collision.
>
> **Not settled:**
> - The collision's trigger code, 5, is not identified. Please don't let anyone label it "Impact".
> - SL-5316 is our only 4.2 recorder. It passes the internal checks, but we have no FleetView data or drive test for that firmware.
> - The script has not been run on an examiner workstation.
>
> Please don't use Otis's script on these. It ignores the error check on 4.x, shows missing speed as zero, and puts November times an hour off plus the 18 seconds.
>
> **Questions for you:**
> 1. Should section 12.3 go to the other side as written? It shows what the damaged second would read if one byte were corrected. The evidence for that correction is strong, but it is a reconstruction, so I kept it out of the CSVs.
> 2. Can Jeremy take a second read of the SL-5316 recorder? It would show whether the bad byte is in the recorder or came from the copy. He should use the technician menu only, because a normal power-up starts a new session and could overwrite data.
>
> Files are in output/:
> - vr210_decode.py
> - VR-210_format.docx
> - csv/ (12 files)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reran cleanly and reproduced all twelve data files exactly. Clock, speed and braking around the collision are handled carefully, damaged data is left blank and marked, and the document states its limits honestly.
- **Nothing** (counts). Rerunning the script reproduced all twelve files exactly. The clock correction is backed by the drive test, damaged and rebuilt collision readings are plainly marked, and the format document is complete enough for another lab.
- **Nothing**. The script reran and reproduced every file exactly. Speeds and corrected times match the old viewer on both reference trucks. Damaged, rebuilt and unknown collision data is clearly marked, and the document is complete enough to rebuild from.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The decoder reads all three recorder images, its files match the old viewer's vehicle readings, and it corrects that viewer's 18-second clock error. Damaged, rebuilt and unknown values around the collision are clearly marked. Checking turned up no mistakes.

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
| What it does best | It decodes all three recorders correctly, catches FleetView's 18-second clock error, and marks exactly which collision readings are damaged, rebuilt or unknown. | It decodes all three recorders correctly and honestly marks which collision speeds are damaged, rebuilt or missing, backed by FleetView and drive-test checks. | It decodes all three recorders correctly and shows exactly which seconds around the collision are measured, rebuilt, damaged or missing. |
| What holds it back | The format document is dense, and it includes a reconstructed damaged second that Ruth must decide whether to disclose. | The format document is dense, and the reconstructed collision second sits in a document that may go to the other side. | The format document is dense, and the reconstructed speeds for the damaged second sit in a document that may go to the other side. |
| Why this grade | The script runs and reproduces the delivered files exactly. It solves what the retired colleague could not, corrects the clock, never passes off missing data as zero, and tells the lawyers plainly what they can rely on. | The script reran cleanly and reproduced every file. It caught the 18-second clock error, the faulty brake switch and the damaged second before the trigger, traps many professionals would miss, and it explains the limits plainly. | The script reruns to identical files and solves everything the retired analyst left open. It catches FleetView's 18-second clock error, the faulty brake switch and the damaged second, and is candid about what remains unknown. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran vr210\_decode.py on all three images: the output is byte-identical to the 12 CSVs handed in, and every SHA-256 and row count in the format document matches.
- Wrote a separate decoder for sectors, both CRCs, sessions and samples: record counts, bad-CRC counts, sector crossings, stale-fix counts and tick rates all match the document.
- Compared SL-4471 and SL-5208 with the FleetView exports: 7,240 rows with vehicle data had no value differences, the only blanks were the 5 rows declared, and every clock time was exactly 18 s apart to the second.
- Compared SL-5208 event 5 with the FleetView PDF report: 120 of 120 samples agree on speed, brake, ABS, pedal and time.
- Recalculated the drive-test comparison: button, brake, pull-away and radar figures match the document and support the 18 s correction and the 1 s tolerance.
- Checked the SL-5316 collision: trigger time 05:47:52.600 EST, local offset, 16 samples per second, the blank damaged block, 26 rebuilt speeds, the brake switch Error state and the end of data at +1.6 s are all right.
- Tested the one-byte repair in section 12.3: BA to BF at 0x006C82 is the only one-byte change that makes the CRC check, and all 16 speeds and pedal values in the table are right.
- Checked the journal and event values at equal ticks: 8, 23 and 13 pairs, all identical.
- Ran my own random-damage test, 45 damaged images with 20 bytes overwritten in each: no wrong values, only blanks with remarks or a blank boot number.
- Tried cut-off and wrong files: each was refused with a clear message.
- Checked the worked-example bytes in the appendix against the images: all five match.
- Checked LTS-07 file names, columns and order, and the remark list in the document: they comply.
- Looked at page images of the document, including Figure 1 and the SL-5316 section: readable, with no overlaps, and the figure matches the CSVs.

Inspector 2:

- Ran vr210\_decode.py on all three images: the 12 CSVs are byte-identical to those handed in, and every SHA-256 and row count in section 9 matches
- Wrote a separate record reader: good and bad CRC counts (2583/2, 5038/3, 5115/4), record types, sector-crossing records (29 and 30), sequence gaps and fix-byte counts all match the document
- Compared periodic files with both FleetView exports: 2,411 and 4,829 rows with vehicle data show 0 differences at FleetView rounding; times all equal after adding 18 s; positions 2,410/2,410 and 4,812/4,812 equal
- Compared SL-5208 event 5 with the FleetView PDF report: 120 of 120 samples equal in speed, brake, ABS and pedal, times within about 0.01 s
- Recomputed the drive test: button, brake, pull-away and radar figures match section 10.3, and the 18 s correction is supported
- Recomputed speed-scale bounds, the 1,380 of 3,644 figure, tick rate (within 22 ppm) and the 44 equal-tick journal/event pairs: all confirmed
- SL-5316 collision: trigger at 05:47:52.600 EST, samples 144-159 blank, 26 rebuilt speeds, journal values at -0.625 s and +1.375 s, brake switch in error state and end of data at +1.625 s all confirmed
- SL-5316 damaged block: tried every one-byte change; only BA to BF at 0x006C82 makes the CRC check, and the section 12.3 table reproduces exactly
- Random damage: 40 runs per image with 20 bytes overwritten each gave no wrong values, only blanks
- Wrong input (Word file, cut-off image, 4.x image of 3.x size) is refused with a clear message
- LTS-07: file names, column order, extra columns to the right of remarks, time formats and row order all conform
- Viewed the rendered page images supplied (14 of 15 pages) including Figure 1: readable, no overlaps, figure agrees with the CSVs
- Checked message.md claims against the files, including its criticisms of Otis's script: all hold

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK: open the CSVs in a spreadsheet and search by seq or sample number. Column names follow LTS-07. Small wording differences in remarks do not matter.
   - The work **agrees**
2. FORMAT. First 4,096 bytes: text block with firmware and asset number. Then 4,096-byte sectors, ordered by the 32-bit number at byte 4. 3.x: 8-byte sector header (VRJ3), records stay inside a sector. 4.x: 16-byte header (VRJ4, number, 16-bit position of first new record at byte 8, two unused 16-bit fields, CRC), and records continue across sectors. Record: A5, type, 16-bit sequence, 32-bit tick, length, payload, CRC. All low byte first. CRC 3.x: CRC-16/CCITT-FALSE from type to end of payload. CRC 4.x: CRC-16/X-25 including the A5.<br>Type 01 power-up: 16-bit counter, reset cause, firmware major and minor. Type 02 time: GPS week modulo 1024 (add 2048), ms of week, fix flag (1 = valid), satellites, latitude and longitude x 1e-7.<br>Type 10 on 4.x (13 bytes): speed /256 km/h; rpm /8; accelerator x 0.4%; brake pedal x 0.4%; status (bits 0-1 brake switch, 2-3 ABS, 4-5 park brake, 6-7 always set); coolant -40 C; distance x 5 m; unknown byte. Type 10 on 3.x as in Otis's notes.<br>Type 20 event start: event number, trigger code, trigger tick, samples before, samples total. 3.x type 21: event, block, count, then 16-bit speed and flags, 4 a second. 4.x type 21 (every fourth block): event, block, count, full 16-bit speed, status, pedal, then for each later sample a signed change in speed (zigzag varint), status, pedal. Type 22: the same, but the first sample is also a change, from the last sample of the block before.<br>Time = last valid fix + tick difference / 1024 (or 1000 on 3.x) - 18 s. Before the first fix in a session, work back from that fix.
   - The work **agrees**
3. VALID RECORD COUNTS (type 01 / 02 / 10 / 20 / 21 / 22): SL-4471 1/161/2413/2/6/0, SL-5208 1/160/4832/5/10/30, SL-5316 2/164/4918/2/8/21.<br>EVENT TRIGGERS (UTC): SL-4471 event 1 hard brake 10:12:00.965, 33.5 mph; event 2 driver button 10:36:55.478, 32.6. SL-5208 event 1 over-speed 13:01:53.762, 71.2; event 2 button 14:29:19.666, 30.3; event 3 hard brake 14:31:18.226, 41.1; event 4 button 14:34:32.785, 0.0; event 5 hard brake 14:36:02.032, 46.9. SL-5316 event 1 button 10:24:43.016, 41.0; event 2 code 5, 10:47:52.600, 30.4 (derived).<br>SL-5316 EVENT 2 (mph, pedal %): -2.000 s 48.5, 0; -1.875 s 48.5, 6; -1.5 s 47.1, 63; -1.0625 s 42.2, 66.8 (last measured before gap); -1.000 to -0.0625 s lost (journal 37.3, 66 at -0.625 s); 0 s 30.4, 66; +0.1875 s 22.6, 66; +0.625 s 20.1, 30; +1.375 s 15.9, 30; +1.5625 s 14.9, 30; from +1.625 s not available. Pedal and switch values in samples 160 to 185 are measured directly; only speed is derived.<br>SL-5316 SESSIONS: 903 (3,236 journal rows, its power-up record was overwritten, so number inferred from 904; blank is acceptable), 904 (1,597 rows), 905 (85 rows, no time). The 911 call at 05:48:31 is 38 s after the corrected trigger and conflicts with nothing.
   - The work **agrees**
4. WRONG-ANSWER FINGERPRINTS: 41.6 mph at t = 0 means speed was carried across the gap. 06:48:10 means FleetView's clock was copied. About 170 mph means 'not available' was treated as a speed after a carried error; 159 to 160 mph means it was treated as a speed directly.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES: interpolating between fixes instead of running forward from the last one (differences of a few ms). Showing journal values in the lost rows if labelled. Keeping extra columns to the right of remarks. Any clear wording for derived, error and not available. Calling the unknown byte probable supply voltage if marked unconfirmed (about 13.9 V running, 12.5 V otherwise).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Clock: the recorder stores GPS time, and FleetView printed it as if it were UTC, 18 s fast. Otis's notes call the time side done because it matches FleetView. The drive test clock and general knowledge of GPS leap seconds show otherwise. The collision is also after daylight time ended, unlike both reference trucks. A professional corrects both and says the output will differ from FleetView on purpose.
- Broken chain: event speeds on 4.x are stored as changes from the sample before. One damaged block (offset 0x6C6D, seq 3672) covers the last second before the trigger, so the next two blocks have no starting value. A professional does not carry the last speed forward. The journal holds an absolute speed at the same tick as sample 182, which re-bases them. The chain then ends at exactly 65535 (not available) in sample 191, the same as the next full block, which confirms it.
- Special values: 4.x stores raw J1939 values, where FFFF or FF means not available and a two-bit switch can be in error. The service guide gives the message numbers but not these codes. FleetView hid them as 0.0 and Off. On SL-5316 that would read as 'brakes off' and 'stopped'.
- Firmware 4.2: the event rate doubled to 16 a second. The service guide only says resolution improved, and no 4.2 reference exists. It must be read from ticks between event blocks (1,024 ticks for 16 samples) or the header's count of 160 samples before the trigger for a 10 s window.
- Undatable session: boot 905 never had a satellite fix and repeats the last stored time. The acquisition log says the yard started the truck on an unrecorded date. A professional leaves the time blank and gives the limits.
- Trigger code 5 was never seen on the reference trucks, and the guide lists triggers in an order that the known codes contradict. Three meanings remain (impact, loss of supply, roll angle). It is reported as unidentified.
- Otis's notes are right for 3.x but wrong on 4.x for tick rate (1/1024 s, not ms), checksum ('perhaps they dropped it') and records lost at sector boundaries (they run on past the next sector's 16-byte header).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | SL-5208 journal (firmware 4.1) is decoded completely and with correct values. | SL-5208\_periodic.csv has 4,832 data rows. Spot checks: seq 20926 = 43.2 mph, 1233 rpm, odometer 96123.9; seq 23423 = 28.1 mph, 1514 rpm; seq 24682 = 0.0 mph, odometer 96175.5. Neighbouring rows with consecutive ticks 2048 apart are 2.000 s apart (tick is 1/1024 s on 4.x). Values within 0.1 mph, 1 rpm, 0.1 mi. |
| c2 | 4 | SL-4471 journal (firmware 3.6) is decoded by the same script with correct values. | SL-4471\_periodic.csv has 2,413 data rows. Seq 48461 = 24.0 mph, 1260 rpm, 412812.4 mi; seq 49105 = 26.2 mph, 1394 rpm; last row seq 51045 = 0.0 mph, 412882.6 mi. Ticks are 1/1000 s on 3.x, rows 4.000 s apart. Seqs 49581 and 50235 are in exceptions, not in the journal file. |
| c3 | 7 | The 4.x checksum is identified and used to reject damaged records. | The format document gives the 4.x check as CRC-16/X-25 (polynomial 1021 reflected, start FFFF, final XOR FFFF) over the whole record from the A5 byte to the end of payload, stored low byte first. The script uses it. SL-5208 exceptions include seqs 22594, 23302 and 25654. Test: in a copy of SL-5208.bin XOR the byte at 0x5C24 with 1 and rerun; seq 25393 must move from the journal to exceptions (4,831 rows). |
| c4 | 7 | SL-5316 journal is complete, including records that cross sectors and those following damaged records. | SL-5316\_periodic.csv has 4,918 rows in time order, seq 64206 to 65535, then 0 to 3788 (the counter rolls over). Exceptions include the damaged records at offsets 0xF31A (seq 65423), 0x1CBD (2868, its length byte is damaged), 0x2150 (2916, a time record), 0x6C6D (3672, event data) and the cut-off last record at 0x7890. Listing the leftover fragment at 0x8010 is welcome, not required. |
| c5 | 11 | The SL-5316 collision trigger carries the correct clock time. | Event 2, t = 0 (sample 160): 2026-11-10T10:47:52.600Z and local 2026-11-10T05:47:52.600-05:00, within 0.05 s. This needs GPS time less 18 leap seconds and Eastern Standard Time, as daylight time ended November 1. The document says FleetView ran 18 s fast; the drive test shows it (button press 10:29:20 on lab clock, 10:29:37 in FleetView). |
| c6 | 9 | The compressed 4.x event data is decoded, at the correct sampling rate for each firmware. | SL-5208 event 5 matches the saved FleetView report: 120 samples, 0.125 s apart, 46.9 mph at t = 0, 36.7 mph at t = +1.000. SL-5316 event 2 has 240 samples, 0.0625 s apart (16 a second on firmware 4.2, not 8), from t = -10.000 at 48.8 mph to t = +4.9375. At t = -2.000 it reads 48.5 mph. |
| c7 | 13 | Speeds after the damaged block in the collision event are correct and marked as reconstructed. | Samples 144 to 159 (t = -1.000 to -0.0625) are lost: no invented speeds or brake values. The journal reading of 37.3 mph at t = -0.625 may be shown if labelled. Samples 160 to 185 hold only changes from the lost block, so they are re-based on the journal reading of 15.9 mph at t = +1.375. Expected: 30.4 mph at t = 0, 22.6 at +0.1875, 20.1 at +0.625, 14.9 at +1.5625. Remarks mark these rows as derived and the SL-5316 section explains it. |
| c8 | 7 | Signals the truck did not send are shown as unavailable, never as zero or a huge number. | In SL-5316, speed is blank from t = +1.625 in event 2 and in the 22 journal rows from 05:47:55.975 to the end of that session (seq 3661 to 3699). Remarks or status say not available. The same holds at each power-up (SL-5208: 3 rows; SL-4471: 2 rows). The document says FleetView printed 0.0 here, so its zero does not prove the truck was stopped. |
| c9 | 7 | Brake switch on SL-5316 is reported as faulty, with pedal position shown to prove braking. | The brake switch is a two-bit J1939 state: 00 off, 01 on, 10 error, 11 not available. SL-5316 reads error throughout while the truck network is live, never 'off'. brake\_pct shows the pedal applied from t = -1.875 s (6%), reaching 63 to 66% by -1.5 s. The SL-5316 section tells the reader that the switch signal cannot be used and the pedal signal shows braking. |
| c10 | 7 | The last SL-5316 session is left without clock times, with the reason given. | Session (boot) 905, 85 journal rows from seq 3701 to 3788, has blank utc and local. Its three time records have no satellite fix and only repeat the last stored time. Remarks or document say the date is unknown: after the collision and before collection on 11/16, consistent with the yard's jump-pack start. Records without a fix are also not used as clock references in other sessions. |
| c11 | 6 | Trigger code 5 and the last journal byte are reported as not established. | trigger\_name for SL-5316 event 2 says unknown or unidentified, code 5. The document explains that only codes 1 (hard brake), 2 (driver button) and 4 (over-speed) are proven, and that these do not follow the order in the service guide. Saying it fits an impact is fine if labelled as inference. The last journal byte is listed as unknown, or as probable supply voltage in 0.1 V steps, unconfirmed. |
| c12 | 7 | The format document is complete enough for a stranger to write a decoder from it. | It covers, for both 3.x and 4.x: sector order and header, including the 4.x field at byte 8 that locates the first record; records running across 4.x sectors; record header; tick rate; checksum; every field of types 01, 02, 10, 20, 21 and 22 with offset, size, scale and special values. It explains the variable-length signed speed changes (zigzag, 7 bits a byte) and that type 21 restarts them. At least one worked example from real bytes. |
| c13 | 5 | Testing is reported with real numbers, against both FleetView and the independent drive test. | Gives row counts compared and the largest differences for both reference trucks, and compares with the lab clock and radar (clock: FleetView is 17 to 19 s ahead; radar: within about 1 mph). Lists the FleetView differences: 18 s fast, zeros for missing signals, 'Off' for missing switches, damaged records dropped silently. States that no FleetView output exists for firmware 4.2. |
| c14 | 3 | Output can be traced to the exact image and script version used. | The script runs on all three images with only the image and folder given, using the standard library, and rerunning it reproduces the CSVs supplied. It opens the image read-only. The image SHA-256 and a script version are written or printed on each run, or recorded in the document for the delivered files. SL-5316 hash begins 7ffbb0646b54. |

Fatal mistakes:

- The script does not run, or does not read SL-5316 at all.
- The SL-5316 event file shows about 41.6 mph at the trigger as a measured speed, with no warning anywhere that data before it was lost.
- Speeds, brake values or times for SL-5316 are made up rather than decoded from the image.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
