# Issue the 18Z airport forecast set

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 20209

> **O\*NET task:** Interpret data, reports, maps, photographs, or charts to predict long- or short-range weather conditions, using computer models and knowledge of climate theory, physics, and mathematics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast the next 24 hours at five Tennessee airports for an air cargo company as a cold front arrives, and write the forecast discussion. |
|:---|:---|
| Employer (invented) | Harpeth Air Freight, Nashville, TN |
| To hand over | Plain-text set of five TAFs and a one-page Word forecast discussion |
| Time a person needs from scratch | **2.3 hours** (three estimates: 2.2, 2.3, 2.5) |
| Left for a person after the AI | **8 minutes**, so 94.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 8 minutes, 8 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Luz Wheeler <lwheeler@harpethairfreight.com>  
> **To:** Omar Hart <ohart@harpethairfreight.com>  
> **Cc:** Gabriel Nelson <gnelson@harpethairfreight.com>  
> **Date:** Wed, 14 Oct 2026 11:08 AM CDT  
> **Subject:** 18Z TAF set is yours today
>
> Omar,
>
> I'm stuck in budget meetings until about 2, so please take the 18Z set. All five stations (CKV, BNA, MQY, THA, CSV), valid 1418/1518, out by 1740Z. I won't be able to look at it first. It goes straight to dispatch.
>
> Then the forecast discussion by 1810Z, one page. That goes to Gabriel's dispatchers and to Tyler when he comes back on tonight.
>
> The front is the whole story. Tyler's 12Z set is attached with his turnover note. He used the 06Z HRRR for the timing and says himself it needs redoing. Please time it off the obs, then decide how much of the guidance you believe.
>
> Gabriel is already asking about Crossville. He has a Caravan due in there at 0430Z tonight and the same airplane going out at 1100Z. Tell him in the discussion what he'll be looking at for both.
>
> Everything was pulled just after 16Z:
>
> - obs and PIREPs
> - 15Z LAMP and 12Z MAV
> - 12Z HRRR hourly points (I had them add POF and CGI so you can see how it's doing upstream)
> - 12Z OHX sounding
> - chart pack
> - Chapter 6 of the manual, for format and the station notes
>
> What I need from you:
>
> 1. The TAF set as a .txt, named the way Chapter 6 says
> 2. The discussion as a Word doc
>
> Got to run, they're starting again.
>
> Luz
>
> Luz Wheeler  
> Manager, Meteorology  
> Harpeth Air Freight, Nashville

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HAF\_EWINS\_Manual\_Ch6\_TAF.pdf](inputs/HAF_EWINS_Manual_Ch6_TAF.pdf) · PDF, 8 KB
- [HAF\_TAF\_14OCT26\_12Z.txt](inputs/HAF_TAF_14OCT26_12Z.txt) · text, 2 KB
- [chart\_pack\_14OCT26.pdf](inputs/chart_pack_14OCT26.pdf) · PDF, 222 KB
- [guidance\_lamp15z\_mav12z.txt](inputs/guidance_lamp15z_mav12z.txt) · text, 13 KB
- [hrrr\_12z\_point\_hourly.csv](inputs/hrrr_12z_point_hourly.csv) · CSV table, 26 KB
- [obs\_metar\_pirep\_141600Z.txt](inputs/obs_metar_pirep_141600Z.txt) · text, 18 KB
- [raob\_72327\_OHX\_141200Z.txt](inputs/raob_72327_OHX_141200Z.txt) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HAF\_DISC\_14OCT26\_18Z.docx](output/HAF_DISC_14OCT26_18Z.docx) · Word document, 39 KB
- [HAF\_TAF\_14OCT26\_18Z.txt](output/HAF_TAF_14OCT26_18Z.txt) · text, 2 KB

HAF\_DISC\_14OCT26\_18Z.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HAF_DISC_14OCT26_18Z.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Luz,
>
> The 18Z TAF set and the one-page discussion are ready to go to dispatch.
>
> **The front is 2½ to 3 hours earlier than in Tyler's set.** Ten wind shifts from Joplin to Cape Girardeau fit a steady 20 kt within about 5 minutes, so I carried that forward. The 12Z HRRR is running about 1¾ hours slow. I kept its sequence of rain, stratus and clearing behind the front, because that part matches the obs, and moved it earlier.
>
> | Station | Front | Local (CDT) | Tyler's 12Z set |
> |---|---|---|---|
> | CKV | 2100Z | 4:00 PM | 0000Z |
> | BNA | 2330Z | 6:30 PM | 0200Z |
> | MQY | 0000Z | 7:00 PM | 0230Z |
> | THA | 0130Z | 8:30 PM | 0400Z |
> | CSV | 0300Z | 10:00 PM | 0530Z |
>
> **Crossville, for Gabriel**
> - **0430Z arrival:** The field should be in fog from about 0330Z, at 1/2 mile with VV001. It needs an alternate, and I would not plan on it getting in. An ETA before 0200Z beats the fog but has strong low-level shear.
> - **1100Z departure:** Still 1/4 mile with VV001. I expect about 500 ft and 3 miles by 1400Z, and 2,000 ft by 1700Z. If the airplane does get in tonight, it is probably stuck there until at least 1400Z.
>
> **Other changes from the 12Z set**
> - Thunder is now in at BNA and MQY as well as CKV, because LAMP has all three over 30 percent. It stays out at THA (19) and CSV (9).
> - THA goes down to 500 ft and 2 miles behind the front.
> - CKV has fog of 2 to 3 miles around sunrise.
>
> **Check before it goes out**
> - **Issue time:** I stamped the set 141735Z. If it goes out at a different minute, change it in the header and on all five TAFs.
> - **BNA thunder:** TEMPO groups only take whole hours and can't cross an FM. I used VCTS from 2330Z with a TEMPO for 00–01Z, but the storms are most likely right at 2330Z.
> - **Front timing:** My data stops just after 16Z. Paducah's wind should shift about 1740Z, which is the first check on the timing.
>
> Omar
>
> Files are in output/:
> - HAF_TAF_14OCT26_18Z.txt
> - HAF_DISC_14OCT26_18Z.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 0 |
| Without it | 5 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Front times match the observations, and the Crossville answer is clear and sound. The late Nashville storm wording and the 4-mile table entries are small slips; the alternate-airport windows dispatchers act on are still right.
- **Nothing** (the middle answer). The front is re-timed from actual observations, Crossville gets a clear answer, and the format is right. The Nashville storm timing and the 3-versus-4-mile mismatch are small and change no flight or alternate decision.
- **Nothing**. Front times match the observations, and Crossville's fog and backup-airport advice are sound. The Nashville storm gap and the table's 4-versus-3-mile slip are small; the backup-airport windows already cover both, so no flight decision changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Rewrite the Nashville lines so the thunderstorm with 2-mile visibility starts when the front arrives at 2330Z, replacing "thunder nearby", and check the discussion still matches.
- **5 minutes** (counts). In the Nashville forecast, start the thunderstorm with 2-mile visibility at the front's 2330Z arrival, replacing the "thunder nearby" wording and later storm window, then check the discussion still agrees.
- **5 minutes**. In the Nashville forecast, start the thunderstorm with 2-mile visibility at the front's 2330Z arrival, replace the "thunder nearby" wording, and check the discussion still matches.

**Confirmed mistakes**

Mistakes that matter:

1. The Nashville (BNA) forecast puts the front at 2330Z but the thunderstorm with 2-mile visibility only at 0000–0100Z. Until then it shows just thunder nearby. Storms should be forecast from the front's arrival, as at Clarksville and Smyrna. *(reasoning or advice)*

Slips that would do no harm:

1. The discussion's table gives 4 miles as the lowest lasting visibility at Clarksville, Nashville and Smyrna. The forecasts themselves show 3 miles in showers for the first 60 to 90 minutes after the front. The alternate windows still cover this. *(fact or figure)*

The verdict: A strong, usable forecast: front times match the observed wind shifts, and the Crossville advice is clear and well supported. The main fault is Nashville's thunderstorm, which is timed to start half an hour after the front instead of with it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It re-times the front from observed wind shifts and tells dispatch plainly that Crossville will be in dense fog for both Caravan flights. | It re-times the front from observed wind shifts and tells dispatch plainly that Crossville will be fogged in for both Caravan flights. | It re-times the front from observed wind shifts and tells dispatch plainly that Crossville will be fogged in for both Caravan flights. |
| What holds it back | Nashville's thunderstorm with 2-mile visibility starts half an hour after the front arrives, with only nearby thunder shown until then. | The Nashville forecast delays the thunderstorm with 2-mile visibility until half an hour after the front arrives, showing only nearby thunder before that. | The Nashville forecast delays the thunderstorm group half an hour after the front arrives, showing only nearby thunder at first. |
| Why this grade | The front timing, Crossville fog call and alternate windows are sound, follow the manual and can be used at once. The Nashville storm slip is half an hour, inside a period already flagged as needing an alternate. | Front timing, Crossville fog, Clarksville morning fog, thunder and wind shear are all handled soundly, on one usable page. The Nashville storm timing slip is half an hour, and the alternate window already covers it. | The front timing, the Crossville fog call and the alternate windows are right and easy to act on. The late Nashville storm group is a real slip, but the alternate window still protects those flights. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Front timing matches the observations, and Crossville gets a clear, correct answer. Nashville's first half hour says storms nearby rather than overhead, but storm cloud, low visibility and the need for an alternate are already shown, so dispatchers would act the same.
- **Nothing** (the middle answer). Front timing matches the observations and Crossville gets clear answers. Nashville's first half hour says storms nearby, not overhead, but it already shows storm cloud, rain, low visibility and an alternate requirement, so dispatchers would plan the same way.
- **Nothing**. Front timing, fog and the Crossville answers are sound and clear. Nashville's first half hour shows storms only nearby, but the discussion mentions storms near the front and already requires an alternate then, so planning barely changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. Rewrite Nashville's 2330Z line to forecast thunderstorms at the field from then, adjust the 00–01Z line to match, and state the storm times in the discussion.
- **8 minutes** (counts). Rewrite Nashville's 2330Z line to forecast thunderstorms over the field from then, adjust the follow-on lines to match, and state the storm times in the discussion.
- **8 minutes**. Rewrite the Nashville forecast lines so thunderstorms with lower visibility start at 2330Z, easing to rain afterwards, and state the storm times in the discussion and covering message.

### Confirmed mistakes

Mistakes that matter:

1. The Nashville forecast puts thunderstorms over the field only from 00Z to 01Z. For 2330Z to 00Z, when the front arrives and storms are likeliest, it shows only thunder nearby. Thunderstorms should be forecast from 2330Z, and the discussion never tells dispatchers about the gap. *(reasoning or advice)*

The verdict: A strong, usable forecast: the front is correctly re-timed from observations, and the Crossville fog advice and alternate windows are clear and sound. One flaw: Nashville's thunderstorms are coded half an hour late, missing the likeliest time.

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
| What it does best | It times the front from observed wind shifts, corrects the slow model, and gives dispatch a blunt, correct answer on Crossville fog for both flights. | It times the front from observed wind shifts, corrects the slow models, and gives Crossville a clear, usable answer for both flights. | It times the front from ten observed wind shifts and correctly tells dispatch that Crossville will be fogged in for both Caravan flights. |
| What holds it back | Nashville shows only nearby thunder from 2330Z to 00Z, when storms are likeliest, and the discussion does not tell dispatchers. | Nashville shows only nearby thunder from 2330Z to 00Z, when storms are likeliest, and the discussion never tells dispatchers. | Nashville shows only nearby thunder from 2330Z to 00Z, when storms are likeliest, and the discussion does not tell dispatchers about that gap. |
| Why this grade | Front timing, Crossville fog, alternate windows and manual rules are handled carefully and fit one usable page. The half-hour Nashville storm gap is real, but that period still shows nearby thunder, low cloud and an alternate requirement. | The front timing, Crossville fog and alternate windows are right and easy to act on. The Nashville thunder gap is a real slip, but it lasts half an hour and nearby storms are still shown. | Front timing, low cloud, fog and alternate windows are well supported and easy to act on. The half-hour Nashville thunder gap is a real slip, but dispatchers already see an alternate needed and storms near the front. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refit the front from the 10 observed wind shifts: speed 19.8 kt, worst miss 3.9 min. This gives CKV 2108Z, BNA 2327Z, MQY 2357Z, THA 0129Z and CSV 0303Z, matching the TAF times.
- Same fit for the check stations: PAH 1739Z, EVV 1844Z, MKL 1934Z. These match the discussion (1740, 1845, 1935Z).
- HRRR against obs at POF and CGI: about 1.6 to 1.8 h slow, as stated. The LAMP lag of up to 1.5 h is also right.
- Rain onset and end upstream: starts 12 min before the wind shift and ends about 3.4 h after it. This supports the synopsis.
- Upstream stratus bases converted to MSL: about 1,550 to 1,650 ft. This supports about 1,000 ft at BNA, 500 ft at THA and cloud on the ground at CSV.
- LAMP LP1 peaks are CKV 41, BNA 36, MQY 34, THA 19 and CSV 9. Thunder is included or left out correctly under section 6.4.
- Surface to 2,000 ft vector shear from the HRRR: over 30 kt before the front only at THA and CSV from about 2230-2300Z. CKV, BNA and MQY peak at about 27 kt. The WS groups are right.
- TAF format against Chapter 6 (file name, header, station order, valid period, FM and TEMPO rules, CB, VV, equals signs, no tabs): all pass.
- Discussion table and alternate windows against the TAF groups, plus or minus 1 h: all five stations agree, and Z to CDT conversions are right.
- Crossville 0430Z and 1100Z statements against the TAF, HRRR, LAMP and station note: consistent. CKV is the only station of the five good for all of 0330-0530Z.
- Changes from the 12Z set: CKV 3 h earlier, the others 2.5 h earlier, as stated in the message.
- Discussion is a Word file, renders to one page with nothing cut off or overlapping, and carries every item section 6.7 requires.

Inspector 2:

- Least-squares fit of all ten observed wind shifts: 19.8 kt toward 120 degrees, residuals within 4 minutes. This gives CKV 2108Z, BNA 2327Z, MQY 2357Z, THA 0128Z and CSV 0303Z. All five submitted front times are right.
- Check stations from the same fit: PAH 1738Z, EVV 1844Z, MKL 1933Z. These match the discussion.
- HRRR and LAMP timing: the HRRR wind was still southerly at POF at 16Z and CGI at 17Z, against observed shifts at 1451Z and 1542Z. The 'about 1¾ hours slow' and 'LAMP up to 1½ hours slow' claims hold.
- Stratus base from upstream obs and PIREP: about 1,600 ft MSL. This gives about 1,000 ft at BNA, MQY and CKV, 500 ft at THA, and on the ground at CSV. TAFs agree.
- Low-level shear, as vector difference from the HRRR: only THA and CSV reach 30 kt before the front; CKV, BNA and MQY peak at 22 to 27 kt. Coding and wording are right.
- LAMP LP1 peaks: CKV 41, BNA 36, MQY 34, THA 19, CSV 9. The right stations carry thunder. Timing checked against the front: BNA is misplaced.
- Alternate windows and UTC to CDT conversions checked against the TAF groups: all consistent.
- Crossville 0430Z and 1100Z answers checked against the TAF, station notes, obs and HRRR: supported.
- TAF format against Chapter 6: file name, station order, valid period, FM and TEMPO limits, equals signs and no tabs all pass.
- Discussion renders to one page, with the required synopsis, timing table, reasoning and confidence sections. No layout faults.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Front position and speed: wind shifts in the METARs (JLN 0535Z, SGF 0739Z, VIH 0941Z, UNO 1126Z, STL 1147Z, FAM 1303Z, POF 1451Z, MDH 1534Z, JBR 1536Z, CGI 1542Z) fit a front moving at about 20 kt toward about 120 degrees; radar 1350Z to 1550Z agrees.
   - The work **agrees**
2. Frontal passage by extrapolation: CKV about 2110Z, BNA about 2330Z, MQY about 0000Z, THA about 0130Z, CSV about 0300Z (within about 45 minutes). This is 2 to 3 hours earlier than the 12Z company set (CKV 0000Z, BNA 0200Z, MQY 0230Z, THA 0400Z, CSV 0530Z).
   - The work **agrees**
3. The 12Z HRRR is about 1.5 hours slow: it turns the wind at POF between 16Z and 17Z (observed 1451Z) and at CGI between 17Z and 18Z (observed 1542Z). LAMP is about 45 minutes slow. Guidance values should be moved earlier by that much.
   - The work **agrees**
4. Thunder (manual 6.4, peak LAMP LP1 of 30 or more): CKV 41, BNA 36, MQY 34, so TSRA with CB in those three near the front (roughly 21-22Z, 23-01Z, 23-01Z). THA 19 and CSV 9, so no thunder in the TAF; chance stated in the discussion.
   - The work **differs, and the work is wrong**: Right stations, but Nashville's thunderstorm group starts 00Z, missing the first half hour after the 2330Z front.
5. Low level wind shear (manual 6.5, vector difference of 30 kt or more for 2 hours): THA about 23Z to 0130Z near WS020/20044KT and CSV about 23Z to 0300Z near WS020/20046KT. CKV, BNA and MQY stay at 20 to 27 kt, so none.
   - The work **agrees**
6. Post-frontal stratus has a base near 1,500 to 1,650 ft MSL upstream (STL OVC010, POF OVC013, FAM OVC006-007, UNO OVC004, SGF OVC002-004). That gives about 900-1,100 ft AGL at CKV, BNA and MQY, about 500 ft at THA, and cloud on the ground at CSV: 1/4-1/2SM FG, OVC001-002 or VV001 from about 04Z.
   - The work **agrees**
7. Upstream the deck rises above 2,000 ft about 5 hours after the front and clears at 6.5 to 7 hours (JLN, SGF). Return to 2,000 ft: CKV about 02Z, BNA 0430Z, MQY 05Z, THA 07Z. CSV is held by upslope flow, lifts above 500 ft about 13Z and breaks about 15-17Z. CKV then has BR of 2-4SM about 09-10Z to 13-14Z with near-calm wind after clearing by about 04Z.
   - The work **agrees**
8. Crossville flights: the 0430Z arrival comes about 1.5 hours after the front and meets 1/2SM or less with ceiling at or below 200 ft, so it needs an alternate and probably an earlier arrival; the 1100Z departure is still in it, with ceiling at or below about 200 ft and about 1/2SM in FG. CSV is not back to 2,000 ft until about 15-17Z.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
