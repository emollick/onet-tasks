# Model and settle a towed-bird rig

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Aerospace Engineers](../README.md) › demanding assignment for O\*NET task 1339

> **O\*NET task:** Formulate mathematical models or other methods of computer analysis to develop, evaluate, or modify design, according to customer engineering requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a computer model of a helicopter-towed survey bird, check it against flight data, and use it to choose the rig and crew limits for a new contract. |
|:---|:---|
| Employer (invented) | Turnagain Airborne Geophysics, LLC, Anchorage, AK |
| To hand over | Runnable model (Python or Excel) and a memo of up to four pages |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **55 minutes**, so 96.7% of a person's time is saved (three judges: 37 minutes, 55 minutes, 55 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order ENG-0212**  
> **Opened by:** Victoria Garza, Engineering Manager, Turnagain Airborne Geophysics, Anchorage  
> **Opened:** Wednesday 4 March 2026, 08:10  
> **Priority:** High  
> **Subject:** KTW-2 tow rig for Melozitna Block 2
>
> Melozitna's new spec (Exhibit B, attached) asks for more separation between ship and bird than we have ever flown, in colder air. I need the rig settled from analysis. There is no flying before the trucks leave on Monday 23 March. Terrence starts cutting line on Monday 9 March.
>
> Build a model of the line and bird in steady tow. Tie it to the July 2025 flight data. Then use it to pick the rig.
>
> Send me two things:
>
> 1. **The model.** A Python script or an Excel workbook, your choice. Inputs where we can see and change them, so Jean or Terrence can rerun it for another line length or another bird. Include the comparison with the July runs.
> 2. **A memo to me, four pages at most, .docx or PDF.** I will forward it to Raymond and Terrence, and Susan will use it for her letter to Melozitna. It needs:
>    - The rig to build: line and length, fairing or no fairing, ballast in each bay, weak link. Enough detail that Terrence can build from it without coming back to you.
>    - Where that rig stands against every limit that applies to it.
>    - The speed and wind limits the crew will fly to, from -30 °C to 0 °C, in a form they can use in the cockpit. If we have to ask Melozitna for anything, say exactly what.
>    - An answer to Raymond. He wants the 40 m line we already have. His email is attached.
>    - Anything we should settle or check before the bird goes on survey.
>
> Use what is on the shelf or can be here before the trucks leave. Our design standard DS-07 applies.
>
> Files attached:
>
> - `MMI-2026-014_Exhibit_B_Technical_Spec_Rev2.pdf`
> - `Young_re_Block_2_tow_line.eml`
> - `KTW2-100_Bird_GA_Rev_D.pdf`
> - `KTW2_weight_and_balance.xlsx`
> - `KTW2_run_cards_Jul2025.xlsx`
> - `KTW2_tow_flights_Jul2025.csv`
> - `RLC-02_Supplement_4_KTW_towed_birds.pdf`
> - `Tow_gear_stock_2Mar2026.xlsx`
> - `Halvorsen_FS-80_fairing_PDS-0880.pdf`
> - `DS-07_Towed_System_Design_Standard_Rev3.docx`
>
> I need both by end of Friday 6 March.
>
> Victoria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-07\_Towed\_System\_Design\_Standard\_Rev3.docx](inputs/DS-07_Towed_System_Design_Standard_Rev3.docx) · Word document, 38 KB
- [Halvorsen\_FS-80\_fairing\_PDS-0880.pdf](inputs/Halvorsen_FS-80_fairing_PDS-0880.pdf) · PDF, 37 KB
- [KTW2-100\_Bird\_GA\_Rev\_D.pdf](inputs/KTW2-100_Bird_GA_Rev_D.pdf) · PDF, 4 KB
- [KTW2\_run\_cards\_Jul2025.xlsx](inputs/KTW2_run_cards_Jul2025.xlsx) · Excel workbook, 34 KB
- [KTW2\_tow\_flights\_Jul2025.csv](inputs/KTW2_tow_flights_Jul2025.csv) · CSV table, 253 KB
- [KTW2\_weight\_and\_balance.xlsx](inputs/KTW2_weight_and_balance.xlsx) · Excel workbook, 23 KB
- [MMI-2026-014\_Exhibit\_B\_Technical\_Spec\_Rev2.pdf](inputs/MMI-2026-014_Exhibit_B_Technical_Spec_Rev2.pdf) · PDF, 5 KB
- [RLC-02\_Supplement\_4\_KTW\_towed\_birds.pdf](inputs/RLC-02_Supplement_4_KTW_towed_birds.pdf) · PDF, 5 KB
- [Tow\_gear\_stock\_2Mar2026.xlsx](inputs/Tow_gear_stock_2Mar2026.xlsx) · Excel workbook, 26 KB
- [Young\_re\_Block\_2\_tow\_line.eml](inputs/Young_re_Block_2_tow_line.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ENG-0212\_KTW2\_tow\_model.xlsx](output/ENG-0212_KTW2_tow_model.xlsx) · Excel workbook, 973 KB
- [ENG-0212\_KTW2\_tow\_rig\_memo.docx](output/ENG-0212_KTW2_tow_rig_memo.docx) · Word document, 147 KB

ENG-0212\_KTW2\_tow\_rig\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ENG-0212_KTW2_tow_rig_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ENG-0212_KTW2_tow_rig_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Victoria,
>
> I've done the four-page memo and the tow model, which is an Excel workbook with live formulas.
>
> **Rig to build**
> - **Line:** new TC-22, 34.4 m eye to eye. With the weak link it is 34.55 m from hook to bridle ring.
> - **Fairing:** all 40 segments, on the bottom 12 m of the line.
> - **Ballast:** 10 kg in the nose bay and 16 kg in the tail bay. Use the lead cartridges, not the steel plates.
> - **Weak link:** 6.0 kN, moved from the bird to the hook end.
>
> Everything is on the shelf. If Terrence starts Monday, the line is ready at the end of Wednesday 11 March.
>
> **Against the main limits, at 80 KIAS**
>
> | | Limit | Proposed rig | Raymond's 40 m line |
> |---|---|---|---|
> | Separation | 34.0 m minimum | 34.8 m | 37.3 m |
> | Line angle | 30° maximum | 28.3° | 39.6° |
> | Bird pitch | within 2.5° | 1.9° nose-down | 4.0° nose-down |
>
> The proposed rig also keeps the DS-07 margins. The model matches the July runs to 0.1° on line angle and 0.7 % on tension.
>
> **What needs you**
> 1. **Melozitna, by 16 March.** In cold air, 80 KIAS does not give 30 m/s over the ground into a 10 m/s wind. We need a lower limit on upwind lines: 27.1 m/s at -30 °C, rising to 29.3 m/s at 0 °C. Section 5 has text Susan can use.
> 2. **Flight manual supplement.** It does not mention line fairing or a weak link at the hook. You and Raymond should settle whether it needs a revision before the rig flies.
> 3. **First flight, before survey.** We have never flown the fairing, and its drag here is the maker's figure. If it has over 30 % more drag, we lose the DS-07 angle margin. Section 7 has the expected cockpit readings at each speed step. Please allow time on 24 March.
>
> **Tell Raymond now:** the cockpit line-angle display reads from the ship, not from true vertical. At 70 KIAS in July it showed 26°, but the true angle was 29.3°. The new card caps the display at 25°.
>
> **Not confirmed**
> - The files give no strength ratings for the load cell or swing frame. Terrence needs to check both are above 6.48 kN.
> - Magnetometer heading error has to be checked on site.
> - I left "Prepared by" blank for you to fill in.
>
> Files are in output/:
> - ENG-0212_KTW2_tow_rig_memo.docx
> - ENG-0212_KTW2_tow_model.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 4 | 2 |
| Without it | 35 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The rig is buildable, meets the limits by analysis and matches July's flights closely. The client request uses the approved top speed, as the contract's minimum-relief rule suggests. Remaining slips are small or covered by the memo's own stricter instructions.
- **35 minutes** (counts). The rig choice is sound, closely matched to flight data and ready to build. But the client letter promises speeds reachable only at the aircraft's absolute limit, and one test band slightly overruns the safety margin.
  - Rework the minimum ground speeds promised to the client, and the matching cockpit card figures, so crews can meet them at the 78-knot working speed, not the 80-knot maximum. (30 minutes)
  - Cap the acceptable line angle at 80 knots in the first-flight table at 25°, matching the memo's own never-exceed figure. (5 minutes)
- **40 minutes**. The rig choice, model and answer to Raymond are sound, so Terrence can start cutting. But the client promise leaves no speed margin, and two crew instructions conflict or mislead. Those need short corrections before the memo is forwarded.
  - Rework the client request and matching stop speeds so the promised minimum ground speeds suit the 78-knot working speed, or ask for a lower wind limit. (25 minutes)
  - Cap the first-flight line angle reading at 25° at 80 knots, so the test table agrees with the "never above 25°" rule. (5 minutes)
  - Add the high-air-pressure correction to the cockpit card, and correct the statement that a speed below the stop figure always means wind over 10 m/s. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The client is promised minimum ground speeds that need exactly 80 knots, the never-exceed speed, yet crews are told to work at 78. At 78 in the full 10 m/s headwind they fall about 0.9 m/s short. The request should use the working speed or a lower wind limit. *(reasoning or advice)*
2. The first-flight table accepts a line angle display of up to 25.3° at 80 knots, but the memo elsewhere says never above 25°. A rig could pass its acceptance flight with the required 1° safety margin already used up. The band should stop at 25°. *(reasoning or advice)*

Slips that would do no harm:

1. The cockpit card says a ground speed below the stop figure means the wind is over 10 m/s. In high pressure that is untrue: at 1040 hPa and -30 °C crews would stop at about 9.4 m/s. The card needs the pressure correction given in the client request. *(fact or figure)*
2. The memo says another bird can be tried in the workbook's "Your rig" column. That column takes only line, fairing, ballast and weak link. Bird data sits on the Inputs sheet, and changing it alters all nine rigs. *(fact or figure)*
3. The memo says that with no fairing the speed cap, set where the display reads 25°, would be 72 knots. Its own model shows 25.3° at 72, so the cap is about 71. *(fact or figure)*

The verdict: The rig is sound, buildable from stock and meets every limit the model checks, and the model matches the July flights closely. The weak spot is the client request, which promises ground speeds reachable only at the never-exceed speed; one first-flight tolerance also breaks the memo's own cap.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks a buildable rig from shelf stock that meets every analysed limit, backed by a live model matching the July flights closely. | It picks a buildable rig from stock that meets every limit, backed by a live model matching the July flights far inside tolerance. | It picks a buildable rig from shelf stock that meets every analysed limit, using a live model that matches the July flights very closely. |
| What holds it back | The ground speeds promised to the client need exactly 80 knots, while crews are told to work at 78. | Ground speeds promised to the client need exactly 80 knots, the never-exceed speed, while crews are told to work at 78. | The ground speeds promised to the client need exactly 80 knots, while crews are told to work at 78. |
| Why this grade | The rig is right, buildable and well proven, and it avoids traps many engineers would miss, such as steel ballast and the weak link position. The speed promise and first-flight band need small corrections, not a redesign. | The rig, weak link move, ballast split and reply to the pilot are right and well proven. The speed promise and one test band need small corrections, but most engineers would miss more than this. | The rig is sound and the traps in the files are caught: tilted angle display, steel plates, weak link position, cold-air speed. The speed promise and first-flight band need small corrections, but the build stands. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **37 minutes**. The rig choice, model and answer to Raymond are sound and usable. But the crew instructions omit a known tail-rotor hazard, the angle limits conflict, and the client letter promises speeds crews are told not to fly routinely.
  - Add a crew rule for flying with the empty line still hooked on: ban it, or cap speed near 35 knots, where July's whipping line settled. (10 minutes)
  - Make the line-angle rules agree: apply the 25° cockpit cap to a steady, averaged reading, and stop the first-flight acceptance band at 80 knots at 25°, not 25.3°. (12 minutes)
  - Match the client letter to how crews will fly: promised ground speeds need exactly 80 knots, but crews work at 78, so lower the figures or state the shortfall. (15 minutes)
- **55 minutes** (counts). The rig choice is sound: an independent calculation gave nearly the same angle, separation and tension. But the crew card lacks a safety rule, and the client promise and the shop's build list need small fixes before they go out.
  - Add a rule to the crew's card: no flying with the empty line on the hook, or stay below about 35 knots, because it whipped near the tail rotor in July. (10 minutes)
  - Make the ground speeds offered to the client match the 78-knot working speed, or tell the client plainly that they need the full 80 knots. (20 minutes)
  - State which shackles go where and how many, and confirm the cut length of the line with them included, before the shop cuts it on Monday. (15 minutes)
  - Make the 25° line-angle cap apply to a steady, averaged reading, and stop the first-flight acceptance band at 25° for 80 knots. (10 minutes)
- **55 minutes**. The rig choice, the model and the answer to Raymond are sound and match the July flights. A few crew, client and workshop instructions are missing or conflict, and people will act on them directly.
  - Add a crew rule for flying with the empty line on the hook: forbid it, or cap speed near 35 knots, because it whipped near the tail rotor in July. (10 minutes)
  - Reconcile the 78-knot working speed with the ground speeds offered to Melozitna, which assume 80, and correct the client text or the crew's stop rule. (20 minutes)
  - State which shackles to use, how many and where, and confirm the line's cut length allows for them before Terrence cuts on Monday. (15 minutes)
  - Make the 25° line-angle cap apply to a steady averaged reading, and stop the first-flight acceptance band at 25° for 80 knots. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo gives no rule for flying with the empty line on the hook. In July that line whipped at 60 knots on the flight home, close to the tail rotor. It should ban this or cap speed near 35 knots. *(missing)*
2. Crews are told to work at 78 knots, but the ground speeds promised to Melozitna assume exactly 80. At 78 into the full wind they fall about 0.9 m/s short, and the letter to the client does not say so. *(reasoning or advice)*
3. The cockpit card says the line-angle display must never pass 25°, yet the expected average at 80 knots is 24.3° and July readings scattered by about 0.7°. Normal flicker will break the cap. It should apply to a steady, averaged reading. *(reasoning or advice)*
4. The first-flight table accepts 24.3° plus or minus 1.0° at 80 knots, so 25.3° passes. That breaks the memo's own 25° cap and the company's safety margin. The band should stop at 25°. *(reasoning or advice)*

Slips that would do no harm:

1. The build list never says which shackles to use, how many or where. It only says to shorten the line if they add length, so the shop must settle this itself before cutting. *(missing)*
2. The memo says another bird can be tried in the workbook's 'Your rig' column. That column takes only line, fairing, ballast and weak link; bird data go on the Inputs sheet, as the workbook itself explains. *(fact or figure)*

The verdict: The model matches the July flights closely, and the chosen rig is sound, in stock and meets every limit that was analysed. The crew instructions are weaker: no rule for flying the empty line, an angle cap normal flicker will break, and client ground speeds the crew's working speed cannot meet.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks a buildable rig from shelf stock that meets every limit it could check, using a model that matches the July flights closely. | A live workbook matched to the July flights leads to a buildable, in-stock rig that meets the analysed limits with the company margins held. | It picks a buildable rig from shelf stock that meets every analysed limit, backed by a live model matching the July flights very closely. |
| What holds it back | The crew limits have loose ends: no rule for flying an empty line, and a 25° display cap that normal flicker or the test band would exceed. | The operating limits are loose at the edges: no rule for flying the empty line, and a 25° display cap that normal flicker will break. | The cockpit rules need tightening: no limit for flying an empty line, and the 25° display cap clashes with normal flicker and the test band. |
| Why this grade | The rig choice, client request and answer to the chief pilot are sound, and catch traps many engineers would miss, such as the misleading angle display. The gaps in crew limits are real but fixable in a few lines. | The rig choice is sound, fully supported and ready to build. It catches traps many engineers would miss, such as the ship-referenced angle display and steel plates near the magnetometer. The cockpit-card faults need short edits, not rework. | The rig, the model and the answer to the chief pilot are right, and it catches traps many engineers would miss. The crew limits and client letter need a few line edits, not a redesign. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built an independent line and bird model and fitted it to the July runs (AKDT to UTC, load cell zero and scale, ship pitch, antenna offsets). Got drag area 0.322 m² and line Cd 1.45, against 0.321 and 1.445 in the work. The claimed match to flight data holds.
- Ran the proposed rig at 80 KIAS in my own model: angle 28.2°, separation 34.8 m, pitch -1.9°, hook tension 2.12 kN. Agrees with the memo.
- Checked the 40 m line and the other variants (maximum ballast, all fairing, no fairing, fairing at hook end, +2/+2 kg). All agree with the memo within about 0.3°.
- Recalculated the workbook in LibreOffice with changed inputs (fairing drag x1.3, x1.75 and x2, 36 and 35 segments, no fairing, 78 KIAS). It responds correctly and the sensitivity claims hold.
- Weak link: 2.5 x 2.11 = 5.28 kN, below 5.52 kN; 6.48 kN is below the 6.8 kN termination. WL-5.0 and WL-7.0 are correctly rejected.
- Ballast, CG (194 kg at 4.325), hang angle 4.8° and the steel-plate magnetic estimate are right.
- Ground speed and wind table, -30 to 0 °C, at 125 m ship height: correct at 80 KIAS, with rounding on the safe side.
- Compared the cockpit card and first-flight table with the spread in the 1 Hz July data and with each other. Found inconsistencies in the line-angle cap and the 78 KIAS working speed.
- Stock, lead times, dates, Exhibit B, RLC-02 and DS-07 citations: correct. The memo is four pages and the page images are readable.

Inspector 2:

- Rebuilt the steady-tow model independently in Python and fitted it to the July runs: drag area 0.3216 m², line Cd 1.448, against 0.321 and 1.445 in the work. Agrees.
- Recomputed the July run averages (UTC offset, float fixes, load cell zero and scale, ship pitch correction): the July check table and the 29.3° true angle at 70 KIAS are right.
- Proposed rig at 80 KIAS, mine: 28.2°, 34.8 m, 2.12 kN, -1.9° pitch. The memo's 28.3°, 34.8 m, 2.11 kN and -1.9° hold.
- 40 m line, no-fairing, fairing-at-top, extra-ballast, fairing drag x1.3 / x1.75 / x2 and segment-count cases: all memo figures reproduced within about 0.25° and 0.1 m.
- Weak link: 6.0 kN ±8 % gives 5.52 to 6.48 kN, against 2.5 x 2.11 = 5.28 kN and the 6.8 kN termination. Correct. WL-5.0 and WL-7.0 are rightly rejected.
- Ground speed and headwind table from -30 to 0 °C recomputed from 78 KCAS and density at 125 m: card and Melozitna request figures are right and rounded the safe way.
- Stock, lead times, ballast bay limits, CG 4.325, hang angle 4.8°, gross weight and tail rotor geometry checked against inputs: correct.
- Changed line length, fairing, ballast, sweep rig and airspeed limit in the workbook and recalculated: results and pass/fail flags update correctly, no error cells.
- Looked at all four memo page images and the main workbook pages: readable, four pages, charts match the numbers.
- Compared the memo's crew limits and first-flight card with each other and with the run card notes: found the gaps listed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD<br>Treat the line as many short pieces in steady balance. Start at the bird ring with the bird weight and drag, then step up the line adding line weight and the drag normal to each piece (0.5 x density x speed squared x Cd x d x cos squared of the angle from vertical). Any sound discrete or differential method is acceptable. Dynamic pressure depends only on calibrated airspeed, so the worst case for the rig is 80 KIAS = 78.0 KCAS, 986 Pa, at any temperature.
   - The work **agrees**
2. CALIBRATION<br>July run averages, corrected (true line angle, hook-to-ring depth, tension, bird pitch):<br>Flight 1, 160 kg: 40 KIAS 10.9 deg, 29.7 m, 1.68 kN, +1.9 deg. 50: 16.5, 29.4, 1.69, +0.6. 60: 23.0, 28.9, 1.70, -0.5. 70: 29.2, 28.1, 1.72, -1.3.<br>Flight 2, 180 kg: 40: 9.8, 29.8, 1.88, +1.7. 50: 15.0, 29.5, 1.89, +0.6. 60: 20.7, 29.1, 1.90, -0.4. 70: 26.6, 28.5, 1.92, -1.2.<br>Fit: line Cd 1.45 on 22 mm, bird drag area 0.32 m2. The higher than textbook Cd is normal for a line that vibrates in the airflow.<br>Fairing: cd 0.12 on the 80 mm chord, so 9.6 mm of drag width per metre. Using the 28 mm thickness by mistake makes the line angle about 1.6 deg too small.
   - The work **agrees**
3. GEOMETRY<br>Separation = 0.35 m (radar altimeter antenna above hook) + hook-to-ring depth + 1.50 m x cos(bird pitch). The present rig (30 m plain line, 168 kg bird) gives 29.2 m, 33.9 deg and bird pitch -4.0 deg at 80 KIAS. It passes 30 deg at about 74 KIAS.
   - The work **agrees**
4. TABLE A: true separation and line angle at 80 KIAS. Needed: at least 34.0 m and at most 30 deg. With DS-07 margins: at least 34.3 m and at most 29.0 deg. Bird 168 kg plus ballast, maximum 200 kg. Interpolate between entries.<br>12 m fairing at bird end:<br>ballast kg: L 33.0 | L 34.0 | L 34.5 | L 35.0 | L 35.5 | L 36.0 | L 37.0 | L 40.0<br>0: 32.9 m, 30.2 deg | 33.8 m, 30.8 deg | 34.2 m, 31.2 deg | 34.6 m, 31.5 deg | 35.1 m, 31.8 deg | 35.5 m, 32.1 deg | 36.3 m, 32.7 deg | 38.8 m, 34.5 deg<br>10: 33.1 m, 29.0 deg | 34.0 m, 29.6 deg | 34.4 m, 29.9 deg | 34.8 m, 30.2 deg | 35.3 m, 30.6 deg | 35.7 m, 30.9 deg | 36.6 m, 31.5 deg | 39.1 m, 33.2 deg<br>14: 33.2 m, 28.5 deg | 34.0 m, 29.2 deg | 34.5 m, 29.5 deg | 34.9 m, 29.8 deg | 35.3 m, 30.1 deg | 35.8 m, 30.4 deg | 36.6 m, 31.0 deg | 39.2 m, 32.7 deg<br>18: 33.2 m, 28.1 deg | 34.1 m, 28.7 deg | 34.5 m, 29.0 deg | 35.0 m, 29.3 deg | 35.4 m, 29.6 deg | 35.8 m, 29.9 deg | 36.7 m, 30.5 deg | 39.3 m, 32.3 deg<br>22: 33.3 m, 27.7 deg | 34.2 m, 28.3 deg | 34.6 m, 28.6 deg | 35.0 m, 28.9 deg | 35.5 m, 29.2 deg | 35.9 m, 29.5 deg | 36.8 m, 30.1 deg | 39.3 m, 31.8 deg<br>26: 33.3 m, 27.2 deg | 34.2 m, 27.8 deg | 34.6 m, 28.2 deg | 35.1 m, 28.5 deg | 35.5 m, 28.8 deg | 36.0 m, 29.1 deg | 36.8 m, 29.6 deg | 39.4 m, 31.3 deg<br>30: 33.4 m, 26.8 deg | 34.3 m, 27.4 deg | 34.7 m, 27.7 deg | 35.1 m, 28.0 deg | 35.6 m, 28.3 deg | 36.0 m, 28.6 deg | 36.9 m, 29.2 deg | 39.5 m, 30.9 deg<br>32: 33.4 m, 26.6 deg | 34.3 m, 27.2 deg | 34.7 m, 27.5 deg | 35.2 m, 27.8 deg | 35.6 m, 28.1 deg | 36.1 m, 28.4 deg | 36.9 m, 29.0 deg | 39.5 m, 30.7 deg<br>12 m fairing at hook end:<br>ballast kg: L 33.0 | L 34.0 | L 34.5 | L 35.0 | L 35.5 | L 36.0 | L 37.0 | L 40.0<br>0: 32.0 m, 30.1 deg | 32.8 m, 30.7 deg | 33.2 m, 31.0 deg | 33.6 m, 31.4 deg | 34.0 m, 31.7 deg | 34.4 m, 32.0 deg | 35.2 m, 32.6 deg | 37.5 m, 34.3 deg<br>10: 32.2 m, 28.9 deg | 33.0 m, 29.5 deg | 33.4 m, 29.8 deg | 33.8 m, 30.1 deg | 34.2 m, 30.5 deg | 34.7 m, 30.8 deg | 35.5 m, 31.4 deg | 37.8 m, 33.1 deg<br>14: 32.3 m, 28.4 deg | 33.1 m, 29.1 deg | 33.5 m, 29.4 deg | 33.9 m, 29.7 deg | 34.3 m, 30.0 deg | 34.8 m, 30.3 deg | 35.6 m, 30.9 deg | 38.0 m, 32.6 deg<br>18: 32.4 m, 28.0 deg | 33.2 m, 28.6 deg | 33.6 m, 28.9 deg | 34.0 m, 29.2 deg | 34.4 m, 29.5 deg | 34.9 m, 29.8 deg | 35.7 m, 30.4 deg | 38.1 m, 32.1 deg<br>22: 32.5 m, 27.6 deg | 33.3 m, 28.2 deg | 33.7 m, 28.5 deg | 34.1 m, 28.8 deg | 34.5 m, 29.1 deg | 34.9 m, 29.4 deg | 35.8 m, 30.0 deg | 38.2 m, 31.7 deg<br>26: 32.5 m, 27.2 deg | 33.4 m, 27.8 deg | 33.8 m, 28.1 deg | 34.2 m, 28.4 deg | 34.6 m, 28.7 deg | 35.0 m, 29.0 deg | 35.9 m, 29.5 deg | 38.3 m, 31.2 deg<br>30: 32.6 m, 26.8 deg | 33.5 m, 27.4 deg | 33.9 m, 27.7 deg | 34.3 m, 28.0 deg | 34.7 m, 28.3 deg | 35.1 m, 28.5 deg | 36.0 m, 29.1 deg | 38.4 m, 30.8 deg<br>32: 32.6 m, 26.6 deg | 33.5 m, 27.2 deg | 33.9 m, 27.5 deg | 34.3 m, 27.8 deg | 34.8 m, 28.0 deg | 35.2 m, 28.3 deg | 36.0 m, 28.9 deg | 38.5 m, 30.6 deg<br>No fairing:<br>ballast kg: L 33.0 | L 34.0 | L 34.5 | L 35.0 | L 35.5 | L 36.0 | L 37.0 | L 40.0<br>0: 31.6 m, 36.1 deg | 32.4 m, 36.6 deg | 32.8 m, 36.9 deg | 33.2 m, 37.2 deg | 33.6 m, 37.4 deg | 34.0 m, 37.7 deg | 34.8 m, 38.2 deg | 37.1 m, 39.7 deg<br>10: 31.9 m, 34.7 deg | 32.7 m, 35.3 deg | 33.1 m, 35.6 deg | 33.5 m, 35.8 deg | 33.9 m, 36.1 deg | 34.3 m, 36.4 deg | 35.1 m, 36.9 deg | 37.5 m, 38.4 deg<br>14: 32.0 m, 34.2 deg | 32.8 m, 34.8 deg | 33.2 m, 35.1 deg | 33.6 m, 35.3 deg | 34.0 m, 35.6 deg | 34.4 m, 35.9 deg | 35.2 m, 36.4 deg | 37.6 m, 37.9 deg<br>18: 32.1 m, 33.7 deg | 32.9 m, 34.3 deg | 33.3 m, 34.6 deg | 33.7 m, 34.8 deg | 34.1 m, 35.1 deg | 34.5 m, 35.4 deg | 35.4 m, 35.9 deg | 37.8 m, 37.4 deg<br>22: 32.2 m, 33.3 deg | 33.0 m, 33.8 deg | 33.4 m, 34.1 deg | 33.8 m, 34.3 deg | 34.2 m, 34.6 deg | 34.6 m, 34.9 deg | 35.5 m, 35.4 deg | 37.9 m, 36.9 deg<br>26: 32.2 m, 32.8 deg | 33.1 m, 33.3 deg | 33.5 m, 33.6 deg | 33.9 m, 33.9 deg | 34.3 m, 34.1 deg | 34.7 m, 34.4 deg | 35.6 m, 34.9 deg | 38.0 m, 36.4 deg<br>30: 32.3 m, 32.3 deg | 33.2 m, 32.9 deg | 33.6 m, 33.1 deg | 34.0 m, 33.4 deg | 34.4 m, 33.7 deg | 34.8 m, 33.9 deg | 35.7 m, 34.4 deg | 38.1 m, 35.9 deg<br>32: 32.4 m, 32.1 deg | 33.2 m, 32.6 deg | 33.6 m, 32.9 deg | 34.0 m, 33.2 deg | 34.5 m, 33.4 deg | 34.9 m, 33.7 deg | 35.7 m, 34.2 deg | 38.2 m, 35.7 deg
   - The work **agrees**
5. Line lengths that work with fairing at the bird end, DS-07 margins included: 16 kg ballast 34.3 to 34.1 m (just fails), 20 kg 34.2 to 34.8 m, 24 kg 34.1 to 35.6 m, 28 kg 34.1 to 36.3 m, 32 kg 34.0 to 37.0 m. Hard limits only: about 8 kg of ballast is the least that works.<br>Fairing at the hook end works with margins only with about 24 kg or more and a line of about 35 m or longer. Such a rig can earn c4 but not c6.
   - The work **agrees**
6. TABLE B: ballast splits (nose kg / tail kg) that keep bird pitch within 2.5 deg at 80 KIAS and at 20 m/s true airspeed in 0 C air at 450 m<br>8 kg: 1/7 (-2.2 fast, +1.5 slow), 0/8 (-1.7 fast, +2.5 slow)<br>9 kg: 2/7 (-2.5 fast, +1.0 slow), 1/8 (-1.9 fast, +2.0 slow)<br>10 kg: 2/8 (-2.2 fast, +1.5 slow)<br>11 kg: 3/8 (-2.4 fast, +1.0 slow), 2/9 (-1.9 fast, +2.0 slow)<br>12 kg: 3/9 (-2.1 fast, +1.5 slow)<br>13 kg: 4/9 (-2.4 fast, +1.1 slow), 3/10 (-1.9 fast, +2.0 slow)<br>14 kg: 4/10 (-2.1 fast, +1.6 slow)<br>15 kg: 5/10 (-2.4 fast, +1.1 slow), 4/11 (-1.8 fast, +2.1 slow)<br>16 kg: 5/11 (-2.1 fast, +1.6 slow)<br>17 kg: 6/11 (-2.3 fast, +1.1 slow), 5/12 (-1.8 fast, +2.1 slow)<br>18 kg: 6/12 (-2.0 fast, +1.6 slow)<br>19 kg: 7/12 (-2.3 fast, +1.2 slow), 6/13 (-1.8 fast, +2.1 slow)<br>20 kg: 7/13 (-2.0 fast, +1.7 slow)<br>21 kg: 8/13 (-2.3 fast, +1.2 slow), 7/14 (-1.7 fast, +2.2 slow)<br>22 kg: 8/14 (-2.0 fast, +1.7 slow)<br>23 kg: 9/14 (-2.2 fast, +1.2 slow), 8/15 (-1.7 fast, +2.2 slow)<br>24 kg: 10/14 (-2.5 fast, +0.8 slow), 9/15 (-2.0 fast, +1.7 slow)<br>25 kg: 10/15 (-2.2 fast, +1.3 slow), 9/16 (-1.7 fast, +2.2 slow)<br>26 kg: 11/15 (-2.4 fast, +0.8 slow), 10/16 (-1.9 fast, +1.8 slow)<br>27 kg: 11/16 (-2.2 fast, +1.3 slow), 10/17 (-1.6 fast, +2.2 slow)<br>28 kg: 12/16 (-2.4 fast, +0.9 slow), 11/17 (-1.9 fast, +1.8 slow)<br>29 kg: 12/17 (-2.1 fast, +1.3 slow), 11/18 (-1.6 fast, +2.3 slow)<br>30 kg: 13/17 (-2.4 fast, +0.9 slow), 12/18 (-1.9 fast, +1.8 slow)<br>31 kg: 13/18 (-2.1 fast, +1.4 slow), 12/19 (-1.6 fast, +2.3 slow)<br>32 kg: 14/18 (-2.3 fast, +0.9 slow), 13/19 (-1.8 fast, +1.8 slow)<br>CG window at 194 kg: station 4.29 to 4.35. From 10 kg up, all ballast in one bay fails. An equal split fails nose down (26 kg as 13/13 gives -3.5 deg at 80 KIAS). With no ballast the bird is at -4.0 deg.
   - The work **agrees**
7. WEAK LINK<br>Lower limits are 0.92 x rating and upper limits 1.08 x rating. WL-5.0: 4.60 to 5.40. WL-6.0: 5.52 to 6.48. WL-7.0: 6.44 to 7.56. WL-8.5: 7.82 to 9.18. Termination limit 6.8 kN is the weakest other item. Tension at the hook at 80 KIAS: 1.97 kN at 178 kg, 2.12 kN at 194 kg, 2.18 kN at 200 kg. Times 2.5: 4.92, 5.31, 5.46 kN. Only WL-6.0 fits. Even the present rig (1.87 kN, 4.67 kN) is slightly over what WL-5.0 allows.<br>Tension at the bird end is about 0.16 kN lower. It gives the same link choice for any rig with 10 kg of ballast or more.
   - The work **agrees**
8. LOOSE LINE<br>A line with no bird on it settles at about 20 to 21 deg below horizontal at 80 KIAS, about 39 deg at 40 KIAS. Steady clearance to the tail is about 2 to 3 m, but an unloaded line whips. Accept 18 to 27 deg. Moving the link also calls for a rule against flying home with the bare line on the hook, or a low speed limit for it.
   - The work **does not give this**: No trailing angle given, and the request did not need one. The missing empty-line rule is listed as a mistake.
9. SPEED AND WIND<br>80 KIAS is 78.0 KCAS. True airspeed is 40.1 m/s x square root of (1.225 / density).<br>Elevation 60 m, highest headwind at 30 m/s ground speed: -30 C 7.0, -25 7.4, -20 7.7, -15 8.1, -10 8.5, -5 8.8, 0 9.2 m/s. Lowest ground speed needed in a 10 m/s headwind is the same figure plus 20 m/s: 27.0, 27.4, 27.7, 28.1, 28.5, 28.8, 29.2 m/s.<br>Elevation 450 m, highest headwind: 7.9, 8.2, 8.6, 9.0, 9.4, 9.8, 10.1 m/s.<br>At 75 KIAS, elevation 60 m: 4.7, 5.1, 5.4, 5.8, 6.1, 6.5, 6.8 m/s. A margin for gusts is good practice. The files set none, so accept limits at 80 KIAS or at a stated lower planning speed.<br>The spec corner (40 m/s true) reads about 87 KIAS at -30 C and 82 KIAS at 0 C, both at 60 m.
   - The work **agrees**
10. THE 40 M LINE<br>As the bird stands: 37.3 m separation but 39 deg at 80 KIAS. It passes 30 deg at about 66 KIAS. With 32 kg of ballast it is still about 36 deg. With ballast and 12 m of fairing it is still about 31 deg.
   - The work **agrees**
11. ONE GOOD RIG<br>TC-22 from the reel cut to 35.0 m, 12.0 m of FS-80 on the lowest part, 10 kg BP-1L in the nose and 16 kg in the tail (bird 194 kg, CG station 4.325), WL-6.0 and BC-2 at the hook end. At 80 KIAS: 35.1 m separation, 28.5 deg, 2.12 kN, bird pitch -1.9 deg. Any rig that meets tables A and B is equally good.
   - The work **agrees**
12. OTHER POINTS A STRONG MEMO MAKES (no separate points)<br>TC-15 line and more fairing arrive too late (70 and 56 days). Nobody here has flown the fairing, so the first flight builds up speed in 10 kt steps under DS-07 section 6 and watches for sideways motion. The fit stops at 70 KIAS, so 80 KIAS is an extrapolation. The weight and balance record and the flight manual supplement need updating.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Line angle sensor moves with the ship. The instrumentation sheet says the angle is measured from the ship's own vertical, and the flight manual limit is to true vertical. The ship flies about 3 deg nose down at 70 KIAS, so the raw 26 deg is really 29 deg. Raymond's email relies on the raw reading. A professional adds the pitch and cross-checks with GPS.
- The longer line is the obvious answer and it fails. Every extra metre adds drag, so the line lies further back. Plain line meets 34 m only at line angles of 33 deg or more. Fairing and ballast must be used together. The flight data stop at 70 KIAS, so the failure shows only through the model. A textbook drag coefficient of 1.1 makes the plain line with heavy ballast look acceptable.
- Fairing position. The maker says segments can go anywhere and only 12 m is in stock. At the bird end it gives 0.8 to 1.0 m more separation than at the hook end, at the same line angle.
- Ballast changes three other things. It raises tension, so the 5.0 kN link no longer meets the 2.5 factor and the 7.0 kN link is stronger than the line termination. It shifts the CG, and the February battery change has already put the bird about 4 deg nose down at 80 KIAS. The split must work both fast upwind and slow downwind. The plates Raymond offers are steel and the bird carries a magnetometer.
- Weak link position. The bird drawing shows it at the ring. If it parts there, the light line stays on the ship and streams back toward the tail rotor. The configuration sheet records the crew seeing this on a flight home without the bird. No file says to move it. A professional moves it to the hook end.
- Cold air. 30 m/s plus 10 m/s wind is 78 knots true, which looks safe under 80 KIAS. Air at -30 C is dense, and the ASI reads 2 knots high here, so the same case reads about 86 to 87 KIAS. The spec corner cannot be flown with any rig. Clause 3.6 says which requirements give way.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Line drag coefficient and bird drag area are found from the July flight data, not taken from a textbook. | Both are fitted separately to the July runs. Round line normal drag coefficient 1.38 to 1.52 on the 22 mm diameter (true value 1.45), and bird drag area 0.30 to 0.34 m2 (true value 0.32). If the model uses another form, look for line drag diameter product of 0.030 to 0.0335 m. |
| c2 | 9 | July line angles and GPS positions are corrected to true vertical and to the hook before comparison with the model. | All three: (1) nose-down ship pitch is added to the measured line angle, so the 70 KIAS runs of flight 1 read about 29.2 deg true, not 26.0; (2) antenna offsets are removed, giving hook-to-ring depth of about 28.1 m at 70 KIAS in flight 1; (3) the 0.06 kN load cell zero is removed, giving about 1.71 to 1.72 kN. |
| c3 | 7 | A run-by-run comparison shows the model matching July within the DS-07 tolerances, with bad data removed for stated reasons. | Table or plot for both flights (bird at 160 kg and 180 kg) with differences inside 0.3 m, 1.0 deg, 3 % tension and 0.5 deg bird pitch. Run 3 is dropped or handled as unsteady, run 6 load cell dropouts are removed, and run 11 is cut at about 40 s. Airspeed is corrected with the ASI table. |
| c4 | 12 | The recommended line and ballast meet separation and line angle limits at 80 KIAS, checked against the guide table. | Look up the recommended rig in table A of the answers. At 80 KIAS (78 KCAS) it must have true separation of at least 34.3 m and true line angle of 29.0 deg or less. The memo figures agree with the table within 0.4 m and 1.0 deg. Example: 35.0 m line, 12 m fairing at the bird end, 26 kg ballast gives 35.1 m and 28.5 deg. |
| c5 | 9 | The memo shows why longer line alone and ballast alone both fail, so fairing plus ballast is needed. | States with numbers that plain line fails at any length on the shelf or cut from the reel: at 80 KIAS it needs about 35 to 36 m for 34 m separation, where the line angle is about 33 to 38 deg even with the bird at its 200 kg limit. Also shows that fairing without ballast fails (168 kg bird: needs 34.2 m for separation but only 32.7 m keeps 30 deg). |
| c6 | 7 | The 12 m of fairing is placed at the bird end of the line, with the reason or the gain shown. | Build instruction puts the fairing on the lowest 12 m, next to the bird. The gain over the hook end is given as roughly 0.8 to 1.0 m of separation at the same length, or the reason is given: drag low on the line tilts all the line above it. Line angle at the hook hardly changes. |
| c7 | 10 | Ballast is split between nose and tail bays so bird pitch stays within 2.5 deg at both ends of the speed range. | The split puts the CG at about station 4.28 to 4.35 and appears in table B or meets its CG window. Pitch is checked at 80 KIAS and at the slow downwind case (30 m/s ground speed with 10 m/s tailwind, about 39 KIAS). Example: 10 kg nose and 16 kg tail gives -1.9 deg at 80 KIAS and +1.8 deg slow. |
| c8 | 7 | The weak link is re-rated with the 2.5 load factor and both tolerance limits. | Selects WL-6.0. Uses 2.5 from 14 CFR 27.865(a) times static tension at 80 KIAS of about 2.0 to 2.2 kN, giving about 5.0 to 5.5 kN, at or below the 5.52 kN lower limit. Upper limit 6.48 kN is below the 6.8 kN termination. Says WL-5.0 (4.60 kN) is too weak and WL-7.0 (7.56 kN) too strong. |
| c9 | 8 | The weak link is moved to the hook end because a parted link at the bird leaves a loose line under the ship. | Moves the link and the BC-2 connector to the hook end of the line. Explains that if the link parts at the bird, the unloaded line stays on the ship, streams up and aft toward the tail rotor (steady angle about 20 deg below horizontal at 80 KIAS) and can whip. Credit equally any layout where nothing of significant length stays attached. |
| c10 | 9 | Crew limits convert 80 KIAS to ground speed using the ASI correction and cold air density. | A table or chart by temperature. At 80 KIAS and 60 m elevation, the highest headwind at 30 m/s ground speed is about 7.0 m/s at -30 C, 7.7 at -20, 8.5 at -10 and 9.2 at 0, within 0.4 m/s. If a margin below 80 KIAS is stated, check the figures at that speed (75 KIAS: 4.7, 5.4, 6.1, 6.8). |
| c11 | 5 | The memo asks Melozitna for specific, temperature-dependent relief on ground speed or wind, while holding separation and bird attitude. | States that 30 m/s into 10 m/s wind cannot be flown at 80 KIAS at low elevations anywhere from -30 to 0 C with any rig. Cites clause 3.6, gives the replacement limit by temperature (for example ground speed down to about 27 m/s at -30 C in full wind), and gives or meets the 16 March date. |
| c12 | 3 | The ballast is specified as lead cartridges, not the steel plates, because of the magnetometer. | Names BP-1L (lead shot in epoxy) and rules out BP-1S steel plates because steel near the magnetic sensor, 1.7 m from the tail bay, would spoil the magnetic data. |
| c13 | 5 | The memo can be acted on: the shop could build the rig and the crew could fly the limits without asking a question. | Build details are together in one place: line length to 0.1 m, fairing start and end, kilograms in each bay with part numbers, link rating and position. Limits are in one short table with actual value, limit and margin. Raymond gets a direct, polite answer with the failing number for the 40 m line (about 39 deg at 80 KIAS, and 30 deg reached at about 66 KIAS). |

Fatal mistakes:

- Recommends a rig whose true line angle is above 30 deg or true separation below 34.0 m at 80 KIAS (see table A). This includes the 40 m line with no fairing, at any ballast.
- The model does not run or open, or the memo figures do not come from it.
- Tells the crew they can fly 30 m/s into a 10 m/s headwind at -30 C within the 80 KIAS limit.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
