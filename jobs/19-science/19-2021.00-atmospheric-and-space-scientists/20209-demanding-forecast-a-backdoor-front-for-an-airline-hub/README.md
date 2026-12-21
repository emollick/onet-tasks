# Forecast a backdoor front for an airline hub

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › demanding assignment for O\*NET task 20209

> **O\*NET task:** Interpret data, reports, maps, photographs, or charts to predict long- or short-range weather conditions, using computer models and knowledge of climate theory, physics, and mathematics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare coded airport forecasts, an hourly planning workbook and a reasoned explanation for eight airports before an airline settles its Wednesday schedule. |
|:---|:---|
| Employer (invented) | Penn Atlantic Airlines, Philadelphia, PA |
| To hand over | Text file of eight aerodrome forecasts, Excel planning workbook, and Word forecast reasoning of up to three pages |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8) |
| Left for a person after the AI | **65 minutes**, so 86.5% of a person's time is saved (three judges: 57 minutes, 65 minutes, 68 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Rahman, Manager, Flight Operations Meteorology  
> **To:** Duty Forecaster, Desk 2  
> **Cc:** Susan Holmes, Dispatch Standards  
> **Date:** Tuesday, March 17, 2026, 11:21 AM EDT  
> **Subject:** FW: Forecast for Wednesday schedule decision
>
> Good morning,
>
> Please see Mr. James's request below. I would like you to prepare the planning forecast package for this one, in full, to Section 4 of the desk manual. You are relieved of routine desk work until it is done.
>
> Please work from the 1500Z data set attached. Do not wait for later runs. Desk 1 will amend after you file.
>
> Please deliver three files by 7:30 PM:
>
> 1. Aerodrome forecasts for the eight stations, valid 1800/1906, in one plain text file (.txt).
> 2. The planning workbook, completed on the template (.xlsx), both sheets.
> 3. The forecast reasoning (.docx), three pages at most. Mr. James and the dispatch leads will read it, so please answer his questions on the first page and place the technical argument after that.
>
> The forecast is to be your own. Igor's overnight handoff is attached for background.
>
> Thank you,
>
> Rebecca Rahman  
> Penn Atlantic Airlines, Philadelphia
>
> ---
>
> **From:** Roy James, Managing Director, Operations Control  
> **To:** Rebecca Rahman  
> **Date:** Tuesday, March 17, 2026, 10:47 AM EDT  
> **Subject:** Forecast for Wednesday schedule decision
>
> Rebecca,
>
> We meet at 8:00 this evening to settle the Wednesday schedule. Before then I require a forecast for Philadelphia and the seven outstations that covers tonight through early Thursday.
>
> I would be grateful for clear answers to the following:
>
> - Between what hours should we expect Philadelphia to be below 1,000 feet or 3 miles, and how likely is it?
> - Which of the other seven stations may we count on as alternates during Wednesday, and during which hours?
> - At which stations will wind limit us, when, and what sort of wind will it be?
> - What temperatures should the ramp and de-icing teams plan for?
> - What would change your mind, and by what hour tonight would we see it?
>
> If the answer is uncertain, please say how uncertain. A single set of numbers with no indication of risk is of little use to me.
>
> Respectfully,
>
> Roy James

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FOM\_desk\_manual\_section4.docx](inputs/FOM_desk_manual_section4.docx) · Word document, 39 KB
- [PFP\_planning\_template.xlsx](inputs/PFP_planning_template.xlsx) · Excel workbook, 9 KB
- [backdoor\_front\_log.xlsx](inputs/backdoor_front_log.xlsx) · Excel workbook, 10 KB
- [buoy\_cman\_obs\_17Mar2026.csv](inputs/buoy_cman_obs_17Mar2026.csv) · CSV table, 9 KB
- [chart\_package\_17Mar2026.pdf](inputs/chart_package_17Mar2026.pdf) · PDF, 1.0 MB
- [ecmwf\_ens\_17Mar2026\_00Z.csv](inputs/ecmwf_ens_17Mar2026_00Z.csv) · CSV table, 260 KB
- [model\_point\_guidance\_17Mar2026.xlsx](inputs/model_point_guidance_17Mar2026.xlsx) · Excel workbook, 71 KB
- [model\_profiles\_17Mar2026\_12Z.csv](inputs/model_profiles_17Mar2026_12Z.csv) · CSV table, 215 KB
- [shift\_handoff\_17Mar\_1000Z.eml](inputs/shift_handoff_17Mar_1000Z.eml) · email, 2 KB
- [surface\_obs\_17Mar2026\_0600-1500Z.txt](inputs/surface_obs_17Mar2026_0600-1500Z.txt) · text, 39 KB
- [upper\_air\_17Mar2026\_12Z.txt](inputs/upper_air_17Mar2026_12Z.txt) · text, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PFP\_20260318\_planning.xlsx](output/PFP_20260318_planning.xlsx) · Excel workbook, 20 KB
- [PFP\_20260318\_reasoning.docx](output/PFP_20260318_reasoning.docx) · Word document, 201 KB
- [PFP\_20260318\_TAF.txt](output/PFP_20260318_TAF.txt) · text, 3 KB

PFP\_20260318\_reasoning.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PFP_20260318_reasoning.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PFP_20260318_reasoning.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rebecca,
>
> The planning forecast package for Wednesday is ready: aerodrome forecasts, completed workbook and three-page reasoning. Mr. James's questions are answered on page 1 of the reasoning.
>
> **This reverses the overnight package.** Igor's handoff carried Philadelphia VFR with low 70s. I forecast the New England front to reach Philadelphia about 10 PM tonight (02Z). Low cloud and 40s should then hold until a thunderstorm line clears it about 9 to 10 PM Wednesday.
>
> - **Philadelphia below 1,000 ft or 3 miles:** 2 AM to 10 PM Wednesday. The chance is 50% at 2 AM, 85% at 8 AM, 80% at 2 PM and 75% at 5 PM.
> - **Alternates:** Only Johnstown holds from 4 AM to 4 PM. Baltimore is usable until 4 AM, and I would count on it again only from 5 PM until storms about 7 PM.
> - **Wind:** South gusts of 35 kt or more at Johnstown, Baltimore and Harrisburg, possibly 50 kt in the line. Every other station, including Philadelphia, has low-level wind shear from 11 AM rather than strong surface wind.
> - **Temperatures:** Philadelphia tops out near 50, against 71 in the blended guidance. No station is forecast at or below freezing before 2 AM Thursday.
>
> **The main risk is about one in five:** the front stalls or the cold air breaks early. Philadelphia would then be clear and in the 70s, with south gusts above 40 kt.
>
> **Before the 8 PM meeting,** please have the desk check the Newark and Wilkes-Barre winds at about 7:45 PM. Both should be northeast by then. If neither is, I would cut the 8 AM figure for Philadelphia from 85% to about 35%.
>
> Points for you and Desk 1:
> - The forecasts are stamped 172330Z, your filing deadline, but use only the 1500Z data set. Change the stamp if you file earlier.
> - Fog at 1/4 mile at Wilkes-Barre is my judgment, from field elevation and what Worcester and Gardner are reporting now. The models do not show it.
> - I did not assess runways or crosswinds at Johnstown. Dispatch should check them before relying on it.
> - In the workbook, visibility of 10 means P6SM.
>
> Files are in output/:
> - PFP_20260318_TAF.txt
> - PFP_20260318_planning.xlsx
> - PFP_20260318_reasoning.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **57 minutes**. The main forecast is well argued, complete and answers every question. But wind shear warnings start hours too late for morning flights, and a few risk figures disagree between documents that different staff will act on.
  - Start the wind shear warnings earlier Wednesday morning at the seven cold-air airports, in the coded forecasts, hourly sheet, chart and written text, so early crews are briefed. (35 minutes)
  - Make Philadelphia's 6 to 10 AM spells of very low cloud agree: drop them from the coded forecast and workbook, or raise the one-in-four chance in the text. (8 minutes)
  - Raise Philadelphia's chance of a 35-knot gust from 15% to at least 20%, matching the one-in-five warm, windy outcome, in the text and workbook. (7 minutes)
  - Make the page 3 watch table match page 1 on when tonight's Newark and Wilkes-Barre wind check cuts Philadelphia's 8 AM low-cloud chance to 35%. (5 minutes)
  - Correct the covering message so it says Baltimore and Harrisburg also have wind shear before their strong afternoon gusts. (2 minutes)
- **65 minutes** (counts). The main forecast is well argued, complete and answers every question. But wind shear warnings start hours late for morning crews, and a few risk figures and decision times contradict each other where managers and dispatchers will act on them.
  - Start the wind shear warnings earlier, from about 5 AM at Allentown and 8 AM at Harrisburg and Baltimore, rechecking every cold-air airport, in the coded forecasts, workbook, chart, page 1 and message. (40 minutes)
  - Make the 7:45 PM wind check agree: page 1 and the message cut Philadelphia's chance to 35%, but the page 3 table waits until 8:30 PM. (8 minutes)
  - Raise Philadelphia's chance of a 35-knot gust from 15% to at least 20%, in the reasoning and workbook, to match the stated one-in-five warm outcome. (7 minutes)
  - Settle how likely Philadelphia's 6 to 10 AM spells of 500-foot cloud are, then make the coded forecast, workbook notes and written one-in-four chance agree. (10 minutes)
- **68 minutes**. The main forecast is well argued and answers every question. But wind shear warnings start hours late at some airports, and a few figures the 8 PM meeting and dispatchers will act on contradict each other.
  - Start the wind shear warnings earlier where the model data require it, about 5 AM at Allentown and 8 AM at Harrisburg and Baltimore, in the forecasts, workbook, report and chart. (40 minutes)
  - Make the page 1 advice, page 3 table and message agree on when, and how far, to cut Philadelphia's low-cloud chance if the evening winds have not turned. (10 minutes)
  - Settle how likely Philadelphia's 500-foot cloud and 2-mile visibility are from 6 to 10 AM, then make the coded forecast, workbook and report say the same. (10 minutes)
  - Raise Philadelphia's chance of a 35-knot gust to at least 20% in the report and workbook, to match the one-in-five windy outcome. (5 minutes)
  - Correct the covering message so it says Baltimore and Harrisburg also have wind shear before their strong afternoon gusts. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Wind shear warnings start at 11 AM Wednesday at every cold-air airport. Under the 30-knot rule the desk manual requires, the model data call for them from about 5 AM at Allentown and 8 AM at Harrisburg and Baltimore, so morning crews get no warning. *(fact or figure)*
2. The risk of strong wind at Philadelphia contradicts itself. A one-in-five outcome is said to bring gusts above 40 knots, yet the chance of a 35-knot gust is put at 15%. It should be at least 20%. *(reasoning or advice)*
3. The coded Philadelphia forecast shows temporary 500-foot cloud and 2-mile visibility from 6 to 10 AM, a code reserved for chances above 50%. The written reasoning gives the same conditions only a one-in-four chance, so dispatchers and managers are told different things. *(reasoning or advice)*
4. Page 1 and the message say to cut Philadelphia's 8 AM low-cloud chance to 35% if two airports' winds have not turned by 7:45 PM. The page 3 table waits until 8:30 PM and gives 60% before then, which could mislead the 8 PM meeting. *(reasoning or advice)*

Slips that would do no harm:

1. The covering message lists Baltimore and Harrisburg only for strong surface gusts and gives wind shear to 'every other station'. Both are also forecast to have wind shear from 11 AM until about 4 PM. *(missing)*
2. The reasoning says cloud 900 to 1,100 feet above sea level leaves 400 to 500 feet at Allentown and Harrisburg. Subtracting the field heights gives about 500 to 700 and 600 to 800 feet. The forecast ceilings are plausible, but this explanation does not support them. *(fact or figure)*
3. The watch table says a front stalling near New York matches two past failures. Only the 2018 case fits. In 2016 the front passed Newark and stopped near Trenton, so a wind change at Newark alone is weaker reassurance than implied. *(fact or figure)*
4. March 25, 2021 is called the closest past case for storm winds. It was a faster, night-time front. The March 2024 and 2025 cases match today better, and the 2024 notes record 'no wind to speak of', which is not mentioned. *(reasoning or advice)*

The verdict: A strong, well-argued forecast that rightly overturns the overnight fair-weather outlook and answers every question on page one. However, wind shear warnings start hours too late, and some stated risks for Philadelphia contradict each other; fix both before anyone relies on it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It overturns the overnight forecast with evidence from past fronts and current reports, then answers every management question on page one with times and odds. | It rejects the misleading warm guidance and makes a well-evidenced low-cloud call for Philadelphia, with hours, odds and alternates on page one. | It rejects the misleading warm guidance, using past cases and current observations to forecast the low-cloud day, and answers every question on page one. |
| What holds it back | Wind shear warnings start at 11 AM everywhere, hours later than the model data support at Allentown, Harrisburg and Baltimore. | Wind shear warnings start at 11 AM, hours after the model data call for them at several stations, so morning crews are not briefed. | Wind shear warnings start at 11 AM everywhere, hours after the model data call for them at Allentown, Harrisburg and Baltimore. |
| Why this grade | It gets the decision that matters right: a low-cloud, reduced-arrivals day with one dependable alternate. Late wind shear warnings and some mismatched odds need amending, but most forecasters would deliver a less well-argued and less usable package. | The central call is sound, well argued and usable at the 8 PM meeting, and every question is answered. Late wind shear warnings and a few contradictory odds and check times need a quick amendment, not a redo. | The main call, a low-cloud day at Philadelphia with few alternates, is well argued and ready for the meeting. Late wind shear warnings and some mismatched probabilities need amending but do not change the schedule decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Decoded all eight TAFs and compared wind, gust, ceiling, visibility and weather with all 248 Hourly rows: no mismatches.
- Recomputed the front-log statistics (12 strong-high cases, transit times, station offsets, model errors, 12Z/18Z ceilings, maxima, wedge ends): all agree with the reasoning.
- Recounted the ECMWF ensemble: 20 of 51 members reach KPHL; 17 had the front through KHVN by 15Z, and 15 of those reach KPHL. Correct.
- Checked frontal passage times, KEEN/KORH/KGDM reports, AMDAR cold-air depth and the GFS high position against the inputs: correct.
- Checked model arrival times, line timing, ceilings and the NBM maximum of 71 against the point guidance: correct for KPHL and KJST.
- Computed surface-to-2,000 ft vector shear from the HRRR and NAM nest profiles and compared it with the NWSI 10-813 30 kt criterion: the wind shear groups start too late at several stations.
- Compared the stated probabilities with each other and with the TAF change groups: two conflicts found.
- Viewed all three pages of the reasoning and both figures: legible, within three pages, and consistent with the TAFs.

Inspector 2:

- TAF against workbook: compared wind, gust, ceiling, visibility and shear group for all 248 station-hours by script. No mismatches. The template's headings, stations and times are intact.
- TAF form: 1800/1906 validity, FM/TEMPO/WS/VCTS coding, FG and VV use, and TEMPO lengths are all sound. The one problem is what the KPHL TEMPO implies about probability.
- Front log: recomputed the 12 strong-high cases, 11.7 h and 7.4 h transits, station offsets, model errors (1.2/2.5/5.3 h arrival; 6.6/7.5/1.7 h clearing), highs, 17F bust, and 11 of 12 and 7 of 12 clearing counts. All correct.
- ECMWF ensemble: recounted 20 of 51 members reaching KPHL, 17 through KHVN by 15Z, 15 of those 17 and 5 of the other 34. All correct.
- Front passage times (KBOS 0854Z, KPVD 1036Z, KBDL 1224Z, KHVN 1430Z), speed and aircraft-sounding cold-air depth checked against the observations. Correct; my plane fit gives about 19 kt.
- Model guidance: KPHL ceilings, NBM high of 71, line timing at KJST and KPHL, KAVP model ceilings, and GFS high moving from 70W to 65W. All match the inputs.
- NAM nest profiles: shear of about 9 to 12 kt per 100 ft between 1,250 and 2,000 ft from 15Z. This supports the wind shear groups.
- Alternate windows, wind hours, temperatures and probabilities on page 1 and in the message checked against the TAF and workbook. Consistent.
- Page images: the reasoning is three pages, the questions are answered on page 1, and both figures are legible and match the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SETTING. 1500Z Tue 17 Mar 2026. EDT = UTC minus 4 h. Package valid 0000Z Wed to 0600Z Thu.
   - The work **agrees**
2. EVENT IN PLAIN WORDS. A shallow pool of cold, damp sea air is sliding down the coast from New England behind a 'backdoor' front. It is about 2,000 ft deep, with air near 60 F on top. It reaches Philadelphia late Tuesday evening. Low cloud follows 1-3 h later and stays through Wednesday. The low-level jet strengthens overhead on Wednesday afternoon. A line of storms and a cold front from the west clear it out on Wednesday night.
   - The work **agrees**
3. FRONT TIMES. KHVN passage 1430Z. Daytime cases in the log with a parent high of 1035 mb or more that reached KPHL (cases 5, 10, 13, 16, 21, 23): 11.3, 11.9, 10.9, 12.4, 11.6, 12.1 h; mean 11.7 h; KPHL about 0210Z. Cross-checks: HRRR 0300Z less about 1 h; NAMNEST 0500Z less about 2.5 h; ECMWF 0800Z less about 5 h. 80% range about 0030Z-0400Z. Mean log offsets from KPHL: KAVP -3.0 h (about 2310Z Tue, just before the valid period), KACY -1.4 (0045Z), KABE -1.0 (0110Z), KILG +1.0 (0310Z), KBWI +3.9 (0605Z), KMDT +4.4 (0635Z). KJST: not reached. Accept about 2 h either side at the outstations. Of 13 logged cases with a high of 1035 mb or more, 12 reached KPHL; the one miss had the high already moving away.
   - The work **agrees**
4. CEILINGS. Cloud base about 900 ft above sea level once settled (1,200 ft in the first few hours), perhaps 100-200 ft lower in drizzle. Height above field: KPHL 700-900, KILG 700-800, KACY 700-800 (300-600 or fog late Wednesday is acceptable), KBWI 600-800, KMDT 500-600, KABE 400-500, KAVP on the ground (VV001, 1/4SM FG). Log: KPHL first broken cloud 1.8 h after the shift, below 1,000 ft about 4 h after, 600-900 ft at 1200Z next day and 600-1,000 ft at 1800Z.
   - The work **agrees**
5. END OF COLD AIR. In 11 of those 12 log cases it held at KPHL until the cold front or line (2303Z-0251Z); in one a warm front lifted through at 2011Z. HRRR ends it at 1530Z, about 6-7 h too early on its record; NAMNEST at 2330Z, about 1-2 h too early. Best answer: held until the line at about 0030Z Thu. KBWI and KMDT broke out at about 1900Z-2200Z in the logged cases, so about 1930Z-2100Z here, low confidence.
   - The work **agrees**
6. TEMPERATURES (Wed, before the line). KPHL 43-46 F in the morning, high 46-52 F (up to 54 accepted). KACY and KILG similar. KABE 41-47. KAVP 37-43. No freezing rain or icing on the ground at any station: every station stays above 32 F through Wednesday, so de-icing need is small (frost is ruled out by cloud and wind). KBWI and KMDT 43-50 until the break, then near 65-74 briefly. KJST high 60-67. Tuesday evening at KPHL starts in the mid 60s. After the cold front temperatures fall to the 40s by 0600Z Thu (mid 30s at KJST).
   - The work **agrees**
7. PROBABILITY BELOW 1,000 FT OR 3 SM AT KPHL. 18/0600Z 45-75%, 1200Z about 90%, 1800Z about 85%, 2100Z about 75-80%. Ensemble count uses wind from 010-120 degrees as the sign of cold air. The ensemble's own cloud bases are too high, so counting members with base below 1,000 ft is not a valid alternative. KBWI and KMDT: about 65-80% at 1200Z, 45-65% at 1800Z. KJST 5% or less outside the storm line.
   - The work **differs, and the work is right**: Philadelphia matches. Baltimore and Harrisburg at 18Z are 72-73%, not 45-65%; all 12 similar log cases were still cold then.
8. WIND. Wind at 2,000 ft over KPHL from the profiles: about 200-205 degrees at 40 kt at 1500Z, 50 at 1800Z, 55 at 2100Z, 58 at 0000Z. Below about 1,200 ft the wind is east at about 10 kt. Shear group from about 1500Z-1800Z to the line. Shear groups at KMDT and KBWI before they break out are also right. KJST gusts 40-47 kt from about 1700Z to 2000Z. After the cold front all stations have west-northwest wind 14-18 kt gusting 25-30.
   - The work **agrees**
9. ALTERNATES. KJST only, from 0000Z to about 1930Z Wed, with gusts above 35 kt from about 1600Z. KBWI and KMDT are usable until about 0700Z-0800Z, then not until about 2000Z-2100Z, and then only until the line. KILG is usable until about 0400Z-0500Z. KACY, KABE and KAVP are not usable from the early hours of the 18th (KAVP from about the start). All return one to two hours after the line: KMDT and KBWI first, KPHL about 0130Z-0200Z, KACY last near 0300Z.
   - The work **agrees**
10. REFERENCE KPHL FORECAST (others follow the same pattern with the times above; wording may vary freely):<br>TAF KPHL 172330Z 1800/1906 22006KT P6SM FEW250<br>FM180200 04013G21KT P6SM SCT013<br>FM180400 05012KT 6SM BR BKN011<br>FM180700 06010KT 4SM BR OVC008<br>FM181200 07009KT 3SM -DZ BR OVC007<br>FM181600 09009KT 3SM BR OVC008 WS020/20045KT<br>FM182000 10008KT 3SM -DZ BR OVC006 WS020/20055KT<br>FM190030 VRB15G28KT 3SM TSRA BR OVC015CB<br>FM190145 27016G27KT P6SM BKN045<br>FM190400 29015G25KT P6SM SKC<br>REFERENCE KAVP LINE, WEDNESDAY DAYTIME: 06008KT 1/4SM FG VV001, with WS020/20050KT from about 1600Z.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. Any forecast inside the ranges above. A stated minority scenario in which KPHL breaks out between 2000Z and 2300Z is sound practice, as long as it is not the main forecast. Drizzle may be included or left out. KAVP at 200 ft and 1/2SM FG earns full marks. Where only the workbook or only the coded forecast has the right value, mark the coded forecast and deal with the mismatch under the agreement criterion.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Front timing. The station log mixes night passages (New Haven to Philadelphia in 6.8-8.2 h), daytime passages (10.9-12.4 h) and fronts that stalled. The front passed KHVN at 1430Z (observation file), so only the daytime, strong-high cases apply: 1430Z plus about 11.7 h is 0210Z. Extending the Boston-New Haven speed, or averaging all cases, brings it in several hours early; the global models bring it late or never.
- Two-outcome forecast hidden by averages. The 51-member ensemble splits near 50 F and 72 F at KPHL on Wednesday afternoon. Only 17 members had the front through KHVN at 1500Z, as observed. A professional discards or marks down the 34 that are already wrong and gets 88% and 76% instead of 39% and 29%. The NBM figure is a blend of the two outcomes.
- The best model for arrival is the worst for departure. The log shows HRRR close on arrival but clearing the cold air 6-7 h too early; NAMNEST the other way about. The 1041 mb high still over Maine at 1200Z Wednesday (chart page 3) and solid cloud over 41-43 F water support the cold air holding on.
- Cloud base is level with respect to the sea, not the ground. New England ceilings behind the front plus field elevation all come to about 900-1,100 ft above sea level (KBOS 20 ft OVC009, KMHT 266 ft OVC006, KEEN 488 ft OVC004, KORH 1,009 ft and KGDM 955 ft VV001). KAVP at 962 ft is therefore in fog. All model ceilings there are 700 ft or higher. The station elevations are in the desk manual.
- Wind that does not reach the ground. Model profiles put 50-58 kt at 2,000 ft over KPHL on Wednesday afternoon. Over a cold stable layer this is wind shear, not surface gusts. The overnight handoff and most guidance give 35-45 kt surface gusts at every station. At KJST, above and west of the cold air, the same wind does mix down.
- Storms over cold air. The evening line arrives on time everywhere, but HRRR and others give KPHL 45 kt gusts from a warm surface that will not be there. Thunder stays in, damaging wind does not.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | KPHL forecast shifts from southwest to northeast wind at the right hour Tuesday night. | In the KPHL forecast the wind goes from about 200-240 degrees to about 010-080 degrees between 0030Z and 0400Z on the 18th (best estimate 0200Z, 10 PM EDT), with a temperature fall in the workbook at the same time. The reasoning supports it with the daytime cases in the log, or corrected HRRR/NAMNEST timing, or both. |
| c2 | 5 | Low cloud reaches KPHL after the wind shift, in steps, not at the same minute. | KPHL stays at or above 2,000 ft (or has only FEW/SCT low cloud) for about 1 to 3 hours after the wind shift, then has a broken or overcast low ceiling, then drops below 1,000 ft about 3 to 6 hours after the shift (roughly 0500Z-0900Z). |
| c3 | 12 | KPHL stays in the cold, low-cloud air all Wednesday until the evening storm line. | KPHL carries a ceiling below 1,000 ft (a brief rise to 1,000-1,200 ft at midday is acceptable) and a northeast to southeast wind from Wednesday morning until at least 2200Z, with clearing tied to the line or cold front near 0030Z-0200Z. Wednesday high before the line is 54 F or lower. The low 70s in HRRR, GFS and ECMWF and the NBM 68-71 F are explicitly rejected with a reason. |
| c4 | 12 | Ceilings account for field elevation: KAVP is in the cloud, KABE is lower than KPHL. | KAVP (962 ft) is forecast at 300 ft or lower, or VV001-VV003, with visibility 1/2 SM or less, for most of Wednesday from about 0600Z until after 2100Z; and KABE (393 ft) is 400-600 ft, lower than KPHL by 200-400 ft. The reasoning says cloud base is near 900 ft above sea level, as Worcester (KORH, 1,009 ft) and Gardner (KGDM, 955 ft) fog and the New England ceilings show. |
| c5 | 11 | Wednesday wind at cold-air stations is coded as wind shear aloft, not as strong surface gusts. | KPHL, KILG, KACY and KABE (KAVP too, ideally) carry a low-level wind shear group from about 1500Z-1800Z Wednesday until the line, at or just below 2,000 ft, from 190-210 degrees at 45-60 kt (for example WS020/20055KT). Surface wind there stays light, about 6-14 kt with gusts under 25 kt, until the line. No shear group appears at KJST in its gusty south wind. |
| c6 | 6 | KJST is the one station that stays warm and the only dependable Wednesday alternate, with strong wind. | KJST keeps a south to southwest wind, no low cloud and a high of 60-67 F, with surface gusts of 35-47 kt from about 1600Z-1800Z until the line near 2000Z. The first page names it as the only station holding 2,000 ft / 3 SM through Wednesday daylight up to the line, and warns that the gusts bring ramp limits. |
| c7 | 10 | Odds of low ceiling at KPHL are high and rest on how models match the observed front. | Workbook gives KPHL 80-97% at 18/1200Z and 75-95% at 18/1800Z. Reasoning says the two model camps must not be averaged and that members still showing a south wind at KHVN at 1500Z are already wrong, since the front passed KHVN at 1430Z. Of 51 ECMWF members, 17 had the front through; 15 of those 17 have the cold air at KPHL at 1200Z and 13 at 1800Z, against 20 and 15 of all 51. |
| c8 | 6 | Model preference changes with the phase of the event instead of one model being best throughout. | The reasoning says the HRRR is the better guide to arrival (current version about 1 hour late) but clears the cold air about 6-7 hours too early, while the NAMNEST is later on arrival (about 2.5 hours) and the better guide to how long the cold air lasts (about 1-2 hours early). The forecast follows this. |
| c9 | 7 | Evening storm line is timed at each station and its surface wind depends on the cold air. | Line reaches KJST about 2000Z, KMDT 2215Z, KBWI 2315Z, KABE and KILG near 0000Z, KPHL 0030Z, KACY 0130Z (each within about 1 hour). Thunder is kept at KPHL and KACY but peak gusts there with the line are under 35 kt, because the storms pass over the cold layer; KMDT, KBWI and KJST, if in the warm air, have 40-50 kt. The reason is stated. |
| c10 | 7 | KBWI and KMDT go low by morning, break out late in the day, and are marked least certain. | Both have the front about 0500Z-0800Z, ceilings below 1,000 ft by about 1000Z, and a break to gusty south wind (30-40 kt) between 1830Z and 2200Z. They are identified as the stations where the forecast is least certain, with lower low-ceiling probability at 1800Z than KPHL. The first page warns that neither can be counted on as an alternate before the break. |
| c11 | 5 | All eight coded forecasts obey United States aerodrome forecast coding practice. | No more than one slip across the eight. Check: header with issue time and 1800/1906; FM groups with six digits; every group with visibility 6 SM or less has a weather or obscuration code; BR for 5/8 to 6 SM, FG below 5/8 SM; CB the only cloud type named; TEMPO for 4 hours or less; only PROB30, and not before 0900Z on the 18th; shear written WShhh/dddffKT at the end of the group. |
| c12 | 4 | Coded forecasts, workbook and reasoning agree with each other. | Spot-check KPHL, KAVP and KBWI at 18/0600Z, 1200Z, 1800Z and 19/0000Z. Wind, ceiling and visibility in the Hourly sheet match the coded group in force at all 12 points, and the hours in the Station summary sheet and on page one match too. All 248 hourly rows are filled. |
| c13 | 4 | First page gives observable signs, with places and hours tonight, that would change the forecast. | Names at least two specific checks with a station and a UTC or local hour, such as the wind shift at KJFK or KEWR through the afternoon and early evening and at KTTN by about 0100Z-0200Z; says what a miss would mean (for example, still south at KTTN at 0400Z means the warm, fair outcome is back in play). |

Fatal mistakes:

- KPHL is forecast to stay in the warm air, or to be back at or above 2,000 ft with a south wind, through most of Wednesday daytime. This reverses the schedule decision.
- Coded forecasts for KPHL are missing, or the valid period is wrong (Eastern time used as UTC), so that every event is hours off.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
