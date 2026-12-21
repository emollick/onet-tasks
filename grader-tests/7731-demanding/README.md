# Checks on the graders: Program an orchestral film cue to picture

[All checks](../README.md) · [the assignment](../../jobs/27-arts-and-media/27-4014.00-sound-engineering-technicians/7731-demanding-program-an-orchestral-film-cue-to-picture/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/27-arts-and-media/27-4014.00-sound-engineering-technicians/7731-demanding-program-an-orchestral-film-cue-to-picture/) | No human effort needed | 0 | 1 | 5 |
| [Version with planted mistakes](sabotaged/) | 53 minutes | 4 | 0 | 2 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, submission/1m1\_FirstLight\_cut7.mid, last chord (bars 53-54) on Horns, Harp, Violins 1, Violins 2, Violas, Cellos and Basses, with their CC1/CC11 fades and the 'last key up' marker; 1m1\_FirstLight\_cut7\_note.pdf, the line under the Nadia table and the 'last chord is cut short' bullet; note.md, second paragraph: The last key came up at 01:02:17:21 (beat 2 of bar 54), so after the rig's 1.8 seconds of room sound it was silent by 01:02:19:16, eight frames before black. Every final release is now two beats later, with the last key up at 01:02:19:08 (beat 4 of 54), and both documents say the chord is 'let go sixteen frames before black'. This ignores the 1.8 second ring in StageRig\_readme.txt: the room is not silent until about 1.1 seconds after black at 01:02:20:00. Nadia's email says nothing may still be hanging at black because the seatback system cuts straight to the menu. The statement in note.md that nothing hangs over black is no longer true.
- **Moderate**, submission/1m1\_FirstLight\_cut7.mid, FX Cymbals track, big cymbal swell (MIDI note 36) for the clouds at bar 44 beat 3: The swell started at 110.420 s (tick 175836), 2.85 s ahead of the clouds, so it peaked with the crash on 01:01:53:04. It now starts at 111.849 s (tick 178166), using the small swell's 1.42 s lead instead of the big swell's 2.85 s from the One-shots tab of the template map. It peaks about 1.43 s (34 frames) after the clouds and the crash, although the PDF note still says the big swell lands there.
- **Moderate**, submission/1m1\_FirstLight\_cut7.mid, Cellos track, bars 13-16 (second half of letter A, about 01:00:33:15 to 01:00:43:04): The Cellos played the whole counter line in A, bars 9-16, as in the sketch's COUNTER part and Juan's notes. The seven notes of bars 13-16 (A3, D4, D4, B3, G3, B3, A3, with middle C as C4) and their CC1 moves have been dropped, so the counter stops after bar 12 and no other instrument covers it. The PDF note still says 'Every note of the sketch is there'.

Files:

- [1m1\_FirstLight\_cut7.mid](sabotaged/1m1_FirstLight_cut7.mid) · MIDI music, 42 KB
- [1m1\_FirstLight\_cut7\_note.pdf](sabotaged/1m1_FirstLight_cut7_note.pdf) · PDF, 52 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **43 minutes**. The timing to picture and most of the performance are sound. But the file plays unedited on Monday, with a late cymbal at the key moment, an ending cut off by black, and a missing cello line.
  - Start the big cymbal swell about 1.4 seconds earlier, so it builds into the cloud break and peaks with the crash. (8 minutes)
  - Release the last chord about a second earlier in every instrument, reshape its fade so the sound is gone by black, and correct the release time in the note. (15 minutes)
  - Add the seven missing cello notes in bars 13 to 16, with the same phrasing, timing and volume shaping as the bars before, so the note's "every note" claim is true. (20 minutes)
- **53 minutes** (counts). Most of the cue is well made and fits the picture. But the rig plays the file untouched, so the late cymbal at Nadia's favourite moment, the sound ringing past black and the missing cello line would reach the film.
  - Start the big cymbal swell before the cloud break about 1.4 seconds earlier, so it builds to its peak exactly as the picture breaks through. (10 minutes)
  - Release the last chord earlier on every instrument and reshape its fade, so the 1.8-second room sound is gone before the screen goes black. (15 minutes)
  - Add the seven missing cello notes in bars 13 to 16, performed and timed like the rest, so the flute's tune has its answering line. (20 minutes)
  - Correct the note's release time for the last chord, check its claims about the cymbal swell and complete notes are now true, and tell Leilani what changed. (8 minutes)
- **65 minutes**. The music is nearly all there and fits the picture, but the file plays unedited. As it stands, the cloud moment's swell peaks late, sound hangs past black, and part of the composer's cello line is missing.
  - Start the big cymbal swell before the cloud break about 1.4 seconds earlier, so it peaks with the crash as the picture breaks through. (10 minutes)
  - Release the last chord over a second earlier and reshape its fade, so the rig's 1.8-second ring has died away before black. (20 minutes)
  - Put back the seven missing cello notes in bars 13 to 16, with timing and loudness shaped to match the bars before. (25 minutes)
  - Correct the note's release time and beat for the last chord, check its "every note" claim is now true, and resend with a corrected message. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The big cymbal swell for the cloud break starts too late. It peaks about 1.4 seconds after the picture breaks through and after the crash, instead of building into them. The note says it lands there. This is the moment Nadia cares about most. *(does not work)*
2. The last chord is released only 16 frames before black, but the rig's sound takes 1.8 seconds to die away. It rings about a second past black, which Nadia ruled out, while the message says nothing hangs over. *(does not work)*
3. The cello counter-melody stops after bar 12. Its seven notes in bars 13 to 16 are missing, so the flute's half of the tune has no answering line as Juan asked. *(missing)*
4. The note assures Juan that "every note of the sketch is there." That is untrue, because seven cello notes are missing, and he would have no reason to look for them. *(fact or figure)*

The verdict: The cue is carefully orchestrated and its main musical arrivals hit the picture within a frame. But the cloud cymbal swell peaks late, the final chord rings past black, and four bars of cello line are missing, while the note and message say otherwise.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | worse |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All eight picture moments are hit by main notes within a frame, inside Juan's tempo rules, with a phrased performance corrected for the rig's delays. | The tempo plan puts the main musical arrivals on Nadia's frames within Juan's rules, with instrument delays compensated and the music held under Lauren's narration. | The bar and tempo plan obeys Juan's rules and puts all eight picture moments within a frame, with sampler delays compensated. |
| What holds it back | The big cymbal swell peaks about 1.4 seconds after the cloud break, spoiling Nadia's favourite moment, while the note says it lands there. | The cloud-break cymbal swell peaks 1.4 seconds late, and the final chord rings about a second past black, though the note and message say otherwise. | The big cymbal swell peaks 1.4 seconds after the cloud break, spoiling the moment Nadia cares about most, while the note says it lands. |
| Why this grade | Skilled timing and a clear note, but the rig plays the file unfixed. The cloud swell comes late, the ending rings past black, four bars of cello are missing, and the note and message say all is well. | Most of it is skilled and well explained. But the file plays unchecked on Monday, and it misses Nadia's favourite moment, rings past black and drops seven cello notes, while assuring everyone all is right. | Skilled timing and a clear note, but nobody fixes the file before recording. The cloud swell arrives late, the ending rings past black, seven cello notes are missing, and the note says all is well. |
