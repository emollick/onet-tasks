# Freeze a fast tool servo design

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 16482

> **O\*NET task:** Design advanced precision equipment for accurate or controlled applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose and size a fast tool servo for a lens-cutting lathe from quoted parts, set a cutting recipe for each product, and write the design freeze memo. |
|:---|:---|
| Employer (invented) | Wissahickon Surgical Optics, Inc., Philadelphia, PA |
| To hand over | Excel design workbook and Word design freeze memo of up to four pages |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 38) |
| Left for a person after the AI | **52 minutes**, so 97.6% of a person's time is saved (three judges: 48 minutes, 52 minutes, 58 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leilani Tidwell, Director, Equipment Engineering  
> **To:** Mechatronics Engineer, Equipment Engineering  
> **Date:** Monday, March 16, 2026, 8:12 AM  
> **Subject:** FTS for L-07: I need the design frozen this week
>
> Morning,
>
> You have the fast tool servo for L-07 from here. Design freeze review is Friday at 10:00. Patricia Williams chairs, and she signs the purchase orders if the numbers hold up. Alice orders the motor, sensor and blade strip that afternoon.
>
> Everything we have is in the folder: the URS, the SKU master, the process spec, the layout sketch, the motor quote, the sensor shortlist, the L-07 acceptance report and tap test, and emails from Scott and Gary.
>
> I need two things by end of day Thursday.
>
> 1. **Design workbook (.xlsx).** Live formulas, inputs traceable to the source file, so Scott and Winona can change a number and see what moves. It needs to cover:
>    - stroke for the product range
>    - moving mass, blade stiffness and drive current
>    - form error budget
>    - roughness
>    - thermal growth
>    - L-07 hours for FY27
>    - the cutting recipe for every Active and Launch SKU: tool amplitude, spindle speed, finish feed, predicted form error, cut time
>
> 2. **Design freeze memo (.docx), four pages at most, addressed to Patricia.** Lead with the configuration: motor, blade thickness, sensor and which pocket, diamond tool, finish feed, spindle speed. Then why this one and not the others we were quoted, the error budget, and where we stand against each URS requirement. Where we don't meet a line, say which one, what you propose instead and who has to agree. Finish with what must be checked on the machine before we cut a lens for sale.
>
> Pick one configuration. I don't want a menu. Patricia is an engineer, but not a servo person, so write the memo so she can follow the argument without opening the workbook.
>
> The four motors and six sensors are what we can get in time. The blade strip is what's on the shelf. Don't design around parts we don't have.
>
> Leilani

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BrandtLoomis\_VoiceCoil\_Q-26-0317.pdf](inputs/BrandtLoomis_VoiceCoil_Q-26-0317.pdf) · PDF, 3 KB
- [Brown\_L07\_hours\_2026-03-12.eml](inputs/Brown_L07_hours_2026-03-12.eml) · email, 2 KB
- [Choi\_controls\_numbers\_2026-03-11.eml](inputs/Choi_controls_numbers_2026-03-11.eml) · email, 1 KB
- [L-07\_Acceptance\_Report\_AR-2207.pdf](inputs/L-07_Acceptance_Report_AR-2207.pdf) · PDF, 4 KB
- [L07\_Z\_taptest\_2026-02-17.csv](inputs/L07_Z_taptest_2026-02-17.csv) · CSV table, 52 KB
- [PS-0388\_rev9\_Toric\_Side\_Turning.docx](inputs/PS-0388_rev9_Toric_Side_Turning.docx) · Word document, 38 KB
- [SK-4471\_B\_FTS\_Layout.pdf](inputs/SK-4471_B_FTS_Layout.pdf) · PDF, 7 KB
- [Sensor\_Shortlist\_2026-03-10.pdf](inputs/Sensor_Shortlist_2026-03-10.pdf) · PDF, 3 KB
- [TQ\_SKU\_Master\_rev14.xlsx](inputs/TQ_SKU_Master_rev14.xlsx) · Excel workbook, 23 KB
- [URS-2291\_C\_Fast\_Tool\_Servo.docx](inputs/URS-2291_C_Fast_Tool_Servo.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FTS\_L-07\_Design\_Freeze\_Memo.docx](output/FTS_L-07_Design_Freeze_Memo.docx) · Word document, 155 KB
- [FTS\_L-07\_Design\_Workbook.xlsx](output/FTS_L-07_Design_Workbook.xlsx) · Excel workbook, 1.0 MB

FTS\_L-07\_Design\_Freeze\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FTS_L-07_Design_Freeze_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FTS_L-07_Design_Freeze_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Leilani,
>
> The design workbook and the four-page freeze memo to Patricia are ready. On calculation, one configuration does the job, but 3,000 rpm has to go. Please talk to Gary before Friday.
>
> **Configuration**
>
> | Item | Choice |
> |---|---|
> | Motor | VCM-19 |
> | Blades | 0.51 mm |
> | Sensor | Kestrel CP-125, front pocket |
> | Diamond tool | DT-500-10 |
> | Finish feed | 6.0 µm/rev |
> | Spindle speed, 1.50 and 2.25 D | 4,800 rpm |
> | Spindle speed, 3.00 and 3.75 D | 2,125 rpm |
> | Spindle speed, 4.50 to 6.00 D | 1,775 rpm |
>
> **Why not 3,000 rpm.** The tool moves twice per turn, so 3,000 rpm drives L-07 at 100 Hz. The tap test shows its resonance at about 102 Hz. Form error would be 3 to 12 times the limit with these parts, and the heavier motors push the lathe harder.
>
> **Where it stands**
> - **Form error:** the worst SKU is 0.389 µm against 0.40 µm with the lathe warm. From a cold start, 11 SKUs in the 2.25 D family reach up to 0.409 µm, so I propose not cutting 2.25 D in the first four hours.
> - **Hours:** 4,951 of the 5,000 available, so 1 % more volume uses up the margin.
> - **Not met:** one speed for all SKUs (R6) and 24.5 s per lens (R5). Lenses take 16.7 to 37.5 s. I propose a volume-weighted mean of 24.1 s instead; we are at 23.7 s.
> - **Drive current:** 1.28 A, right at Scott's limit with nominal parts. It could reach 1.50 A if every part tolerance goes the wrong way.
> - **Biggest risk:** 2.25 D at 4,800 rpm. If it fails on the lathe, we are 279 hours short.
>
> **Agreements needed**
> - **Gary and Chidi:** R5 and R6.
> - **Gary and Maria:** the cold-start rule.
> - **Scott:** the current in the worst case.
> - **Chidi:** re-centring the toric programs on the mean meridian (PS-0388) and using the 10° tool. The CP-125 runs out of range with today's programs.
> - **Maria:** how I read the R3 adding-up rule. On the strictest reading, the worst SKUs land about 0.001 µm over the limit.
>
> **Before Alice orders**
> - There are no prices in the files, so the memo does not cover cost.
> - Nothing has been cut yet. The memo lists nine checks with pass limits to complete before a lens is cut for sale.
> - Blade stiffness is calculated, so it should be measured as soon as the parts arrive. The workbook has a cell for the measured value.
> - Aluminium expansion, blade fatigue and tool clearance are my own figures. They are marked orange in the workbook.
>
> Files are in output/:
> - FTS_L-07_Design_Workbook.xlsx
> - FTS_L-07_Design_Freeze_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **48 minutes**. The chosen parts, speeds and main calculations hold up, and the unmet requirements are stated openly. But the approver is told worst-case current stays within the amplifier's limit when it may not, and one release test contradicts the memo.
  - Correct the worst-case motor current to about 1.72 A, over the amplifier's limit, and rework the 1.50 A fallback, which also breaks the heat-growth limit, in memo, workbook and message. (40 minutes)
  - Rewrite release check 7 so the cold-lathe test of the 2.25 D lens is not a pass-or-fail item the design is already predicted to fail. (8 minutes)
- **52 minutes** (counts). The chosen parts, speeds and hours hold up and the weak points are mostly declared. But the approver is told worst-case current stays within the amplifier when it may not, and one release test is set up to fail.
  - Correct the worst-case motor current in memo, message and workbook: blade stiffness uncertainty takes it to about 1.72 A, beyond the amplifier; limit the 1.50 A fallback, which also overheats. (30 minutes)
  - Rewrite release check 7 so the cold-lathe 2.25 D test is for information or follows the sensor correction, because the memo itself predicts it will fail. (7 minutes)
  - Make the workbook's Options sheet use the measured blade stiffness, and make the Summary warn when current exceeds the amplifier limit, since the first bench check relies on both. (15 minutes)
- **58 minutes**. The chosen design is sound, well argued and honest about thin margins. But the person signing the orders is told the worst case stays inside the amplifier's limit when it may not, and one release test is set to fail.
  - Restate worst-case motor current with blade stiffness uncertainty included (about 1.72 A, above the amplifier's 1.6 A), and say what happens then, in memo, message and workbook. (35 minutes)
  - Limit the offer to run at up to 1.50 A, because heat growth then reaches 1.53 µm against a 1.5 µm limit; add this to the memo and check 1. (15 minutes)
  - Rewrite release check 7 so the cold 2.25 D cut is for information or uses the sensor correction, since the memo already predicts it will fail. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo offers running at up to 1.50 A if parts arrive at the bad end of tolerance, needing only the controls engineer's consent. Its own workbook shows heat growth then reaches 1.53 µm, over the 1.5 µm limit. Neither memo nor message says so. *(missing)*
2. Worst-case motor current is given as 1.50 A, inside the 1.6 A amplifier limit. That leaves out the 10 % blade stiffness uncertainty the memo admits. With it included, the current is about 1.72 A, more than the amplifier can deliver. *(reasoning or advice)*
3. Release check 7 requires the worst 2.25 D lens, cut on a cold lathe, to pass 0.40 µm. The memo itself predicts 0.409 µm and bans cutting that family cold, so the design is expected to fail its own release test. *(reasoning or advice)*
4. The workbook says changing any input moves everything. Enter a measured blade stiffness, as check 1 asks, and the Options sheet ignores it and still says the design fits. The Summary still says "inside the amplifier" at 1.70 A. *(does not work)*
5. The memo says that if 2.25 D cannot run at 4,800 rpm, no other option does better and a second lathe or smaller forecast is needed. Its workbook shows 0.41 mm blades with the rear pocket need fewer hours, and faster semi-finish passes could recover the time. *(reasoning or advice)*

Slips that would do no harm:

1. The message says lenses take 16.7 to 37.5 seconds to cut. The shortest time in the recipe is 15.8 seconds, for the smaller 5.5 mm optics. *(fact or figure)*

The verdict: The work picks the right parts and speeds, explains clearly why 3,000 rpm fails, and backs this with a full workbook. It understates what happens if parts arrive off nominal: heat growth and amplifier limits can be exceeded, and one release check is set to fail.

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
| What it does best | It spots that 3,000 rpm drives the lathe at its own resonance and builds one workable configuration around that, with live numbers for all 287 SKUs. | It spots that 3,000 rpm drives the lathe at its own resonance and picks one workable set of parts and speeds around it. | It spots that 3,000 rpm drives the lathe at its own resonance, then finds a set of available parts and speeds that meets form and hours. |
| What holds it back | Worst-case motor current and heat growth are understated, so the 1.50 A fallback could break the thermal limit or exceed the amplifier. | The worst-case current and heat fallback is understated: at 1.50 A growth passes its limit, and stiffer blades could exceed the amplifier. | Worst-case current is understated, and the 1.50 A fallback breaks the thermal growth limit without the memo saying so. |
| Why this grade | It picks one sound design, catches traps many engineers would miss, and openly states unmet requirements and thin margins. The tolerance and cold-test errors need correcting, but the parts choice stands and measurements come before production. | The parts choice is sound, the arithmetic holds on nominal parts, and unmet requirements are stated openly with who must agree. Errors sit in fallback cases and one test limit, fixable before Friday; most engineers would miss more. | It picks one workable design, catches traps many engineers would miss, and openly names unmet requirements and who must agree. The tolerance fallback and one release test need correcting, but the parts choice still stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I rebuilt stroke, mass, stiffness, current, form error, roughness, thermal growth, cut time and hours from inputs/ in my own code. All 287 recipe rows agree: amplitude, time, current and growth exactly, form error within 0.0001 µm.
- The TapTest and SKU\_Master copies match the source files. The resonance peaks (101.5 Hz warm, 103.5 Hz cold) are right.
- Hours come to 4,951.4 h from 388,000 shipped and 412,766 starts. The 24.1 s mean, 5,045 h and 6,514 h figures are all right.
- I re-ran the motor, blade and pocket search at 25 rpm steps. The best speeds and hours on the Options sheet are reproduced, and VCM-19 with 0.51 mm blades in the front pocket is the only combination that fits 5,000 h.
- All six sensors checked for range and jitter. Only the CP-125 passes both, and the largest feed is 6.14 µm/rev, as stated.
- The cold-lathe case gives 11 SKUs over the limit, all 2.25 D, up to 0.409 µm, as stated.
- I recalculated the workbook in LibreOffice with changed stiffness, force constant, motor, yield and swell, speed, and feed. The main figures move correctly. Some Summary wording and the Options sheet do not follow.
- I compared the memo's tolerance, fallback and pre-production check statements with the workbook. Problems are listed under mistakes.
- The memo is four pages, addressed to Patricia, and covers every section asked for. The page images I opened (1, 3 and 4) are readable.

Inspector 2:

- Rebuilt dry stroke, form error (warm), cut time and current for all 287 Active/Launch SKUs from inputs/: no mismatch with the Recipe sheet; max amplitude ±106.5 µm on TQ600-245
- Read the tap-test CSV: peaks at 101.5 Hz warm and 103.5 Hz cold, as stated; the touch-off station run was correctly left out
- Form budget recomputed: 0.389 / 0.385 / 0.389 µm warm, 0.409 µm cold with 11 SKUs over the limit: agrees
- Roughness recomputed at 6.0 µm/rev with CP-125 noise scaled to 550 Hz: 2.91 nm Ra; other sensors fail as stated
- FY27 hours recomputed with 94 % yield and 19.5 s other time: 4,951 h, 412,766 starts: agrees
- Blade stiffness, stress, cycles, moving mass and nominal thermal growth (1.10 µm) checked: agree
- Independent search over all 4 motors, 4 usable blades and 2 pockets: only VCM-19 / 0.51 mm / front fits 5,000 h; but if 2.25 D must run below resonance, 0.41 mm / rear gives fewer hours
- Recalculated the workbook with worst-case force constant (3.42 N/A) and stiffness (69.2 N/mm): current 1.50 A, and thermal growth goes over the R8 limit
- Recalculated the workbook with a measured stiffness of 70.5 N/mm: Recipe fails 37 SKUs but the Options sheet does not change
- Viewed all four memo pages: legible, within the page limit, figure matches the data

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CONFIGURATION. VCM-19 motor, four 0.51 mm blades, CP-125 sensor in the front pocket, DT-500-10 tool, finish feed 6.0 µm/rev, spindle speed by recipe. STROKE. Dry radii and diameters = hydrated ÷ 1.120. Sag = r²/(R+√(R²−r²)). Amplitude = half the sag difference between meridians at the dry optic edge. Range of amplitude by cylinder, µm: 1.50 D 21.8 to 25.8; 2.25 D 32.8 to 38.9; 3.00 D 43.9 to 52.1; 3.75 D 55.1 to 65.4; 4.50 D 66.5 to 79.0; 5.25 D 78.0 to 92.7; 6.00 D 89.6 to 106.5; Concept 7.50 D 123 to 135; 8.25 D 136 to 149. The maximum in each group is the 24.5 D sphere row, the last with a 6.0 mm optic. Share of forecast volume: 33.7, 25.0, 16.9, 10.7, 7.2, 4.0, 2.5 %. MOVING MASS. 120 g body + motor + sensor target (12 g front, 6 g rear) + about 3 g effective blade mass: VCM-19 front 0.171 kg; VCM-38 front 0.273; MMA-40 rear 0.293; MMA-56 rear 0.391. Leaving out blade mass is fine. FORM BUDGET. Tool frequency f = rpm ÷ 30. Same-harmonic terms, peak-to-valley = 2 × amplitude error, added arithmetically (URS R3): lathe deflection = 2·C(f)·m·A·(2πf)², with C from the higher of tap-test runs 1 and 2 (toric cutting is at the spindle centreline; run 3 is the touch-off station); following error = 2 × Scott's % × A; sensor height error (Abbe) = 2 × 16 mm × 1.5 µrad per 100 µm × A. Independent terms, root-sum-square: lathe 0.16 µm (acceptance report) and sensor non-linearity 0.05 µm (±0.01 % of 250 µm). The same-harmonic sum may therefore reach 0.363 µm. Reference recipes, worst SKU in each cylinder, as rpm / lathe, following, Abbe / total PV µm / cut time s: 1.50 D 4800 / 0.101, 0.103, 0.012 / 0.27 / 16.7; 2.25 D 4800 / 0.152, 0.155, 0.019 / 0.37 / 16.7; 3.00 D 2300 / 0.237, 0.048, 0.025 / 0.35 / 30.0; 3.75 D 2150 / 0.224, 0.053, 0.031 / 0.35 / 31.7; 4.50 D 2000 / 0.208, 0.056, 0.038 / 0.35 / 33.8; 5.25 D 1900 / 0.207, 0.059, 0.044 / 0.35 / 35.3; 6.00 D 1800 / 0.207, 0.060, 0.051 / 0.36 / 37.0. Highest speeds that still pass for the whole cylinder group: 3.00 D 2350, 3.75 D 2250, 4.50 D 2100, 5.25 D 2000, 6.00 D 1900 rpm. Speeds set SKU by SKU, or lower speeds that still meet the hours, are equally good. A worker who takes the highest of all three tap-test runs gets 50 to 100 rpm less in the slow range and still passes hours (about 4,870 h); give full credit. At 3,000 rpm with the VCM-19: 0.95 µm (smallest 1.50 D), 1.7 µm (largest 2.25 D), 4.6 µm (largest 6.00 D). MOTOR COMPARISON. Largest amplitude that passes at 4,800 rpm, then best FY27 hours with speeds set by SKU: VCM-19 front 43 µm, 4,801 h; VCM-38 front 34 µm, 5,306 h; VCM-38 rear 36 µm, 5,221 h; MMA-40 front 32 µm, 5,365 h; MMA-40 rear 34 µm, 5,294 h; MMA-56 rear 28 µm, 5,465 h. Only VCM-19 fits 5,000 h. VCM-19 rear would give 4,758 h but fails thermal growth. BLADES. k = 4·E·b·t³/L³ with E 204 GPa, b 16 mm, L 30 mm: 13.1, 33.3, 64.1, 126.8, 257 N/mm for 0.30, 0.41, 0.51, 0.64, 0.81 mm. 0.30 mm also fails the 1,500 Hz parasitic-mode limit (1,180 Hz). Motor force = |k − m(2πf)²|·A. VCM-19 peak current at 2.25 D and 4,800 rpm, then 6.00 D and 1,800 rpm: 0.41 mm 1.50 and 0.27 A; 0.51 mm 1.17 and 1.18 A; 0.64 mm 0.50 and 3.03 A. Limit 1.28 A. The natural frequency with 0.51 mm is about 98 Hz. Thickness tolerance gives about ±8 % on stiffness and real clamps soften it further, so a good answer asks for a measurement. Bending stress 3EtA/L² is about 37 MPa against a fatigue limit of several hundred MPa for this steel, at roughly 8×10⁸ cycles a year, so blade life is not a concern. HEAT. Pass-average of amplitude² with the 0.25 mm lead-in is 0.27 of the edge value. Average coil power = ½I²R × 0.27 × cutting time ÷ (cutting time + 24 s). Growth = power × 6.5 K/W × 23 µm/m·K × distance (24 mm front, 96 mm rear). Worst SKU is 6.00 D: about 0.26 W, 0.93 µm front, 3.7 µm rear. 2.25 D: 0.53 µm front, 2.1 µm rear. With edge heat used throughout, front reads 2.0 and 3.5 µm, which is too pessimistic. ROUGHNESS. Sensor noise at 550 Hz = 0.3 × √55 = 2.2 nm rms, about 1.8 nm Ra (Ra ≈ 0.8 rms). Cusp Ra = 0.032 × feed² ÷ 0.5 mm: 2.3 nm at 6.0 µm. Combined 2.9 nm. The largest feed is about 6.1 µm, or about 5.6 µm if rms is taken as Ra. TOOL. Slope = 2A/r = 2 × 106.5 ÷ 2,679 µm = 4.55°. HOURS. Revolutions per lens = (dry optic radius + 0.25 mm) × (1/feed + 2/12 µm), about 976 for a 6.0 mm optic at 6.0 µm feed. Time = revolutions ÷ rpm × 60 + 4.5 s. Hours = (volume-weighted cut time + 19.5) × 412,766 ÷ 3,600. The limit of 5,000 h allows a mean cut time of 24.1 s. Reference recipes: 22.9 s, 4,866 h. Simpler set of 4800 / 2150 / 1850 rpm (1.50 to 2.25 D / 3.00 to 3.75 D / 4.50 D and up): 23.4 s, 4,920 h, all SKUs at 0.38 µm or less. 4,800 rpm for 1.50 and 2.25 D with 1,850 rpm for everything else: 5,060 h, over. Everything at 1,850 rpm: 6,362 h. Everything at 3,000 rpm: 4,978 h, which is why Production asked for it. ALTERNATIVES. The 0.41 mm blade works mechanically but uses most of the amplifier; half credit as in c6. Sharing speeds or rounding to 50 or 100 rpm is fine. The worker need not consider the four-per-revolution part of the toric (about 1.2 µm at most), which adds under 0.02 µm.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The servo's sensor reads the tool against its own housing. The reaction force moves the lathe's Z slide, and nothing in the files says so. The acceptance report only notes that a tap test exists, and Scott's following-error table was taken on a granite table. A professional adds mass × acceleration × measured compliance to the form budget.
- The requested 3,000 rpm gives a 100 Hz tool motion, on the Z resonance in the tap-test file (101.5 Hz warm, 104.5 Hz cold). The answer is to run on both sides of it: low cylinders above, high cylinders below.
- The supplier recommends the VCM-38 and the normal instinct is a motor with force in hand. Extra moving mass raises the reaction error, pushes the 25 % volume group (2.25 D) below the resonance, and breaks the hours. The smallest motor wins, but only with the right blade.
- The blade acts as a spring that offsets the inertia force. Too thin and current is high in the fast range; too thick and it is high in the slow range. 0.51 mm balances the two. This helps the motor and does nothing for the force on the lathe.
- Heat from edge-of-lens amplitude, applied to the whole cut, appears to rule out the VCM-19 (2.0 to 3.5 µm growth in the front pocket). Amplitude falls with the square of radius, so average heat over a pass is about 0.27 of the edge value. With that, the front pocket passes and the rear pocket does not.
- Sensor noise is printed at 10 Hz bandwidth and the loop passes 550 Hz (Scott's email). Scaled, the CP-250 that would also cover the Concept SKUs fails roughness. Concept SKUs are therefore left out, as R1 allows.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Tool amplitude is worked from dry geometry, as half the toric departure, for all 287 required SKUs. | Largest tool amplitude about ±106.5 µm (accept 105 to 108; 213 µm peak-to-valley) at SKU TQ600-245. Largest 2.25 D amplitude about ±38.9 µm (accept 38 to 40). The hydrated sizes were divided by 1.120. The tool motion is centred on the mean surface, and the worker says the present program convention (flat meridian as zero, one-sided motion) must change. |
| c2 | 12 | Form budget includes lathe Z deflection from the servo's own reaction force, using the tap test. | States that the servo's sensor cannot see the housing and slide moving. Force = moving mass × amplitude × (2π × twice spindle frequency)², times the tap-test compliance at that frequency. Expected peak-to-valley for about 0.17 kg: 0.15 µm at 38.9 µm and 4,800 rpm; about 0.21 to 0.22 µm at 106.5 µm and 1,800 to 1,850 rpm. Accept ±20 %. |
| c3 | 8 | 3,000 rpm is rejected because twice spindle speed lands on the lathe's Z resonance near 100 to 105 Hz. | Shows that 3,000 rpm drives the tool at 100 Hz, on the resonance peak (101.5 Hz warm, 104.5 Hz cold), and that form error is several times the 0.40 µm limit. Expected about 0.95 µm for 1.50 D, 1.7 µm for 2.25 D and 4.6 µm for 6.00 D with the lightest motor (accept ±25 %). |
| c4 | 10 | Recipes run low cylinders fast, above the resonance, and high cylinders slow, below it. | 1.50 D and 2.25 D run above the resonance, at or near the 4,800 rpm limit (4,400 to 4,800). 3.00 D and up run below it, at roughly 2,350 falling to 1,900 rpm or a little less, with higher cylinder slower. Every Active and Launch SKU has a speed and a predicted form error of 0.40 µm or less. |
| c5 | 11 | VCM-19 motor is chosen because low moving mass limits lathe deflection and keeps 2.25 D fast. | Chooses VCM-19 over the supplier's recommended VCM-38. Argues that heavier motors push more reaction into the lathe, so the 2.25 D group (25 % of volume) must drop to the slow range and L-07 runs out of hours. Amplitude limit at 4,800 rpm is about 43 µm for VCM-19 against 34 to 36 µm for VCM-38 and 32 to 34 µm for MMA-40. |
| c6 | 9 | The 0.51 mm blade is chosen by checking drive current in both the fast and the slow speed ranges. | Stiffness from four clamped-guided blades, k = 4Ebt³/L³, about 64 N/mm (0.41 mm: 33; 0.64 mm: 127). Peak current with VCM-19 is about 1.2 A in both ranges, under the 1.28 A limit (1.6 A less 20 %). 0.41 mm needs about 1.5 A at 4,800 rpm. 0.64 mm needs about 3 A in the slow range. |
| c7 | 5 | States that matching blade stiffness to moving mass cuts motor current, not the force on the lathe. | Clearly says the blade force and motor force both react on the housing, so the total force on the lathe is moving mass × acceleration whatever blade is chosen. The calculation uses that full force. |
| c8 | 7 | CP-125 sensor is chosen after scaling printed noise from 10 Hz bandwidth to the loop's 550 Hz. | Noise × √(550/10) = 7.4. CP-125 becomes about 2.2 nm rms. CP-250 becomes about 6.7 nm and fails the 3.0 nm roughness limit. CP-100 range (±100 µm) is too short for ±106.5 µm. The LE-20 encoder is ruled out by its ±12 nm cyclic error or by its rear-only position. |
| c9 | 7 | Thermal growth uses coil heat averaged over the cut, and this puts the sensor in the front pocket. | Notes that amplitude falls to zero at lens centre, so pass-average heat is about a quarter (accept 0.2 to 0.3) of the heat at the edge, and applies the share of cycle time spent cutting. Worst case with VCM-19 and 0.51 mm blade is about 0.9 µm in the front pocket (accept 0.6 to 1.2) and 3 to 4 µm in the rear, against 1.5 µm. |
| c10 | 5 | Finish feed is set from cusp roughness plus sensor noise, at about 6 µm per revolution. | Uses Ra ≈ feed²/(31 × nose radius), or peak-to-valley = feed²/(8 × radius) converted to Ra, combined root-sum-square with servo noise. Finish feed between 5.3 and 6.3 µm/rev, combined roughness 3.0 nm Ra or less. |
| c11 | 4 | The 10° clearance tool DT-500-10 is chosen by comparing tool clearance with the toric slope. | Slope along the cut at the lens edge is 2 × amplitude ÷ radius, about 4.5° for 6.00 D (accept 4.3 to 4.8). The 5° tool would leave about half a degree, so its flank would rub. The 15° tool clears but chips and lasts under half as long. |
| c12 | 6 | FY27 hours for L-07 are worked from lenses started, by SKU volume, and come in under 5,000. | 388,000 shipped ÷ 0.94 = about 412,800 starts. Adds 19.5 s per lens and 4.5 s of retracts. Result for the proposed recipes is about 4,800 to 4,950 h, so margin is only 1 to 4 %, and the memo tells Patricia it is thin. |
| c13 | 5 | Memo names the URS lines not met, R5 and R6, with a replacement and who must agree. | Says one speed at 3,000 rpm (R6) and 24.5 s per lens for 3.00 D and up (R5; these take about 30 to 37 s and are about 41 % of volume) are not met. Offers speed by recipe and a volume-average cut time of about 22 to 23.5 s. Names Production (Gary Brown). Also says the 7.50 and 8.25 D Concept SKUs are not covered and why. |
| c14 | 4 | Pre-production checks target the assumptions that carry the design. | At least three specific checks with an acceptance figure or a decision, including a repeat tap test on L-07 with the real servo fitted. Others may be: measured blade stiffness or natural frequency, test cuts at 2.25 D fast and 6.00 D slow with astigmatism measured, warm-up growth, sensor noise in closed loop. |

Fatal mistakes:

- Recommends 3,000 rpm for all SKUs, or any recipe set that puts twice spindle frequency between about 90 and 120 Hz for a large share of the volume. The lenses would fail form by several times.
- Does not settle on a single motor, blade, sensor and tool, so nothing can be ordered.
- Chooses the CP-100 sensor, whose output clamps at ±100 µm, for a range that includes 6.00 D lenses.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
