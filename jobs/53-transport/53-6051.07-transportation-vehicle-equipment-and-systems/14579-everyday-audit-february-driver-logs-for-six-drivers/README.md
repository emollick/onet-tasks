# Audit February driver logs for six drivers

[All jobs](../../../README.md) › [Transport](../../README.md) › [Transportation Vehicle, Equipment and Systems Inspectors, Except Aviation](../README.md) › everyday assignment for O\*NET task 14579

> **O\*NET task:** Review commercial vehicle logs, shipping papers, or driver and equipment records to detect any problems or to ensure compliance with regulations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The carriers in this assignment, their registration numbers and everything said about them are invented.

| What was asked | Audit one month of logs for a small trucking company's six drivers against fuel, trip and time records, and list every hours-of-service and paperwork problem found. |
|:---|:---|
| Employer (invented) | Elkhorn Ridge Truck Leasing, Fleet Compliance Services (about 1,150 employees), Baker City, OR |
| To hand over | Excel workbook with exceptions, daily hours and driver summary tabs |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **33 minutes**, so 96.6% of a person's time is saved (three judges: 31 minutes, 33 minutes, 38 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Patricia Spencer, Operations Manager, Durkee Canyon Freight LLC  
> **To:** Dakota Jimenez, Fleet Compliance Services, Elkhorn Ridge Truck Leasing (dakota.jimenez@elkhornridgeleasing.com)  
> **Date:** Tuesday, March 10, 2026, 11:52 AM  
> **Subject:** February log audit, all six drivers
>
> Dakota,
>
> Between meetings so this is quick. Our insurance people are in on the 16th and they want to see that somebody outside has been through our February logs. Can you do the full audit, all six drivers, Feb 1 through 28, and have it to me by end of day Friday?
>
> Attached is what Carolyn pulled: the ELD export, fuel card file, trip sheet with her dispatch notes, and Joyce's time record. Joyce isn't on an ELD and there are no other logs for her. I put your carrier profile for us in there too, nothing has changed. The export starts Jan 25 only so you have the days you need for the 8-day totals. Don't audit January.
>
> Please check the logs against the fuel, trip and time records, not just against themselves.
>
> One Excel workbook, three tabs:
>
> 1. Exceptions. One line per problem: driver, date, time, what kind, the reg section, what the record shows, how far over if it's an hours one, and which record you got it from. Paperwork problems go in here too.
> 2. Hours. Every driver, every day in February: driving, on duty, 8-day total. If another record shows the log is wrong and you can put a time on it, give me the corrected figure next to the logged one.
> 3. Driver summary. One line each, counts by type, fits on one page. That's the one I'll hand across the table.
>
> If something looks bad but is actually legal, put a short note at the bottom of the exceptions so I'm not caught flat if they ask.
>
> Just the findings for now. Carolyn and I will sort out what we do about them afterward.
>
> Thanks, running,  
> Patricia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Baker\_J\_time\_record\_Jan26-Feb28.pdf](inputs/Baker_J_time_record_Jan26-Feb28.pdf) · PDF, 4 KB
- [Carrier\_profile\_Durkee\_Canyon\_Freight.pdf](inputs/Carrier_profile_Durkee_Canyon_Freight.pdf) · PDF, 4 KB
- [RouteLedger\_ELD\_export\_2026-01-25\_2026-02-28.xlsx](inputs/RouteLedger_ELD_export_2026-01-25_2026-02-28.xlsx) · Excel workbook, 85 KB
- [Trip\_sheet\_and\_dispatch\_notes\_Feb2026.xlsx](inputs/Trip_sheet_and_dispatch_notes_Feb2026.xlsx) · Excel workbook, 23 KB
- [fuel\_card\_transactions\_0126\_0228.csv](inputs/fuel_card_transactions_0126_0228.csv) · CSV table, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Durkee\_Canyon\_Feb2026\_Log\_Audit.xlsx](output/Durkee_Canyon_Feb2026_Log_Audit.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Patricia,
>
> The February audit is done for all six drivers, in one workbook with the three tabs you asked for. The Driver summary prints on one page. I found 26 exceptions: 8 hours violations, 4 log entries another record contradicts, 2 short-haul days that needed a log, and 12 paperwork problems.
>
> **What your insurance people are most likely to ask about**
> - **Abebe, 2/23:** Her log has her in the sleeper in Boise all night, but the truck gained 129 miles and she bought fuel in Ontario at 5:26 PM Pacific. The ELD export shows no record of that movement at all.
> - **Anderson, 2/11 and 2/18:** He fueled at 4:12 AM while logged in the sleeper, which leaves his rest 38 minutes short. A week later he logged a 57-mile loaded run toward his delivery as personal conveyance. Counted as driving, it puts him 36 minutes past 14 hours.
> - **Hansen, 2/12:** Her truck went from La Grande to Baker City with nobody logged in. Counting that, she was 21 minutes past 14 hours.
> - **Dubois, 2/25 and 2/26:** He drove past 70 hours both days. Carolyn's 2/20 note says you OK'd him staying out, so expect a question.
> - **Joyce, 2/6 and 2/17:** A 14:40 day and the Twin Falls run both fell outside short-haul, and there is no log for either. Her 2/24 release time is also missing.
>
> **Judgment calls**
> - Abebe's corrected 2/23 hours are an estimate. The records don't show when she drove the last leg home, so I assumed that evening. If she got in after 10:10 PM, she was also short on rest.
> - For Anderson on 2/11, I counted everything from the 4:12 AM fueling on as work.
> - One exception, a two-minute yard record on unit 22, has no driver, so it has its own line on the summary.
>
> Seven items that look bad but are legal are at the bottom of the Exceptions tab, including Castillo's split sleeper and Dubois in the I-84 closure. Below them are four I couldn't settle from these records.
>
> I cited the regulation sections from memory and couldn't check them against the current text. Please have them checked before the 16th.
>
> The workbook is `output/Durkee_Canyon_Feb2026_Log_Audit.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 33 minutes | 2 | 2 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. My recheck of the source records found no missed or wrong violations. The two weak spots are side notes on matters already marked unsettled; the main findings, counts and summary page stand.
- **Nothing** (the middle answer). The violations I re-checked against the driver logs hold up, and all three requested tabs are there. The two known gaps sit in side notes on unsettled points and change no finding or count.
- **6 minutes**. The violations, hours and counts I rechecked against the records hold up, and the summary page is ready to hand over. One note gives the wrong cutoff time, which could lead Patricia to call an illegal drive legal.
  - Correct the note on Abebe's unlogged February 23 drive: any driving after 8:10 pm would already break the 14-hour limit, not only an arrival after 10:10 pm. (6 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Rewrite the Feb 23 note: on duty at 06:10, her 14 hours ended 20:10, so any later driving is a violation; after 22:10 her rest is also short.
- **10 minutes** (counts). Rewrite the Abebe Feb 23 note: on duty from 06:10, so any driving after 20:10 breaks the 14-hour limit; arriving after 22:10 also cuts her 10-hour rest short.
- **10 minutes**. Rewrite the Feb 23 note under the exceptions: on duty from 06:10, any driving after 20:10 breaks the 14-hour limit; arrival after 22:10 also breaks the 10-hour rest rule.

**Confirmed mistakes**

Mistakes that matter:

1. The note on Abebe's unlogged Feb 23 drive says an hours problem arises only if she arrived after 22:10. Her 14-hour driving window closed at 20:10, so any driving after that would already be a violation. The workbook never says so. *(reasoning or advice)*

Slips that would do no harm:

1. The note on Baker's truck mileage flags only Feb 17 to 20 as not matching her stops. Feb 10 to 13 is also short: 460 miles at the pump against at least 596 for her recorded trips. *(missing)*

The verdict: A thorough, accurate audit: the violations, daily hours and 8-day totals match the source records, and the legal-but-odd days are explained correctly. Its one significant flaw is a note on Abebe's unlogged Feb 23 drive that overlooks the 14-hour limit at 20:10.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It cross-checks logs against fuel, trip and time records, catching the hidden violations and explaining which suspicious-looking days are actually legal. | It catches violations the logs hide by matching fuel, trip and unidentified-driving records, and traces each finding to a specific source row. | It checks logs against fuel, trip and dispatch records, exposing hidden driving, a false sleeper entry and misused personal conveyance, with exact overages and sources. |
| What holds it back | The note on Abebe's unlogged February 23 drive never says that driving after 20:10 would break her 14-hour limit. | The note on Abebe's unlogged February 23 drive omits that any driving after 20:10 would already break the 14-hour limit. | The note on Abebe's unlogged February 23 drive omits that any driving after 20:10 would already have broken her 14-hour limit. |
| Why this grade | All three tabs are delivered as asked, with sourced, precisely timed findings and a one-page summary. Most auditors would miss some cross-record problems or legal exceptions. The one flawed note concerns a drive already reported as missing. | It delivers all three tabs as asked, finds the hidden problems as well as the obvious ones, and explains what is legal. The one real error sits in a side note on an unresolved item. | It delivers the three tabs requested, catches violations visible only by cross-checking records, and explains what looks bad but is legal. The one meaningful error sits in a note about an unresolved event, not a counted finding. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **31 minutes**. The findings, hours and counts hold up and match the request. But insurers will see rule references that do not exist, plus two misleading legal notes, so short corrections are needed before it is handed over.
  - Check every regulation reference against the current published rules, and correct the seven exception lines that cite paragraphs that do not exist. (20 minutes)
  - Rewrite the note on Abebe's unlogged drive home on 2/23 to say any driving after 8:10 PM broke the 14-hour limit, and correct the covering message. (7 minutes)
  - Remove or correct the closing statement that the farm-commodity exemption would not excuse Hansen's unlogged driving, because where it applies it could. (4 minutes)
- **33 minutes** (counts). The findings, hours and counts are sound and well laid out. But outsiders will rely on it, and seven lines cite rules that do not exist, while one note could wrongly clear a driver.
  - Check every regulation reference against the current rules and correct the seven exception lines that cite paragraphs that do not exist, before the insurers see them. (25 minutes)
  - Correct the note on Abebe's unlogged 2/23 drive to say any driving after 8:10 PM broke the 14-hour limit, and tell Patricia, since the message repeats the gap. (8 minutes)
- **38 minutes**. The findings, hours and one-page summary are sound and well traced to the records. But insurers will see rule numbers that do not exist and two misleading legal notes, so those need correcting first.
  - Check every regulation number against the current federal text and correct the seven exception lines that cite paragraphs that do not exist. (25 minutes)
  - Rewrite the note on Abebe's unlogged drive home on 2/23 to say any driving after 8:10 PM broke the 14-hour limit, not only arrival after 10:10 PM. (8 minutes)
  - Remove or correct the closing sentence saying the farm-commodity exemption would not excuse Hansen's unlogged driving, because where it applies it could. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. On Abebe's unlogged drive home on 2/23, the note and message warn only about short rest after 22:10. She started at 06:10, so any driving after 20:10 already broke the 14-hour limit. A 21:30 arrival would wrongly look clean. *(reasoning or advice)*
2. Seven of the 26 exception lines cite regulation paragraphs that do not exist: 395.24(d)(2), 395.24(d)(3) and 395.32(d). The right ones are 395.24(c)(2) and 395.32(b) or (c). The message says cites are unchecked; the workbook insurers will see does not. *(fact or figure)*

Slips that would do no harm:

1. The closing note says the farm-commodity exemption would not excuse Hansen's unlogged driving. Where that exemption applies, it lifts the logging rules as well as the hours limits, so it could. It was not applied, so no count changes. *(fact or figure)*
2. The note on Baker's truck mentions one mileage shortfall, 2/17 to 2/20. It misses a bigger one: 460 miles between the 2/10 and 2/13 fuel stops, when her Mountain Home and Boise trips alone need about 596. *(missing)*

The verdict: The audit finds every violation the records show, with correct times, overages and daily hours, and a clean one-page summary. Before insurers see it, seven wrong regulation cites need fixing, and the note on Abebe's unlogged drive must add the 14-hour limit.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It cross-checks logs against fuel, trip and time records, catching hidden driving and false rest, and separates real violations from legal look-alikes. | It cross-checks logs against fuel, trip and time records, catching hidden violations and separating them from things that look bad but are legal. | It checks logs against fuel, trip and time records and catches hidden violations, while correctly clearing the ones that only look bad. |
| What holds it back | Seven lines cite regulation paragraphs that do not exist, and the Abebe note overlooks the 14-hour limit on her unlogged drive home. | Seven lines cite regulation paragraphs that do not exist, and the Abebe 2/23 note misses the 14-hour limit at 20:10. | Seven exception lines cite regulation paragraphs that don't exist, and the Abebe note misses that driving after 20:10 broke the 14-hour limit. |
| Why this grade | It finds the violations that only show when records are compared, corrects the hours, and gives a clean one-page summary. The wrong paragraph numbers and one incomplete warning need quick fixes but leave the counts sound. | It finds the violations that only show when records are compared, with correct overages and a usable one-page summary. The wrong citations need fixing before the meeting, but the message warns they were unchecked. | It finds the hard cross-record violations, explains legal look-alikes and gives a clean one-page summary. Some paperwork citations are wrong, but the message asks for them to be checked, and they are quick to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt driving, on-duty and 8-day totals from the ELD export for all five ELD drivers, every February day: all 140 logged rows on the Hours tab match.
- Recalculated the 10-hour, 11-hour, 14-hour, 30-minute and 70-hour rules for every duty period: the log-only violations (Castillo 2/5 and 2/17, Dubois 2/25 and 2/26, Abebe 2/13) and their overage times match. No hours violation was missed.
- Matched every ELD-unit fuel transaction to duty status, time zone and odometer: only Anderson 2/11 and Abebe 2/23 conflict, and both are reported.
- Matched all 163 trip sheet loads to log loading and unloading times, trailers and shipping numbers: the only header mismatches are the five reported.
- Checked unidentified driving, certification dates, odometer gaps and yard moves (27 in February, 4 to 9 minutes): all agree with the work.
- Recalculated the corrected figures for Hansen 2/12 (+48 min), Anderson 2/11 (+48 min) and 2/18 (+59 min), and Abebe 2/23 (+2:12): correct and carried through the 8-day totals.
- Checked Castillo's split sleeper (11:40 of 14, 9:46 of 11) and Dubois's adverse-driving limit of 21:30: correct.
- Checked Baker's time record and air miles (Twin Falls about 198, Mountain Home about 135): correct.
- Checked summary counts (8 + 4 + 2 + 12 = 26) against the Exceptions tab and the message: they agree, and the summary fits one page.
- Tested the 'could not be settled' note on Abebe 2/23 against her 06:10 start: the 14-hour limit is left out.

Inspector 2:

- Rebuilt driving, on-duty and 8-day totals for the five ELD drivers (140 driver-days) from the export: all match the Hours tab
- Recomputed Baker's 28 days from the time record, with January carry-in: all match
- Ran 11-hour, 14-hour, 30-minute break, 10-hour rest and 70-hour checks on every shift: same violations and same overages as reported
- Matched every ELD-driver fuel purchase to the log after the Mountain time conversion: only Anderson 2/11 and Abebe 2/23 conflict, and both are reported
- Matched all BOL in and out times to the log entries: no unreported conflicts
- Compared log headers and certifications with the trip sheet: exactly the 10 reported problems
- Checked the Castillo split sleeper, Dubois adverse driving, yard-move count (27) and air-mile distances (135 and 198): all correct
- Checked the Driver summary counts and the message totals (8, 4, 2, 12; 26 in all): correct, and the summary fits on one page
- Compared the cited sections with the eCFR text of 49 CFR Part 395 (2026-01-01): three paragraph cites do not exist, affecting 7 exception lines
- Tested the 'could not be settled' notes against the logs: the Abebe 2/23 note is wrong on limits, and the unit 8 odometer note is incomplete

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Hansen, Feb 12: the unassigned unit 14 drive, 19:13-20:01, 44 mi La Grande to Baker City, is hers (she logged off in La Grande 19:05, odometer 422,094 to 422,138 bridges to her Feb 13 start). Unassigned driving not resolved (395.32) and log wrong (395.8(e)). Shift began 05:40, so she drove 21 min past the 14th hour at 19:40 (395.3(a)(2)). Corrected Feb 12 on duty 13:02, up from 12:14. Feb total driving 99:02 corrected, 98:14 logged.
   - The work **agrees**
2. Castillo: Feb 5 drove 11:51 (219+127+133+107+125 min), 51 min over the 11-hour limit from 17:33 (395.3(a)(3)(i)). Feb 17 drove 8:26 (269+237 min) with only a 21-min fuel stop, 26 min past 8 hours without a 30-min interruption (395.3(a)(3)(ii)). Feb 11-12 is legal: 2:46 off duty plus 7:36 sleeper is a valid split totalling 10:22 (395.1(g)); recalculated window 11:40 and driving 9:46. Feb 24 PC in Kent, 6 mi after unloading, is also legal.
   - The work **agrees**
3. Dubois, 70 hours in 8 days (395.3(b)(2)): no 34-hour restart from Feb 17 to 26. Feb 25 reached 70:00 at 15:19 counting Feb 18-25 and drove 1:26 (86 min) after it; 8-day total 71:38. Feb 26 reached 70:00 at 12:54 counting Feb 19-26 and drove 1:39 (99 min) after it; 8-day total 71:52.
   - The work **agrees**
4. Dubois, Feb 19, is legal: started 05:30 and drove to 20:00, 30 min past the 14th hour, but I-84 closed at 11:20 after a clear check at 05:25, so adverse conditions allow up to 2 more hours (395.1(b)(1)). The 3:55 off duty at Pendleton paired with the following sleeper period also covers it.
   - The work **agrees**
5. Anderson, Feb 11: fuel card shows a Boise purchase at 05:12 MST (04:12 Pacific) with his PIN and unit 22's odometer 291,693, while logged in the sleeper 18:50-05:00. False log (395.8(e)); real rest was at most 9:22, so the 6:50 driven that day was without 10 consecutive hours off (395.3(a)(1)).
   - The work **agrees**
6. Anderson, Feb 18: the 57-mi, 59-min personal conveyance from Boise to Ontario (19:07-20:06) was loaded and toward the La Grande delivery due next morning, so it is driving time, misrecorded (395.8). Shift began 05:30, so 36 min fell past the 14th hour at 19:30 (395.3(a)(2)). Corrected driving 7:26, on duty 13:28.
   - The work **agrees**
7. Abebe: Feb 13 began 05:15 and drove to 19:39, 24 min past the 14th hour (395.3(a)(2)); 16-hour exception not available after nights away. Feb 23-24 has 129 unrecorded miles (odometer 199,637 Boise to 199,766 Baker City) with no unidentified record; fuel at Ontario at 18:26 MST (17:26 Pacific), odometer 199,694, while logged in the sleeper confirms the truck moved (395.8(e)). Roughly 2:10 of driving is missing.
   - The work **agrees**
8. Baker and paperwork: Baker lost the short-haul exemption with no log on Feb 6 (14:40 on duty) and Feb 17 (Twin Falls is beyond 150 air miles), and has no release time Feb 24 (395.1(e)(1), 395.8(a)); Mountain Home on Feb 11 is inside the radius. Abebe: no trailer number Feb 4 and 19, no shipping document Feb 10 and 20, logs uncertified Feb 24-26. Dubois: Feb 3 and 4 not certified until Feb 20. Hansen: Feb 25 trailer logged DC-113, trip sheet DC-118. Unit 22 Feb 14 two-minute yard move left unassigned.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
