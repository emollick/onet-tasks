# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LongTurn\_Master\_Sound\_Log.xlsx

[Open the file](output/LongTurn_Master_Sound_Log.xlsx) · Excel workbook, 52 KB

**Sheet: Read first**

| LONG TURN: master sound log |   |
|---|---|
| Haws Pike Pictures for Smallman Street Post. Follows turnover sheet ST-07. Shoot days 1 to 5, 2 to 6 March 2026. Issued 9 March 2026. |   |
| Before you load anything |   |
| 16 files need a speed change | Day 3 morning, 17A-T001 to 17F-T002 (slates 17A to 17F). They were recorded at 48,048 Hz but stamped 48,000, so they play 0.1% slow. Play them 0.1% faster (at 48,048 Hz). Uncorrected, 17A take 2 is 6 frames late by its tail. From 17G-T001 on, after lunch, files are normal. |
| Do not use the bag recorder timecode | BAG files are stamped 29.97 drop-frame and the recorder free-ran, so the stamps are 1 second to nearly 4 minutes off. Use the project start TC in this log. BAG-033 to BAG-038 were never jammed and have no project TC at all. |
| File names that differ from the slate | 5B-T002 to 5B-T005 are slates 5B take 1 to 4. 17C-T003 to 17C-T005 are slates 17D take 1 to 3. The Slate and Take columns are what is on the slate. |
| Two track labels are wrong | On 30B and 30C (five files) Ruth is on track 5, labelled DANNY, and Danny is on track 4, labelled RUTH. |
| Over full scale, but recoverable | BAG-005, 006 and 007 (11B) peak as high as +5.3 dBFS. They are 32-bit float. Lower the gain before converting to 24-bit or they will clip. |
| One print was changed | 30A is take 3, not take 2. The circled flag inside the files still says take 2. |
| Still open when this log was issued |   |
| 17H-T002.WAV is incomplete | The print of 17H. The copy on the drive stops after about 1:01 of 2:40. A full copy has been requested from card A-03, under the same name. |
| 24B-T001.WAV is missing | 24B take 1, 0:57. It is on the sound report and should be on card A-04, but it is not on the drive. It has the only clean 24-3. A copy has been requested. It has no row in the log until it arrives. |
| Three lines have no usable recording | 11-12 (Ruth), 17-9 (Teague) and 23-5 (Danny). They will be recorded wild on Saturday 14 March 2026. |
| Tabs |   |
| Sound log | One row for each of the 155 sound files on the drive, in shooting order. |
| Takes in long files | The eight files that run over more than one take, with where each take begins. |
| Clips without sound | Camera clips with no sound file, and why. |
| Prints | All 44 circled takes: can it be cut with its sound, and which track first. |
| Print lines not usable | One row per script line in a print that cannot be used from that print, and where to find it. |
| Sync check | The 46 clap marks the start times were checked against. Largest difference is under one frame. |
| How to read it |   |
| Project TC | 23.976 non-drop. It is the timecode at the first sample of the file, to the nearest frame. Good to one frame on both recorders; BAG-024 to BAG-032 rest on a single clap mark (24A take 1), so allow two. |
| No picture | A tone or wild recorded with a jammed recorder has a true project TC but no clip to line up with. This is marked in the Picture column. |
| Running length | As it should be in a 48 kHz session, so the speed change is already allowed for. |
| Dates | Shoot day 4 ran past midnight. Those files are shoot day 4, calendar date 6 March. |
| Recorders | 833 = main recorder on the cart, 48 kHz 24-bit, up to 6 tracks. Bag = MixPre-6 II, 48 kHz 32-bit float, used for the car, plants and wilds. |
| People | Ruth = Layla Meyer. Danny = Anthony Huang. Teague = Ravi Bowman. |
| Orange cells | Something on that track or file is not what its label suggests. |
| BOOM2 (833 track 3) | Treated as an open input. No report mentions a second boom or plant on it, and it sits about 10 dB under the boom all week. The crowd wild track is the exception. |
| Basis | Made from the recorder file lists, measured track levels, camera clip lists, clap marks, sound reports, continuity log and script. The WAVs were not played for this log. Script line numbers are scene-line, e.g. 17-9. |

**Sheet: Sound log**

| Sound log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 155 files on the drive, in shooting order. Blank speed change means play as is. Blank track means no such track in the file. Green = print. Orange = not what the label suggests. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Shoot day | Calendar date | Recorder | File name | What it is | Slate | Take | Print | Project start TC (23.976 ND) | Picture | Speed change | Running length (hh:mm:ss.mmm) | Track 1 | Track 2 | Track 3 |
| 1 | 1 | 2026-03-02 | 833 | 4A-T001.WAV | Take | 4A | 1 |   | 08:52:22:15 | Yes |   | 00:01:23.061 | Mono mix | Boom | Open input, ignore |
| 2 | 1 | 2026-03-02 | 833 | 4A-T002.WAV | Take | 4A | 2 |   | 08:55:11:10 | Yes |   | 00:01:16.928 | Mono mix | Boom | Open input, ignore |
| 3 | 1 | 2026-03-02 | 833 | 4A-T003.WAV | Take | 4A | 3 | PRINT | 08:57:52:18 | Yes |   | 00:01:13.813 | Mono mix | Boom | Open input, ignore |
| 4 | 1 | 2026-03-02 | 833 | 4B-T001.WAV | Take | 4B | 1 |   | 09:41:29:14 | Yes |   | 00:01:09.984 | Mono mix | Boom | Open input, ignore |
| 5 | 1 | 2026-03-02 | 833 | 4B-T002.WAV | Take | 4B | 2 | PRINT | 09:43:57:08 | Yes |   | 00:01:11.008 | Mono mix | Boom | Open input, ignore |
| 6 | 1 | 2026-03-02 | 833 | 4B-T003.WAV | Take | 4B | 3 |   | 09:46:23:17 | Yes |   | 00:01:01.984 | Mono mix | Boom | Open input, ignore |
| 7 | 1 | 2026-03-02 | 833 | 4B-T004.WAV | Take | 4B | 4 |   | 09:48:35:10 | Yes |   | 00:01:10.283 | Mono mix | Boom | Open input, ignore |
| 8 | 1 | 2026-03-02 | 833 | 4C-T001.WAV | Take | 4C | 1 |   | 10:38:02:01 | Yes |   | 00:01:11.509 | Mono mix | Boom | Open input, ignore |
| 9 | 1 | 2026-03-02 | 833 | 4C-T002.WAV | Take | 4C | 2 | PRINT | 10:40:56:09 | Yes |   | 00:01:09.867 | Mono mix | Boom | Open input, ignore |
| 10 | 1 | 2026-03-02 | 833 | 5A-T001.WAV | Take | 5A | 1 |   | 11:33:59:02 | Yes |   | 00:00:59.189 | Mono mix | Boom | Open input, ignore |
| 11 | 1 | 2026-03-02 | 833 | 5A-T002.WAV | Take | 5A | 2 | PRINT | 11:36:19:05 | Yes |   | 00:00:56.928 | Mono mix | Boom | Open input, ignore |
| 12 | 1 | 2026-03-02 | 833 | 5A-T003.WAV | Take | 5A | 3 |   | 11:38:50:01 | Yes |   | 00:00:58.336 | Mono mix | Boom | Open input, ignore |
| 13 | 1 | 2026-03-02 | 833 | 5B-T001.WAV | False start |   |   |   | 13:19:52:00 | No picture |   | 00:00:11.200 | Mono mix, room only | Boom, room only | Open input, ignore |
| 14 | 1 | 2026-03-02 | 833 | 5B-T002.WAV | Take | 5B | 1 |   | 13:20:23:23 | Yes |   | 00:00:57.376 | Mono mix | Boom | Open input, ignore |
| 15 | 1 | 2026-03-02 | 833 | 5B-T003.WAV | Take | 5B | 2 |   | 13:22:59:07 | Yes |   | 00:01:00.885 | Mono mix | Boom | Open input, ignore |
| 16 | 1 | 2026-03-02 | 833 | 5B-T004.WAV | Take | 5B | 3 | PRINT | 13:25:45:21 | Yes |   | 00:01:00.299 | Mono mix | Boom | Open input, ignore |
| 17 | 1 | 2026-03-02 | 833 | 5B-T005.WAV | Take | 5B | 4 |   | 13:28:42:17 | Yes |   | 00:01:01.675 | Mono mix | Boom | Open input, ignore |
| 18 | 1 | 2026-03-02 | 833 | 5C-T001.WAV | Take | 5C | 1 |   | 14:26:34:22 | Yes |   | 00:00:44.843 | Mono mix | Boom | Open input, ignore |
| 19 | 1 | 2026-03-02 | 833 | 5C-T002.WAV | Take | 5C | 2 |   | 14:28:29:10 | Yes |   | 00:00:43.744 | Mono mix | Boom | Open input, ignore |
| 20 | 1 | 2026-03-02 | 833 | 5C-T003.WAV | Take | 5C | 3 | PRINT | 14:30:46:18 | Yes |   | 00:00:43.061 | Mono mix | Boom | Open input, ignore |
| 21 | 1 | 2026-03-02 | 833 | 5RT-T001.WAV | Tone |   |   |   | 14:41:20:02 | No picture |   | 00:01:02.059 | Mono mix, room only | Boom, room only | Open input, ignore |
| 22 | 1 | 2026-03-02 | 833 | 5RT-T002.WAV | Tone |   |   |   | 14:44:05:03 | No picture |   | 00:00:41.045 | Mono mix, room only | Boom, room only | Open input, ignore |
| 23 | 2 | 2026-03-03 | 833 | 8A-T001.WAV | Take | 8A | 1 |   | 08:58:01:06 | Yes |   | 00:01:30.976 | Mono mix | Boom | Open input, ignore |
| 24 | 2 | 2026-03-03 | 833 | 8A-T002.WAV | Take | 8A | 2 | PRINT | 09:01:18:18 | Yes |   | 00:01:27.637 | Mono mix | Boom | Open input, ignore |
| 25 | 2 | 2026-03-03 | 833 | 8A-T003.WAV | Take | 8A | 3 |   | 09:04:29:14 | Yes |   | 00:01:30.219 | Mono mix | Boom | Open input, ignore |
| 26 | 2 | 2026-03-03 | 833 | 8B-T001.WAV | Take | 8B | 1 |   | 10:02:33:16 | Yes |   | 00:01:24.619 | Mono mix | Boom | Open input, ignore |
| 27 | 2 | 2026-03-03 | 833 | 8B-T002.WAV | Take | 8B | 2 |   | 10:04:47:17 | Yes |   | 00:01:27.733 | Mono mix | Boom | Open input, ignore |
| 28 | 2 | 2026-03-03 | 833 | 8B-T003.WAV | Take | 8B | 3 | PRINT | 10:07:51:18 | Yes |   | 00:01:25.696 | Mono mix, CLIPPED on 8-7 | Boom, CLIPPED on 8-7 | Open input, ignore |
| 29 | 2 | 2026-03-03 | 833 | 8B-T004.WAV | Take | 8B | 4 |   | 10:11:11:23 | Yes |   | 00:01:28.512 | Mono mix | Boom | Open input, ignore |
| 30 | 2 | 2026-03-03 | 833 | 8C-T001.WAV | Take | 8C | 1 |   | 11:10:06:19 | Yes |   | 00:01:27.637 | Mono mix | Boom | Open input, ignore |
| 31 | 2 | 2026-03-03 | 833 | 8C-T002.WAV | Take | 8C | 2 | PRINT | 11:13:17:17 | Yes |   | 00:01:29.803 | Mono mix | Boom | Open input, ignore |
| 32 | 2 | 2026-03-03 | 833 | 8C-T003.WAV | Take | 8C | 3 |   | 11:16:09:22 | Yes |   | 00:01:27.445 | Mono mix | Boom | Open input, ignore |
| 33 | 2 | 2026-03-03 | 833 | 8RT-T001.WAV | Tone |   |   |   | 11:31:10:15 | No picture |   | 00:01:04.064 | Mono mix, room only | Boom, room only | Open input, ignore |
| 34 | 2 | 2026-03-03 | Bag | BAG-001.WAV | Line-up tone |   |   |   | 13:08:20:00 | No picture |   | 00:00:47.045 | Mono mix | Visor mic over Danny (passenger) | Visor mic over Ruth (driver) |
| 35 | 2 | 2026-03-03 | Bag | BAG-002.WAV | Take | 11A | 1 |   | 13:32:26:01 | Yes |   | 00:01:44.080 | Mono mix | Visor mic over Danny (passenger) | Visor mic over Ruth (driver) |
| 36 | 2 | 2026-03-03 | Bag | BAG-003.WAV | Take | 11A | 2 | PRINT | 13:35:15:11 | Yes |   | 00:01:48.432 | Mono mix | Visor mic over Danny (passenger) | Visor mic over Ruth (driver) |
| 37 | 2 | 2026-03-03 | Bag | BAG-004.WAV | Take | 11A | 3 |   | 13:38:32:03 | Yes |   | 00:01:06.688 | Mono mix | Visor mic over Danny (passenger) | Visor mic over Ruth (driver) |
| 38 | 2 | 2026-03-03 | Bag | BAG-005.WAV | Take | 11B | 1 |   | 14:24:36:07 | Yes |   | 00:01:34.875 | Mono mix, over 0 dBFS: lower gain | Visor mic over Danny (passenger), over 0 dBFS: lower gain | Folded away: Ruth off mic |
| 39 | 2 | 2026-03-03 | Bag | BAG-006.WAV | Take | 11B | 2 |   | 14:27:31:13 | Yes |   | 00:01:38.779 | Mono mix, over 0 dBFS: lower gain | Visor mic over Danny (passenger), over 0 dBFS: lower gain | Folded away: Ruth off mic |
| 40 | 2 | 2026-03-03 | Bag | BAG-007.WAV | Take | 11B | 3 | PRINT | 14:29:56:23 | Yes |   | 00:01:36.864 | Mono mix, over 0 dBFS: lower gain | Visor mic over Danny (passenger), over 0 dBFS: lower gain | Folded away: Ruth off mic |
| 41 | 2 | 2026-03-03 | Bag | BAG-008.WAV | Take | 11C | 1, 2, 3, 4, 5 | PRINT: take 4 | 15:11:36:21 | Yes |   | 00:28:10.229 | Mono mix | Visor mic over Danny (passenger) | Visor mic over Ruth (driver) |
| 42 | 2 | 2026-03-03 | Bag | BAG-009.WAV | Take | 11D | 1, 2 | PRINT: take 2 | 16:31:19:17 | Yes |   | 00:02:52.821 | Mono mix | Visor mic over Danny (passenger) | Visor mic over Ruth (driver) |
| 43 | 2 | 2026-03-03 | Bag | BAG-010.WAV | Tone |   |   |   | 17:24:40:00 | No picture |   | 00:01:01.061 | Mono mix | Visor mic over Danny (passenger) | Visor mic over Ruth (driver) |
| 44 | 3 | 2026-03-04 | 833 | 17A-T001.WAV | Take | 17A | 1 |   | 08:41:25:11 | Yes | 0.1% faster (play at 48,048 Hz) | 00:01:44.759 | Mono mix | Boom | Open input, ignore |
| 45 | 3 | 2026-03-04 | 833 | 17A-T002.WAV | Take | 17A | 2 | PRINT | 08:45:16:23 | Yes | 0.1% faster (play at 48,048 Hz) | 00:04:34.264 | Mono mix | Boom | Open input, ignore |
| 46 | 3 | 2026-03-04 | 833 | 17A-T003.WAV | Take | 17A | 3 |   | 08:51:15:02 | Yes | 0.1% faster (play at 48,048 Hz) | 00:01:50.471 | Mono mix | Boom | Open input, ignore |
| 47 | 3 | 2026-03-04 | 833 | 17B-T001.WAV | Take | 17B | 1 |   | 09:36:22:14 | Yes | 0.1% faster (play at 48,048 Hz) | 00:02:07.766 | Mono mix | Boom | Open input, ignore |
| 48 | 3 | 2026-03-04 | 833 | 17B-T002.WAV | Take | 17B | 2 | PRINT | 09:39:34:13 | Yes | 0.1% faster (play at 48,048 Hz) | 00:02:12.646 | Mono mix | Boom | Open input, ignore |
| 49 | 3 | 2026-03-04 | 833 | 17B-T003.WAV | Take | 17B | 3 |   | 09:43:06:06 | Yes | 0.1% faster (play at 48,048 Hz) | 00:02:11.964 | Mono mix | Boom | Open input, ignore |
| 50 | 3 | 2026-03-04 | 833 | 17C-T001.WAV | Take | 17C | 1 |   | 10:20:14:04 | Yes | 0.1% faster (play at 48,048 Hz) | 00:02:06.519 | Mono mix | Boom | Open input, ignore |
| 51 | 3 | 2026-03-04 | 833 | 17C-T002.WAV | Take | 17C | 2 | PRINT | 10:24:20:03 | Yes | 0.1% faster (play at 48,048 Hz) | 00:02:09.321 | Mono mix | Boom | Open input, ignore |
| 52 | 3 | 2026-03-04 | 833 | 17C-T003.WAV | Take | 17D | 1 |   | 10:54:18:03 | Yes | 0.1% faster (play at 48,048 Hz) | 00:02:07.361 | Mono mix | Boom | Open input, ignore |
| 53 | 3 | 2026-03-04 | 833 | 17C-T004.WAV | Take | 17D | 2 |   | 10:58:11:20 | Yes | 0.1% faster (play at 48,048 Hz) | 00:02:10.174 | Mono mix | Boom | Open input, ignore |
| 54 | 3 | 2026-03-04 | 833 | 17C-T005.WAV | Take | 17D | 3 | PRINT | 11:01:42:01 | Yes | 0.1% faster (play at 48,048 Hz) | 00:02:08.799 | Mono mix | Boom | Open input, ignore |
| 55 | 3 | 2026-03-04 | 833 | 17E-T001.WAV | Take | 17E | 1 |   | 11:39:22:22 | Yes | 0.1% faster (play at 48,048 Hz) | 00:01:46.667 | Mono mix | Boom | Open input, ignore |
| 56 | 3 | 2026-03-04 | 833 | 17E-T002.WAV | Take | 17E | 2 | PRINT | 11:42:25:22 | Yes | 0.1% faster (play at 48,048 Hz) | 00:01:42.831 | Mono mix | Boom | Open input, ignore |
| 57 | 3 | 2026-03-04 | 833 | 17E-T003.WAV | Take | 17E | 3 |   | 11:45:15:02 | Yes | 0.1% faster (play at 48,048 Hz) | 00:01:49.874 | Mono mix | Boom | Open input, ignore |

… (98 more rows and more columns in the original file)

**Sheet: Takes in long files**

| Takes in long files |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Where the A camera clip begins, measured from the first sample of the file as it plays in a 48 kHz session. None of these files needs a speed change. |   |   |   |   |   |   |   |   |
| File name | Slate | Take | Print | A camera clip | B camera clip | A clip start TC | Begins in the file at (mm:ss.mmm) | A clip running length (hh:mm:ss.mmm) |
| BAG-008.WAV | 11C | 1 |   | A002C017\_260303\_ZTCC |   | 15:12:24:21 | 00:48.069 | 00:01:33.010 |
| BAG-008.WAV | 11C | 2 |   | A002C018\_260303\_KQYV |   | 15:18:26:03 | 06:49.680 | 00:00:36.954 |
| BAG-008.WAV | 11C | 3 |   | A002C019\_260303\_BZS6 |   | 15:24:30:07 | 12:54.211 | 00:01:30.257 |
| BAG-008.WAV | 11C | 4 | PRINT | A002C020\_260303\_VUFL |   | 15:31:29:12 | 19:53.838 | 00:01:34.303 |
| BAG-008.WAV | 11C | 5 |   | A002C021\_260303\_LSN2 |   | 15:37:40:04 | 26:04.876 | 00:01:32.342 |
| BAG-009.WAV | 11D | 1 |   | A002C022\_260303\_AEU1 |   | 16:31:32:04 | 00:12.455 | 00:00:31.365 |
| BAG-009.WAV | 11D | 2 | PRINT | A002C023\_260303\_9EG8 |   | 16:33:32:20 | 02:13.243 | 00:00:34.284 |
| BAG-013.WAV | 22A | 2 |   | A004C002\_260305\_WFDY |   | 18:28:58:20 | 00:14.728 | 00:00:53.929 |
| BAG-013.WAV | 22A | 3 | PRINT | A004C003\_260305\_PP5D |   | 18:31:43:12 | 02:59.560 | 00:00:57.808 |
| BAG-017.WAV | 22C | 1 |   | A004C007\_260305\_HLZQ |   | 20:04:08:23 | 00:09.996 | 00:00:40.916 |
| BAG-017.WAV | 22C | 2 | PRINT | A004C008\_260305\_NHUQ |   | 20:06:31:05 | 02:32.388 | 00:00:40.040 |
| BAG-018.WAV | 23A | 1 |   | A004C009\_260305\_YEVU | B004C001\_260305\_JCE7 | 21:06:41:08 | 00:14.538 | 00:00:37.996 |
| BAG-018.WAV | 23A | 2 | PRINT | A004C010\_260305\_D75H | B004C002\_260305\_JGXR | 21:09:35:09 | 03:08.754 | 00:00:36.995 |
| BAG-021.WAV | 23B | 3 |   | A004C013\_260305\_MAQB | B004C005\_260305\_6K2Z | 21:58:07:15 | 00:13.622 | 00:00:36.828 |
| BAG-021.WAV | 23B | 4 | PRINT | A004C014\_260305\_1KNU | B004C006\_260305\_3QHH | 22:00:40:17 | 02:46.858 | 00:00:38.997 |
| BAG-023.WAV | 23C | 2 |   | A004C016\_260305\_N0E5 |   | 22:52:16:07 | 00:14.656 | 00:00:35.911 |
| BAG-023.WAV | 23C | 3 | PRINT | A004C017\_260305\_RGTU |   | 22:54:23:21 | 02:22.367 | 00:00:37.162 |
| BAG-030.WAV | 24C | 1 |   | A004C024\_260306\_ZL4M |   | 01:04:33:19 | 00:14.878 | 00:00:43.835 |
| BAG-030.WAV | 24C | 2 | PRINT | A004C025\_260306\_3YG6 |   | 01:08:11:02 | 03:52.387 | 00:00:45.879 |

**Sheet: Clips without sound**

| Clips without sound |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All other camera clips, A and B, are covered by a file in the Sound log. |   |   |   |   |   |   |   |   |
| Camera clip | Shoot day | Calendar date | Slate | Take | Print | Clip start TC | Clip length | Why |
| A001C010\_260302\_SXQG | 1 | 2026-03-02 | 4D | 1 | PRINT | 11:02:50:21 | 00:00:22.064 | Shot MOS. Insert of the kettle. No sound was recorded. |
| A001C011\_260302\_KP7B | 1 | 2026-03-02 | 4D | 2 |   | 11:04:48:13 | 00:00:19.228 | Shot MOS. Insert of the kettle. No sound was recorded. |
| A002C024\_260303\_GKHC | 2 | 2026-03-03 | 11E | 1 |   | 17:05:19:06 | 00:00:40.666 | Shot MOS. Drive-by from the levee road. No sound was recorded. |
| A002C025\_260303\_U6UH | 2 | 2026-03-03 | 11E | 2 | PRINT | 17:07:52:17 | 00:00:37.746 | Shot MOS. Drive-by from the levee road. No sound was recorded. |
| A004C021\_260306\_KLQU | 4 | 2026-03-06 | 24B | 1 |   | 00:22:15:03 | 00:00:46.088 | Sound was recorded, but the file is not on the drive. 24B-T001.WAV (833, 00:22:08, 0:57) is on the sound report, noted 'RB lav clean top to bottom, no hits', and should be on card A-04. A copy has been requested. Until then the only sound for this clip is BAG-027.WAV: plants, mostly steam, no … |

**Sheet: Prints**

| Prints |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All 44 circled takes, from the continuity log. Where an unusable line can be found is on the next tab, one row per line. |   |   |   |   |   |   |   |   |   |   |
| Shoot day | Slate | Take | Camera clips | Sound file | Plant file | Can we cut with its sound? | Go to this track first | Then | Script lines not usable from this take | Notes |
| 1 | 4A | 3 | A001C003\_260302\_1F68 | 4A-T003.WAV |   | Yes | 4 (Ruth lav) and 5 (Danny lav) | 2 (boom) | None |   |
| 1 | 4B | 2 | A001C005\_260302\_LPM8 | 4B-T002.WAV |   | Yes | 2 (boom) | 4 (Ruth lav) | None |   |
| 1 | 4C | 2 | A001C009\_260302\_77XH | 4C-T002.WAV |   | Yes | 2 (boom) | 5 (Danny lav) | None | Slight boot noise before the dialogue. |
| 1 | 4D | 1 | A001C010\_260302\_SXQG | None |   | No sound (MOS) |   |   |   | Shot MOS. |
| 1 | 5A | 2 | A001C013\_260302\_N4L9 | 5A-T002.WAV |   | Yes | 4 (Ruth lav) and 5 (Danny lav) | 2 (boom) | None | Continuity says good to 5-5, use the top. |
| 1 | 5B | 3 | A001C017\_260302\_619D | 5B-T004.WAV |   | Yes to the end of 5-5. No from 5-6. | 2 (boom) | 4 (Ruth lav) | 5-6, 5-7, 5-8: fridge running from 'Fourteen hundred' to the end |   |
| 1 | 5C | 3 | A001C021\_260302\_EY2T | 5C-T003.WAV |   | Yes | 2 (boom) | 5 (Danny lav) | None |   |
| 2 | 8A | 2 | A002C002\_260303\_433T | 8A-T002.WAV |   | Yes | 6 (Teague lav) and 5 (Danny lav) | 2 (boom), not on 8-7 | None | Boom is very roomy on 8-7. |
| 2 | 8B | 3 | A002C006\_260303\_RUFJ | 8B-T003.WAV |   | Yes, on track 6 | 6 (Teague lav) | 2 (boom), never on 8-7 | None | 8-7 is clipped on tracks 1 and 2 but good on track 6. |
| 2 | 8C | 2 | A002C009\_260303\_4XYW | 8C-T002.WAV |   | Yes | 5 (Danny lav) | 2 (boom) | None |   |
| 2 | 11A | 2 | A002C012\_260303\_XUW0 | BAG-003.WAV |   | Yes to the end of 11-8. No from 11-9. | 2 (visor, Danny) and 3 (visor, Ruth) | 1 (mix) | 11-9, 11-10, 11-11, 11-12: windscreen wipers |   |
| 2 | 11B | 3 | A002C016\_260303\_C19U | BAG-007.WAV |   | Yes, for Danny, with the gain lowered | 2 (visor, Danny) | 1 (mix) | 11-2, 11-4, 11-6, 11-9: Ruth off camera, her visor mic was folded away | Peaks at +5.3 dBFS in 32-bit float. Lower by at least 6 dB before converting to 24-bit. |
| 2 | 11C | 4 | A002C020\_260303\_VUFL | BAG-008.WAV |   | Yes, except 11-12 | 3 (visor, Ruth) | 1 (mix) | 11-12: horn across 'last winter' | The print starts at 19:53.838 in the file. |
| 2 | 11D | 2 | A002C023\_260303\_9EG8 | BAG-009.WAV |   | Yes | 2 (visor, Danny) and 3 (visor, Ruth) | 1 (mix) | None | The print starts at 02:13.243 in the file. Take starts on 11-13. Tail slate only. |
| 2 | 11E | 2 | A002C025\_260303\_U6UH | None |   | No sound (MOS) |   |   |   | Shot MOS. |
| 3 | 17A | 2 | A003C002\_260304\_R9DJ<br>B003C002\_260304\_8NKE | 17A-T002.WAV |   | Yes for Ruth and Danny. Guide only for Teague. | 4 (Ruth lav) and 5 (Danny lav) |   | 17-1, 17-2, 17-4, 17-6, 17-8, 17-9, 17-11, 17-13, 17-15, 17-16, 17-18, 17-19: Teague not wired yet, boom too far away | Needs the 0.1% speed change. |
| 3 | 17B | 2 | A003C005\_260304\_RN40 | 17B-T002.WAV |   | Yes, for Teague | 6 (Teague lav) | 2 (boom) | 17-7: Ruth lav not live | Needs the 0.1% speed change. |
| 3 | 17C | 2 | A003C008\_260304\_6GPX | 17C-T002.WAV |   | Yes, for Danny | 5 (Danny lav) | 2 (boom) | 17-1, 17-2, 17-4, 17-6, 17-8: Teague feeding from behind camera, not for use<br>17-7: Ruth lav not live | Needs the 0.1% speed change. |
| 3 | 17D | 3 | A003C011\_260304\_KNJ4<br>B003C006\_260304\_TYV3 | 17C-T005.WAV |   | Yes, for Ruth | 4 (Ruth lav) | 2 (boom) | 17-1, 17-2, 17-3, 17-4, 17-5, 17-6, 17-8: Teague and Danny lavs not live | Needs the 0.1% speed change. File is named 17C-T005. |
| 3 | 17E | 2 | A003C013\_260304\_E77G | 17E-T002.WAV |   | Yes, except 17-9 | 6 (Teague lav) | 2 (boom) | 17-7, 17-14: Ruth lav not live<br>17-9: chair noise on 'gun to his head', on every mic | Needs the 0.1% speed change. |
| 3 | 17F | 2 | A003C016\_260304\_RQLA<br>B003C008\_260304\_PD3F | 17F-T002.WAV |   | Yes, for Teague and the crowd | 6 (Teague lav) for lines, 2 (boom) for the crowd | 1 (mix) | 17-17: Ruth lav not live | Needs the 0.1% speed change. |
| 3 | 17G | 2 | A003C018\_260304\_RB3A | 17G-T002.WAV |   | Yes, for Danny | 5 (Danny lav) | 2 (boom) | 17-9, 17-11, 17-13: not the actor: crew member reading Teague<br>17-14: Ruth lav not live |   |
| 3 | 17H | 2 | A003C021\_260304\_N3AQ<br>B003C010\_260304\_3U3T | 17H-T002.WAV |   | Not yet: the file on the drive is incomplete | 6 (Teague lav), once replaced | 2 (boom) | 17-15, 17-16, 17-17, 17-18, 17-19, 17-20: file stops about 54 s into the clip. Treat the whole take as unusable until it is replaced | Until replaced use 17H-T003.WAV, track 6: take 3, clean, same words, slower. |
| 3 | 17J | 2 | A003C024\_260304\_RYYC | 17J-T002.WAV |   | Yes, for Ruth | 4 (Ruth lav) | 2 (boom) | 17-15, 17-16, 17-18: Teague lav not live |   |
| 3 | 18A | 3 | A003C027\_260304\_84FM | 18A-T003.WAV |   | No, guide only | None |   | 18-1, 18-2, 18-3, 18-4, 18-5, 18-6, 18-7, 18-8: freight train through the whole take |   |
| 3 | 18B | 3 | A003C030\_260304\_NRV0<br>B003C014\_260304\_D4E6 | 18B-T003.WAV |   | Yes, except 18-4 | 4 (Ruth lav) | 2 (boom) | 18-4: train |   |
| 3 | 18C | 2 | A003C033\_260304\_3NHQ | 18C-T002.WAV |   | Yes, for Danny | 5 (Danny lav) | 2 (boom) | 18-2, 18-4, 18-6, 18-8: not the actor: script supervisor reading Ruth |   |
| 4 | 22A | 3 | A004C003\_260305\_PP5D | 22A-T003.WAV | BAG-013.WAV | Yes | 6 (Teague lav) and 5 (Danny lav) | 2 (boom) | None | Generator under throughout, acceptable for the wide. |
| 4 | 22B | 2 | A004C005\_260305\_69BX | 22B-T002.WAV | BAG-015.WAV | Yes, for Teague | 6 (Teague lav) | 2 (boom) for Danny 22-6 | 22-2, 22-4: Danny not wired, boom only with generator hum | 22-6 is on the boom only with a steady hum: usable with hum removal. Danny lav has it in 22A-T003.WAV track 5. |
| 4 | 22C | 2 | A004C008\_260305\_NHUQ | 22C-T002.WAV | BAG-017.WAV | Yes | 5 (Danny lav) | 2 (boom) | None |   |
| 4 | 23A | 2 | A004C010\_260305\_D75H<br>B004C002\_260305\_JGXR | 23A-T002.WAV | BAG-018.WAV | No, guide only | None |   | 23-1, 23-2, 23-3, 23-4, 23-5, 23-6: fans over everything |   |
| 4 | 23B | 4 | A004C014\_260305\_1KNU<br>B004C006\_260305\_3QHH | 23B-T004.WAV | BAG-021.WAV | Yes, except 23-5 | 2 (boom) for Danny, 6 (Teague lav) for Teague |   | 23-5: lost in the fans | Danny lav was removed for stunt pads. |
| 4 | 23C | 3 | A004C017\_260305\_RGTU | 23C-T003.WAV | BAG-023.WAV | Yes, for Teague | 6 (Teague lav) | 2 (boom) | 23-2, 23-5: Danny at the far end, not for use |   |
| 4 | 24A | 3 | A004C020\_260305\_L690 | 24A-T003.WAV | BAG-026.WAV | Yes, except 24-3 | 5 (Danny lav) and 6 (Teague lav) | 2 (boom) | 24-3: Teague lav hits |   |
| 4 | 24B | 2 | A004C022\_260306\_Y89C | 24B-T002.WAV | BAG-028.WAV | Yes, except 24-3 | 6 (Teague lav) | 5 (Danny lav, low) | 24-3: Teague lav hits three times on 'never here'; boom is all steam | Boom is all steam. |
| 4 | 24C | 2 | A004C025\_260306\_3YG6 | 24C-T002.WAV | BAG-030.WAV | Yes, for Danny | 5 (Danny lav) | 2 (boom) | 24-2, 24-3, 24-5, 24-7: not the actor: crew member reading Teague |   |
| 4 | 24D | 1 | A004C026\_260306\_WQZW | 24D-T001.WAV | BAG-031.WAV | Yes, no dialogue | 2 (boom) | BAG-031.WAV plants | None | Steam and footsteps. |
| 5 | 30A | 3 | A005C003\_260306\_PJ3F | 30A-T003.WAV |   | Yes | 4 (Ruth lav) | 2 (boom), 5 (Danny lav) for 30-5 | None | Print was changed from take 2 to take 3. A bird at the end. |
| 5 | 30B | 3 | A005C006\_260306\_LG4J | 30B-T003.WAV |   | Yes | 5 (Ruth lav; the file label says DANNY) | 2 (boom) | None | Danny 30-5 is on track 4 (labelled RUTH). |
| 5 | 30C | 2 | A005C008\_260306\_ZEZ6 | 30C-T002.WAV |   | Yes | 5 (Ruth lav; the file label says DANNY) | 2 (boom) | None | Danny 30-5 is on track 4 (labelled RUTH). Some rain on the roof, fine. |
| 5 | 30D | 2 | A005C010\_260306\_KDNU | 30D-T002.WAV |   | Yes | 5 (Ruth lav) | 2 (boom), 4 (Danny lav) for 30-5 | None | Lavs are in reverse order, labels are right. |
| 5 | 31A | 3 | A005C014\_260306\_SZPM | 31A-T003.WAV |   | Yes | 2 (boom) | 4 (Ruth lav) | None | Danny lav rustles in the second half. |
| 5 | 31B | 2 | A005C016\_260306\_JE0R | 31B-T002.WAV |   | Yes | 2 (boom) | 4 (Ruth lav) | None |   |
| 5 | 31C | 2 | A005C019\_260306\_278K | 31C-T002.WAV |   | Yes | 2 (boom) | 5 (Danny lav) | None |   |

**Sheet: Print lines not usable**

| Print lines not usable |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row per script line per print. 'Off mic', 'off camera' and 'read by crew' lines belong to a character who is not on camera in that shot. |   |   |   |   |   |   |   |   |   |   |
| Print slate | Take | Sound file of the print | Script line | Character | Words in the script | Problem | Detail | Usable one is in | Track | Notes |
| 5B | 3 | 5B-T004.WAV | 5-6 | Ruth | Fourteen hundred and some. And the gas isn't paid. | Damaged | Fridge running from 'Fourteen hundred' to the end. | 5B-T005.WAV | 2 | 5B take 4, same words |
| 5B | 3 | 5B-T004.WAV | 5-7 | Danny | They said they'd call us back by spring. | Damaged | Fridge running from 'Fourteen hundred' to the end. | 5B-T005.WAV | 2 | 5B take 4; on camera in 5A-T002.WAV track 5 |
| 5B | 3 | 5B-T004.WAV | 5-8 | Ruth | They said that at the wire mill too. | Damaged | Fridge running from 'Fourteen hundred' to the end. | 5B-T005.WAV | 2 | 5B take 4, same words |
| 11A | 2 | BAG-003.WAV | 11-9 | Ruth | Roll that up, it's cold. | Damaged | Windscreen wipers. | BAG-008.WAV | 3 | 11C take 4; also BAG-002.WAV track 3 |
| 11A | 2 | BAG-003.WAV | 11-10 | Danny | Ruth. | Damaged | Windscreen wipers. | BAG-007.WAV | 2 | 11B take 3, lower gain; also BAG-002.WAV track 2 |
| 11A | 2 | BAG-003.WAV | 11-11 | Ruth | There was a paper. | Damaged | Windscreen wipers. | BAG-008.WAV | 3 | 11C take 4; also BAG-002.WAV track 3 |
| 11A | 2 | BAG-003.WAV | 11-12 | Ruth | I signed it last winter. Before any of this. | Damaged | Windscreen wipers. | There isn't one. |   | To be recorded 14 March 2026 (Ruth, in the car). |
| 11B | 3 | BAG-007.WAV | 11-2 | Ruth | I know where the turn is. | Off mic | Ruth off camera, her visor mic was folded away. | BAG-008.WAV | 3 | 11C take 4 |
| 11B | 3 | BAG-007.WAV | 11-4 | Ruth | You have to be there. Nobody has to be anywhere at four. | Off mic | Ruth off camera, her visor mic was folded away. | BAG-008.WAV | 3 | 11C take 4 |
| 11B | 3 | BAG-007.WAV | 11-6 | Ruth | Teague says. | Off mic | Ruth off camera, her visor mic was folded away. | BAG-008.WAV | 3 | 11C take 4 |
| 11B | 3 | BAG-007.WAV | 11-9 | Ruth | Roll that up, it's cold. | Off mic | Ruth off camera, her visor mic was folded away. | BAG-008.WAV | 3 | 11C take 4; also BAG-002.WAV track 3 |
| 11C | 4 | BAG-008.WAV | 11-12 | Ruth | I signed it last winter. Before any of this. | Damaged | Horn across 'last winter'. | There isn't one. |   | To be recorded 14 March 2026 (Ruth, in the car). |
| 17A | 2 | 17A-T002.WAV | 17-1 | Teague | All right. All right. I'm going to say it once and then you can yell. The company came back last night with a paper. It's two pages. I've had longer letters from the gas company. | Guide only | Teague not wired yet, boom too far away. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17A | 2 | 17A-T002.WAV | 17-2 | Teague | It says they light number two in April. It says a hundred and sixty men. It doesn't say which hundred and sixty, and I asked, and the fella with the briefcase looked at his shoes. | Guide only | Teague not wired yet, boom too far away. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17A | 2 | 17A-T002.WAV | 17-4 | Teague | You know how many. | Guide only | Teague not wired yet, boom too far away. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17A | 2 | 17A-T002.WAV | 17-6 | Teague | Four hundred and twelve. There. That's the number. And I could stand here and tell you the two hundred and fifty-two is a temporary condition, and you'd be right to throw a chair at me. | Guide only | Teague not wired yet, boom too far away. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17A | 2 | 17A-T002.WAV | 17-8 | Teague | It says the pension is under review. I've been married twice, Ruth. I know what under review means. | Guide only | Teague not wired yet, boom too far away. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17A | 2 | 17A-T002.WAV | 17-9 | Teague | Nobody in this room is going to vote with a gun to his head. If you want another week, I'll get you another week. I don't know how. I'll lie down in the road. | Guide only | Teague not wired yet, boom too far away. | There isn't one. |   | To be recorded 14 March 2026 (Teague, in the hall). 17E-T003.WAV is clean but the words are wrong ('a gun at his back'). |
| 17A | 2 | 17A-T002.WAV | 17-11 | Teague | Who told you that? | Guide only | Teague not wired yet, boom too far away. | 17E-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17A | 2 | 17A-T002.WAV | 17-13 | Teague | Then it didn't come from this table. | Guide only | Teague not wired yet, boom too far away. | 17E-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17A | 2 | 17A-T002.WAV | 17-15 | Teague | He's finished. I'm finished. We're all finished, that's what the paper says. The question is do we sign for it. | Guide only | Teague not wired yet, boom too far away. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 17A | 2 | 17A-T002.WAV | 17-16 | Teague | My father came out of number two in 1936 with eleven fingers between him and his brother, and they walked up those steps and they voted. Nobody told them it was temporary. Nobody told them it was under review. So you'll have your vote. Hands, not paper. I want to see hands. | Guide only | Teague not wired yet, boom too far away. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 17A | 2 | 17A-T002.WAV | 17-18 | Teague | I'm counting everybody, Ruth. | Guide only | Teague not wired yet, boom too far away. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 17A | 2 | 17A-T002.WAV | 17-19 | Teague | One. Two. Keep them up. Three, four, five and Stanley, that's six. Keep them up, please, I'm old. | Guide only | Teague not wired yet, boom too far away. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 17B | 2 | 17B-T002.WAV | 17-7 | Ruth | What does it say about the pension? | Off mic | Ruth lav not live. | 17C-T005.WAV | 4 | 17D take 3. Needs the 0.1% speed change. |
| 17C | 2 | 17C-T002.WAV | 17-1 | Teague | All right. All right. I'm going to say it once and then you can yell. The company came back last night with a paper. It's two pages. I've had longer letters from the gas company. | Off camera | Teague feeding from behind camera, not for use. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17C | 2 | 17C-T002.WAV | 17-2 | Teague | It says they light number two in April. It says a hundred and sixty men. It doesn't say which hundred and sixty, and I asked, and the fella with the briefcase looked at his shoes. | Off camera | Teague feeding from behind camera, not for use. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17C | 2 | 17C-T002.WAV | 17-4 | Teague | You know how many. | Off camera | Teague feeding from behind camera, not for use. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17C | 2 | 17C-T002.WAV | 17-6 | Teague | Four hundred and twelve. There. That's the number. And I could stand here and tell you the two hundred and fifty-two is a temporary condition, and you'd be right to throw a chair at me. | Off camera | Teague feeding from behind camera, not for use. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17C | 2 | 17C-T002.WAV | 17-8 | Teague | It says the pension is under review. I've been married twice, Ruth. I know what under review means. | Off camera | Teague feeding from behind camera, not for use. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17C | 2 | 17C-T002.WAV | 17-7 | Ruth | What does it say about the pension? | Off mic | Ruth lav not live. | 17C-T005.WAV | 4 | 17D take 3. Needs the 0.1% speed change. |
| 17D | 3 | 17C-T005.WAV | 17-1 | Teague | All right. All right. I'm going to say it once and then you can yell. The company came back last night with a paper. It's two pages. I've had longer letters from the gas company. | Off mic | Teague and Danny lavs not live. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17D | 3 | 17C-T005.WAV | 17-2 | Teague | It says they light number two in April. It says a hundred and sixty men. It doesn't say which hundred and sixty, and I asked, and the fella with the briefcase looked at his shoes. | Off mic | Teague and Danny lavs not live. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17D | 3 | 17C-T005.WAV | 17-3 | Danny | How many were we in the fall? | Off mic | Teague and Danny lavs not live. | 17C-T002.WAV | 5 | Needs the 0.1% speed change. |
| 17D | 3 | 17C-T005.WAV | 17-4 | Teague | You know how many. | Off mic | Teague and Danny lavs not live. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17D | 3 | 17C-T005.WAV | 17-5 | Danny | I want it said. | Off mic | Teague and Danny lavs not live. | 17C-T002.WAV | 5 | Needs the 0.1% speed change. |
| 17D | 3 | 17C-T005.WAV | 17-6 | Teague | Four hundred and twelve. There. That's the number. And I could stand here and tell you the two hundred and fifty-two is a temporary condition, and you'd be right to throw a chair at me. | Off mic | Teague and Danny lavs not live. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17D | 3 | 17C-T005.WAV | 17-8 | Teague | It says the pension is under review. I've been married twice, Ruth. I know what under review means. | Off mic | Teague and Danny lavs not live. | 17B-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17E | 2 | 17E-T002.WAV | 17-7 | Ruth | What does it say about the pension? | Off mic | Ruth lav not live. | 17C-T005.WAV | 4 | 17D take 3. Needs the 0.1% speed change. |
| 17E | 2 | 17E-T002.WAV | 17-14 | Ruth | Phil. Let him finish. | Off mic | Ruth lav not live. | 17J-T002.WAV | 4 |   |
| 17E | 2 | 17E-T002.WAV | 17-9 | Teague | Nobody in this room is going to vote with a gun to his head. If you want another week, I'll get you another week. I don't know how. I'll lie down in the road. | Damaged | Chair noise on 'gun to his head', on every mic. | There isn't one. |   | To be recorded 14 March 2026 (Teague, in the hall). 17E-T003.WAV is clean but the words are wrong ('a gun at his back'). |
| 17F | 2 | 17F-T002.WAV | 17-17 | Ruth | Count the women. | Off mic | Ruth lav not live. | 17J-T002.WAV | 4 |   |
| 17G | 2 | 17G-T002.WAV | 17-9 | Teague | Nobody in this room is going to vote with a gun to his head. If you want another week, I'll get you another week. I don't know how. I'll lie down in the road. | Read by crew | Not the actor: crew member reading Teague. | There isn't one. |   | To be recorded 14 March 2026 (Teague, in the hall). 17E-T003.WAV is clean but the words are wrong ('a gun at his back'). |
| 17G | 2 | 17G-T002.WAV | 17-11 | Teague | Who told you that? | Read by crew | Not the actor: crew member reading Teague. | 17E-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17G | 2 | 17G-T002.WAV | 17-13 | Teague | Then it didn't come from this table. | Read by crew | Not the actor: crew member reading Teague. | 17E-T002.WAV | 6 | Needs the 0.1% speed change. |
| 17G | 2 | 17G-T002.WAV | 17-14 | Ruth | Phil. Let him finish. | Off mic | Ruth lav not live. | 17J-T002.WAV | 4 |   |
| 17H | 2 | 17H-T002.WAV | 17-15 | Teague | He's finished. I'm finished. We're all finished, that's what the paper says. The question is do we sign for it. | Not on drive | File stops about 54 s into the clip. Treat the whole take as unusable until it is replaced. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 17H | 2 | 17H-T002.WAV | 17-16 | Teague | My father came out of number two in 1936 with eleven fingers between him and his brother, and they walked up those steps and they voted. Nobody told them it was temporary. Nobody told them it was under review. So you'll have your vote. Hands, not paper. I want to see hands. | Not on drive | File stops about 54 s into the clip. Treat the whole take as unusable until it is replaced. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 17H | 2 | 17H-T002.WAV | 17-17 | Ruth | Count the women. | Not on drive | File stops about 54 s into the clip. Treat the whole take as unusable until it is replaced. | 17J-T002.WAV | 4 |   |
| 17H | 2 | 17H-T002.WAV | 17-18 | Teague | I'm counting everybody, Ruth. | Not on drive | File stops about 54 s into the clip. Treat the whole take as unusable until it is replaced. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 17H | 2 | 17H-T002.WAV | 17-19 | Teague | One. Two. Keep them up. Three, four, five and Stanley, that's six. Keep them up, please, I'm old. | Not on drive | File stops about 54 s into the clip. Treat the whole take as unusable until it is replaced. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 17H | 2 | 17H-T002.WAV | 17-20 | Danny | You're never going to make it. | Not on drive | File stops about 54 s into the clip. Treat the whole take as unusable until it is replaced. | 17G-T002.WAV | 5 |   |
| 17J | 2 | 17J-T002.WAV | 17-15 | Teague | He's finished. I'm finished. We're all finished, that's what the paper says. The question is do we sign for it. | Off mic | Teague lav not live. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 17J | 2 | 17J-T002.WAV | 17-16 | Teague | My father came out of number two in 1936 with eleven fingers between him and his brother, and they walked up those steps and they voted. Nobody told them it was temporary. Nobody told them it was under review. So you'll have your vote. Hands, not paper. I want to see hands. | Off mic | Teague lav not live. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 17J | 2 | 17J-T002.WAV | 17-18 | Teague | I'm counting everybody, Ruth. | Off mic | Teague lav not live. | 17H-T003.WAV | 6 | 17H take 3, same words, slower. |
| 18A | 3 | 18A-T003.WAV | 18-1 | Danny | That went well. | Damaged | Freight train through the whole take. | 18C-T002.WAV | 5 |   |
| 18A | 3 | 18A-T003.WAV | 18-2 | Ruth | Don't. | Damaged | Freight train through the whole take. | 18B-T003.WAV | 4 |   |

… (28 more rows in the original file)

**Sheet: Sync check**

| Sync check |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each clap gives its own start time for the file. The last column is how far that is from the start TC in the log, in frames. Clap marks made by Chris Valdez, 7 and 8 March 2026. |   |   |   |   |   |   |   |   |   |
| Date | Camera clip | Slate | Head or tail | Clap in picture (TC) | File | Clap in the WAV, uncorrected (mm:ss.mmm) | Speed change applied | Project start TC in the log | Difference (frames) |
| 2026-03-02 | A001C001\_260302\_46JS | 4A/1 | head | 08:52:34:11 | 4A-T001.WAV | 00:11.858 |   | 08:52:22:15 | -0.3 |
| 2026-03-02 | A001C003\_260302\_1F68 | 4A/3 | head | 08:58:03:14 | 4A-T003.WAV | 00:10.853 |   | 08:57:52:18 | -0.2 |
| 2026-03-02 | A001C003\_260302\_1F68 | 4A/3 | tail | 08:59:03:13 | 4A-T003.WAV | 01:10.857 |   | 08:57:52:18 | 0.1 |
| 2026-03-02 | A001C005\_260302\_LPM8 | 4B/2 | head | 09:44:08:12 | 4B-T002.WAV | 00:11.168 |   | 09:43:57:08 | 0.2 |
| 2026-03-02 | A001C013\_260302\_N4L9 | 5A/2 | head | 11:36:29:03 | 5A-T002.WAV | 00:09.945 |   | 11:36:19:05 | -0.4 |
| 2026-03-02 | A001C015\_260302\_39VW | 5B/1 | head | 13:20:37:02 | 5B-T002.WAV | 00:13.140 |   | 13:20:23:23 | 0 |
| 2026-03-02 | A001C018\_260302\_U8VY | 5B/4 | head | 13:28:54:16 | 5B-T005.WAV | 00:11.995 |   | 13:28:42:17 | -0.6 |
| 2026-03-03 | A002C001\_260303\_CTXU | 8A/1 | head | 08:58:12:04 | 8A-T001.WAV | 00:10.905 |   | 08:58:01:06 | 0.5 |
| 2026-03-03 | A002C003\_260303\_6GA2 | 8A/3 | head | 09:04:38:23 | 8A-T003.WAV | 00:09.388 |   | 09:04:29:14 | -0.1 |
| 2026-03-03 | A002C003\_260303\_6GA2 | 8A/3 | tail | 09:05:54:14 | 8A-T003.WAV | 01:25.120 |   | 09:04:29:14 | -0.8 |
| 2026-03-03 | A002C006\_260303\_RUFJ | 8B/3 | head | 10:08:03:00 | 8B-T003.WAV | 00:11.246 |   | 10:07:51:18 | 0.4 |
| 2026-03-03 | A002C011\_260303\_HU3Q | 11A/1 | head | 13:32:38:17 | BAG-002.WAV | 00:12.680 |   | 13:32:26:01 | 0 |
| 2026-03-03 | A002C012\_260303\_XUW0 | 11A/2 | head | 13:35:29:06 | BAG-003.WAV | 00:13.805 |   | 13:35:15:11 | 0 |
| 2026-03-03 | A002C015\_260303\_Y5RU | 11B/2 | head | 14:27:44:20 | BAG-006.WAV | 00:13.321 |   | 14:27:31:13 | -0.4 |
| 2026-03-03 | A002C017\_260303\_ZTCC | 11C/1 | head | 15:12:27:06 | BAG-008.WAV | 00:50.448 |   | 15:11:36:21 | -0.5 |
| 2026-03-03 | A002C019\_260303\_BZS6 | 11C/3 | head | 15:24:34:07 | BAG-008.WAV | 12:58.198 |   | 15:11:36:21 | -0.1 |
| 2026-03-03 | A002C021\_260303\_LSN2 | 11C/5 | tail | 15:39:10:20 | BAG-008.WAV | 27:35.639 |   | 15:11:36:21 | -0.6 |
| 2026-03-03 | A002C023\_260303\_9EG8 | 11D/2 | tail | 16:34:05:16 | BAG-009.WAV | 02:46.110 |   | 16:31:19:17 | 0.3 |
| 2026-03-04 | A003C001\_260304\_6PCZ | 17A/1 | head | 08:41:35:03 | 17A-T001.WAV | 00:09.659 | 0.1% faster | 08:41:25:11 | 0.6 |
| 2026-03-04 | A003C002\_260304\_R9DJ | 17A/2 | head | 08:45:27:23 | 17A-T002.WAV | 00:11.038 | 0.1% faster | 08:45:16:23 | -0.4 |
| 2026-03-04 | A003C002\_260304\_R9DJ | 17A/2 | tail | 08:49:46:19 | 17A-T002.WAV | 04:30.367 | 0.1% faster | 08:45:16:23 | 0.2 |
| 2026-03-04 | A003C005\_260304\_RN40 | 17B/2 | head | 09:39:46:23 | 17B-T002.WAV | 00:12.422 | 0.1% faster | 09:39:34:13 | 0.5 |
| 2026-03-04 | A003C009\_260304\_HD2S | 17D/1 | head | 10:54:31:04 | 17C-T003.WAV | 00:13.078 | 0.1% faster | 10:54:18:03 | -0.2 |
| 2026-03-04 | A003C016\_260304\_RQLA | 17F/2 | head | 12:26:19:21 | 17F-T002.WAV | 00:08.861 | 0.1% faster | 12:26:11:01 | -0.2 |
| 2026-03-04 | A003C016\_260304\_RQLA | 17F/2 | tail | 12:29:23:13 | 17F-T002.WAV | 03:12.885 | 0.1% faster | 12:26:11:01 | 0 |
| 2026-03-04 | A003C017\_260304\_RP0C | 17G/1 | head | 14:12:06:11 | 17G-T001.WAV | 00:10.540 |   | 14:11:55:23 | -0.7 |
| 2026-03-04 | A003C017\_260304\_RP0C | 17G/1 | tail | 14:15:02:22 | 17G-T001.WAV | 03:07.147 |   | 14:11:55:23 | 0 |
| 2026-03-04 | A003C020\_260304\_LLRC | 17H/1 | head | 15:01:35:15 | 17H-T001.WAV | 00:13.756 |   | 15:01:21:21 | 0.2 |
| 2026-03-04 | A003C028\_260304\_M9MY | 18B/1 | head | 17:08:40:10 | 18B-T001.WAV | 00:13.406 |   | 17:08:27:00 | 0.6 |
| 2026-03-05 | A004C001\_260305\_SE16 | 22A/1 | head | 18:26:05:07 | 22A-T001.WAV | 00:13.581 |   | 18:25:51:18 | -0.6 |
| 2026-03-05 | A004C001\_260305\_SE16 | 22A/1 | head | 18:26:05:07 | BAG-012.WAV | 00:19.090 |   | 18:25:46:06 | -0.7 |
| 2026-03-05 | A004C003\_260305\_PP5D | 22A/3 | head | 18:31:47:23 | 22A-T003.WAV | 00:10.012 |   | 18:31:37:22 | 1 |
| 2026-03-05 | A004C003\_260305\_PP5D | 22A/3 | tail | 18:32:39:20 | 22A-T003.WAV | 01:01.964 |   | 18:31:37:22 | 0.3 |
| 2026-03-05 | A004C005\_260305\_69BX | 22B/2 | head | 19:16:46:19 | 22B-T002.WAV | 00:09.272 |   | 19:16:37:13 | -0.3 |
| 2026-03-05 | A004C005\_260305\_69BX | 22B/2 | head | 19:16:46:19 | BAG-015.WAV | 00:14.960 |   | 19:16:31:21 | -0.7 |
| 2026-03-05 | A004C009\_260305\_YEVU | 23A/1 | head | 21:06:44:11 | 23A-T001.WAV | 00:08.962 |   | 21:06:35:12 | 0.1 |
| 2026-03-05 | A004C009\_260305\_YEVU | 23A/1 | head | 21:06:44:11 | BAG-018.WAV | 00:17.664 |   | 21:06:26:19 | 0.5 |
| 2026-03-05 | A004C013\_260305\_MAQB | 23B/3 | head | 21:58:12:05 | BAG-021.WAV | 00:18.211 |   | 21:57:54:00 | 0.4 |
| 2026-03-05 | A004C017\_260305\_RGTU | 23C/3 | tail | 22:54:59:15 | 23C-T003.WAV | 00:41.044 |   | 22:54:18:15 | -0.1 |
| 2026-03-05 | A004C017\_260305\_RGTU | 23C/3 | tail | 22:54:59:15 | BAG-023.WAV | 02:58.133 |   | 22:52:01:16 | 0.1 |
| 2026-03-05 | A004C018\_260305\_QBZG | 24A/1 | head | 23:44:07:11 | 24A-T001.WAV | 00:11.621 |   | 23:43:55:20 | 0.4 |
| 2026-03-05 | A004C018\_260305\_QBZG | 24A/1 | head | 23:44:07:11 | BAG-024.WAV | 00:13.484 |   | 23:43:54:00 | -0.3 |
| 2026-03-06 | A005C001\_260306\_UBZS | 30A/1 | head | 14:21:24:14 | 30A-T001.WAV | 00:09.391 |   | 14:21:15:05 | -0.2 |
| 2026-03-06 | A005C003\_260306\_PJ3F | 30A/3 | head | 14:27:00:13 | 30A-T003.WAV | 00:10.500 |   | 14:26:50:01 | 0.3 |
| 2026-03-06 | A005C003\_260306\_PJ3F | 30A/3 | tail | 14:28:16:11 | 30A-T003.WAV | 01:26.466 |   | 14:26:50:01 | 0.9 |
| 2026-03-06 | A005C012\_260306\_29NR | 31A/1 | head | 19:12:36:21 | 31A-T001.WAV | 00:10.920 |   | 19:12:26:00 | -0.8 |

## LongTurn\_Sound\_Memo.docx

[Open the file](output/LongTurn_Sound_Memo.docx) · Word document, 40 KB

**To:** Janet Mensah, Linh Sorensen **From:** Post sound **Date:** March 9, 2026

#### Urgent: hold the SD cards on Wednesday

Two of Ravi’s recordings did not copy properly to Linh’s drive. The SD cards in Chris’s drawer should have the only good copies, and Stonebridge collects and wipes them **Wednesday at noon**. Ravi flies out on Saturday and is away until June.

- **24B-T001.WAV is missing** (card A-04). It has the only clean “I told them you were never here.”

- **17H-T002.WAV is cut short** (card A-03). It is the print of the father speech, and only about 1:01 of 2:40 is there.

**Janet, before Wednesday noon:** please have Chris copy those two files to Linh’s drive with their names unchanged, then copy all six cards to a second drive, because Linh’s is the only copy of anything. He should find 22, 11, 36, 28 and 21 files on A-01 to A-05, and 38 on B-01. If that isn’t finished, keep the cards.

#### Where the sound stands

The log covers all 155 files on the drive, lined up to picture within a frame or two. Of the 42 circled takes with sound, 30 are good for whoever is on camera, 9 are good except for certain lines, 2 are guide only (18A, 23A), and 1 is the cut-short 17H. I worked from the lists and reports and have not heard the files.

Every script line has a usable recording somewhere except three, which we record on Saturday: **11-12, 17-9 and 23-5**. Line 24-3 depends on the missing file.

#### Linh: what affects your cut

- **17A to 17F (the morning of March 4) play 0.1% slow.** Speed the sound up 0.1%. Uncorrected, 17A take 2 is 6 frames late by the end.

- **Don’t sync the bag recorder by its timecode** (the car, and the plant mics at the mill). It is up to 17 seconds out on the car day and nearly 4 minutes out by 24A. Use the start times in the log.

- **17H take 2** stops about 54 seconds into the shot. Until Chris’s new copy arrives, use take 3, file 17H-T003: clean, same words, slower.

- **30A print is take 3**, not take 2. The director changed it; the sound file still says 2.

- **30B and 30C: Ruth is on the track labelled DANNY**, and Danny is on RUTH.

- **8B take 3:** boom and mix are distorted on Teague’s shout (8-7). His own mic, track 6, is fine.

- **11B take 3 is not ruined.** Turn it down at least 6 dB before any 24-bit export and the shouting is intact.

- **5B take 3:** fridge from “Fourteen hundred” on. Use the sound from take 4, file 5B-T005.

#### What I decided

- **Ruth’s 18-4, “Nobody signed for it,” is not on Saturday’s list.** Layla only has time for one setup, and 11-12 has nothing at all to fall back on. For 18-4 we have a clean wild from the kitchen, BAG-035 (third read). It will need some hall echo added.

- **Danny’s 23-5 is recorded as he says it in the print, “off him,”** because the director is keeping that. Elijah’s wild of it has the scripted “off it,” so it doesn’t match.

- **24-3 is not on Saturday’s list.** There isn’t time to get Ravi in the hall and outdoors as well as Layla in the car, so we rely on the card.

#### What I need from you

- **Janet, by Wednesday:** the cards, as above, and word on whether 24B-T001 opens and is complete.

- **Janet, by Friday:** the bag recorder, a blank SD card for it, the boom and mic, and the two mics that went on the car visors. The 833 has gone back, so tell me if any of those went with it. Please also ask the hall to keep the main room quiet from 9:55 to 10:10.

- **Linh, by Thursday:** try BAG-035 over 18B take 3. If you don’t like it, Janet can ask Layla for a weekday evening in the hall.

- **Linh, by Friday:** send me 11C take 4, 17E take 2 and 23B take 4 with sound, so the actors can match them. Tell me if you are using different takes.

#### Saturday, March 14: running order

Union hall, Cambria City. Sound only, one kit, one place at a time. Crew in at 9:00. **Everyone out of the building and the lot by 11:15.**

| **Time**        | **What**                                           | **Who**                      |
|-----------------|----------------------------------------------------|------------------------------|
| 9:00–9:20       | Set up in Ruth’s car, in the lot, engine off       | Sound, Layla                 |
| **9:20–9:35**   | **Line 11-12, in the car**                         | **Layla**, done at 9:35      |
| 9:35–9:55       | Move and set up in the main room                   | Sound; Ravi arrives 9:30     |
| **9:55–10:10**  | **Line 17-9, main room**                           | **Ravi**, done at 10:10      |
| 10:10–10:30     | Move and set up behind the hall, by the river wall | Sound; Anthony arrives 10:15 |
| **10:30–10:45** | **Line 23-5, outdoors**                            | **Anthony**, done at 10:45   |
| 10:45–11:15     | Pack up and leave                                  | Sound                        |

Hard outs: Layla 10:00, Ravi in a car by 10:30. Times use Dmitri’s rule: 20 minutes to set up in each place, 15 minutes a line.

#### The lines

Three good reads of each.

| **Line** | **Words to record**                                                                                                                                                                       | **Who**           |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| 11-12    | “I signed it last **winter**. Before any of this.” (Not “last spring.”)                                                                                                                   | Layla, as Ruth    |
| 17-9     | “Nobody in this room is going to vote with a gun **to his head**. If you want another week, I’ll get you another week. I don’t know how. I’ll lie down in the road.” (Not “at his back.”) | Ravi, as Teague   |
| 23-5     | “Get the crane off **him**! Get it off **him**!” Shouted. (Not “off it,” as in the script.)                                                                                               | Anthony, as Danny |

#### For Janet and Linh only

**Why these three.** 11-12: in the six car takes that reach the line there is a wrong word, wipers, a horn or a truck. 17-9: applause on take 1, a chair on take 2, wrong words on take 3. 23-5: lost in the fans every time.

**If we run late.** We leave the car by 9:50 whatever happens. Layla can come back on an evening; Ravi can’t. That still gets him finished by 10:25.

**If 24B-T001 isn’t good on the card.** Ravi has to do 24-3 on Saturday too, so Layla’s car line moves to a weekday evening. Please hold off sending the order above until Chris has checked the card. The replacement would be:

| **Time**    | **What**                                                | **Who**                |
|-------------|---------------------------------------------------------|------------------------|
| 9:00–9:20   | Set up in the main room                                 | Sound                  |
| 9:30–9:45   | Line 17-9, main room                                    | Ravi                   |
| 9:45–10:05  | Move and set up by the river wall                       | Sound                  |
| 10:05–10:20 | Line 24-3, outdoors: “I told them you were never here.” | Ravi, done at 10:20    |
| 10:20–10:35 | Line 23-5, outdoors                                     | Anthony, arrives 10:15 |

**Afterwards.** Smallman Street starts conforming Monday the 16th, so the new files and their log entries need to reach them by then. I’ll update the log when the two card files are back.
