# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TEL-0417\_rev6\_audio\_source\_requirements.pdf

[Open the file](inputs/TEL-0417_rev6_audio_source_requirements.pdf) · PDF, 66 KB

```
--- page 1 of 2 ---
TEL-0417 Rev. 6
Page 1 of 2
Overhead Paging System: Audio Source Requirements
Alafia River Medical Center, Tampa, FL  |  Telecommunications  |  Document TEL-0417, Rev. 6  |  Effective 3 August 2026
 |  R. Schultz
1. Purpose
Applies to any recorded audio loaded into the overhead paging system other than a live page: chimes, announcements,
observances, seasonal music. Vendors supply files to this document. Telecom loads them.
2. How the system plays a file
Files sit in numbered slots on the message repeater at the PBX room (Bldg A, B-114). A button or a contact closure plays a
slot once, start to finish. The amplifiers sleep between pages and their output relays take about 0.4 s to close, so anything
in the first moments of a file is lost. A live page or an alert tone always interrupts a recorded file. The system is mono
throughout.
3. File requirements
Item
Requirement
Format
WAV, PCM, 16-bit, 44.1 kHz, mono
File name
Slot name exactly as assigned, capitals, .WAV. Birth chime audition slots: BIRTH_01 to BIRTH_06
Head
0.5 s of silence before the first sound
Length
20.0 s maximum for the whole file, including the silence at the head and the ring-out
Tail
Natural ring-out to silence inside the file. No clipped or abruptly faded endings
Peak level
No sample above −3 dBFS
Loudness
−22 LUFS integrated, ±1 LU (BS.1770, mono file measured as one channel)
4. Alert tones
4.1  The tones in Table 1 are reserved. The Code Committee (policy EOC-112) does not allow them to be changed, and
staff are trained to react to them by pitch and pattern. A line recording of all four, in table order, is available from
Telecom as overhead_alert_tones_reference.wav.
4.2  No note in a recorded file, in the tune or in any accompaniment, may have a fundamental within 3% of a frequency in
Table 1. Overtones are not counted.
Table 1. Reserved alert tones
Alert
Frequency
Pattern
Starts at (in recording)
Code Blue
800 Hz and 1,000 Hz
Alternating, 0.25 s each
0:00.5
Fire
520 Hz (square wave)
Three 0.5 s pulses, 0.5 s apart, 1.5 s pause,
repeat
0:06.5
Code Pink (infant security)
660 Hz
Short, short, long, repeat
0:15.0
Rapid Response
440 Hz
Three 0.4 s pulses, pause, repeat
0:21.0
5. What the ceiling speakers reproduce
8-inch ceiling speakers on a 70 V line, measured on axis at 1 m in corridor 3-West on 11 June 2026 (pink noise, one-third
octave). Figures include the paging amplifier’s fixed filters. Treat anything below 250 Hz or above 6.3 kHz as not there.
Table 2. Response, dB relative to 1 kHz
Hz
100
125
160
200
250
315
400
500
630
800
1,000
dB
-26
-20
-14
-8
-3
-1
0
0
0
+1
0

--- page 2 of 2 ---
TEL-0417 Rev. 6
Page 2 of 2
Hz
1,250
1,600
2,000
2,500
3,150
4,000
5,000
6,300
8,000
10,000
dB
0
+1
+2
+2
+1
0
-2
-5
-12
-22
6. Zones
Birth chime column as requested by the Birth Chime Workgroup. Ambient levels are mid-corridor averages from the June
2026 walk-through.
Table 3. Paging zones
Zone
Area
Speakers
Ambient, day
(dBA)
Ambient, night
(dBA)
Birth chime
01
Main lobby and gift shop
14
61
48
Yes
02
Cafeteria
10
66
45
Yes
03
1-East imaging
12
56
47
Yes
04
1-West outpatient and registration
16
59
44
Yes
05
Emergency Dept.
18
64
60
No
06
2-East surgery waiting
8
55
46
Yes
07
2-West OR suite and PACU
15
58
52
No
08
3-East labor and delivery
12
54
49
Yes
09
3-West postpartum
14
50
43
Yes, 7a–9p only
10
3-North NICU
9
52
50
No
11
4-East med-surg
14
55
45
Yes, 7a–9p only
12
4-West palliative care
10
48
41
No
13
5-East ICU
11
57
54
No
14
Parking garage elevators
6
63
52
Yes
7. Revision history
Rev.
Date
Change
6
3 Aug 2026
Zone table updated; birth chime column and audition slots added (Workgroup request)
5
22 Jun 2026
Speaker response replaced with June measurements
4
14 Jan 2025
Fire tone changed to 520 Hz with new panel
3
9 Sep 2022
Loudness requirement added; length limit cut from 30 s to 20 s
```

## chime\_workgroup\_notes\_2026-08-25.docx

[Open the file](inputs/chime_workgroup_notes_2026-08-25.docx) · Word document, 38 KB

#### Birth Chime Workgroup: Meeting Notes

Alafia River Medical Center  
Tuesday, 25 August 2026, 2:00–3:10 p.m., Conference Room 3C  
Notes by Sandra Guerrero

Present: Sandra Guerrero (Patient Experience, chair), Heather Silva RN (Labor and Delivery), Diana Myers RN (NICU), Reggie Schultz (Telecom), Douglas Bell (Facilities), Leilani Sandoval (Family Advisory Council), Tyrone Allen (volunteer pianist).

##### 1. Why the spring trial was pulled

- The trial chime ran 4–22 May and drew 31 written comments, 19 of them negative.

- Most common complaint: it sounded like a cell phone or an ice cream truck (11 comments). Heather said it was the hard, bright, plinky attack and how fast it went.

- Two nurses on 3-West reached for the Code Pink binder the first time they heard it. Reggie confirmed that one note was almost the same pitch as the tone.

- In the garage elevators and the cafeteria people heard “something tinkling” and could not tell it was a tune.

##### 2. Tunes

- Tyrone played seven. The group kept two: the Brahms lullaby (first eight measures) and Twinkle, Twinkle (first two lines). Tyrone will write both out.

- “You Are My Sunshine” was dropped because of rights, and “Hush, Little Baby” because it stops mid-thought when cut short.

- Agreed that visitors must know the tune at once. No decorating or changing the melody.

##### 3. Sounds

- Three to be tried on both tunes: music box, harp, and a soft mallet sound (vibraphone or marimba, composer to choose).

- Music box is Leilani’s request on behalf of the families. Heather is wary of it after May and wants to hear it “rounder and slower, not like a toy.”

- Piano was ruled out because the lobby piano is live three days a week. Voices and strings were ruled out because Reggie says they turn to mush on the ceiling speakers.

- Accompaniment is fine if it is thin and stays under the tune.

##### 4. Feel

- Words people used for what they want: calm, warm, a small smile, over before you stop walking.

- Words for what they do not want: cute, sad, church, ringtone.

- Diana asked that nothing in it make a parent on the NICU side jump if a door is open.

##### 5. Where and when it plays

- Zones as in Reggie’s TEL-0417. Not in NICU, palliative care, ICU, OR/PACU or the Emergency Dept.

- One play per birth. Twins get one play. The L&D charge nurse presses the button once the family has said yes.

##### 6. How we will choose

- Vote on Tuesday, 22 September, 2:00 p.m., Room 3C. Seven voters. We listen in the room on the conference speakers, all six straight through, then again one at a time.

- Everyone scores each one 1 to 5 and writes a comment. Highest total goes on the system 1 October.

##### Actions

| Who     | What                                                               | By            |
|---------|--------------------------------------------------------------------|---------------|
| Tyrone  | Write out both tunes with chords                                   | 1 Sept (done) |
| Reggie  | Send current TEL-0417 and the alert tone recording                 | 4 Sept (done) |
| Sandra  | Commission six audition versions from Palma Ceia Sound & Messaging | 14 Sept       |
| Douglas | Book 3C and check the conference speakers                          | 18 Sept       |

## committee\_tunes\_lead\_sheet.pdf

[Open the file](inputs/committee_tunes_lead_sheet.pdf) · PDF, 74 KB

```
Birth Chime – Committee Tunes
Melody and chords for the Birth Chime Workgroup, 1 September 2026
Tune A.  Lullaby (Wiegenlied), Op. 49 No. 4
Johannes Brahms, 1868. First eight measures only (to “wee bed”).
be
dight,
ro
ses

with
la
E
by

  34
Lul
Gently

night,
with
good

and
by's
wee
ba
E
bed.
ies
lil
o'er
5
 
B7
is

spread
Tune B.  Twinkle, Twinkle (Ah! vous dirai-je, maman)
French traditional, 18th century. First two lines only (to “what you are”).
G7
der
what
I
C
won
you
C

are.
kle,
twin
kle,
How
F
Twin
C
 
Simply
tle
star,
C

F
lit
Written out in the keys I happened to play them in. Key and speed are open. The notes and rhythms of the tunes are not.
T. Allen, volunteer pianist, Alafia River Medical Center
```

## overhead\_alert\_tones\_reference.wav

[Open the file](inputs/overhead_alert_tones_reference.wav) · sound, 1.1 MB

Sound file (1,133 KB).

## tune\_A\_brahms\_melody.mid

[Open the file](inputs/tune_A_brahms_melody.mid) · MIDI music, 1 KB

Sound file (1 KB).

## tune\_B\_twinkle\_melody.mid

[Open the file](inputs/tune_B_twinkle_melody.mid) · MIDI music, 1 KB

Sound file (1 KB).
