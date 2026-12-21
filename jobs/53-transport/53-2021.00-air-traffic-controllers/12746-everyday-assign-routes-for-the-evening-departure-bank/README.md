# Assign routes for the evening departure bank

[All jobs](../../../README.md) › [Transport](../../README.md) › [Air Traffic Controllers](../README.md) › everyday assignment for O\*NET task 12746

> **O\*NET task:** Analyze factors such as weather reports, fuel requirements, or maps to determine air routes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose a safe, compliant route for each of twelve cargo flights leaving Pittsburgh on a stormy evening, and check fuel and weight for each. |
|:---|:---|
| Employer (invented) | Monongahela Air Cargo, Inc., Pittsburgh, PA |
| To hand over | Excel bank route plan and one-page PDF route chart |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing; GPT-6.2 Sol: nothing; Kimi K3.1 Pro: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MONONGAHELA AIR CARGO, INC. | OCC SERVICE DESK**
>
> **Work order:** OCC-26-09173  
> **Opened:** Thu 17 Sep 2026, 1400 EDT (1800Z)  
> **Requested by:** Diana Carpenter, Manager, Evening Dispatch (d.carpenter@monongahelaaircargo.com)  
> **Assigned to:** Air Traffic Desk  
> **Required by:** Thu 17 Sep 2026, 1800 EDT (2200Z)  
> **Subject:** Route plan, PIT evening outbound bank, 17 September
>
> Please prepare the bank route plan for the twelve departures from Pittsburgh tonight, takeoff times 0005Z to 0130Z.
>
> Meteorology expects a line of storms across Ohio and Indiana during the bank, with further activity in Virginia and on the Georgia coast. ATCSCC has issued route advisories that cover some of our flights. Dispatch requires one assigned route for each flight, with release fuel and a weight check, before the releases are built. Where a flight cannot carry its planned payload on the assigned route, please state the reduction so that Aaron Smith in Load Control can act on it.
>
> Please plan to Chapter 7 of the Operations Control Manual (attached). Section 7.5 lists what the plan must contain. The candidate routes are in this afternoon's flight planning system run.
>
> **Deliverables**
>
> 1. Bank route plan, Excel workbook (.xlsx), with the route plan, candidate review, and fuel and weight sheets.
> 2. Bank chart, one landscape page (.pdf), for posting at the dispatch desks.
>
> **Attachments**
>
> - MHC_PIT_evening_bank_17SEP2026.xlsx
> - FPS_candidate_routes_260917-0418.xlsx
> - MET_convective_outlook_26-260-B.pdf
> - MET_convective_outlook_26-260-B.geojson
> - ATCSCC_advisories_17SEP2026.txt
> - TAF_NOTAM_SUA_packet_17SEP2026.txt
> - OCM_Ch7_Bank_Route_Planning_Rev12.pdf
> - chart_base_map.geojson
>
> The eight dispatchers on the evening shift will work directly from the plan. Thank you.
>
> D. Carpenter

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ATCSCC\_advisories\_17SEP2026.txt](inputs/ATCSCC_advisories_17SEP2026.txt) · text, 3 KB
- [FPS\_candidate\_routes\_260917-0418.xlsx](inputs/FPS_candidate_routes_260917-0418.xlsx) · Excel workbook, 22 KB
- [MET\_convective\_outlook\_26-260-B.geojson](inputs/MET_convective_outlook_26-260-B.geojson) · map data, 7 KB
- [MET\_convective\_outlook\_26-260-B.pdf](inputs/MET_convective_outlook_26-260-B.pdf) · PDF, 485 KB
- [MHC\_PIT\_evening\_bank\_17SEP2026.xlsx](inputs/MHC_PIT_evening_bank_17SEP2026.xlsx) · Excel workbook, 8 KB
- [OCM\_Ch7\_Bank\_Route\_Planning\_Rev12.pdf](inputs/OCM_Ch7_Bank_Route_Planning_Rev12.pdf) · PDF, 5 KB
- [TAF\_NOTAM\_SUA\_packet\_17SEP2026.txt](inputs/TAF_NOTAM_SUA_packet_17SEP2026.txt) · text, 3 KB
- [chart\_base\_map.geojson](inputs/chart_base_map.geojson) · map data, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MHC\_PIT\_bank\_chart\_17SEP2026.pdf](output/MHC_PIT_bank_chart_17SEP2026.pdf) · PDF, 177 KB
- [MHC\_PIT\_bank\_route\_plan\_17SEP2026.xlsx](output/MHC_PIT_bank_route_plan_17SEP2026.xlsx) · Excel workbook, 24 KB

MHC\_PIT\_bank\_chart\_17SEP2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MHC_PIT_bank_chart_17SEP2026.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Diana,
>
> The bank route plan (Excel) and the one-page chart (PDF) for work order OCC-26-09173 are ready. All twelve flights have an assigned route from this afternoon's run. Eleven carry their planned payload, and one needs a reduction.
>
> **Needs action**
> - **MHC914 to Norfolk, for Aaron Smith:** reduce payload by 500 lb, from 19,500 to 19,000 lb. Takeoff weight is 445 lb over the limit. The flight is bulk loaded and has 1,150 lb of priority perishables.
> - **MHC635 to St. Louis:** it must take off by 0038Z; its planned takeoff is 0010Z. Its route goes through the opening between the two western storm areas. After 0038Z no route in the run is acceptable, and the flight would need a new run.
> - **Next outlook, due 2140Z:** the evening desk should review the plan against it before the first takeoff. MHC635 depends on it most.
>
> **Assigned routes**
>
> | Flight | Dest | Route ID | Release fuel (lb) | Deciding factor |
> |---|---|---|---|---|
> | MHC611 | KORD | 611-3 | 20,800 | Required by ADVZY 066 |
> | MHC635 | KSTL | 635-2 | 18,100 | Only acceptable route |
> | MHC902 | KSYR | 902-3 | 4,100 | Stays clear of DUKE MOA |
> | MHC623 | KMSP | 623-2 | 18,700 | Required by ADVZY 066 |
> | MHC914 | KORF | 914-2 | 5,000 | Passes north of the Virginia storms |
> | MHC702 | KATL | 702-1 | 24,000 | Lowest burn |
> | MHC714 | KCLT | 714-2 | 13,500 | RNAV inoperative; only VOR route fully in service |
> | MHC728 | KMCO | 728-2 | 25,600 | Lowest burn; FL340 or above over the Georgia coast storms |
> | MHC641 | KMEM | 641-3 | 25,200 | Only acceptable route; the opening has closed by then |
> | MHC647 | KDFW | 647-3 | 24,800 | Passes south of the storms |
> | MHC803 | KEWR | 803-2 | 12,600 | Required by ADVZY 068 |
> | MHC815 | KBOS | 815-1 | 19,600 | Recommended by ADVZY 069; burn 0.5% above the lowest |
>
> MHC914, MHC702 and MHC647 carry 30 minutes of contingency fuel for thunderstorms in the destination forecast. The other nine carry 15.
>
> **For the dispatchers**
> - The reason column says which shortcuts to refuse, such as DJB direct GIJ for MHC611 and MHC623.
> - The briefing packet has no forecasts for the alternates, so alternate weather needs checking when each release is built.
> - The chart is laid out for tabloid paper. I also checked it at letter size, and it stays readable.
>
> Files are in output/:
> - MHC_PIT_bank_route_plan_17SEP2026.xlsx
> - MHC_PIT_bank_chart_17SEP2026.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every flight has the right route, fuel and weight check, and my own recalculation of storm distances agrees. The known slips are a partly hidden line, a wrong remark on an unused route and cropped panels; none changes what dispatchers do.
- **Nothing** (counts). Every flight has a usable route, fuel figure and weight check, and the one overweight flight and one tight departure deadline are flagged up front. The known slips are small and change no dispatcher's decision.
- **Nothing**. All twelve flights have a sound route, fuel figure and weight check under the company's manual, and the Norfolk payload cut is clearly stated. The small chart and wording slips change nothing a dispatcher would do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the main map, MHC714's last leg into Charlotte is almost hidden under MHC728's line. Other shared legs are drawn side by side, and this one should be too. The flight label and table still show where it goes. *(layout or craft)*
2. The candidate review says the unused Orlando route MHC728-3 goes over storm Area D. It actually passes about 10 NM to the west. It is still acceptable, because the flight is well above the storm tops. *(fact or figure)*
3. The chart note says each small storm panel shows all track flown in that hour, but the panels are cropped. The 0400Z panel shows no flights, although MHC647 is airborne until 0347Z. The missing parts are far from any storm. *(layout or craft)*

The verdict: The plan is sound and ready to use: all twelve routes, fuel figures, storm clearances and the 500 lb Norfolk payload cut check out. The only faults are small ones: one wrong note on an unused route and two drawing flaws on the chart.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every flight gets the right route, with the storm distance, conflict time and a plain instruction the dispatcher can act on. | Every flight gets the correct route with fuel, weights and a usable instruction, including the latest safe takeoff time for the St. Louis flight. | Every flight gets the correct route, fuel and weight check, with short instructions dispatchers can act on, including the St. Louis takeoff cutoff. |
| What holds it back | On the chart, MHC714's last leg into Charlotte is almost hidden under another flight's line. | The chart is dense, and one Charlotte-bound track is almost hidden beneath another flight's line. | The chart is dense, and the Charlotte flight's last leg is nearly hidden under the Orlando flight's line. |
| Why this grade | All twelve routes, the fuel figures and the one payload cut hold up. It also warns that the St. Louis flight must leave by 0038Z, which many planners would miss. The only faults are small chart and wording slips. | All twelve routes, fuel figures and the one payload cut hold up, and all 38 options are explained. It adds practical warnings dispatchers need, such as takeoff deadlines and shortcuts to refuse. The slips are cosmetic. | All twelve routes follow the manual, and the traps in the weather, airspace, equipment and advisories were caught. The one overweight flight is flagged for Load Control. The only faults are small chart and wording slips. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated storm clearances and checked routes, fuel and weights; all twelve assignments hold, as does the one payload cut. The two confirmed faults, a label on an unused route and cropped small maps, change nobody's action.
- **Nothing** (counts). All twelve assigned routes, storm distances, fuel figures and the one payload cut check out against the source files and manual. The two known faults, an unused route's note and cropped small maps, change nobody's decision.
- **Nothing**. Every assigned route, storm distance, fuel figure and weight check I recalculated held up. The payload cut and latest takeoff time are right and prominent. The two confirmed slips affect an unused route and a small side panel.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The candidate review says the unused Orlando route MHC728-3 goes "Over Area D", a storm area. The track passes about 10 nautical miles outside it, as the same row shows. The route is still acceptable because it flies well above the storm tops. *(fact or figure)*
2. The chart note says each small panel shows every track flown in that hour, but tracks beyond the frame are cut off without saying so. The 0400Z panel shows no flights, though MHC647 is airborne until 0347Z. The main map shows it in full. *(layout or craft)*

The verdict: The plan is sound and ready to use: all twelve routes, fuel figures, weight checks, storm clearances and the Norfolk payload cut hold up. Only two harmless slips remain, a wrong note on an unused route and small chart panels that crop some tracks.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every flight gets a correct, rule-compliant route with a reason dispatchers can act on, including shortcuts to refuse and a latest safe takeoff time. | Every flight gets the correct route under the manual, with correct fuel, the one payload cut, and a latest safe takeoff time for St. Louis. | Every flight gets the correct route, with fuel and weights that check, plus usable instructions such as the latest safe takeoff time for St. Louis. |
| What holds it back | The chart's small hourly storm panels cut off tracks without saying so, and one unused route is loosely described as over a storm area. | The small hourly storm panels cut off some tracks without saying so, and one unused route is loosely described as over a storm area. | The small hourly storm panels on the chart cut off tracks beyond their frames without saying so, and one unused route is loosely described. |
| Why this grade | All twelve routes, fuel loads and the one payload cut hold up. It also warns that the St. Louis flight must leave by 0038Z, which many planners would miss. The remaining slips affect no decision. | All twelve routes, fuel loads and weight checks hold up. It also warns dispatchers which shortcuts to refuse and when the St. Louis route closes, which most professionals would not work out. The known slips affect nothing in use. | All twelve routes follow the manual, the one overweight flight is caught and sized correctly, and dispatchers are told which shortcuts to refuse. The few slips are harmless, and most professionals would not add takeoff deadlines. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every track from the nav log (great circle, time interpolated) and measured distance to the outlook outline in force for all 38 candidates: acceptability and assigned route agree for all 12 flights; distances agree within about 1 NM
- DUKE MOA: only MHC902-2 enters it while active below its ceiling; 902-1, 902-3 and 803/815 routes are clear or above, as stated
- ATCSCC advisories 066, 068, 069, 071: applied to the right flights; MHC815-1 burn is 0.5% above the lowest, inside 3%
- Navigation: MHC714 RNAV inop, GSO VOR out of service; 714-2 is the only usable CONV route, as stated
- Latest takeoff times by stepping ETOT one minute at a time: MHC635 0038Z, MHC611 0107Z, MHC623 0106Z all confirmed; no other MHC635 route becomes acceptable within two hours
- Contingency minutes against each destination TAF within one hour of ETA: 30 min for MHC914, 702 and 647 only; correct
- Release fuel, zero fuel, takeoff, landing and tank checks checked against bank schedule and type data: all correct; MHC914 is 445 lb over takeoff limit, 500 lb reduction correct
- Workbook formulas traced: sheets link correctly and the required columns of OCM 7.5 are present
- Chart viewed at full size and at letter scale: all 12 tracks, fixes, storm areas with valid times and DUKE MOA are shown, labelled and readable
- message.md compared with workbook and chart: route IDs, fuel and actions agree

Inspector 2:

- Re-flew all 38 candidate routes against the outlook polygons, with great-circle tracks, interpolated times and +/-30 min outlines. Every acceptable / not acceptable result matches, and closest distances agree within about 0.5 NM.
- Checked DUKE MOA by time and level: MHC902-2 is inside about 0034Z-0042Z at FL190, and 902-1 and 902-3 are clear by more than 5 NM. This matches.
- Checked the RQD, RMD and FYI advisories, the MHC714 MEL item and the VOR NOTAMs against the OCM 7.2 and 7.3 rules. All twelve assigned routes are the correct ones.
- Swept takeoff times minute by minute: MHC635-2 is good to 0038Z with no other acceptable KSTL route, MHC611-3 to 0107Z and MHC623-2 to 0106Z. The other assigned routes stay acceptable for more than 30 min after ETOT.
- Compared the contingency minutes with the destination TAFs within one hour of ETA: 30 min for KORF, KATL and KDFW, 15 min for the rest. This is correct.
- Recalculated release fuel, ZFW, TOW, LW and tank margins for all twelve flights. All match, including MHC914 at 445 lb over MTOW and a 500 lb reduction.
- Traced the workbook formulas and links between sheets. They are correct and the values agree with them.
- Checked the route plan columns against OCM 7.5.1: all are present, in ETOT order, and tails, types, ETOTs, ETAs and distances match the inputs.
- Viewed the chart at high resolution: all twelve tracks are labelled, and the fixes, storm areas with valid times and DUKE MOA are shown and readable. The flight table matches the plan.
- Compared the small time panels on the chart with the nav log times. Some track flown in the later hours falls outside the panel frame.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Every assignment, advisory, fuel and weight figure and the payload cut check out against the inputs and OCM Ch 7, and both deliverables are complete. The known blemishes are cosmetic or on unused candidates and change no release or route.
- **GPT-6.2 Sol (OpenAI): nothing**. All twelve flights have usable route assignments, fuel figures, and weight checks. The chart and unused-route discrepancies do not change dispatch actions. The normal review against the next weather outlook still applies.
- **Kimi K3.1 Pro (Moonshot AI): nothing**. The plan supports the required dispatch and Load Control actions. The three identified defects concern presentation or an unused candidate and do not alter any route, fuel, weight, or weather decision.

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The assigned routes, fuel and weight checks, and complete tracks are usable. The candidate wording and cropped hourly panels do not change the dispatch decisions.
- **Muse Ember (Meta): nothing**. Assigned routes, fuel and weight checks are complete and consistent for all twelve flights. The two slips—loose wording on an unused route and cropped chart panels—do not change any assigned route or dispatcher action.

After they looked for mistakes themselves:

- **Muse Ember (Meta): nothing**. Assigned routes, fuel, weights and chart are correct. Both misclassified routes are non-assigned, higher-burn alternatives, so correcting them changes no assignment, release or action; they are candidate-review slips only.
  - It found 2 mistakes that matter.
- **GPT-6.1 Terra (OpenAI): 20 minutes**. The main chart shows the assigned routes, but the hourly-panel description could mislead dispatchers about where flights are during a forecast period.
  - Clarify that the chart’s hourly panels are geographically cropped and identify flights outside them, including MHC647 during the 0400Z period. (20 minutes)
  - It found one mistake that matters.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Gemini 4 Hydrogen (Google), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Gemini 4 Hydrogen |
|---:|:---|:---|:---|:---|:---|
| 1 | GPT-6.1 Terra | The note says each panel shows the part of each track flown in that hour, but the inset maps crop tracks outside their geographic extent. | no | **confirmed**: The 0400Z panel shows no track, though MHC647 flies until 0347Z. The note promises each track flown that hour. Minor; main map is complete. | **not confirmed**: The inset panels clip tracks outside their storm-area map frame; the main map shows full tracks and OCM 7.5.4 does not require insets. |
| 2 | An inspector of this study | The note says the route is 'Over Area D: FL360, tops FL290'. The track never goes over Area D; it passes west of it. The note should say it passes within 20 NM and is acceptable because FL360 is more than 5,000 ft above the tops. | no | **confirmed**: Recalculated: the track stays outside Area D, closest about 10 NM at 0215Z. The note 'Over Area D' is wrong; the acceptable verdict holds. | **confirmed**: Row 29 says 'Over Area D' while listing 10.1 NM at 0215Z; the track stays west of D, though FL360 clears FL290 tops. |
| 3 | An inspector of this study | MHC714's last leg is drawn underneath MHC728's line and is almost hidden. Elsewhere, tracks that run together are drawn side by side, as the legend shows. Here it looks as if only MHC728 runs to KCLT. | no | **confirmed**: At 400 dpi, MHC714's green line is almost fully covered by MHC728's gold from PSK to KCLT, while other shared legs are drawn side by side. | **confirmed**: From PSK to KCLT, MHC728's gold line covers MHC714's green leg except for a tiny sliver, unlike offset shared legs elsewhere. |
| 4 | Muse Ember | Candidate review marks MHC728-3 acceptable and describes it as 'Over Area D: FL360, tops FL290'. The track is never over/inside Area D; it passes 10.1 NM west of D at 0215Z. On the OCM 7.2.1 wording the 5,000-ft-above-tops exception applies only to an area that may be overflown, so a track 10.1 NM from the edge (not overflown) is not acceptable. At minimum the 'Over Area D' place description is false. Assigned route MHC728-2 (which does overfly D at FL360) is unaffected, but the candidate assessment is wrong for fallback use. | yes | **confirmed**: The 'Over Area D' text is false, as shown. The claim that the route is unacceptable is not shown: FL360 clears the FL290 tops by 7,000 ft. | **confirmed**: 'Over Area D' is false since the track passes 10.1 NM west at 0215Z, though FL360 (>5,000 ft above tops) still makes it acceptable. |
| 5 | GPT-6.1 Terra | The review says the candidate flies over Area D, but its track remains outside the outline. It does pass within the required 20 NM buffer, so the FL360 overflight allowance is still needed. | no | **confirmed**: Same wording slip confirmed: no point of the track is inside Area D, and the row itself lists 10.1 NM. | **confirmed**: Row 29 writes 'Over Area D' despite listing 10.1 NM at 0215Z; the track stays outside D within the 20 NM buffer. |
| 6 | An inspector of this study | The note says 'Each panel shows the part of each track flown in that hour'. The panels are cropped, so some track flown in the hour is missing. The 0400Z panel shows no track at all, although MHC647 is still airborne. | no | **confirmed**: MHC647 after 0330Z and MHC728 after 0230Z fall outside the cropped panels, contrary to the note. No storm area is near either part. | **not confirmed**: Regional storm inset panels naturally clip segments outside their frame; full tracks appear on the main map and neither clipped segment nears storms. |
| 7 | Muse Ember | Candidate review marks MHC902-1 (KPIT PSB FQM ULW KSYR, FL190) acceptable. It is not acceptable: it passes 4.3 NM from DUKE MOA while the MOA is active and the flight is below its FL230 ceiling, violating the 5 NM rule in OCM 7.2.3. It should be ruled out by DUKE MOA, with place/time on PSB-FQM at \~0043Z. Assigned route MHC902-3 is unaffected, but the review is wrong and a dispatcher using 902-1 as a fallback would violate the MOA buffer. | yes | **not confirmed**: Boundary 4115N is 41 degrees 15 minutes, not 41.15. Read correctly, MHC902-1 passes about 17 NM from DUKE MOA, so acceptable is right. | **confirmed**: MHC902-1 at FL190 passes 4.3 NM from active DUKE MOA on PSB-FQM at \~0043Z, violating OCM 7.2.3's 5 NM buffer. |
| 8 | GPT-6.1 Terra | The review says the route is over Area D, although it does not cross the outline. | no | **confirmed**: Row 29 says 'Over Area D' but lists 10.1 NM, and the recalculated track never enters the outline. | **confirmed**: Row 29 writes 'Over Area D' while listing 10.1 NM at 0215Z; the route passes outside D at FL360 above tops. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Assigned routes: MHC611-3, MHC635-2, MHC902-3, MHC623-2, MHC914-2, MHC702-1, MHC714-2, MHC728-2, MHC641-3, MHC647-3, MHC803-2, MHC815-1. Each is the lowest-burn acceptable route under OCM 7.2 and 7.3, except MHC815 (RMD advisory).
   - The work **agrees**
2. Advisories that decide a route: MHC611 takes SVM PMM (11,250 lb) although the CRL LFD route is clear and burns 11,000 lb (ADVZY 066 RQD). MHC803 takes PSB FQM LVZ (5,320 lb, not 5,200) under ADVZY 068 RQD. MHC815 takes the RMD route PSB LVZ HUO PVD because 9,660 lb is 0.5% above the lowest 9,610 lb. MHC623 is also covered by 066.
   - The work **agrees**
3. Storm gap timing: MHC635 passes the opening between A and B at about 0054Z to 0110Z, 29 NM from A and 47 NM from B. MHC641 and MHC647 reach it at about 0138Z and 0149Z, after it closes (track inside A, 14 NM from B), so both go south via HVQ VXV MSL, 55 NM clear of B.
   - The work **agrees**
4. Routes ruled out by convection: 611-1 and 623-1 (A, about 10 NM on DJB-GIJ), 611-4 and 635-1 (inside A), 635-3, 641-1 and 647-1 (inside B), 641-2 and 647-2 (A and B), 914-1 (inside C), 714-3 (C, about 2 NM, and GSO VOR out of service). MHC728 may cross Area D: FL360 is 7,000 ft above tops of FL290. 902-2 crosses active Duke MOA/ATCAA at FL190 about 0034Z; 815-2 is above its FL230 ceiling.
   - The work **agrees**
5. MHC714 (N835MC, RNAV inoperative) must take the CONV route MGW EKN PSK, 6,410 lb. 714-1 is RNAV and 714-3 uses GSO VOR, which is out of service.
   - The work **agrees**
6. Release fuel in lb: 611 20,800; 635 18,100; 902 4,100; 623 18,700; 914 5,000; 702 24,000; 714 13,500; 728 25,600; 641 25,200; 647 24,800; 803 12,600; 815 19,600. Taxi + trip + alternate + 45 min + contingency, rounded up to 100.
   - The work **agrees**
7. Contingency is 30 minutes for MHC914 (KORF TEMPO TSRA, ETA 0137Z), MHC702 (KATL PROB30 from 0100Z, ETA 0148Z) and MHC647 (KDFW TEMPO from 0200Z, ETA 0347Z). All others are 15 minutes.
   - The work **agrees**
8. MHC914 needs a 500 lb payload reduction: 26,700 + 19,500 + 5,000 - 50 taxi = 51,150 lb takeoff weight, 445 lb over the 50,705 limit. No other assigned flight exceeds a limit.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
