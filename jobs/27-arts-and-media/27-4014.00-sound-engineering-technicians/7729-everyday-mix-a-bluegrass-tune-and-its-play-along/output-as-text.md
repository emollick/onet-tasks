# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EF-PA-058\_session\_sheet.xlsx

[Open the file](output/EF-PA-058_session_sheet.xlsx) · Excel workbook, 13 KB

**Sheet: Track Sheet**

| EF-PA-058  Tates Creek Breakdown |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Elkhorn Fork Music Press - session sheet. Kept by C. Moore |   |   |   |   |   |   |   |   |   |
| Composer | Roger Rahman |   |   |   |   |   |   |   |   |
| Key / metre | G, cut time (written 4/4) |   |   |   |   |   |   |   |   |
| Tempo | Half note = 90 (one bar = 1.3333 s), played to click |   |   |   |   |   |   |   |   |
| Session rate | 48 kHz mono tracks, Ogg |   |   |   |   |   |   |   |   |
| Click 1 at (session) | 3 |   |   |   |   |   |   |   |   |
| Bar 1 downbeat at | 5.6667 |   |   |   |   |   |   |   |   |
| Last downbeat (bar 67) | 93.6667 |   |   |   |   |   |   |   |   |
| Trk | File | Instrument | Player | Tracked | Where | Mic / DI | File starts at (session s) | Length (s) | Notes |
| 0 | 058\_00\_CLICK.ogg | Count-in, 4 stick clicks | house | 2026-11-10 | - | - | 3 | 2.6 | Four clicks on the half note, nothing after. House count-in. |
| 1 | 058\_01\_BASS.ogg | Upright bass | Opal Nakamura | 2026-11-10 | Back booth | Pickup, DI | 0 | 100 | Ground buzz on the DI, 60 cycle and up. Hear it in the gaps and on the head/tail. Playing is good. |
| 2 | 058\_02\_GTR.ogg | Guitar (D-28, capo off) | Terry Hussain | 2026-11-10 | Big room | LDC, 10 in. off 14th fret | 0 | 100 | Same room as fiddle, about 7 ft apart, so FIDDLE BLEED all the way through. Furnace rumble underneath. G runs at bars 16, 32, 48. |
| 3 | 058\_03\_FDL.ogg | Fiddle | Piotr Yoshida | 2026-11-10 | Big room | Clip-on condenser | 0 | 100 | Clean, no guitar in it to speak of. Plays break then drops to long double stops. |
| 4 | 058\_04\_BNJ.ogg | Banjo | Ruben Sanchez | 2026-11-12 | Overdub, Ruben's house | SDC at the head | 3 | 96.2 | File starts on click 1. Phones leaking click before he comes in. Chair creak after last chord. Digs in hard on his break. |
| 5 | 058\_05\_MDN.ogg | Mandolin | John Reyes | 2026-11-13 | Overdub, back booth | SDC, 8 in. | 1.25 | 97.35 | Punched record late, see start time. Bumped the stand during the count and again at bar 29 beat 3. Phones click in the count too. Chops until his break. |
| Session time 0.000 is the start of the Nov 10 pass. Overdubs were played to a bounce of that pass; place each file at its start time and everything lines up. |   |   |   |   |   |   |   |   |   |

**Sheet: Arrangement**

| EF-PA-058  Arrangement |   |   |   |   |   |
|---|---|---|---|---|---|
| Bars counted from first downbeat after the count-in. Twice through AABB, two-bar tag, last chord. |   |   |   |   |   |
| Section | Bars | Chords | Break | Backup | Session start (s) |
| Count-in |   | 4 clicks | - | - | 3 |
| 1st time, A1 | 1-8 | G \| G \| C \| G \| G \| G \| D \| G | Fiddle | Gtr, bass, banjo roll, mando chop | 5.6667 |
| 1st time, A2 | 9-16 | G \| G \| C \| G \| G \| G \| D \| G | Fiddle | same | 16.3333 |
| 1st time, B1 | 17-24 | G \| G \| F \| F \| G \| C \| D \| G | Fiddle | same | 27 |
| 1st time, B2 | 25-32 | G \| G \| F \| F \| G \| C \| D \| G | Fiddle | same | 37.6667 |
| 2nd time, A1 | 33-40 | G \| G \| C \| G \| G \| G \| D \| G | Banjo | Gtr, bass, mando chop, fiddle long notes | 48.3333 |
| 2nd time, A2 | 41-48 | G \| G \| C \| G \| G \| G \| D \| G | Banjo | same | 59 |
| 2nd time, B1 | 49-56 | G \| G \| F \| F \| G \| C \| D \| G | Mandolin | Gtr, bass, banjo roll, fiddle long notes | 69.6667 |
| 2nd time, B2 | 57-64 | G \| G \| F \| F \| G \| C \| D \| G | Mandolin | same | 80.3333 |
| Tag | 65-66 | G \| D | All on the line | Bass, gtr | 91 |
| Last chord | 67 | G | All, let ring |   | 93.6667 |

**Sheet: Recall 058**

| EF-PA-058  Tates Creek Breakdown  Mix recall |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Level = fader position, after any clip gain. Pan C, or L/R %. Send relative to channel fader. |   |   |   |   |   |   |   |   |   |
| Mixed by |   |   |   |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |   |   |   |
| Software | Python/SciPy script, offline render; ffmpeg for FLAC and metering. No Reaper session |   |   |   |   |   |   |   |   |
| Channel | Clean-up and edits | HPF (Hz) | EQ | Compression | Backup level (dB) | Break level (dB) | Pan | Room send (dB) | Notes |
| Click | Count-in only, four clicks | - | - | - | -5 | - | C | off | Click 1 at session 3.000 = 0.500 in the files |
| Bass | Buzz subtracted as fixed 60/120/180/300 Hz tones measured on the open head and tail, so no notch in the notes. Muted before bar 1, faded on the ring | 45 | -2 at 220, wide; +1.5 at 900, wide | 3:1 at -21, 30 ms attack, 150 ms release, about 3 dB on the hits | -4 | - | C | off |   |
| Guitar | Fiddle bleed: Piotr's clip-on track filtered and delayed to match what reached this mic (6.2 ms direct, plus room reflections out to about 100 ms), then subtracted. Light spectral clean-up on what is left, 12 dB at most, only where fiddle stood clear of guitar. Muted before bar 1, faded on the ring | 80 | -2.5 at 190; +1.5 at 5k shelf | 2:1 at -22, 15 ms attack, 120 ms release, 1 dB typical | -6 | - | L 35 | -18 | +1 dB on the G runs, bars 16, 32, 48. HPF and head mute take care of the furnace. Same cleaned track in every mix |
| Fiddle | Muted before bar 1; last double stop faded from 94.4 to 96.5 s session | 170 | -2 at 3k | 2:1 at -17, 12 ms attack, 150 ms release, 2 dB | -14 | -5 | L 15 | -15 | Break bars 1-32. Tag and last chord at -8 |
| Banjo | Muted before bar 1 (phones click). Faded out by 96.4 s session, ahead of the chair creak at 97.2 | 130 | -2.5 at 1.2k; -1 at 4k | 2.5:1 at -16, 4 ms attack, 80 ms release, peaks only, 4 dB most | -11.5 | -3.5 | R 30 | -18 | Break bars 33-48. Tag and last chord at -8 |
| Mandolin | Muted to first chop (phones click, first stand bump). Bump at bar 29 beat 3 muted between chops. Fades on the ring | 150 | +1 at 3k | 2:1 at -19, break and tag only, 8 ms attack, 100 ms release | -10 | -2 | R 45 | -16 | Break bars 49-64. Tag and last chord at -5. File placed at 1.250 s |
| Master |   |   |   |   |   |   |   |   |   |
| Master gain (dB) | 6.5 |   |   |   |   |   |   |   |   |
| Limiter, most reduction (dB) | 0 |   |   |   |   |   |   |   |   |
| Room reverb | Small wood room, 0.5 s, 10 ms pre-delay, return HPF 250 |   |   |   |   |   |   |   |   |
| Files as delivered |   |   |   |   |   |   |   |   |   |
| File | Integrated (LUFS) | True peak (dBTP) | Length (s) |   |   |   |   |   |   |
| EF-PA-058\_Tates-Creek-Breakdown\_Full.flac | -16 | -3.7 | 96.1667 |   |   |   |   |   |   |
| EF-PA-058\_Tates-Creek-Breakdown\_No-Banjo.flac | -16.9 | -5.3 | 96.1667 |   |   |   |   |   |   |
| EF-PA-058\_Tates-Creek-Breakdown\_No-Mandolin.flac | -16.9 | -4.1 | 96.1667 |   |   |   |   |   |   |
| EF-PA-058\_Tates-Creek-Breakdown\_No-Fiddle.flac | -17.9 | -4 | 96.1667 |   |   |   |   |   |   |
| EF-PA-058\_Tates-Creek-Breakdown\_No-Guitar.flac | -16.5 | -3.7 | 96.1667 |   |   |   |   |   |   |
| EF-PA-058\_Tates-Creek-Breakdown\_No-Bass.flac | -16.8 | -4.1 | 96.1667 |   |   |   |   |   |   |

**Sheet: Recall 057**

| EF-PA-057  Raven Run  Mix recall |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Level = fader position, after any clip gain. Pan C, or L/R %. Send relative to channel fader. |   |   |   |   |   |   |   |   |   |
| Mixed by | Jack Park |   |   |   |   |   |   |   |   |
| Date | 2026-10-29 |   |   |   |   |   |   |   |   |
| Software | Reaper |   |   |   |   |   |   |   |   |
| Channel | Clean-up and edits | HPF (Hz) | EQ | Compression | Backup level (dB) | Break level (dB) | Pan | Room send (dB) | Notes |
| Click | - | - | - | - | -9 | - | C | off |   |
| Bass | Gated head and tail | 40 | -2 at 220, wide | 3:1, slow attack, 3 dB | -4 | - | C | off |   |
| Guitar | Muted before bar 1; pick drop cut at bar 41 | 90 | -3 at 180; +1.5 at 5k shelf | 2:1, 2 dB | -7.5 | -3.5 | L 35 | -18 | Guitar had the second A part |
| Fiddle | Breath before entrance cut | 180 | -2 at 3k | 2:1, 2 dB | -12 | -7 | L 15 | -15 |   |
| Banjo | Fades on the ring | 130 | -3 at 1.2k; -1 at 4k | None | -11 | -7.5 | R 30 | -18 | Already loud on the break, small ride only |
| Mandolin | Muted before bar 1 | 150 | +1 at 3k | 2:1 on break only | -9.5 | -4 | R 45 | -16 |   |
| Master |   |   |   |   |   |   |   |   |   |
| Master gain (dB) | 3.2 |   |   |   |   |   |   |   |   |
| Limiter, most reduction (dB) | 1.1 |   |   |   |   |   |   |   |   |
| Room reverb | Small wood room, 0.5 s, 10 ms pre-delay, return HPF 250 |   |   |   |   |   |   |   |   |
| Files as delivered |   |   |   |   |   |   |   |   |   |
| File | Integrated (LUFS) | True peak (dBTP) | Length (s) |   |   |   |   |   |   |
| EF-PA-057\_Raven-Run\_Full.flac | -16.1 | -1.2 | 87.1 |   |   |   |   |   |   |
| EF-PA-057\_Raven-Run\_No-Banjo.flac | -17.2 | -1.3 | 87.1 |   |   |   |   |   |   |
| EF-PA-057\_Raven-Run\_No-Mandolin.flac | -17 | -1.2 | 87.1 |   |   |   |   |   |   |
| EF-PA-057\_Raven-Run\_No-Fiddle.flac | -17.4 | -1.4 | 87.1 |   |   |   |   |   |   |
| EF-PA-057\_Raven-Run\_No-Guitar.flac | -16.9 | -1.6 | 87.1 |   |   |   |   |   |   |
| EF-PA-057\_Raven-Run\_No-Bass.flac | -16.6 | -1.9 | 87.1 |   |   |   |   |   |   |

## EF-PA-058\_Tates-Creek-Breakdown\_Full.flac

[Open the file](output/EF-PA-058_Tates-Creek-Breakdown_Full.flac) · FLAC file, 8.5 MB

Sound file (8,700 KB).

## EF-PA-058\_Tates-Creek-Breakdown\_No-Banjo.flac

[Open the file](output/EF-PA-058_Tates-Creek-Breakdown_No-Banjo.flac) · FLAC file, 8.1 MB

Sound file (8,276 KB).

## EF-PA-058\_Tates-Creek-Breakdown\_No-Bass.flac

[Open the file](output/EF-PA-058_Tates-Creek-Breakdown_No-Bass.flac) · FLAC file, 8.4 MB

Sound file (8,617 KB).

## EF-PA-058\_Tates-Creek-Breakdown\_No-Fiddle.flac

[Open the file](output/EF-PA-058_Tates-Creek-Breakdown_No-Fiddle.flac) · FLAC file, 8.2 MB

Sound file (8,402 KB).

## EF-PA-058\_Tates-Creek-Breakdown\_No-Guitar.flac

[Open the file](output/EF-PA-058_Tates-Creek-Breakdown_No-Guitar.flac) · FLAC file, 8.3 MB

Sound file (8,507 KB).

## EF-PA-058\_Tates-Creek-Breakdown\_No-Mandolin.flac

[Open the file](output/EF-PA-058_Tates-Creek-Breakdown_No-Mandolin.flac) · FLAC file, 8.2 MB

Sound file (8,406 KB).
