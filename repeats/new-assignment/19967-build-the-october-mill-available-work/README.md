# Build the October mill available-work balance

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 19967 of [Industrial Ecologists](../../../jobs/19-science/19-2041.03-industrial-ecologists/README.md)

> **O\*NET task:** Conduct analyses to determine the maximum amount of work that can be accomplished for a given amount of energy in a system, such as industrial production systems and waste treatment systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/19-science/19-2041.03-industrial-ecologists/19967-everyday-build-the-january-plant-exergy-balance/README.md).

| What was asked | Work out how much useful work a paper mill got from its October boiler gas, where the rest was lost, and what its turbine could have added. |
|:---|:---|
| Employer (invented) | Penn Treaty Packaging Corporation, Port Richmond Mill, Philadelphia, PA |
| To hand over | Excel workbook with a one-page front sheet and chart |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ebony Hill  
> **To:** Ama Soto  
> **Date:** Tuesday, November 10, 2026  
> **Subject:** Port Richmond October available-work balance
>
> Hi Ama,
>
> Hope the new desk is working out! Port Richmond is next in line for the RE-14 balance, and I'd love for you to take October.
>
> Joseph Welch has the mill review on Thursday the 19th. He asked me, more or less, "how much work is actually in the gas we buy, how much do we get out of it, and where does the rest go?" Which is a pretty good description of RE-14, so let's just give him that. I'd need it by end of day Monday the 16th so I can read it on the train.
>
> What I'm after is one Excel workbook, set up the way RE-14 lays out. Joseph will only ever see the front sheet, so please make that readable for someone who runs a mill and doesn't do this for a living. Denise will go through the rest of it line by line, you know how she is.
>
> Oh, and the pressure reducing stations. Keith and Joseph have been going back and forth about PRV-2 since summer. Please give the full number for what the turbine could have made from that steam. I know Keith keeps some on there on purpose, and that's fine, just say so next to it. Keep the two days the turbine was down separate so nobody takes them for a normal week.
>
> No project recommendations this time. Frances's group picks that up once they have the numbers.
>
> Everything is in the folder: Keith's export and his email, the one-line, the gas quality statement, the steam tables and RE-14 itself. Read Keith's email first.
>
> Thanks so much!  
> Ebony

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ES-203\_Steam\_Properties\_US.xlsx](inputs/ES-203_Steam_Properties_US.xlsx) · Excel workbook, 37 KB
- [Gas\_Quality\_Statement\_2026-10.pdf](inputs/Gas_Quality_Statement_2026-10.pdf) · PDF, 3 KB
- [PRM-PH-0012\_Steam\_One-Line\_RevF.pdf](inputs/PRM-PH-0012_Steam_One-Line_RevF.pdf) · PDF, 46 KB
- [PRM\_Powerhouse\_DailyAvg\_2026-10.xlsx](inputs/PRM_Powerhouse_DailyAvg_2026-10.xlsx) · Excel workbook, 17 KB
- [RE-14\_Available-Work\_Accounting\_rev3.docx](inputs/RE-14_Available-Work_Accounting_rev3.docx) · Word document, 40 KB
- [RE\_October\_powerhouse\_data\_for\_RE-14.eml](inputs/RE_October_powerhouse_data_for_RE-14.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Port\_Richmond\_RE-14\_Available\_Work\_2026-10.xlsx](output/Port_Richmond_RE-14_Available_Work_2026-10.xlsx) · Excel workbook, 202 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Hi Ebony,
>
> The Port Richmond October workbook is ready. The front sheet is Joseph's and prints on one letter page. The sheets behind it are for Denise, with live formulas throughout.
>
> **Joseph's three questions**
> - **How much work is in the gas?** 99,935 MMBtu for the month, the same as about 39,400 kW around the clock.
> - **How much do we get out?** About 21% of everything that went in: 7% as electricity and 14% as useful heat.
> - **Where does the rest go?** The boilers take 60% and the steam users 10%. The other 8% or so is spread over the turbine, the reducing stations, the stack and smaller items.
>
> He may stop at the 60%. It doesn't mean the boilers are running badly: they put about 82% of the gas's heat into steam, which is normal. Most of that 60% is the cost of turning a flame into 700 °F steam, and the front sheet says so.
>
> **PRV-2**
>
> | | Steam through PRV-2 | Most work given up | TG-1 could have made | 50# header then short |
> |---|---|---|---|---|
> | 29 days turbine running | 8.3 klb/h | 356 kW | **333 kW (232 MWh)** | 1.2 klb/h |
> | Oct 20 and 21, turbine down | 70.9 klb/h | 3,023 kW | **2,894 kW (139 MWh)** | 10.9 klb/h |
>
> - **Keith's steam:** The 333 kW is the full number, with nothing taken off for the roughly 8 klb/h he keeps on PRV-2. His reason is printed under the table.
> - **Turbine limit:** On Oct 7, 14 and 30, TG-1 didn't have room for all of the PRV-2 steam under its 85 klb/h rating, so RE-14 caps it. Without the cap, the figure would be 340 kW.
> - **Header shortage:** Quote the kW together with the shortage. RE-14 counts the power before anyone makes up the missing steam.
>
> **For Denise**
> - **Filled data:** I filled three readings the way Keith said: building heat on Oct 5 and 6, and No. 4 stack O2 on Oct 15. Blowdown is his 2.5% estimate, since it isn't metered.
> - **My choices:** Where RE-14 is silent, my choices are listed on the Notes sheet. The main one is using the 50# header pressure for the turbine exhaust, because there's no gauge there.
> - **Over nameplate:** On Oct 7 the RE-14 method puts TG-1 about 27 kW over its 3,500 kW nameplate. I left it because RE-14 limits only steam flow, and it's worth less than 1 MWh.
> - **Checks:** The header meters agree within 1% for the month. I also ran the balance separately outside the workbook, and the results match.
>
> There are no project recommendations in it.
>
> The file is `output/Port_Richmond_RE-14_Available_Work_2026-10.xlsx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures trace back to the mill's data and follow the company procedure. The front page answers the manager's three questions plainly. A note slightly overstates which front-page figures update themselves, but every October figure is right.
- **Nothing** (counts). The front page answers the mill manager's three questions plainly, the sums follow the company procedure and tie to the received data, and choices are explained. The slightly overstated "live link" note changes no number or decision.
- **Nothing**. The front page answers the mill manager's three questions plainly, the figures follow the company procedure and add up, and the two shutdown days are separate. The only fault, an overstated note about live links, changes no October number.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The reviewer notes say every number on the front sheet is a live link. Some figures in its text, such as the 2.5% blowdown rate and the dates, are typed in and would not update. All are correct for October. *(wording)*

The verdict: The workbook answers the mill manager's three questions correctly on one readable page, and its balance and turbine figures hold up when checked against the source files. The only flaw is a reviewer note that overstates how much of the front sheet updates automatically.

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
| What it does best | It answers Joseph's three questions in plain words up front, backed by a fully live, day-by-day calculation that Denise can trace and check. | It answers the mill manager's three questions in plain words on one page, backed by a correct, fully traceable daily calculation. | It answers the mill manager's three questions in plain words on one page, backed by a fully live, checked calculation. |
| What holds it back | The bottom of the front sheet is dense small print, and the turbine and header-shortage notes are hard going for a mill manager. | The bottom of the front page is dense small print, and a few figures in its text are typed rather than linked. | The front sheet is dense, with small print and technical footnotes under the reducing-station tables that a mill manager may struggle with. |
| Why this grade | It follows the company procedure closely, gets the numbers right, keeps the two turbine-down days separate and explains PRV-2 fairly. Its independent data checks go beyond what most professionals would include. The only confirmed slip is harmless. | The numbers are right and the company procedure is followed closely. The disputed valve gets its full figure with the reason beside it, and the outage days are kept separate. Independent checks go beyond what most professionals would include. | It follows the company procedure line by line, gives the full PRV-2 figure with Keith's reason beside it, and separates the two outage days. Independent checks support the numbers, and the only slip found is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole RE-14 balance independently from Keith's export, ES-203 and the gas statement. Every line matched except stack: 1,312 vs 1,321 MMBtu, a 0.65% gap from how argon in air is treated, offset in the boiler line. This is not an error.
- PRV-2 turbine case: I get 333.4 kW and 232.1 MWh over 29 running days, and 2,894 kW and 138.9 MWh over the 2 down days. The workbook matches, including the 85 klb/h cap on 10/07, 10/14 and 10/30.
- TG-1 efficiencies: I get 69.5% isentropic and 94.7% mechanical-electrical. Both match.
- 50# header shortage: 1.25 klb/h running and 10.9 klb/h down. The running figure scales spray water on the capped days, as the Notes disclose.
- Data as received: the Daily, Tags and four ES-203 sheets were compared cell by cell with inputs/, with zero differences.
- Data fills: FT-503 on 10/05 and 10/06 (1.73 klb/h) and AT-342 on 10/15 (4.315%) follow Keith's email and are highlighted yellow.
- Formula consistency: rows 7 to 37 on all seven daily sheets follow one pattern, except for the three fills and the two 'down' cells. There are no error values.
- RE-14 conventions (reference state, 1.04 x LHV, use temperatures, direct injection, condensate split, blowdown at 650 psig, spray takeoff): all applied correctly.
- Closure: useful, destroyed and lost sum to 100,666 MMBtu in. Chart shares add to 100% and match the table.
- Front text claims (21%, 7% and 14%, 60%, 10%, 8%, 82% boiler efficiency, 106,600 MMBtu gross heat): all reproduced.
- Notes and Checks claims (2.3% largest 50# header miss on 10/18, 7.3 to 9.6 klb/h PRV-2 range, about 27 kW over nameplate on 10/07): all correct.
- Front sheet rendered: it fits one letter page, is legible, and carries the balance, chart and reducing-station results. It gives no project recommendations. Down days are kept separate and Keith's reason for PRV-2 is stated beside the figure.

Inspector 2:

- Data as received: all cells on Rcvd\_Daily, Rcvd\_Tags and the four ES-203 tables match inputs/ exactly, 0 differences
- Independent Python rebuild from the raw export and ES-203: gas 99,935 MMBtu, PRV-1 503/484 kW, PRV-2 356/3,023 kW, TG-1 could have made 333/2,894 kW and header short 1.25 klb/h (running days) all match
- TG-1 efficiencies (69.5% isentropic, 94.7% mechanical-electrical), both turbine lines and all six useful-heat lines match the rebuild
- Formula tracing: daily formulas are consistent on rows 7 to 37; the only exceptions are the three documented fills and the two turbine-down days
- Full recalculation in LibreOffice: no value changed and no error cells
- RE-14 conventions checked: 1.04 x LHV, 60 °F reference, use temperatures, blowdown at 650 psig, condensate split, flow limit day by day, turbine-down days kept separate. All followed
- Stack gas: traced the combustion and dry-O2 formulas by reading and hand-checked one day's No. 3 flue gas flow. Correct
- Rated-flow limit: binds on 10/07, 10/14 and 10/30, as stated
- Meter closure: the largest 50# header daily gap is 2.3% on 10/18, as stated
- Keith's email items: the fills, the 2.5% blowdown, the 8 klb/h held on PRV-2 and the Oct 20 and 21 outage are all handled and disclosed
- Front sheet: prints on one letter page with the balance, chart and reducing-station results; text is readable, chart values match the tables, and there are no project recommendations

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Work potential going in is about 100,665 MMBtu for October (39,650 kW average over 744 h): gas 99,935 MMBtu (102,926 MSCF x 933.6 Btu/scf LHV x 1.04) plus 730 MMBtu of electricity to feed pumps and FD fans.
   - The work **agrees**
2. Useful work is about 21,300 MMBtu (8,390 kW average), or 21.2% of what went in: gross electricity 7,115 MMBtu (2,085 MWh, 7.1%) plus process heat at use temperature 14,180 MMBtu (14.1%). By user, process heat is PM1 4,036, PM2 5,655, coater 2,847, building 35, disperser 988 and starch 623 MMBtu.
   - The work **agrees**
3. The boilers (combustion, heat transfer and shell) are by far the largest loss: about 60,550 MMBtu, 23,850 kW average, 60% of the input. This is fuel plus fans plus feedwater exergy, less steam, blowdown and stack. Stack is about 1,316 MMBtu (1.3%) and blowdown about 252 MMBtu (0.25%).
   - The work **agrees**
4. Other losses, in MMBtu: steam users 10,480 (PM1 3,181, PM2 4,458, coater 1,110, building 601, disperser 814, starch 314), turbine steam path 2,236, PRV-2 1,340, PRV-1 1,274, deaerator and feed pumps 1,089, headers and unaccounted about 427, turbine-generator mechanical and electrical 401. With boilers, stack, blowdown and useful work these sum to the input.
   - The work **agrees**
5. TG-1 October performance from daily throttle and exhaust readings on the 29 running days: isentropic efficiency about 69.5%, mechanical-electrical efficiency about 94.7%.
   - The work **agrees**
6. Maximum work given up at the reducing stations: PRV-1 about 1,274 MMBtu (502 kW over 744 h). PRV-2 about 1,340 MMBtu in total, split as 845 MMBtu (356 kW average) over the 29 days TG-1 ran and 495 MMBtu (3,020 kW average) over October 20 and 21.
   - The work **agrees**
7. On the 29 running days TG-1 could have made about 333 kW more on average (about 232 MWh) from the PRV-2 inlet steam with boiler steam unchanged. The 85 klb/h rated throttle flow limits it on 3 days (October 7, 14 and 30). The 50 psig header would be short about 1.25 klb/h, which is the spray water no longer added.
   - The work **agrees**
8. On October 20 and 21, reported separately, TG-1 would have made about 2,890 kW average (about 139 MWh) from the roughly 71 klb/h that went through PRV-2. The header would be short about 10.9 klb/h.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
