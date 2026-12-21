# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Hypersomnia\_conference\_numbers\_2026-02-26.xlsx

[Open the file](output/Hypersomnia_conference_numbers_2026-02-26.xlsx) · Excel workbook, 1,005 KB

**Sheet: Start here**

| Hypersomnia conference, February 26, 2026: the numbers behind the packet |   |
|---|---|
| HC-2601 to HC-2608. Built from the raw scoring exports, the tech logs and the sleep logs. |   |
| To trace a figure |   |
| 1. Find it by name on Night (everything in the two night tables) or Naps (the nap table). Lead-up averages are on Sleep log. |   |
| 2. Click the cell. Nearly everything is a live formula, and Night has a column saying in words how each figure is worked out. |   |
| 3. To see the rows behind a count, filter the sheet it points to. Example, HC-2604 AHI 1A: Resp events, Study = HC-2604, Counted 1A = 1. |   |
| Sheets |   |
| Summary | The front-page table |
| Night | Night values, all eight side by side |
| Naps | Nap-by-nap values, 40 naps |
| Sleep log | Actigraphy averages and all 112 nights |
| Calls | Where a judgment was made, and what the figure would have been otherwise |
| Tech log | Lights out and lights on for the night studies |
| Resp events | Each apnea and flow drop, what was linked to it, whether it counts |
| Leg movements | Each leg movement, worked through to the PLMS index |
| PSG epochs, PSG events, Nap epochs | The three raw exports, complete and unaltered, with calculated columns to the right (teal headings) |
| Rules used |   |
| What counts | Lights out to lights on from the tech log. Anything outside that, or in wake, is left out of the indices |
| NS epochs | Wake, per the export notes. Only HC-2608, 8 epochs from 05:27 |
| AHI 1A | Apneas, plus flow drops with a linked SpO2 fall of 3 points or more or a linked arousal |
| AHI 1B | Apneas, plus flow drops with a linked SpO2 fall of 4 points or more |
| Linking | DESAT up to 30 s after event end, AR up to 5 s after event end, per the export notes |
| PLMS | AASM series rules: 4 or more movements, 5 to 90 s apart from start to start. Two legs under 5 s apart are one movement. Movements within 0.5 s of a respiratory event are left out |
| Nap latency | Lights out to the first epoch of any sleep. No sleep counts as 20.0 |
| SOREMP | REM 15 min or less after sleep onset, in a nap or at night. The night one counts toward the two |
| Checked |   |
| The night and nap figures were also worked out separately, outside this workbook, from the same exports. The two sets agree. |   |
| The January page (HC-2597) could not be rerun as a test because its raw export is not in the folder. |   |

**Sheet: Summary**

| Front-page table |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every figure here is a link to the Night, Naps or Sleep log sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Age / sex | Usual sleep (actigraphy, night), h:mm | Night sleep, min | Night REM latency, min | AHI 1A | AHI 1B | Mean nap latency, min | Nap SOREMPs | Night SOREMP | SOREMPs, total | PLMS index | Can it be leaned on? | March slot | Usual sleep where the front page quotes a split |
| HC-2601 | 24 F | 6:53:00 | 362 | 74.5 | 2.3204 | 0.9945 | 7.9 | 2 | 0 | 2 | 0.9945 | No | No |   |
| HC-2602 | 35 M | 7:27:00 | 347 | 83 | 2.9395 | 1.2104 | 6.9 | 1 | 0 | 1 | 1.902 | No | A, March 3 to 4 |   |
| HC-2603 | 29 F | 7:07:00 | 338 | 6.5 | 3.3728 | 1.0651 | 9.3 | 1 | 1 | 2 | 24.8521 | Night yes, naps weaker | No |   |
| HC-2604 | 41 F | 7:13:00 | 421.5 | 91 | 18.2206 | 3.8434 | 6.1 | 0 | 0 | 0 | 1.5658 | Night yes, naps not yet | No |   |
| HC-2605 | 32 M | 7:28:00 | 417 | 178.5 | 2.3022 | 1.0072 | 4.1 | 1 | 0 | 1 | 6.0432 | No | B, March 19 to 20 |   |
| HC-2606 | 27 F | 7:22:00 | 408.5 | 13.5 | 3.0845 | 0.8813 | 7.8 | 1 | 1 | 2 | 1.175 | Yes, thin margins | No |   |
| HC-2607 | 26 M | 6:14:00 | 456.5 | 52 | 2.8916 | 0.7886 | 4.9 | 2 | 0 | 2 | 0.6572 | No | No | 4:50 work nights, 9:47 free nights |
| HC-2608 | 30 F | 9:32:00 | 541.5 | 78 | 1.9945 | 0.2216 | 11.4 | 0 | 0 | 0 | 1.7729 | Yes | No | 11:17 on leave nights, naps included |

**Sheet: Night**

| Night study, in the order the figures appear on the patient pages |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Follow a formula into the Tech log, PSG epochs, Resp events, PSG events or Leg movements sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Figure | Unit | HC-2601 | HC-2602 | HC-2603 | HC-2604 | HC-2605 | HC-2606 | HC-2607 | HC-2608 | How it is worked out | Where it comes from |
| First line of the page |   |   |   |   |   |   |   |   |   |   |   |
| Time in bed | min | 500 | 405 | 450 | 470 | 470 | 460 | 475 | 570 | Epochs from lights out to lights on, divided by 2 | Tech log |
| Sleep time | min | 362 | 347 | 338 | 421.5 | 417 | 408.5 | 456.5 | 541.5 | Counted epochs staged N1, N2, N3 or R, divided by 2. NS is treated as wake | PSG epochs |
| Efficiency | % | 72.4 | 85.679 | 75.1111 | 89.6809 | 88.7234 | 88.8043 | 96.1053 | 95 | Sleep time / time in bed | This sheet |
| Epoch of sleep onset | epoch | 297 | 81 | 47 | 47 | 63 | 52 | 46 | 50 | First counted epoch of any sleep stage | PSG epochs |
| Sleep latency | min | 129.5 | 14 | 2.5 | 6.5 | 9 | 11 | 3 | 7 | Lights out to sleep onset | Tech log, this sheet |
| Epoch of first REM | epoch | 446 | 247 | 60 | 229 | 420 | 79 | 150 | 206 | First counted epoch staged R | PSG epochs |
| REM latency | min | 74.5 | 83 | 6.5 | 91 | 178.5 | 13.5 | 52 | 78 | Sleep onset to first REM. 15 min or less is a night SOREMP | This sheet |
| Night SOREMP | 0 / 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | REM latency 15 min or less | This sheet |
| Wake after onset | min | 8.5 | 44 | 109.5 | 42 | 44 | 40.5 | 15.5 | 21.5 | Time in bed, less sleep latency, less sleep time | This sheet |
| Second line of the page |   |   |   |   |   |   |   |   |   |   |   |
| N1 | % of sleep | 4.6961 | 8.5014 | 11.3905 | 6.1684 | 7.0743 | 7.7111 | 3.943 | 4.5245 | Counted epochs staged N1 / sleep time | PSG epochs |
| N2 | % of sleep | 61.326 | 59.6542 | 58.1361 | 62.2776 | 68.9448 | 58.1395 | 50.6024 | 54.0166 | Counted epochs staged N2 / sleep time | PSG epochs |
| N3 | % of sleep | 15.6077 | 11.3833 | 9.0237 | 11.6251 | 15.5875 | 11.7503 | 21.0296 | 19.0212 | Counted epochs staged N3 / sleep time | PSG epochs |
| REM | % of sleep | 18.3702 | 20.4611 | 21.4497 | 19.9288 | 8.3933 | 22.399 | 24.425 | 22.4377 | Counted epochs staged R / sleep time | PSG epochs |
| Arousals | count | 69 | 80 | 133 | 129 | 82 | 103 | 63 | 79 | AR rows in counted sleep. None fell in a wake epoch | PSG events |
| Arousal index | per h | 11.4365 | 13.8329 | 23.6095 | 18.363 | 11.7986 | 15.1285 | 8.2804 | 8.7535 | Arousals / hours of sleep | This sheet |
| Events on 1A | count | 14 | 17 | 19 | 128 | 16 | 21 | 22 | 18 | Apneas, plus flow drops with a linked fall of 3 points or more or a linked arousal | Resp events |
| AHI 1A | per h | 2.3204 | 2.9395 | 3.3728 | 18.2206 | 2.3022 | 3.0845 | 2.8916 | 1.9945 | Events on 1A / hours of sleep | This sheet |
| Events on 1B | count | 6 | 7 | 6 | 27 | 7 | 6 | 6 | 2 | Apneas, plus flow drops with a linked fall of 4 points or more | Resp events |
| AHI 1B | per h | 0.9945 | 1.2104 | 1.0651 | 3.8434 | 1.0072 | 0.8813 | 0.7886 | 0.2216 | Events on 1B / hours of sleep | This sheet |
| Lowest SpO2 | % | 89 | 89 | 89 | 87 | 90 | 88 | 90 | 91 | Lowest spo2\_nadir on a DESAT in counted sleep | PSG events |
| Periodic leg movements | count | 6 | 11 | 140 | 11 | 42 | 8 | 5 | 16 | Movements in runs of 4 or more, 5 to 90 s apart, asleep, clear of respiratory events, two legs under 5 s apart taken as one | Leg movements |
| PLMS index | per h | 0.9945 | 1.902 | 24.8521 | 1.5658 | 6.0432 | 1.175 | 0.6572 | 1.7729 | Periodic leg movements / hours of sleep | This sheet |
| REM and supine AHI (on the page only when AHI 1A is 5 or more: HC-2604) |   |   |   |   |   |   |   |   |   |   |   |
| REM sleep | min | 66.5 | 71 | 72.5 | 84 | 35 | 91.5 | 111.5 | 121.5 | Counted epochs staged R | PSG epochs |
| AHI 1A in REM | per h | 4.5113 | 2.5352 | 4.1379 | 40 | 1.7143 | 1.9672 | 2.1525 | 2.4691 | Events on 1A starting in REM / hours of REM | Resp events |
| AHI 1A in non-REM | per h | 1.8274 | 3.0435 | 3.1638 | 12.8 | 2.356 | 3.4069 | 3.1304 | 1.8571 | Events on 1A starting in N1 to N3 / hours of N1 to N3 | Resp events |
| Supine sleep | min | 98.5 | 115 | 101 | 212 | 156 | 151.5 | 148.5 | 167 | Counted sleep epochs, position S | PSG epochs |
| AHI 1A supine | per h | 3.6548 | 2.087 | 2.9703 | 22.0755 | 1.9231 | 3.5644 | 2.8283 | 2.8743 | Events on 1A starting supine / hours of supine sleep | Resp events |
| AHI 1A off the back | per h | 1.8216 | 3.3621 | 3.5443 | 14.3198 | 2.5287 | 2.8016 | 2.9221 | 1.6021 | Events on 1A starting L or R / hours of sleep L or R | Resp events |
| Events on 1A from arousal alone | count | 5 | 5 | 8 | 67 | 5 | 13 | 10 | 10 | Flow drops counted on 1A with no linked fall of 3 points | Resp events |
| Bold rows are printed on the patient page. Grey rows are steps on the way. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Naps**

| MSLT, nap by nap |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Lights out and lights on are from the tech log. Everything in a teal-headed column is calculated from the Nap epochs sheet. |   |   |   |   |   |   |   |   |   |   |
| Study | Nap | Lights out | Lights on | Slept? | Sleep latency, min | First REM, min from lights out | REM latency, min from sleep onset | SOREMP counted (15 min or less) | Min recorded after sleep onset | Note |
| HC-2601 | 1 | 2026-02-03 08:45 | 2026-02-03 09:02 | yes | 2 | 7.5 | 5.5 | 1 | 15.5 | Inside her usual sleep period (average 3:38 am to 11:06 am) |
| HC-2601 | 2 | 2026-02-03 10:45 | 2026-02-03 11:04 | yes | 3.5 | 11.5 | 8 | 1 | 15.5 | Inside her usual sleep period |
| HC-2601 | 3 | 2026-02-03 12:45 | 2026-02-03 13:09 | yes | 9 | none | none | 0 | 15.5 |   |
| HC-2601 | 4 | 2026-02-03 14:45 | 2026-02-03 15:12 | yes | 12 | none | none | 0 | 15.5 |   |
| HC-2601 | 5 | 2026-02-03 16:45 | 2026-02-03 17:13 | yes | 13 | none | none | 0 | 15.5 |   |
| HC-2601 | Mean / total |   |   |   | 7.9 |   |   | 2 |   |   |
| HC-2602 | 1 | 2026-02-04 07:40 | 2026-02-04 08:01 | yes | 5.5 | none | none | 0 | 15.5 | 72 min after he was unhooked at 06:28 |
| HC-2602 | 2 | 2026-02-04 09:40 | 2026-02-04 09:59 | yes | 4 | 13.5 | 9.5 | 1 | 15.5 |   |
| HC-2602 | 3 | 2026-02-04 11:40 | 2026-02-04 12:04 | yes | 8.5 | none | none | 0 | 15.5 |   |
| HC-2602 | 4 | 2026-02-04 13:40 | 2026-02-04 13:52 | yes | 6 | none | none | 0 | 6.5 | Ended early for the restroom, 6.5 min after sleep onset. A SOREMP cannot be ruled out |
| HC-2602 | 5 | 2026-02-04 15:40 | 2026-02-04 16:06 | yes | 10.5 | none | none | 0 | 15.5 |   |
| HC-2602 | Mean / total |   |   |   | 6.9 |   |   | 1 |   |   |
| HC-2603 | 1 | 2026-02-06 08:00 | 2026-02-06 08:23 | yes | 7.5 | none | none | 0 | 15.5 |   |
| HC-2603 | 2 | 2026-02-06 10:00 | 2026-02-06 10:21 | yes | 6 | 13 | 7 | 1 | 15.5 |   |
| HC-2603 | 3 | 2026-02-06 12:00 | 2026-02-06 12:27 | yes | 11.5 | none | none | 0 | 15.5 |   |
| HC-2603 | 4 | 2026-02-06 14:00 | 2026-02-06 14:24 | yes | 8.5 | none | none | 0 | 15.5 |   |
| HC-2603 | 5 | 2026-02-06 16:00 | 2026-02-06 16:28 | yes | 13 | none | none | 0 | 15.5 |   |
| HC-2603 | Mean / total |   |   |   | 9.3 |   |   | 1 |   |   |
| HC-2604 | 1 | 2026-02-10 08:00 | 2026-02-10 08:20 | yes | 4.5 | none | none | 0 | 15.5 |   |
| HC-2604 | 2 | 2026-02-10 10:00 | 2026-02-10 10:20 | yes | 5 | none | none | 0 | 15.5 |   |
| HC-2604 | 3 | 2026-02-10 12:00 | 2026-02-10 12:22 | yes | 6.5 | none | none | 0 | 15.5 |   |
| HC-2604 | 4 | 2026-02-10 14:00 | 2026-02-10 14:21 | yes | 5.5 | none | none | 0 | 15.5 |   |
| HC-2604 | 5 | 2026-02-10 16:00 | 2026-02-10 16:24 | yes | 9 | none | none | 0 | 15.5 |   |
| HC-2604 | Mean / total |   |   |   | 6.1 |   |   | 0 |   |   |
| HC-2605 | 1 | 2026-02-18 08:15 | 2026-02-18 08:33 | yes | 2.5 | none | none | 0 | 15.5 |   |
| HC-2605 | 2 | 2026-02-18 10:15 | 2026-02-18 10:34 | yes | 4 | none | none | 0 | 15.5 |   |
| HC-2605 | 3 | 2026-02-18 12:15 | 2026-02-18 12:34 | yes | 3.5 | 17 | 13.5 | 1 | 15.5 |   |
| HC-2605 | 4 | 2026-02-18 14:15 | 2026-02-18 14:35 | yes | 4.5 | none | none | 0 | 15.5 |   |
| HC-2605 | 5 | 2026-02-18 16:15 | 2026-02-18 16:36 | yes | 6 | none | none | 0 | 15.5 |   |
| HC-2605 | Mean / total |   |   |   | 4.1 |   |   | 1 |   |   |
| HC-2606 | 1 | 2026-02-12 08:30 | 2026-02-12 08:49 | yes | 3.5 | 15.5 | 12 | 1 | 15.5 |   |
| HC-2606 | 2 | 2026-02-12 10:30 | 2026-02-12 10:51 | yes | 5.5 | none | none | 0 | 15.5 | One N1 epoch, then 4 min awake. Onset taken at that first epoch, per the 2021 protocol |
| HC-2606 | 3 | 2026-02-12 12:30 | 2026-02-12 12:51 | yes | 6 | none | none | 0 | 15.5 |   |
| HC-2606 | 4 | 2026-02-12 14:30 | 2026-02-12 14:54 | yes | 4 | 20.5 | 16.5 | 0 | 20 | Ran over. REM came at 16.5 min, after the point where the nap should have ended. Not counted |
| HC-2606 | 5 | 2026-02-12 16:30 | 2026-02-12 16:50 | no | 20 | none | none | 0 |   | No sleep. Counted as 20.0 |
| HC-2606 | Mean / total |   |   |   | 7.8 |   |   | 1 |   |   |
| HC-2607 | 1 | 2026-02-13 08:00 | 2026-02-13 08:18 | yes | 3 | none | none | 0 | 15.5 |   |
| HC-2607 | 2 | 2026-02-13 10:00 | 2026-02-13 10:18 | yes | 2.5 | 8.5 | 6 | 1 | 15.5 |   |
| HC-2607 | 3 | 2026-02-13 12:00 | 2026-02-13 12:20 | yes | 4.5 | 15.5 | 11 | 1 | 15.5 |   |
| HC-2607 | 4 | 2026-02-13 14:00 | 2026-02-13 14:20 | yes | 5 | none | none | 0 | 15.5 |   |
| HC-2607 | 5 | 2026-02-13 16:00 | 2026-02-13 16:25 | yes | 9.5 | none | none | 0 | 15.5 |   |
| HC-2607 | Mean / total |   |   |   | 4.9 |   |   | 2 |   |   |
| HC-2608 | 1 | 2026-02-19 09:30 | 2026-02-19 09:54 | yes | 9 | none | none | 0 | 15.5 |   |
| HC-2608 | 2 | 2026-02-19 11:30 | 2026-02-19 11:54 | yes | 8.5 | none | none | 0 | 15.5 |   |
| HC-2608 | 3 | 2026-02-19 13:30 | 2026-02-19 13:57 | yes | 12 | none | none | 0 | 15.5 |   |
| HC-2608 | 4 | 2026-02-19 15:30 | 2026-02-19 15:56 | yes | 11 | none | none | 0 | 15.5 |   |
| HC-2608 | 5 | 2026-02-19 17:30 | 2026-02-19 18:02 | yes | 16.5 | none | none | 0 | 15.5 |   |
| HC-2608 | Mean / total |   |   |   | 11.4 |   |   | 0 |   |   |

**Sheet: Sleep log**

| Two-week sleep log and actigraphy |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Averages first, then all 112 nights. Night type is set from the alarm column and the patient notes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Nights | Average night sleep, min | Average with naps, min | Average night sleep, h:mm | Average with naps, h:mm | Average lights out (log) | Average rest start | Average rest end | Earliest rest start | Shortest night, min | Longest night, min |   |   |   |   |
| HC-2601 | 14 | 412.643 | 412.643 | 6:53:00 | 6:53:00 | 03:27 | 03:38 | 11:06 | 03:07 | 317 | 472 |   |   |   |   |
| HC-2602 | 14 | 447 | 447 | 7:27:00 | 7:27:00 | 22:09 | 22:18 | 06:27 | 22:01 | 420 | 488 |   |   |   |   |
| HC-2603 | 14 | 427.143 | 444.643 | 7:07:00 | 7:25:00 | 22:25 | 22:31 | 06:54 | 22:07 | 403 | 443 |   |   |   |   |
| HC-2604 | 14 | 432.786 | 432.786 | 7:13:00 | 7:13:00 | 22:30 | 22:39 | 06:43 | 22:20 | 419 | 449 |   |   |   |   |
| HC-2605 | 14 | 447.714 | 464.143 | 7:28:00 | 7:44:00 | 22:43 | 22:50 | 07:08 | 22:30 | 413 | 476 |   |   |   |   |
| HC-2606 | 14 | 441.857 | 449.357 | 7:22:00 | 7:29:00 | 22:44 | 22:51 | 06:58 | 22:30 | 420 | 473 |   |   |   |   |
| HC-2607 | 14 | 374.429 | 374.429 | 6:14:00 | 6:14:00 | 23:27 | 23:35 | 06:13 | 23:07 | 269 | 599 |   |   |   |   |
| HC-2608 | 14 | 572.143 | 616.857 | 9:32:00 | 10:17:00 | 21:40 | 21:48 | 07:59 | 21:27 | 480 | 641 |   |   |   |   |
| Split averages quoted on the pages |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Split |   |   | Nights | Average, min | Average, h:mm |   |   |   |   |   |   |   |   |   |
| HC-2607 | Work nights (alarm set), night sleep |   |   | 10 | 289.5 | 4:50:00 |   |   |   |   |   |   |   |   |   |
| HC-2607 | Free nights (no alarm), night sleep |   |   | 4 | 586.75 | 9:47:00 |   |   |   |   |   |   |   |   |   |
| HC-2608 | Leave nights with no alarm, night + naps |   |   | 9 | 676.556 | 11:17:00 |   |   |   |   |   |   |   |   |   |
| HC-2608 | All 10 leave nights, alarm night included, night + naps |   |   | 10 | 667.8 | 11:08:00 |   |   |   |   |   |   |   |   |   |
| HC-2608 | Work nights, night + naps |   |   | 4 | 489.5 | 8:10:00 |   |   |   |   |   |   |   |   |   |
| The ICSD-3-TR long-sleep threshold is 660 min in 24 h, averaged over at least 7 days of unrestricted sleep. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Date (noon) | Day | Log: lights out | Log: asleep by | Log: woke for good | Log: alarm? | Log: naps | Acti: rest start | Acti: rest end | Acti: night sleep (min) | Acti: nap sleep (min) | Patient note | Night type | Night + nap (min) | Log lights out, min after noon |
| HC-2601 | 2026-01-19 | Mon | 03:25 | 03:30 | 11:15 | N | - | 03:30 | 11:16 | 431 | 0 |   |   | 431 | 925 |
| HC-2601 | 2026-01-20 | Tue | 03:25 | 03:30 | 09:20 | Y | - | 03:35 | 09:19 | 317 | 0 | seminar 10am |   | 317 | 925 |
| HC-2601 | 2026-01-21 | Wed | 03:45 | 04:10 | 10:55 | N | - | 04:01 | 10:55 | 382 | 0 |   |   | 382 | 945 |
| HC-2601 | 2026-01-22 | Thu | 03:05 | 03:25 | 11:45 | N | - | 03:20 | 11:49 | 468 | 0 |   |   | 468 | 905 |
| HC-2601 | 2026-01-23 | Fri | 03:15 | 03:20 | 11:15 | N | - | 03:22 | 11:16 | 440 | 0 |   |   | 440 | 915 |
| HC-2601 | 2026-01-24 | Sat | 03:20 | 03:35 | 11:30 | N | - | 03:31 | 11:30 | 443 | 0 |   |   | 443 | 920 |
| HC-2601 | 2026-01-25 | Sun | 02:50 | 03:05 | 11:00 | N | - | 03:07 | 11:05 | 438 | 0 |   |   | 438 | 890 |
| HC-2601 | 2026-01-26 | Mon | 03:40 | 03:55 | 11:35 | N | - | 03:51 | 11:33 | 425 | 0 |   |   | 425 | 940 |
| HC-2601 | 2026-01-27 | Tue | 03:10 | 03:20 | 09:15 | Y | - | 03:26 | 09:15 | 324 | 0 | seminar, missed first half |   | 324 | 910 |
| HC-2601 | 2026-01-28 | Wed | 03:55 | 04:05 | 11:45 | N | - | 03:54 | 11:47 | 435 | 0 |   |   | 435 | 955 |
| HC-2601 | 2026-01-29 | Thu | 03:40 | 04:00 | 11:35 | N | - | 03:51 | 11:35 | 427 | 0 |   |   | 427 | 940 |
| HC-2601 | 2026-01-30 | Fri | 03:50 | 04:00 | 11:00 | N | - | 04:03 | 11:02 | 382 | 0 |   |   | 382 | 950 |
| HC-2601 | 2026-01-31 | Sat | 04:00 | 04:10 | 11:10 | N | - | 04:02 | 11:13 | 393 | 0 |   |   | 393 | 960 |
| HC-2601 | 2026-02-01 | Sun | 03:00 | 03:15 | 11:45 | N | - | 03:13 | 11:44 | 472 | 0 |   |   | 472 | 900 |
| HC-2602 | 2026-01-20 | Tue | 21:50 | 22:10 | 06:20 | Y | - | 22:05 | 06:27 | 459 | 0 |   |   | 459 | 590 |
| HC-2602 | 2026-01-21 | Wed | 22:20 | 22:25 | 06:10 | Y | - | 22:25 | 06:14 | 426 | 0 |   |   | 426 | 620 |
| HC-2602 | 2026-01-22 | Thu | 22:20 | 22:30 | 06:10 | Y | - | 22:30 | 06:13 | 420 | 0 |   |   | 420 | 620 |
| HC-2602 | 2026-01-23 | Fri | 22:00 | 22:10 | 06:45 | N | - | 22:04 | 06:46 | 478 | 0 |   |   | 478 | 600 |
| HC-2602 | 2026-01-24 | Sat | 22:15 | 22:35 | 06:55 | N | - | 22:30 | 06:57 | 462 | 0 |   |   | 462 | 615 |
| HC-2602 | 2026-01-25 | Sun | 22:00 | 22:05 | 06:20 | Y | - | 22:05 | 06:27 | 459 | 0 |   |   | 459 | 600 |
| HC-2602 | 2026-01-26 | Mon | 22:05 | 22:25 | 06:10 | Y | - | 22:14 | 06:09 | 436 | 0 |   |   | 436 | 605 |
| HC-2602 | 2026-01-27 | Tue | 22:15 | 22:40 | 06:10 | Y | - | 22:31 | 06:11 | 423 | 0 |   |   | 423 | 615 |
| HC-2602 | 2026-01-28 | Wed | 22:10 | 22:15 | 06:10 | Y | - | 22:14 | 06:10 | 438 | 0 |   |   | 438 | 610 |
| HC-2602 | 2026-01-29 | Thu | 21:50 | 22:00 | 06:15 | Y | - | 22:01 | 06:17 | 451 | 0 |   |   | 451 | 590 |
| HC-2602 | 2026-01-30 | Fri | 22:30 | 22:35 | 06:55 | N | - | 22:36 | 06:57 | 457 | 0 |   |   | 457 | 630 |
| HC-2602 | 2026-01-31 | Sat | 21:55 | 22:05 | 06:55 | N | - | 22:05 | 06:59 | 488 | 0 |   |   | 488 | 595 |
| HC-2602 | 2026-02-01 | Sun | 22:10 | 22:15 | 06:15 | Y | - | 22:18 | 06:16 | 440 | 0 |   |   | 440 | 610 |
| HC-2602 | 2026-02-02 | Mon | 22:30 | 22:35 | 06:10 | Y | - | 22:33 | 06:14 | 421 | 0 |   |   | 421 | 630 |
| HC-2603 | 2026-01-22 | Thu | 21:55 | 22:10 | 06:35 | Y | - | 22:08 | 06:42 | 436 | 0 |   |   | 436 | 595 |
| HC-2603 | 2026-01-23 | Fri | 22:55 | 23:05 | 06:50 | N | 15 min | 22:56 | 06:51 | 403 | 20 |   |   | 423 | 655 |
| HC-2603 | 2026-01-24 | Sat | 22:35 | 22:45 | 06:55 | N | 15 min | 22:41 | 06:59 | 424 | 15 | dozed on train, missed stop |   | 439 | 635 |
| HC-2603 | 2026-01-25 | Sun | 22:35 | 22:40 | 06:45 | Y | 30 min | 22:40 | 06:50 | 415 | 25 |   |   | 440 | 635 |
| HC-2603 | 2026-01-26 | Mon | 22:30 | 22:35 | 07:00 | Y | 30 min | 22:37 | 07:01 | 428 | 30 |   |   | 458 | 630 |
| HC-2603 | 2026-01-27 | Tue | 22:40 | 22:45 | 07:00 | Y | 30 min | 22:39 | 07:01 | 427 | 25 |   |   | 452 | 640 |
| HC-2603 | 2026-01-28 | Wed | 22:10 | 22:15 | 06:45 | Y | - | 22:13 | 06:50 | 437 | 0 | knees went at dinner, laughing |   | 437 | 610 |
| HC-2603 | 2026-01-29 | Thu | 22:45 | 22:50 | 06:55 | Y | \~30 min | 22:42 | 07:00 | 420 | 30 |   |   | 450 | 645 |
| HC-2603 | 2026-01-30 | Fri | 22:40 | 22:50 | 06:55 | N | \~15 min | 22:44 | 06:59 | 419 | 20 |   |   | 439 | 640 |
| HC-2603 | 2026-01-31 | Sat | 22:40 | 23:00 | 06:50 | N | 30 min | 22:52 | 06:56 | 411 | 30 |   |   | 441 | 640 |
| HC-2603 | 2026-02-01 | Sun | 22:00 | 22:10 | 06:45 | Y | \~15 min | 22:14 | 06:49 | 439 | 15 |   |   | 454 | 600 |
| HC-2603 | 2026-02-02 | Mon | 22:00 | 22:20 | 06:50 | Y | \~15 min | 22:15 | 06:50 | 439 | 15 | woke a lot |   | 454 | 600 |

… (72 more rows and more columns in the original file)

**Sheet: Calls**

| Judgment calls, and what each figure would have been otherwise |   |   |   |   |   |
|---|---|---|---|---|---|
| Each call is also noted on the patient page. |   |   |   |   |   |
| Study | Call | Figure used | Value used | Value otherwise | How the other value comes about |
| HC-2601 | Night sleep clears the 6-hour minimum by 2 min. The result is set aside for timing, not for length | Night sleep, min | 362 | 360 | 6-hour minimum |
| HC-2602 | Sleep after lights on (06:05 to 06:28, waiting to be unhooked) is not counted | Night sleep, min | 347 | 362.5 | Whole recording counted. It would look as if the 6-hour minimum had been met |
| HC-2604 | Leg movements within 0.5 s of a respiratory event are left out | PLMS index | 1.5658 | 11.1 | Those movements left in (checked separately, typed value) |
| HC-2604 | AHI quoted on 1A, with 1B beside it | AHI | 18.2206 | 3.8434 | Rule 1B. Under 5, which may matter to a payer |
| HC-2605 | Desk checklist "Yes, 15 days" is not taken as enough for fluoxetine | Days off at the study | 15 | 14 | The desk rule, which this passes. Fluoxetine and its metabolite need five weeks or more. Slot days are below |
| HC-2606 | Nap 4 ran 20 min after sleep onset. REM at 16.5 min is not counted | Nap SOREMPs | 1 | 2 | Nap 4 REM counted |
| HC-2606 | Nap 2 sleep onset is the first N1 epoch, although 4 min of wake followed | Mean nap latency, min | 7.8 | 8.7 | Onset taken where sleep resumed, 10.0 min. The mean would be over 8 |
| HC-2608 | The long-sleep average uses the 9 leave nights with no alarm | Average 24 h sleep, min | 676.556 | 667.8 | All 10 leave nights. Still over 660 |
| HC-2608 | Work nights are kept out of that average | Average 24 h sleep, min | 676.556 | 616.857 | All 14 nights averaged. It would hide the long sleep |
| Days off fluoxetine (HC-2605) |   |   |   |   |   |
| Last dose |   | 2026-02-02 |   |   |   |
| Study night | 15 | 2026-02-17 |   |   |   |
| Slot A | 29 | 2026-03-03 |   |   |   |
| Slot B | 45 | 2026-03-19 |   |   |   |

**Sheet: Tech log**

| Lights out and lights on, night study |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Typed from the tech log PDF. These set which epochs and events count. |   |   |   |   |   |   |   |   |   |
| Study | Age / sex | Location | Amplifier start (first epoch) | Lights out | Lights on | First epoch counted | Last epoch counted | First row on PSG epochs | Rows in export |
| HC-2601 | 24 F | Fort Point, Bed 2 | 2026-02-02 22:31 | 2026-02-02 22:50 | 2026-02-03 07:10 | 38 | 1037 | 5 | 1046 |
| HC-2602 | 35 M | Quincy, Bed 1 | 2026-02-03 22:54 | 2026-02-03 23:20 | 2026-02-04 06:05 | 53 | 862 | 1051 | 908 |
| HC-2603 | 29 F | Woburn, Bed 3 | 2026-02-05 22:14 | 2026-02-05 22:35 | 2026-02-06 06:05 | 42 | 941 | 1959 | 953 |
| HC-2604 | 41 F | Fort Point, Bed 4 | 2026-02-09 22:13 | 2026-02-09 22:30 | 2026-02-10 06:20 | 34 | 973 | 2912 | 981 |
| HC-2605 | 32 M | Framingham, Bed 1 | 2026-02-17 22:18 | 2026-02-17 22:40 | 2026-02-18 06:30 | 45 | 984 | 3893 | 995 |
| HC-2606 | 27 F | Woburn, Bed 1 | 2026-02-11 22:40 | 2026-02-11 22:55 | 2026-02-12 06:35 | 30 | 949 | 4888 | 959 |
| HC-2607 | 26 M | Fort Point, Bed 2 | 2026-02-12 21:55 | 2026-02-12 22:15 | 2026-02-13 06:10 | 40 | 989 | 5847 | 996 |
| HC-2608 | 30 F | Quincy, Bed 2 | 2026-02-18 22:02 | 2026-02-18 22:20 | 2026-02-19 07:50 | 36 | 1175 | 6843 | 1184 |

**Sheet: Resp events**

| Every tagged respiratory event and whether it counts |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DESAT linked if it starts from event start to 30 s after event end. AR linked if it starts from event start to 5 s after event end. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | event\_no | Code | Start, s | End, s | Stage | Position | In sleep | Largest linked SpO2 fall | Linked arousals | Qualifies on 1A | Qualifies on 1B | Counted 1A | Counted 1B |
| HC-2601 | 1 | HYP | 2165.4 | 2187.8 | W | S | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| HC-2601 | 6 | HYP | 3336.5 | 3358 | W | S | 0 | 4 | 0 | 1 | 1 | 0 | 0 |
| HC-2601 | 8 | HYP | 3693.3 | 3705.2 | W | S | 0 | 3 | 0 | 1 | 0 | 0 | 0 |
| HC-2601 | 13 | HYP | 8986.5 | 9003.2 | N1 | L | 1 | 5 | 1 | 1 | 1 | 1 | 1 |
| HC-2601 | 18 | HYP | 10347.5 | 10358.5 | N3 | R | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| HC-2601 | 24 | HYP | 11981.5 | 11993.4 | N2 | R | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| HC-2601 | 30 | HYP | 12658.8 | 12673 | N2 | R | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| HC-2601 | 37 | HYP | 13505.7 | 13519.1 | R | R | 1 | 3 | 1 | 1 | 0 | 1 | 0 |
| HC-2601 | 42 | HYP | 14431.3 | 14445.6 | N1 | R | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| HC-2601 | 49 | OA | 17191.2 | 17204.8 | N3 | L | 1 | 5 | 1 | 1 | 1 | 1 | 1 |
| HC-2601 | 54 | HYP | 17647.1 | 17664.9 | N3 | L | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| HC-2601 | 67 | HYP | 19979.9 | 20002.5 | R | L | 1 | 3 | 0 | 1 | 0 | 1 | 0 |
| HC-2601 | 72 | HYP | 20768.6 | 20784.5 | R | S | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| HC-2601 | 74 | HYP | 20979.8 | 20993 | R | S | 1 | 4 | 1 | 1 | 1 | 1 | 1 |
| HC-2601 | 79 | CA | 22134.1 | 22147.6 | N2 | S | 1 | 6 | 1 | 1 | 1 | 1 | 1 |
| HC-2601 | 86 | HYP | 22589.9 | 22613.7 | N2 | S | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| HC-2601 | 91 | HYP | 23666.4 | 23684.5 | N3 | S | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| HC-2601 | 99 | HYP | 24652.1 | 24667.7 | N2 | R | 1 | 4 | 0 | 1 | 1 | 1 | 1 |
| HC-2601 | 103 | HYP | 26238.2 | 26250.1 | N2 | R | 1 | 4 | 0 | 1 | 1 | 1 | 1 |
| HC-2601 | 109 | HYP | 27170 | 27182.5 | R | R | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| HC-2601 | 114 | HYP | 28288.4 | 28311.1 | R | S | 1 | 3 | 0 | 1 | 0 | 1 | 0 |
| HC-2601 | 124 | HYP | 29814.5 | 29832.4 | N2 | S | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| HC-2602 | 3 | HYP | 1807.2 | 1820.1 | W | S | 0 | 3 | 0 | 1 | 0 | 0 | 0 |
| HC-2602 | 8 | HYP | 2806.3 | 2824.9 | N2 | S | 1 | 2 | 1 | 1 | 0 | 1 | 0 |
| HC-2602 | 12 | HYP | 3101 | 3118.3 | N2 | S | 1 | 4 | 0 | 1 | 1 | 1 | 1 |
| HC-2602 | 14 | HYP | 3497.9 | 3513.1 | N2 | S | 1 | 3 | 0 | 1 | 0 | 1 | 0 |
| HC-2602 | 26 | HYP | 4927.3 | 4947.3 | N3 | S | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| HC-2602 | 39 | HYP | 6023.5 | 6042.8 | N2 | L | 1 | 2 | 1 | 1 | 0 | 1 | 0 |
| HC-2602 | 42 | HYP | 6300.5 | 6318.7 | N2 | L | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| HC-2602 | 43 | CA | 6558.9 | 6575 | N2 | L | 1 | 5 | 1 | 1 | 1 | 1 | 1 |
| HC-2602 | 52 | HYP | 7705.3 | 7721.2 | R | L | 1 | 3 | 1 | 1 | 0 | 1 | 0 |
| HC-2602 | 59 | HYP | 8381.8 | 8395.9 | N1 | L | 1 | 2 | 1 | 1 | 0 | 1 | 0 |
| HC-2602 | 62 | HYP | 8965.6 | 8988.5 | N2 | L | 1 | 3 | 1 | 1 | 0 | 1 | 0 |
| HC-2602 | 76 | HYP | 10234.1 | 10252.7 | N3 | L | 1 | 3 | 0 | 1 | 0 | 1 | 0 |
| HC-2602 | 92 | HYP | 13536.1 | 13556.4 | N2 | R | 1 | 3 | 1 | 1 | 0 | 1 | 0 |
| HC-2602 | 95 | HYP | 13954.1 | 13965.4 | R | R | 1 | 4 | 0 | 1 | 1 | 1 | 1 |
| HC-2602 | 97 | HYP | 15067.2 | 15078.3 | R | R | 1 | 4 | 0 | 1 | 1 | 1 | 1 |
| HC-2602 | 102 | HYP | 15452.5 | 15471.2 | N2 | L | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| HC-2602 | 114 | HYP | 15923.2 | 15938.2 | N1 | L | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| HC-2602 | 118 | HYP | 16160.8 | 16180.8 | N2 | L | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| HC-2602 | 131 | OA | 17879.2 | 17891.4 | N3 | L | 1 | 3 | 0 | 1 | 1 | 1 | 1 |
| HC-2602 | 136 | HYP | 18777 | 18790.5 | N1 | L | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| HC-2602 | 142 | HYP | 20397.7 | 20418.7 | N2 | S | 1 | 4 | 0 | 1 | 1 | 1 | 1 |
| HC-2602 | 148 | HYP | 21326.4 | 21345.5 | W | S | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HC-2602 | 158 | HYP | 24508.3 | 24520.1 | N2 | R | 1 | 4 | 0 | 1 | 1 | 1 | 1 |
| HC-2603 | 27 | HYP | 4379.5 | 4398.8 | N1 | L | 1 | 4 | 0 | 1 | 1 | 1 | 1 |
| HC-2603 | 30 | HYP | 5186.9 | 5198.5 | N2 | L | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| HC-2603 | 138 | HYP | 8521.7 | 8533.2 | N2 | R | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| HC-2603 | 146 | HYP | 9412 | 9434.8 | R | R | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| HC-2603 | 158 | HYP | 11501.8 | 11521.8 | N2 | R | 1 | 5 | 1 | 1 | 1 | 1 | 1 |
| HC-2603 | 164 | HYP | 11869.9 | 11882.3 | N2 | R | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| HC-2603 | 171 | HYP | 12959.6 | 12976.3 | N2 | R | 1 | 3 | 1 | 1 | 0 | 1 | 0 |
| HC-2603 | 176 | HYP | 14017.3 | 14031.5 | N2 | L | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| HC-2603 | 199 | HYP | 14831.4 | 14849.5 | N2 | L | 1 | 2 | 1 | 1 | 0 | 1 | 0 |
| HC-2603 | 209 | HYP | 15442 | 15464 | N2 | L | 1 | 3 | 0 | 1 | 0 | 1 | 0 |
| HC-2603 | 214 | HYP | 15778.9 | 15798.8 | R | L | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| HC-2603 | 217 | OA | 16139.6 | 16161.6 | R | L | 1 | 4 | 1 | 1 | 1 | 1 | 1 |

… (290 more rows in the original file)

**Sheet: Leg movements**

| Every tagged leg movement and whether it ends up in a periodic series |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Work left to right: in sleep, clear of respiratory events, legs merged, interval, series length. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | event\_no | Leg | Start, s | End, s | In sleep | Within 0.5 s of a respiratory event | Usable | Start of last movement before this row, s | New movement (5 s or more after the last) | Interval, s | Place in run | helper: next place | helper: next run length | Movements in this run | Counted in PLMS index |
| HC-2601 | 3 | R | 2480.2 | 2482.5 | 0 | 0 | 0 |   | 0 |   | 0 | 1 | 1 | 0 | 0 |
| HC-2601 | 4 | L | 2482.6 | 2483.4 | 0 | 0 | 0 |   | 0 |   | 0 | 1 | 1 | 0 | 0 |
| HC-2601 | 5 | R | 2941.6 | 2943.1 | 0 | 0 | 0 |   | 0 |   | 0 | 1 | 1 | 0 | 0 |
| HC-2601 | 10 | R | 4026.1 | 4029.1 | 0 | 0 | 0 |   | 0 |   | 0 | 1 | 1 | 0 | 0 |
| HC-2601 | 11 | L | 4028.1 | 4030 | 0 | 0 | 0 |   | 0 |   | 0 | 1 | 1 | 0 | 0 |
| HC-2601 | 12 | L | 6009.4 | 6010.3 | 0 | 0 | 0 |   | 0 |   | 0 | 1 | 1 | 0 | 0 |
| HC-2601 | 56 | R | 17736.7 | 17739.7 | 1 | 0 | 1 |   | 1 |   | 1 | 1 | 2 | 1 | 0 |
| HC-2601 | 57 | L | 17738.3 | 17741.1 | 1 | 0 | 1 | 17736.7 | 0 |   | 1 | 1 | 2 | 0 | 0 |
| HC-2601 | 83 | L | 22502.7 | 22505.6 | 1 | 0 | 1 | 17736.7 | 1 | 4766 | 1 | 2 | 2 | 2 | 0 |
| HC-2601 | 84 | R | 22504.4 | 22508 | 1 | 0 | 1 | 22502.7 | 0 |   | 1 | 2 | 2 | 0 | 0 |
| HC-2601 | 85 | R | 22531.3 | 22533.6 | 1 | 0 | 1 | 22502.7 | 1 | 28.6 | 2 | 1 | 1 | 2 | 0 |
| HC-2601 | 90 | L | 23428.9 | 23430.2 | 1 | 0 | 1 | 22531.3 | 1 | 897.6 | 1 | 1 | 1 | 1 | 0 |
| HC-2601 | 105 | R | 26375.6 | 26378.5 | 1 | 0 | 1 | 23428.9 | 1 | 2946.7 | 1 | 1 | 1 | 1 | 0 |
| HC-2601 | 106 | L | 26377.8 | 26378.9 | 1 | 0 | 1 | 26375.6 | 0 |   | 1 | 1 | 1 | 0 | 0 |
| HC-2601 | 108 | L | 26532.7 | 26535.2 | 1 | 0 | 1 | 26375.6 | 1 | 157.1 | 1 | 1 | 1 | 1 | 0 |
| HC-2601 | 117 | L | 28967 | 28969.2 | 1 | 0 | 1 | 26532.7 | 1 | 2434.3 | 1 | 1 | 3 | 1 | 0 |
| HC-2601 | 119 | L | 29181.3 | 29182.5 | 1 | 0 | 1 | 28967 | 1 | 214.3 | 1 | 2 | 3 | 3 | 0 |
| HC-2601 | 120 | R | 29199.8 | 29202.9 | 1 | 0 | 1 | 29181.3 | 1 | 18.5 | 2 | 3 | 3 | 3 | 0 |
| HC-2601 | 121 | L | 29200.1 | 29202.6 | 1 | 0 | 1 | 29199.8 | 0 |   | 2 | 3 | 3 | 0 | 0 |
| HC-2601 | 122 | L | 29226.1 | 29228.6 | 1 | 0 | 1 | 29199.8 | 1 | 26.3 | 3 | 1 | 6 | 3 | 0 |
| HC-2601 | 123 | R | 29227.3 | 29229.9 | 1 | 0 | 1 | 29226.1 | 0 |   | 3 | 1 | 6 | 0 | 0 |
| HC-2601 | 126 | R | 29974.3 | 29977.1 | 1 | 0 | 1 | 29226.1 | 1 | 748.2 | 1 | 2 | 6 | 6 | 1 |
| HC-2601 | 127 | R | 29993.8 | 29994.9 | 1 | 0 | 1 | 29974.3 | 1 | 19.5 | 2 | 3 | 6 | 6 | 1 |
| HC-2601 | 128 | R | 30021 | 30023.8 | 1 | 0 | 1 | 29993.8 | 1 | 27.2 | 3 | 4 | 6 | 6 | 1 |
| HC-2601 | 129 | L | 30023.1 | 30025.6 | 1 | 0 | 1 | 30021 | 0 |   | 3 | 4 | 6 | 0 | 0 |
| HC-2601 | 130 | R | 30048 | 30051.2 | 1 | 0 | 1 | 30021 | 1 | 27 | 4 | 5 | 6 | 6 | 1 |
| HC-2601 | 131 | L | 30049.7 | 30053.7 | 1 | 0 | 1 | 30048 | 0 |   | 4 | 5 | 6 | 0 | 0 |
| HC-2601 | 132 | L | 30074.7 | 30075.4 | 1 | 0 | 1 | 30048 | 1 | 26.7 | 5 | 6 | 6 | 6 | 1 |
| HC-2601 | 133 | R | 30096.5 | 30100.2 | 1 | 0 | 1 | 30074.7 | 1 | 21.8 | 6 | 0 | 0 | 6 | 1 |
| HC-2602 | 1 | L | 1760.9 | 1761.8 | 0 | 0 | 0 |   | 0 |   | 0 | 1 | 3 | 0 | 0 |
| HC-2602 | 2 | R | 1761.1 | 1764.1 | 0 | 0 | 0 |   | 0 |   | 0 | 1 | 3 | 0 | 0 |
| HC-2602 | 27 | R | 5148.4 | 5149.1 | 1 | 0 | 1 |   | 1 |   | 1 | 2 | 3 | 3 | 0 |
| HC-2602 | 28 | L | 5150.4 | 5152.8 | 1 | 0 | 1 | 5148.4 | 0 |   | 1 | 2 | 3 | 0 | 0 |
| HC-2602 | 29 | L | 5170.8 | 5173.5 | 1 | 0 | 1 | 5148.4 | 1 | 22.4 | 2 | 3 | 3 | 3 | 0 |
| HC-2602 | 30 | R | 5172.7 | 5175.4 | 1 | 0 | 1 | 5170.8 | 0 |   | 2 | 3 | 3 | 0 | 0 |
| HC-2602 | 31 | L | 5205 | 5206.1 | 1 | 0 | 1 | 5170.8 | 1 | 34.2 | 3 | 1 | 1 | 3 | 0 |
| HC-2602 | 32 | R | 5206.8 | 5210.3 | 1 | 0 | 1 | 5205 | 0 |   | 3 | 1 | 1 | 0 | 0 |
| HC-2602 | 36 | L | 5674 | 5676.5 | 1 | 0 | 1 | 5205 | 1 | 469 | 1 | 1 | 1 | 1 | 0 |
| HC-2602 | 37 | R | 5675.5 | 5678.4 | 1 | 0 | 1 | 5674 | 0 |   | 1 | 1 | 1 | 0 | 0 |
| HC-2602 | 38 | R | 5830.6 | 5833.2 | 1 | 0 | 1 | 5674 | 1 | 156.6 | 1 | 1 | 6 | 1 | 0 |
| HC-2602 | 66 | R | 9384.5 | 9386.3 | 1 | 0 | 1 | 5830.6 | 1 | 3553.9 | 1 | 2 | 6 | 6 | 1 |
| HC-2602 | 67 | L | 9409 | 9412.9 | 1 | 0 | 1 | 9384.5 | 1 | 24.5 | 2 | 3 | 6 | 6 | 1 |
| HC-2602 | 68 | R | 9410.4 | 9414.2 | 1 | 0 | 1 | 9409 | 0 |   | 2 | 3 | 6 | 0 | 0 |
| HC-2602 | 69 | L | 9445.5 | 9448 | 1 | 0 | 1 | 9409 | 1 | 36.5 | 3 | 4 | 6 | 6 | 1 |
| HC-2602 | 70 | L | 9467.2 | 9468.9 | 1 | 0 | 1 | 9445.5 | 1 | 21.7 | 4 | 5 | 6 | 6 | 1 |
| HC-2602 | 71 | R | 9494.9 | 9498.7 | 1 | 0 | 1 | 9467.2 | 1 | 27.7 | 5 | 6 | 6 | 6 | 1 |
| HC-2602 | 72 | L | 9496.3 | 9499 | 1 | 0 | 1 | 9494.9 | 0 |   | 5 | 6 | 6 | 0 | 0 |
| HC-2602 | 73 | L | 9522.1 | 9526.2 | 1 | 0 | 1 | 9494.9 | 1 | 27.2 | 6 | 1 | 1 | 6 | 1 |
| HC-2602 | 74 | R | 9523.7 | 9525.3 | 1 | 0 | 1 | 9522.1 | 0 |   | 6 | 1 | 1 | 0 | 0 |
| HC-2602 | 84 | R | 12247.9 | 12249.3 | 1 | 0 | 1 | 9522.1 | 1 | 2725.8 | 1 | 1 | 1 | 1 | 0 |
| HC-2602 | 85 | L | 12249.3 | 12250 | 1 | 0 | 1 | 12247.9 | 0 |   | 1 | 1 | 1 | 0 | 0 |
| HC-2602 | 87 | R | 12761.4 | 12763.9 | 0 | 0 | 0 | 12247.9 | 0 |   | 1 | 1 | 1 | 0 | 0 |
| HC-2602 | 88 | L | 12763.7 | 12767.3 | 0 | 0 | 0 | 12247.9 | 0 |   | 1 | 1 | 1 | 0 | 0 |
| HC-2602 | 100 | L | 15298.5 | 15299.3 | 1 | 0 | 1 | 12247.9 | 1 | 3050.6 | 1 | 1 | 5 | 1 | 0 |
| HC-2602 | 104 | R | 15486 | 15489.8 | 1 | 0 | 1 | 15298.5 | 1 | 187.5 | 1 | 2 | 5 | 5 | 1 |
| HC-2602 | 105 | L | 15488.4 | 15489.8 | 1 | 0 | 1 | 15486 | 0 |   | 1 | 2 | 5 | 0 | 0 |
| HC-2602 | 106 | L | 15508.7 | 15509.8 | 1 | 0 | 1 | 15486 | 1 | 22.7 | 2 | 3 | 5 | 5 | 1 |

… (686 more rows in the original file)

**Sheet: PSG epochs**

| psg\_epochs export, all rows |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Columns A to E are the export. F and G are calculated. |   |   |   |   |   |   |
| study\_id | epoch | epoch\_start | stage | position | Between lights out and lights on (1 = counted) | Asleep (1 = N1, N2, N3 or R) |
| HC-2601 | 1 | 2026-02-02 22:31 | W | S | 0 | 0 |
| HC-2601 | 2 | 2026-02-02 22:32 | W | S | 0 | 0 |
| HC-2601 | 3 | 2026-02-02 22:32 | W | S | 0 | 0 |
| HC-2601 | 4 | 2026-02-02 22:33 | W | S | 0 | 0 |
| HC-2601 | 5 | 2026-02-02 22:33 | W | S | 0 | 0 |
| HC-2601 | 6 | 2026-02-02 22:34 | W | S | 0 | 0 |
| HC-2601 | 7 | 2026-02-02 22:34 | W | S | 0 | 0 |
| HC-2601 | 8 | 2026-02-02 22:35 | W | S | 0 | 0 |
| HC-2601 | 9 | 2026-02-02 22:35 | W | S | 0 | 0 |
| HC-2601 | 10 | 2026-02-02 22:36 | W | S | 0 | 0 |
| HC-2601 | 11 | 2026-02-02 22:36 | W | S | 0 | 0 |
| HC-2601 | 12 | 2026-02-02 22:37 | W | S | 0 | 0 |
| HC-2601 | 13 | 2026-02-02 22:37 | W | S | 0 | 0 |
| HC-2601 | 14 | 2026-02-02 22:38 | W | S | 0 | 0 |
| HC-2601 | 15 | 2026-02-02 22:38 | W | S | 0 | 0 |
| HC-2601 | 16 | 2026-02-02 22:39 | W | S | 0 | 0 |
| HC-2601 | 17 | 2026-02-02 22:39 | W | S | 0 | 0 |
| HC-2601 | 18 | 2026-02-02 22:40 | W | S | 0 | 0 |
| HC-2601 | 19 | 2026-02-02 22:40 | W | S | 0 | 0 |
| HC-2601 | 20 | 2026-02-02 22:41 | W | S | 0 | 0 |
| HC-2601 | 21 | 2026-02-02 22:41 | W | S | 0 | 0 |
| HC-2601 | 22 | 2026-02-02 22:42 | W | S | 0 | 0 |
| HC-2601 | 23 | 2026-02-02 22:42 | W | S | 0 | 0 |
| HC-2601 | 24 | 2026-02-02 22:43 | W | S | 0 | 0 |
| HC-2601 | 25 | 2026-02-02 22:43 | W | S | 0 | 0 |
| HC-2601 | 26 | 2026-02-02 22:44 | W | S | 0 | 0 |
| HC-2601 | 27 | 2026-02-02 22:44 | W | S | 0 | 0 |
| HC-2601 | 28 | 2026-02-02 22:45 | W | S | 0 | 0 |
| HC-2601 | 29 | 2026-02-02 22:45 | W | S | 0 | 0 |
| HC-2601 | 30 | 2026-02-02 22:46 | W | S | 0 | 0 |
| HC-2601 | 31 | 2026-02-02 22:46 | W | S | 0 | 0 |
| HC-2601 | 32 | 2026-02-02 22:47 | W | S | 0 | 0 |
| HC-2601 | 33 | 2026-02-02 22:47 | W | S | 0 | 0 |
| HC-2601 | 34 | 2026-02-02 22:48 | W | S | 0 | 0 |
| HC-2601 | 35 | 2026-02-02 22:48 | W | S | 0 | 0 |
| HC-2601 | 36 | 2026-02-02 22:49 | W | S | 0 | 0 |
| HC-2601 | 37 | 2026-02-02 22:49 | W | S | 0 | 0 |
| HC-2601 | 38 | 2026-02-02 22:50 | W | S | 1 | 0 |
| HC-2601 | 39 | 2026-02-02 22:50 | W | S | 1 | 0 |
| HC-2601 | 40 | 2026-02-02 22:51 | W | S | 1 | 0 |
| HC-2601 | 41 | 2026-02-02 22:51 | W | S | 1 | 0 |
| HC-2601 | 42 | 2026-02-02 22:52 | W | S | 1 | 0 |
| HC-2601 | 43 | 2026-02-02 22:52 | W | S | 1 | 0 |
| HC-2601 | 44 | 2026-02-02 22:53 | W | S | 1 | 0 |
| HC-2601 | 45 | 2026-02-02 22:53 | W | S | 1 | 0 |
| HC-2601 | 46 | 2026-02-02 22:54 | W | S | 1 | 0 |
| HC-2601 | 47 | 2026-02-02 22:54 | W | S | 1 | 0 |
| HC-2601 | 48 | 2026-02-02 22:55 | W | S | 1 | 0 |
| HC-2601 | 49 | 2026-02-02 22:55 | W | S | 1 | 0 |
| HC-2601 | 50 | 2026-02-02 22:56 | W | S | 1 | 0 |
| HC-2601 | 51 | 2026-02-02 22:56 | W | S | 1 | 0 |
| HC-2601 | 52 | 2026-02-02 22:57 | W | S | 1 | 0 |
| HC-2601 | 53 | 2026-02-02 22:57 | W | S | 1 | 0 |
| HC-2601 | 54 | 2026-02-02 22:58 | W | S | 1 | 0 |
| HC-2601 | 55 | 2026-02-02 22:58 | W | S | 1 | 0 |
| HC-2601 | 56 | 2026-02-02 22:59 | W | S | 1 | 0 |
| HC-2601 | 57 | 2026-02-02 22:59 | W | S | 1 | 0 |

… (7,965 more rows in the original file)

**Sheet: PSG events**

| psg\_events export, all rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I are the export. J to P are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| study\_id | event\_no | onset | duration\_s | code | leg | spo2\_base | spo2\_nadir | scorer | Start, s from amplifier start | End, s | Epoch | Stage at start | Position | Counted: asleep, lights out to lights on | SpO2 fall, points |
| HC-2601 | 1 | 2026-02-02 23:07 | 22.4 | HYP |   |   |   | AJ | 2165.4 | 2187.8 | 73 | W | S | 0 |   |
| HC-2601 | 2 | 2026-02-02 23:07 | 20.4 | DESAT |   | 97 | 95 | AJ | 2172.8 | 2193.2 | 73 | W | S | 0 | 2 |
| HC-2601 | 3 | 2026-02-02 23:12 | 2.3 | LM | R |   |   | AJ | 2480.2 | 2482.5 | 83 | W | S | 0 |   |
| HC-2601 | 4 | 2026-02-02 23:12 | 0.8 | LM | L |   |   | AJ | 2482.6 | 2483.4 | 83 | W | S | 0 |   |
| HC-2601 | 5 | 2026-02-02 23:20 | 1.5 | LM | R |   |   | AJ | 2941.6 | 2943.1 | 99 | W | S | 0 |   |
| HC-2601 | 6 | 2026-02-02 23:27 | 21.5 | HYP |   |   |   | AJ | 3336.5 | 3358 | 112 | W | S | 0 |   |
| HC-2601 | 7 | 2026-02-02 23:27 | 20.9 | DESAT |   | 95 | 91 | AJ | 3356.6 | 3377.5 | 112 | W | S | 0 | 4 |
| HC-2601 | 8 | 2026-02-02 23:33 | 11.9 | HYP |   |   |   | AJ | 3693.3 | 3705.2 | 124 | W | S | 0 |   |
| HC-2601 | 9 | 2026-02-02 23:33 | 20.5 | DESAT |   | 96 | 93 | AJ | 3699.9 | 3720.4 | 124 | W | S | 0 | 3 |
| HC-2601 | 10 | 2026-02-02 23:38 | 3 | LM | R |   |   | AJ | 4026.1 | 4029.1 | 135 | W | S | 0 |   |
| HC-2601 | 11 | 2026-02-02 23:38 | 1.9 | LM | L |   |   | AJ | 4028.1 | 4030 | 135 | W | S | 0 |   |
| HC-2601 | 12 | 2026-02-03 00:11 | 0.9 | LM | L |   |   | AJ | 6009.4 | 6010.3 | 201 | W | S | 0 |   |
| HC-2601 | 13 | 2026-02-03 01:01 | 16.7 | HYP |   |   |   | AJ | 8986.5 | 9003.2 | 300 | N1 | L | 1 |   |
| HC-2601 | 14 | 2026-02-03 01:01 | 23 | DESAT |   | 96 | 91 | AJ | 8997.3 | 9020.3 | 300 | N1 | L | 1 | 5 |
| HC-2601 | 15 | 2026-02-03 01:01 | 8.9 | AR |   |   |   | AJ | 9003 | 9011.9 | 301 | N1 | L | 1 |   |
| HC-2601 | 16 | 2026-02-03 01:08 | 9.2 | AR |   |   |   | AJ | 9397.3 | 9406.5 | 314 | N2 | R | 1 |   |
| HC-2601 | 17 | 2026-02-03 01:16 | 8.2 | AR |   |   |   | AJ | 9911.7 | 9919.9 | 331 | N2 | R | 1 |   |
| HC-2601 | 18 | 2026-02-03 01:23 | 11 | HYP |   |   |   | AJ | 10347.5 | 10358.5 | 345 | N3 | R | 1 |   |
| HC-2601 | 19 | 2026-02-03 01:24 | 5.8 | AR |   |   |   | AJ | 10360.5 | 10366.3 | 346 | N3 | R | 1 |   |
| HC-2601 | 20 | 2026-02-03 01:25 | 7.1 | AR |   |   |   | AJ | 10449.5 | 10456.6 | 349 | N3 | R | 1 |   |
| HC-2601 | 21 | 2026-02-03 01:30 | 7.9 | AR |   |   |   | AJ | 10726.3 | 10734.2 | 358 | N3 | R | 1 |   |
| HC-2601 | 22 | 2026-02-03 01:34 | 6.3 | AR |   |   |   | AJ | 10951.9 | 10958.2 | 366 | N2 | R | 1 |   |
| HC-2601 | 23 | 2026-02-03 01:46 | 4.1 | AR |   |   |   | AJ | 11704.5 | 11708.6 | 391 | N2 | R | 1 |   |
| HC-2601 | 24 | 2026-02-03 01:51 | 11.9 | HYP |   |   |   | AJ | 11981.5 | 11993.4 | 400 | N2 | R | 1 |   |
| HC-2601 | 25 | 2026-02-03 01:51 | 6.2 | AR |   |   |   | AJ | 12006.1 | 12012.3 | 401 | N2 | R | 1 |   |
| HC-2601 | 26 | 2026-02-03 01:54 | 8.8 | AR |   |   |   | AJ | 12181.8 | 12190.6 | 407 | N2 | R | 1 |   |
| HC-2601 | 27 | 2026-02-03 01:56 | 9.2 | AR |   |   |   | AJ | 12314.2 | 12323.4 | 411 | N2 | R | 1 |   |
| HC-2601 | 28 | 2026-02-03 01:59 | 5.9 | AR |   |   |   | AJ | 12505.4 | 12511.3 | 417 | N2 | R | 1 |   |
| HC-2601 | 29 | 2026-02-03 02:00 | 3.1 | AR |   |   |   | AJ | 12541.3 | 12544.4 | 419 | N2 | R | 1 |   |
| HC-2601 | 30 | 2026-02-03 02:02 | 14.2 | HYP |   |   |   | AJ | 12658.8 | 12673 | 422 | N2 | R | 1 |   |
| HC-2601 | 31 | 2026-02-03 02:02 | 14.8 | DESAT |   | 97 | 95 | AJ | 12669.8 | 12684.6 | 423 | N2 | R | 1 | 2 |
| HC-2601 | 32 | 2026-02-03 02:07 | 8.6 | AR |   |   |   | AJ | 12956.4 | 12965 | 432 | N2 | R | 1 |   |
| HC-2601 | 33 | 2026-02-03 02:08 | 5.2 | AR |   |   |   | AJ | 13014.7 | 13019.9 | 434 | N2 | R | 1 |   |
| HC-2601 | 34 | 2026-02-03 02:09 | 12.4 | AR |   |   |   | AJ | 13063.3 | 13075.7 | 436 | N2 | R | 1 |   |
| HC-2601 | 35 | 2026-02-03 02:10 | 9.5 | AR |   |   |   | AJ | 13133.1 | 13142.6 | 438 | N2 | R | 1 |   |
| HC-2601 | 36 | 2026-02-03 02:11 | 7.3 | AR |   |   |   | AJ | 13183.5 | 13190.8 | 440 | N2 | R | 1 |   |
| HC-2601 | 37 | 2026-02-03 02:16 | 13.4 | HYP |   |   |   | AJ | 13505.7 | 13519.1 | 451 | R | R | 1 |   |
| HC-2601 | 38 | 2026-02-03 02:16 | 17.6 | DESAT |   | 97 | 94 | AJ | 13516.3 | 13533.9 | 451 | R | R | 1 | 3 |
| HC-2601 | 39 | 2026-02-03 02:16 | 4.8 | AR |   |   |   | AJ | 13518.8 | 13523.6 | 451 | R | R | 1 |   |
| HC-2601 | 40 | 2026-02-03 02:21 | 5.2 | AR |   |   |   | AJ | 13792.8 | 13798 | 460 | R | R | 1 |   |
| HC-2601 | 41 | 2026-02-03 02:24 | 6.2 | AR |   |   |   | AJ | 13997.5 | 14003.7 | 467 | R | R | 1 |   |
| HC-2601 | 42 | 2026-02-03 02:32 | 14.3 | HYP |   |   |   | AJ | 14431.3 | 14445.6 | 482 | N1 | R | 1 |   |
| HC-2601 | 43 | 2026-02-03 02:32 | 8.5 | AR |   |   |   | AJ | 14448 | 14456.5 | 482 | N1 | R | 1 |   |
| HC-2601 | 44 | 2026-02-03 02:37 | 6.7 | AR |   |   |   | AJ | 14783.3 | 14790 | 493 | N2 | R | 1 |   |
| HC-2601 | 45 | 2026-02-03 02:46 | 5.2 | AR |   |   |   | AJ | 15307.9 | 15313.1 | 511 | N2 | L | 1 |   |
| HC-2601 | 46 | 2026-02-03 03:02 | 11.1 | AR |   |   |   | AJ | 16283.7 | 16294.8 | 543 | N2 | L | 1 |   |
| HC-2601 | 47 | 2026-02-03 03:09 | 5.6 | AR |   |   |   | AJ | 16653.4 | 16659 | 556 | N3 | L | 1 |   |
| HC-2601 | 48 | 2026-02-03 03:13 | 12.2 | AR |   |   |   | AJ | 16943.2 | 16955.4 | 565 | N3 | L | 1 |   |
| HC-2601 | 49 | 2026-02-03 03:18 | 13.6 | OA |   |   |   | AJ | 17191.2 | 17204.8 | 574 | N3 | L | 1 |   |
| HC-2601 | 50 | 2026-02-03 03:18 | 19.4 | DESAT |   | 96 | 91 | AJ | 17197.3 | 17216.7 | 574 | N3 | L | 1 | 5 |
| HC-2601 | 51 | 2026-02-03 03:18 | 8.3 | AR |   |   |   | AJ | 17205.4 | 17213.7 | 574 | N3 | L | 1 |   |
| HC-2601 | 52 | 2026-02-03 03:20 | 9.7 | AR |   |   |   | AJ | 17325.3 | 17335 | 578 | N3 | L | 1 |   |
| HC-2601 | 53 | 2026-02-03 03:21 | 11.9 | AR |   |   |   | AJ | 17380.7 | 17392.6 | 580 | N3 | L | 1 |   |
| HC-2601 | 54 | 2026-02-03 03:25 | 17.8 | HYP |   |   |   | AJ | 17647.1 | 17664.9 | 589 | N3 | L | 1 |   |
| HC-2601 | 55 | 2026-02-03 03:25 | 17.6 | DESAT |   | 95 | 93 | AJ | 17657.4 | 17675 | 589 | N3 | L | 1 | 2 |
| HC-2601 | 56 | 2026-02-03 03:27 | 3 | LM | R |   |   | AJ | 17736.7 | 17739.7 | 592 | N2 | L | 1 |   |
| HC-2601 | 57 | 2026-02-03 03:27 | 2.8 | LM | L |   |   | AJ | 17738.3 | 17741.1 | 592 | N2 | L | 1 |   |

… (1,996 more rows in the original file)

**Sheet: Nap epochs**

| mslt\_epochs export, all rows |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Columns A to E are the export. F to H are calculated. |   |   |   |   |   |   |   |
| study\_id | nap | epoch | epoch\_start | stage | Min from lights out | Asleep, lights out to lights on | REM, lights out to lights on |
| HC-2601 | 1 | 1 | 2026-02-03 08:40 | W | -4.5 | 0 | 0 |
| HC-2601 | 1 | 2 | 2026-02-03 08:41 | W | -4 | 0 | 0 |
| HC-2601 | 1 | 3 | 2026-02-03 08:41 | W | -3.5 | 0 | 0 |
| HC-2601 | 1 | 4 | 2026-02-03 08:42 | W | -3 | 0 | 0 |
| HC-2601 | 1 | 5 | 2026-02-03 08:42 | W | -2.5 | 0 | 0 |
| HC-2601 | 1 | 6 | 2026-02-03 08:43 | W | -2 | 0 | 0 |
| HC-2601 | 1 | 7 | 2026-02-03 08:43 | W | -1.5 | 0 | 0 |
| HC-2601 | 1 | 8 | 2026-02-03 08:44 | W | -1 | 0 | 0 |
| HC-2601 | 1 | 9 | 2026-02-03 08:44 | W | -0.5 | 0 | 0 |
| HC-2601 | 1 | 10 | 2026-02-03 08:45 | W | 0 | 0 | 0 |
| HC-2601 | 1 | 11 | 2026-02-03 08:45 | W | 0.5 | 0 | 0 |
| HC-2601 | 1 | 12 | 2026-02-03 08:46 | W | 1 | 0 | 0 |
| HC-2601 | 1 | 13 | 2026-02-03 08:46 | W | 1.5 | 0 | 0 |
| HC-2601 | 1 | 14 | 2026-02-03 08:47 | N1 | 2 | 1 | 0 |
| HC-2601 | 1 | 15 | 2026-02-03 08:47 | N1 | 2.5 | 1 | 0 |
| HC-2601 | 1 | 16 | 2026-02-03 08:48 | N2 | 3 | 1 | 0 |
| HC-2601 | 1 | 17 | 2026-02-03 08:48 | N2 | 3.5 | 1 | 0 |
| HC-2601 | 1 | 18 | 2026-02-03 08:49 | N2 | 4 | 1 | 0 |
| HC-2601 | 1 | 19 | 2026-02-03 08:49 | N2 | 4.5 | 1 | 0 |
| HC-2601 | 1 | 20 | 2026-02-03 08:50 | N2 | 5 | 1 | 0 |
| HC-2601 | 1 | 21 | 2026-02-03 08:50 | N2 | 5.5 | 1 | 0 |
| HC-2601 | 1 | 22 | 2026-02-03 08:51 | N2 | 6 | 1 | 0 |
| HC-2601 | 1 | 23 | 2026-02-03 08:51 | N2 | 6.5 | 1 | 0 |
| HC-2601 | 1 | 24 | 2026-02-03 08:52 | N2 | 7 | 1 | 0 |
| HC-2601 | 1 | 25 | 2026-02-03 08:52 | R | 7.5 | 1 | 1 |
| HC-2601 | 1 | 26 | 2026-02-03 08:53 | R | 8 | 1 | 1 |
| HC-2601 | 1 | 27 | 2026-02-03 08:53 | R | 8.5 | 1 | 1 |
| HC-2601 | 1 | 28 | 2026-02-03 08:54 | R | 9 | 1 | 1 |
| HC-2601 | 1 | 29 | 2026-02-03 08:54 | R | 9.5 | 1 | 1 |
| HC-2601 | 1 | 30 | 2026-02-03 08:55 | R | 10 | 1 | 1 |
| HC-2601 | 1 | 31 | 2026-02-03 08:55 | R | 10.5 | 1 | 1 |
| HC-2601 | 1 | 32 | 2026-02-03 08:56 | R | 11 | 1 | 1 |
| HC-2601 | 1 | 33 | 2026-02-03 08:56 | R | 11.5 | 1 | 1 |
| HC-2601 | 1 | 34 | 2026-02-03 08:57 | R | 12 | 1 | 1 |
| HC-2601 | 1 | 35 | 2026-02-03 08:57 | R | 12.5 | 1 | 1 |
| HC-2601 | 1 | 36 | 2026-02-03 08:58 | R | 13 | 1 | 1 |
| HC-2601 | 1 | 37 | 2026-02-03 08:58 | R | 13.5 | 1 | 1 |
| HC-2601 | 1 | 38 | 2026-02-03 08:59 | R | 14 | 1 | 1 |
| HC-2601 | 1 | 39 | 2026-02-03 08:59 | R | 14.5 | 1 | 1 |
| HC-2601 | 1 | 40 | 2026-02-03 09:00 | R | 15 | 1 | 1 |
| HC-2601 | 1 | 41 | 2026-02-03 09:00 | R | 15.5 | 1 | 1 |
| HC-2601 | 1 | 42 | 2026-02-03 09:01 | N1 | 16 | 1 | 0 |
| HC-2601 | 1 | 43 | 2026-02-03 09:01 | N2 | 16.5 | 1 | 0 |
| HC-2601 | 1 | 44 | 2026-02-03 09:02 | N2 | 17 | 1 | 0 |
| HC-2601 | 1 | 45 | 2026-02-03 09:02 | W | 17.5 | 0 | 0 |
| HC-2601 | 1 | 46 | 2026-02-03 09:03 | W | 18 | 0 | 0 |
| HC-2601 | 1 | 47 | 2026-02-03 09:03 | W | 18.5 | 0 | 0 |
| HC-2601 | 1 | 48 | 2026-02-03 09:04 | W | 19 | 0 | 0 |
| HC-2601 | 2 | 1 | 2026-02-03 10:42 | W | -2.5 | 0 | 0 |
| HC-2601 | 2 | 2 | 2026-02-03 10:43 | W | -2 | 0 | 0 |
| HC-2601 | 2 | 3 | 2026-02-03 10:43 | W | -1.5 | 0 | 0 |
| HC-2601 | 2 | 4 | 2026-02-03 10:44 | W | -1 | 0 | 0 |
| HC-2601 | 2 | 5 | 2026-02-03 10:44 | W | -0.5 | 0 | 0 |
| HC-2601 | 2 | 6 | 2026-02-03 10:45 | W | 0 | 0 | 0 |
| HC-2601 | 2 | 7 | 2026-02-03 10:45 | W | 0.5 | 0 | 0 |
| HC-2601 | 2 | 8 | 2026-02-03 10:46 | W | 1 | 0 | 0 |
| HC-2601 | 2 | 9 | 2026-02-03 10:46 | W | 1.5 | 0 | 0 |

… (2,086 more rows in the original file)

## Hypersomnia\_conference\_packet\_2026-02-26.docx

[Open the file](output/Hypersomnia_conference_packet_2026-02-26.docx) · Word document, 276 KB

#### Hypersomnia conference, February 26, 2026

HC-2601 to HC-2608. For Dr. Kavita Wong. Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Four studies can be used on Thursday: 2603, 2604, 2606 and 2608. Four cannot: 2601, 2602, 2605 and 2607.** Three patients reach the MSLT line for narcolepsy at face value (2601, 2606, 2607). Only 2606 holds up.

[TABLE]

*Usual sleep is the actigraphy average over the two-week log. A night SOREMP is REM within 15 min of sleep onset.*

##### March repeat slots

| **Slot**              | **Patient** | **Why**                                                                                                                                                                                               |
|-----------------------|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A**, March 3 to 4   | **HC-2602** | Our headbox failure cost him the night: 347.0 min asleep against a usual 447. Nap 4 also ended early. His hours suit a standard day, so he is finished before cover ends at 5:30 pm.                  |
| **B**, March 19 to 20 | **HC-2605** | He will be 45 days off fluoxetine. Slot A would be 29, which is too few. His prescriber’s agreement runs through April and the next slots are the week of May 18, so this is the one date that works. |

| **No slot** | **Why not**                                                                                                                    |
|-------------|--------------------------------------------------------------------------------------------------------------------------------|
| **HC-2601** | Sort out her sleep timing first. If she is still sleepy on her own hours, repeat then, week of May 18. **Reserve for Slot B.** |
| **HC-2603** | Her night study already has the REM finding the naps “didn’t show”. More naps would not change the picture.                    |
| **HC-2604** | The night found sleep apnea. That needs treating before any nap test means much.                                               |
| **HC-2606** | The result stands as it is. She would rather not repeat it, and does not need to.                                              |
| **HC-2607** | Both dates fall before his hours change on March 30. A repeat now would test the same short sleep.                             |
| **HC-2608** | A normal nap test does not settle her question. Her sleep log does, and repeat naps would add nothing.                         |

**The close call** was 2601 or 2605 for Slot B. Only Slot B works for either: 2601 needs day cover until about 10 pm, 2605 needs the extra days off fluoxetine. He gets it because his window closes and hers does not. If he is back on medication or cancels, she takes it, on her own hours.

#### HC-2601 Hypersomnia conference, February 26, 2026

24 F. Referred for: narcolepsy? Study night February 2, 2026, Fort Point Bed 2.

##### Night study

(picture: Hypnogram for HC-2601, lights out 22:50 to lights on 07:10)

| **Time in bed** | **Sleep time** | **Efficiency** | **Sleep latency** | **REM latency** | **Wake after onset** |
|-----------------|----------------|----------------|-------------------|-----------------|----------------------|
| 500.0 min       | 362.0 min      | 72.4%          | 129.5 min         | 74.5 min        | 8.5 min              |

| **N1** | **N2** | **N3** | **REM** | **Arousal index** | **AHI 1A / 1B** | **Lowest SpO2** | **PLMS index** |
|--------|--------|--------|---------|-------------------|-----------------|-----------------|----------------|
| 4.7%   | 61.3%  | 15.6%  | 18.4%   | 11.4              | 2.3 / 1.0       | 89%             | 1.0            |

##### Naps

|                     | **Nap 1** | **Nap 2** | **Nap 3** | **Nap 4** | **Nap 5** | **Mean / total** |
|---------------------|-----------|-----------|-----------|-----------|-----------|------------------|
| Lights out          | 08:45     | 10:45     | 12:45     | 14:45     | 16:45     |                  |
| Sleep latency (min) | 2.0       | 3.5       | 9.0       | 12.0      | 13.0      | 7.9              |
| REM latency (min)   | 5.5       | 8.0       | none      | none      | none      | 2 SOREMPs        |

##### Lead-up

Sleep log and actigraphy: 14 nights, average 6 h 53 min asleep, on late hours. Rest runs from 3:38 am to 11:06 am on average and never started before 3:07 am. No medication. Drug screen negative. Epworth 17. No cataplexy. Says evenings are her best time.

##### Can the study be leaned on?

**No.** Lights out was 22:50. At home it is about 3:27 am, so the lab ran more than four hours ahead of her. She lay awake 129.5 min and was woken at 07:10, four hours before her usual time. Naps 1 and 2 fell inside her usual sleep period, and both SOREMPs are in those two naps. Night sleep clears the 6-hour minimum by only 2 min.

##### What the numbers fit, and what they do not

At face value, a mean of 7.9 with 2 SOREMPs meets the MSLT criteria for narcolepsy. The pattern across the day points to timing instead: latencies run 2.0 and 3.5, then 9.0, 12.0 and 13.0, with no REM after nap 2. The log fits a delayed sleep-wake phase. Narcolepsy is neither shown nor excluded.

##### Suggested next step

No March slot. Go through the log with her and deal with the sleep timing first. If she is still sleepy when sleeping on her own hours, repeat the week of May 18 on her clock: lights out about 3:30 am, up about 11, naps from about 1 pm to 9:30 pm. That needs day cover until about 10 pm. She is the reserve for Slot B, which has it.

#### HC-2602 Hypersomnia conference, February 26, 2026

35 M. Referred for: hypersomnia, cause? Study night February 3, 2026, Quincy Bed 1.

##### Night study

(picture: Hypnogram for HC-2602, lights out 23:20 to lights on 06:05)

| **Time in bed** | **Sleep time** | **Efficiency** | **Sleep latency** | **REM latency** | **Wake after onset** |
|-----------------|----------------|----------------|-------------------|-----------------|----------------------|
| 405.0 min       | 347.0 min      | 85.7%          | 14.0 min          | 83.0 min        | 44.0 min             |

| **N1** | **N2** | **N3** | **REM** | **Arousal index** | **AHI 1A / 1B** | **Lowest SpO2** | **PLMS index** |
|--------|--------|--------|---------|-------------------|-----------------|-----------------|----------------|
| 8.5%   | 59.7%  | 11.4%  | 20.5%   | 13.8              | 2.9 / 1.2       | 89%             | 1.9            |

*Call made: he fell asleep again after lights on, waiting to be unhooked. Those 15.5 min are not counted. With them the night would read 362.5 min and appear to meet the 6-hour minimum.*

##### Naps

|                     | **Nap 1** | **Nap 2** | **Nap 3** | **Nap 4** | **Nap 5** | **Mean / total** |
|---------------------|-----------|-----------|-----------|-----------|-----------|------------------|
| Lights out          | 07:40     | 09:40     | 11:40     | 13:40     | 15:40     |                  |
| Sleep latency (min) | 5.5       | 4.0       | 8.5       | 6.0       | 10.5      | 6.9              |
| REM latency (min)   | none      | 9.5       | none      | none\*    | none      | 1 SOREMP         |

*\* Nap 4 was stopped for the restroom 6.5 min after sleep onset, not the full 15.*

##### Lead-up

Sleep log and actigraphy: 14 nights, average 7 h 27 min asleep, regular hours, lights out about 22:09. Medication: lisinopril. Drug screen negative. Epworth 15. No cataplexy.

##### Can the study be leaned on?

**No, and the main reason is ours.** The headbox failed and lights out slipped to 23:20, over an hour past his usual time. He slept 347.0 min: under the 6-hour minimum and 100 min short of his own average. Nap 4 ended too soon to rule out a SOREMP.

##### What the numbers fit, and what they do not

At face value, a mean of 6.9 with 1 SOREMP sits in the idiopathic hypersomnia range, but the short night could account for the latencies. One more SOREMP would have put him in the narcolepsy range, and nap 4 did not get its full time. Neither is shown, neither is excluded. No sleep apnea or leg movement finding.

##### Suggested next step

**Repeat, Slot A (March 3 to 4).** Lights out by 22:10 and a full night. Restroom before every nap. His log ended February 2, and only about five nights are left before the slot, so the actigraph should go out the day he accepts.

#### HC-2603 Hypersomnia conference, February 26, 2026

29 F. Referred for: narcolepsy with cataplexy? Study night February 5, 2026, Woburn Bed 3.

##### Night study

(picture: Hypnogram for HC-2603, lights out 22:35 to lights on 06:05)

| **Time in bed** | **Sleep time** | **Efficiency** | **Sleep latency** | **REM latency** | **Wake after onset** |
|-----------------|----------------|----------------|-------------------|-----------------|----------------------|
| 450.0 min       | 338.0 min      | 75.1%          | 2.5 min           | 6.5 min         | 109.5 min            |

| **N1** | **N2** | **N3** | **REM** | **Arousal index** | **AHI 1A / 1B** | **Lowest SpO2** | **PLMS index** |
|--------|--------|--------|---------|-------------------|-----------------|-----------------|----------------|
| 11.4%  | 58.1%  | 9.0%   | 21.4%   | 23.6              | 3.4 / 1.1       | 89%             | 24.9           |

##### Naps

|                     | **Nap 1** | **Nap 2** | **Nap 3** | **Nap 4** | **Nap 5** | **Mean / total**      |
|---------------------|-----------|-----------|-----------|-----------|-----------|-----------------------|
| Lights out          | 08:00     | 10:00     | 12:00     | 14:00     | 16:00     |                       |
| Sleep latency (min) | 7.5       | 6.0       | 11.5      | 8.5       | 13.0      | 9.3                   |
| REM latency (min)   | none      | 7.0       | none      | none      | none      | 1 SOREMP + 1 at night |

##### Lead-up

Sleep log and actigraphy: 14 nights, average 7 h 07 min asleep, regular hours, short naps most days. Medication: oral contraceptive, nothing stopped in 12 months. Drug screen negative. Epworth 19. Knees and jaw give way with laughter or surprise two to four times a week for two years, aware throughout, seen once in clinic by the referring neurologist.

##### Can the study be leaned on?

**Yes for the night, which is the part that matters here.** REM came 6.5 min after sleep onset, on regular hours and with no REM-active medication. The naps are weaker: they followed 338.0 min of broken sleep, under the 6-hour minimum. She calls that a normal night.

##### What the numbers fit, and what they do not

If you accept the history as cataplexy, the night SOREMP meets the ICSD-3-TR type 1 criteria without the naps. The naps do not get there alone (mean 9.3, 1 SOREMP), and that does not count against it. PLMS index 24.9 and 109.5 min awake after onset also need a place in the picture. No sleep apnea finding.

##### Suggested next step

No repeat. A better set of naps would not change what the night shows. If you want confirmation, CSF hypocretin-1 would say more. Her neurologist was told the naps “didn’t show it” and should hear about the night finding.

#### HC-2604 Hypersomnia conference, February 26, 2026

41 F. Referred for: idiopathic hypersomnia? Study night February 9, 2026, Fort Point Bed 4.

##### Night study

(picture: Hypnogram for HC-2604, lights out 22:30 to lights on 06:20)

| **Time in bed** | **Sleep time** | **Efficiency** | **Sleep latency** | **REM latency** | **Wake after onset** |
|-----------------|----------------|----------------|-------------------|-----------------|----------------------|
| 470.0 min       | 421.5 min      | 89.7%          | 6.5 min           | 91.0 min        | 42.0 min             |

| **N1** | **N2** | **N3** | **REM** | **Arousal index** | **AHI 1A / 1B** | **Lowest SpO2** | **PLMS index** |
|--------|--------|--------|---------|-------------------|-----------------|-----------------|----------------|
| 6.2%   | 62.3%  | 11.6%  | 19.9%   | 18.4              | 18.2 / 3.8      | 87%             | 1.6            |

*AHI 1A in REM 40.0, in non-REM 12.8. Supine 22.1, off the back 14.3. Call made: leg movements within 0.5 s of a respiratory event are left out. With them in, the PLMS index would read 11.1.*

##### Naps

|                     | **Nap 1** | **Nap 2** | **Nap 3** | **Nap 4** | **Nap 5** | **Mean / total** |
|---------------------|-----------|-----------|-----------|-----------|-----------|------------------|
| Lights out          | 08:00     | 10:00     | 12:00     | 14:00     | 16:00     |                  |
| Sleep latency (min) | 4.5       | 5.0       | 6.5       | 5.5       | 9.0       | 6.1              |
| REM latency (min)   | none      | none      | none      | none      | none      | 0 SOREMPs        |

##### Lead-up

Sleep log and actigraphy: 14 nights, average 7 h 13 min asleep, regular hours. Medication: vitamin D. Drug screen negative. Epworth 14. Morning headaches. BMI 27.8. Sleeps alone. Home sleep apnea test in 2024 read as negative (REI 3.1).

##### Can the study be leaned on?

**Yes for the night.** Full night, usual hours. The naps ran properly but cannot be read as a primary hypersomnia while the apnea is untreated.

##### What the numbers fit, and what they do not

Moderate sleep apnea, worst in REM. On rule 1B the AHI is only 3.8, close to the 2024 home result: 67 of the 128 events count on an arousal alone, which a home test without EEG cannot see. A nap mean of 6.1 with no SOREMPs would otherwise sit in the idiopathic hypersomnia range. The numbers do not support narcolepsy.

##### Suggested next step

No repeat. PAP titration or trial, then recheck the Epworth with usage data in hand. MSLT on treatment only if she is still sleepy. A payer that uses rule 1B may question PAP at 3.8, so the request should quote the 1A and REM figures.

#### HC-2605 Hypersomnia conference, February 26, 2026

32 M. Referred for: narcolepsy? Study night February 17, 2026, Framingham Bed 1.

##### Night study

(picture: Hypnogram for HC-2605, lights out 22:40 to lights on 06:30)

| **Time in bed** | **Sleep time** | **Efficiency** | **Sleep latency** | **REM latency** | **Wake after onset** |
|-----------------|----------------|----------------|-------------------|-----------------|----------------------|
| 470.0 min       | 417.0 min      | 88.7%          | 9.0 min           | 178.5 min       | 44.0 min             |

| **N1** | **N2** | **N3** | **REM** | **Arousal index** | **AHI 1A / 1B** | **Lowest SpO2** | **PLMS index** |
|--------|--------|--------|---------|-------------------|-----------------|-----------------|----------------|
| 7.1%   | 68.9%  | 15.6%  | 8.4%    | 11.8              | 2.3 / 1.0       | 90%             | 6.0            |

##### Naps

|                     | **Nap 1** | **Nap 2** | **Nap 3** | **Nap 4** | **Nap 5** | **Mean / total** |
|---------------------|-----------|-----------|-----------|-----------|-----------|------------------|
| Lights out          | 08:15     | 10:15     | 12:15     | 14:15     | 16:15     |                  |
| Sleep latency (min) | 2.5       | 4.0       | 3.5       | 4.5       | 6.0       | 4.1              |
| REM latency (min)   | none      | none      | 13.5      | none      | none      | 1 SOREMP         |

##### Lead-up

Sleep log and actigraphy: 14 nights, average 7 h 28 min asleep, regular hours, naps on 7 days. Medication: none now. Fluoxetine 40 mg for 20 months, last dose February 2. Drug screen negative, but that panel does not cover antidepressants. Epworth 18. No cataplexy. Monthly hypnagogic hallucinations. Sleepy before he was ever treated.

##### Can the study be leaned on?

**No.** He was 15 days off fluoxetine. Call made: the desk checklist passes that on its 14-day rule, but fluoxetine and its metabolite need five weeks or more. The night agrees: REM latency 178.5 min and REM 8.4% of sleep.

##### What the numbers fit, and what they do not

The sleepiness is clear: mean 4.1, every nap 6.0 or under. The SOREMP count is not. He had 1 (nap 3, at 13.5 min) with REM still held down, so treat it as a minimum. At face value the numbers sit in the idiopathic hypersomnia range, but that may be the drug. Narcolepsy is not excluded. No sleep apnea finding. PLMS index 6.0, minor.

##### Suggested next step

**Repeat, Slot B (March 19 to 20).** That is 45 days off. Slot A would be 29. Send the actigraph by March 5 for a full two weeks. Sharon should confirm just before that he has not restarted anything, and the night tech should ask again. If his mood slips, his prescriber’s decision comes first and the slot goes to HC-2601.

#### HC-2606 Hypersomnia conference, February 26, 2026

27 F. Referred for: narcolepsy? Study night February 11, 2026, Woburn Bed 1.

##### Night study

(picture: Hypnogram for HC-2606, lights out 22:55 to lights on 06:35)

| **Time in bed** | **Sleep time** | **Efficiency** | **Sleep latency** | **REM latency** | **Wake after onset** |
|-----------------|----------------|----------------|-------------------|-----------------|----------------------|
| 460.0 min       | 408.5 min      | 88.8%          | 11.0 min          | 13.5 min        | 40.5 min             |

| **N1** | **N2** | **N3** | **REM** | **Arousal index** | **AHI 1A / 1B** | **Lowest SpO2** | **PLMS index** |
|--------|--------|--------|---------|-------------------|-----------------|-----------------|----------------|
| 7.7%   | 58.1%  | 11.8%  | 22.4%   | 15.1              | 3.1 / 0.9       | 88%             | 1.2            |

##### Naps

|                     | **Nap 1** | **Nap 2** | **Nap 3** | **Nap 4** | **Nap 5** | **Mean / total**      |
|---------------------|-----------|-----------|-----------|-----------|-----------|-----------------------|
| Lights out          | 08:30     | 10:30     | 12:30     | 14:30     | 16:30     |                       |
| Sleep latency (min) | 3.5       | 5.5       | 6.0       | 4.0       | 20.0      | 7.8                   |
| REM latency (min)   | 12.0      | none      | none      | 16.5\*    | none      | 1 SOREMP + 1 at night |

*\* Call made: nap 4 ran 20 min past sleep onset. REM came at 16.5 min, after the nap should have ended, so it is not a SOREMP. Nap 5: no sleep, counted as 20.0.*

##### Lead-up

Sleep log and actigraphy: 14 nights, average 7 h 22 min asleep, regular hours. Medication: levothyroxine, TSH normal. Drug screen negative. Epworth 16. No cataplexy. Sleep paralysis a few times a year. One sleep attack at a red light. Not driving at present.

##### Can the study be leaned on?

**Yes, with thin margins.** Full night, regular hours, no REM-active medication. The mean is 7.8 against a limit of 8. It rests on taking nap 2 onset at the first N1 epoch, as the protocol says. She then woke for 4 min. Taken from where sleep resumed, the mean would be 8.7.

##### What the numbers fit, and what they do not

Two SOREMPs: nap 1 at 12.0 min and the night at 13.5. With a mean of 7.8 that meets the MSLT criteria for narcolepsy, and with no cataplexy it is the type 2 pattern. Two SOREMPs do not fit idiopathic hypersomnia. No sleep apnea or leg movement finding.

##### Suggested next step

No repeat. There is enough here to make the call, and she would rather not go through it again. If the margins bother you, CSF hypocretin-1 would tell you more than a second MSLT. She is not driving now, and that should hold until you have decided.

#### HC-2607 Hypersomnia conference, February 26, 2026

26 M. Referred for: narcolepsy? Study night February 12, 2026, Fort Point Bed 2.

##### Night study

(picture: Hypnogram for HC-2607, lights out 22:15 to lights on 06:10)

| **Time in bed** | **Sleep time** | **Efficiency** | **Sleep latency** | **REM latency** | **Wake after onset** |
|-----------------|----------------|----------------|-------------------|-----------------|----------------------|
| 475.0 min       | 456.5 min      | 96.1%          | 3.0 min           | 52.0 min        | 15.5 min             |

| **N1** | **N2** | **N3** | **REM** | **Arousal index** | **AHI 1A / 1B** | **Lowest SpO2** | **PLMS index** |
|--------|--------|--------|---------|-------------------|-----------------|-----------------|----------------|
| 3.9%   | 50.6%  | 21.0%  | 24.4%   | 8.3               | 2.9 / 0.8       | 90%             | 0.7            |

##### Naps

|                     | **Nap 1** | **Nap 2** | **Nap 3** | **Nap 4** | **Nap 5** | **Mean / total** |
|---------------------|-----------|-----------|-----------|-----------|-----------|------------------|
| Lights out          | 08:00     | 10:00     | 12:00     | 14:00     | 16:00     |                  |
| Sleep latency (min) | 3.0       | 2.5       | 4.5       | 5.0       | 9.5       | 4.9              |
| REM latency (min)   | none      | 6.0       | 11.0      | none      | none      | 2 SOREMPs        |

##### Lead-up

Sleep log and actigraphy: 14 nights. Ten work nights average 4 h 50 min asleep, four free nights 9 h 47 min. He told intake “about 7 hours”. No medication. Four to five coffees a day, stopped 24 h before. Drug screen negative. Epworth 18. No cataplexy. Feels better for a day after sleeping in.

##### Can the study be leaned on?

**No.** He came in on four nights in a row under 5 h. The study ran properly, but it measured a sleep-deprived man. The night looks like catch-up: asleep in 3.0 min, 456.5 min of sleep, 96.1% efficiency. He called it his best sleep in weeks.

##### What the numbers fit, and what they do not

At face value, a mean of 4.9 with 2 SOREMPs meets the MSLT criteria for narcolepsy. Sleep debt can produce both, and it has to be ruled out first. The log fits insufficient sleep. Narcolepsy is neither shown nor excluded. No sleep apnea or leg movement finding.

##### Suggested next step

No March slot. Both dates fall before his hours change on March 30, so the result would be no better. After that, at least two weeks of actigraphy at 7 h or more a night, then recheck the Epworth. Repeat the week of May 18 if he is still sleepy. **He drives for a living and nods off whenever he sits down. Please raise driving on Thursday, not in May.**

#### HC-2608 Hypersomnia conference, February 26, 2026

30 F. Referred for: hypersomnia, cause? Study night February 18, 2026, Quincy Bed 2.

##### Night study

(picture: Hypnogram for HC-2608, lights out 22:20 to lights on 07:50)

| **Time in bed** | **Sleep time** | **Efficiency** | **Sleep latency** | **REM latency** | **Wake after onset** |
|-----------------|----------------|----------------|-------------------|-----------------|----------------------|
| 570.0 min       | 541.5 min      | 95.0%          | 7.0 min           | 78.0 min        | 21.5 min             |

| **N1** | **N2** | **N3** | **REM** | **Arousal index** | **AHI 1A / 1B** | **Lowest SpO2** | **PLMS index** |
|--------|--------|--------|---------|-------------------|-----------------|-----------------|----------------|
| 4.5%   | 54.0%  | 19.0%  | 22.4%   | 8.8               | 2.0 / 0.2       | 91%             | 1.8            |

##### Naps

|                     | **Nap 1** | **Nap 2** | **Nap 3** | **Nap 4** | **Nap 5** | **Mean / total** |
|---------------------|-----------|-----------|-----------|-----------|-----------|------------------|
| Lights out          | 09:30     | 11:30     | 13:30     | 15:30     | 17:30     |                  |
| Sleep latency (min) | 9.0       | 8.5       | 12.0      | 11.0      | 16.5      | 11.4             |
| REM latency (min)   | none      | none      | none      | none      | none      | 0 SOREMPs        |

##### Lead-up

Sleep log and actigraphy: 14 nights. On the nine leave nights with no alarm she averaged 11 h 17 min asleep in 24 h, naps included. Work nights averaged 8 h 10 min. No medication. Drug screen negative. Epworth 15. No cataplexy. PHQ-9 of 3. B12, iron and TSH normal. Long naps do not refresh. An hour or more to become clear-headed.

##### Can the study be leaned on?

**Yes.** Long, solid night and naps on schedule. Night sleep of 541.5 min is a minimum, because she was woken at the 07:50 cut-off and was confused for several minutes. The 4 min with the headbox unplugged is counted as wake.

##### What the numbers fit, and what they do not

The nap test is normal: mean 11.4, no SOREMPs. That does not support narcolepsy, but it does not clear her. Her 24-hour sleep is over the 11-hour (660 min) ICSD-3-TR line for idiopathic hypersomnia, which needs no short nap latency. Call made: work nights are left out because the alarm cut them short. Adding the one leave night with an alarm makes ten in a row and still gives 11 h 08 min. No sleep apnea or leg movement finding.

##### Suggested next step

No repeat. Another MSLT, normal or not, would not change the sleep-time finding. If you want it confirmed in the lab, the test is a 24-hour recording, not a March slot. Her office heard “normal” and should be told the naps were only half of it.
