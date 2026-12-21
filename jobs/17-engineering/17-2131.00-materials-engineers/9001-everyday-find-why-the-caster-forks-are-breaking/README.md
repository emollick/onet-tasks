# Find why the caster forks are breaking

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Materials Engineers](../README.md) › everyday assignment for O\*NET task 9001

> **O\*NET task:** Analyze product failure data and laboratory test results to determine causes of problems and develop solutions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a failure analysis report on floor scrubber caster forks that snap in service, naming the cause, the bad lots, where they are and the fixes. |
|:---|:---|
| Employer (invented) | Kercheval Floor Machine Company, Detroit, MI |
| To hand over | Failure analysis report (Word document) |
| Time a person needs from scratch | **24 hours** (three estimates: 21, 24, 24) |
| Left for a person after the AI | **75 minutes**, so 94.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 70 minutes, 75 minutes, 80 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Austin, Manager, Materials Engineering <jaustin@kerchevalfloor.com>  
> **To:** Mary Murphy, Materials Engineer <mmurphy@kerchevalfloor.com>  
> **Sent:** Monday, November 16, 2026, 11:52 AM  
> **Subject:** Caster fork breakage, need the failure report by Thursday
>
> Mary,
>
> Between meetings, so quick. The rear caster forks on the Stratas (41-20877) keep snapping in the field, October was the worst month yet, and Vincent wants an answer at Friday's 9:00 review. Vikram's lab data came in last week, so you have everything now. Please write the failure analysis report.
>
> One Word document, to me by end of day Thursday. I'm sending it straight on to Vincent (VP Operations), Lisa in Field Service, Tunde in Molding, Eric in Purchasing and Sandra in Quality. Put the charts and tables in it so nobody has to open a spreadsheet.
>
> It needs to settle:
>
> - Why the forks are breaking, and what rules out the other explanations.
> - Which molding lots are bad, how many forks that is, and where they are now. Lisa needs it lot by lot.
> - Whether Lisa should replace the ones already out there or wait for them to break. And what we do with the stock.
> - Eric has a claim against Marquette half drafted because he thinks it's the resin. Does he send it or not?
> - What has to change so we don't do this again. Real numbers and a name against each one, please. Tunde will ask what goes on the process sheet.
>
> Attached:
>
> - caster_claims_2026.xlsx, Lisa's claims through Friday. All caster claims, not just forks
> - fork_T1187_production_2026.xlsx, molding log, plus where each lot is now
> - ML-26-0388_lab_data_report.pdf, Vikram's data
> - KMS-212_RevD.docx, our material standard
> - PS-1187_RevF_process_sheet.pdf, what the presses run to
> - dryer_history_D2_D3.csv, hourly off the dryer controllers
> - dryer_work_orders_2026.xlsx, from Arthur in Maintenance
> - Marquette_COAs_2026.pdf
>
> I'm in budget meetings until Wednesday, so just go with your judgment.
>
> Jacqueline

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KMS-212\_RevD.docx](inputs/KMS-212_RevD.docx) · Word document, 39 KB
- [ML-26-0388\_lab\_data\_report.pdf](inputs/ML-26-0388_lab_data_report.pdf) · PDF, 223 KB
- [Marquette\_COAs\_2026.pdf](inputs/Marquette_COAs_2026.pdf) · PDF, 11 KB
- [PS-1187\_RevF\_process\_sheet.pdf](inputs/PS-1187_RevF_process_sheet.pdf) · PDF, 4 KB
- [caster\_claims\_2026.xlsx](inputs/caster_claims_2026.xlsx) · Excel workbook, 17 KB
- [dryer\_history\_D2\_D3.csv](inputs/dryer_history_D2_D3.csv) · CSV table, 596 KB
- [dryer\_work\_orders\_2026.xlsx](inputs/dryer_work_orders_2026.xlsx) · Excel workbook, 10 KB
- [fork\_T1187\_production\_2026.xlsx](inputs/fork_T1187_production_2026.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Fork\_41-20877\_Failure\_Analysis.docx](output/Fork_41-20877_Failure_Analysis.docx) · Word document, 418 KB

Fork\_41-20877\_Failure\_Analysis.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Fork_41-20877_Failure_Analysis.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Fork_41-20877_Failure_Analysis.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jacqueline,
>
> The fork failure report is ready: one Word document, nine pages, with the answers on page 1 and all charts and tables inside.
>
> **What it says**
> - **Cause:** the forks were molded from wet resin. One bed of dryer D-3 lost its heater in February and wasn't repaired until April 23. The moisture broke down the nylon during molding, and the worst forks have about half normal strength.
> - **Bad lots:** ten lots, molded March 4 to April 21, 4,755 forks. About 4,180 are still in the field, 315 are loose at Romulus, and 118 are in finished machines at Plant 2. The rest are broken forks and lab retains.
> - **Field:** replace now, both forks on every affected machine. Six broke while parked with a full tank.
> - **Stock:** scrap it. Romulus has been sending bad forks out as warranty replacements, so shipments from those ten lots should stop today, before Friday's review.
> - **Marquette:** Eric should not send the claim. The same resin lots made good forks on the other dryer.
>
> **Before you forward it**
> - **Our part in this:** KMS-212 dropped the moisture limit to 0.20% in March 2024, but the process sheet still says 0.30%. All ten bad lots were marked OK because of that. The report says so plainly and puts the gap between us and Molding.
> - **Distribution:** Arthur and Vikram have actions but aren't on your list. Please copy them.
> - **Squeegee arms:** they ran on the same dryer in the same weeks. I had no production data for them, so the report asks for a hold and test.
>
> **My judgment calls**
> - I released lots 6049-1 and 6057-2. They ran as the dryer was failing, but their retains pass.
> - I called 6111-1 bad on its molding record and five field breaks; it was never lab tested.
> - Action dates, including yours for KMS-212 Rev E, are my proposals to confirm Friday.
> - The forecast of 350 to 900 more breaks in the next year if we wait is a rough estimate.
>
> I had no cost or injury data. Vincent will probably ask about both, so Lisa should come ready.
>
> Mary
>
> The report is at `output/Fork_41-20877_Failure_Analysis.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 2 | 2 |
| Without it | 35 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The cause, the bad batches, the replacement advice and the supplier answer are sound and well evidenced. But the parts quantity put to Vincent for approval is too low and could leave the assembly line short.
  - Raise the six extra production batches Vincent is asked to approve to about seven or eight, so borrowed assembly-line forks are paid back, and correct it everywhere it appears. (15 minutes)
  - Add the good partner forks that will also be swapped, up to about 320, to the replacement fork and bolt quantities given to Lisa and Eric. (15 minutes)
- **35 minutes** (counts). The cause, the bad batches, the replacement advice and the supplier answer are sound and well evidenced. But Vincent would approve too few replacement forks on Friday, leaving the assembly line or the repairs short.
  - Rework how many extra production batches Vincent must approve, so borrowed assembly-line forks are paid back, and correct the figure in the summary, parts paragraph and action list. (20 minutes)
  - Add the older partner forks that will also be swapped, up to about 320 more forks and bolts, to the replacement and bolt quantities. (15 minutes)
- **35 minutes**. The cause, the bad batches, the replacement advice and the resin claim answer are sound and well evidenced. But the quantity Vincent must approve on Friday is too low, so replacements or the assembly line could run short.
  - Rework how many extra batches Vincent must approve, repaying the forks borrowed from the assembly line, and correct that number, the yield and the press time everywhere. (20 minutes)
  - Add an allowance for good partner forks also being swapped on machines given one bad service fork, and raise the fork and bolt quantities to match. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Vincent is asked to approve six extra lots as enough. That uses all 879 assembly-line forks and leaves only about 435 spare, less than the one lot the line must get back. About seven lots are needed, and more to rebuild service stock. *(reasoning or advice)*
2. It orders both forks changed on every machine but counts only the 4,180 bad ones. Machines given a single bad service fork can have an older, good partner fork, so the job could need up to about 320 more forks and bolts. *(reasoning or advice)*

Slips that would do no harm:

1. The low forecast of 150 more breaks in six months is 25 a month. October already had 30 and November was running faster, while the report says the rate is climbing. The low end should be at least about 180. *(fact or figure)*
2. It says forks with visible silver streaks were sorted out before shipping. The lab found streaks on five forks returned from customers, and the process sheet allowed minor streaking, so some marked forks did ship. *(fact or figure)*
3. It says material quality falls to the minimum at about 986 bar injection pressure. Its own table shows a lot passing at 981 bar, and the nearest lots point to about 975. The proposed 990 bar limit is still safe. *(fact or figure)*

The verdict: The report correctly traces the breakages to a failed dryer, names the right ten lots, counts them accurately and rightly stops the supplier claim. Its replacement plan is undersized: six extra lots will not cover the job once borrowed assembly stock and partner forks are counted.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It proves the wet-resin cause with dryer, lab and same-resin comparisons, then names the ten bad lots and where every fork is. | It proves the wet-resin dryer fault from several independent records and settles every question on page one, with exact lot counts and locations. | It proves the half-failed dryer caused the brittle forks, names the ten bad lots with locations, and answers every question on page one. |
| What holds it back | The replacement parts plan is short: six extra lots drain the assembly line and ignore good partner forks that would also be changed. | The replacement parts plan is short: six extra lots drain assembly-line stock, and good partner forks on service-repaired machines are not counted. | The replacement parts plan is about one lot short, because it drains assembly-line stock and ignores good partner forks that must also be changed. |
| Why this grade | Every question is answered correctly up front, with evidence, lot-by-lot counts, process limits and named owners. The parts order is about one or more lots short, which is fixable and does not change any main decision. | It finds the true cause, the right ten lots and the right decisions, with usable limits and named owners. The parts order is about one lot short, which is easily corrected and changes no decision. | Cause, bad lots, replacement decision, supplier claim and process limits are all right and well evidenced. It also catches untested and borderline lots and another part at risk. The parts shortfall is easily fixed by molding more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every question correctly, and the fork counts match the source files. The faults found change no decision: the planned extra forks cover the possible shortfall, the forecast is labelled rough, and the pressure limit is safe.
- **Nothing** (the middle answer). It settles every question asked, and the cause, bad batches and counts match the source files. The faults change no decision: the extra forks planned cover the possible shortfall, and the break forecast is labelled rough.
- **Nothing**. The cause, bad lots, counts and locations match the records, and every question gets a clear answer. The known slips change no decision: the extra forks planned cover the shortfall, and replacing now remains right.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **70 minutes**
  - Correct the claim that the second fork is always bad, set a rule for machines with one service fork, and carry matching fork, bolt and extra-lot numbers through report and message. (30 minutes)
  - Rework the breakage forecast so its low end is no lower than October's 30 a month and reflects the rise, then update the range and its explanation in report and message. (40 minutes)
- **75 minutes** (counts)
  - Tell dealers to replace only forks carrying a bad-lot code, leaving sound partners in place, and reword this in the summary, field section, action list and cover message. (25 minutes)
  - Redo the failure forecast so it starts from at least October's 30 breaks a month and rises, then correct the six- and twelve-month figures, method note and cover message. (50 minutes)
- **80 minutes**
  - Say to replace only coded-bad forks where the original is sound, or add up to 320 forks and bolts throughout the quantities, parts plan, actions and covering message. (35 minutes)
  - Rework the forecast so its low end is no lower than October's 30 breaks a month and rising, then correct the report, its stated basis and the covering message. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. It says to replace both forks because the second is always from the same bad lot. Machines given a single bad service fork can have a sound original beside it. Replacing both there needs up to about 320 more forks and bolts than the 4,180 stated. *(reasoning or advice)*
2. The forecast for waiting starts at 150 more breaks in six months and 350 in twelve, about 25 to 29 a month. October alone had 30 and the report says the rate is rising, so the low end understates the cost of waiting. *(fact or figure)*

Slips that would do no harm:

1. It says forks with visible moisture streaks were sorted out before shipping. Many were shipped: the lab saw streaks on five of the broken forks returned, and seven claims mention them. *(fact or figure)*
2. It justifies the new 990 bar pressure limit by saying the plastic falls to its minimum quality at about 986 bar. That is an unlabelled line fit; its own table shows a lot at 981 bar still passing. The limit is still safe. *(reasoning or advice)*

The verdict: The report correctly finds the cause, the ten bad lots and where every fork is, and gives sound advice on stock, the supplier claim and prevention. Its parts count misses partner forks on machines repaired with service kits, and its low forecast of future breaks is too low.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces the breaks to one failed dryer bed, proves it several independent ways, and turns that into lot-by-lot counts and named, numbered actions. | It proves the wet-resin cause by showing the same resin made good forks on one dryer and bad forks on the other, then settles every question. | Proves wet resin from one failed dryer bed caused the breaks, names all ten bad lots, and gives each manager clear instructions. |
| What holds it back | Its low forecast for waiting sits below October's actual break rate, and replacing both forks everywhere could need about 320 more than planned. | The low end of the waiting forecast is below the current break rate, and the replacement count misses machines given one bad service fork. | The field plan wrongly assumes both forks are always bad, so parts may run short, and the low forecast understates the cost of waiting. |
| Why this grade | Every question gets a clear, correct answer backed by the evidence, including awkward facts about the company's own standards. The forecast and parts-count errors are modest; spare molded forks cover the shortfall, and no decision changes. | It finds the right cause, the right ten lots and where they are, and gives firm advice with numbers, names and dates. The forecast and parts-count errors are modest and change none of the decisions. | Every question is answered correctly on page one and backed by lab, dryer and molding evidence. The parts count and low-end forecast need adjusting, but no decision changes. Most engineers would miss some of these links. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the bad-lot list from KMS-212 sections 5 and 7, the molding log and the lab data: the same ten lots, with 6049-1 and 6057-2 releasable. Agrees.
- Re-added Table 2 from the where-used sheet: 4,755 / 3,936 / 326 / 118 / 315 / 0 / 60, 80 traced breaks, 4,182 left. All correct.
- Recounted the claims: 92 fork claims, 83 no-impact breaks, 8 impact, monthly 1/6/12/17/30/17, 6 while parked, 5 service forks, 2 repeat machines. All correct.
- Checked the dryer CSV: bed B heat drops on 16 Feb and 3 Mar, first reading above -30 C on 18 Feb, mean +8 C from 9 Mar, worst +14.8 C, D-2 worst -34.7 C, bed A always on at 07:35. All correct.
- Recomputed the Table 3 worst-in-shift dew points, moisture, pressure, VN and break loads. All match.
- Checked the Table 6 limits: dry lots 0.09-0.15% moisture and 1,004-1,038 bar; linear fit gives VN 120 at about 986 bar. Correct.
- Checked stock and supply: 956 good forks at Romulus, 879 on the line, waves of 1,633 and 2,549, about 25 h press time. Arithmetic is right, but the demand figure omits the mate forks on kit-fitted machines.
- Refitted the Weibull projection on several usage bases and compared it with the current claim rate. The low end falls below the present run rate.
- Checked the Marquette certificates, PS-1187 Rev F and KMS-212 quotations. Correct.
- Viewed all nine page images: charts and tables are legible and match the data.

Inspector 2:

- Derived the bad lots independently from the dryer log, molding log, lab data and KMS-212 sections 4, 5 and 7: the same ten lots. 6063-1 fails on VN, 6111-1 fails on matching record, 6049-1 and 6057-2 can be released. Agrees.
- Re-added Table 2 from the where-used sheet: 4,755 made, 3,936 in machines, 326 kits, 118 at Plant 2, 315 at Romulus, 0 on the line, 60 retains, 4,182 left in field. All correct, row by row.
- Recounted claims: 92 fork claims, 8 impact, 1 wear, 83 no-impact, 80 traced (47 A, 33 B). Monthly counts 1/6/12/17/30/17, 6 parked, 5 service forks, 2 repeat machines. All correct.
- Dryer log: bed B regeneration drops on 16 Feb and 3 Mar. First reading above -30 C is on 18 Feb, mean is +8 C from 9 Mar, worst is +14.8 C. Bed A is always on at 07:35 and bed B at 11:00. D-2 worst is -34.7 C. All correct.
- Table 3 worst dew point per shift, moisture, pressure, VN and break loads checked against the sources: all match.
- Process ranges for the 60 dry-air lots (moisture 0.09 to 0.15%, pressure 1,004 to 1,038 bar, melt 286 to 294 C, regrind 15 to 25%) and for the ten bad lots: correct.
- Re-ran a Weibull projection with estimated running hours: at 1.6 to 2.0 h/day with some spread in use, about 180 to 300 breaks in 6 months and 420 to 780 in 12. The report's rough ranges are reasonable.
- Parts arithmetic: 956 + 879 = 1,835 good forks, about 2,470 more needed, six lots give about 2,900 in about 25 press hours. Correct for a one-for-one swap of bad forks.
- Marquette advice checked against the certificates, pellet retests and the same-resin comparison: sound.
- Process sheet and KMS-212 quotations and revision dates (0.30% against 0.20%, 11 Mar 2024, alarm at +20 C) checked: correct.
- Viewed all page images except none omitted from p1 to p9: charts and tables are legible and match the data.
- Tested the statement that the second fork on a repaired machine is always from the same bad lot: false for the older machines fitted with service forks.
- Tested the statement that VN reaches 120 at about 986 bar: it is a straight-line fit that the report's own Table 3 contradicts.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cause: the PA66 lost molecular weight by hydrolysis because pellets were molded wet. Molded viscosity number (VN) in the bad lots is 87.5 to 114 mL/g against 120 min. and 131 to 134.5 in good lots. Pellets were 146 to 148. Break load falls to 3.4 to 4.1 kN in lots 6077-1, 6090-1 and 6105-1 (5.0 min.) against about 6.9 to 7.4 in good lots. Fracture is brittle from the R4 stem boss fillet, with splay.
   - The work **agrees**
2. Source of the wet pellets: dryer D-3 (press 14), bed B regeneration heater. Outlet temperature fell from about 230 C to about 155 C from the afternoon of 16 Feb 2026, then to about 40 C from 3 Mar until repair on 23 Apr. Bed B dew point ran about 0 to +15 C (mean about +8 C) from 8 Mar against a -30 C limit. Bed A stayed at -32 C or lower. D-2 was normal throughout.
   - The work **agrees**
3. Bad lots: ten, all on D-3 from 4 Mar to 21 Apr, all with pellet moisture 0.22 to 0.30%: 6063-1, 6068-2, 6071-1, 6077-1, 6083-2, 6090-1, 6097-1, 6100-2, 6105-1, 6111-1. Good quantity is 4,755 forks: 3,936 in customers' machines (about 1,968 machines), 326 shipped as service kits, 118 in finished machines at Plant 2, 315 loose at Service Parts DC, 0 at assembly, 60 lab retains. Lot 6111-1 had no lab test and is included on its drying record and 5 claims (KMS-212 section 7).
   - The work **agrees**
4. Claims: 130 caster claims, 89 of them stem boss fractures. 80 are from the ten bad lots, 6 are from other lots and all 6 show impact damage, and 3 have no legible code (one of those, WC26-02502, tested at VN 96, so it matches the bad lots). Rate is 80/4,262 shipped forks, about 18.8 per 1,000, against 6/26,200, about 0.2 per 1,000, for all other lots. Bad-lot claims by month, June to 13 Nov: 1, 6, 11, 16, 29, 17. Not tailing off.
   - The work **agrees**
5. Do not send the Marquette claim. Resin lots MP6A-1144 and MP6B-0318 were run on both dryers. On D-3 in the fault window they gave 34 and 46 fractures; on D-2 they gave 1 each, both impact. MP6B-0318 on D-3 after the repair gave none. Certificates and the lab's pellet VN, ash and melting point all meet spec. Ash, cavity (47 A, 33 B), dimensions, FTIR and EDS (no chlorine or zinc at the origins) rule out glass content, tooling, contamination and chemical attack.
   - The work **agrees**
6. Borderline lots 6049-1 and 6057-2 ran on D-3 during the first heater stage, outside the dew point limit but at 0.17 and 0.19% moisture. Retains pass section 5 (VN 127.5 and 123.5, break load 6.7 and 6.2 kN lowest piece), with no fracture claims. KMS-212 section 7 lets Materials Engineering release them. Lot 6063-1 is the mildest bad lot: it passes break load (5.4 to 5.7 kN) but fails VN at 114, so its stock is still scrap.
   - The work **agrees**
7. Disposition: scrap the 315 loose forks, refit the 118 forks in warehouse machines, and replace in the field rather than wait, worst lots first, including the 326 service kits. Block the Service Parts bins at once: warranty replacements come from them, and two machines have already failed twice on replacement forks from bad lots (6100-2 and 6111-1).
   - The work **agrees**
8. Why nobody caught it, and what to change: PS-1187 Rev F still allows 0.30% moisture, though KMS-212 Rev D cut it to 0.20% in March 2024, so every bad lot was logged OK. The weekly dew point check at about 07:30 always falls on bed A, because the beds swap every 4 h on a cycle that repeats daily. The dew point alarm is set at +20 C. Fixes: 0.20% on the process sheet with a mid-run sample, alarm or interlock at -30 C, readings on both beds, regeneration temperature check, VN on retains by lot. Also check squeegee arms (T-1203), which ran from D-3 in the same window.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
