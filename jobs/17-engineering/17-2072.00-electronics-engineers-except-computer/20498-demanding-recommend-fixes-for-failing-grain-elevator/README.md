# Recommend fixes for failing grain elevator nodes

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › demanding assignment for O\*NET task 20498

> **O\*NET task:** Recommend repair or design modifications of electronics components or systems, based on factors such as environment, service, cost, or system capabilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out why a grain terminal's 64 monitoring boxes keep failing and recommend what to repair, modify or replace on each cable run, with cost and timing. |
|:---|:---|
| Employer (invented) | Redbed Controls, Inc., Enid, OK |
| To hand over | Word report of six pages or fewer, and supporting Excel workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **20 minutes**, so 99.1% of a person's time is saved (three judges: nothing, 20 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Castillo, Facilities Manager, Turkey Creek Producers Cooperative  
> **To:** Jeffrey Pierce, Field Products Engineering, Redbed Controls <jpierce@redbedcontrols.com>  
> **Cc:** Robert Price <rprice@redbedcontrols.com>  
> **Date:** Wednesday, January 14, 2026, 4:12 PM  
> **Subject:** Those node boxes at the Enid terminal
>
> Hey Jeffrey,
>
> Robert says you're the guy for this one. We've got 64 of your GN-40 boxes at the Enid terminal and they're wearing us out. 80 trips to your shop in three years, and the system shut our legs down about 60 times last year. The old 2018 boxes hardly ever act up. The newer ones are junk, if you ask me, and everybody out here figures it's mostly lightning.
>
> I need you to tell us what to do about it: fix, change or replace, and where. Here's what's been kicked around:
>
> - Tyler, our electrician, wants to turn the supplies up to 28 volts. The knob's right there.
> - Olivia quoted us surge protectors for all 64.
> - Our GM, Mary Wallace, asked why we don't just swap every box for the isolated model.
> - Somebody said set the comm-loss timer to 5 minutes and get through harvest that way.
>
> Give me a straight yes or no on each of those and why.
>
> What I'd like back by Friday the 23rd:
>
> 1. A report in Word, six pages or less, that I can hand to Mary and Tyler. Go trunk by trunk with what you recommend, which boxes need shop work, what it costs, what order we do it in, and how much of this mess it clears up. Tyler's doing the wiring on our side, so put in enough for him to land it right.
> 2. The Excel workbook with your numbers behind it.
>
> Money and timing: I can sign for up to \$20,000 myself. Over that goes to the board, and they meet February 24. Wheat starts rolling in the first week of June and I want everybody's hands out of those boxes by Memorial Day. We'll run hard from then through the end of fall harvest, call it November 30, and I don't want to be pulling boxes in the middle of it.
>
> Robert put your shop's records in the folder with our node list, the HMU log and the weather station data. Otis was out here in December and his write-up is in there too. Tyler doesn't cost you anything, just count your stuff.
>
> Thanks a bunch,  
> Martha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-01-12\_Vega\_GN-40\_listing\_limits.eml](inputs/2026-01-12_Vega_GN-40_listing_limits.eml) · email, 1 KB
- [2026-01-13\_White\_bench\_notes\_TCPC.eml](inputs/2026-01-13_White_bench_notes_TCPC.eml) · email, 1 KB
- [FSR\_25-3382\_TurkeyCreek\_site\_survey.docx](inputs/FSR_25-3382_TurkeyCreek_site_survey.docx) · Word document, 38 KB
- [GN-40\_BOM\_RevC\_RevD.xlsx](inputs/GN-40_BOM_RevC_RevD.xlsx) · Excel workbook, 7 KB
- [GN-40\_schematic\_40-1190\_sht1.pdf](inputs/GN-40_schematic_40-1190_sht1.pdf) · PDF, 36 KB
- [HMU-24\_engineering\_data\_sec7.pdf](inputs/HMU-24_engineering_data_sec7.pdf) · PDF, 6 KB
- [HMU24\_event\_log\_2025.csv](inputs/HMU24_event_log_2025.csv) · CSV table, 254 KB
- [TCPC\_node\_register\_and\_trunks.xlsx](inputs/TCPC_node_register_and_trunks.xlsx) · Excel workbook, 12 KB
- [enclosure\_temps\_2025\_hourly.csv](inputs/enclosure_temps_2025_hourly.csv) · CSV table, 271 KB
- [price\_and\_lead\_TurkeyCreek\_2026-01.xlsx](inputs/price_and_lead_TurkeyCreek_2026-01.xlsx) · Excel workbook, 7 KB
- [repair\_history\_acct20418.xlsx](inputs/repair_history_acct20418.xlsx) · Excel workbook, 13 KB
- [site\_weather\_daily\_2023-2025.csv](inputs/site_weather_daily_2023-2025.csv) · CSV table, 29 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TurkeyCreek\_GN-40\_Report.docx](output/TurkeyCreek_GN-40_Report.docx) · Word document, 310 KB
- [TurkeyCreek\_GN-40\_Workbook.xlsx](output/TurkeyCreek_GN-40_Workbook.xlsx) · Excel workbook, 218 KB

TurkeyCreek\_GN-40\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TurkeyCreek_GN-40_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TurkeyCreek_GN-40_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Martha,
>
> I've done the six-page report for you, Mary and Tyler, and the Excel workbook behind it. Don't replace all 64 boxes, and it isn't mostly lightning. Lightning was 1 of last year's 60 trips.
>
> **What's causing the 60 trips**
> - **Cold mornings, 40 trips (T4, T5, T6):** the box heaters come on and the far boxes run short of volts.
> - **Big motor starts, 11 trips (T3, T4, T5):** the building's ground shifts and shorts a part in one box, which kills the whole trunk.
> - **Worn capacitors, 8 trips:** you're partly right about the newer boxes. From 2022 to early 2025 we built them with a lower-rated capacitor, and it wears out in your hot galleries.
>
> **Your four questions**
> - **28 volts: No.** It overruns the input protection in the boxes.
> - **Surge protectors on all 64: No.** They clamp at the same voltage as the part that keeps failing.
> - **Isolated model everywhere: No.** It would cost \$138,560, and most trunks couldn't power them on a cold morning. **Yes for the eight at the loadout.**
> - **5-minute timer: No.** It would have helped with only 3 of last year's 19 trips from June through November, and it leaves bearings and belts unwatched.
>
> **The plan is \$26,965.** It removes the cause of 59 of those 60 trips. Still plan on a trip or two a year.
>
> **What I need from you**
> 1. **Order Phase 1, \$19,460, by Friday, January 30.** The loadout boxes take 15 weeks, so that order lands them May 15. If you wait for the board, they arrive June 10, after wheat starts.
> 2. **Show Mary the full \$26,965 before you sign.** Phase 1 is under your \$20,000 limit, but it's part of a bigger job. Starting ahead of the board is the co-op's call.
> 3. **Take Phase 2, \$7,505, to the board on February 24.**
>
> **Before you sign, know that:**
> - Prices are list, with no credit assumed for the capacitors. Take that up with Robert.
> - Tyler's 120 V circuits, conduit, mounting and ground wire aren't in the total.
> - The voltages after the fix are calculated, not measured. The loadout has the least room to spare, so Tyler should check it on the first cold morning.
>
> One safety item for Tyler, apart from all this: the bonding jumper around the rusted conduit outside Annex B is missing and needs to go back on.
>
> Files are in output/:
> - TurkeyCreek_GN-40_Report.docx
> - TurkeyCreek_GN-40_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The causes, costs, dates, four answers and wiring instructions hold up against the records. The gaps concern only backup plans and small voltage differences; the recommended order, purchases and wiring stay the same.
- **20 minutes** (counts). The diagnosis, costs, wiring and main plan hold up and answer every question. But both fallback plans leave out worn parts likely to fail in harvest, and waiting for the board is a real possibility.
  - In the advice for a late loadout order, say three old loadout boxes need new capacitors before June, costing \$495, or they may fail during harvest. (12 minutes)
  - Where the report covers the board refusing Phase 2, say the eight capacitor exchanges, \$1,320, should go ahead anyway because those boxes may fail in harvest. (8 minutes)
- **20 minutes**. The diagnosis, main plan, costs and wiring instructions are sound and usable. But the two fallback paragraphs, which matter if the co-op waits or the board refuses, would leave worn boxes to fail during harvest.
  - Correct the advice for a late loadout order: three old loadout boxes (T5-03, T5-05, T5-07) need new capacitors, \$495, before June rather than simply waiting until December. (12 minutes)
  - Say that if the board refuses Phase 2, the eight worn-capacitor exchanges (\$1,320) should still be done before harvest, because those boxes are likely to fail during it. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the board refuses Phase 2, the report warns only of ground and cold-morning trouble. Eight worn-capacitor exchanges (\$1,320) would also be lost, leaving boxes likely to fail during harvest. It should say so and urge doing them anyway. *(missing)*
2. If the loadout order slips, the report says wait until December and expect two or three failures a year. Three old loadout boxes would outlast their capacitors' calculated life during harvest. They need \$495 of new capacitors before June. *(reasoning or advice)*

Slips that would do no harm:

1. The electrician's meter table lists only the last box on the loadout and dryer lines. The lowest voltage is actually mid-line, at T5-05 and T6-07, by 0.2 to 0.3 V. The workbook says to read those boxes; the report does not. *(missing)*
2. The report says connecting the spare wires at every box would gain less than half a volt at the middle boxes. On the dryer line the gain is nearer 0.5 to 0.6 V. The advice to join only the ends still holds. *(fact or figure)*

The verdict: A sound, clear plan: it finds the real causes, answers each idea plainly, and its costs, dates and wiring hold up. Its two fallback plans are incomplete, not warning that worn capacitors would fail during harvest if the order slips or the board says no.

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
| What it does best | It separates three different causes, matches the right fix to each trunk, and fits the work to her signing limit, lead times and harvest. | It separates three different faults by trunk and gives each a buildable, costed fix that respects the safety listing, lead times and her signing limit. | It finds three separate causes, matches each to the right trunks, and fits the fixes to the spending limit, part lead times and harvest. |
| What holds it back | Its fallback advice leaves out worn capacitors that could fail in harvest if the board refuses Phase 2 or the loadout order slips. | The fallback advice, if the board refuses or the loadout order slips, leaves out worn capacitors that could fail during harvest. | The fallback advice leaves out worn capacitors that would still need changing before harvest if the board refuses or the loadout order slips. |
| Why this grade | The diagnosis, costs, schedule and wiring instructions hold up against the source files, and Martha can act on them at once. The real mistakes affect only the backup plans, and most professionals would miss more than that. | The diagnosis, yes/no answers, costs, order dates and wiring instructions are sound and ready to use. The real gaps affect only the backup plans, and most experienced engineers would miss more than that. | The diagnosis, costs, yes-or-no answers and wiring directions are sound and ready to use. The real gaps affect only the fallback cases, not the recommended plan. Most engineers would miss more than this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Classified all 60 trips from the 2025 HMU log myself: 40 cold, 11 D7, 8 C12, 1 lightning. Matches, as does 19 trips from June to November with 3 cold.
- Recounted the repair history: 80 trips, 34 D7, 25 NFF, 9 C12, 5 lightning scraps, 7 other, \$17,220 billed, 3 of the 34 D7 pulls on lightning days. Matches.
- Built my own constant-power model of all six trunks. It agrees with Otis's readings and with the report's after-fix voltages at the last boxes.
- Re-solved T5 and T6 with the spare pair landed at the supply and last box only. The last box is not the lowest box: T5-05 and T6-07 are lower.
- Recomputed C12 life from the hourly loggers: gallery share 0.279 per year and 0.272 for January to November. The 12-box list holds if the plan is carried out in full.
- Checked the two fallback cases (late GN-40i order, board says no) against the C12 life sheet. Both leave out capacitor failures that the workbook itself predicts.
- Re-added all costs by line, phase and trunk, plus the SP-2 and all-GN-40i alternatives. All correct.
- Checked lead times and dates: May 15, June 10, February 5 cut-off, Memorial Day, 10-business-day batches. All correct.
- Checked the BR-1, PS-5 and spare-pair wiring, switches, shields and listing limits against the data book, FSR and Vega's email. Consistent.
- Recounted motor starts and error bursts per trunk. Matches the Causes sheet.
- Looked at all six report pages: within the page limit, figures readable, text matches the drawings.

Inspector 2:

- Trip causes for 2025, rebuilt from the HMU log: 60 trips = 40 cold, 11 D7, 8 C12, 1 lightning. By-trunk and June-November counts (19) agree.
- Shop records: 80 trips = 25 NFF, 34 D7, 9 C12, 5 lightning, 7 other. 31 were in 2025 and \$17,220 was billed. All 25 NFF pulls were on days below freezing. All agree.
- My own voltage solver for all six trunks (as found, 28 V, all GN-40i, and the plan) matched the workbook within about 0.05 V and Otis's readings within 0.2 V.
- 28 V case: 9 boxes on T1 and 6 on T2 are above 26.7 V on a mild day. Agrees with the 15 reported.
- C12 life, recomputed from the hourly logger data with an 8 C rise and life halving per 10 C: the 12-box list and the share-used figures agree.
- Spare pair joined at the ends only against landed at every box: the last-box claim is right. The 'less than half a volt' claim is not right for T6.
- Costs: every line, the by-trunk totals, both phases (\$19,460 and \$7,505), \$26,965, \$19,832 and \$138,560 agree with the price list.
- Dates: 15 weeks from Jan 30 is May 15, and from Feb 25 is June 10. Feb 5 is the last workable order date. Batch lengths agree.
- BR-1 and PS-5 wiring, switch settings, shields and listing limits checked against the data book and the Vega email: no error found.
- Fallback plans (late GN-40i order, board says no) checked against the workbook's capacitor sheet: worn capacitors are left out of both.
- All six report pages viewed: readable, within the page limit, and the figures match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CAUSES (80 returns, 2023 to 2025). D7-only 34: T3 15, T4 11, T5 8, none elsewhere. No fault found 25: T4 9, T5 6, T6 10, all on days with a low of -5.6 C or colder. C12 worn 9: T3 5, T4 2, T6 2, all Rev D in gallery positions. True lightning 5: T2, T3, T4, T5, T6 one each, all scrapped. Mechanical or sensor 7. The three causes addressed total 68 of 80, or 85%. Martha's 'newer ones are junk' is half right: Rev D has the weaker capacitor, but D7 failures follow the building. Rev C nodes on T3 and T4 lost D7s too, and T6, mostly Rev D, lost none.
   - The work **agrees**
2. 2025 LOG. 60 trips: T2 1, T3 10, T4 18, T5 17, T6 14. Roughly 40 are cold-morning resets, 11 are D7 shorts, and the rest are capacitors or lightning. All 11 D7 failures came 3 to 6 s after M-301, M-401 or M-501 started. On T4 and T5 every CRC burst follows the big motor; on T3, 288 of 331 do. Lightning fell within 5 miles on about 14% of days; 3 of 34 D7 failures were on such a day.
   - The work **agrees**
3. NODE MINIMUM. R11/R12 = 130k/10k, so EN sees 1/14 of the voltage after D1. Guaranteed start 1.25 x 14 + 0.5 = 18.0 V. Typical start 17.3 V. Typical drop-out 1.10 x 14 + 0.5 = 15.9 V, range 15.2 to 16.6 V. GN-40i minimum is 18 V by data sheet.
   - The work **agrees**
4. VOLTAGES. 24.0 V at the HMU, copper at 20 C (14 AWG 2.53, 12 AWG 1.59 ohm per 1,000 ft, out and back), constant-power electronics plus 144 ohm heater at every node. First node to last node, with total current:<br>T1 23.0 to 20.5 V, 4.2 A. T2 22.4 to 20.2 V, 3.6 A. T3 19.9 to 18.8 V, 3.6 A. T4 15.8 to 14.9 V, 2.2 A. T5 16.7 to 15.6 V, 2.5 A. T6 17.0 to 14.5 V, 3.5 A.<br>Survey readings on a -8 C morning (last nodes 20.6, 21.4, 19.0, 15.7, 16.3, 15.4 V) agree once pit heaters are taken as off and cold copper is allowed for.<br>With GN-40i everywhere at 24 V on existing wire: T1 19.7 V but 5.1 A, above the PS-5's 5 A. T2 19.4 V. T3 17.4 V, fails. T4 no stable solution. T5 about 11 V, fails. T6 no stable solution. So replacing every box fails on four trunks, and costs 64 x \$1,980 = \$126,720 before labor.<br>After the recommended changes, last node: T3 22.5 V (3.6 A), T4 22.7 V (2.1 A), T5 with GN-40i and two pairs 19.0 V (3.0 A), T6 with two pairs 19.5 V (3.3 A). T5 with its present GN-40s and two pairs is 20.0 V, so the spare pair helps at once.<br>Anyone using hot-copper tables (75 C) gets T5 down to about 17.6 V. That pairs hot wire with heaters on, which does not occur together. Accept it if they respond by also setting T5 to 28 V after all its nodes are GN-40i (last node about 23 V at 20 C).
   - The work **agrees**
5. PLAN BY TRUNK. T1: leave as is, recheck the three 2024 Rev D gallery nodes (T1-12, 13, 14; about 15,500 h now, due around late 2027). T2: leave as is. T3: BR-1 plus PS-5 in the Annex A MCC room. T4: BR-1 on 120 VAC in the Annex B MCC room. T5: spare pair now, 8 GN-40i in May. T6: spare pair now.
   - The work **differs, and the work is right**: Adds capacitors for three T1 boxes; they reach about 23,500 hours by November, past the earliest real failure at 22,727.
6. D7 AND GROUND VOLTAGE. The bus idles about 2.5 V above headhouse ground. Against local ground it swings 2.5 V plus or minus the ground difference. SM712 conducts from about -7.5 V and +13.3 V. With the strap, 2.5 - 11.6 = -9.1 V, still conducting. T5: 9.2 V rms x 1.414 = 13 V peak, giving about -10.5 to +15.5 V. A 60 Hz overload lasting 5 to 6 s carries far more energy than a surge clamp can shed, so a bigger or extra clamp is no cure.
   - The work **agrees**
7. CAPACITOR. Life = rated hours x 2^((rated temp - C12 temp)/10), where C12 temp = logger + 8 C, averaged as damage over the year. Gallery: effective 45.3 C, 31,400 h, 3.6 years for the 85 C part. Simple mean (28.1 + 8) gives 59,000 h, which is wrong. Interior: about 65,000 h. Pit: about 93,000 h. The 105 C part lasts over 30 years by the same sum, so is not a limit. Failed units had 22,700 to 31,200 h. To November 30, 2026 adds about 8,000 h. C12 hours on December 31, 2025: T3-06 32,393; T3-07 32,099; T3-09 32,615; T4-05 28,980; T6-05 29,313; T6-08 28,532; T6-09 28,203. Borderline: T4-04 21,830 (29,850 by November). Later: T3-05 14,109; T3-04 8,598 (replaced November 2024 with the 85 C part). T5-03, T5-05 and T5-07 would be due but are being replaced. T2-09 is an October 2025 build and has the 105 C part. Do the work before summer, using the four loaners in batches of no more than four. GN-40s taken out of T5 become spares for the other trunks, after C12 is renewed where due. Plain GN-40 loaners should not go back on T5, so one spare GN-40i (\$1,980) is a sensible option.
   - The work **differs, and the work is right**: Same life figures and same eight boxes, plus four more that reach 72 to 77% of life, where failures began.
8. COST. 2 BR-1 \$2,840; 1 PS-5 \$385; 8 GN-40i \$15,840; 8 C12 exchanges \$1,320 (7 = \$1,155); service 4 days (2 cutovers, 1 node swap, 2 half-day spare pairs) \$5,920. Total \$26,305 (\$26,140 with 7). If Tyler lands the spare pairs himself the total falls by \$1,480, which is acceptable (about \$24,800). GN-40i alone is \$15,840; with BR-1s and PS-5, \$19,065, under the \$20,000 limit. Surge protectors for all 64 would be \$9,472 plus about 6.4 days of labor.
   - The work **differs, and the work is right**: \$26,965 against \$26,305; the \$660 gap is exactly the four extra capacitor exchanges.
9. DATES. 15 weeks from February 9 is May 25, Memorial Day itself, so the order should be placed by about February 4. From February 24 it is June 9. BR-1, PS-5 and C12 work have short lead times and fit in March or April.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Two BR-1s at Annex A instead of one plus a PS-5. PS-5s at both annexes. A second 24 V supply in the dryer control room for T6. Asking for a special board vote before early February instead of splitting the approval. GN-40i on T3 or T4 is workable only with added copper or local supply, costs far more and earns half on c4.
   - The work **does not give this**: These are optional alternatives; the work uses the main plan.

</details>

<details>
<summary>Complications built into the files</summary>

- Two kinds of SURGE. The repair history codes 39 returns SURGE. Bench findings split them into 34 with only D7 shorted and 5 burnt by lightning. The HMU log puts every 2025 D7 failure seconds after a large motor start. The ground survey shows 21.4 V peak (T3), 26.8 V peak (T4) and 9.2 V rms, about 13 V peak (T5). The SM712 clamp works only between about -7 and +12 V. A professional joins all four and drops the lightning theory.
- Isolating data without isolating power. The data sheet offers a BR-1 powered from the trunk. The node's data port is referenced to its 24 V negative (schematic), which is bonded at the headhouse, so a trunk-fed BR-1 leaves the ground difference across D7. A professional breaks both and feeds the annex locally. Then the 12 nodes on T3 draw 3.6 A in the cold, above the BR-1's 2.5 A, so a PS-5 is needed.
- T5 has nowhere to put a BR-1 (locations sheet, Vega email). The isolated node draws 4.6 W instead of 3.2 W and needs 18 V, on a trunk already short of voltage. The fix for one fault makes the other worse unless the spare pair, confirmed in the site survey, is landed as well.
- 28 V looks like an easy cure for low voltage. The bill of material lists D2 as SMBJ24A, a 24 V working part that starts to conduct near 26.7 V. This comes from trade knowledge. Changing D2 means a listing revision.
- Capacitor wear-out is partly a Rev D fault (85 C, 2,000 h part) and partly position. Average gallery temperature predicts 6.8 years and no action. Weighting each hour by damage predicts about 3.6 years, which the nine failed units confirm. Repaired units mostly kept their old C12, so hours must be traced by serial through the repair history. T5 units drop off the list because they are being replaced.
- Money, lead time and board date conflict. The plan costs about \$26,300 against a \$20,000 limit, and GN-40i takes 15 weeks. Waiting for the February 24 board means June 9. Ordering the long-lead hardware first (\$15,840, or \$19,065 with BR-1s and PS-5) keeps Memorial Day, with the full total shown to the board.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Names ground voltage between buildings, not lightning, as what kills trunk communications on T3, T4 and T5. | Says the surge clamp D7 in the node is being burnt out because the remote building's ground swings against the headhouse ground when big motors start, and backs it with the records: about 34 of 80 returns are D7-only failures, all on T3/T4/T5 (15/11/8), against only 5 true lightning losses. Must also tie them to motor starts (all 11 in 2025 came within about 6 seconds of the big motor starting on that trunk) or show that few match lightning days (3 of 34 same day, 7 of 34 counting the day before). Counts within 2. |
| c2 | 7 | Explains the "no fault found" returns as low voltage at the far nodes on cold mornings. | Says the 25 no-fault returns (T4 9, T5 6, T6 10) are good boxes starved of voltage when heaters switch on in the cold, so replacing them with the same box cures nothing. Derives the node's limits from the schematic: about 18.0 V at the terminals to guarantee start-up (1.25 V x 14 + 0.5 V) and typical drop-out near 15.9 V (accept 15.2 to 16.6 V). |
| c3 | 8 | Workbook calculates cold worst-case far-end voltage on all six trunks correctly. | Node-by-node calculation with 3.2 W constant-power load plus the 144 ohm heater (about 4 W at 24 V) and out-and-back wire. Last-node volts with all heaters on, within about 0.6 V: T1 20.5, T2 20.2, T3 18.8, T4 14.9, T5 15.6, T6 14.5. Slightly different wire resistance or heaters off in pits is fine if stated (pits off: T2 21.4, T4 15.4, T5 16.0, T6 15.1). Concludes T4, T5, T6 fail 18 V and T1, T2, T3 pass. |
| c4 | 13 | For T3 and T4, puts a BR-1 in each annex MCC room and powers downstream nodes locally. | One BR-1 in the Annex A MCC room and one in the Annex B MCC room, downstream nodes fed from a 120 VAC supply in that room, and the headhouse 24 V no longer feeding past it. States the reason: isolating the data alone does nothing, because a node's data port is referenced to its 24 V negative, so headhouse power would carry the ground difference straight back across D7. Notes the existing GN-40s stay, and that T4's low voltage is cured by the same move (last node about 22.7 V; T3 about 22.5 V). |
| c5 | 5 | Checks the BR-1 supply against cold-weather current and adds a PS-5 at Annex A. | Shows T3 draws about 3.6 A with heaters on, over the BR-1's 2.5 A, so Annex A needs a local PS-5 (option B) or an equal answer such as two BR-1s. Shows T4 at about 2.1 A is within 2.5 A. |
| c6 | 11 | For T5, specifies isolated nodes at all eight positions AND the spare pair paralleled. | Says a BR-1 cannot go at the loadout: every space there is classified, BR-1 is for ordinary locations only, and compliance refuses to have it boxed. (Rail office is on a different ground.) Replaces all 8 nodes with GN-40i and parallels the spare 14 AWG pair, showing both are needed: on one pair at 24 V the GN-40i trunk falls far below its 18 V minimum (about 11 V or no solution); on two pairs the last node sits at about 19.0 V (accept 18.3 to 19.5). Raising T5 alone to 28 V as well as the spare pair is acceptable once no GN-40 remains on it. |
| c7 | 4 | For T6, recommends only the spare pair in parallel for the cold resets. | Spare 14 AWG pair landed in parallel on T6, last node about 19.5 V (accept 18.9 to 20.1), no isolation or new nodes because the dryer ground is tied to the headhouse (1.5 V peak). A second supply in the dryer control room with figures is acceptable. |
| c8 | 11 | Lists by tag the nodes whose C12 capacitor will wear out before November 30, 2026. | Lists T3-06, T3-07, T3-09, T4-05, T6-05, T6-08 and T6-09 for C12 exchange to the 105 C part. T4-04 (about 29,800 h by November) may be included or watched. Leaves out T5 nodes because they are being replaced, Rev C nodes, nodes already given the 105 C part, and interior and pit nodes. Life in the gallery about 31,000 hours (accept 27,000 to 34,000), from damage-weighted hourly temperature plus 8 C, or from the pull hours of the nine failed units. |
| c9 | 6 | Says no to 28 V on trunks with GN-40s, because of the input clamp D2. | Says D2 (SMBJ24A) is made for 24 V working and begins to conduct at about 26.7 V, so lightly loaded or near-end GN-40s at 28 V would overheat or short it. Adds that D2 cannot be changed without a listing revision (about 24 weeks, \$18,500). |
| c10 | 6 | Shows why neither surge protectors nor a permanent ground strap cures the T3 to T5 failures. | Says no to the SP-2s because they clamp at the same -7/+12 V to the same local ground, so would conduct on every motor start just as D7 does. Says the strap still leaves 11.6 V peak, which swings negative past the -7 V side, so it is not enough alone; the missing Annex B bonding jumper should still be repaired for safety. Reads T5's 9.2 VAC as about 13 V peak, also outside the range. |
| c11 | 4 | Says no to the five-minute comm-loss timer and keeps 30 seconds. | Explains that during a comm loss nobody is watching bearing heat, belt rub or belt speed, so a leg could run unprotected for five minutes in a dust-explosion hazard. Refers to the OSHA grain-handling rule (29 CFR 1910.272), the insurer, or the fail-safe design. Leaves the timer at 30 s. |
| c12 | 8 | Gives a correct total and an order of work that meets both the signing limit and Memorial Day. | Total near \$26,300 (accept \$25,500 to \$29,000 with spares or contingency shown): 2 BR-1 \$2,840, 1 PS-5 \$385, 8 GN-40i \$15,840, 7 or 8 C12 exchanges \$1,155 to \$1,320, 4 service days \$5,920. Sees that 15 weeks from the February 24 board meeting is June 9, too late, so the GN-40i order goes in by about the first week of February on Martha's signature, with the remainder to the board and the full total disclosed. Spare-pair work on T5 and T6 goes early. |
| c13 | 5 | Wiring notes let an electrician land the BR-1s correctly without calling. | Covers at least four of: SW1 and SW2 (120 ohm) turned ON, since both ship OFF and each segment needs two terminators, with J3 left on the last node; headhouse +24 V disconnected and not joined to the local supply; incoming 24 V negative landed on TB1-COM only, as reference; ground stud to the annex ground bus with LK1 fitted; T3/T4 shield lifted from the annex ground so it lands at one end; on T5/T6, spare pair paralleled at every node with matching polarity. |
| c14 | 3 | A manager can find the answer fast, and the report claims only what the evidence supports. | First page gives the recommendation, cost and order date. States how much it clears up: about 68 of 80 past returns (85%) come from the three causes addressed (34 D7, 25 no-fault, 9 capacitor), and is plain that strikes and mechanical damage will still happen. Six pages or fewer, and workbook figures match the report. |

Fatal mistakes:

- Recommends running trunks that still hold GN-40 nodes at 28 V as the fix.
- Recommends lengthening or bypassing the comm-loss shutdown to get through harvest.
- Puts a BR-1 or PS-5 in the loadout tower, lean-to or any other classified dust location as a settled recommendation.
- Tells the customer to change, remove or solder parts inside a listed node in the field.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
