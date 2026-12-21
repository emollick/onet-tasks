# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EDL\_house\_notes.txt

[Open the file](inputs/EDL_house_notes.txt) · text, 1 KB

```
EDL notes for the suite                                    Luis, rev. Feb 2026

CMX 3600. Drop-frame record. Cuts only, one video track. 999 events max.

Record starts 01:00:00;00. Black between segments is an event too: reel BL.

Reels
  LINE     the switched show. Channel 1 (A) = announcers and handhelds.
           Channel 2 (A2) = lane and crowd mics.
  CAM1     cam 1 ISO, its own timecode
  CAM2     cam 2 ISO
  Server clips: the clip name is the reel name, timecode from 00:00:00;00.
           I know some are longer or have a dash. The suite doesn't mind.

Track column
  V  picture     A  channel 1     A2  channel 2     AA  both channels
  B  picture + channel 1     AA/V  picture + both channels

If picture and sound come from different places, write separate events with
the same record times. Out points are exclusive, so the out of one event is
the in of the next.

Use a comment line under an event if I need to know something:

001  SODSTING AA/V  C        00:00:00;00 00:00:05;00 01:11:20;00 01:11:25;00
002  LINE     AA/V  C        10:41:07;12 10:41:15;12 01:11:25;00 01:11:33;00
* REPLAY. BAKER, 6TH FRAME
003  CAM2     V     C        10:44:02;05 10:44:05;05 01:11:33;00 01:11:36;00
004  LINE     AA    C        10:44:02;05 10:44:05;05 01:11:33;00 01:11:36;00

I can put a corrected card or a caption over anything you like, but I need
the exact words and where it goes. Levels, dissolves, color and captions
happen here after your cut, so don't worry about those.
```

## QCT1215\_LINE\_log.xlsx

[Open the file](inputs/QCT1215_LINE_log.xlsx) · Excel workbook, 13 KB

**Sheet: LINE log**

| QUEEN CITY TENPINS   Show 1215, Spring Finals   LINE recorder log |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seneca Bluffs Lanes, Saturday April 11, 2026. Lanes 7 and 8. Logged by Luis Goldberg. LINE is the switched show, 29.97 drop-frame, time of day. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LINE channel 1 = Judith, Pedro and the handhelds. Channel 2 = lane and crowd mics. Score bug is burned into LINE all through play. It comes off the lane computer, about two seconds behind the pins. It is out for replays and interviews. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start = bowler set. Pins = ball reaches the pins. End = next thing happens. Bug is what it read at the End time (match 1 Crabtree-Tidwell, match 2 Tidwell-White). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Start | Release | Pins | End | Match | Frame | Ball | Bowler | Down | Left up | Bug | What it is | Notes |
| 1 | 12:58:00;02 |   |   | 12:58:20;00 |   |   |   |   |   |   |   | Bars / tone, line check |   |
| 2 | 12:59:41;12 |   |   | 13:00:19;00 |   |   |   |   |   |   |   | Judith and Pedro at the desk, 2-shot then singles | Take 2. Take 1 no good, Pedro's mic off. |
| 3 | 13:00:58;29 |   |   | 13:01:23;22 |   |   |   |   |   |   |   | Judith with Kyle at the ball return, white ball in his hands. 2-shot, push to the ball | Grabbed this while Kelly was building cam 1. Focus soft for first second. |
| 4 | 13:03:48;22 |   |   | 13:03:54;22 |   |   |   |   |   |   |   | Practice ends, lane machine off |   |
| 5 | 13:04:09;24 | 13:04:14;17 | 13:04:16;28 | 13:04:23;03 | 1 | 1 | 1 | Crabtree | 10 |   | 0-0 | Cam 1 behind, to pins |   |
| 6 | 13:04:54;03 | 13:04:59;07 | 13:05:01;29 | 13:05:06;18 | 1 | 1 | 1 | Tidwell | 10 |   | 0-0 | Cam 1 all the way |   |
| 7 | 13:05:27;16 | 13:05:33;07 | 13:05:35;23 | 13:05:39;26 | 1 | 2 | 1 | Crabtree | 10 |   | 0-0 | Cam 1 all the way |   |
| 8 | 13:05:54;29 | 13:06:00;28 | 13:06:03;19 | 13:06:08;15 | 1 | 2 | 1 | Tidwell | 9 | 10 | 0-0 | Cam 1 behind, to pins |   |
| 9 | 13:06:26;29 | 13:06:31;27 | 13:06:34;08 | 13:06:38;03 | 1 | 2 | 2 | Tidwell | 1 |   | 0-20 | Cam 1 behind, cut to face |   |
| 10 | 13:07:05;01 | 13:07:10;24 | 13:07:13;12 | 13:07:19;09 | 1 | 3 | 1 | Crabtree | 9 | 7 | 29-20 | Cam 1 all the way |   |
| 11 | 13:07:37;22 | 13:07:43;12 | 13:07:45;27 | 13:07:50;15 | 1 | 3 | 2 | Crabtree | 1 |   | 49-20 | Cam 2 face, cam 1 to pins |   |
| 12 | 13:07:51;22 |   |   | 13:08:00;26 |   |   |   |   |   |   |   | Replay: white ball at the 7 pin, low angle |   |
| 13 | 13:08:27;05 | 13:08:32;11 | 13:08:34;27 | 13:08:37;26 | 1 | 3 | 1 | Tidwell | 9 | 10 | 49-39 | Cam 2 address, cam 1 release |   |
| 14 | 13:08:53;04 | 13:08:59;06 | 13:09:01;28 | 13:09:04;28 | 1 | 3 | 2 | Tidwell | 1 |   | 49-39 | Cam 1 all the way |   |
| 15 | 13:09:26;26 | 13:09:32;25 | 13:09:35;07 | 13:09:41;16 | 1 | 4 | 1 | Crabtree | 10 |   | 69-39 | Wide, then pins |   |
| 16 | 13:10:00;09 | 13:10:05;28 | 13:10:08;06 | 13:10:17;16 | 1 | 4 | 1 | Tidwell | 8 | 7-10 | 69-57 | Cam 1 all the way | GREAT reaction, stay on her face |
| 17 | 13:10:18;26 |   |   | 13:10:27;26 |   |   |   |   |   |   |   | Replay: 7-10 from behind the pins |   |
| 18 | 13:10:45;10 | 13:10:50;17 | 13:10:53;06 | 13:10:58;23 | 1 | 4 | 2 | Tidwell | 0 | 7-10 | 69-65 | Wide, then pins |   |
| 19 | 13:11:14;20 | 13:11:20;27 | 13:11:23;05 | 13:11:29;10 | 1 | 5 | 1 | Crabtree | 10 |   | 69-65 | Cam 2 face, cam 1 to pins |   |
| 20 | 13:11:47;10 | 13:11:52;25 | 13:11:55;06 | 13:11:57;24 | 1 | 5 | 1 | Tidwell | 10 |   | 69-65 | Cam 1 behind, cut to face |   |
| 21 | 13:12:21;03 | 13:12:26;25 | 13:12:29;14 | 13:12:42;00 | 1 | 6 | 1 | Crabtree | 7 |   | 69-65 | Cam 1 all the way | DEAD BALL, short rack, Latoya waved it off. Re-racked. |
| 22 | 13:13:23;09 | 13:13:28;28 | 13:13:31;12 | 13:13:36;15 | 1 | 6 | 1 | Crabtree | 9 | 10 | 98-65 | Cam 1 behind, to pins |   |
| 23 | 13:13:54;11 | 13:14:00;10 | 13:14:02;19 | 13:14:06;28 | 1 | 6 | 2 | Crabtree | 1 |   | 118-65 | Cam 1 behind, to pins |   |
| 24 | 13:14:30;16 | 13:14:35;07 | 13:14:37;16 | 13:14:41;04 | 1 | 6 | 1 | Tidwell | 10 |   | 118-65 | Cam 2 address, cam 1 release |   |
| 25 | 13:15:11;06 | 13:15:16;02 | 13:15:18;15 | 13:15:24;01 | 1 | 7 | 1 | Crabtree | 7 | 4-7-10 | 135-65 | Cam 2 face, cam 1 to pins | Nice rack focus off Thuy to Kyle |
| 26 | 13:15:42;25 | 13:15:47;18 | 13:15:49;28 | 13:15:56;24 | 1 | 7 | 2 | Crabtree | 2 | 10 | 144-65 | Cam 1 all the way |   |
| 27 | 13:16:11;03 | 13:16:15;29 | 13:16:18;19 | 13:16:22;13 | 1 | 7 | 1 | Tidwell | 9 | 10 | 144-94 | Cam 1 all the way |   |
| 28 | 13:16:35;24 | 13:16:41;06 | 13:16:43;16 | 13:16:49;08 | 1 | 7 | 2 | Tidwell | 1 |   | 144-114 | Cam 2 face, cam 1 to pins |   |
| 29 | 13:17:04;12 | 13:17:09;10 | 13:17:11;22 | 13:17:15;01 | 1 | 8 | 1 | Crabtree | 10 |   | 144-114 | Cam 2 face, cam 1 to pins |   |
| 30 | 13:17:32;29 | 13:17:38;04 | 13:17:40;20 | 13:17:45;17 | 1 | 8 | 1 | Tidwell | 10 |   | 144-134 | Cam 2 address, cam 1 release |   |
| 31 | 13:18:06;03 |   |   | 13:23:13;17 |   |   |   |   |   |   |   | House PA up: Journey, "Don't Stop Believin'" | On A2. Doesn't get into the headsets. |
| 32 | 13:18:14;14 | 13:18:20;02 | 13:18:22;12 | 13:18:29;14 | 1 | 9 | 1 | Crabtree | 10 |   | 144-134 | Cam 1 behind, to pins |   |
| 33 | 13:18:51;28 | 13:18:58;04 | 13:19:00;13 | 13:19:06;18 | 1 | 9 | 1 | Tidwell | 9 | 10 | 144-134 | Cam 1 behind, to pins |   |
| 34 | 13:19:23;06 | 13:19:29;01 | 13:19:31;07 | 13:19:35;22 | 1 | 9 | 2 | Tidwell | 1 |   | 144-154 | Cam 2 address, cam 1 release |   |
| 35 | 13:20:02;00 | 13:20:08;08 | 13:20:10;15 | 13:20:16;18 | 1 | 10 | 1 | Crabtree | 9 | 10 | 173-154 | Cam 1 behind, to pins |   |
| 36 | 13:20:36;02 | 13:20:40;29 | 13:20:43;17 | 13:20:56;05 | 1 | 10 | 2 | Crabtree | 0 | 10 | 201-154 | Cam 1 all the way | Hold on him with the empty hand, lovely |
| 37 | 13:21:30;28 | 13:21:36;27 | 13:21:39;07 | 13:21:42;12 | 1 | 10 | 1 | Tidwell | 10 |   | 201-174 | Cam 2 face, cam 1 to pins |   |
| 38 | 13:22:03;04 | 13:22:09;02 | 13:22:11;10 | 13:22:17;06 | 1 | 10 | 2 | Tidwell | 10 |   | 201-174 | Cam 2 address, cam 1 release |   |
| 39 | 13:22:18;12 |   |   | 13:22:27;14 |   |   |   |   |   |   |   | Replay: Thuy's second strike in the tenth, slo-mo, messenger pin takes out the 10 |   |
| 40 | 13:22:47;22 | 13:22:53;29 | 13:22:56;10 | 13:23:06;17 | 1 | 10 | 3 | Tidwell | 9 | 10 | 201-203 | Wide, then pins | Handshake w/ Kyle at end |
| 41 | 13:23:40;16 |   |   | 13:24:12;24 |   |   |   |   |   |   |   | Judith with Thuy, lane side |   |
| 42 | 13:25:32;24 |   |   | 13:27:27;23 |   |   |   |   |   |   |   | Pro shop tip, Pedro on lane 4. Demo ball after "that corner" and after "across the lane" | One take. He was pleased with it. |
| 43 | 13:29:02;24 |   |   | 13:29:21;25 |   |   |   |   |   |   |   | Judith at the desk |   |
| 44 | 13:29:35;08 | 13:29:40;20 | 13:29:43;09 | 13:29:48;08 | 2 | 1 | 1 | Tidwell | 9 | 10 | 0-0 | Cam 2 address, cam 1 release |   |
| 45 | 13:29:59;11 | 13:30:04;07 | 13:30:06;21 | 13:30:11;21 | 2 | 1 | 2 | Tidwell | 1 |   | 0-0 | Wide, then pins |   |
| 46 | 13:30:39;23 | 13:30:45;00 | 13:30:47;07 | 13:30:54;01 | 2 | 1 | 1 | White | 10 |   | 0-0 | Cam 1 behind, to pins |   |
| 47 | 13:31:20;06 | 13:31:26;05 | 13:31:28;23 | 13:31:33;03 | 2 | 2 | 1 | Tidwell | 9 | 7 | 19-0 | Cam 1 all the way |   |
| 48 | 13:31:46;24 | 13:31:52;23 | 13:31:55;02 | 13:31:58;01 | 2 | 2 | 2 | Tidwell | 1 |   | 19-0 | Wide, then pins |   |
| 49 | 13:32:26;00 | 13:32:31;27 | 13:32:34;17 | 13:32:38;08 | 2 | 2 | 1 | White | 9 | 10 | 19-0 | Cam 1 behind, cut to face |   |
| 50 | 13:32:58;04 | 13:33:04;05 | 13:33:06;19 | 13:33:16;23 | 2 | 2 | 2 | White | 0 | 10 | 19-28 | Wide, then pins | Long look back at the pin |
| 51 | 13:33:28;25 |   |   | 13:36:19;22 |   |   |   |   |   |   |   | House PA up: The Trammps, "Disco Inferno" | On A2. |
| 52 | 13:33:32;25 | 13:33:38;24 | 13:33:41;13 | 13:33:45;25 | 2 | 3 | 1 | Tidwell | 10 |   | 39-28 | Cam 1 behind, cut to face |   |
| 53 | 13:34:10;02 | 13:34:14;27 | 13:34:17;13 | 13:34:22;04 | 2 | 3 | 1 | White | 10 |   | 39-28 | Cam 2 face, cam 1 to pins |   |
| 54 | 13:34:44;03 | 13:34:49;22 | 13:34:52;05 | 13:34:55;07 | 2 | 4 | 1 | Tidwell | 9 | 10 | 39-28 | Cam 1 all the way |   |
| 55 | 13:35:09;20 | 13:35:15;16 | 13:35:18;00 | 13:35:23;27 | 2 | 4 | 2 | Tidwell | 1 |   | 59-28 | Cam 2 address, cam 1 release |   |

… (29 more rows in the original file)

## QCT1215\_LINE\_transcript.csv

[Open the file](inputs/QCT1215_LINE_transcript.csv) · CSV table, 15 KB

| TC in | TC out | Speaker | Words |
|---|---|---|---|
| 12:59:42;25 | 12:59:49;17 | Hoffman | Good morning and welcome to Queen City Tenpins, from Seneca Bluffs Lanes here in South Buffalo. I'm Judith Hoffman. |
| 12:59:50;01 | 12:59:54;21 | Larson | And I'm Pedro Larson. Spring finals, Judith. I've been up since five. |
| 12:59:55;10 | 13:00:02;10 | Hoffman | Three bowlers left, two matches. Lose and you go home. The winner takes the fifteen-hundred-dollar check and the spring title. |
| 13:00:02;27 | 13:00:08;06 | Larson | And they're all a little nervous. I went and looked. Nobody's touching the doughnuts. |
| 13:00:08;23 | 13:00:17;01 | Hoffman | First up it's the two seed against the three. Yasmin White, who won this in the fall, waits for whoever's left standing. |
| 13:01:00;06 | 13:01:05;10 | Hoffman | Kyle, two bowling balls in the bag today. Tell me about the white one. |
| 13:01:05;28 | 13:01:10;06 | Crabtree | That's my dad's. He bowled Thursday nights here for thirty-one years. |
| 13:01:10;29 | 13:01:15;19 | Crabtree | His name's still on it. You can barely read it, but it's there. |
| 13:01:16;00 | 13:01:22;05 | Crabtree | I only throw it at spares. I figure he'd want to help with the hard ones. |
| 13:04:02;24 | 13:04:09;17 | Hoffman | Kyle Crabtree to start us off. Third seed, two-oh-eight average, and he drives a plow for the city. |
| 13:04:17;15 | 13:04:22;01 | Larson | Right up the middle of the pocket. That's how you say hello. |
| 13:04:48;28 | 13:04:54;16 | Hoffman | Thuy Tidwell, the two seed, out of Cheektowaga. She does payroll for a school district. |
| 13:05:02;15 | 13:05:05;08 | Hoffman | And that's a strike for a strike. |
| 13:05:23;16 | 13:05:28;19 | Larson | He likes to go quick. Watch how little time he spends up there. |
| 13:05:36;11 | 13:05:38;12 | Hoffman | There's a double for Kyle. |
| 13:06:04;08 | 13:06:07;19 | Larson | Ten pin. She was just a hair light. |
| 13:06:34;28 | 13:06:36;18 | Hoffman | And she covers it. |
| 13:07:02;20 | 13:07:05;17 | Hoffman | Kyle going for three in a row. |
| 13:07:14;08 | 13:07:18;04 | Larson | Oh, the seven pin stood there and looked at him. |
| 13:07:31;18 | 13:07:38;18 | Larson | Now watch the ball he picks up, Judith. That's the white one, his dad's. He only throws it at spares. |
| 13:07:46;16 | 13:07:49;17 | Hoffman | And it goes right where he sent it. |
| 13:07:52;04 | 13:07:56;27 | Larson | Look at that thing. No hook at all. Straight as a ruler. |
| 13:08:35;12 | 13:08:36;25 | Hoffman | Ten pin again. |
| 13:08:50;11 | 13:08:54;11 | Larson | Same shot as last time, just a little more speed. |
| 13:09:02;20 | 13:09:03;22 | Hoffman | Same result. |
| 13:09:24;11 | 13:09:27;14 | Hoffman | Forty-nine to thirty-nine, Kyle. He's on a spare. |
| 13:09:35;27 | 13:09:40;20 | Hoffman | And that's a strike. Sixty-nine for Kyle Crabtree, and he's working on more. |
| 13:09:57;22 | 13:10:00;24 | Larson | She's got to stay right with him here. |
| 13:10:08;24 | 13:10:10;18 | Larson | Oh, no. No. Seven-ten. |
| 13:10:11;08 | 13:10:14;17 | Hoffman | The bedposts. You can see her shoulders go. |
| 13:10:19;08 | 13:10:26;06 | Larson | Dead in the pocket and it just split on her. That's not a bad ball. That's just bowling. |
| 13:10:41;18 | 13:10:46;02 | Hoffman | There are people who've bowled their whole lives and never made this. |
| 13:10:54;01 | 13:10:57;21 | Hoffman | And she doesn't make it either. Open frame. Sixty-five. |
| 13:11:24;01 | 13:11:27;27 | Hoffman | Two in a row for Kyle. He can smell it. |
| 13:11:43;29 | 13:11:47;29 | Larson | Best thing you can do after a split is forget it. |
| 13:11:56;02 | 13:11:56;24 | Larson | Forgotten! |
| 13:12:29;29 | 13:12:33;22 | Hoffman | Hang on. Hang on, the official's got her hand up. |
| 13:12:34;13 | 13:12:40;21 | Larson | That rack was short. The nine pin never got set. Dead ball, he throws it again. |
| 13:13:20;01 | 13:13:23;09 | Hoffman | Full rack this time. Kyle on a double. |
| 13:13:32;01 | 13:13:35;03 | Larson | Nine. That delay didn't do him any favors. |
| 13:14:03;15 | 13:14:05;27 | Hoffman | White ball, spare. One-eighteen for Kyle. |
| 13:14:29;10 | 13:14:31;12 | Larson | She's been quiet over there. |
| 13:14:38;07 | 13:14:40;07 | Hoffman | Quiet, and that's a double. |
| 13:15:07;05 | 13:15:11;24 | Hoffman | Kyle's up by fifty-three on the board, but Thuy's sitting on two strikes. |
| 13:15:19;05 | 13:15:23;04 | Larson | He's gone through the nose. Four, seven, ten. That's trouble. |
| 13:15:39;23 | 13:15:42;22 | Larson | Take two and get out of there. |
| 13:15:50;16 | 13:15:55;27 | Hoffman | He takes two. Kyle's first open of the day, and he's at one forty-four. |
| 13:16:19;05 | 13:16:21;00 | Hoffman | Nine. Ninety-four for Thuy. |
| 13:16:33;20 | 13:16:36;25 | Larson | This is the one she's made twice already. |
| 13:16:44;12 | 13:16:48;04 | Hoffman | Three times. One-fourteen. All of a sudden it's a match. |
| 13:17:12;13 | 13:17:13;26 | Hoffman | And he answers. |
| 13:17:30;10 | 13:17:33;10 | Larson | She's not going to give it back. |
| 13:17:41;08 | 13:17:44;14 | Hoffman | She answers right back. Ten pins between them. |
| 13:18:12;03 | 13:18:15;18 | Hoffman | Ninth frame. Kyle with a strike in his pocket. |
| 13:18:23;05 | 13:18:28;00 | Larson | What a ball. That's two, and he's got the tenth to play with. |
| 13:18:50;02 | 13:18:52;06 | Hoffman | She has to keep up. |
| 13:19:01;04 | 13:19:05;16 | Larson | The ten pin. It's been standing there waiting for her all day. |
| 13:19:31;22 | 13:19:34;15 | Hoffman | Spare. One fifty-four, with a spare working. |
| 13:19:56;01 | 13:20:03;05 | Hoffman | Kyle Crabtree in the tenth, on a double. A mark here and he makes her bowl a perfect finish. |

… (116 more rows in the original file)

## QCT1215\_camera\_report.pdf

[Open the file](inputs/QCT1215_camera_report.pdf) · PDF, 5 KB

```
Camera report: show 1215, Spring Finals
Tifft Street Television. Seneca Bluffs Lanes, Saturday, April 11, 2026. Kelly Arnold, cameras 1 and 2 (cam 2 locked
on the rail when I was on 1, operated otherwise).
CAM 1 (behind the approach, long lens)
1080i 29.97. Genlocked to the switcher. Timecode: REC RUN, NDF. Clean, no bug. Guide audio only. Frame: bowler
head to toe from behind, then I follow the ball down and hold on the pins. Overheads are out of frame. Follows every
ball while rolling.
Card
Clip
CAM 1 TC at
start
CAM 1 TC at
strobe
LINE TC at
same strobe
CAM 1 TC at
end
Notes
A
C0001
01:00:00:00
01:00:11:12
13:02:50;04
01:36:25:11
Card full. Changed it between the
sixth and seventh of the title match,
re-strobed when back up.
B
C0002
01:36:25:11
01:36:31:17
13:40:02;24
01:45:22:27
Rolling again before Thuy's second
ball in the seventh. Stopped after the
hug.
Strobe is Luis firing the still camera flash at the pin deck. One white frame, all recorders see it.
CAM 2 (approach front, faces, crowd)
1080i 29.97. Timecode: jammed to LINE, DF, time of day. Checked at wrap, dead on. Clean, no bug. Guide audio
only. Rolled on one card from 12:58 until the wrap. On every ball it is the bowler from the front, address and release,
then the face. Picks I marked as I went:
LINE / CAM 2 TC
What
12:58:30;00 to 12:58:51;29
Doors, people coming in, coats, snow brush on a bag
12:59:04;10 to 12:59:18;10
Ball return, hands, rosin bags
13:03:53;22 to 13:04:05;24
Kyle putting the white ball on the return
13:06:03;19 to 13:06:10;19
Thuy, small nod
13:09:35;07 to 13:09:43;07
Kyle turns from the strike, walks to camera. Good one
13:10:07;06 to 13:10:18;06
Thuy on the 7-10. Shoulders drop. Pins not in the shot
13:12:53;08 to 13:13:13;09
Mechanic at the machine, everybody waiting
13:17:48;17 to 13:17:57;17
Yasmin watching from the settee, arms folded
13:20:43;02 to 13:20:56;02
Kyle misses. Empty hand stays up. Very good
13:22:56;10 to 13:23:12;12
Thuy and Kyle, handshake, hug
13:23:18;17 to 13:23:32;17
Crowd on their feet, clapping. Overhead monitor behind them, FINAL 201-203, easy to read
13:25:20;12 to 13:25:44;11
Crowd, seated, talking, a little kid with fries. No monitors
13:30:28;23 to 13:30:38;23
Yasmin tightens wrist brace
13:33:06;19 to 13:33:16;19
Yasmin stares down the lane at the 10 pin
13:34:09;02 to 13:34:20;02
Yasmin address and release from the front, intense
13:37:05;27 to 13:37:14;27
Yasmin, hands on hips, waiting on that pin
13:39:21;26 to 13:39:45;21
Thuy, the second 7-10, address right through to walking back. From the front, pins not in the
shot. Hand over her mouth, then she laughs
13:42:15;29 to 13:42:27;29
Yasmin fist pump. I'm wide, the overhead monitor is in the top of frame
13:42:29;19 to 13:42:42;19
Latoya and the mechanic at the scorer's table, pointing at the screen
13:46:16;18 to 13:46:30;18
Thuy strikes out, both arms, then can't look
13:48:17;21 to 13:48:26;21
Thuy staring at the floor for Yasmin's last ball. Looks up when the crowd goes
13:48:27;21 to 13:48:42;21
The hug
13:52:20;00 to 13:52:36;29
Check, trophy shelf, shoes going back over the counter
Deck camera (behind the pins) feeds replay and the switcher only. It was not recorded on its own.   K. Arnold, 4/11/26
```

## QCT1215\_lane\_computer\_export.csv

[Open the file](inputs/QCT1215_lane_computer_export.csv) · CSV table, 2 KB

| seq | clock | lane | match | bowler | frame | ball | pins\_read | status | total\_posted |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13:04:18 | 7 | 1 | CRABTREE | 1 | 1 | 10 | OK |   |
| 2 | 13:05:03 | 8 | 1 | TIDWELL | 1 | 1 | 10 | OK |   |
| 3 | 13:05:37 | 8 | 1 | CRABTREE | 2 | 1 | 10 | OK |   |
| 4 | 13:06:05 | 7 | 1 | TIDWELL | 2 | 1 | 9 | OK |   |
| 5 | 13:06:35 | 7 | 1 | TIDWELL | 2 | 2 | 1 | OK | 20 |
| 6 | 13:07:14 | 7 | 1 | CRABTREE | 3 | 1 | 9 | OK | 29 |
| 7 | 13:07:47 | 7 | 1 | CRABTREE | 3 | 2 | 1 | OK | 49 |
| 8 | 13:08:36 | 8 | 1 | TIDWELL | 3 | 1 | 9 | OK | 39 |
| 9 | 13:09:03 | 8 | 1 | TIDWELL | 3 | 2 | 1 | OK | 39 |
| 10 | 13:09:36 | 8 | 1 | CRABTREE | 4 | 1 | 10 | OK | 69 |
| 11 | 13:10:09 | 7 | 1 | TIDWELL | 4 | 1 | 8 | OK | 57 |
| 12 | 13:10:54 | 7 | 1 | TIDWELL | 4 | 2 | 0 | OK | 65 |
| 13 | 13:11:24 | 7 | 1 | CRABTREE | 5 | 1 | 10 | OK | 69 |
| 14 | 13:11:56 | 8 | 1 | TIDWELL | 5 | 1 | 10 | OK | 65 |
| 15 | 13:12:30 | 8 | 1 | CRABTREE | 6 | 1 | 7 | RESET | 69 |
| 16 | 13:13:32 | 8 | 1 | CRABTREE | 6 | 1 | 9 | OK | 98 |
| 17 | 13:14:04 | 8 | 1 | CRABTREE | 6 | 2 | 1 | OK | 118 |
| 18 | 13:14:39 | 7 | 1 | TIDWELL | 6 | 1 | 10 | OK | 65 |
| 19 | 13:15:20 | 7 | 1 | CRABTREE | 7 | 1 | 7 | OK | 135 |
| 20 | 13:15:51 | 7 | 1 | CRABTREE | 7 | 2 | 2 | OK | 144 |
| 21 | 13:16:20 | 8 | 1 | TIDWELL | 7 | 1 | 9 | OK | 94 |
| 22 | 13:16:45 | 8 | 1 | TIDWELL | 7 | 2 | 1 | OK | 114 |
| 23 | 13:17:13 | 8 | 1 | CRABTREE | 8 | 1 | 10 | OK | 144 |
| 24 | 13:17:42 | 7 | 1 | TIDWELL | 8 | 1 | 10 | OK | 134 |
| 25 | 13:18:23 | 7 | 1 | CRABTREE | 9 | 1 | 10 | OK | 144 |
| 26 | 13:19:01 | 8 | 1 | TIDWELL | 9 | 1 | 9 | OK | 134 |
| 27 | 13:19:32 | 8 | 1 | TIDWELL | 9 | 2 | 1 | OK | 154 |
| 28 | 13:20:12 | 8 | 1 | CRABTREE | 10 | 1 | 9 | OK | 173 |
| 29 | 13:20:45 | 8 | 1 | CRABTREE | 10 | 2 | 0 | OK | 201 |
| 30 | 13:21:40 | 7 | 1 | TIDWELL | 10 | 1 | 10 | OK | 174 |
| 31 | 13:22:12 | 7 | 1 | TIDWELL | 10 | 2 | 10 | OK | 174 |
| 32 | 13:22:57 | 7 | 1 | TIDWELL | 10 | 3 | 9 | OK | 203 |
| 33 | 13:29:44 | 7 | 2 | TIDWELL | 1 | 1 | 9 | OK |   |
| 34 | 13:30:08 | 7 | 2 | TIDWELL | 1 | 2 | 1 | OK |   |
| 35 | 13:30:48 | 8 | 2 | WHITE | 1 | 1 | 10 | OK |   |
| 36 | 13:31:30 | 8 | 2 | TIDWELL | 2 | 1 | 9 | OK | 19 |
| 37 | 13:31:56 | 8 | 2 | TIDWELL | 2 | 2 | 1 | OK | 19 |
| 38 | 13:32:36 | 7 | 2 | WHITE | 2 | 1 | 9 | OK |   |
| 39 | 13:33:08 | 7 | 2 | WHITE | 2 | 2 | 0 | OK | 28 |
| 40 | 13:33:42 | 7 | 2 | TIDWELL | 3 | 1 | 10 | OK | 39 |
| 41 | 13:34:18 | 8 | 2 | WHITE | 3 | 1 | 10 | OK | 28 |
| 42 | 13:34:53 | 8 | 2 | TIDWELL | 4 | 1 | 9 | OK | 39 |
| 43 | 13:35:19 | 8 | 2 | TIDWELL | 4 | 2 | 1 | OK | 59 |
| 44 | 13:35:55 | 7 | 2 | WHITE | 4 | 1 | 10 | OK | 28 |
| 45 | 13:36:38 | 7 | 2 | TIDWELL | 5 | 1 | 10 | OK | 79 |
| 46 | 13:37:08 | 8 | 2 | WHITE | 5 | 1 | 8 | OK | 56 |
| 47 | 13:37:42 | 8 | 2 | WHITE | 5 | 2 | 2 | OK | 76 |
| 48 | 13:38:15 | 8 | 2 | TIDWELL | 6 | 1 | 10 | OK | 79 |
| 49 | 13:38:54 | 7 | 2 | WHITE | 6 | 1 | 10 | OK | 96 |
| 50 | 13:39:33 | 7 | 2 | TIDWELL | 7 | 1 | 8 | OK | 107 |
| 51 | 13:40:17 | 7 | 2 | TIDWELL | 7 | 2 | 1 | OK | 135 |
| 52 | 13:40:47 | 8 | 2 | WHITE | 7 | 1 | 9 | OK | 96 |
| 53 | 13:41:12 | 8 | 2 | WHITE | 7 | 2 | 1 | OK | 116 |
| 54 | 13:41:46 | 8 | 2 | TIDWELL | 8 | 1 | 10 | OK | 135 |
| 55 | 13:42:17 | 7 | 2 | WHITE | 8 | 1 | 10 | OK | 136 |
| 56 | 13:43:25 | 7 | 2 | TIDWELL | 9 | 1 | 9 | OK | 135 |
| 57 | 13:43:55 | 7 | 2 | TIDWELL | 9 | 2 | 1 | OK | 155 |
| 58 | 13:44:36 | 8 | 2 | WHITE | 9 | 1 | 10 | OK | 136 |
| 59 | 13:45:18 | 8 | 2 | TIDWELL | 10 | 1 | 10 | OK | 175 |

… (5 more rows in the original file)

## QCT1215\_score\_cards.png

[Open the file](inputs/QCT1215_score_cards.png) · picture, 109 KB

Picture, 1512 x 1304 pixels (109 KB).

## QCT1215\_server\_clips.xlsx

[Open the file](inputs/QCT1215_server_clips.xlsx) · Excel workbook, 7 KB

**Sheet: Server**

| Show 1215  Server clips, ready to cut in |   |   |   |   |   |
|---|---|---|---|---|---|
| Every clip is 29.97 drop-frame and starts at 00:00:00;00. Judith voiced the tease and the bridges right after the wrap, off the cards. Cards made from the lane computer export, Saturday night. LG |   |   |   |   |   |
| Clip | What it is | Length | Has | Words | Notes |
| OPEN | Show open, spring version | 00:00:20;00 | V A1 A2 | (music, show announcer) "From Buffalo, New York, this is Queen City Tenpins!" |   |
| TEASEVO | Judith, cold tease. Voice only, no picture | 00:00:16;00 | A1 | Today on Queen City Tenpins: a plow driver, a payroll clerk, and a champion who hasn't lost a match since October. Two of them are going home empty-handed. It's the spring finals, and it starts right now. |   |
| BBOPEN | Presenting sponsor billboard, opening | 00:00:10;00 | V A1 A2 | Queen City Tenpins is presented by Ebenezer Heating and Cooling. Warm in January, cool in July, and somebody always answers the phone. |   |
| BBCLOSE | Presenting sponsor billboard, closing | 00:00:10;00 | V A1 A2 | Queen City Tenpins has been presented by Ebenezer Heating and Cooling. |   |
| BUMP | Logo bump, coming back from break | 00:00:04;00 | V A1 A2 | (music) | Optional |
| SODSTING | Strike of the Day sting, cut your replay on the end | 00:00:05;00 | V A1 A2 | Here's your Fillmore Avenue Pizza Strike of the Day. |   |
| ROUNDUP | Around the Houses, league scores week of April 6 | 00:02:20;00 | V A1 A2 | (Pedro, finished piece) | Locked. Runs as is. |
| SPOTA1 | Ebenezer Heating and Cooling :30 | 00:00:30;00 | V A1 A2 |   |   |
| SPOTA2 | Fillmore Avenue Pizza :30 | 00:00:30;00 | V A1 A2 |   |   |
| SPOTB1 | Dabrowski Auto Glass :30 | 00:00:30;00 | V A1 A2 |   |   |
| SPOTB2 | Old First Ward Credit Union :30 | 00:00:30;00 | V A1 A2 |   |   |
| BRG1-04 | Score card + Judith bridge, going into frame 4, match 1 | 00:00:06;05 | V A1 A2 | Going to the fourth. Kyle forty-nine, Thuy thirty-nine, and they've both got a spare working. |   |
| BRG1-06 | Score card + Judith bridge, going into frame 6, match 1 | 00:00:07;16 | V A1 A2 | We're into the sixth. Kyle's at sixty-nine and sitting on a double. Thuy's at sixty-five with a strike working. |   |
| BRG1-07 | Score card + Judith bridge, going into frame 7, match 1 | 00:00:06;15 | V A1 A2 | On to the seventh. Kyle one-eighteen, with a spare. Thuy sixty-five, and she's on a double. |   |
| BRG1-09 | Score card + Judith bridge, going into frame 9, match 1 | 00:00:06;15 | V A1 A2 | Ninth frame. Kyle one forty-four, Thuy one thirty-four, and a strike working for each of them. |   |
| BRG1-10 | Score card + Judith bridge, going into frame 10, match 1 | 00:00:07;27 | V A1 A2 | We go to the tenth. Thuy's at one fifty-four with a spare working. Kyle's at one forty-four, on a double. |   |
| BRG2-04 | Score card + Judith bridge, going into frame 4, match 2 | 00:00:06;05 | V A1 A2 | The title match, going to the fourth. Thuy thirty-nine, Yasmin twenty-eight, strikes working for both. |   |
| BRG2-05 | Score card + Judith bridge, going into frame 5, match 2 | 00:00:07;16 | V A1 A2 | We're into the fifth. Thuy's at fifty-nine with a spare working. Yasmin's at twenty-eight, but she's on a double. |   |
| BRG2-06 | Score card + Judith bridge, going into frame 6, match 2 | 00:00:06;05 | V A1 A2 | On to the sixth. Thuy seventy-nine, with a strike working. Yasmin seventy-six, with a spare. |   |
| BRG2-07 | Score card + Judith bridge, going into frame 7, match 2 | 00:00:06;15 | V A1 A2 | Seventh frame. Yasmin ninety-six, with a strike working. Thuy's at seventy-nine, but she's on a double. |   |
| BRG2-08 | Score card + Judith bridge, going into frame 8, match 2 | 00:00:05;25 | V A1 A2 | Into the eighth. Thuy one thirty-five. Yasmin one-sixteen, and she's got a spare working. |   |
| BRG2-09 | Score card + Judith bridge, going into frame 9, match 2 | 00:00:06;15 | V A1 A2 | Ninth frame of the title match. Yasmin one thirty-six, Thuy one thirty-five, strikes working for both. |   |
| BRG2-10 | Score card + Judith bridge, going into frame 10, match 2 | 00:00:07;27 | V A1 A2 | We go to the tenth. Thuy one fifty-five with a spare working. Yasmin one thirty-six, and she's on a double. |   |
| NATBED | Lane ambience, seven pairs going, no PA, no voices | 00:03:00;02 | A2 |   | Picked up at noon before doors. Loopable. |
| CREDLONG | Credits, long. Crew 0:18, thank-yous 0:09, then consideration card 0:06 with Judith reading it | 00:00:33;00 | V A1 A2 | Promotional consideration provided by Seneca Bluffs Lanes and Red Jacket Bowling Supply. (last 6 sec) |   |
| CREDSHRT | Credits, short. Crew only, music | 00:00:18;00 | V A1 A2 |   |   |
| PCTAG | Consideration card on its own with Judith reading it | 00:00:06;00 | V A1 A2 | Promotional consideration provided by Seneca Bluffs Lanes and Red Jacket Bowling Supply. |   |

## QCT1215\_sponsor\_sheet.docx

[Open the file](inputs/QCT1215_sponsor_sheet.docx) · Word document, 37 KB

#### Sponsor sheet: show 1215, Spring Finals

Updated April 9, 2026. Monique Guerrero, monique@tifftstreettv.com

##### Paid

| Sponsor                      | What they bought                                                                    | Where it goes                                                                      |
|------------------------------|-------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| Ebenezer Heating and Cooling | Presenting sponsor. Two :10 billboards. One :30.                                    | Opening billboard in the first two minutes. Closing billboard in the last segment. |
| Fillmore Avenue Pizza        | Strike of the Day: the sting, then one strike on replay, in full. One :30.          | Second or third segment.                                                           |
| Kaisertown Pro Shop          | Pro shop tip with Pedro. At least 1:15 on air, with the shop name and street in it. | Any segment.                                                                       |
| Dabrowski Auto Glass         | One :30.                                                                            |                                                                                    |
| Old First Ward Credit Union  | One :30.                                                                            |                                                                                    |

The :30s run as two pairs, A1 with A2 and B1 with B2. One pair in the first half of the show, one pair in the second half. Both pairs need to be clear of the last segment.

##### Trade, no cash

| Who                       | What we get                                                                       | On air   |
|---------------------------|-----------------------------------------------------------------------------------|----------|
| Seneca Bluffs Lanes       | Lanes 7 and 8, power, lane mechanic, all day, no charge. They would bill \$1,400. | As usual |
| Red Jacket Bowling Supply | Shirts and bags for the finalists, two bowling balls for the prize shelf.         | As usual |

##### Our own

Around the Houses (league scores, 2:20) runs every week, whole. Not in the last segment. The houses watch for their names.

## SF-26-03\_official\_score\_sheet.pdf

[Open the file](inputs/SF-26-03_official_score_sheet.pdf) · PDF, 3 KB

```
Seneca Bluffs Lanes: official score sheet
Spring Finals, television pair (lanes 7 and 8). Saturday, April 11, 2026. Sheet SF-26-03.
Semifinal. Crabtree bowls first.
Bowler
1
2
3
4
5
6
7
8
9
10
Total
Kyle Crabtree
3 seed, avg 208
X
29
X
49
9  /
69
X
98
X
118
9  /
135
7  2
144
X
173
X
192
9  -
201
201
Thuy Tidwell
2 seed, avg 203
X
20
9  /
39
9  /
57
8  -
65
X
94
X
114
9  /
134
X
154
9  /
174
X  X  9
203
203
Final. Tidwell bowls first, White's choice.
Bowler
1
2
3
4
5
6
7
8
9
10
Total
Thuy Tidwell
2 seed, avg 203
9  /
19
9  /
39
X
59
9  /
79
X
107
X
126
8  1
135
X
155
9  /
175
X  X  X
205
205
Yasmin White
1 seed, avg 214
X
19
9  -
28
X
57
X
77
9  /
97
X
117
9  /
137
X
166
X
186
9  /  8
204
204
Officials' notes
1. Semifinal, frame 6, Crabtree: first ball thrown at a short rack (9 pin not set). Dead ball. Full rack set and ball rebowled.
2. Final, frame 5, White: lane computer read 8 on first ball. Video shows 9, the 6 pin fell late on its own. Count is 9. Corrected at the table after frame 8.
3. Champion: Thuy Tidwell. Check no. 2207, $1,500.00, presented on the day.
Latoya Garza, tournament director and official scorer     L. Garza     4/11/2026
```

## WQNF\_delivery\_sheet\_1215.pdf

[Open the file](inputs/WQNF_delivery_sheet_1215.pdf) · PDF, 3 KB

```
WQNF 26 Buffalo: program delivery sheet
Local and leased programs. Revision 9, January 2026.
Program
Queen City Tenpins, show 1215 (Spring Finals)
Producer
Tifft Street Television, Buffalo, NY
Air date
Saturday, April 18, 2026, 11:30 a.m. One repeat: Sunday, April 26, 6:00 a.m. Streams on the station site for 60
days after first air.
File due
Thursday, April 16, 5:00 p.m.
Timing
Net program is 20:00;00, drop-frame, no frames over and no frames under. Net program is everything you deliver
except the black between segments. It includes your own commercials, billboards and credits.
Four segments, three breaks. No segment shorter than 4:00 or longer than 7:00. Put exactly two seconds of black
and silence between segments. We roll our breaks from the black.
Program starts at 01:00:00;00. First frame of program is first frame of picture. No bars, slate or countdown in the file.
Picture and sound
1080i 59.94, upper field first, 29.97 drop-frame. XDCAM HD422 50 Mb/s in MXF OP1a. Titles inside the 90% safe
area. No clipped whites, no black holes: any unplanned black over two frames is a reject.
Stereo. Integrated loudness -24 LKFS, plus or minus 2. True peak no higher than -2 dBTP.
CEA-608/708 captions in the file, made from the final cut.
Rights
The producer warrants that all music, pictures and other material in the program is cleared for broadcast and for
streaming. The station's own licenses do not stand in for the producer's clearances.
Files that miss on timing are sent back. There is no operator here on Friday night or Saturday morning to fix one.
```
