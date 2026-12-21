# Build a river fog probability model

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 20208

> **O\*NET task:** Develop or use mathematical or computer models for weather forecasting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel tool that gives a Memphis harbor operator the nightly chance of dense river fog and says whether to stand boats down. |
|:---|:---|
| Employer (invented) | Fourth Bluff River Weather, LLC, Memphis, TN |
| To hand over | Excel workbook with forecast tool, season verification and model page |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **20 minutes**, so 97.4% of a person's time is saved (three judges: nothing, 20 minutes, 2 hours 5 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Garrett <maxine@fourthbluffwx.com>  
> **To:** Alice Mendoza <alice@fourthbluffwx.com>  
> **Date:** Monday, April 13, 2026, 1:22 PM  
> **Subject:** FW: river fog number
>
> Alice, this one's yours. His log is in the folder with our 12Z MAV archive, the readme and today's bulletin. Reply to Bobby direct. Maxine
>
> ---
>
> **From:** Bobby Russell, Port Captain, Ensley Bend Harbor Service  
> **To:** Maxine Garrett <maxine@fourthbluffwx.com>  
> **Date:** Monday, April 13, 2026, 12:54 PM  
> **Subject:** river fog number
>
> Maxine,
>
> Between meetings so this is quick. We've been going off the airport forecast for fog and it's no good down here. Airport says 7 miles and I've got boats tied off at the Mile 725 landing till 9 in the morning.
>
> What I need is a percent. Every afternoon, what's the chance we drop under 1/2 mile at the landing between 8 PM and 8 AM. I make the call at 4.
>
> Log attached, four seasons. We take the river temp at noon so you can have that every day too.
>
> Put it in an Excel file. Front page: type in the afternoon's numbers, get the percent and STAND DOWN or RUN. Jack Arnold on my dispatch desk has to be able to work it when your office is closed, so keep it plain. You tell me what percent to stand down at. Standing down costs me about \$2,400 whether fog shows or not. Boats out and fog catches us is about \$9,600.
>
> Second page, this season night by night: what it would have said, what we did, what happened, and the dollars for both, next to just going by the airport. Last outfit graded their formula on the same nights they built it from and my captains saw right through it. Don't do that to me.
>
> Put the formula and how good it is on a page in back for whoever has to redo it next year.
>
> Have tonight (Monday) already typed in on the front so I can show the captains what it said against what happened. Meeting's Wednesday at 9, so I need it by end of day Tuesday.
>
> Bobby

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Mile725\_night\_log.xlsx](inputs/Mile725_night_log.xlsx) · Excel workbook, 40 KB
- [archive\_readme.txt](inputs/archive_readme.txt) · text, 2 KB
- [kmem\_mav\_12z\_archive.csv](inputs/kmem_mav_12z_archive.csv) · CSV table, 329 KB
- [kmem\_mav\_2026041312.txt](inputs/kmem_mav_2026041312.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Mile725\_Fog\_Call.xlsx](output/Mile725_Fog_Call.xlsx) · Excel workbook, 190 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **To:** Bobby Russell  
> **Subject:** RE: river fog number
>
> Bobby,
>
> **Tonight (Monday) is 27%: STAND DOWN, but it's close.** Your line is 25%: standing down costs \$2,400, a quarter of the \$9,600 when fog catches you.
>
> Your Excel file, Mile725_Fog_Call.xlsx, is ready, with tonight typed in on the front. I built the formula only on your three earlier seasons, then graded it on this one. Through last night, that's 187 nights we could score, 30 with fog:
>
> | | Formula | What you did | Going by the airport |
> |---|---|---|---|
> | Nights stood down | 57 | 21 | 4 |
> | Fog nights, boats in | 26 | 8 | 1 |
> | Fog nights, boats out | 4 | 22 | 29 |
> | Stood down, no fog | 31 | 13 | 3 |
> | **Cost** | **\$175,200** | **\$261,600** | **\$288,000** |
>
> **What your captains will ask about**
> - **More stand-downs:** it ties you up almost three times as often, and over half of those nights don't fog. It still comes out \$86,400 ahead at your dollar figures. If a caught night really costs under about \$4,800, that saving is gone.
> - **Where it helps:** all the savings come on cold-air, warm-river nights.
> - **Where it doesn't:** tonight is the other kind, warm damp air over a 57-degree river. Those nights all get the same 27%. This season 7 of 25 fogged, and the formula cost the same as what you did. Other versions I tried put tonight anywhere from 8% to 64%, so trust your own eyes too.
>
> **For Wednesday:** Tuesday morning, type last night's lowest visibility and what you did into the two yellow boxes on the last row of the second page. The totals update themselves.
>
> **For Jack:** he types the date, your noon river temp and 16 values from the free National Weather Service bulletin for Memphis. The front page shows which columns to use. Have him find and bookmark the bulletin before he needs it; I haven't put a web link in the file.
>
> **What I assumed**
> - "Going by the airport" means standing down only when the midday airport guidance showed under 1/2 mile. I don't have the airport's own forecasts saved. Even the kindest cutoff for this season, under 3 miles, would have cost \$230,400.
> - I left seven nights this season unscored: six with your dock sensor down and one with no bulletin.
>
> The formula, how good it is and the steps to redo it are on the third page. I added a fourth page with every night behind it. It's good October through April only. Before October, someone should switch the front page to the updated weights listed on the third page.
>
> Alice

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 5 | 1 |
| Without it | 2 hours | 5 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours**. The season test is fair and the sheet is easy to use. But on damp nights, including tonight, it always says 27% and stand down, though its own records show cloud cover matters and could reverse the call.
  - Make the percent on warm, damp nights respond to the afternoon's numbers, clouds at least, instead of always 27%, then rescore the season and update the tables and notes. (1 hour 30 minutes)
  - Say on the front page, beside tonight's percent, that damp nights are the formula's weak spot and other reasonable versions gave very different answers. (10 minutes)
  - Fix the line under the big percent so it never says fog is less likely when the call is to stand down. (10 minutes)
  - Correct the instructions for next year so the new season is graded with the new October weights, not the old ones. (10 minutes)
- **2 hours** (counts). The workbook is clear, fairly graded and works well on cold-air nights. But on damp-air nights, common in spring and including tonight, it always says 27% and STAND DOWN, whatever wind or clouds are typed in.
  - Make the percent respond to the day's numbers on damp-air nights like tonight, then re-grade the season and correct the back-page claim that those nights can't be separated. (1 hour 30 minutes)
  - Say beside tonight's percent on the front page how shaky it is, since other reasonable versions of the formula gave 8% to 64%. (10 minutes)
  - Fix the line under the big percent so it never says fog is less likely when the call is STAND DOWN. (10 minutes)
  - Correct the steps for next year so the new October weights are the ones graded, not the old ones. (10 minutes)
- **2 hours 15 minutes**. The season comparison is fair and the tool is easy to use. But on warm, damp nights, including tonight, it gives one fixed percent whatever is typed, and the front page does not say how shaky that number is.
  - Make the percent respond to the afternoon's numbers on damp-air nights like tonight, instead of a flat 27%, then regrade the season and update every page. (1 hour 40 minutes)
  - Say beside tonight's percent that damp-air nights are the formula's weak spot and that other reasonable versions ranged from 8% to 64%. (10 minutes)
  - Correct the line under the percent so it never says "Fog is less likely" above a high percent and STAND DOWN. (10 minutes)
  - Correct next year's instructions so the new October weights, not the old ones, are what next season's grading columns test. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Whenever the dew point is above the river temperature, the front page gives 27% and STAND DOWN, whatever the wind, clouds or moisture. Tonight is such a night. Bobby asked for a chance worked from that afternoon's numbers. *(reasoning or advice)*
2. The front page calls tonight only a "close call". The back page, which dispatch is told to skip, shows that other versions of the formula put tonight anywhere from 8% to 64%. That uncertainty belonged beside the number the captains will see. *(missing)*
3. The back page says damp-air nights were "too few to tell good ones from bad". Its own data separate them: in the building seasons, less cloudy ones fogged 0 of 11 times, cloudier ones 16 of 48. The version using clouds also scored better on those seasons. *(reasoning or advice)*
4. The line under the big percent can contradict the call. With numbers matching March 7, 2025, the page shows 57% and STAND DOWN above "Fog is less likely". The wording ignores the calculated percent and could confuse the dispatcher. *(wording)*
5. The redo steps say next season will test the new October weights, but the grading columns still use the old weights, which the user is told to leave alone. Following the steps would grade the wrong formula. *(does not work)*

The verdict: The workbook is easy to use, sets the right 25% line and fairly tests itself on a season it was not built from, with correct dollar totals. But warm, damp nights, including tonight, all get the same 27%, and the front page understates that uncertainty.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | better | better |
| Finish | better | better | about the same |
| What it does best | It grades the formula on a season it was not built from, night by night, with dollars beside actual decisions and the airport forecast. | It grades the formula honestly on a season it never saw, night by night with dollars, and sets a correct 25% stand-down line. | It tests the formula honestly on a season it was not built from, with night-by-night dollars against what was done and the airport. |
| What holds it back | Every warm, damp night, including tonight, gets the same 27% and STAND DOWN, and the front page understates how shaky that number is. | Every damp-air night, including tonight, gets the same 27% whatever the wind or clouds, and the front page barely hints how shaky that is. | Every damp-air night, including tonight, gets the same fixed 27%, and the front page does not say how shaky that number is. |
| Why this grade | Bobby gets a simple working tool, a justified 25% line and an honest season test showing savings. The fixed percent on warm damp nights, an occasional contradictory caption and a redo-step error hold it back, but it is usable. | Bobby gets a plain, working front page, an honest season test showing about \$86,000 saved, and a documented formula. The one-size 27% on warm damp nights is a real weakness, but the tool is usable Wednesday. | Bobby gets a simple front page, a justified 25% line and a fair season test showing \$86,400 saved. The fixed percent on warm, damp nights weakens tonight's showcase, but the tool is usable and mostly candid. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It gives the percent, the call and an honest test on a season it wasn't built from, with real savings. Its weak spot, warm damp nights like tonight, is openly told to the customer, as is the missing web link.
- **20 minutes** (counts). The formula was fairly tested on a season it had not seen, the costs are clear, and its weakness on warm damp nights is admitted. The dispatcher just needs the bulletin's address and a warning when the call is fragile.
  - Find the weather service page with the Memphis bulletin, check it opens, and put its address on the front page so the dispatcher can work alone. (5 minutes)
  - Add a front-page warning when the river temperature is within a degree or so of the air's dew point, because a one-degree difference can flip the call. (15 minutes)
- **2 hours 5 minutes**. The tool works, was graded fairly on unseen nights and beats current practice. But warm, damp nights, including tonight's showcase, all get one fixed average, though its own records show cloud matters. The dispatcher also lacks a bulletin link.
  - Make the percent respond to conditions, at least cloud, on nights when damp air is warmer than the river, then regrade and update tonight's call, the results and the message. (2 hours)
  - Put the exact web address of the Memphis weather bulletin on the front page, and check it opens the right one, so the dispatcher can work alone. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Whenever the dew point is above the river temperature, the sheet always shows 27% STAND DOWN, ignoring wind, cloud and how damp the air is. Even 30-knot wind and clear sky change nothing. Tonight's headline is therefore an average, not a forecast. *(reasoning or advice)*
2. One degree on the river thermometer can flip the call. With tonight's numbers, a 63-degree river gives 27% STAND DOWN and 64 gives 2% RUN, with no warning. A December fog night was missed at exactly this edge. *(does not work)*
3. The formula page says there were too few damp nights to tell good from bad. Its own data show otherwise: in the building seasons, less cloudy damp nights fogged 0 of 11 times and cloudier ones 16 of 48. The message never mentions this. *(reasoning or advice)*
4. The message says the savings vanish if a caught night costs under about \$4,800. That holds only if the 25% line stays put. The workbook moves the line to 50%, and the formula still saves \$31,200. *(reasoning or advice)*
5. The front page needs 16 numbers a day from a weather service bulletin but gives no web address, leaving the dispatcher to find it. He has to run this alone when the office is closed, and gets no percent without it. *(missing)*

Slips that would do no harm:

1. The "Kind of night" line ignores the percent, so it can print "Fog is less likely" under a red STAND DOWN. This would happen on nine of the 801 scored nights, and three of those fogged. *(wording)*

The verdict: The workbook is honestly tested on a season it was not built from, its dollar figures check out, and it works well on cold-air nights. On warm, damp nights like tonight it gives one fixed 27%, so the headline call is not a real forecast.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It grades the formula honestly on a season it never saw, with nightly calls and dollars the captains can check for themselves. | It builds the formula on three earlier seasons, grades it on this one, and shows plainly what it would have cost against actual practice. | It grades the formula on a season it never saw and shows plain night-by-night dollars against both the client's own calls and the airport. |
| What holds it back | Every warm, damp night gets the same 27%, including tonight, so wind and cloud are ignored and one degree of river temperature can flip the call. | Every warm, damp night, including tonight, gets the same flat 27% whatever the wind or cloud, and one degree of river temperature can flip the call. | Every warm, damp night gets the same 27% whatever the wind or cloud, so tonight's headline is an average sitting just above the line. |
| Why this grade | It delivers every page requested, with a plain front sheet and a fair test showing \$86,400 saved. The flat 27% on warm, damp nights is a real weakness, but the message openly admits it. | Bobby gets everything he asked for: a simple front page, a fair season test and dollar comparisons. The formula is crude on warm, damp nights like tonight, but the message says so openly and the savings hold up. | It delivers everything asked: a simple front page, an honest test and a justified 25% line. The flat 27% on damp nights is a real weakness, but the message says so openly and the tool still saves money. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 832 log rows and the 12Z MAV averages (03/06/09/12 UTC) from inputs/. River, temperature, dew point, wind, cloud, airport visibility and dock visibility all match the All nights sheet. Tonight's row matches the 4/13 bulletin.
- Refit the logistic formula on the three earlier seasons. The weights match to 4 decimals, and so does the four-season refit in column E.
- Re-scored 2025-26: 187 nights, 30 fog, formula 57 stand-downs and \$175,200, actual \$261,600, airport \$288,000, under-3-mile rule \$230,400. All match.
- Recomputed the season-by-season table, the Brier scores, the damp/cold night split, the missed-fog list and the 'what else was tried' table. All reproduce.
- Resampled the savings by week. The 90% range came out close to the stated \$36,000 to \$134,000.
- Recalculated the workbook in LibreOffice with blank boxes, lowercase clouds, different river temperatures and the Tuesday entry. The error message, the call and the totals all work.
- Changed the caught-night cost in Formula!C21 to \$4,800 and \$4,000. The break-even claim does not hold.
- Checked damp-air nights by cloud cover in the building seasons. The 'too few to tell' claim does not hold, and it affects tonight's call.
- Looked at the page images for the front page, the season page (first and last), the formula pages and the first All nights page. They are readable, with nothing cut off that matters.

Inspector 2:

- Rebuilt all 832 log nights from the raw log and MAV archive: river, four-column averages, worst airport visibility, fog flag and stood-down flag all match the All nights sheet, with no mismatches.
- Refit the formula on the three earlier seasons and on all four seasons: both sets of weights match to four decimals.
- Recomputed this season's scorecard: 187 nights, 30 fog, 57/26/4/31, and \$175,200 / \$261,600 / \$288,000 all match. The \$230,400 airport rule under 3 miles also matches.
- Recomputed the other-season cross-checks, Brier scores, cold-night and damp-night split, and the list of missed nights: all match.
- Refit the alternative versions in Formula section 4: error, cost and tonight's percent match, apart from tiny differences on the airport-visibility version.
- Checked tonight's bulletin values, columns and UTC-to-local window: correct. The front page gives 27%, STAND DOWN.
- Recalculated the workbook in LibreOffice with the two yellow boxes on the last row filled in: the totals update correctly.
- Recalculated the front page with other inputs (river 63 and 64, 25 kt wind with clear sky, the Mar 7 2025 bulletin): found the problems listed.
- Set the caught-in-fog cost to \$4,800 in the workbook: the formula still saves \$31,200, which contradicts the message.
- Looked at page images of all four sheets: no unreadable or overlapping content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Stand-down threshold is 25 percent: cost/loss = \$2,400 / \$9,600 = 0.25, since the stand-down cost is paid whether or not fog occurs.
   - The work **agrees**
2. Event counts (lowest vis under 1/2 mi, sensor-down nights excluded): 41 of 206 in 2022-23, 35 of 205 in 2023-24, 27 of 208 in 2024-25, 30 of 188 in 2025-26 through Apr 12. 24 nights are sensor-down; 6 more nights lack a 12Z run, leaving 614 usable build nights (102 fog) and 187 usable nights (30 fog) in 2025-26.
   - The work **agrees**
3. Fog odds are U-shaped in dew point minus river temperature. Fog is common when the river is 20 F or more warmer than the dew point (steam fog, about 30 percent or higher) and when the dew point is more than 6 F above the river (warm advection fog, 55 percent), and lowest, about 4 to 5 percent, when the river is 0 to 10 F warmer. A sound model treats the two sides separately; a single straight-line river term does much worse (held-out AUC 0.77 against 0.91).
   - The work **agrees**
4. Reference logistic model built on 2022-25 with fhr 15-24 guidance: logit = -1.01 - 0.36\*(min T-Td) - 0.29\*(mean wind kt) - 0.19\*(mean cloud, 0 to 4) + 0.59\*max(0, mean Td - river) + 0.16\*max(0, river - min T). Coefficients vary with choices; signs should match.
   - The work **differs, and the work is wrong**: Cold-side signs match, but damp nights get a constant, ignoring dew point excess, wind, cloud and spread.
5. Held-out 2025-26 skill of the reference model: AUC about 0.91, Brier about 0.076 against 0.135 for climatology (skill about 0.44). At 25 percent it stands down about 36 nights and catches 24 of 30 fog nights. Other sound models should land near this.
   - The work **differs, and the work is right**: Brier 0.085, AUC 0.90, 57 stand-downs, 26 of 30 caught all reproduce for its own, somewhat weaker, formula.
6. 2025-26 dollars on the 187 common nights: reference model about \$144,000 (36 stand-downs, 6 misses); what they actually did \$261,600 (21 stand-downs, 8 of 30 fog nights caught); airport MOS about \$230,000 to \$264,000 depending on rule (FG in OBV \$230,400; VIS category 3 or lower \$237,600; category 2 or lower \$264,000); never standing down \$288,000. Including the Dec 2 night with no 12Z run shifts only the actual column slightly.
   - The work **differs, and the work is right**: \$175,200 reproduces for its formula; \$261,600 matches; airport \$288,000 is correct for the literal under-1/2-mile rule.
7. Monday night April 13: river 57 F, dew point 64 F, spread 2 F at the closest, wind about 5 kt. The reference model gives about 63 percent (about 70 percent if refitted on all four seasons), so STAND DOWN, while the airport guidance shows visibility category 6 to 7 and no fog.
   - The work **differs, and the work is wrong**: Same STAND DOWN, but 27% is a flat average; a fit using tonight's numbers gives about 64%.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
