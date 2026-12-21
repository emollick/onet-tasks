# Determine what causes fog at a river dock

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 20210

> **O\*NET task:** Conduct meteorological research into the processes or determinants of atmospheric phenomena, weather, or climate.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Classify a year of fog events at a Cincinnati barge dock by physical cause, tie them to lost hours, and test a captain's rule of thumb. |
|:---|:---|
| Employer (invented) | Thorne Whitcomb Group (engineering and environmental consultancy), Cincinnati, OH |
| To hand over | Excel event workbook and 3 to 4 page Word research note with charts |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **8 minutes**, so 99.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 8 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Watson, Director of Marine Operations, Tri-Bend Marine Terminals  
> **To:** Ravi Vega (ravi.vega@thornewhitcomb.com)  
> **Date:** Tuesday, May 12, 2026, 11:52 AM  
> **Subject:** Bold Face Dock fog: need the findings by Fri May 22
>
> Ravi,
>
> Between meetings so this is quick. The twelve months are up and Tuan sent the final download from both stations. Attached with his notes, our stand-down log, and the scope Leilani wrote last spring so we're all using the same definitions.
>
> I need the two things in section 6 of the scope: the event workbook (Excel) and the research note (Word, 3 to 4 pages with charts). The note goes to our safety committee, which meets May 28. Frances Gibson chairs it and will read every line. The rest are boat and crane people, so °F and miles in the note please.
>
> What they want to know is what is actually making this fog. Earl West has run boats here for 30 years and says it's steam coming off a warm river. His rule is that we post a fog watch any night the river is 10°F or more warmer than the air at 10 pm. Frances thinks most of it is plain valley fog on clear still nights and the river has little to do with it. I've listened to this argument for two years. Settle it from the data if you can, and say so if you can't.
>
> So: what kinds of fog we get, when, and how many of our lost hours go to each. Then why one clear quiet night fogs in and the next one doesn't. Please test Earl's rule on those nights too and give me the count of hits and misses.
>
> Not looking for a forecast or a new rule out of this, just the cause. If the numbers say Earl is wrong, put it politely, he's on the committee.
>
> Going into a budget review, back on email tonight.
>
> Diana
>
> Attachments:
> - dock_station_30min.csv
> - bluff_station_30min.csv
> - Station_and_data_notes.docx
> - BoldFace_standdown_log_FY26.xlsx
> - TW-25-0417_Exhibit_A_Technical_Scope.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BoldFace\_standdown\_log\_FY26.xlsx](inputs/BoldFace_standdown_log_FY26.xlsx) · Excel workbook, 11 KB
- [Station\_and\_data\_notes.docx](inputs/Station_and_data_notes.docx) · Word document, 38 KB
- [TW-25-0417\_Exhibit\_A\_Technical\_Scope.pdf](inputs/TW-25-0417_Exhibit_A_Technical_Scope.pdf) · PDF, 6 KB
- [bluff\_station\_30min.csv](inputs/bluff_station_30min.csv) · CSV table, 766 KB
- [dock\_station\_30min.csv](inputs/dock_station_30min.csv) · CSV table, 1.1 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BoldFace\_fog\_event\_workbook.xlsx](output/BoldFace_fog_event_workbook.xlsx) · Excel workbook, 98 KB
- [BoldFace\_fog\_research\_note.docx](output/BoldFace_fog_research_note.docx) · Word document, 333 KB

BoldFace\_fog\_research\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BoldFace_fog_research_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BoldFace_fog_research_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Diana,
>
> I've finished the research note (Word, 4 pages, °F and miles) and the event workbook (Excel). The data settle the main question: a little over half of your lost hours are valley fog, and under 5% are steam.
>
> | Kind of fog | Fogs | Fog hours | Logged stand-down hours | Season |
> |---|---|---|---|---|
> | Valley (radiation) | 22 | 126.0 | 117.7 (52%) | Jun 22 – Nov 3 |
> | Low cloud coming down | 6 | 38.5 | 39.7 (18%) | Feb 24 – Apr 26 |
> | Rain | 8 | 28.5 | 26.8 (12%) | May, Oct – Feb |
> | Warm air over cold river | 5 | 24.5 | 26.6 (12%) | Mar 26 – Apr 20 |
> | Steam | 6 | 22.0 | 10.2 (5%) | Oct 12 – Dec 14 |
> | Not typed | – | – | 5.0 (2%) | – |
>
> - **Frances** is right that valley fog is the biggest kind, though it is just under half of the fogs by count. The river does directly cause 11 of the 47: six as steam, and five where a cold river chilled warm air.
> - **Earl** is right that steam fog happens here. On valley-fog mornings the river is also 19 to 31°F warmer than the air, so it can be expected to smoke then too. The note says this without naming either of them.
> - **Why one clear, quiet night fogs and the next doesn't:** mainly how damp the air already was that afternoon. The river-air temperature difference did not separate the two.
> - **Earl's rule on the 109 clear, quiet nights:** 7 hits, 12 misses, 29 false alarms and 61 correct. That is no better than chance. Over all nights it did catch all six steam fogs.
>
> **What the data can't settle**
> - They don't show whether river vapor thickens a valley fog once it has formed.
> - Ten nights looked ready for fog and had none, and I can't explain them.
> - This is one year of data, with only six steam fogs.
>
> **Assumptions:** I read "10 pm" and your log as local clock time. The stations stay on standard time all year, so I converted them. Stand-down hours are as logged. The 5.0 hours not typed are two fogs too brief to count under the scope and one on January 20, when the visibility sensor was iced.
>
> **Questions for you**
> 1. Why do six fogs (25.5 hours) have no stand-down in the log? Three of them are steam. If all six had been logged in full, steam's share would rise to about 9%. They are listed on the workbook's Stand-downs sheet.
> 2. Whose name should go on the note? I left the author off.
>
> Files are in output/:
> - BoldFace_fog_research_note.docx
> - BoldFace_fog_event_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 2 |
| Without it | 6 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The findings, hours and rule test are sound and answer the question. But one sentence denies a fog that the terminal's own log records, and a committee member reading every line could use it to doubt the rest.
  - Correct the dates of the example nights in the note: it says July 31 had no fog, but the dock was fogged in that morning. Say nights are dated by their evening. (5 minutes)
- **6 minutes** (counts). The findings and counts hold up and answer the question. But the note says July 31 had no fog, while the terminal's own log shows over seven lost hours that morning, and the committee chair reads every line.
  - Reword the two night-by-night examples in the note (July 30/31, August 29/September 1) so readers know each date is the evening and the fog came next morning. (6 minutes)
- **6 minutes**. The fog counts, hours and rule test match the station records, and the argument gets a clear, polite answer. But the note says July 31 had no fog, while the terminal's own log shows a seven-hour stoppage that morning.
  - Reword the July 30/31 and August 29/September 1 examples in the note to say "night of July 30 to 31" and so on, because the dock was fogged in on July 31. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The note says "July 30 fogged and July 31 did not," but the dock was fogged in on the morning of July 31. It dates nights by the evening they began and never says so. The September 1 example, really fog on September 2, has the same problem. *(wording)*

Slips that would do no harm:

1. In the workbook's 10 pm rule test, one row says counting single-reading fogs adds 2 nights. It adds 3, as the row's own counts show (22 fog nights against 19). The counts are right; only the label is wrong. *(fact or figure)*

The verdict: The work settles the argument soundly: its fog counts, lost hours and test of the 10°F rule all match the station data and log. Its one notable flaw is undated-by-evening nights, which makes the July 31 example contradict the terminal's own log.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It settles the argument from the data, showing by dew-point behavior that valley fog, not steam, causes most lost hours, and says what stays unproven. | It settles the argument from the data, showing valley fog took 52% of lost hours and steam under 5%, with clear physical evidence. | It settles the valley-versus-steam argument with measured evidence, showing falling dew points before valley fog and rising ones before steam fog. |
| What holds it back | The note dates nights by the evening without saying so, so "July 31 did not" fog contradicts the dock's own log for that morning. | Nights are dated by the evening they began without saying so, so "July 31 did not fog" contradicts the terminal's own log. | Nights are dated by the evening without saying so, so the note says July 31 had no fog when the log shows that morning fogged in. |
| Why this grade | It answers every question with sound counts, a fair test of Earl's rule, tactful wording and honest limits. The unexplained night dates would confuse a careful reader, but one added sentence fixes them and no finding changes. | My recount from the raw data matched its fog count, hours and rule-test hits and misses. It answers every question plainly, treats Earl fairly and admits limits. The unexplained night dating needs one added sentence. | It answers every question with traceable numbers, tests Earl's rule fairly and politely, and admits what stays unsettled. The unexplained night dates could confuse a careful reader, but one added sentence fixes that and no finding changes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every question asked, with sound fog counts, lost hours and a fair test of Earl's rule. The loosely worded July dates and two workbook labels are small slips that change no finding or decision.
- **Nothing** (the middle answer). Recounting the station data gave the same fog totals and the same hits and misses. The note answers both sides of the argument politely. One loosely dated example and two workbook labels are slightly off, but change no finding.
- **Nothing**. I recounted the fogs, hours, clear quiet nights and rule hits and misses from the station files, and all matched. It answers the dispute fairly and politely. The loose July date wording and two workbook labels change no finding.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Reword to say the night of July 30–31 fogged and the night of July 31–August 1 did not, and date the note's August 29/September 1 example the same way.
- **8 minutes** (counts). Reword the note to say the night of July 30–31 fogged and the next did not, state that nights are dated by their evening, and reword the August 29/September 1 example likewise.
- **10 minutes**. Reword the sentence to say the night of July 30–31 fogged and July 31–August 1 did not, and date the August 29 and September 1 example nights the same way.

### Confirmed mistakes

Mistakes that matter:

1. The note says "July 30 fogged and July 31 did not." The dock's own log shows a seven-hour fog on the morning of July 31. It means the night of July 30-31 fogged and the next night did not, but never says so. *(wording)*

Slips that would do no harm:

1. In the workbook's 10 pm rule test, one alternative count is labeled as adding 2 nights with very brief fog. It actually adds 3. The hit and miss counts in that row are correct. *(fact or figure)*
2. The workbook's Read me says the Summary sheet breaks down stand-down hours by type, month and time of day. They are given by type only, and the time-of-day table covers only the number of fogs. *(wording)*

The verdict: The work answers the question soundly: valley fog causes about half the lost hours, steam under 5%, and the 10°F rule does no better than chance on clear, quiet nights. One example wrongly reads as if July 31 had no fog; two workbook labels are slightly off.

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
| What it does best | It settles the argument with evidence, showing that falling versus rising dew point separates valley fog from steam, and gives lost hours for each kind. | It settles the valley-versus-steam argument with clear dew-point evidence, hours lost to each fog, and a fair, polite test of Earl's rule. | It settles the argument from the data, showing by dew point why valley fog differs from steam, and tests Earl's rule fairly and politely. |
| What holds it back | The July 30 and 31 example reads as contradicting the dock's own log, which a careful committee chair could catch. | The note says July 31 had no fog, but the dock's log shows seven hours that morning, which a careful committee reader could catch. | The note says July 31 had no fog, yet the dock's log shows seven hours that morning, which a careful committee chair may catch. |
| Why this grade | It answers every question with sound counts, explains the cause plainly, treats Earl's rule fairly and admits what the data cannot show. One confusingly dated example needs a quick fix but changes no finding. | It answers every question with sound counts, plain language, honest limits and a traceable workbook. One badly worded example date needs fixing before the meeting, but it changes no finding. Most professionals would deliver less. | It answers every question with traceable counts, handles clock time and sensor gaps correctly, and is honest about limits. One badly worded date example needs a quick fix but changes no finding. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the fog events from dock\_station\_30min.csv with the scope rules: 47 events, 7 single records and 239.5 h. All start and end times and the supporting measurements match the catalog.
- Checked the type limits against the measurements for all 47 events: RAD 22, CBL 6, PCP 8, ADV 5 and STM 6 hold.
- Checked the EST to local clock conversion across both clock changes: correct.
- Added up the log's 44 FOG entries: 225.95 h. The split by type (117.7 / 39.7 / 26.8 / 26.6 / 10.2 / 5.0) is right, and so are the six fogs with no log entry (25.5 h).
- Rebuilt the night screen: 364 nights, 358 complete, 109 clear and quiet, 19 with fog. The same nights are listed in the workbook.
- Re-ran the 10°F rule: 7 hits, 12 misses, 29 false alarms and 61 correct on clear, quiet nights; 14 / 25 / 61 / 258 on all nights. Both match.
- Recalculated medians, separation scores, Mann-Whitney and Fisher p-values, and the other afternoon windows: they agree to within rounding.
- Re-ran the 10 pm EST reading (10 / 9 / 33 / 57): matches. The single-record reading has the right counts but the wrong number of nights in its label.
- Checked the note's dated examples against the station record: the Aug 29 and Sep 1 pair is right, but the July 30 and July 31 pair is misdated for a reader.
- Looked at every page image of the note and the first 14 workbook pages: charts are readable and agree with the data, with no formula errors.

Inspector 2:

- Rebuilt the event list from dock\_station\_30min.csv using the scope rules: 47 events, 239.5 h and 7 single-record fogs. Starts, ends, lowest visibility and onset measurements match the catalog.
- Re-derived the fog types from rain, cloud base, air and dew point change, and river comparison: 22 RAD, 6 CBL, 8 PCP, 5 ADV and 6 STM are supported.
- Checked all 44 FOG log entries, including the EST to local clock conversion: 225.95 h in total, and the split by type (117.69 / 39.67 / 26.75 / 26.59 / 10.25 / 5.0) is right.
- Rebuilt the clear, quiet nights: 109 nights, 19 with fog, and the same dates as the workbook.
- Re-ran the 10°F rule at 10 pm local: 7 hits, 12 misses, 29 false alarms, 61 correct. Over all 358 nights: 14 / 25 / 61 / 258. Both match.
- Checked the alternative thresholds and the 10 pm EST reading: all match.
- Checked the note's medians, the 80 and 49 of 90 counts, the 10 unexplained nights, the 8 breezier nights and the false alarm months: all match.
- Checked the sunset and sunrise claim against calculated times: within half an hour on every night.
- Checked the paired-night examples in the note: the August 29 and September 1 figures are right, but the July 30 and 31 wording conflicts with the catalog and the log.
- Checked the single-record-fog sensitivity row: the counts are right, but the stated number of nights is wrong.
- Looked at all four note pages and the three charts: readable and consistent with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Event count: 47 fog events, 239.5 event-hours, from dock vis\_m &lt; 800 m with breaks shorter than 4 records merged and at least 2 fog records. Seven isolated single low records are excluded.
   - The work **agrees**
2. Types: RAD 22 (126.0 h, median 5.75 h), PCP 8 (28.5 h), STM 6 (22.0 h), CBL 6 (38.5 h), ADV 5 (24.5 h), UNK 0. Stable over reasonable limits for cloud, wind, inversion and river-air difference; a strict 3 m/s wind floor for ADV moves one event.
   - The work **agrees**
3. Season and time: RAD only June to early November (Jun 1, Jul 5, Aug 6, Sep 7, Oct 2, Nov 1), onset 03:00 to 06:00 EST. STM Oct to Dec, two a month. ADV late Mar to Apr. CBL Feb to Apr. PCP scattered May, Oct to Feb.
   - The work **agrees**
4. RAD versus STM: river-minus-air at onset overlaps (RAD 10.6 to 17.3 C, STM 12.0 to 14.1 C), so it cannot separate them. In the 6 h before onset RAD air cools 3.5 to 9.3 C with dew point falling and the dock 1.0 to 3.4 C colder than the bluff. STM air changes under 1 C, dew point rises 2.3 to 3.7 C, dock dew point is 3.9 to 5.8 C above the bluff, and there is no inversion.
   - The work **agrees**
5. Logged fog stand-downs: 44 entries, 225.95 h. By type after converting local clock time to EST: RAD 20 entries 117.7 h (52%), CBL 6 and 39.7 h (18%), PCP 7 and 26.75 h (12%), ADV 5 and 26.6 h (12%), STM 3 and 10.25 h (5%). Three entries, 5.0 h, match no event (10 Jul, 20 Jan sensor outage, 25 Mar). Small rounding differences are fine.
   - The work **agrees**
6. Clear, quiet nights: about 109 qualify (mean cloud 2 oktas or less, mean dock wind 2.0 m/s or less, up to onset; missing-data nights dropped) and 19 fogged, all radiation fog. Treatment of sunset and edge nights may move the total by a few.
   - The work **agrees**
7. What separates them: moisture relative to cooling. Median sunset dew-point depression 6.1 C on fog nights, 9.25 C on others. Overnight minimum fell a median 5.2 C below the afternoon minimum dew point on fog nights, and stayed 0.75 C above it on others. All 19 fog nights had a margin of at least 3 C; only 9 of 90 others did. Wind barely differs (0.97 and 1.06 m/s) because the nights were already chosen as quiet.
   - The work **agrees**
8. Earl's rule (river at least 10 F, 5.56 C, warmer than air at 10 pm local) on clear, quiet nights: 36 watches, 7 fogged and 29 did not; 73 nights without a watch, 12 fogged and 61 did not. Fog rate 19% with a watch and 16% without, so no useful skill. In Aug to Oct it runs backward: 5 of 16 watch nights fogged against 8 of 12 others. River minus overnight minimum looks related over the whole year, but that is season; it vanishes within Aug to Oct.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
