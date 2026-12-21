# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Carousel\_organ\_scale\_and\_MIDI.pdf

[Open the file](inputs/Carousel_organ_scale_and_MIDI.pdf) · PDF, 3 KB

```
Carousel organ: what it can play
A. Owens, Carousel Shop. Last changed July 2024, after the rebuild and the MIDI box.
35 playing notes and three traps. It has the notes below and no others. If a file asks for something that
is not here, nothing happens, you just get a hole. Note numbers are MIDI, middle C = C4 = 60, and they
are the pitch that sounds.
Division
MIDI ch.
Notes
Bass (stopped wood)
1
F2 (41), G2 (43), A2 (45), Bb2 (46), C3 (48), D3 (50), E3 (52)
Accompaniment (flutes)
2
F3 (53), F#3 (54), G3 (55), A3 (57), Bb3 (58), B3 (59), C4 (60), D4
(62), E4 (64)
Melody (violins and piccolos)
3
C5 (72), D5 (74), E5 (76), F5 (77), F#5 (78), G5 (79), A5 (81), Bb5
(82), B5 (83), C6 (84), D6 (86), E6 (88), F6 (89)
Trombones (wood, reed)
4
F3 (53), G3 (55), A3 (57), Bb3 (58), C4 (60), D4 (62)
Traps
10
Bass drum 36, snare 38 (single strokes, write a roll as repeated
strokes), cymbal 49
Things people get wrong
Loud and soft. There is none. Velocity is ignored, so are pedal, program changes and pitch bend. It
gets louder by having more pipes on.
Wind. Keep it to 10 pipes at once or the pitch sags. Traps do not count.
Repeats. Give a repeated note at least 80 ms of daylight before it plays again, or the valve stays open
and it slurs into one long note. Nothing shorter than 100 ms will speak at all.
Shortest strokes. Snare and bass drum are good to about 9 strokes a second.
Files. Standard MIDI file, type 0 or 1, with the tempo in it. The box plays from the first tick, so no
count-in and no empty bars at the front. It stops when the file stops.
Where it sits. Center of the carousel, about 40 ft from the bandstand, facing it. Building is open all
round and not heated. The blower runs the whole time we are open.
```

## Lantern\_Night\_2025\_wrap-up.docx

[Open the file](inputs/Lantern_Night_2025_wrap-up.docx) · Word document, 37 KB

#### Lantern Night 2025: wrap-up

Friday, November 28, 2025. Written up by Keisha Turner from the December 3 staff meeting. 214 staff on payroll that week, 61 working the event.

##### Numbers

| Year | Gate  | Temp at 6 pm | Temp at 6:30 | Temp at 7:30 | Sky                   |
|------|-------|--------------|--------------|--------------|-----------------------|
| 2023 | 2,870 | 33 F         | 31 F         | 29 F         | Clear                 |
| 2024 | 3,310 | 24 F         | 22 F         | 20 F         | Flurries, wind 12 mph |
| 2025 | 3,940 | 28 F         | 27 F         | 25 F         | Clear, calm           |

Temperatures are from the weather station on the pavilion roof.

##### What went well

- Gate was the best yet. Cocoa sold out at 7:10.

- People stayed for the organ. Anthony played four tunes after the band was done and the crowd around the carousel was six deep.

- Song cards came back in good shape, about 1,900 reusable. (Shirley: we will not reuse them, the words are changing for 2026.)

##### What did not

- The sing-along. Nobody knew when to start, so the front came in, then the back came in, and they were not on the same note. From the midway you could not pick out the tune at all. Sean says the band was playing lots of nice things but not the song.

- The lights and the band ended about four seconds apart. Lucas wants it on a fixed clock next year and Oscar agrees.

- Nine minutes was too long for people standing in the cold. Aim for under four.

- Two valves froze during the speeches. Speeches now go before the band walks up.

- The bandstand rail outlets tripped twice. Electrician moved them to their own breaker in February.

##### For 2026

Use the 1912 song that Shirley found in the office safe. It belongs to the park, was published in 1912 and has no strings on it. Print the chorus on the card. Keep the band to seven. Sandra asked if somebody could do something about the wind on the left side of the bandstand, and Facilities will hang canvas.

## Lantern\_Night\_2026\_cue\_sheet\_r7.xlsx

[Open the file](inputs/Lantern_Night_2026_cue_sheet_r7.xlsx) · Excel workbook, 10 KB

**Sheet: Cues**

| LANTERN NIGHT 2026 - lighting &amp; show control, rev 7 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| L. Porter, 10/12/26. Show time counts from LQ10 = 6:30:00 pm, Fri Nov 27. Format m:ss.t |   |   |   |   |   |   |   |
| Cue | Show time | Music hit? | What happens | Circuits | Fade (s) | Fired by | Note |
| LQ5 | -0:45.0 |   | Preset. House music out, announcer done | all at 60% | 3 | Lucas | Announcer: "Ladies and gentlemen, the lights, please" |
| LQ10 | 0:00.0 | HIT | Whole grove to black. First note of the band | 1-14 to zero | 0 | timecode | Starts the clock. Hard out, no fade |
| LQ14 | 0:08.0 | HIT | One lantern at the top of the carousel | 15 up | 1 | timecode | Battery unit on its own dimmer. One lamp, that is the whole look |
| LQ20 | 0:16.0 | HIT | Grove lanterns come up and start running | 1-7 up | 0.5 | timecode | 312 lanterns, runs creek end to midway |
| LQ22 | 0:24.0 |   | Lantern run doubles speed | 1-6 | auto | timecode | Auto follow |
| LQ26 | 0:33.0 |   | Ride bell, two pulls |   | - | Anthony | By hand. Has to ring before the motor, every ride, no exceptions |
| LQ30 | 0:36.0 | HIT | Carousel starts to turn, rounding boards lit | 8, 9 up | 0 | timecode | Takes about 12 s to get to speed |
| LQ34 | 0:48.0 |   | Carousel at full speed, mirrors on | 10 up | 4 | timecode |   |
| LQ40 | 1:08.5 | HIT | Organ front lights up. Organ file starts | 11 full, 5-7 to 40% | 0.5 | timecode | I fire the MIDI here |
| LQ50 | 1:33.0 | HIT | Organ front down to a glow, bandstand back to full | 7 full, 11 to 30% | 1 | timecode |   |
| LQ60 | 1:42.5 | HIT | Words on the barn wall. Crowd starts singing | 12 up | 0.5 | timecode | Song times are on the Words tab |
| LQ62 | 2:04.5 |   | Canopy starts to breathe, warm white | 13 at 35% | 8 | timecode |   |
| LQ65 | 2:26.5 | HIT | Second time through, canopy full amber | 13 full | 0.5 | timecode |   |
| LQ68 | 3:05.0 |   | Slow build under last lines | 1-13 | 10 | timecode |   |
| LQ70 | 3:16.0 | HIT | EVERYTHING on. The 60 ft spruce, all white | 1-14 full | 0 | timecode | The money shot. Photographer is cued off this |
| LQ75 | 3:20.0 |   | Fast chase, tree sparkle | all | auto | timecode | Keeps going to LQ90 |
| LQ90 | 3:30.5 | HIT | Last note. Bump to black, then straight back on | 1-14 | 0 | timecode | One flash |
| LQ95 | 3:34.5 |   | House look, ride opens to the public | all at 80% | 5 | Lucas |   |

**Sheet: Words**

| Time through | Line | On the wall | Sing from |
|---|---|---|---|
| 1 | 1 | When the lanterns light the grove, dear, | 1:42.5 |
| 1 | 2 | And the moon is on the hill, | 1:48.0 |
| 1 | 3 | Take my hand and ride beside me, | 1:53.5 |
| 1 | 4 | Round we go and never still; | 1:59.0 |
| 1 | 5 | Hear the organ, hear it playing | 2:04.5 |
| 1 | 6 | Just the way it used to play; | 2:10.0 |
| 1 | 7 | When the lanterns light the grove, dear, | 2:15.5 |
| 1 | 8 | We will ride the night away. | 2:21.0 |
| 2 | 1 | When the lanterns light the grove, dear, | 2:26.5 |
| 2 | 2 | And the moon is on the hill, | 2:32.0 |
| 2 | 3 | Take my hand and ride beside me, | 2:37.5 |
| 2 | 4 | Round we go and never still; | 2:43.0 |
| 2 | 5 | Hear the organ, hear it playing | 2:48.5 |
| 2 | 6 | Just the way it used to play; | 2:54.0 |
| 2 | 7 | When the lanterns light the grove, dear, | 2:59.5 |
| 2 | 8 | We will ride the night away. | 3:05.0 |
| 2 | 9 | Yes, we'll ride the night away! | 3:10.5 |
|   |   | (LQ70) | 3:16.0 |
| Each line fades in about half a second before its time. Words match the printed card. |   |   |   |

**Sheet: Circuits**

| Ckt | Breaker | Feeds | Load (A) |
|---|---|---|---|
| 1 | GR-1 | Grove lanterns 1-60, creek end | 6.2 |
| 2 | GR-2 | Grove lanterns 61-120 | 6.2 |
| 3 | GR-3 | Grove lanterns 121-190 | 7.1 |
| 4 | GR-4 | Grove lanterns 191-252 | 6.4 |
| 5 | GR-5 | Grove lanterns 253-288, picnic tables | 4 |
| 6 | GR-6 | Grove lanterns 289-312, midway arch | 2.9 |
| 7 | BS-1 | Bandstand: ceiling cans, stand lights, outlets on rail | 8.8 |
| 8 | CR-1 | Carousel rounding boards | 11.5 |
| 9 | CR-2 | Carousel sweeps | 9.7 |
| 10 | CR-3 | Carousel center mirrors | 5.3 |
| 11 | CR-4 | Organ front and figures | 3.8 |
| 12 | BW-1 | Barn wall projector shutter | 1.1 |
| 13 | CN-1 | Canopy strings | 13.6 |
| 14 | TR-1 | Spruce, all | 17.9 |
| 15 | batt. | Top lantern, carousel finial | 0.2 |

**Sheet: Notes**

- Pixel files are rendered and loaded. The contractor went home 10/9, so the times on this sheet are the times.
- A hit needs to land inside a quarter second either side of the cue. Past that it looks wrong from the path.
- Send me a list of bar numbers and tempos (decimals are fine) and I will build the click from it. Click goes to Sean and Oscar, in ear, two bars of count before LQ10.
- Organ: I can start one MIDI file at LQ40, and others at any cue marked HIT. Put the cue number in the file name. I can not start one anywhere else.
- The band is not on timecode and I can not chase you. If you drift the lights do not wait.
- Barn wall speakers carry the bandstand mics to the back path. 80 ms late at the spruce, nothing to be done about it.

## Lanterns\_1912\_sheet\_scan.pdf

[Open the file](inputs/Lanterns_1912_sheet_scan.pdf) · PDF, 673 KB

3 drawn or scanned pages (673 KB).

## Lanterns\_scan\_app\_export.musicxml

[Open the file](inputs/Lanterns_scan_app_export.musicxml) · music notation, 213 KB

```
Music notation (213 KB). Words in the score:
When the Lanterns Light the Grove When the Lanterns Light the Grove Voice Piano RH Piano LH Sum mer eve ning by the mill race, When the day's long work is done, Boys and girls come up the lane, dear, In the last gold of the sun; There's a wheel of paint ed po nies, There's a band be neath the trees, And a thou sand lan terns All a swing ing in the breeze. When the lan terns light the grove, dear, And the moon is on the hill, Take my hand and ride be side me, Round we go and nev er still; Hear the or gan, hear it play ing Just the way it used to play; When the lan terns light the grove, dear, We will ride the night a way.
```

## Organ\_service\_log.xlsx

[Open the file](inputs/Organ_service_log.xlsx) · Excel workbook, 6 KB

**Sheet: Organ log**

| Date | Hours | Work done | Pitch check (A pipe, Hz) | Air temp (F) | Parts | By |
|---|---|---|---|---|---|---|
| 2024-01-22 |   | Organ out of carousel, to heated shop for re-leathering |   |   |   | AO |
| 2024-03-14 |   | Back together. All ranks tuned and regulated in shop, set to concert pitch | 440.5 | 70 | Leather, hide glue | AO |
| 2024-04-19 | 0 | Reinstalled in carousel building (open sides). Blower belt aligned |   |   | Belt A-42 | AO |
| 2024-05-25 | 11 | Opening weekend. Snare beater spring replaced |   |   | Spring | AO |
| 2024-07-06 | 88 | MIDI box firmware 2.1. Roll frame still works, left in place |   |   |   | AO |
| 2024-09-02 | 171 | End of summer. Oiled crank, cleaned wind trunk |   |   | 3-in-1 | AO |
| 2025-04-26 | 171 | Spring start-up. Two accompaniment pipes re-seated |   |   |   | AO |
| 2025-06-14 | 203 | Bandmaster figure: arm rod re-bushed. Arm follows the snare drum valve, nods with the bass drum |   |   | Bushing | AO |
| 2025-08-09 | 264 | Pitch check before wedding. No pipes touched | 447.9 | 88 |   | AO |
| 2025-10-11 | 301 | Pitch check, cold morning. No pipes touched | 431.4 | 48 |   | AO |
| 2025-11-28 | 306 | Lantern Night, played 4 tunes alone after the band. Ran fine, governor steady |   |   |   | AO |
| 2026-04-25 | 306 | Spring start-up, pitch check. No pipes touched | 434.2 | 55 |   | AO |
| 2026-06-20 | 331 | Cymbal striker felt |   |   | Felt | AO |
| 2026-07-18 | 362 | Pitch check, hot. No pipes touched | 445.1 | 81 |   | AO |
| 2026-08-30 | 398 | Melody B (note 83) not speaking. Pouch torn. Plugged the hole, note is silent until repaired |   |   | Pouch leather on order, supplier says January | AO |
| 2026-09-19 | 412 | Checked all other notes by hand, all speak |   |   |   | AO |
| 2026-10-03 | 418 | Greased center pole bearing. Organ wind 8 in. at governor |   |   | Grease | AO |

## RE\_who\_is\_playing\_Lantern\_Night.eml

[Open the file](inputs/RE_who_is_playing_Lantern_Night.eml) · email, 2 KB

```
From: Oscar Morgan <omorgan@hassingersgrove.com>
To: Keisha Turner <kturner@hassingersgrove.com>
Cc: Arranging <arranging@hassingersgrove.com>
Date: Mon, 12 Oct 2026 21:47:08 -0400
Subject: RE: who is playing Lantern Night

Keisha,

Seven of us this year. All notes below are as the player reads them.

Cornet 1, me (B flat). We stroll the midway from 5:40 to 6:20 and then walk straight to the bandstand, so I will have some lip left but not a fresh one. G on top of the staff is fine. One A if it is worth it.

Cornet 2 (B flat), hired from the university, name to come. Good reader, has never seen this show. Keep it at or under the E at the top of the staff.

Reeds, Sandra Zhou. Alto sax, B flat clarinet (that beautiful old wooden Buffet) and the glockenspiel, which is set up next to her and is at A 440. People always ask for her clarinet. I would put her on it for the singing, so she floats over the top. She needs about eight seconds to change over, gloves and all.

Baritone horn, also hired, also TBA. Reads B flat treble clef only, so please no bass clef part. Good up to G on top of the staff.

Trombone, Carlos Petrov. Plain straight tenor, no trigger. Bass clef. Loves a smear. F above middle C is his ceiling outdoors.

Tuba, Jerry Elliott. BB flat, bass clef, reads at sounding pitch. F1 up to B flat 3. (He will tell you he can go lower. Not in November.)

Drums, Sean Hughes. Snare, bass drum on a pedal, one hung cymbal, temple blocks, sleigh bells. He has the click in his ear and so do I. Nobody else does.

We get one rehearsal, Tuesday the 24th at 6 pm, inside the pavilion, and this tune will get maybe 25 minutes of it. Everybody is on folding wire stands with one plug-in clip light each. Two pages side by side is what fits.

I want it to sound like a park band in about 1912, not like a movie. And please let people hear different folks in the band. Last year it was me on the tune from start to finish and I could not feel my face.

Oscar

> On Oct 12, 2026, at 4:15 PM, Keisha Turner wrote:
> Can you send me who is playing on the 27th and what I should know
> about each of them? Meeting is tomorrow at 10.
```

## Song\_card\_2026\_printed.pdf

[Open the file](inputs/Song_card_2026_printed.pdf) · PDF, 2 KB

```
SING WITH THE GROVE BAND
Lantern Night · Friday, November 27, 2026 · 6:30 pm
When the Lanterns Light the Grove
When the lanterns light the grove, dear,
And the moon is on the hill,
Take my hand and ride beside me,
Round we go and never still;
Hear the organ, hear it playing
Just the way it used to play;
When the lanterns light the grove, dear,
We will ride the night away.
Sing it TWICE!  Second time, finish big with one more:
Yes, we'll ride the night away!
First sung at the Carousel Pavilion in 1912.
Please keep this card, or leave it in the box by the arch.
Hassinger's Grove · Mifflinburg, Pa. · qty 8,000 · job 26-1147 · 10/06/26
```
