# Program the Lanterns on the Water accompaniment sequence

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Sound Engineering Technicians](../README.md) › everyday assignment for O\*NET task 7731

> **O\*NET task:** Create musical instrument digital interface programs for music projects, commercials, or film postproduction.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Program a complete multitrack MIDI accompaniment for a two-part children's choir song from a rhythm chart, arranger's notes and house sequencing standard. |
|:---|:---|
| Employer (invented) | Prairie Avenue Music Co., Chicago, IL |
| To hand over | Standard MIDI file, with running time stated in the reply |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sandra Aguilar, Director of Recorded Products <saguilar@prairieavenuemusicco.com>  
> **To:** Peter Singh, MIDI Programmer <psingh@prairieavenuemusicco.com>  
> **Cc:** Keith Rodriguez; Amber Martin  
> **Date:** Friday, December 11, 2026  
> **Subject:** PAM 4127, "Lanterns on the Water": TRAX sequence, due December 17
>
> Dear Peter,
>
> Please program the accompaniment sequence for "Lanterns on the Water," our two-part treble title by Dmitri Yazzie on the Spring 2027 choral list. I require the complete piece, all 63 bars, with every instrument on the production order written out and the two guide vocals in place.
>
> The following are attached:
>
> - Master rhythm chart, Rev. B
> - Dmitri's arranger notes
> - The vocal parts, exported by Amber's department from the engraving file
> - Our TRAX sequence standard, rev. 7
> - Production order RP-26-0388
>
> The chart gives the voices, the chord changes and the few written instrumental lines. The piano, guitar, bass, string pad and percussion parts are yours to compose from the changes, following Dmitri's notes. Please bear in mind that Amber will take the printed piano part directly from your piano track in January.
>
> Please deliver one Standard MIDI file (.mid), named and laid out according to the standard, by the end of the day on Thursday, December 17. Keith will load it into his mix template the following morning, and Stephanie Armstrong's singers will record to it on January 9. It should therefore be ready to use as it stands.
>
> In your covering reply, kindly state the running time in minutes and seconds, so that Amber may correct the timing on the title page.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Sandra Aguilar  
> Director of Recorded Products  
> Prairie Avenue Music Co.  
> Chicago, Illinois

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PAM4127\_ArrangerNotes.docx](inputs/PAM4127_ArrangerNotes.docx) · Word document, 38 KB
- [PAM4127\_MasterRhythmChart\_RevB.pdf](inputs/PAM4127_MasterRhythmChart_RevB.pdf) · PDF, 185 KB
- [PAM4127\_Vocals\_SibeliusExport.mid](inputs/PAM4127_Vocals_SibeliusExport.mid) · MIDI music, 8 KB
- [ProductionOrder\_RP-26-0388.pdf](inputs/ProductionOrder_RP-26-0388.pdf) · PDF, 4 KB
- [TRAX\_SequenceStandard\_rev7.xlsx](inputs/TRAX_SequenceStandard_rev7.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PAM4127\_LanternsOnTheWater\_TRAX\_v1.mid](output/PAM4127_LanternsOnTheWater_TRAX_v1.mid) · MIDI music, 35 KB

PAM4127\_LanternsOnTheWater\_TRAX\_v1.mid:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PAM4127_LanternsOnTheWater_TRAX_v1.mid, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PAM4127_LanternsOnTheWater_TRAX_v1.mid, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="PAM4127_LanternsOnTheWater_TRAX_v1.mid, page 3" width="300"></a>

Covering note. The graders had it too.

> Dear Sandra,
>
> The sequence for PAM 4127 is finished: all 63 bars, all eleven tracks, laid out to TRAX standard rev. 7.
>
> **Running time: 2:48** (168.4 seconds, downbeat of m. 1 to the final cutoff, count-off excluded). Amber should replace "ca. 2:50" with 2:48. It is under the 3:00 limit.
>
> **For Keith**
> - Print m. 1 is sequence bar 3, after the two-bar count-off.
> - The final bar lasts exactly 5 seconds, followed by one empty bar.
> - I checked the file by measurement, by test render through a General MIDI sound set, and by printing out the pitched parts. I have not judged the balance by ear on your template sounds, so please play it through once on the 18th.
>
> **For Amber**
> - The piano track splits cleanly at middle C: everything from middle C up is right hand, everything below is left. No hand spans more than an octave.
> - It quantizes to straight eighths; I printed it that way and it reads cleanly.
> - The guide vocals match your export in every pitch and entrance, and the notes agree with the Rev. B chart. The words are carried over. The only change is that the last note is held a hair longer, so the voices release with the band.
>
> **For Dmitri: three choices of mine**
> - **Bars 20 and 55:** the chart shows a half note on the beat-3 hit, but his notes ask for air there. I followed the notes. Piano, guitar and bass play an eighth, then rest until the fill. The voices hold their written length, as does the string line in 55.
> - **Verse 2:** the chart gives no dynamic, so I carried *mp* on from the interlude and let it build from 27, when the strings enter, into the *f* at Chorus 2.
> - **Bar 63:** the piano right hand has G♯ and B under the written E, to fill out the final chord.
>
> If any of these should change, please let me know before Amber takes down the piano part in January.
>
> Sincerely,  
> Peter
>
> File: output/PAM4127_LanternsOnTheWater_TRAX_v1.mid

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 63 bars and every instrument are there. The guide vocals match the supplied parts, and the chords, tempo changes, key change and ending follow the chart and house standard. It can go straight to the mixer.
- **Nothing** (counts). All 63 bars and every instrument are there. The guide vocals match the supplied parts, and chords, tempo changes, hits and the ending follow the chart and house standard. It can be loaded and sung to as delivered.
- **Nothing**. All 63 bars are there. Guide vocals match the export, and written lines, chords, tempos and track settings follow the chart and house standard. The file should load straight into the mix; music runs about 2:48.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A complete backing track, ready to load: all 63 bars, every instrument entering where asked, guide vocals matching the supplied parts, and tempo changes and ending as specified. It runs about 2:48. Checked note by note against the chart and house standard, it shows no mistakes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | All 63 bars follow the chart, notes and house standard closely, with playable piano and guitar parts that build sensibly to the key change. | Every bar follows the chart, arranger's notes and house standard closely, with playable parts that build properly to the key change. | Follows the chart, arranger notes and house standard almost to the letter across all 63 bars, with exact guide vocals and correct tempo changes. |
| What holds it back | The running time Sandra asked for is not in the files handed in, and some chorus piano and strum patterns are plain and repetitive. | The folder holds no covering note with the running time, and some strum and groove patterns sound a little formulaic. | The composed parts are safe and patterned, and no covering reply stating the running time is in the folder. |
| Why this grade | Tempo changes, key change, held last bar, band hits, guide vocals and track settings all check out. The composed parts are varied and playable, so the file can go straight into the mix, which is rare first time. | The file can be loaded and sung to as it stands. Tempo changes, hits, suspended chords, guide vocals and the final five-second hold are all right, where most programmers would slip on a few. | The file can be loaded and sung to as it stands. Chords, hits, fills, key change, slow-downs and final hold all match the instructions, where most programmers would let a few small rule breaks through. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 63 bars, instruments, guide vocals, tempo changes and the stated 2:48 running time match the request. The one stray low piano note in bar 6 fits the chord and would not stop anyone mixing, singing or printing.
- **Nothing** (counts). All 63 bars, every instrument, guide vocals, tempo changes and the 2:48 running time check out against the request. The one low piano note in bar 6 still belongs to the chord and would pass in normal use.
- **Nothing**. All 63 bars, voices, chords, tempos and track settings match the request, and the stated 2:48 running time is right. One low piano note in bar 6 slightly changes a chord, but it passes quickly and stops nobody using the file.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In bar 6 the piano's left hand drops to a low A halfway through, though the chart wants C♯ as the lowest note all bar. No bass is playing to cover it, so the harmony shifts slightly from what the arranger asked. *(fact or figure)*

The verdict: A complete, ready-to-load sequence: all 63 bars, correct tempos, keys, entries, hits and guide vocals, with an accurate 2:48 running time. The only flaw found is one low piano note in bar 6 that departs slightly from the written chord.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 63 bars follow the chart, arranger notes and house standard almost to the letter, with correct tempos, hits, resolutions and playable parts. | Every bar, tempo change, hit, chord and house rule is in place, with varied, playable parts that load straight into the mix template. | It follows the chart, arranger's notes and house standard almost to the letter, with varied, playable parts and a correct running time of 2:48. |
| What holds it back | The parts are competent but somewhat patterned, balance was not judged by ear, and the piano's left hand leaves the requested low note in bar 6. | The piano left hand drops off the written bass note in bar 6, and balance was never judged by ear. | The piano's left hand drops below the requested bass note in bar 6, and the balance was never judged by ear. |
| Why this grade | The file can be loaded and sung to as delivered. Timing, vocals, key change and ending check out, and the reply flags the few judgment calls. Most professionals would miss more of these detailed rules. | The file is complete and follows the chart, arranger's notes and house standard almost without fault. The running time is right, and the reply flags the few judgment calls. Most professionals would leave more to fix. | The file can be loaded and recorded to as it stands. Tempo changes, the key change, band hits, fills and guide vocals are right, and the cover note flags real choices. Only one trivial bass-note slip was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- File format: Type 1, 480 PPQ, 11 tracks in standard order with correct names, channels, program bytes and CC7/10/91 values; no SysEx or bank select; file name follows the rule. Pass.
- Conductor track: D major at top and E major at m. 48; 2/4 at m. 47 and back to 4/4; every marker name and bar position matches Rev. B. Pass.
- Tempo map: 92, then 84 at m. 39; ritard steps every eighth and reaches 72 on the last eighth of m. 47; 92 at m. 48; reaches 66 on the last eighth of m. 62; m. 63 lasts 5.000 s. Pass.
- Running time recalculated from the tempo map: 168.44 s from m. 1 to cutoff, which is 2:48. Matches the message and is under 3:00.
- Guide vocals compared note by note with the export (260 and 238 notes): all pitches, starts and lyrics identical, velocity 90. Only the final note is 7.5 ticks longer, which the message discloses. Pass.
- Guide vocals, hook and string top line read against enlarged images of the chart: no wrong notes.
- Chords, slash basses and suspensions checked bar by bar in piano, guitar, bass and strings: roots and slash notes agree, and no third is played early at 12, 18, 30, 36, 46, 53 or 59. Pass.
- Who plays where, compared with Dmitri's table: entries, rests, grooves, fills, crashes, hits, tambourine, suspended cymbal roll and tom fill are all in place. Pass.
- Hits at 20, 38 and 55 fall exactly on the grid; there is air on beat 3 at 20 and 55, and the chord rings at 38 with no fill. Pass.
- Piano: splits at middle C, no hand spans more than an octave, all onsets fall on eighths, and the pedal changes with every chord. Matches the message.
- Guitar voicings checked for fingering and the 6-note limit, bass for single notes, and all instrument ranges against the standard. Pass.
- Feel and velocities: pitched parts and kit within 12 ticks of the grid, strums within 33 ticks, levels fit the dynamics table, no bar is an exact copy of another. Pass.
- Count-off sticks, click notes and velocities, the two-beat click in m. 47 and the single click in m. 63 all follow the standard. Pass.
- Ending: all pitched parts release together at tick 123840, CC64 is 0, there are no hanging or overlapping notes, and one empty bar follows. Pass.

Inspector 2:

- File format, name, PPQ (480), Type 1, 11 track names, order, channels, programs and CC7/10/91 against standard rev. 7: all match
- Tempo map, meter and key changes, 2/4 bar at m. 47, markers at A–J plus Count-off: all match chart Rev. B; both ritards step per eighth and reach 72 and 66
- Running time recomputed from the tempo map: 168.44 s from m. 1 to cutoff, so 2:48 is right; m. 63 lasts 5.0 s and one empty bar follows
- Guide vocals compared note by note and syllable by syllable with the export: identical except the last note, 7.5 ticks longer, as the message discloses; pitches also read against the chart
- Hook (piano R.H., and glockenspiel 15ma above written) and string top line in 31–38 and 48–55: match the chart
- Chords, slash basses and sus resolutions in piano, guitar, bass and strings: no early thirds at 12, 18, 30, 36, 53, 46 or 59; one left-hand slash-chord slip in m. 6
- Playability: no piano hand exceeds an octave, guitar voicings are all fingerable in standard tuning, bass is one note at a time, strings use 3–4 voices, all ranges are within the standard
- Kit and percussion against the groove grids, crashes, hits, fills, cymbal roll, count-off and click: all match the arranger's notes
- Entries and rests by section against the arranger's table: all correct
- Timing feel, velocities, pedal changes, common release at the end of m. 63, hanging or overlapping notes: all within the house rules
- Message claims (split at middle C, straight eighths, mm. 20 and 55, m. 63 voicing): true of the file; the test render could not be checked

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Running time is about 2:48 (168.4 s), count-off excluded: mm. 1-38 at 92 (152 beats, 99.1 s); mm. 39-45 at 84 (28 beats, 20.0 s); mm. 46-47 rit. 84 to 72 (6 beats, about 4.6 s); mm. 48-61 at 92 (56 beats, 36.5 s); m. 62 rit. 92 to 66 (about 3.1 s); m. 63 5.0 s. 2:48 to 2:49 is acceptable depending on ritard curve.
   - The work **agrees**
2. File is Type 1, 480 PPQ, named like PAM4127\_LanternsOnTheWater\_TRAX\_v1.mid, with 11 tracks in standard order, channels and program bytes (piano 0, guitar 25, bass 33, glock 9, strings 48, guides 52, drums on channel 10).
   - The work **agrees**
3. Print m. 1 is sequence bar 3 after a two-bar count-off at 92; sequence has 65 bars of music plus one empty bar. With 4/4 throughout except m. 47, m. 1 starts at tick 3840, m. 47 at 92160, m. 48 at 93120 and m. 63 ends at tick 123840.
   - The work **agrees**
4. Conductor track: 4/4, 2/4 at print m. 47 (sequence bar 49), 4/4 at m. 48 (bar 50); D major at top, E major at m. 48; m. 63 at 48 BPM so four beats last 5 seconds; markers Count-off and A to J at print mm. 1, 5, 13, 21, 23, 31, 39, 48, 56, 60.
   - The work **agrees**
5. Guide vocals match the export (Part I 260 notes, Part II 238 notes), rescaled from 256 to 480 PPQ, moved two bars later, velocity 90.
   - The work **agrees**
6. Glock hook sounds two octaves above written: m. 1 is notes 98, 93, 98, 100, 102, 98; it plays only mm. 1-4, 21-22 and 60-63. Piano right hand has the hook at written pitch (74, 69, 74, 76, 78, 74).
   - The work **agrees**
7. Band hits on beats 1, 2, 3 of mm. 20 (G, A, D), 38 (G, A, Bm7) and 55 (A, B, C#m7), on the grid; written string line on top in mm. 31-38 and up a whole step in mm. 48-55.
   - The work **agrees**
8. Entries follow the table: bass and guitar in at m. 9, kit at m. 13 (pickup fill m. 12), strings m. 27, guitar and kit silent in the bridge, bass back m. 43, tom fill over both beats of m. 47, kit and tambourine out after the m. 59 crash; slash-chord bass notes observed and sus thirds not early.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
