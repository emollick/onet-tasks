# Model a five-day water main outage

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › everyday assignment for O\*NET task 16334

> **O\*NET task:** Perform hydraulic analyses of water supply systems or water distribution networks to model flow characteristics, test for pressure losses, or to identify opportunities to mitigate risks and improve operational efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run a village's water system model to show whether a main can be shut for five days, and how to operate pumps, tank and interconnect meanwhile. |
|:---|:---|
| Employer (invented) | Tri-Rivers Utility Operations, Columbus, OH |
| To hand over | PDF memo with pressure map, Excel results workbook, and EPANET model file |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 28) |
| Left for a person after the AI | **30 minutes**, so 97.9% of a person's time is saved (three judges: 25 minutes, 30 minutes, 75 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Lee, Service Director, Village of Darby Fork  
> **To:** Kelly Bennett, System Modeling Group, Tri-Rivers Utility Operations  
> **Cc:** Fatima Thibodeaux, Kyle Harper  
> **Date:** Wednesday, November 18, 2026, 12:47 PM  
> **Subject:** High St 12-inch outage, need your OK before the 24th
>
> Kelly,
>
> Between meetings so this is quick. The culvert contractor wants our 12-inch on High St out of service at Hamilton Run for five days, midnight Sunday Nov 29 through midnight Friday Dec 4. That's the main between the plant and the tank. They won't dig until I tell them the system can take it, and I'm not telling them that until you've run the model.
>
> What I need to know:
>
> 1. If we close the valves and leave everything else alone, are we OK for all five days? Who gets low pressure, does the tank keep up, do we beat up the old mains downtown?
> 2. If not, which fix do we use? Kyle has two. Either he puts both high service pumps in hand and lets them run around the clock, or we open the Little Darby interconnect at the east end and leave the pumps in auto. Run both. If neither one is quite right, tell me what is.
> 3. What fire flow will Chief Abernathy really have at his six sites? His list is in the folder.
>
> Please send:
>
> - a memo to me, PDF, that I can forward to the chief and to Ngozi Bell at the contractor. Put the answer at the top. Include the pressure map and tell Kyle what to watch that week.
> - the results workbook, Excel
> - the model file for whatever setup you recommend, .inp
>
> Folder has the model, the system map, the contractor's outage plan, Kyle's plant log with the pump, tank and interconnect info, Emma's October flow tests, the chief's list, and your outage procedure from Exhibit C of our contract. Please follow that.
>
> I need it by noon Monday the 23rd. Pre-shutdown meeting is Tuesday at 9 and then everybody's gone for Thanksgiving.
>
> Thanks, running to council finance
>
> Martha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DF-WDS-2025-R2.inp](inputs/DF-WDS-2025-R2.inp) · INP file, 18 KB
- [DF\_Flow\_Tests\_Oct2026.xlsx](inputs/DF_Flow_Tests_Oct2026.xlsx) · Excel workbook, 8 KB
- [DF\_Plant\_Log\_Nov2026.xlsx](inputs/DF_Plant_Log_Nov2026.xlsx) · Excel workbook, 22 KB
- [DF\_System\_Map\_2026.pdf](inputs/DF_System_Map_2026.pdf) · PDF, 69 KB
- [Fire\_Dept\_Needed\_Flows.docx](inputs/Fire_Dept_Needed_Flows.docx) · Word document, 37 KB
- [High\_St\_Culvert\_Water\_Outage\_Plan\_RevB.pdf](inputs/High_St_Culvert_Water_Outage_Plan_RevB.pdf) · PDF, 52 KB
- [SOP\_HYD-07\_Planned\_Outage\_Review\_Rev4.docx](inputs/SOP_HYD-07_Planned_Outage_Review_Rev4.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DF-WDS-2025-R2\_HighSt-Outage\_Recommended.inp](output/DF-WDS-2025-R2_HighSt-Outage_Recommended.inp) · INP file, 19 KB
- [DF\_HighSt\_Outage\_Memo.pdf](output/DF_HighSt_Outage_Memo.pdf) · PDF, 362 KB
- [DF\_HighSt\_Outage\_Results.xlsx](output/DF_HighSt_Outage_Results.xlsx) · Excel workbook, 61 KB

DF\_HighSt\_Outage\_Memo.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="DF_HighSt_Outage_Memo.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DF_HighSt_Outage_Memo.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Martha,
>
> The memo (4 pages), results workbook and model file for the recommended setup are ready. The outage can go ahead for all five days, but not with the system left as it is.
>
> **1. Close the valves and change nothing: no.**
> - Nobody gets low pressure. The lowest is 38 psi, on Rome Beauty Dr, against a 35 limit.
> - The tank keeps up.
> - The problem is high pressure. The second pump starts about 10:15 Monday morning, and the old mains downtown run at 111 to 115 psi for 85 of the 120 hours. The limit is 110.
>
> **2. Use the interconnect, with one change.**
> - Both pumps in hand is worse, up to 118 psi.
> - Open the interconnect, leave the pumps in auto, and have Kyle raise the lead pump's start level from 26 to 30 ft.
> - That meets every pressure, tank and agreement limit. The water costs about \$7,600.
>
> **3. Fire flow: four of the chief's six sites are fine.**
> - With one pump, High and Main is 260 gpm short and the Elementary is 160 short. Starting the second pump fixes both.
> - For 3½ to 4 hours each night the pump is off, and downtown hydrants have only about 500 gpm until it is restarted.
> - The chief needs to agree to the fire plan on page 3 in writing before Sunday night.
>
> **Before the shutdown**
> - **Wednesday the 25th:** give Little Darby its 48-hour notice. The chief should ask for both tankers the same day.
> - **Tuesday's meeting:** ask Ngozi about lab timing. Her plan takes bacteria samples Friday and reopens that midnight, but results usually take about a day.
> - **Early Monday, 12:15 to 12:45 am:** nobody cuts the main until Kyle's pressure check passes. The two small creek crossings carry everything that week, and no test has shown how they behave under that load.
> - **Hydrants:** H-26 is out of use too, not just H-61, because it feeds the temporary service line.
>
> **Two things to confirm**
> - **Model file:** I didn't have the EPANET program, so I ran this with a solver built on the same equations. It matched the October flow tests within 1.4 psi and two weeks of plant readings within 1.1 psi. Someone should still open the model file in EPANET and compare it with the workbook before Tuesday at 9.
> - **Clearwell:** Kyle needs to confirm it can supply about 41,000 gallons beyond filter output during a two-hour downtown fire. Its volume wasn't in the folder.
>
> Files are in output/:
> - DF_HighSt_Outage_Memo.pdf
> - DF_HighSt_Outage_Results.xlsx
> - DF-WDS-2025-R2_HighSt-Outage_Recommended.inp

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all three questions clearly and follows the contract procedure. I ran the model file in the standard EPANET program, and the pressures, tank levels, purchases and downtown fire flows matched. Its limits are stated openly.
- **Nothing** (counts). It answers all three questions, follows the required procedure and gives clear operating, fire and contractor instructions. I ran the model file in the standard program; its pressures, tank levels and purchased water matched the memo.
- **Nothing**. It answers all three questions clearly and follows the required procedure. I ran the supplied model file in the standard EPANET program: pressures, tank levels and the fire flows that decide the plan matched the memo.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work answers all three questions clearly, and its pressures, tank levels and main fire flows hold up when the model is re-run in standard software. The recommended setup is safe, the fire plan is practical, and no real mistakes were found.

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
| What it does best | It gives a clear conditional go-ahead backed by correct modeling, an improved interconnect setup, and a practical pressure check before the main is cut. | It gives a clear conditional go-ahead, improves on Kyle's two options, and spots the overnight gap in downtown fire flow. | It gives a clear conditional go-ahead backed by correct modeling, with an improved pump setting and a pressure check before the main is cut. |
| What holds it back | The memo is dense, and it leaves someone else to confirm the model file in EPANET before the meeting. | It was not run in EPANET itself, so the reader is asked to check the model file; the four pages are dense. | The memo is dense for its mixed readers, and it admits the model file was never opened in the standard EPANET program. |
| Why this grade | I re-ran the model file in EPANET and its pressures, tank levels and purchase volumes matched the memo. It answers all three questions up front and adds fire, pump and contractor safeguards most engineers would miss. | All three questions are answered up front, and my EPANET run of the model file matched its pressures, tank levels and interconnect flow. The pre-dig pressure check, fire plan and alarm levels go beyond what most engineers would supply. | I ran the model file in EPANET and it reproduced the reported pressures and tank levels. All three questions are answered up front, and it catches overnight fire-flow weakness and backflow that many engineers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The answers, limits and recommended setup are sound, and my own EPANET run matched the main results. But downtown firefighting depends on a second pump, and the memo doesn't say how to keep it running.
  - In the fire plan and pump instructions, tell the operator to switch the second pump to manual during a downtown fire, because automatic control can hold it off. (10 minutes)
  - Open the recommended model file in the standard EPANET program, confirm it matches the workbook, and replace the memo's statement that this check is still outstanding. (15 minutes)
- **30 minutes** (counts). The recommendation is sound, and the model file reproduced its main pressure and tank results when run in EPANET. But the fire chief and plant operator will act on this memo, and two fire instructions are incomplete.
  - In the memo's fire plan, tell the operator to switch the second pump to manual ('hand'), because automatic control shuts it off when the tank is above 29 ft. (10 minutes)
  - Warn that a big fire at Prairie Star or the High School can pull more than the agreed 250 gpm from Little Darby, and say whether to throttle the valve or get permission. (20 minutes)
- **75 minutes**. The advice, numbers and model hold up, and the model gave matching results in EPANET. But the fire instructions could leave downtown without its second pump, and they miss a likely breach of the neighbouring district's supply limit.
  - Change the downtown fire plan so the operator switches the second pump to manual before starting it, because automatic control holds it off when the tank is fairly full. (20 minutes)
  - Warn that a big fire at Prairie Star or the High School could pull more than the neighbouring district's 250 gpm limit, and say who throttles the valve or gets permission. (35 minutes)
  - Open the model file once in the standard EPANET program, compare it with the workbook, and remove the memo's note that this is still to be done. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The downtown fire plan relies on starting the second pump, but the memo says to leave both pumps in automatic. In automatic that pump is held off whenever the tank is above 29 ft, which is most of the week. The memo should say to switch it to hand. *(missing)*
2. The memo's fire flows assume the Little Darby connection stays at its 250 gpm limit, but the valve is left open. A major fire at Prairie Star or the High School would draw roughly 280 to 490 gpm. The memo gives no such warning and no throttling instruction. *(missing)*

The verdict: The modeling is accurate, and opening the interconnect with an earlier pump start is a sound fix. The fire plan needs two corrections: run the second pump in hand, and say that some fires will exceed the Little Darby limit.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds a better third operating setup, and its key pressures, tank levels and interconnect flows match when the model file is run in EPANET. | It gives a correct go-ahead with clear conditions, backed by model results that hold up when the supplied file is run in EPANET. | It gives a clear, correct go-ahead with conditions, and the model file reproduces the memo's pressures and tank levels when run in EPANET. |
| What holds it back | The fire plan never says to switch the second pump to hand, or to throttle the interconnect during a big east-side fire. | The fire plan never says to switch the second pump to hand, and the memo does not warn that eastern fires could overdraw the interconnect. | The downtown fire plan never says to switch the second pump to hand, though automatic control would hold it off at most tank levels. |
| Why this grade | All three questions are answered correctly, with a sound fix, clear alarm levels and a pressure check before the main is cut. Two fire-operation instructions are missing, but one line each at Tuesday's meeting would fix them. | The main answers are right and the model file reproduces them. It adds a pre-cut pressure check, alarm levels and failure cases many engineers would skip. The two fire-operation gaps are real but fixable with a sentence each. | The main answers are right and confirmed by rerunning the model. It catches details many would miss, such as the second unusable hydrant and lab timing. Two fire-operation instructions need adding, but they are quick fixes before Tuesday's meeting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Demand: 14-day delivery corrected for tank storage came to 843.9 kgal/day and a multiplier of 1.0233. Matches.
- October flow tests rebuilt in EPANET: all five within 1.4 psi of field. Matches the workbook.
- Submitted .inp opened and ran in EPANET for 120 h: 42.2 to 107.6 psi, tank low 28.6 ft, interconnect peak 172 gpm and 223 kgal/day. Matches the memo.
- Differences between the submitted .inp and the original are only the intended ones: P-005 and P-006 closed, P-900 open, J-150 demand moved to J-104, start level 32 ft, HSP-1 on at 30 ft, multiplier.
- All five setups and the normal system rerun independently in EPANET: pressures, tank lows, hours above 110 psi, pump run hours and interconnect volumes agree closely (run 3 interconnect peak 211 gpm against 207).
- Pump timing: HSP-2 starts about 10:15 Monday with no change; recommended HSP-1 goes off about 12:55 am Monday, then about 2:00 to 5:25. Matches.
- Fire flow at the six sites with one, two and no pumps: High and Main 1,739 and Elementary 1,340 on one pump. All match within rounding.
- Two-hour fire runs: the needed flows hold at all six sites; clearwell draw is about 39,000 to 41,000 gal. Supports the memo.
- Fire plan trigger: two pumps at 500 gpm hydrant flow give at most 107.5 psi; at 0 to 350 gpm they give 110 to 115. Supports the memo.
- What-if claims: Third St loss puts the tank below 16 ft at about hour 37; HSP-1 failure gives 298 kgal/day; crossings 20% rougher give 110 psi; check valve case gives 115 psi. All confirmed.
- Midnight pressure check: 107 psi at discharge, 102 at Village Hall, 504 gpm. Confirmed.
- Cost: about 1,114 kgal at \$6.85 is about \$7,630. Matches.
- Dates, names, hydrants (H-26 at J-104, H-61), 48-hour notice and tanker deadline checked against the inputs: correct.
- Memo is 4 pages with the answer first, pressure map, tank chart, fire table and watch levels. All SOP section 5 items are present and the page images are readable.
- Interconnect flow during fires east of the creek with V-301 simply left open: exceeds 250 gpm (see finding).

Inspector 2:

- Ran the submitted .inp in EPANET 2.2. It runs clean, and hourly tank levels match the workbook within 0.01 ft. Pressures run 42.2 to 107.6 psi, as stated.
- Rebuilt the normal, valves-closed, both-in-hand, interconnect, recommended and HSP-1-in-hand runs in EPANET. Lowest and highest pressure, tank levels, hours over 110 psi, pump times and interconnect volumes all agree.
- Recalculated demand from the plant log: 843.9 kgal/day against 630 gpm in the model, plus 10%, gives 1.0233. Correct.
- Re-ran the five October flow tests and 336 SCADA hours. The claims of 1.4 psi and 1.1 psi hold.
- Recomputed fire flow at all six sites with one, two and no pumps, with the interconnect capped at 250 gpm. All agree within about 10 gpm.
- Re-ran nearly all the what-if cases (rough crossings, crossing lost, HSP-1 failure, Little Darby grade up or down 5 ft). All agree with the workbook.
- Tested the fire plan: 350 and 500 gpm thresholds, HSP-2 start, and high pressure when it starts. The thresholds are sound, but the HSP-2 start conflicts with its auto off level.
- Tested interconnect flow during fires east of the creek with V-301 left open. It goes over 250 gpm.
- Checked cost, tanker gap volumes, flushing rate, dates, names and hydrant numbers against the inputs. All correct.
- Looked at every memo and workbook page image. The map, chart and tables are readable and match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Demand multiplier is about 1.02. Plant log Nov 4-17: 11,775 kgal pumped plus about 40 kgal drawn from storage (tank 30.6 to 27.9 ft, 50 ft dia.) over 14 days = about 844 kgal/day; divided by model average day 630 gpm (907.2 kgal/day) = 0.930; times 1.10 = 1.023.
   - The work **agrees**
2. The model passes the flow test check: all five October tests are within about 2 psi on static and residual (modeled static/residual 77.4/72.8, 83.1/76.1, 72.5/68.2, 45.0/37.1, 62.6/54.6 psi), so it is used as it stands.
   - The work **agrees**
3. Outage with controls unchanged (P-005 and P-006 closed, J-150 demand of 4 gpm moved to J-104, tank 32 ft at start): does not meet the procedure. Tank is fine (low about 20 ft, above the 16 ft reserve) and the lowest pressure is about 38 psi at J-227, but the lag pump starts about 10 am Monday and downtown pressures reach about 115 psi at J-131, over the 110 psi limit at about 10 west side junctions. Normal system highest is about 88 psi.
   - The work **agrees**
4. Both pumps in hand: tank holds (low about 29 ft, lowest pressure about 42 psi) but downtown still reaches about 115 psi, with about 11 junctions over 110 psi around the clock at low demand. Fails.
   - The work **differs, and the work is right**: EPANET gives 118.2 psi at J-131 when the tank is full, not 115; same failing conclusion.
5. Interconnect open with pumps in auto: passes everything except firm fire flow at two sites. Tank low about 25 ft, steady near 29 ft at midnight; lowest pressure about 41 psi (J-227); highest about 107.6 psi (J-131), about 2 psi under the limit; HSP-2 never called; interconnect peaks near 206 gpm (limit 250) and about 255,000 gal/day (limit 300,000), about 1.27 MG or about \$8,700 for the week. This is the recommended setup. For reference, one pump alone in hand without the interconnect drains the tank below 16 ft on day 3 and to about 6 ft by the end.
   - The work **differs, and the work is right**: Same figures for this setup, but the work raises HSP-1 start to 30 ft, which keeps the tank higher and buys less.
6. Fire flow at 20 psi, interconnect open, one pump, peak hour (multiplier 1.50), tank about 25 ft: downtown H-24 about 1,730 gpm against 2,000 (short about 270); elementary H-37 about 1,335 against 1,500 (short about 165); high school over 3,000; Maple Glen about 1,900 (governed by J-227); cold storage about 2,580; apartments over 3,000. The last four meet the need.
   - The work **differs, and the work is right**: Same two short sites; cold storage is 2,400, not 2,580, because the work holds the interconnect to 250 gpm.
7. Starting HSP-2 fixes both short sites: downtown about 2,900 gpm and elementary about 1,790 gpm. So the outage can go ahead with the interconnect open, 48 hours notice to LDRWD, and a written arrangement with the chief to start HSP-2 on a west side fire call (tankers as backup for the start-up delay). Without any change the firm figures are about 1,710 and 1,320 gpm.
   - The work **agrees**
8. Hydrants: H-61 is out of service, and H-26 is also tied up feeding the 2 inch temporary service line, so the chief should be told about both.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
