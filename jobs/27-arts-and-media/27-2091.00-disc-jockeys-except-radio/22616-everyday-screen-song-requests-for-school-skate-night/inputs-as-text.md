# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MU-07\_music\_and\_sound\_standard.pdf

[Open the file](inputs/MU-07_music_and_sound_standard.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Hargis Family Entertainment Centers  |  MU-07 rev. 6  |  September 8, 2026
Page 1
Music and Sound Standard for Group Events
MU-07, rev. 6. Effective September 8, 2026. Owner: Kimberly Dean, Music Desk. Applies to all 22 centers.
Every song a group asks for is checked before the event, for what it says and for how it sounds. The DJ who
checks it signs for it. The DJ in the booth that night should be able to load it without thinking twice.
1. Who is in the room
Tier
Event
Rule of thumb
1
K-5 schools, birthday parties, family skate
Parents on the wall, five-year-olds on the floor. Section 2 applies in
full.
2
Middle school, teen night
Clean edits. Romance and attitude are fine, sex, drugs and weapons
are not.
3
18+ and private adult
Client decides.
2. Tier 1 content
•
Language. No swearing, and that includes the mild ones (damn, hell, ass).
•
Blanked words. A clean edit is fine when the missing word goes by unnoticed. It is not fine when the gap sits
in the hook and the whole floor will fill it in.
•
Subject. No sex or stripping, drinking, drugs, smoking, guns or real-life violence. Go by what the song is about
as well as its words. A spotless edit of the wrong song is still the wrong song. Crushes, breakups, dancing and
showing off are fine.
•
Other languages are held to the same standard as English.
•
The group's own wishes on the booking or in writing come on top of these.
3. Covering a line in the booth
If a version is fine apart from a passing line, the DJ can cover it live: loop the bars before it, echo out, or drop an
effect over it. Limit is two spots per song, up to 8 seconds each. Anything more and that version is out. Write
down the times, how to cover it and where to come back in. Give the booth something it can count.
4. Sound
All centers run a mono floor system at high level. A file goes on only if it passes every line here. Figures are as
shown in the audio scan.
Check
Pass
Format
WAV, AIFF, FLAC, or MP3/AAC at 256 kbps or better
High end (hf_cutoff, hf_rolloff)
A hard cutoff must be at 19 kHz or above. Lower means it was blown up from a
smaller file, whatever the label says. A gradual rolloff on pre-1985 recordings and our
own vinyl transfers is natural, go by ear.
Stereo (stereo_corr)
Zero or above. Negative files cancel on a mono floor.
Balance (lr_diff_db)
Within 3 dB left to right
Clipping (clip_events)
250 or fewer
Dropouts
None
The right recording
Full song at its normal speed. No karaoke, sped-up or slowed versions, pool
shout-outs or crowd recordings.

--- page 2 of 2 ---
Hargis Family Entertainment Centers  |  MU-07 rev. 6  |  September 8, 2026
Page 2
5. Which file to load
Take the first of these that passes both content and sound:
1. the artist's original (album or single version, or the artist's own re-recording)
2. the artist's clean or radio edit
3. a kids cover (Kidz Bop and similar)
An original or clean edit that needs one or two covered spots still comes ahead of a kids cover. If two copies of the
same version pass, take lossless over MP3/AAC, then the higher bit rate.
6. Level and cue
Booth reference is -14 LUFS. Trim = -14 minus the file's lufs_i, to 0.1 dB. If that would push true peak above -1.0
dBTP, stop the trim where the peak reaches -1.0. If head_silence is more than half a second, give a cue-in time at
the first sound.
7. The call
Call
Meaning
PLAY
Load and go
PLAY - COVER
Good with the covered spots written on the sheet
HOLD
The song is fine in some version, but no copy of that version passes on sound. Say exactly which
recording and version to buy. The Music Desk buys new copies: orders in by noon are in the library
by 4 pm.
NO
Not for this event in any version we hold
8. The clearance sheet
Excel, one row per song however many times it was asked for, in an order the booth can find things in. For each:
title and artist (spelled properly), times requested, call, file ID, version, length, cue-in if needed, covered spots,
trim, and the reason or note. Entries that cannot be matched to a song are listed at the bottom as such. Put the
event, date, tier and who checked it at the top.
Anything sent to the group is titles, artists and the plain reason only. No file numbers, no booth talk, and never
quote the line that got a song turned down.
```

## Re\_songs\_for\_skate\_night.eml

[Open the file](inputs/Re_songs_for_skate_night.eml) · email, 2 KB

```
From: Bernice Murphy <president@caneforkpta.org>
To: Laura Ramos <lramos@hargiscenters.com>
Cc: Ama Drummond <adrummond@caneforkelementary.org>
Date: Tue, 08 Dec 2026 12:18:44 -0500
Subject: Re: songs for skate night!

Hi Laura,

Here are the form responses, we closed it last night. The kids went to town.
Some of it was typed by parents and some very much was not.

You asked what we care about:

- The 5th graders begged me: the real singer rather than Kidz Bop whenever the
  real one can be made OK. Kidz Bop is fine if that's what it takes.
- Holiday songs are great as long as they're the Santa and snow kind. Nothing
  religious please, it's a public school event and we'd like everybody
  comfortable.
- If a song can't be played, could I have a short reason for each one? I'll have
  thirty children asking me at drop-off. Dr. Drummond is copied, and the list
  will go in next Wednesday's family newsletter, so please keep it to something a
  second grader could read over a parent's shoulder.

Thank you all, they have been talking about this since October.

Bernice Murphy
President, Cane Fork Elementary PTA

On Thu, Dec 3, 2026 at 3:02 PM Laura Ramos <lramos@hargiscenters.com> wrote:
> Hi Bernice! Whenever the song form closes, just send me the whole thing,
> messy is fine. Our DJs check every song before it goes on at a school night.
> Anything we should know about what the school does or doesn't want?
> Laura
```

## audio\_scan\_GE-26-1187.csv

[Open the file](inputs/audio_scan_GE-26-1187.csv) · CSV table, 5 KB

| file\_id | title | version | codec | kbps | length | hf\_cutoff\_khz | hf\_rolloff | lufs\_i | true\_peak\_dbtp | clip\_events | stereo\_corr | lr\_diff\_db | head\_silence\_s | tail\_silence\_s | dropout |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10044 | The Hokey Pokey | House transfer (45 rpm) | WAV | 1411 | 2:34 | 11.2 | gradual | -18.4 | -2.6 | 0 | 1.00 | 0.1 | 3.2 | 2.4 |   |
| 22640 | Jingle Bell Rock | Original | MP3 | 256 | 2:10 | 13.8 | gradual | -15.9 | -1.4 | 0 | 1.00 | 0.0 | 0.1 | 1.1 |   |
| 22871 | All I Want for Christmas Is You | Original | AIFF | 1411 | 4:01 | 22.0 | none | -11.2 | -0.3 | 0 | 0.78 | 0.2 | 0.2 | 1.6 |   |
| 27108 | Cotton Eye Joe | Original | MP3 | 128 | 3:14 | 16.0 | hard | -11.6 | 0.2 | 34 | 0.81 | 0.1 | 0.1 | 0.8 |   |
| 27110 | Cotton Eye Joe | Original | MP3 | 320 | 3:14 | 20.1 | hard | -11.4 | -0.2 | 12 | -0.62 | 0.3 | 0.1 | 0.8 |   |
| 29844 | Cha Cha Slide | Hardino Mix | MP3 | 192 | 3:42 | 18.4 | hard | -10.3 | 0.1 | 41 | 0.88 | 0.2 | 0.2 | 0.6 |   |
| 30122 | Y.M.C.A. | Album version | AIFF | 1411 | 4:47 | 17.2 | gradual | -15.3 | -0.9 | 0 | 0.74 | 0.4 | 0.3 | 1.9 |   |
| 33015 | Cupid Shuffle | Original | MP3 | 320 | 3:51 | 20.2 | hard | -9.4 | 0.0 | 22 | 0.83 | 0.1 | 0.1 | 0.5 |   |
| 36622 | Low | Clean | MP3 | 320 | 3:51 | 20.1 | hard | -8.1 | 0.4 | 77 | 0.80 | 0.2 | 0.0 | 0.4 |   |
| 37560 | Cha Cha Slide | Hardino Mix | MP3 | 320 | 3:42 | 20.0 | hard | -10.1 | 0.0 | 18 | 0.88 | 0.1 | 0.2 | 0.6 |   |
| 38804 | I Gotta Feeling | Clean | AAC | 256 | 4:49 | 20.6 | hard | -8.6 | 0.3 | 58 | 0.76 | 0.1 | 0.2 | 1.0 |   |
| 39455 | Dynamite | Original | MP3 | 320 | 3:22 | 20.2 | hard | -7.2 | 0.5 | 90 | 0.79 | 0.1 | 0.0 | 0.3 |   |
| 40018 | Firework | Original | MP3 | 128 | 3:47 | 16.0 | hard | -7.4 | 0.8 | 101 | 0.73 | 0.2 | 0.1 | 0.5 |   |
| 40021 | Firework | Original | MP3 | 320 | 3:47 | 20.1 | hard | -7.1 | 0.4 | 64 | 0.75 | 0.1 | 0.1 | 0.5 |   |
| 40317 | Party Rock Anthem | Clean | MP3 | 320 | 4:22 | 20.2 | hard | -6.9 | 0.6 | 83 | 0.77 | 0.1 | 0.0 | 0.4 |   |
| 40560 | Party Rock Anthem | Kids cover | MP3 | 128 | 3:51 | 16.0 | hard | -8.8 | 0.5 | 39 | 0.82 | 0.1 | 0.1 | 0.7 |   |
| 41288 | Pumped Up Kicks | Original | MP3 | 320 | 3:59 | 20.0 | hard | -8.9 | 0.1 | 15 | 0.70 | 0.2 | 0.1 | 0.9 |   |
| 41650 | Count on Me | Original | MP3 | 320 | 3:17 | 20.1 | hard | -9.3 | -0.1 | 6 | 0.81 | 0.1 | 0.9 | 1.2 |   |
| 42210 | Thrift Shop | Dirty | MP3 | 320 | 3:55 | 20.2 | hard | -7.8 | 0.3 | 49 | 0.79 | 0.1 | 0.0 | 0.8 |   |
| 42211 | Thrift Shop | Clean | MP3 | 320 | 3:55 | 20.2 | hard | -7.9 | 0.3 | 46 | 0.79 | 0.1 | 0.0 | 0.8 |   |
| 43012 | Happy | Original | MP3 | 320 | 3:53 | 20.1 | hard | -9.9 | 0.0 | 9 | 0.58 | 7.8 | 0.1 | 0.6 |   |
| 43377 | Happy | Original | AAC | 256 | 3:53 | 20.7 | hard | -9.6 | -0.1 | 7 | 0.82 | 0.1 | 0.1 | 0.6 |   |
| 43544 | Roar | Original | MP3 | 320 | 3:43 | 20.1 | hard | -7.3 | 0.4 | 55 | 0.74 | 0.1 | 0.1 | 0.5 |   |
| 43760 | Let It Go | Single (end credits) | MP3 | 320 | 3:47 | 20.1 | hard | -6.8 | 0.4 | 71 | 0.72 | 0.2 | 0.1 | 0.4 |   |
| 43762 | Let It Go | Instrumental, no lead | MP3 | 320 | 3:44 | 20.0 | hard | -12.4 | -0.6 | 0 | 0.69 | 0.1 | 0.3 | 1.1 |   |
| 43981 | Let It Go | Original (film) | AAC | 256 | 3:44 | 20.5 | hard | -10.8 | -0.2 | 4 | 0.71 | 0.1 | 0.3 | 1.0 |   |
| 44120 | Shake It Off | Original | MP3 | 320 | 3:39 | 16.0 | hard | -8.0 | 0.7 | 88 | 0.80 | 0.1 | 0.2 | 0.4 |   |
| 46715 | Mary, Did You Know? | Original | AAC | 256 | 3:23 | 20.6 | hard | -11.0 | -0.4 | 0 | 0.66 | 0.1 | 0.2 | 1.3 |   |
| 47905 | Watch Me (Whip/Nae Nae) | Original | MP3 | 320 | 3:05 | 20.1 | hard | -5.1 | 2.6 | 1940 | 0.86 | 0.1 | 0.0 | 0.5 |   |
| 48020 | Watch Me (Whip/Nae Nae) | Original | MP3 | 320 | 3:05 | 20.2 | hard | -7.7 | 0.3 | 68 | 0.86 | 0.1 | 0.0 | 0.5 |   |
| 48210 | Uptown Funk | Album version | MP3 | 320 | 4:30 | 20.1 | hard | -8.4 | 0.2 | 37 | 0.79 | 0.1 | 0.1 | 0.7 |   |
| 48377 | Uptown Funk | Clean | MP3 | 320 | 4:30 | 20.1 | hard | -8.5 | 0.2 | 35 | 0.79 | 0.1 | 0.1 | 0.7 |   |
| 48802 | Uptown Funk | Kids cover | MP3 | 320 | 3:54 | 20.0 | hard | -8.8 | 0.1 | 21 | 0.83 | 0.1 | 0.1 | 0.6 |   |
| 50455 | Can't Stop the Feeling! | Original | FLAC | 980 | 3:56 | 22.0 | none | -8.9 | 0.0 | 11 | 0.77 | 0.1 | 0.1 | 0.5 |   |
| 51874 | Believer | Original | MP3 | 320 | 3:24 | 20.2 | hard | -7.0 | 0.5 | 74 | 0.72 | 0.1 | 0.1 | 0.4 |   |
| 51877 | Believer | Original | FLAC | 1010 | 3:24 | 22.0 | none | -7.1 | 0.2 | 60 | 0.72 | 0.1 | 0.1 | 0.4 |   |
| 51903 | Shape of You | Original | MP3 | 320 | 3:54 | 20.1 | hard | -8.2 | 0.2 | 28 | 0.81 | 0.1 | 0.1 | 0.5 |   |
| 52011 | Despacito | Remix | MP3 | 320 | 3:48 | 20.1 | hard | -7.6 | 0.3 | 43 | 0.78 | 0.1 | 0.0 | 0.5 |   |
| 53318 | Baby Shark | Original | AAC | 256 | 1:36 | 20.4 | hard | -9.0 | -0.2 | 3 | 0.87 | 0.0 | 1.9 | 0.8 |   |
| 54211 | Dance Monkey | Original | MP3 | 320 | 3:29 | 20.1 | hard | -7.9 | 0.3 | 39 | 0.75 | 0.1 | 0.1 | 0.5 | 2:11 (1.4 s) |
| 54960 | bad guy | Original | FLAC | 940 | 3:14 | 22.0 | none | -10.4 | -0.4 | 0 | 0.84 | 0.1 | 0.1 | 0.6 |   |
| 55340 | Old Town Road (Remix) | Clean | MP3 | 320 | 2:37 | 20.1 | hard | -8.7 | 0.1 | 19 | 0.80 | 0.1 | 0.1 | 0.6 |   |
| 55612 | Old Town Road | Kids cover | AAC | 256 | 2:34 | 20.5 | hard | -9.1 | 0.0 | 8 | 0.84 | 0.1 | 0.1 | 0.6 |   |
| 55871 | Blinding Lights | Original | FLAC | 1002 | 3:20 | 22.0 | none | -9.2 | -0.1 | 5 | 0.73 | 0.1 | 0.1 | 0.5 |   |
| 55902 | Blinding Lights | Intro Clean (pool) | MP3 | 320 | 3:43 | 20.2 | hard | -7.6 | 0.4 | 66 | 0.74 | 0.1 | 0.0 | 0.2 |   |
| 56108 | Dynamite | Original | MP3 | 320 | 3:19 | 20.1 | hard | -7.4 | 0.4 | 47 | 0.76 | 0.1 | 0.1 | 0.4 |   |
| 56212 | Levitating | Album version | FLAC | 995 | 3:23 | 22.0 | none | -8.0 | 0.1 | 26 | 0.78 | 0.1 | 0.1 | 0.4 |   |
| 56840 | Levitating | Remix | MP3 | 320 | 3:23 | 20.1 | hard | -7.7 | 0.3 | 42 | 0.78 | 0.1 | 0.1 | 0.4 |   |
| 57730 | We Don't Talk About Bruno | Original (film) | AIFF | 1411 | 3:36 | 22.0 | none | -11.9 | -0.3 | 0 | 0.70 | 0.1 | 0.3 | 0.9 |   |
| 57812 | Dance Monkey | Sped up | MP3 | 320 | 3:11 | 20.0 | hard | -7.5 | 0.5 | 52 | 0.75 | 0.1 | 0.0 | 0.4 |   |
| 59077 | Shake It Off (Taylor's Version) | Taylor's Version | AIFF | 1411 | 3:39 | 22.0 | none | -8.3 | 0.0 | 17 | 0.79 | 0.1 | 0.2 | 0.5 |   |
| 59410 | Golden | Original | FLAC | 990 | 3:28 | 22.0 | none | -8.2 | 0.0 | 14 | 0.75 | 0.1 | 0.1 | 0.4 |   |
| 60015 | Beautiful Things | Original | MP3 | 320 | 3:00 | 20.1 | hard | -8.1 | 0.3 | 31 | 0.80 | 0.1 | 0.2 | 0.6 |   |
| 60233 | Espresso | Dirty | MP3 | 320 | 2:55 | 20.1 | hard | -8.3 | 0.2 | 24 | 0.79 | 0.1 | 0.1 | 0.4 |   |
| 60234 | Espresso | Clean | MP3 | 320 | 2:55 | 20.1 | hard | -8.3 | 0.2 | 25 | 0.79 | 0.1 | 0.1 | 0.4 |   |
| 60377 | A Bar Song (Tipsy) | Clean | MP3 | 320 | 2:51 | 20.1 | hard | -7.5 | 0.3 | 36 | 0.77 | 0.1 | 0.0 | 0.5 |   |
| 60410 | Not Like Us | Dirty | MP3 | 320 | 4:34 | 20.2 | hard | -7.9 | 0.3 | 40 | 0.81 | 0.1 | 0.0 | 0.5 |   |
| 60411 | Not Like Us | Clean | MP3 | 320 | 4:34 | 20.2 | hard | -8.0 | 0.3 | 38 | 0.81 | 0.1 | 0.0 | 0.5 |   |
| 60912 | APT. | Original | MP3 | 320 | 2:49 | 20.1 | hard | -6.6 | 0.5 | 79 | 0.82 | 0.1 | 0.0 | 0.4 |   |

… (3 more rows in the original file)

## booking\_GE-26-1187.pdf

[Open the file](inputs/booking_GE-26-1187.pdf) · PDF, 3 KB

```
Hargis Family Entertainment Centers  |  Group Events  |  groups@hargiscenters.com
Page 1
Group Event Booking
GE-26-1187 | Status: CONFIRMED | Printed 12/10/2026
Group
Cane Fork Elementary PTA
Event
Winter Break Skate Night
Center
Hargis Skate Center, Richmond Road, Lexington, KY (Center 01)
Date and time
Thursday, December 17, 2026, 6:00 to 8:30 pm. Doors 5:45
Type
Private, whole rink. Tier 1 (K-5)
Expected
310 skaters, about 120 adults
Group contact
Bernice Murphy, PTA President, president@caneforkpta.org
School contact
Dr. Ama Drummond, Principal
Group events
Laura Ramos, lramos@hargiscenters.com
Checked by (music)
Martha Castillo, Lead DJ
Booth that night
Randy Lucas
Floor lead
Raymond Alexander
Run of the evening
Time
What
6:00
Open skate
6:45
Center-floor games: Hokey Pokey, group line dances (skates on)
7:10
Pizza, K-2 first. Music stays on
7:40
Slow skate (friends and family), one song
7:45
Principal's lap, Dr. Drummond
7:50
Open skate, requests
8:25
Last song, lights up
Music notes
Song request form run by the PTA, responses to come by email. School-wide, so expect doubles. DJ also has the
standing Tier 1 crates for anything between requests. Booth microphone for announcements only.
Extras
Skate rental included for all. Skate mates (12) reserved. Toy drive table in lobby.
```

## carlos\_headphone\_notes.txt

[Open the file](inputs/carlos_headphone_notes.txt) · text, 3 KB

```
HEADPHONE NOTES - Cane Fork skate night (GE-26-1187)
C. Armstrong   Wed 12/9 + Thu 12/10, Richmond Rd booth, HD-25s

Played every file in the title match start to finish. I wrote down swears,
drinking/drug mentions I caught, and anything that sounds wrong. I did NOT
get into what the songs are about, you're better at that than me.
Times are off the CDJ, good to about a second.
If a number isn't here I heard nothing worth writing down.

10044  Hokey Pokey - light crackle all through, sounds like itself. long quiet
       lead-in before the band
27108  Cotton Eye Joe - swishy, underwater cymbals
27110  Cotton Eye Joe - fine in headphones. On the booth monitor (mono) the
       vocal and kick basically vanish??
22640  Jingle Bell Rock - old and mono, sounds nice
29844  Cha Cha Slide - dull on top, other one is better
30122  YMCA - quieter than everything else, otherwise good
36622  Low - clean one, swears are cut neat
38804  I Gotta Feeling - 1:59-2:06 "fill up my cup"/"drank", then straight into
       the "take it off" bit. Same again 3:14-3:21. Nothing else
40018  Firework - swishy
40317  Party Rock - "clean" but: "jock" 0:36, "drank" 0:44, shots + cup 1:40,
       "naked" 1:47, and more of the same after the breakdown
40560  Party Rock, Kidz Bop - words all changed, nothing bad. Sounds like it
       was recorded off a laptop, swishy + dull
41288  Pumped Up Kicks - no swears
41650  Count on Me - about a second of nothing before the uke
42210  Thrift Shop - dirty, lots
42211  Thrift Shop - clean, f-word blanked in every chorus, gap is obvious
43012  Happy - almost all in the left ear
43760  Let It Go - this is the Demi Lovato one
43762  Let It Go - karaoke, no singer
44120  Shake It Off - swishy claps, dull. Taylor's Version (59077) is crisp
47905  Watch Me - crunchy/distorted the whole way
48210  Uptown Funk - "damn" over and over in both pre-choruses, liquor line
       1:49-1:52
48377  Uptown Funk - clean, the damns are gone and you can't tell. They left
       the liquor line in though, 1:49-1:52. Nothing else
48802  Uptown Funk, Kidz Bop - nothing bad
51903  Shape of You - no swears, bar + shots right at the top 0:12ish
52011  Despacito - no swears I know of, mostly Spanish and I took French
53318  Baby Shark - couple seconds of dead air at the front
54211  Dance Monkey - drops out completely at 2:11, over a second, comes back
57812  Dance Monkey - chipmunk version
54960  bad guy - no swears
55340  Old Town Road - says clean but 1:05-1:19 is lean, "boobies", and
       cheating, one after another. No gap to hide it in
55612  Old Town Road, Kidz Bop - that whole verse is rewritten, nothing bad
55902  Blinding Lights - pool intro, guy shouts the pool's name at 0:08 and at
       the end
56840  Levitating - the one with the DaBaby rap, "medicated" 0:40ish
60015  Beautiful Things - very quiet start, then it gets LOUD at the chorus.
       That's the song not the file
60233  Espresso - dirty, f-word 0:41
60234  Espresso - clean, that word's gone (0:41, once, in the verse), you'd
       never notice. Nothing else
60377  Bar Song - no swears on the clean. whiskey, whiskey, whiskey
60410  Not Like Us - dirty, constant
60411  Not Like Us - clean, so many blanks I stopped counting
60912  APT. - 1:05-1:09 Bruno's line about drinking and smoking, then the
       "geonbae" (= cheers). Nothing else
61755  Golden - sped up one
59410  Golden - Harry Styles, I assume not what they meant lol

-C
```

## library\_title\_match\_GE-26-1187.xlsx

[Open the file](inputs/library_title_match_GE-26-1187.xlsx) · Excel workbook, 11 KB

**Sheet: Title match**

| Hargis Family Entertainment Centers - Music Library |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Title match export   \|   Booking GE-26-1187   \|   run 12/8/2026 16:42 by C. Armstrong   \|   62 files |   |   |   |   |   |   |   |   |   |   |   |   |
| File ID | Title | Artist | Version | Year | BPM | Length | Format | kbps | Source | Added | By | Library comment |
| 60377 | A Bar Song (Tipsy) | Shaboozey | Clean | 2024 | 81 | 2:51 | MP3 | 320 | Pool | 2024-07-16 | CA | adult skate |
| 22871 | All I Want for Christmas Is You | Mariah Carey | Original | 1994 | 150 | 4:01 | AIFF | 1411 | CD rip | 2011-11-18 | AG | Holiday crate. Bells intro, no beat till 0:50 |
| 60912 | APT. | ROSE &amp; Bruno Mars | Original | 2024 | 149 | 2:49 | MP3 | 320 | Pool | 2024-12-10 | CA |   |
| 53318 | Baby Shark | Pinkfong | Original | 2016 | 115 | 1:36 | AAC | 256 | Store | 2018-10-09 | KD | tot skate |
| 54960 | bad guy | Billie Eilish | Original | 2019 | 135 | 3:14 | FLAC | 940 | Store | 2019-11-20 | CA |   |
| 60015 | Beautiful Things | Benson Boone | Original | 2024 | 105 | 3:00 | MP3 | 320 | Pool | 2024-03-19 | CA |   |
| 51874 | Believer | Imagine Dragons | Original | 2017 | 125 | 3:24 | MP3 | 320 | Pool | 2017-04-18 | KD |   |
| 51877 | Believer | Imagine Dragons | Original | 2017 | 125 | 3:24 | FLAC | 1010 | Store | 2017-04-21 | KD |   |
| 55871 | Blinding Lights | The Weeknd | Original | 2019 | 171 | 3:20 | FLAC | 1002 | Store | 2020-02-27 | CA |   |
| 55902 | Blinding Lights | The Weeknd | Intro Clean (pool) | 2019 | 171 | 3:43 | MP3 | 320 | Pool | 2020-02-27 | CA |   |
| 50455 | Can't Stop the Feeling! | Justin Timberlake | Original | 2016 | 113 | 3:56 | FLAC | 980 | Store | 2016-06-14 | AG |   |
| 29844 | Cha Cha Slide | DJ Casper | Hardino Mix | 2000 | 130 | 3:42 | MP3 | 192 | unknown | 2012-03-14 | import | from old Georgetown booth PC |
| 37560 | Cha Cha Slide | DJ Casper | Hardino Mix | 2000 | 130 | 3:42 | MP3 | 320 | Pool | 2013-01-25 | RA | replaces 29844 |
| 27108 | Cotton Eye Joe | Rednex | Original | 1994 | 132 | 3:14 | MP3 | 128 | unknown | 2012-02-07 | import | from old Georgetown booth PC |
| 27110 | Cotton Eye Joe | Rednex | Original | 1994 | 132 | 3:14 | MP3 | 320 | Pool | 2012-03-14 | AG | all skate |
| 41650 | Count on Me | Bruno Mars | Original | 2010 | 88 | 3:17 | MP3 | 320 | Pool | 2013-09-12 | RA | slow skate / family skate |
| 33015 | Cupid Shuffle | Cupid | Original | 2007 | 144 | 3:51 | MP3 | 320 | Pool | 2012-06-30 | AG | shoes-off floor or skates |
| 54211 | Dance Monkey | Tones and I | Original | 2019 | 98 | 3:29 | MP3 | 320 | Pool | 2019-11-12 | CA |   |
| 57812 | Dance Monkey | Tones and I | Sped up | 2019 | 107 | 3:11 | MP3 | 320 | Pool | 2022-03-08 | CA | teen night |
| 52011 | Despacito | Luis Fonsi &amp; Daddy Yankee ft. Justin Bieber | Remix | 2017 | 89 | 3:48 | MP3 | 320 | Pool | 2017-07-06 | KD | Noche Latina |
| 39455 | Dynamite | Taio Cruz | Original | 2010 | 120 | 3:22 | MP3 | 320 | Pool | 2013-02-11 | RA |   |
| 56108 | Dynamite | BTS | Original | 2020 | 114 | 3:19 | MP3 | 320 | Pool | 2020-10-06 | CA |   |
| 60233 | Espresso | Sabrina Carpenter | Dirty | 2024 | 104 | 2:55 | MP3 | 320 | Pool | 2024-05-28 | CA |   |
| 60234 | Espresso | Sabrina Carpenter | Clean | 2024 | 104 | 2:55 | MP3 | 320 | Pool | 2024-05-28 | CA |   |
| 40018 | Firework | Katy Perry | Original | 2010 | 124 | 3:47 | MP3 | 128 | unknown | 2013-04-03 | import | from old Georgetown booth PC |
| 40021 | Firework | Katy Perry | Original | 2010 | 124 | 3:47 | MP3 | 320 | Pool | 2013-04-04 | RA |   |
| 59410 | Golden | Harry Styles | Original | 2019 | 139 | 3:28 | FLAC | 990 | Store | 2023-12-12 | CA |   |
| 61755 | Golden | HUNTR/X | Sped up | 2025 |   | 2:46 | MP3 | 320 | Pool | 2025-08-19 | CA |   |
| 61820 | Golden | HUNTR/X (KPop Demon Hunters) | Original (film) | 2025 | 123 | 3:14 | AIFF | 1411 | Store | 2025-09-02 | CA |   |
| 43012 | Happy | Pharrell Williams | Original | 2013 | 160 | 3:53 | MP3 | 320 | Pool | 2014-02-20 | RA |   |
| 43377 | Happy | Pharrell Williams | Original | 2013 | 160 | 3:53 | AAC | 256 | Store | 2014-04-11 | AG |   |
| 38804 | I Gotta Feeling | The Black Eyed Peas | Clean | 2009 | 128 | 4:49 | AAC | 256 | Store | 2013-02-11 | RA | closer |
| 22640 | Jingle Bell Rock | Bobby Helms | Original | 1957 | 119 | 2:10 | MP3 | 256 | Holiday comp CD | 2011-11-18 | AG | Holiday crate |
| 43760 | Let It Go | Demi Lovato | Single (end credits) | 2013 | 140 | 3:47 | MP3 | 320 | Pool | 2014-05-06 | RA |   |
| 43762 | Let It Go | Frozen (karaoke) | Instrumental, no lead | 2013 | 137 | 3:44 | MP3 | 320 | Store | 2014-05-06 | AG | birthday sing-along |
| 43981 | Let It Go | Idina Menzel | Original (film) | 2013 | 137 | 3:44 | AAC | 256 | Store | 2014-05-30 | AG |   |
| 56212 | Levitating | Dua Lipa | Album version | 2020 | 103 | 3:23 | FLAC | 995 | Store | 2020-11-10 | CA |   |
| 56840 | Levitating | Dua Lipa ft. DaBaby | Remix | 2020 | 103 | 3:23 | MP3 | 320 | Pool | 2021-03-16 | CA |   |
| 36622 | Low | Flo Rida ft. T-Pain | Clean | 2007 | 128 | 3:51 | MP3 | 320 | Pool | 2012-08-09 | RA | Fri late skate |
| 46715 | Mary, Did You Know? | Pentatonix | Original | 2014 |   | 3:23 | AAC | 256 | Store | 2014-12-02 | AG | church group bookings |
| 60410 | Not Like Us | Kendrick Lamar | Dirty | 2024 | 101 | 4:34 | MP3 | 320 | Pool | 2024-07-30 | CA |   |
| 60411 | Not Like Us | Kendrick Lamar | Clean | 2024 | 101 | 4:34 | MP3 | 320 | Pool | 2024-07-30 | CA | teen night asks every week |
| 55612 | Old Town Road | Kidz Bop Kids | Kids cover | 2019 | 136 | 2:34 | AAC | 256 | Store | 2020-01-15 | CA |   |
| 55340 | Old Town Road (Remix) | Lil Nas X ft. Billy Ray Cyrus | Clean | 2019 | 136 | 2:37 | MP3 | 320 | Pool | 2019-12-03 | CA |   |
| 40317 | Party Rock Anthem | LMFAO ft. Lauren Bennett &amp; GoonRock | Clean | 2011 | 130 | 4:22 | MP3 | 320 | Pool | 2013-04-19 | RA | Fri late skate. shufflers!! |
| 40560 | Party Rock Anthem | Kidz Bop Kids | Kids cover | 2011 | 130 | 3:51 | MP3 | 128 | unknown | 2013-05-02 | import | from old Georgetown booth PC |
| 41288 | Pumped Up Kicks | Foster the People | Original | 2010 | 128 | 3:59 | MP3 | 320 | Pool | 2013-09-12 | RA | good roll tempo |
| 43544 | Roar | Katy Perry | Original | 2013 | 90 | 3:43 | MP3 | 320 | Pool | 2014-04-28 | RA |   |
| 44120 | Shake It Off | Taylor Swift | Original | 2014 | 160 | 3:39 | MP3 | 320 | unknown | 2014-11-03 | import | from old Georgetown booth PC |
| 59077 | Shake It Off (Taylor's Version) | Taylor Swift | Taylor's Version | 2023 | 160 | 3:39 | AIFF | 1411 | Store | 2023-11-07 | CA |   |
| 51903 | Shape of You | Ed Sheeran | Original | 2017 | 96 | 3:54 | MP3 | 320 | Pool | 2017-04-25 | KD |   |
| 61821 | Soda Pop | Saja Boys (KPop Demon Hunters) | Original (film) | 2025 | 125 | 2:30 | AIFF | 1411 | Store | 2025-09-02 | CA |   |
| 10044 | The Hokey Pokey | Ray Anthony &amp; His Orchestra | House transfer (45 rpm) | 1953 |   | 2:34 | WAV | 1411 | Vinyl transfer | 2009-06-02 | AG | House copy since forever. Center-floor ring game |
| 42210 | Thrift Shop | Macklemore &amp; Ryan Lewis ft. Wanz | Dirty | 2012 | 95 | 3:55 | MP3 | 320 | Pool | 2013-10-01 | RA |   |
| 42211 | Thrift Shop | Macklemore &amp; Ryan Lewis ft. Wanz | Clean | 2012 | 95 | 3:55 | MP3 | 320 | Pool | 2013-10-01 | RA | teen night |
| 48210 | Uptown Funk | Mark Ronson ft. Bruno Mars | Album version | 2014 | 115 | 4:30 | MP3 | 320 | Pool | 2015-08-04 | RA |   |
| 48377 | Uptown Funk | Mark Ronson ft. Bruno Mars | Clean | 2014 | 115 | 4:30 | MP3 | 320 | Pool | 2015-08-19 | RA |   |

… (5 more rows in the original file)

## song\_requests\_form\_responses.csv

[Open the file](inputs/song_requests_form_responses.csv) · CSV table, 3 KB

| Timestamp | Grade | What song do you want? | Who sings it? | Anything else? (optional) |
|---|---|---|---|---|
| 12/1/2026 15:28:47 | 5 | Golden | huntrix |   |
| 12/1/2026 16:57:17 | 4 | golden | KPOP DEMON HUNTERS | pleeeease |
| 12/1/2026 17:14:13 | 2 | Baby Shark |   | for my brother hes in K |
| 12/1/2026 18:06:02 | 3 | Let it go | Elsa | the one from Frozen not the radio one |
| 12/1/2026 18:25:35 | 1 | let it go | frozen |   |
| 12/1/2026 18:56:40 | 5 | not like us | Kendrick | everybody knows it |
| 12/1/2026 19:30:18 | 4 | Uptown Funk | bruno mars |   |
| 12/1/2026 20:28:51 | 3 | Cha cha slide |   |   |
| 12/2/2026 15:34:26 | 5 | APT | Rose and Bruno |   |
| 12/2/2026 15:46:04 | 4 | apateu | rosé |   |
| 12/2/2026 15:58:03 | 2 | we dont talk about bruno | encanto |   |
| 12/2/2026 16:31:15 | 3 | Golden | Huntr/x |   |
| 12/2/2026 16:59:19 | K | Golden |   | typed by mom :) |
| 12/2/2026 17:35:06 | 5 | old town road | lil nas x |   |
| 12/2/2026 17:38:18 | 1 | old town road | the horse song |   |
| 12/2/2026 17:44:02 | 4 | shake it off | Taylor Swift |   |
| 12/2/2026 17:49:36 | 3 | Shake it off | taylor |   |
| 12/2/2026 18:37:58 | 5 | Thrift shop | macklamore | poppin tags!! |
| 12/2/2026 18:44:26 | 4 | whip nae nae | silento |   |
| 12/2/2026 19:04:12 | 2 | the fart song | idk |   |
| 12/2/2026 20:04:43 | 5 | Espresso | Sabrina Carpenter |   |
| 12/2/2026 20:10:02 | 4 | espresso | sabrina |   |
| 12/2/2026 20:25:40 | 3 | Cotton Eyed Joe |   | we do it in PE |
| 12/2/2026 20:33:26 | 4 | cotton eye joe | rednecks |   |
| 12/3/2026 15:03:58 | 5 | Everyday im shuffling | LMFAO |   |
| 12/3/2026 15:22:05 | 3 | Party rock | lmfao |   |
| 12/3/2026 15:30:14 | 2 | YMCA | Village people | with the arms |
| 12/3/2026 15:42:57 | 1 | Hokey Pokey |   | typed by dad |
| 12/3/2026 15:51:53 | K | hokey pokey |   |   |
| 12/3/2026 16:14:43 | 5 | Pumped up kicks | foster the people | my dads favorite song |
| 12/3/2026 16:28:52 | 4 | Believer | imagine dragons |   |
| 12/3/2026 16:30:18 | 3 | beleiver | Imagine Dragons |   |
| 12/3/2026 17:19:12 | 5 | bad guy | billie ellish | DUH |
| 12/3/2026 17:27:20 | 4 | Dynamite | BTS | not the old one |
| 12/3/2026 17:47:01 | 3 | soda pop | saja boys |   |
| 12/3/2026 18:15:38 | 4 | Soda Pop | the boy band in kpop demon hunters |   |
| 12/3/2026 18:40:28 | 5 | Soda Pop | Saja Boys |   |
| 12/3/2026 18:43:47 | 5 | Tipsy | shaboozey | my uncle plays it |
| 12/3/2026 19:20:12 | 3 | happy | pharell |   |
| 12/3/2026 19:25:34 | 2 | Happy |   | from minions |
| 12/3/2026 19:53:45 | 4 | Despacito | luis fonsi | mi mamá loves it |
| 12/4/2026 15:13:02 | 1 | All I want for christmas is you | Mariah Carey |   |
| 12/4/2026 16:26:23 | 3 | all i want for xmas | mariah |   |
| 12/4/2026 17:21:11 | 5 | All I Want For Christmas Is You | mariah carey |   |
| 12/4/2026 17:23:05 | 2 | Mary Did You Know | Pentatonix | we sing it at church |
| 12/4/2026 17:29:08 | 4 | fortnite lobby music |   |   |
| 12/4/2026 18:36:38 | 5 | Levitating | Dua Lipa |   |
| 12/5/2026 15:49:28 | 5 | Shape of You | ed sheeran |   |
| 12/5/2026 16:38:57 | 3 | Roar | katy perry |   |
| 12/5/2026 16:41:57 | 2 | Firework | Katy Perry |   |
| 12/5/2026 17:44:40 | 4 | blinding lights | the weekend |   |
| 12/5/2026 19:11:37 | 5 | apple bottom jeans | flo rida |   |
| 12/5/2026 19:34:23 | 4 | Cupid shuffle |   |   |
| 12/6/2026 18:10:05 | 2 | cupid shuffle | cupid |   |
| 12/6/2026 18:18:32 | 3 | Jingle Bell Rock |   | like in the movie |
| 12/6/2026 18:22:30 | 5 | Beautiful Things | benson boone | he does backflips |
| 12/6/2026 19:01:44 | 4 | I gotta feeling | black eyed peas |   |
| 12/7/2026 15:39:18 | 3 | Dance Monkey | tones &amp; I |   |
| 12/7/2026 17:01:07 | 4 | dance monkey |   |   |

… (6 more rows in the original file)
