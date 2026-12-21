# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Holmes\_Kitchen\_mix\_notes.docx

[Open the file](output/Holmes_Kitchen_mix_notes.docx) · Word document, 40 KB

Job 26-118, October 2026. Source: PVSA 0417, reel 2, band 3 (access copy). Agreement PVSA-U-2026-19, clauses 4 to 7.

#### In short

David’s fiddle comes only from the fiddle chair and his mother’s organ only from the organ. Piotr comes in on his own chair at the second part. The waltz is complete and in order, at the speed and pitch it was played in 1961. The organ on the tape now matches the organ in the room, and the guitar is tuned to it, so Hassan can sit down and play along with the organ exactly as it is. No notes of David’s or his mother’s were retimed or retuned. One 0.4-second hole in the fiddle track was filled from David’s own playing.

#### 1. Speed and pitch of the tape

The 1961 recorder ran fast and drifted, so the tape plays back slow, and by a changing amount. The proof is the mains hum it recorded that night, which should be 60 Hz. I tracked that hum on the organ channel through the whole band and resampled both channels together so it sits at 60 Hz throughout.

| **Tape index**               | **0:03.4** | **0:16.8** | **0:34.9** | **0:52.7** | **1:03.6** |
|------------------------------|------------|------------|------------|------------|------------|
| 1961 hum as transferred (Hz) | 57.35      | 57.84      | 58.23      | 58.40      | 58.41      |
| Speed-up applied             | 4.6%       | 3.7%       | 3.0%       | 2.7%       | 2.7%       |

Nothing was tuned by ear or to another instrument. The check is Hassan’s report: after the hum correction alone, the organ keys from F#3 to A4 land within about 1.5 cents of his measurements (A = 435), from the first bar to the last chord. The fiddle sits with the organ to about a cent on average.

#### 2. Hum and hiss

There are two hums. One is the 1961 hum and its harmonics (2, 3 and 5). The other is exactly 60.00 Hz and 180 Hz, at −63 and −73.5 dBFS, and came in **during the 2024 transfer**. Both were subtracted as tracked sine waves, not notched, so no organ notes were thinned. The floor of the run-in fell from about −61 to −83 dBFS. I used no hiss reduction. What is left reaches the brass mark at about 19 dB, under 38 dB of ventilation, and removing it would have cost some bow sound.

#### 3. Separating the two players

Each microphone heard the other player 5.4 ms late (about six feet, as in the photograph) plus the sound of the kitchen. I modelled each path as a 0.30-second filter, worked at 24 kHz because the tape holds nothing above about 9 kHz. The filters were first fitted where one player is alone (the organ introduction and the solo fiddle bar), then refined over the whole tune, giving most weight to moments and frequencies where the other player is quiet. Subtracting each filtered player from the other’s track gives the two stems. No gating, spectral masking or resynthesis was used.

| **Leak**                  | **Before** | **After**  | **Measured in**    |
|---------------------------|------------|------------|--------------------|
| Organ in the fiddle track | −45.4 dBFS | −72.0 dBFS | Organ introduction |
| Fiddle in the organ track | −46.7 dBFS | −70.7 dBFS | Solo fiddle bar    |

Both players average about −36 dBFS on the same scale, so what is left is roughly 35 dB beneath the one you are standing next to.

#### 4. Repair (the only one)

| **Place**                                                                       | **Length**                                                     | **What was lost**                                                 | **Where the fill came from**                                                                                                      |
|---------------------------------------------------------------------------------|----------------------------------------------------------------|-------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Tape 0:49.50 to 0:49.91, left track. Show file 52.60 to 53.03 s including joins | 0.41 s lost. 0.43 s filled, with a 12 ms crossfade at each end | The middle of one held E, sixth bar of the first part, third time | The same held E, same bar, first time through: tape 0:13.61 to 0:14.06. Lowered 0.5 dB at the start to 2.2 dB at the end to match |

Only the fiddle was patched. For those 0.4 seconds the faint fiddle in the organ track could not be cancelled and stays about 12 dB under the organ. **For Henry:** the dropout is not in the transfer report. The 1961 hum disappears with the music but the transfer hum carries on, so the loss is on the tape or at the playback head, not in the file. If the reel plays clean there, a fresh transfer of that second would be better than my patch.

#### 5. Piotr’s guitar (take 3)

**Headphone spill.** The open-back headphones put the 1961 tape into his microphone at about −63 dBFS. The agreement wants none of it in the guitar channel. I rebuilt Brandon’s guide, fitted a filter to the spill where Piotr is not playing, and subtracted it from the whole take. It went to −95 dBFS, the same as his recording before any music starts.

**Timing.** The spill also shows the laptop recorded him 61 ms late, so I took that off. The guide was sped up by a flat 4.7%, but the right figure falls from 4.6% to 2.7%. Left alone, the guitar would have run steadily ahead of the tape. Each of his 94 strums was therefore moved whole to the same moment of the tune he played it against, with 10 ms crossfades just before each strum. After that his downbeats fall within about 30 ms of the organ’s. That is his push and pull, and I left it.

**Tuning.** Lowered 19.8 cents, from A = 440 to the organ’s A = 435 (resampled by 435/440). If Piotr ever plays live in the room, his tuner should be set to 435.

#### 6. Rain

A truck’s backup beeper (1,250 Hz) runs through Brandon’s recording from 17.5 to 25 s. I used only the clean stretches either side, with 1.5-second crossfades, and wrapped the end into the beginning so the 80-second loop has no seam. It is steady at 46 dB throughout.

#### 7. Levels and filters

| **Channel** | **Wanted at X** | **Delivered at X** | **RMS in file** | **Peak / limit (dBFS)** | **High-pass** |
|-------------|-----------------|--------------------|-----------------|-------------------------|---------------|
| 1 Rain      | 46 dB           | 46.0 dB            | −46.5 dBFS      | −30.1 / −3              | 90 Hz         |
| 2 Organ     | 64 dB           | 62.5 dB            | −34.5 dBFS      | −19.7 / −3              | 55 Hz         |
| 3 Fiddle    | 67 dB           | 65.5 dB            | −19.5 dBFS      | −6.4 / −6               | 160 Hz        |
| 4 Guitar    | 61 dB           | 59.5 dB            | −34.0 dBFS      | −17.1 / −3              | 80 Hz         |

**The call here:** at the full wanted figures the three players reach 70.7 dB together on a slow meter, over the reading-room limit, and the fiddle would peak at −4.9 dBFS, into its amp limiter. So all three come down 1.5 dB together, inside Sean’s 2 dB allowance, with the balance between them unchanged. The loudest moment is now 69.2 dB. These are calculated from Sean’s readings. There is no compression, limiting, tone shaping or added reverb on anything.

**Timeline:** first organ note at 8.00 s, guitar in at 29.67 s, last of the fiddle and organ at 66.39 s, guitar gone by 67 s, then rain alone to 80 s.

**Handset and hearing loop:** the same four channels, weighted by Sean’s readings to give the balance at X, at −18.0 LUFS and −6.0 dBTP. Fiddle leans left and organ right, as on the tape, by 6 dB only, so either side alone still carries everyone. Summed to mono, the balance holds within 0.25 dB.

#### Credit

David Holmes and his mother, Argyle, 1961. Penobscot Valley Sound Archive. Guitar added 2026 by Piotr Campbell, David Holmes’s great-grandson.

## kitchen\_handset.wav

[Open the file](output/kitchen_handset.wav) · sound, 22.0 MB

Sound file (22,500 KB).

## Kitchen\_light\_cues\_show\_times.xlsx

[Open the file](output/Kitchen_light_cues_show_times.xlsx) · Excel workbook, 6 KB

**Sheet: Cues**

| Holmes Kitchen: light cues |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Job 26-118. Grace Park, controls. Draft 2, 6 October 2026. Controller chases the audio player's clock, so cues fire on show-file time. Seconds to two places please. |   |   |   |   |   |   |   |
| Cue | Fires on | Light | Level | Fade (s) | Tape index (Henry) | Show time (s) | Note |
| L1 | Start of file | Window, cool | 40% | 3 |   | 0 | Snap check point |
| L2 | First organ note | Organ lamp | 70% | 0.2 | 0:03.4 | 8 |   |
| L3 | First fiddle note | Fiddle chair lamp | 70% | 0.2 | 0:07.8 | 12.27 |   |
| L4 | First part comes round again, downbeat | Organ + fiddle | 80% | 1 | 0:16.8 | 20.95 |   |
| L5 | First guitar note | Guitar chair lamp | 70% | 0.2 | not on tape | 29.67 | This one is the reveal. Has to land on the note |
| L6 | First part, third time, downbeat | All three | 90% | 1 | 0:43.7 | 47 |   |
| L7 | Second part, last time, downbeat | All three | 100% | 2 | 0:52.7 | 55.69 |   |
| L8 | Fiddle alone, downbeat | Organ + guitar down | 15% | 0.1 | 1:00.4 | 63.2 | Quick |
| L9 | Last chord | All three | 100% | 0 | 1:01.6 | 64.44 | Snap, no fade |
| L10 | Last sound of the fiddle and organ has gone | All three out | 0% | 4 | 1:03.6 | 66.39 | Guitar string still ringing for about 0.3 s after this |
| Column G is measured on the finished kitchen\_show\_4ch.wav, at the start of each note. Do not convert from column F: the tape speed drifts, and the index is only to a tenth. |   |   |   |   |   |   |   |

## kitchen\_show\_4ch.wav

[Open the file](output/kitchen_show_4ch.wav) · sound, 43.9 MB

Sound file (45,000 KB).
