# Report on a town-wide substation outage

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › demanding assignment for O\*NET task 1363

> **O\*NET task:** Compile data and write reports regarding existing or potential electrical engineering studies or projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze relay records from a city substation outage and write an engineering report explaining each trip, the transformer's condition and what to do next. |
|:---|:---|
| Employer (invented) | Granary Row Power Engineering, Salt Lake City, UT (client: Clover Bench City Power) |
| To hand over | Word engineering report with a plain-language first page and plots |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 44) |
| Left for a person after the AI | **36 minutes**, so 98.6% of a person's time is saved (three judges: 20 minutes, 36 minutes, 45 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Malia Ortiz, Superintendent, Clover Bench City Power  
> **To:** Alexis Garrett, Granary Row Power Engineering, Salt Lake City (agarrett@granaryrowpower.com)  
> **Cc:** Daniel Wood (dwood@granaryrowpower.com)  
> **Date:** Thursday, April 16, 2026  
> **Subject:** Report on our March 14 outage
>
> Hi Alexis,
>
> Thank you so much for taking this on. Daniel said you were the right person for it, and after the month we've had that was a relief to hear.
>
> As you know, we lost the whole town on the night of March 14. Feeder 3 faulted in the wind, the West Bench transformer tripped on differential, and it tripped again when we tried to put it back. Alexander and Christine did great work in awful weather and everything has run without a hiccup since. William Weber, our relay contractor, thinks both transformer trips were nuisance trips, and he's set to load new settings on April 28.
>
> I'd love one engineering report, in Word, that I can give to our city manager, Ingrid Payne, and to Folake Kim at Sevier Plateau. Ingrid isn't technical, so please make the first page something she can read by itself and take to council on the 28th. Folake will read every line of the rest, so show her the evidence, with plots. Her letter is attached and I'd like your report to be our answer to it.
>
> What we need to know:
>
> 1. What happened that night, in order, on one clock, and how long each feeder was out.
> 2. Did each relay do the right thing each time it operated, and what caused each trip?
> 3. Is the transformer fit to stay in service? The oil lab's report gave me a bad night.
> 4. Should William load his settings? If not, what should go in?
> 5. Where should Alexander look on Feeder 3? He has walked it twice and found nothing.
> 6. What should we do now, in what order, and who does it?
>
> Attached are the relay event files and downloads, our one-line, Christine's equipment and line data, the station log, William's memo, the oil report and Folake's letter. That's everything we have. If something can't be settled from it, just say so and tell us how to settle it.
>
> Could you get it to me by Thursday, April 23? I'll bring cinnamon rolls next time I'm up your way.
>
> Warmly,  
> Malia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Desert\_Peak\_oil\_report\_26-0417.pdf](inputs/Desert_Peak_oil_report_26-0417.pdf) · PDF, 36 KB
- [FDR3\_event\_0217.csv](inputs/FDR3_event_0217.csv) · CSV table, 15 KB
- [FDR3\_event\_0219.csv](inputs/FDR3_event_0219.csv) · CSV table, 22 KB
- [FDR3\_terminal\_capture.txt](inputs/FDR3_terminal_capture.txt) · text, 4 KB
- [Sevier\_Plateau\_letter\_2026-03-30.pdf](inputs/Sevier_Plateau_letter_2026-03-30.pdf) · PDF, 35 KB
- [T1\_87T\_event\_10042.csv](inputs/T1_87T_event_10042.csv) · CSV table, 28 KB
- [T1\_87T\_event\_10043.csv](inputs/T1_87T_event_10043.csv) · CSV table, 25 KB
- [T1\_87T\_terminal\_capture.txt](inputs/T1_87T_terminal_capture.txt) · text, 6 KB
- [Timp\_Ridge\_memo\_2026-03-24.pdf](inputs/Timp_Ridge_memo_2026-03-24.pdf) · PDF, 35 KB
- [WB-E-101\_one\_line\_rev\_F.pdf](inputs/WB-E-101_one_line_rev_F.pdf) · PDF, 44 KB
- [West\_Bench\_equipment\_and\_FDR3\_data.xlsx](inputs/West_Bench_equipment_and_FDR3_data.xlsx) · Excel workbook, 64 KB
- [West\_Bench\_log\_2026-03-12\_to\_04-08.docx](inputs/West_Bench_log_2026-03-12_to_04-08.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [West\_Bench\_March\_14\_Outage\_Report.docx](output/West_Bench_March_14_Outage_Report.docx) · Word document, 1.2 MB

West\_Bench\_March\_14\_Outage\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="West_Bench_March_14_Outage_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="West_Bench_March_14_Outage_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Malia,
>
> The report is done: 13 pages in Word. Page 1 stands alone for Ingrid and council, and Section 7 answers Folake's three questions.
>
> **Please do one thing today, before you read the rest.** Trip switch TS-1 was opened at 2:49 a.m. on March 15 to get the town back on. Christine's April 3 inspection still shows it open, and nothing in the records shows it closed since. While it's open, the West Bench transformer has no differential or high-side overcurrent trip. A repeat of March 14 could also take out Mill Race and Joseph Siding. Closing it takes a few minutes and no outage; the steps are on page 2. Please also call Folake to tell her.
>
> Your six questions:
>
> 1. **What happened:** Feeder 3 faulted at 11:12 p.m. On its third try, the X3 surge arrester on the transformer failed, or the bushing beside it flashed over. Feeders 1, 2 and 4 were out about 4 hours, and Feeder 3 was out 7 h 50 min.
> 2. **The relays:** Feeder 3's relay was right every time. The first transformer trip was also right, because there was a real fault at X3. The second was a false trip on start-up surge.
> 3. **The transformer:** It is fit to stay in service once TS-1 is closed. The lab's alarm came from the tap changer's separate oil, where acetylene is normal. The main tank oil is clean and unchanged.
> 4. **William's settings:** Don't load them. Replayed against the event record, they would still have tripped at 2:21 a.m. Keep his April 28 visit, but change only two protection settings, plus the clock. The change has a cost, explained in Section 4.
> 5. **Feeder 3:** Look from pole P3-28 to P3-33, starting at P3-30. The relay reads short on this line, so Alexander's patrols stopped just before the likely spot.
> 6. **What next:** Section 6 lists nine actions with names and dates. The names and dates are my proposals, so please adjust them.
>
> Before this goes further:
>
> - **Signature:** The report is unsigned. It needs the engineer's review, signature and seal before it goes to Ingrid or Folake.
> - **Missing event file:** Christine needs to download event 10044 from the transformer relay. It must be checked before the new settings go in on April 28.
> - **Costs:** Nothing has been priced, and council may ask.
> - **Standards:** I cited these from general knowledge. That includes my view that these trips don't belong in Folake's PRC-004 filing, which is hers to confirm.
>
> Section 8 lists what the records can't settle and how to settle each item.
>
> The report is at `output/West_Bench_March_14_Outage_Report.docx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The findings match the records, all six questions are answered, and it catches the protection left switched off. But council would not learn the planned outage is town-wide, and one relay explanation is plainly wrong for an expert reader.
  - Tell council on page 1, and in the action list, that replacing the surge protectors blacks out the whole town, with a rough duration and a plan for public notice. (15 minutes)
  - Correct the relay table's reason why Feeder 3's phase overcurrent element stayed quiet: current was well above its setting, but the faster ground element tripped first. (5 minutes)
- **36 minutes** (counts). The diagnosis, evidence and recommendations are sound and answer all six questions. But council would approve a town-wide blackout described only as a short outage, and the outside protection engineer would catch two wrong relay statements.
  - Tell council on page 1, and in the action list, that replacing the surge protectors blacks out all 3,412 customers for several hours, with an estimated duration and public notice planned. (20 minutes)
  - Correct the backup relay's tripping times for a fault present at switch-on to about 3.6 seconds now and 2.1 after adjustment, and reword the cover it offers. (12 minutes)
  - Correct the relay table's reason Feeder 3's phase overcurrent element did not trip: current was well above its threshold, but the faster ground element acted first. (4 minutes)
- **45 minutes**. The findings, evidence and recommendations are sound and answer all six questions. But council would be misled about a town-wide blackout, and two relay statements are wrong in a report the neighboring utility's engineer will read closely.
  - Tell council on page 1 that replacing the surge protectors blacks out all 3,412 customers for hours, and add an estimated duration and public notice to the action list. (20 minutes)
  - Correct the backup relay's times for a fault present at switch-on to about 3.6 seconds now and 2.1 after adjustment, and reword how well it covers that gap. (20 minutes)
  - Correct the relay table: Feeder 3's phase overcurrent element was above its pickup but time-delayed, and the ground element tripped first. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page 1 tells council the surge protectors will be replaced in "a short planned outage". It never says this blacks out all 3,412 customers, since the town has one transformer. The tests listed would take hours, and no duration or public notice is planned. *(missing)*
2. The relay table says Feeder 3's phase overcurrent element stayed quiet because current was "below pickup". The fault was about 2,319 A against a 600 A pickup. It did not trip because it is time-delayed and the ground element acted first. *(fact or figure)*

Slips that would do no harm:

1. The backup relay is offered as cover for a fault present when the transformer is switched on, at 2.6 seconds now and 1.6 after adjustment. Those times include Feeder 3's current. For that fault alone they are about 3.6 and 2.1 seconds. *(fact or figure)*

The verdict: A strong, well-evidenced report: it gets the timeline, both trip causes, the relay settings, the search area and the urgent open switch right. Its main flaw is not telling council that the planned repair outage will black out the whole town.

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
| What it does best | It proves the first transformer trip was a real fault, and spots that the transformer's main protection is still switched off. | It proves the first trip was a real arrester fault and catches that the transformer's main protection has been switched off since March 15. | It finds the transformer's protection still switched off and proves, from three relays on one clock, that the first trip was a real fault. |
| What holds it back | Page 1 promises council a "short planned outage" without saying it blacks out the whole town or for how long. | Page 1 tells council the arrester work needs a "short planned outage" without saying it blacks out the whole town, possibly for hours. | Page 1 tells council only of a "short planned outage", not that replacing the surge protectors would black out the whole town, possibly for hours. |
| Why this grade | It answers all six questions correctly with strong evidence, catches a live safety gap and stops the wrong settings being loaded. The understated outage and one wrong relay explanation are easily fixed and change no main conclusion. | It answers all six questions with solid evidence, corrects the contractor's wrong diagnosis and settings, and finds the disabled protection. The understated town-wide outage and one wrong relay explanation are easily fixed and change no main conclusion. | It answers all six questions with evidence, corrects the contractor's wrong diagnosis, and catches a live safety gap. The understated town-wide outage and one wrong relay explanation are easily fixed and change no main conclusion. |

<details>
<summary>1 report that did not hold when checked</summary>

- The report says an open C-phase lead 'would show about 0.3 x TAP of operate current'. The right figure is about 0.2 x TAP, up to about 0.25 with the existing CT error. The 1/sqrt(3) in the relay's winding 2 compensation was left out. The 0.3 figure equals the relay's 0.30 pickup and wrongly suggests an open lead could reach it.
  - Dropped: Replaying event 10042 with ICW2 zeroed gives about 0.21 and 0.26 x TAP, briefly 0.34. "About 0.3" is fair rounding, and the conclusion holds.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- One clock: the five 51H/Sevier pickup pairs give 15.627 to 15.639 s plus 1 h. The T1 trip falls on shot 3. All timeline entries I converted agree.
- Outage durations, customer-hours (about 16,070) and the 283 min average recomputed: correct.
- Event 10042 replayed with a one-cycle Fourier filter and the relay's printed equations: elements 2 and 3 reach about 3.3 x TAP, 833 A remains on B and C after 52-M opens, and C-phase bus voltage falls to 0.15 kV. The X3 in-zone fault is confirmed.
- CT saturation: peak operate current 0.19 x TAP and 57% of trip level, as stated.
- Event 10043 replayed: second harmonic lows are about 10%, 13% and 22% on elements 1-3 as reported. The present and memo settings trip; IHBL=N with PCT2=15 holds.
- 72 fault-during-inrush cases re-simulated: about 70, 68 and 20 trips. This matches the report's table.
- Feeder 3 location solved section by section: 1.70 mi with 0.46 ohm fault resistance, and the simple reactance method returns 1.38. Pole range, distances and conversion readings are correct.
- Open ICW2 lead simulated: 0.20 to 0.25 x TAP, not about 0.3.
- 51H curve times: 2.6 s and 1.6 s are right at 952 A. At the 833 A X3-only current they are 3.6 s and 2.1 s.
- Oil figures, gas ratios, tap changer rate and the August 22 date recomputed: correct. The main tank and LTC readings are right.
- TS-1 pole functions and status checked against the one-line, log and April 3 inspection: correct.
- All six of Malia's questions and Folake's three are answered. All 13 page images and 5 figures are legible and match the text.
- Searched the report for any statement of who loses power in the planned T1 outage: none found.

Inspector 2:

- Put all relays on one clock: T1 51H pickups against Sevier records give 1 h + 15.627 to 15.639 s, so the first 87R trip is at 23:12:20.05 on shot 3. Matches the report.
- Outage durations, customer-hours and average: 3 h 58, 4 h 2, 4 h 7, 7 h 50, about 16,070 customer-hours and 283 min. Match.
- Replayed event 10042 with a one-cycle Fourier filter and the printed relay equations: elements 2 and 3 operate at 3.3 x TAP, and 833 A remains on B and C after 52-M opens. An in-zone C-phase fault is confirmed.
- CT saturation effect: peak 0.19 x TAP, 57% of trip level at most. Matches.
- Replayed event 10043: second-harmonic minimums are 12.9%, 10.1% and 22.9%. The memo settings still trip at the same moment and the recommended settings hold. Matches.
- Fault-during-inrush simulation, 72 cases: I got 70 / 69 / 21 against the report's 70 / 68 / 20. Consistent.
- Fault location solved section by section: 1.70 mi with about 0.46 ohm fault resistance. The relay's uniform-line method gives 1.38. Pole range P3-28 to P3-33 and the conversion figures check.
- 51H time at 955 A is 2.6 s at TD 3.00 and 1.6 s at TD 1.8. Feeder 3 51G curve time is 0.15 s. Match.
- Feeder 3 51P pickup against recorded fault current: the report's 'below pickup' is wrong.
- Oil report figures, tap changer rate (26 a day, 150,000 around Aug 22), TS-1 status and one-line functions agree with inputs.
- Weekdays and dates, the Sevier table, and the three answers Folake asked for are all present and correct.
- Looked at 12 of the 13 page images, covering all five figures: legible and consistent with the text.
- Checked the planned T1 outage against the one-line and the action list: its town-wide effect is not stated.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TIMELINE (MDT). Feeder 3 relay and Sevier Plateau clocks agree (UTC minus 6 h). T1 relay runs 1 h 0 min 15.6 s slow: its three 51H pickups at 22:11:48.49, 22:11:49.13 and 22:12:04.27 match Feeder 3 shots. Shot 1 fault starts 23:12:04.12, breaker clears 04.19. Reclose onto fault 04.75, clears 04.82. Third shot 19.89. C-phase in-zone fault starts about 20.04. Feeder 3 trip 20.054. 87T elements 2 and 3 operate 20.058. Feeder 3 current stops about 20.11, 52-M about 20.13, 52-H about 20.16. 52-H closed 02:21:36.2, trips on inrush one cycle later. TS-1 opened about 02:49. 52-H closed 02:58:09.5; the relay operated AGAIN (event 10044, element 2) and nothing tripped because TS-1 was open. 52-M 03:06, F1 03:10, F2 03:14, F4 03:19, F3 07:02. Outage lengths: F1 3 h 58 min, F2 4 h 02 min, F4 4 h 07 min, F3 7 h 50 min. Customers 3,412, about 16,070 customer-hours (optional). Feeder 3 relay: all three trips correct. EVENT 10042, operate / restraint in x TAP, elements 1, 2, 3 (IOP = |I1c + I2c|, IRT = average). Before the fault: 0.01 / 0.28. Feeder fault, first cycles: at most 0.18, 0.01, 0.19 / about 1.65, 0.34, 1.86. Feeder fault, settled: 0.05, 0.01, 0.06 / 1.51, 0.34, 1.75, about 3%, normal for the tap position. After the second fault: 0.05, 3.3, 3.3 / 1.5, 1.8, 2.6, or 3%, 181%, 126%. Once 52-M opens, elements 2 and 3 are at 200%. A filter other than a one-cycle Fourier filter may shift transient values by about 10%. 46 kV currents: A/B/C about 385/88/445 A on the feeder fault, then about 380/865/930 A, then 0/833/833 A. Low side: A 2,447 A, then C falls from about 322 A to 5 A. Feeder 3 relay: C-phase volts 7.1 kV to 0.15 kV, C current only about 10 A. Fault current at the arrester is about 5 kA for about 7 cycles, well inside transformer through-fault limits. Utility record 3 (952 A against 490 A) confirms the extra fault. Other evidence the tank is sound: 63 did not operate, main tank gases unchanged, TTR within 0.18%, winding resistance and insulation unchanged, five weeks in service. Acceptable alternative: 'in-zone fault on the low-side bushing, lead or 52-M bus, most likely the X3 arrester'. EVENT 10043 second harmonic, % of fundamental, elements 1/2/3: at trip about 13/10/23; one cycle later 16/12/26; two cycles later 18/14/28. Element 2 stays under 15% for about 59 ms after the trip. Replays: as found trips; PCT2 15 trips; the contractor's full set trips; PCT2 12 trips; PCT2 10 has no margin; IHBL = N at 15% or 20% holds. The first trip (event 10042) still trips promptly with IHBL = N. Recommended: IHBL = N, PCT2 15 (20 acceptable, with less margin), O87P 0.30, SLP1 25, SLP2 50, U87P 10 unchanged, time source or daylight setting corrected. HRSTR = Y is an acceptable alternative. The contractor was right about the daylight clock and about inrush, and a fair report says so. FEEDER 3 LOCATION. Use settled A-phase fault data, for example from event 0217 or the steady part of 0219 before the second fault: Va about 4.2 kV, Ia about 2,320 A, residual about 2,270 A. Subtract section drops until the remainder is resistive: 1.69 to 1.70 mi, about 0.45 ohm fault resistance. Uniform-line settings give 1.38 mi. P3-29 is at 1.656 mi, P3-30 at 1.707, P3-31 at 1.744. The crew walked P3-15 to P3-26. The equal point on tap 3-2 is about 0.2 mi from P3-25, ruled out because a 40T fuse would melt at 2,300 A during the 0.22 s third shot. The fault was temporary: the feeder held at 07:02. ACTIONS. (1) Today: verify outputs open, 86T reset, MET DIF near 0.01, then close TS-1 (Christine Young). (2) Hold the April 28 load of the proposed set; William Weber loads the corrected settings instead and tests them. If T1 is de-energized before then, change the settings first. (3) Replace all three low-side silicon-carbide arresters with metal-oxide, soon, because X3 has none now and lightning season is coming; plan the same for the 46 kV set. Keep the failed arrester for examination and inspect the X3 bushing and bus. (4) Patrol P3-27 to P3-33 (Alexander Chapman). (5) Ask the lab to report the LTC against tap-changer criteria, continue main tank samples. (6) Download event 10044. (7) Reply to Folake Kim by April 30.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Protection left switched out. The log (3/15 02:49) says TS-1 was opened and one line in the 4/3 inspection table says it is still open. Only the one-line shows TS-1 carries both 87T and 51H trips. The brief says everything has run 'without a hiccup'. A professional makes this the first finding and calls the client the same day.
- Two faults that look like one. A feeder fault and an in-zone fault overlap in event 10042, and the contractor's CT saturation story is partly true (early A-phase distortion). A professional computes operate and restraint, sees the relay was stable on the feeder fault, then sees the new C-phase fault. This needs the T1 relay file, the Feeder 3 relay voltages, the one-line and the log together.
- Clock error hidden behind a clock error. Adding one hour makes the T1 trip fall 0.3 s after the first Feeder 3 shot. Matching the three 51H pickups to the three Feeder 3 shots, or using the utility's UTC times, shows another 15.6 s.
- The standard fix fails. 15% second-harmonic blocking is the usual setting, but the recorded inrush is at 10 to 13% on element 2. The fix is blocking across elements, with its trade-off stated.
- The oil report applies main-tank limits to an arcing-in-oil tap changer. The equipment sheet gives the tap changer type and says the tanks are separate. Knowing that acetylene is normal there comes from experience.
- The relay's fault distance assumes a uniform line. The feeder is cable, then 477 AAC, then 4/0, then #2, so the true distance is about 0.3 mi further, just past where the crew stopped. An A-phase tap matches electrically and is ruled out by its unblown fuse.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Report warns up front that transformer T1's differential protection has been switched out since March 15. | States on the first page or in a cover note, as the most urgent finding, that test switch TS-1 was opened at 02:49 on 3/15, was still open at the 4/3 inspection, and no record shows it reclosed. Also says this disables BOTH the 87T differential and the 51H overcurrent backup (TS-1 poles A and B on the one-line), leaving only the sudden pressure relay locally and Sevier Plateau's line relay (about 1.9 s, would drop other towns). |
| c2 | 12 | First differential trip is classed as a CORRECT operation for a real fault inside the protected zone. | Says the first 87T trip was correct: a second fault, C phase to ground, started on the transformer's 12.47 kV side between T1 and the low-side CTs about 9 cycles (150 ms) after the third Feeder 3 shot began. Shows it from event 10042: 46 kV B and C currents jump to about 865 and 930 A while low-side C current falls to near zero, and about 830 A keeps flowing on 46 kV B and C for about 3 cycles after Feeder 3 has cleared. |
| c3 | 7 | Names the X3 (C-phase) low-side arrester as the probable source, linking log, one-line and waveform. | Identifies the 1986 gapped silicon-carbide arrester on X3 as the most probable failure. Links at least three of: hanging ground lead (disconnector operated) and blackened base at 07:40; soot on X3 skirt; caller's bang and flash inside the fence; X3 = C phase; arrester sits between T1 and the bus-side CTs, so inside the zone. Calls it probable, not proven, until the arrester is examined. |
| c4 | 9 | Contractor's two CT explanations (saturation, open CT lead) are tested against the data and rejected with numbers. | Both handled. Saturation: some is visible on A phase in the first two to three cycles, but operate current peaks near 0.19 x TAP (about 11 to 12% of restraint), below the 0.30 pickup and 25% slope, and is back to about 3% long before the trip. A-phase error would show in elements 1 and 3; the relay tripped on 2 and 3. Open lead: cannot explain the 46 kV current rise or C-phase bus voltage falling from about 7.1 to 0.15 kV on the separate Feeder 3 relay (or normal C current on 4/8). |
| c5 | 7 | One-clock timeline puts the first differential trip on the THIRD Feeder 3 shot, at about 23:12:20.06 MDT. | Finds the T1 relay clock is 1 h plus about 15.6 s slow (accept 15.5 to 15.8 s), not just 1 h. Shots start at about 23:12:04.12, 04.75 and 19.89; 87T trips at about 20.06. Second trip about 02:21:36. Gives outage lengths of about F1 3 h 58 min, F2 4 h 02 min, F4 4 h 07 min, F3 7 h 50 min (within 2 min). |
| c6 | 5 | Second differential trip is classed as a misoperation on energizing inrush, not a fault. | Says the 02:21 trip was undesired (misoperation) caused by inrush with the low side open: one-sided decaying current, elements 1 and 2 under the 20% second-harmonic setting, element 3 correctly blocked, and independent blocking (IHBL = Y) let elements 1 and 2 trip alone. |
| c7 | 9 | Shows 15% second-harmonic blocking would NOT have stopped the second trip, and gives a fix that would. | Reports element 2's second harmonic at about 10 to 13% in the cycles around the trip (under 15% for about four cycles after it), so 15% still trips. Recommends cross or common blocking (IHBL = N), or harmonic restraint, because element 3 stayed at about 23% or more. Names the cost: a fault present while energizing may be blocked longer, covered by the unrestrained 87U, 51H and 63. |
| c8 | 4 | Advises against raising the differential pickup and slopes (0.50, 40%, 80%). | Says O87P 0.30, SLP1 25 and SLP2 50 should stay, because the relay rode through the Feeder 3 fault with margin, and the proposed values only reduce sensitivity to small winding faults. |
| c9 | 7 | Lab's 'Status 3' acetylene alarm is explained as normal tap-changer gas, not transformer damage. | Explains that the 1,168 ppm acetylene is in the separate tap changer (LTC) tank, whose contacts arc in oil by design, so main-tank limits (C57.104) do not apply. Notes it was already 1,085 ppm in October and ethylene is well below acetylene (ratio about 0.26). Main tank acetylene is under 0.5 ppm with no change after the event. Concludes T1 may stay in service once protection is restored. |
| c10 | 8 | Sends the Feeder 3 patrol to about 1.7 miles (poles P3-28 to P3-32), not the relay's 1.38 miles. | Calculates about 1.70 mi (accept 1.6 to 1.8) using the section-by-section impedances, and explains that the relay assumes one uniform line. Gives poles around P3-29 to P3-31 in the cottonwoods on Canal Rd, just past where the crew stopped at P3-26. Rules out the A-phase tap at P3-25 (about 0.2 mi out) because its 40T fuse did not blow. |
| c11 | 5 | Action list puts closing TS-1 first, separate from the settings change, with checks before closing. | Says to close TS-1 now, with T1 in service and no outage, without waiting for April 28. First verify trip outputs are not asserted (relay and voltage across the open blades), 86T reset, operate current near zero. New settings go in before T1 is next energized. Also lists replacing all three old low-side arresters and keeping the failed one, each action with a named person and date. |
| c12 | 4 | Answers Folake Kim's PRC-004 question: these trips are not reportable to WECC. | Says no PRC-004 submittal is needed because a radial 46 kV distribution transformer is below the 100 kV Bulk Electric System threshold. Still gives her the class of each trip: first correct, second a misoperation. |
| c13 | 5 | First page can be read alone by a city manager with no electrical background. | One page or less. In plain words it says what failed, that the first trip protected the transformer and the second was unneeded, whether the transformer is sound, what is exposed today and what is being asked. No unexplained relay terms, device numbers or setting names. |
| c14 | 6 | Plots prove the key findings and are readable by a protection engineer. | Includes, clearly labeled with units and event markers: 46 kV and low-side currents for event 10042 showing the second fault start and Feeder 3 clearing; operate current against restraint or the trip characteristic; and second harmonic by element for event 10043 against 15% and 20%. Each has a caption saying what to see. |

Fatal mistakes:

- Tells the client that the first transformer trip was a nuisance trip or misoperation, or that there was no fault at the transformer.
- Never tells the client that the transformer is running with its differential trip switched out, or says the protection is in service.
- Recommends loading the contractor's settings as proposed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
