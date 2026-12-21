# Translate steno notes into meeting captions

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Court Reporters and Simultaneous Captioners](../README.md) › everyday assignment for O\*NET task 8663

> **O\*NET task:** Record symbols on computer storage media and use computer aided transcription to translate and display them as text.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Translate a captioner's raw steno notes from a water authority board meeting into a timed caption file and bring the meeting's steno dictionary up to date. |
|:---|:---|
| Employer (invented) | Radnor State University, Captioning and Access Services, Nashville, TN |
| To hand over | WebVTT caption file and updated RTF/CRE job dictionary |
| Time a person needs from scratch | **5 hours** (three estimates: 4.5, 5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tiffany Harvey, Board Secretary, Stones Bend Regional Water Authority  
> **To:** Christina Rahman <crahman@radnorstate.edu>  
> **Date:** Thursday, September 17, 2026  
> **Subject:** Caption file for the September 15 Board meeting (your job CAS-26-0917)
>
> Dear Ms. Rahman:
>
> Thank you for captioning the Board of Directors' regular meeting on Tuesday evening. The Authority will post the recording on its website on Friday, September 25, and it must carry complete captions on that date.
>
> Your office tells me that the caption text from the live session was lost when the file closed, but that your steno notes are complete. Please translate the notes and prepare the caption file for the full meeting, from the opening gavel to the closing gavel. The recording is with our cable channel for sound work until next Thursday. Its running time will not change, so the timecodes in your notes will still match it.
>
> Please send the following by noon on Wednesday, September 23:
>
> 1. The caption file for the meeting, in WebVTT format (.vtt).
> 2. The job dictionary for our meetings, in RTF/CRE format (.rtf), brought up to date with the speakers, names and terms from this meeting. It will be loaded for the October 20 meeting.
>
> I enclose the board packet, which has the current roster and the spelling of names and terms, and our caption file requirements. Your office has placed your steno notes, your main dictionary, the July job dictionary and your job sheet in the same folder.
>
> Two members joined the Board in August and Mr. Wood is now Vice Chair, so please follow the roster in the packet for the speaker labels.
>
> Respectfully,
>
> Tiffany Harvey  
> Board Secretary  
> Stones Bend Regional Water Authority  
> Nashville, Tennessee

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAS-26-0917\_job\_sheet.docx](inputs/CAS-26-0917_job_sheet.docx) · Word document, 37 KB
- [Rahman\_main\_dictionary.rtf](inputs/Rahman_main_dictionary.rtf) · document, 26 KB
- [SBRWA\_2026-09-15\_steno\_notes.txt](inputs/SBRWA_2026-09-15_steno_notes.txt) · text, 75 KB
- [SBRWA\_board\_packet\_2026-09-15.pdf](inputs/SBRWA_board_packet_2026-09-15.pdf) · PDF, 30 KB
- [SBRWA\_caption\_requirements.pdf](inputs/SBRWA_caption_requirements.pdf) · PDF, 4 KB
- [SBRWA\_job\_dictionary\_2026-07.rtf](inputs/SBRWA_job_dictionary_2026-07.rtf) · document, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SBRWA\_2026-09-15\_captions.vtt](output/SBRWA_2026-09-15_captions.vtt) · subtitles, 23 KB
- [SBRWA\_job\_dictionary\_2026-09-15.rtf](output/SBRWA_job_dictionary_2026-09-15.rtf) · document, 3 KB

Covering note. The graders had it too.

> Dear Ms. Harvey:
>
> The caption file and the updated job dictionary for the September 15 meeting are ready. The captions were made from the steno notes alone, because the recording is still with the cable channel. Please play the file against the recording when it comes back on Thursday, before you post on Friday.
>
> **Caption file.** It has 336 captions, from the opening gavel at 0:14.7 to the closing gavel at 15:06.4. I checked it against Form BS-12 for line length, caption length and overlaps, and it meets all three. The job sheet says the notes run 1.8 seconds behind the speech, so I moved every time earlier by that amount.
>
> Please check these points against the recording:
>
> 1. **Three speakers.** The notes mark a change of speaker here but not who spoke. I took the names from the exchange around each remark:
>
> | Time | Words | Label used |
> |---|---|---|
> | 4:40 | "Thank you. That would help." | DIRECTOR NAKAMURA |
> | 7:19 | "That's good. Thank you." | DIRECTOR STEVENS |
> | 12:36 | "Neither do I, sir." | MS. FREEMAN |
>
>    The third is the least certain.
>
> 2. **Stage 2 at 6:48.** The caption reads "can stay open under Stage 2." The notes have a slip at the number, and I took it from Resolution 2026-14, measure 5. I corrected 15 other slips in the notes from context, such as "river" and "budget." None of those changes a figure or a vote.
>
> 3. **Chevrons on the cable channel.** One program I tested dropped the ">>" but kept the speaker's name. Please ask the channel to run a short test.
>
> **Job dictionary.** It now has 72 entries, up from 28 in July.
> - **Added:** labels and names for Director Stevens, Director Nakamura and you, and the places and terms from this meeting.
> - **Changed:** Mr. Wood's label is now VICE CHAIR WOOD, and "Vice Chair Wood" replaces the old "Director Wood" entry. "Drought Plan" is capitalized, as in the packet.
> - **Set for your meetings:** "gage" replaces the main dictionary's "gauge."
> - **Update in January:** the entries for "Resolution 2026-" and "Contract 26-" carry this year's number.
>
> All other July entries are unchanged. I translated the September 15 notes with the new dictionary and the main dictionary together, and the new entries came out correctly. I have not loaded it in captioning software, so please have the October 20 captioner load it before that day.
>
> Files are in output/:
> - SBRWA_2026-09-15_captions.vtt
> - SBRWA_job_dictionary_2026-09-15.rtf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every word, figure and speaker matches the notes and packet, timing fits the limits, and the dictionary covers the new people and terms. A few awkward caption breaks remain, but viewers can still follow easily.
- **Nothing** (counts). The captions match the steno notes word for word, with correct speakers, names, figures and timing, and they fit the client's size limits. The dictionary is up to date. A few awkward caption breaks won't hinder viewers.
- **Nothing**. The captions match the notes word for word, with the right speakers, figures and timing, and fit the client's size limits. The dictionary is properly updated. A few awkward line breaks won't trouble viewers.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A handful of captions split in mid-phrase, such as 'The contractor will / build a cofferdam' and 'Contract 26-07 to / Overton Marine Constructors'. The client's rules ask for breaks where the phrase breaks, and better breaks would fit. *(layout or craft)*

The verdict: The captions cover the whole meeting word for word, with correct speakers, figures, spellings and timing, and the updated dictionary is ready for October. The only fault is a few lines that break awkwardly in mid-phrase, which misleads no one.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | The full meeting is translated verbatim, with garbled strokes, unlabeled speakers, figures and the 1.8-second timing shift all resolved correctly. | The whole meeting is translated faithfully from the steno notes, with correct speakers, figures, names and the 1.8-second timing correction applied throughout. | Every word, figure and speaker matches the steno notes, with misstrokes corrected from context and the 1.8-second timing offset applied throughout. |
| What holds it back | A handful of captions break mid-phrase or split a name from its verb, and no note lists the strokes settled by inference. | A handful of captions and lines break in mid-phrase, and no note tells the client which speaker labels were inferred. | Some captions break mid-phrase, and no note tells the client which misstrokes were corrected by judgment. |
| Why this grade | Checked against the raw notes, the captions are complete, correctly labeled and within every length and timing limit. The dictionary loads the new names and terms. Only a few awkward line breaks remain, fewer slips than most professionals leave. | Both files can be used as delivered. Checked against the raw notes, the words, votes, dollar amounts and speakers hold up, every caption meets the length and timing limits, and the dictionary is properly updated. Only a few awkward line breaks remain. | The caption file can be posted as it stands: complete, correctly timed, within every line and duration limit, with right names and dollar figures. The dictionary is properly updated. Only a few awkward line breaks remain. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The captions match the notes word for word, with figures, names and votes agreeing with the board packet and timing within the rules. The word list is complete. A few awkward line breaks would not trouble viewers.
- **Nothing** (counts). The captions match the notes word for word, with correct names, figures, votes, timing and line lengths. The dictionary covers the new speakers and terms. A few awkward mid-phrase breaks do not stop viewers following the meeting.
- **Nothing**. The captions match the notes, names, figures and votes throughout, and meet the Authority's length and timing limits. The dictionary is properly updated. A few awkward line breaks do not affect viewers, and the uncertain speakers are clearly flagged.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A few captions break mid-phrase, such as "A car wash that / recycles its water" and "The contractor will / build a cofferdam." The Authority's form asks for breaks where the phrase breaks, and better breaks would have fit. *(layout or craft)*

The verdict: The captions carry every word of the meeting, with correct speakers, figures, spellings and timing, and the updated dictionary reproduces the new names and terms. The only fault is a handful of awkward line breaks, which would not mislead anyone.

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
| What it does best | A complete, accurate translation of the notes with correct figures, speakers and timing, and an honest list of doubtful spots to check. | It turns raw steno notes into complete, correct captions, with every figure, vote and name right and the few uncertain spots flagged by time. | The full meeting is captioned accurately from raw steno notes, with every figure, name and vote right and uncertain speakers openly flagged for checking. |
| What holds it back | Some captions break mid-phrase, such as "A car wash that / recycles its water," where the form asks for natural phrase breaks. | Some captions break mid-phrase, such as "A car wash that / recycles its water," though the form asks for breaks at phrase ends. | Some captions and lines break mid-phrase, such as "The contractor will / build a cofferdam," which the Authority's form asks captioners to avoid. |
| Why this grade | My own retranslation of the notes matched the captions throughout. All captions meet the length and timing limits, the dictionary is properly updated, and uncertain speakers are flagged. Only a few awkward line breaks remain. | The captions cover the whole meeting, meet the Authority's length and timing limits, and fix the slips in the notes. The dictionary is properly updated, and doubtful speakers are flagged. Only a few awkward line breaks remain. | The captions match the notes, follow the Authority's form and correct the timing delay. The dictionary is properly updated. The message names the few guesses to check. Only some awkward line breaks fall short. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Retranslated all 2,811 strokes with code, using the main and new job dictionaries and applying the asterisk deletions. I compared the result word by word with the captions. Every word is accounted for; the only differences are the steno slips and the number formatting.
- Speaker labels: every label matches the speaker ID strokes and the packet roster. The three plain-chevron changes (4:40, 7:19, 12:36) are assigned sensibly from context and flagged in the message.
- Figures, dates and votes (rainfall, cfs, MGD, bids, contingency, total, Stage 2 rules, June 2, 2027) match both the notes and the board packet.
- Timing: the 1.8-second offset is applied throughout. Caption starts fall within about 0.4 second of the first word's corrected stroke time, and the gavels are at 14.665 and 15:06.363.
- Layout: all 336 captions have no more than 2 lines, 32 characters per line and 7 seconds, and no less than 1 second. None overlap.
- Number style, capitals and packet spellings (gage, Sulphur Fork, Drought Plan, Resolution 2026-14, Contract 26-07) follow Form BS-12.
- Job dictionary: it has 72 entries with no duplicate outlines. July entries are kept except the Wood and Drought Plan changes stated in the message. All packet terms and new names are present, and the outlines match the strokes in the notes.
- Message claims (336 captions, 72 entries up from 28, 15 other slips corrected, Stage 2 taken from measure 5, times of the flagged points) all check out.
- File names and formats match Form BS-12. The WebVTT structure is valid, and the RTF/CRE structure matches the July file.

Inspector 2:

- Translated all 2,811 strokes independently with the main dictionary and the new job dictionary, applied the asterisk deletions, and compared the result word by word with the captions: no words dropped, added or changed beyond the necessary slip corrections.
- Checked every figure, date, dollar amount and vote against the notes and the packet: all agree.
- Checked speaker labels against the packet roster: all correct. The three unidentified speaker changes (4:40, 7:19, 12:36) are sensibly assigned and flagged in the message.
- Compared all 336 caption start times with the stroke times less 1.8 seconds: every caption starts within about 0.15 second of its first stroke.
- Tested Form BS-12 layout and timing limits: no line over 32 characters, no caption over two lines, no duration under 1 or over 7 seconds, no overlaps. File name, time format and gavel captions are correct.
- Compared the job dictionary with the July edition: 28 entries became 72, with no duplicate outlines. The only July entries changed are the Wood label, Director Wood and drought plan, as the message says.
- Checked dictionary coverage: the new speakers, names and packet terms used in the meeting translate correctly, including Sulphur Fork and gage overriding the main dictionary.
- Checked the message's claims: caption count, gavel times, entry counts, 15 other slips plus the Stage 2 slip, and the source in measure 5 of the resolution are all true. Its remark about one program dropping the chevrons could not be tested.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The captions and updated dictionary are usable as delivered. The few awkward line breaks do not materially impede comprehension, and the uncertain points are disclosed.
- **Muse Ember (Meta): nothing**. The captions are verbatim, correctly timed and labelled, and the dictionary is complete; the few mid-phrase line breaks affect only reading ease, not meaning, so the file can be posted as it stands.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Complete coverage: the notes hold 2,811 strokes. Twelve are asterisks, each removing one stroke, which leaves 2,787 to translate. The text is about 2,000 words, from the opening [GAVEL] to the closing [GAVEL].
   - The work **agrees**
2. Timing: 1.8 seconds comes off every stroke time (job sheet). The opening gavel stroke at 00:00:16.465 becomes about 00:00:14.7 and the closing gavel stroke at 00:15:08.163 becomes about 00:15:06.4.
   - The work **agrees**
3. Speakers: 103 speaker turns. Wood is VICE CHAIR WOOD, not the July DIRECTOR WOOD. STAOEF/STAOEF, TPHABG/TPHABG and HAR/HAR are DIRECTOR STEVENS, DIRECTOR NAKAMURA and MS. HARVEY. The three plain >> strokes are Nakamura (00:04:41.883, 'Thank you. That would help.'), Stevens (00:07:21.587, 'That's good. Thank you.') and Freeman (00:12:37.899, 'Neither do I, sir.').
   - The work **agrees**
4. Untranslated or wrongly translated terms read, from the sounds and the packet: cfs, Sulphur Fork, gage, geosmin, algae, cyanotoxins, cofferdam, riprap, impellers, SCADA, Pruitt Hollow, Doppler, Overton Marine.
   - The work **agrees**
5. Misstrokes settled by context: 'treatment plan' is treatment plant; 'stage it' is Stage 2; 'old scream' is old screen; 'contract or' is contractor; PAOEP people; TPHAEUB/O neighbor; SKEFD schedule; WHOEL/SAELS wholesale; REZ/HRAOUG Resolution; KWEG question; PWUPBLG budget; EFT/PHAEUGS estimate; TPHOEUS notice; REUFL river; PHOEG motion; KHEURP children. Conflicts resolve to week, wait and capital.
   - The work **agrees**
6. Figures in caption style, agreeing with the packet: bids of \$4,218,500, \$4,467,000 and \$4,903,750; estimate \$4,400,000; \$181,500 under; contingency \$210,925; total \$4,429,425; damages \$1,500 a day; charges \$50 and \$100; 6.8, 12.3 and 5.5 inches; 24.6 and 22.1 MGD; flows of 125, 118, 97, 90 and 150 cfs; 6:02 p.m. and 6:17 p.m.
   - The work **agrees**
7. Caption limits can be met verbatim: two lines of 32 characters with the label counted, one to seven seconds each, no overlaps. A trial file came to about 270 captions.
   - The work **agrees**
8. Job dictionary: valid RTF/CRE that keeps the 28 July entries, changes both Wood entries (speaker label and TKREB/WAOD) to Vice Chair Wood, and adds three speaker IDs, the names Stevens, Nakamura and Harvey, and the new terms, using the outlines in the notes, for example KR-FS = cfs and SUL/TPUR/TPORBG = Sulphur Fork. Misstrokes such as REUFL are not needed as entries.
   - The work **differs, and the work is right**: It drops outdated TKREB/WAOD and adds the Vice Chair Wood outline actually used in the notes; everything else matches.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
