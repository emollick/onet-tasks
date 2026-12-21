# Build the fuel cell sweeper interface issues list

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › everyday assignment for O\*NET task 16411

> **O\*NET task:** Identify or define vehicle and system integration challenges for fuel cell vehicles.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a fuel cell street sweeper design against the module and chassis makers' requirements, then list each integration problem with a proposed fix, owner and deadline. |
|:---|:---|
| Employer (invented) | Islais Sweeper & Body Works, Inc., San Francisco, CA |
| To hand over | Excel workbook with interface compliance matrix and integration issues list |
| Time a person needs from scratch | **26 hours** (three estimates: 25, 26, 28) |
| Left for a person after the AI | **42 minutes**, so 97.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 35 minutes, 42 minutes, 42 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Crabtree, Director of Vehicle Engineering <k.crabtree@islais-sbw.com>  
> **To:** Minh Scott, Fuel Cell Systems Engineer <m.scott@islais-sbw.com>  
> **Cc:** Betty Ellis, Program Manager, ZR7-FC  
> **Date:** Monday, 13 July 2026, 8:12 AM  
> **Subject:** ZR-7 FC: interface matrix and integration issues list for Gate 2
>
> Minh,
>
> The Gate 2 integration review for the ZR-7 FC sweeper is on Thursday, 23 July. Before then I need a complete account of where the Rev B layout and the Corvane chassis do not yet suit the Stannard FS70-HD module, and what we propose to do about each point.
>
> Please complete form EF-114 for this vehicle as document ZR7-FC-ICM-01, Rev A:
>
> 1. The interface compliance matrix, covering every numbered requirement in the Stannard installation document and every numbered limit in the Corvane extract. Assess the design as it stands today, at the design conditions on the data sheet.
> 2. The integration issues list, with a severity, a proposed resolution, an owner and a gate for each issue. Where a resolution for one issue makes another worse, please say so. The review will spend most of its time on those.
>
> Please check axle loads, cooling capacity and module output current by calculation, and show the basis in the matrix.
>
> Three items are still with others and appear on the Open data tab. Please carry them as open and do not wait for them.
>
> Kindly return the completed form as one Excel workbook (.xlsx) by end of day on Friday, 17 July. Betty will circulate it to Marvin, Glenda, Opal, Julia, Jacqueline and Ann ahead of the review, and each of them will work from the issues assigned to them.
>
> The following are attached:
>
> - Stannard installation interface requirements, Rev F
> - Corvane body builder guide, extract
> - Vehicle interface data sheet, Rev C
> - Bay layout drawing ZR7-FC-1002, Rev B
> - CAN message list
> - Tamarack radiator data sheet
> - Layout walk notes, 8 July
> - Form EF-114, Rev D (blank)
>
> Regards,
>
> Kathryn Crabtree  
> Director of Vehicle Engineering  
> Islais Sweeper & Body Works, Inc.  
> San Francisco, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_E7\_Body\_Builder\_Guide\_extract.pdf](inputs/Corvane_E7_Body_Builder_Guide_extract.pdf) · PDF, 44 KB
- [EF-114\_RevD\_interface\_matrix\_and\_issues\_form.xlsx](inputs/EF-114_RevD_interface_matrix_and_issues_form.xlsx) · Excel workbook, 12 KB
- [FS70-HD\_Installation\_Interface\_Requirements\_RevF.pdf](inputs/FS70-HD_Installation_Interface_Requirements_RevF.pdf) · PDF, 75 KB
- [Tamarack\_TX-1010\_radiator\_data\_sheet.pdf](inputs/Tamarack_TX-1010_radiator_data_sheet.pdf) · PDF, 127 KB
- [ZR7-FC-1002\_RevB\_FC\_bay\_layout.pdf](inputs/ZR7-FC-1002_RevB_FC_bay_layout.pdf) · PDF, 47 KB
- [ZR7-FC-DS-01\_RevC\_vehicle\_interface\_data.xlsx](inputs/ZR7-FC-DS-01_RevC_vehicle_interface_data.xlsx) · Excel workbook, 17 KB
- [ZR7-FC\_CAN\_message\_list.csv](inputs/ZR7-FC_CAN_message_list.csv) · CSV table, 5 KB
- [ZR7-FC\_layout\_walk\_notes\_2026-07-08.docx](inputs/ZR7-FC_layout_walk_notes_2026-07-08.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ZR7-FC-ICM-01\_RevA\_interface\_matrix\_and\_issues.xlsx](output/ZR7-FC-ICM-01_RevA_interface_matrix_and_issues.xlsx) · Excel workbook, 45 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathryn,
>
> I've completed form EF-114 as ZR7-FC-ICM-01 Rev A, in one Excel workbook ready for Betty to circulate. Rev B does not yet suit the module. Of the 62 numbered requirements, 31 are met, 28 are not, and 3 are open on outside data. These make 26 issues, four of them severity 1.
>
> **The three calculations you asked for**
>
> | Check | Result | Limit | Margin |
> |---|---|---|---|
> | Front axle, tank full and hopper empty | 5,510 kg | 5,443 kg | −67 kg |
> | Rear axle, tank full and hopper full | 9,294 kg | 9,526 kg | +232 kg |
> | Gross weight | 14,665 kg | 14,969 kg | +304 kg |
> | Cooling when sweeping, 40 °C, end of life | 79.7 kW | 93 kW | −13.4 kW |
> | Cooling in transport, 40 °C, end of life | 90.5 kW | 93 kW | −2.6 kW |
> | Module current at 504 V | 138.9 A | 125 A (chassis port) | −13.9 A |
>
> Cooling passes with a new module, so trials will not show the shortfall.
>
> **Severity 1 issues**
> - The front axle is overloaded.
> - The hydrogen relief valve is set at 18 bar against a limit of 16.
> - There is no hydrogen detector in the fuel cell bay.
> - The crash signal is still unknown.
>
> Stannard will not grant a concession on the last three.
>
> **Decisions for 23 July**
> 1. **Should the fuel cell radiator move off the nose?** I propose that it does. A thicker core in the present place adds about 20 kg to the overloaded front axle and further restricts air to the chassis radiator. Rev B shows no space for a moved radiator, so Marvin would need to find one by 7 August. The fallback is full output only up to about 35 °C, which does not cover Fresno.
> 2. **Can the body move about 80 mm rearward, with a target to remove 50 kg?** Even with the radiator moved, only about 30 kg is spare on each axle.
> 3. **Can the hydrogen rack go up 25 mm?** The anti-vibration mounts use up the height needed to service the module.
> 4. **Do we order Corvane's extended-power option (K7) and change the yard rule on the battery master switch?** K7 alone does not work, because the switch cuts the supply at once. More than 25 interrupted stops in a year ends the stack warranty.
>
> The radiator needs a 10-week cleaning option. Ordered at Gate 3, it arrives on 6 November, ten days before first power-on.
>
> **Assumptions to check**
> - The fixes add about 60 kg in total; this is my estimate.
> - The moved radiator sits 1,600 mm behind the front axle.
> - The 24 V converter is 90 % efficient.
> - The vibration result with mounts, the larger air duct and the coolant conductivity trip points are also estimates, marked as such.
> - Owners and gates are my proposals. No issue is set for Gate 5, because Stannard wants concessions requested before first power-on.
>
> I added two tabs to the form: Trade-offs, which lists where one fix makes another worse, and Calculations, which holds the working. "Prepared by" shows Minh Scott, as addressee of your request.
>
> The workbook is `output/ZR7-FC-ICM-01_RevA_interface_matrix_and_issues.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 42 minutes | 2 | 0 |
| Without it | 60 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every requirement is covered, the key calculations are right and conflicts between fixes are laid out for decision. The two slips affect a fallback's half-degree margin and a wiring detail its owner will settle in design.
- **Nothing** (the middle answer). Every requirement is covered, the key calculations hold, and the conflicts between fixes are laid out for decision. The slightly optimistic 35 °C figure and the loose power-supply cross-reference concern proposals the review will settle anyway.
- **35 minutes**. Every requirement is covered, and the main calculations and conflicts are sound. Two proposals going to the review are wrong as written: one shutdown fix contradicts another, and the cooling fallback wrongly clears San Francisco. Both are quick corrections.
  - Make the backup-power proposals agree: show how the body controller stays powered after the master switch is opened, and adjust the converter, battery and load figures to suit. (20 minutes)
  - Correct the cooling fallback: with the radiator maker's tolerance, full output holds only to about 34.5 °C, so San Francisco does not pass. Change the issue, trade-off and calculation entries. (15 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**
  - Recalculate the full-output temperature limit with the 3 % tolerance and thinner air, then correct the fallback, the San Francisco claim and the matching trade-off question. (20 minutes)
  - Rewrite I-16 so the body controller also runs from the buffered supply the master switch cannot cut, check battery size and loads, and align I-17 and the trade-offs. (30 minutes)
- **60 minutes** (counts)
  - Recalculate the full-power temperature limit with the 3 % tolerance and altitude, then correct the fallback, the San Francisco verdict and the matching trade-off question. (20 minutes)
  - Move the body controller onto the new battery-backed supply that the master switch cannot cut, recheck battery size and loads, and align both issues and their trade-off entries. (40 minutes)
- **60 minutes**
  - Recalculate the full-output temperature limit with the 3 % tolerance and thinner air, then correct the fallback, the San Francisco verdict and the matching trade-off question. (25 minutes)
  - Specify in I-16 a supply for the body controller that the master switch cannot cut, such as the buffer battery through a small converter, then align I-17 and the trade-offs. (35 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The cooling fallback promises full output up to 35 °C and says San Francisco "just passes". That ignores the radiator maker's 3 % tolerance, which the same entry quotes. With it, the limit is about 34.5 °C, or lower at altitude, so San Francisco fails. *(reasoning or advice)*
2. Issue I-17 relies on I-16 to power the body controller from a supply the master switch cannot cut. I-16 leaves the controller on the switched 12 V feed, so opening the switch still kills the controller that requests the shutdown hold. *(reasoning or advice)*

The verdict: A complete, accurate check of all 62 requirements, with sound calculations and clear conflicts between fixes. Two proposed fixes need correcting before the review: the 35 °C cooling fallback has no safety allowance, and the shutdown power fix leaves the controller on the switched supply.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | Covers every numbered requirement with correct calculations, and ranks in numbers how each fix affects other interfaces, with the decisions needed at the review. | It checks all 62 numbered requirements correctly and shows, in numbers, how each proposed fix affects weight, cooling, clearance and electrical limits. | Checks every numbered requirement against the sources with shown arithmetic, then sets out in numbers how fixing one issue worsens another. |
| What holds it back | Two fallback or fix details fail: San Francisco cooling ignores the radiator tolerance, and the body controller still loses power at the master switch. | The fallback cooling limit ignores the radiator tolerance, and the shutdown fix relies on a controller supply that the 24 V resolution never provides. | The cooling fallback claims San Francisco passes at 35 °C without the radiator tolerance, and the shutdown fix leaves the body controller on switched power. |
| Why this grade | All 62 requirements are assessed, and the axle, cooling and current checks are right. The trade-offs tab gives the review what it needs. The two flawed proposals need correcting but do not change the main findings. | Every requirement is covered, the key calculations are right and shown, and a ranked trade-offs sheet gives the review its decisions. The two mistakes affect a fallback and one fix's details, both correctable in the meeting. | All 62 requirements are assessed, the three requested calculations hold up, and the trade-offs tab gives the review clear decisions. Two proposed fixes contain real slips, but both are correctable at the meeting and the non-compliances themselves are right. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 62 requirements are covered, and the key calculations and conflicts between fixes hold up. The cooling fallback is slightly optimistic, but the same entry states the tolerance and altitude losses, and the recommended fix doesn't change.
- **Nothing** (the middle answer). Every requirement is assessed, the three calculations hold, and the conflicts between fixes are clear. The cooling wording is slightly optimistic, but the allowances appear beside it and the radiator decision would not change.
- **Nothing**. Every requirement is assessed, the three calculations hold up, and conflicts between fixes are clearly set out. The cooling statements are slightly optimistic, but the tolerance and altitude effects are disclosed and the recommended decision stays the same.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**
  - Recalculate the fallback temperature limit with radiator tolerance and thinner air, then correct it, including the San Francisco claim, in the calculations, issues list, trade-offs and message. (25 minutes)
  - Replace the claim that a new module passes with "marginal, may fail at 40 °C and 650 m", quoting 75.3 and 73 kW against 76, in message, issues list and calculation note. (10 minutes)
- **42 minutes** (counts)
  - Recalculate the fallback temperature with tolerance and altitude, then correct the 35 °C limit, linked 60 kW figure and San Francisco verdict in calculations, issue I-10, trade-offs and message. (30 minutes)
  - Reword the message, issue I-10 and the calculation note to say a new module's cooling is marginal and may fail at 40 °C and 650 m, quoting 75.3 and 73 kW against 76. (12 minutes)
- **42 minutes**
  - Recalculate the fallback's temperature limit with maker's tolerance and altitude, then replace 35 °C and the San Francisco claim with about 33–34.5 °C in the workbook and message. (30 minutes)
  - Reword the message, issues list and calculation note to say a new module's cooling is marginal and may fail at 40 °C and 650 m, quoting 75.3 and 73 kW against 76. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The fallback promises full output up to about 35 °C and says San Francisco just passes. That ignores the radiator maker's 3 % tolerance and altitude, which the preferred fix includes. On equal terms the limit is about 33 to 34.5 °C. *(reasoning or advice)*
2. The message says flatly that cooling passes with a new module. The workbook's own altitude-corrected figure is 75.3 kW against 76 kW needed, or about 73 kW with the maker's tolerance. It should say marginal, possibly failing, at 40 °C and 650 m. *(reasoning or advice)*

The verdict: A complete, accurate check of all 62 requirements, with sound calculations and a clear account of how fixes conflict. Its weak point is cooling: the fallback temperature limit and the claim that a new module passes are both too optimistic.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | better | about the same |
| What it does best | It checks all 62 requirements with shown working and sets out, in numbers, where fixing one problem worsens another. | Checks all 62 requirements with traceable numbers, then shows in figures how each proposed fix worsens other problems, as the review needs. | It checks all 62 requirements with traceable numbers and shows, in figures, where fixing one problem worsens another. |
| What holds it back | Cooling claims are too confident: the 35 °C fallback and the new-module pass ignore altitude and the radiator maker's tolerance. | It overstates cooling: the 35 °C fallback and the new-module pass ignore altitude and radiator tolerance that its own calculations show matter. | It overstates cooling in two places: the 35 °C fallback and the new-module pass ignore altitude and the radiator maker's tolerance. |
| Why this grade | Complete and usable at the review. It catches the hidden problems, gets axle load, cooling and current right, and frames clear decisions. The optimistic cooling statements need correcting but do not change the main findings or the recommended fix. | Every requirement is assessed, the three requested calculations are sound, and conflicts between fixes are quantified with clear decisions. Two cooling claims are too confident, but the shortfall and the recommended fix still stand. | Every requirement is assessed, the three requested calculations are right, and the fixes are practical with owners and dates. Two cooling statements are too optimistic, but the main cooling failure and the preferred fix still stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Axle loads recalculated from the Weights tab: case A front 5,510.2 kg, case B rear 9,293.5 kg, gross 14,665 kg. All match the submission
- Load-move options recalculated (radiator to x = 1,600, body 80 mm aft, 60 kg added): spare 29.9 kg front and 26.3 kg rear. Match
- Cooling recalculated from the Tamarack table: 2.95 x 27 = 79.65 kW sweeping and 3.35 x 27 = 90.45 kW in transport, against 93 kW. Match
- 35 °C fallback tested with the -3 % tolerance and the 650 m density correction the workbook applies to its preferred fix: it does not reach 93 kW
- Module current 70 kW / 504 V = 138.9 A, limit passed below 560 V, 63 kW at 125 A. Match
- X41 load 98 A, or 106 A with a converter; insulation 400 in parallel with 1,500 = 316 kΩ against a 353 kΩ trip. Match
- Pitch 15.77°, roll 5.14°, installed-angle window 1.0 to 1.23°, bay height stack and header tank level checked against drawing Rev B. Match
- Matrix coverage: 55 Stannard and 7 Corvane requirements, all 62 present in document order; 31 C, 28 NC, 3 O, as the message says
- Matrix issue numbers against Issues tab requirement IDs: all 26 issues agree both ways; four are severity 1
- CAN list: 7 body controller messages on 0xA5, charge current limit missing from the body bus, heartbeat 100 ms. All correct
- Dates: 10 weeks from 28 August is 6 November; 15 working days from 7 August is 28 August. Correct
- Guide tab is identical to the blank EF-114 Rev D; sampled page images are readable with no lost text

Inspector 2:

- Requirement coverage: 55 Stannard and 7 Corvane IDs are all present and in order; 31 C, 28 NC and 3 O match my own assessment
- Axle loads recalculated: front 5,510 kg, rear 9,294 kg, gross 14,665 kg; all correct, as are the body and radiator shift ranges
- Nominal cooling recalculated: 79.65 kW sweeping and 90.45 kW transport; correct on the maker's table at 1.10 kg/m³
- Cooling rerun with the maker's −3 % tolerance and 650 m altitude: the new-module pass and the 35 °C fallback do not hold
- Moved radiator at 4.5 m/s, with tolerance and density applied: 94.4 kW, as stated
- Module current 138.9 A, 560 V crossover and 63 kW at 125 A: correct
- X41 load, insulation in parallel (316 kΩ, trip at 4.3 µS/cm) and hold times: correct
- Pitch, roll, height stack, mount clearances, header tank level and exhaust-to-intake distance checked against drawing Rev B: correct
- Air restriction, C1 temperature, hydrogen pressure range, louvre area and relief valve: correct
- CAN list checked for bit rate, 0xA5 use (7 messages), missing charge limit and 100 ms heartbeat: correct
- Radiator lead time (28 Aug plus 10 weeks is 6 Nov) and AE-12 15-working-day timing: correct
- Issue cross-references, owners, gates, severity counts and the three open items are complete; the page images I opened (Matrix p3, Issues p7, Trade-offs p9) are legible

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Matrix has 62 rows: 55 Stannard requirements (MEC 9, AIR 6, HYD 7, EXH 4, CLT 7, HVE 5, LVC 5, COM 6, ENV 4, SVC 2) and 7 Corvane limits (BB-01 to BB-07). Result: 31 compliant, 28 not compliant, 3 open. Not compliant: MEC-03, 06, 07; AIR-01, 02, 04, 05; HYD-03, 06; EXH-02; CLT-01, 03, 04, 05; HVE-03, 05; LVC-01, 02, 03; COM-01, 02, 03, 04; ENV-03; SVC-02; BB-02, 05, 06. Open: HYD-05, LVC-05, BB-07.
   - The work **agrees**
2. Cooling (CLT-01): air into the HT core is 40+3+5 = 48 °C, so the temperature difference is 75-48 = 27 K. Sweeping: 2.95 kW/K x 27 = 79.7 kW against 93 kW, short 13.3 kW. At 50 km/h: 3.35 x 27 = 90.5 kW, short 2.5 kW. Needed: 3.44 kW/K. Full output while sweeping is possible only up to about 35.5 °C ambient.
   - The work **agrees**
3. Axle loads: hopper empty, water full: GVW 11,765 kg, front 5,510 kg (67 kg over the 5,443 kg limit), rear 6,255 kg. Hopper at design load: GVW 14,665 kg (304 kg margin), front 5,371 kg (72 kg margin), rear 9,294 kg (232 kg margin). The empty hopper is the worse case for the front axle, and a larger radiator at x = -700 makes it worse.
   - The work **agrees**
4. Module current (HVE-03, BB-06): 70 kW / 504 V = 138.9 A against 125 A continuous at port X52, short 13.9 A. At 125 A output is 63 kW at 504 V; 70 kW needs 560 V or more.
   - The work **agrees**
5. Pitch (MEC-07): atan(0.245) = 13.8° plus 2.0° installed = 15.8° against 15.0°, rear low going uphill. Reducing the installed angle to about 1.0° gives 14.8° and still meets MEC-09 (1 to 3°).
   - The work **agrees**
6. Top clearance and vibration interact (MEC-03, MEC-06): 185 mm against 250 mm, short 65 mm. Vertical vibration 1.6 g rms against 1.2 at 40 Hz. The resilient mount kit (14 Hz, ratio 2.9) addresses vibration but adds 15 mm to every clearance: bay height needed is 265+660+55 = 980 mm against 885 mm, short 95 mm, with only 80 mm between bay roof and hydrogen rack. End and side clearances still pass with the mounts (229/215, 70/65).
   - The work **agrees**
7. Cathode air: restriction 0.5+1.9+0.85 = 3.25 kPa against 3.0 (element 7014-310 gives 2.85 and adds the missing adsorption stage); inlet 40+8 = 48 °C against 45 °C, about 6 % derate; intake at 1,250 mm against 1,500 mm and 900 mm from the blower discharge against 1,000 mm.
   - The work **agrees**
8. Electrical and controls: module at 400 kΩ in parallel with chassis 1,500 kΩ is 316 kΩ, below the 353 kΩ chassis trip (limit 250 kΩ), and the body builder cannot change it. 12 V feed only, no 24 V; 840 W is at least 70 A, plus 28 A = 98 A or more against 80 A. Key-off holds 10 s (HV) and 30 s (12 V) against 240 s below 5 °C; option K7 gives 300 s but the master switch still cuts X41. CAN is 250 against 500 kbit/s, address 0xA5 is already the body controller, charge current limit is not passed to the body bus, heartbeat is 100 ms against 50 ms.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
