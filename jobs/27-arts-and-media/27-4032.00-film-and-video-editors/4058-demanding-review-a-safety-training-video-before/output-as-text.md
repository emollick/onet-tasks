# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LOTO-204\_v07\_correction\_log.xlsx

[Open the file](output/LOTO-204_v07_correction_log.xlsx) · Excel workbook, 21 KB

**Sheet: Bay Thu May 14**

| LOTO-204 v07: finishing bay, Thursday May 14, 9:00 to 12:00 (Minh) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Timecode is the v07 burn-in (non-drop). Out is the first frame after the shot, as in the EDL. Program length and all four knowledge check slates stay where they are. |   |   |   |   |   |   |   |   |   |   |   |
| It fits with nothing to spare: 105 min of corrections + 15 open + 45 export and watch-down = 165. The other 15 are contingency. Export has to start by 11:15. |   |   |   |   |   |   |   |   |   |   |   |
| Jobs 1 to 8 are class A: without all eight, it does not go out. If you run behind, drop from the bottom: 11 first, then 10, then 9, and tell Carol which. |   |   |   |   |   |   |   |   |   |   |   |
| Have in hand at 9:00: DISC\_LOCK\_v3 (rendered 5/8), LOCK\_OFF\_v2 (Austin, Wednesday), narration 5.3 T1. Anita and Gary are being asked to clear the new order in job 1. If there is no word by 9:00, do job 1 anyway; the release waits for them. |   |   |   |   |   |   |   |   |   |   |   |
| Job | Start | End | Min | Class | Shot | TC in | TC out | What's there now | What to do | Who | Done |
|   | 09:00 | 09:15 | 15 |   |   |   |   |   | Open project, relink, check against the review copy. | Minh |   |
| 1 | 09:15 | 09:35 | 20 | A | SH250 to SH280 | 00:02:10:11 | 00:02:26:27 | Air is bled first (SH250, SH260), then the platen pin goes in (SH270, SH280). Plant procedure Rev C, in force since May 7, is the other way round: pin first, because the platen rides on the air and comes down when it is vented. | Swap the two halves, picture + narration + effects together. Leave the music running.<br>Pin half (events 027, 028; narration 068, 069; effect 095) moves 6:23 EARLIER, to start at 02:10:11.<br>Bleed half (events 025, 026; narration 066, 067; effect 094) moves 9:23 LATER, to start at … | Minh | ☐ |
| 2 | 09:35 | 09:40 | 5 | A | SH260 | 00:02:13:27<br>after job 1:<br>00:02:23:20 | 00:02:17:04<br>after job 1:<br>00:02:26:27 | Narration says watch the gauge until it reads zero. The shot cuts away with the needle at about 35 psi. | Slip GAUGE\_BLEED\_v1, same length (97 frames). Source in 00:00:03:00, out 00:00:06:07 (was 00:00:00:00 to 00:00:03:07).<br>Needle starts near 40, reaches 0 as the narrator says "zero", and holds there for 22 frames. | Minh | ☐ |
| 3 | 09:40 | 09:50 | 10 | A | SH320 | 00:02:42:12 | 00:02:45:10 | Line 5.3, "Now turn the selector back to off," is missing from the mix. The picture and the caption are both there. It is step 5.3 of the plant procedure. | Lay in 204\_NARR\_5.3\_T1.wav (circled, 58 frames) at 00:02:42:26, out 00:02:44:24. That matches the caption already in the file. Center, at the level of the lines either side. | Minh | ☐ |
| 4 | 09:50 | 09:55 | 5 | A | SH330, SH340 | 00:02:45:22 | 00:02:59:29 | Narration 5.4, 5.5 and 5.6 (events 073 to 075) has left and right in opposite polarity. Sounds normal in stereo. The kiosks sum to one speaker, and the voice drops about 19 dB, under the music. | Flip polarity on ONE channel of the three clips, or use the left channel only, panned center. Then fold the output to mono and play 02:42:00 to 03:04:00: every line, including the new 5.3, should sit at the same level. | Minh | ☐ |
| 5 | 09:55 | 10:05 | 10 | A | SH190 | 00:01:37:12 | 00:01:41:29 | Line is "close air valve V-2," but the lever goes from across the pipe (closed) to along the pipe (open). SH210 then locks it across the pipe, and SH380 opens it the correct way. | Reverse VALVE\_V2\_v1 in place, same source range, same length. Lever now starts along the pipe and ends across it, turning from 01:38:26 to 01:39:16, inside the line. Last frame should match the first frame of SH210. | Minh | ☐ |
| 6 | 10:05 | 10:10 | 5 | A | SH200 | 00:01:41:29 | 00:01:46:16 | Lock and tag go onto DS-4 with the handle at ON. It was moved to OFF in SH180 and is OFF again in SH220. | Replace DISC\_LOCK\_v2 with DISC\_LOCK\_v3 (rendered 5/8, same length and handles). Source 00:00:00:12 to 00:00:04:29. v3 was not in the review folder, so check that the handle is at OFF from first frame to last. | Minh | ☐ |
| 7 | 10:10 | 10:15 | 5 | A | SH370 | 00:03:09:29 | 00:03:16:20 | The lock coming off is number 12, tagged J. LINDQUIST. The one that went on is 07, R. ORTEGA. The banner says "Your lock. Your hands." and KC4 asks about Ortega's lock. | Replace LOCK\_OFF\_v1 with LOCK\_OFF\_v2 from Austin. Source 00:00:00:12 to 00:00:07:03. Check: lock 07, tag R. ORTEGA, lock opening still lands on the click at 03:11:15. | Minh | ☐ |
| 8 | 10:15 | 10:25 | 10 | A | SH040 | 00:00:14:24 | 00:00:17:00 | Full-frame red flashes 5 times a second (3 frames on, 3 off, 11 flashes). The WCAG 2.1 Level A limit is 3 in any one second. This can trigger a seizure. | Slow the overlay (event 046), do not remove it: 22 frames on, 22 off, 22 on. Two slow pulses. If the loop will not retime, hold one red frame and cut it on and off. Keep the color and the horn; the client asked for the alarm to stay. | Minh | ☐ |
| 9 | 10:25 | 10:30 | 5 | B | SH170 | 00:01:26:24 | 00:01:26:26 | Two frames of render slate ("WIDE\_COAST\_v2 ... A. Hussain") flash up at the cut. | Slip WIDE\_COAST\_v2 by 2 frames. Source in 00:00:00:02, out 00:00:03:04. Shot still runs 01:26:24 to 01:29:26. | Minh | ☐ |
| 10 | 10:30 | 10:50 | 20 | B | SH110 | 00:00:45:02 | 00:00:50:28 | Right-hand label reads AFFECTED EMPOLYEE. The spelling is baked into the render. | Rebuild that label in the title tool, AFFECTED EMPLOYEE, and lay it over the old one. Match the left label for font, size and box, and match the fade-in at 00:45:02 to 00:45:14. | Minh | ☐ |
| 11 | 10:50 | 11:00 | 10 | B | SH290 | 00:02:26:27 | 00:02:31:22 | Shot is flatter and grayer than the shots around it. WIDE\_SAFE\_v1 is the one comp rendered in video range; every other one is full range. | Set the clip's range to video, or expand 16-235 to full. Match to SH300: back wall should read about 216/221/215 RGB (now 200/205/199). | Minh | ☐ |
|   | 11:00 | 11:45 | 45 |   |   |   |   |   | Export LMS and kiosk masters. Full watch-down of both, the kiosk one in mono. Check the new caption file and player package in the same pass. | Minh |   |
|   | 11:45 | 12:00 | 15 |   |   |   |   |   | Contingency. Nothing is planned into it. |   |   |
|   |   |   | 105 | Corrections (jobs 1 to 11), minutes |   |   |   |   |   |   |   |
|   |   |   | 60 | Open + export and watch-down, minutes |   |   |   |   |   |   |   |
|   |   |   | 15 | Contingency, minutes |   |   |   |   |   |   |   |
|   |   |   | 180 | Total, against 180 booked |   |   |   |   |   |   |   |

**Sheet: Outside the bay**

| Corrections that do not need the bay |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Caption and player files should be done by 11:00 Thursday, so Minh can check them in the watch-down. Friday noon is only the last resort. |   |   |   |   |   |   |   |   |   |
| No. | Who | Due | Class | Shot / file | TC in | TC out | What's there now | What to do | Done |
| 12 | Austin | Carol tells him by Wed noon. Render in by end of Wed. | A | SH370<br>LOCK\_OFF | 00:03:09:29 | 00:03:16:20 | Lock 12 and J. LINDQUIST come off DS-4. Lock 07 and R. ORTEGA went on. | This is the one render. LOCK\_OFF\_v2: lock number 07, tag name R. ORTEGA. Everything else exactly as v1: 225 frames, lock opens f052, off at f132, same banner, dept, date and range (full). | ☐ |
| 13 | Austin | Wed, before he leaves | A | SH200<br>DISC\_LOCK\_v3 | 00:01:41:29 | 00:01:46:16 | v3 is logged as rendered 5/8 to Anita's 5/7 note, but it is not in the cut or in the review folder. | Confirm v3 has the DS-4 handle at OFF all the way through, and that the file is where Minh can link it. | ☐ |
| 14 | Melissa | Thu 11:00 | A | KC3 answer<br>player package | 00:03:00:11 | 00:03:03:11 | "What do you do first about the energy still in the machine?" is keyed to "Open bleed valve B-1." Under Rev C that is wrong: the pin goes in first. | Set KC3 "correct" to 1 ("Set block pin P-1"). It is 0 now. Question and options stay as they are. | ☐ |
| 15 | Melissa | Thu 11:00 | A | Package files |   |   | "video" and "captions" point to the v07 files. | Point both to the corrected master and caption file once they are named. Otherwise the plant gets v07. | ☐ |
| 16 | Melissa | Thu 11:00 | B | KC3 cue | 00:03:00:11 | 00:03:03:11 | t\_ms 180517 stops on 03:00:10, the last frame of SH340. The question would sit over the worker reaching into the machine, not the slate. | Set t\_ms to 181064 (burn-in 03:00:26, half a second into the slate). | ☐ |
| 17 | Melissa | Thu 11:00 | B | KC4 cue | 00:03:42:14 | 00:03:45:14 | t\_ms 222617 stops on 03:42:11, three frames before the slate, on the recap list. Both cues were worked out at 30 frames a second, not 29.97. | Set t\_ms to 223206 (burn-in 03:42:29). | ☐ |
| 18 | Tariq | Thu 11:00 | B | Whole caption file | 00:00:01:02 | 00:03:41:22 | Times were counted at 30 frames a second, so captions run early: nothing at the head, 7 frames by the end. Few people will notice, but FS-12 asks for elapsed time. | Multiply every time by 1.001, before any other caption edit. Takes a minute. No need to hold the release for it. | ☐ |
| 19 | Tariq | Thu 11:00 | A | Caption 32 | 00:02:17:16 | 00:02:21:10 | "...so the platen can drop." Narration says "can't drop." The caption tells the learner the opposite, and it is always on at the kiosks. | Change "can" to "can't". | ☐ |
| 20 | Tariq | Thu 11:00 | A | Captions 29 to 33 | 00:02:10:23 | 00:02:26:07 | These follow the old order, air first and then pin. Bay job 1 swaps them. | Reorder and retime to the Times tab: 32, 33, 29, 30, 31. Do this after the 1.001 step, not before. | ☐ |
| 21 | Tariq | Thu 11:00 | B | Caption 33 | 00:02:22:06 | 00:02:26:07 | Sits on top of the red banner, "340 LB PLATEN. PIN MUST BE FULLY SEATED." | Add line:12%, as on the other banner shots. | ☐ |
| 22 | Tariq | Thu 11:00 | B | SH040, new caption | 00:00:14:24 | 00:00:17:00 | The alarm horn has no caption. | Add \[alarm horn\], 00:00:14.815 to 00:00:17.017. | ☐ |
| 23 | Carol to assign | Fri noon | B | Text alternative |   |   | FS-12 section 6 says a text alternative is issued with the package. There isn't one in the project folder or listed in the package. | If one exists, check it has the new pin/bleed order. If not, build it from the corrected captions plus the picture column of the script. Tariq is the natural person. | ☐ |

**Sheet: Leave alone**

| Looked at and left alone (class C, no action on this release) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Please don't reopen these on Thursday. The reason is in the last column. |   |   |   |   |   |   |
| No. | Class | Shot | TC in | TC out | What you may notice | Why it stays |
| 24 | C | SH440 | 00:03:45:14 | 00:03:50:00 | Gary asked for the company name about 20% bigger on the end card. The card also reads "v07". | Held for the next revision. The text is baked in, so it is a 20-minute rebuild, and the session is already full. Nobody is misled by it. Change the version line at the same time. |
| 25 | C | SH020 | 00:00:02:20 | 00:00:08:18 | Narration says "about twelve hundred cases an hour." Script rev 4 says 1,150. | Right as recorded. Line was re-rated in March; Anita approved the pickup on 5/6. |
| 26 | C | SH160 | 00:01:19:08 | 00:01:26:10 | Narration says "let the conveyor coast down." Script says "come to a full stop." | Right as recorded. Anita approved it on 5/6. SH170 shows the belt stopping. |
| 27 | C | SH040 | 00:00:14:24 | 00:00:17:00 | The red alarm and horn at the top. | They stay, at the client's request. Only the flash rate changes (job 8). |
| 28 | C | SH030 | 00:00:09:10 | 00:00:14:24 | The comp log has a newer render, CASE\_JAM\_v3. | v2 is correct. Anita rejected v3 on 5/7 (guard open, belt running). |
| 29 | C | SH050 | 00:00:17:00 | 00:00:20:00 | The comp log has a newer render, TITLE\_v3. | v2 is correct. v3 is the Spanish title. |
| 30 | C | SH060 | 00:00:20:00 | 00:00:27:09 | Operator reaches toward the jam with nothing locked out. | Scripted. This is the mistake the module is about. |
| 31 | C | SH130 | 00:00:59:07 | 00:01:09:22 | The procedure sheet lists B-1 above P-1. | It is the list of devices, not the order of steps. Rev C section 1 lists them the same way. |
| 32 | C | SH140, SH230 | 00:01:09:22 | 00:01:57:12 | KC1 and KC2 cues use the same 30-frame arithmetic as KC3 and KC4. | Both still land on their slates, so they work as they are. |
| 33 | C | SH180 | 00:01:29:26 | 00:01:37:12 | DS-4 sits still for five seconds, and the handle moves just after the line ends. | Reads as listen, then watch. The picture and the click are in sync. |
| 34 | C | SH210 | 00:01:46:16 | 00:01:49:13 | V-2 lever stands upright, across the pipe. | Correct: across is closed. SH190 is the shot that is wrong (job 5). B-1 in SH250 and V-2 in SH380 are right too. |
| 35 | C | SH210 | 00:01:46:16 | 00:01:49:13 | V-2 gets a lock but no tag, and the lock is also number 07. | Matches Rev C step 3.5: lock and tag DS-4, lock V-2. Both locks are Ortega's. |
| 36 | C | SH120, SH280, SH370 | 00:00:50:28 | 00:03:10:20 | A thin edge of the banner shows along the bottom of frame before it slides up. | Cosmetic. Needs new renders, and Austin's one slot is spoken for. |
| 37 | C | SH170, SH290, SH300 | 00:01:26:24 | 00:02:37:07 | No jammed case under the platen in the wide shots, but it is back in SH340. | Continuity only, the safety steps read correctly. Needs new renders. |
| 38 | C | SH380, SH390 | 00:03:16:20 | 00:03:24:02 | We hear "close the bleed valve" but don't see it. | Narration covers it, and the order matches Rev C 6.3 and 6.4. |
| 39 | C | SH410 | 00:03:27:29 | 00:03:33:05 | The amber start-up beacon flashes. | It flashes 5 times a second, the same rate as the red alarm, but it covers about 0.1% of the frame. The WCAG limit exempts areas this small. |
| 40 | C | SH420 | 00:03:33:05 | 00:03:42:14 | List says "Release stored energy"; narration says "Release." | Same step. The fuller wording helps. |
| 41 | C | Auto QC | 00:00:37:09 | 00:03:50:00 | 11 freeze warnings: 00:37:09, 00:47:09, 01:09:22, 01:19:04, 01:30:06, 01:54:12, 02:23:27, 03:00:11, 03:38:02, 03:42:14, 03:45:25. | All are holds by design: four knowledge check slates, the end card, and diagrams, labels or panels held for reading. Expect them again on the new master. The 02:23:27 one will move to 02:17:04. |
| 42 | C | Mix | 00:00:01:00 | 00:03:50:00 | Review copy peaks at -2.8 dBTP; the QC report says -4.6. | The review copy is compressed audio. Both are under the -2 limit, and loudness is on target at -20 LUFS. |
| 43 | C | Captions | 00:00:02:20 | 00:03:41:22 | Some captions break in the middle of a phrase (2/3, 5/6, 11/12, 18/19). | Within FS-12: two lines, 42 characters. Wording is right. |

**Sheet: Times**

| Job 1 and caption times, clip by clip |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Picture, narration and effects for Minh. Burn-in timecode, same out convention as the bay tab. |   |   |   |   |   |   |   |
| Clip (EDL event) | v07 in | v07 out | New in | New out | Shift |   |   |
| SH270 PIN\_IN\_v2 (027) | 00:02:17:04 | 00:02:21:24 | 00:02:10:11 | 00:02:15:01 | 6:23 earlier |   |   |
| SH280 PIN\_SEAT\_v2 (028) | 00:02:21:24 | 00:02:26:27 | 00:02:15:01 | 00:02:20:04 | 6:23 earlier |   |   |
| Narration 4.4 T2 (068) | 00:02:17:16 | 00:02:21:10 | 00:02:10:23 | 00:02:14:17 | 6:23 earlier |   |   |
| Narration 4.5 T1 (069) | 00:02:22:06 | 00:02:26:07 | 00:02:15:13 | 00:02:19:14 | 6:23 earlier |   |   |
| SFX\_PIN\_SEAT (095) | 00:02:23:24 | 00:02:24:03 | 00:02:17:01 | 00:02:17:10 | 6:23 earlier |   |   |
| SH250 BLEED\_B1\_v1 (025) | 00:02:10:11 | 00:02:13:27 | 00:02:20:04 | 00:02:23:20 | 9:23 later |   |   |
| SH260 GAUGE\_BLEED\_v1 (026) | 00:02:13:27 | 00:02:17:04 | 00:02:23:20 | 00:02:26:27 | 9:23 later |   |   |
| Narration 4.2 T1 (066) | 00:02:10:23 | 00:02:13:09 | 00:02:20:16 | 00:02:23:02 | 9:23 later |   |   |
| Narration 4.3 T1 (067) | 00:02:14:09 | 00:02:16:16 | 00:02:24:02 | 00:02:26:09 | 9:23 later |   |   |
| SFX\_AIR\_BLEED (094) | 00:02:11:21 | 00:02:17:04 | 00:02:21:14 | 00:02:26:27 | 9:23 later |   |   |
| Captions for Tariq. Elapsed time, already correct: do not multiply these by 1.001. |   |   |   |   |   |   |   |
| Caption, in new order | v07 in | v07 out | New in (burn-in) | New out (burn-in) | New in (VTT) | New out (VTT) | Text and settings |
| New, between 4 and 5 |   |   | 00:00:14:24 | 00:00:17:00 | 00:00:14.815 | 00:00:17.017 | \[alarm horn\] |
| 32 | 00:02:17:16 | 00:02:21:10 | 00:02:10:23 | 00:02:14:17 | 00:02:10.897 | 00:02:14.701 | Put block pin P-1 through the platen<br>frame, so the platen can't drop. |
| 33 | 00:02:22:06 | 00:02:26:07 | 00:02:15:13 | 00:02:19:14 | 00:02:15.569 | 00:02:19.606 | line:12%<br>Push the pin all the way in, until the<br>collar sits against the frame. |
| 29 | 00:02:10:23 | 00:02:13:09 | 00:02:20:16 | 00:02:23:02 | 00:02:20.674 | 00:02:23.210 | Open bleed valve B-1, and let the air<br>out. |
| 30 | 00:02:13:11 | 00:02:14:09 | 00:02:23:04 | 00:02:24:02 | 00:02:23.276 | 00:02:24.211 | \[air hissing\] |
| 31 | 00:02:14:09 | 00:02:16:16 | 00:02:24:02 | 00:02:26:09 | 00:02:24.211 | 00:02:26.446 | Watch the gauge until it reads zero. |

## LOTO-204\_v07\_release\_memo.docx

[Open the file](output/LOTO-204_v07_release_memo.docx) · Word document, 38 KB

**To:** Carol Parker **Date:** May 12, 2026 **Re:** LOTO-204, Lockout on Line 4: can v07 be released?

**No, v07 can't go out.** It is the finished mix of the cut Gary approved as v06, 3:52 long. In several places it teaches the lockout wrong, and part of the narration can't be heard at the kiosks. All of it can be fixed in Minh's Thursday session with no new narration and no change in length, so Friday noon still holds if the answers below come in. The session is full: only the 15-minute contingency is left.

##### Answers needed before Thursday 9:00

- **Austin, by Wednesday noon.** Give him his one render: SH370, the lock coming off. Nothing else can fix that shot. Also have him confirm that DISC_LOCK_v3 shows the handle at OFF.

- **Anita.** Her 4/24 approval was against the plant's Rev B. Rev C took effect May 7 and puts the platen pin in **before** the air is bled, because the platen comes down when the air is vented. Does she approve moving the video to that order, and changing the answer to knowledge check 3 to "Set block pin P-1"?

- **Gary.** He approved a cut that follows his old procedure. Is Rev C the copy posted at CP-4, and does he agree the video should match it? Tell him too that the red alarm stays but flashes slower, and that the end card waits.

If Anita or Gary hasn't answered by 9:00, I'd have Minh make the change anyway, since Rev C is in force, and hold the release until both have.

##### What we're fixing: must be right before anyone sees it

- **Stored energy order (2:10 to 2:27).** Pin first, then bleed, in picture, narration, captions and quiz.

- **Gauge (2:14).** We say wait for zero, then cut away at about 35 psi. It will reach zero.

- **Air valve V-2 (1:37).** The lever is shown opening while we say to close it.

- **Disconnect DS-4 (1:42).** The lock goes on with the handle at ON. A corrected shot is already rendered.

- **Lock removal (3:10).** Another worker's lock comes off, not the one Ortega put on.

- **Missing line (2:42).** "Now turn the selector back to off" was recorded but isn't in the mix.

- **Caption (2:17).** Reads "so the platen **can** drop." It should be "can't."

- **Kiosk sound (2:45 to 3:00).** On a single speaker the voice all but disappears for three lines, including "If anything moves, stop."

- **Red alarm (0:15).** It flashes five times a second, a seizure risk. The accessibility limit in our contracts is three.

In the same session: the label "Affected Empolyee," two stray frames of a render slate, one dull shot, two quiz pauses that stop just before their slates, and caption placement and timing.

##### What we're not fixing, and why

- **Gary's larger name on the end card.** It takes 20 minutes we don't have, and nobody is misled without it. It goes in the next revision. Until then the card will also still read "v07."

- **The two pickup lines that differ from the script.** Anita approved both on May 6.

- **The 11 freeze warnings in the auto QC.** All are deliberate holds. Smaller cosmetic points are in the log.

##### Also yours to settle

- The Spanish version is being built on this timeline and needs the same corrections.

- Our standard calls for a text alternative with the package. I found none in the folder. Does one exist?
