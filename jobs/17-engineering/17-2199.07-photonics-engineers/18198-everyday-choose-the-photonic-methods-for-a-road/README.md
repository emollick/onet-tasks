# Choose the photonic methods for a road sensor

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › everyday assignment for O\*NET task 18198

> **O\*NET task:** Determine applications of photonics appropriate to meet product objectives or features.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the optical technique, wavelength and parts for each feature of a truck-mounted road surface sensor, with supporting calculations and a costed parts list. |
|:---|:---|
| Employer (invented) | Tarryall Road Instruments, Denver, CO |
| To hand over | Excel workbook with selection sheet, calculations and parts list |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 22) |
| Left for a person after the AI | **27 minutes**, so 97.8% of a person's time is saved (three judges: nothing, 27 minutes, 40 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#tr3-build** · Tuesday 20 October 2026
>
> **Leilani Gilbert** 9:12 AM  
> Morning. Feature list rev C is signed off. Section 4 is still blank, and it's yours. For each of the eight features, pick how we do it with light: technique, wavelength, part.
>
> **Leilani Gilbert** 9:13 AM  
> If light is the wrong answer for one of them, say so and say what we use instead.
>
> **Monique Kealoha** 9:15 AM  
> All the quotes are in one sheet now. Use the qty 250 column. Please stick to what's on there, I can't get more quotes in before we order on Nov 2.
>
> **Igor Sorensen** 9:18 AM  
> Bench spectra and TN-014 are in the folder. Don't just carry over the TR-2 pair. Read Peter's field log and you'll see why.
>
> **Samir Allen** 9:20 AM  
> Port layout is fixed. Sketch attached.
>
> **Leilani Gilbert** 9:24 AM  
> What I need back is one Excel workbook:
> 1. Selection sheet, one row per feature: what we use, wavelength, part numbers, the number that shows it meets the requirement, and what you passed over and why. I paste this straight into section 4, so keep it readable for Samir and Peter.
> 2. The calcs behind those numbers, live formulas where you can, so Igor can check them.
> 3. Parts list for one head with cost and power totals against the limits.
>
> **Teresa Kennedy** 9:26 AM  
> On the parts list, mark which port or driver channel each part uses, please. I start the board changes from that.
>
> **Leilani Gilbert** 9:27 AM  
> End of day Thursday is fine. Thanks!
>
> *Files: TR-3_feature_list_revC.docx, TN-014_film_model_and_windows.pdf, TR3-M-004_head_mounting_revB.pdf, bench_optical_data_2026-09.xlsx, photonics_quotes_oct2026.xlsx, TR-2_field_log_2025-26.csv*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TN-014\_film\_model\_and\_windows.pdf](inputs/TN-014_film_model_and_windows.pdf) · PDF, 47 KB
- [TR-2\_field\_log\_2025-26.csv](inputs/TR-2_field_log_2025-26.csv) · CSV table, 3 KB
- [TR-3\_feature\_list\_revC.docx](inputs/TR-3_feature_list_revC.docx) · Word document, 39 KB
- [TR3-M-004\_head\_mounting\_revB.pdf](inputs/TR3-M-004_head_mounting_revB.pdf) · PDF, 34 KB
- [bench\_optical\_data\_2026-09.xlsx](inputs/bench_optical_data_2026-09.xlsx) · Excel workbook, 33 KB
- [photonics\_quotes\_oct2026.xlsx](inputs/photonics_quotes_oct2026.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TR-3\_photonic\_selection.xlsx](output/TR-3_photonic_selection.xlsx) · Excel workbook, 346 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Leilani, the selection workbook is ready, with the selection sheet laid out to paste into section 4. Seven features use light. F8 (salt) does not: keep selling the SC-10. On quoted specs and TN-014's error model, the seven meet their numbers, but F2, F5 and F6 carry conditions, listed below the table.
>
> One head costs **\$640.20** against the \$700 limit and averages **3.66 W** against 5 W. The longest lead time is 12 weeks.
>
> | Feature | What we use | Key number |
> |---|---|---|
> | F1 Surface state | Lasers at 1064, 1310, 1450 and 1550 nm | Water and ice at least 4.9σ apart (needs 3σ) |
> | F2 Water film | Same lasers as F1 | 0.016 mm error up to 0.5 mm; 0.136 mm up to 3.0 mm (limits 0.05 and 0.15) |
> | F3 Road temperature | 5° thermopile, 8 to 14 µm, germanium window | 210 mm spot; ±0.72 °C under a clear sky |
> | F4 Head height | 905 nm pulsed ranging module | ±15 mm; 3 m range in full sun |
> | F5 Visibility | 850 nm forward scatter head on the mast | ±12 % |
> | F6 Night picture | 940 nm strobe bar | 1.48 W/m² on the road; needs 0.69 |
> | F7 Dirty window | 850 nm LED and photodiode at the window rim | Always flags by 15 % loss |
> | F8 Residual salt | SC-10, not light | Within 3 g/m² of both wipe tests in the log |
>
> **Why not the TR-2 pair:** with 1310 and 1550 nm alone, every water film looks the same as an ice film about a third as thick. I checked all 91 sets of two to four quoted lasers that arrive within 16 weeks. The set above is the cheapest of the two that pass.
>
> **What could change the result**
> - **F2 (Igor):** it only holds at 3 mm if each head stores its own 1310 nm laser wavelength. The ±5 nm tolerance alone shifts the reading by about 0.2 mm. TN-014's film model was also fitted only up to 2 mm.
> - **F6 (Teresa):** the lamp quote gives no distance for its light figure. I estimate one bar falls about 20 % short at the 1800 mm mount. Please measure it on a pilot head. A second bar would bring the head to \$681.20 and 4.01 W.
> - **F5 (Peter):** the vendor gives no separate accuracy for snow. Please try the shelf sample in blowing snow, before 2 November if you can.
> - **SC-10 (Teresa):** the new parts use every port on the board, and the folder doesn't say how the SC-10 connects. Please check before starting the board changes. Ports and driver channels are marked on the parts list; the channel order is my choice.
> - **Pilot order (Monique):** Belcourt's minimum lot is 50 for each of the two coated windows, and the pilot needs 12. That is \$6,400 at the qty 25 price, with 38 of each left for production. Their quote runs out on 15 December.
>
> The Open points sheet lists these and the smaller items by name. The calcs are live, and Igor can type other wavelengths into the yellow cells.
>
> The workbook is `output/TR-3_photonic_selection.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 27 minutes | 4 | 1 |
| Without it | 40 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The parts, costs, power and board connections hold up and can be ordered from. But the road temperature accuracy is overstated for the recommended setting, and the advice to the firmware engineer would push readings past the limit.
  - Rework the road temperature error at the recommended sky setting with the full emissivity allowance, then correct the selection row to state which setting each figure needs and where it exceeds ±1.0 °C. (30 minutes)
  - Correct the firmware advice on road temperature: choosing emissivity by surface type only works if the sky temperature is also measured or adjusted. (10 minutes)
- **40 minutes** (counts). The parts, costs, power and board connections are sound and can be ordered from. But the road temperature entry claims a pass it does not quite earn, and its firmware tip could push readings over the limit.
  - Rework the road temperature error with the full surface allowance, adjust the sky setting so it stays within 1 °C, and correct the figures and conditions in the selection row. (30 minutes)
  - Correct the firmware advice on road temperature: choosing the surface type automatically only helps if the sky temperature is also measured or adjusted. (10 minutes)
- **40 minutes**. The part choices, costs, power and board connections hold up and can be ordered from. But the road temperature accuracy going into the specification is overstated, and one firmware tip would push readings outside the limit.
  - Rework the road temperature error with the required emissivity allowance, pick a sky setting that stays within ±1.0 °C (about -24 °C looks workable), and correct the quoted figures everywhere. (30 minutes)
  - Correct the firmware advice: choosing emissivity by road surface only helps if the sky temperature is also measured or adjusted; otherwise dry road under cloud reads too warm. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The road temperature row says the recommended -21 °C sky setting keeps error to ±0.88 °C. That leaves out the required emissivity allowance. With it, a clear night gives about ±1.03 °C, over the ±1.0 °C limit. *(reasoning or advice)*
2. It tells the firmware engineer it is "better" to let the surface reading choose the emissivity. With a fixed sky setting, dry road under cloud then reads up to 1.2 °C warm, over the limit. The sky temperature must also be measured or adjusted. *(reasoning or advice)*
3. The road temperature row quotes ±0.72 and ±0.96 °C without saying they need a -35 °C sky setting, which the work advises against. At the recommended -21 °C, the errors add to about ±1.13 °C, and this is not shown. *(fact or figure)*

Slips that would do no harm:

1. The 1550 nm height sensor is rejected because "asphalt is darker" than the 10 % it needs. Only new asphalt is; aged asphalt is about 16 %. Fresh snow, at about 4 %, is the stronger reason. The rejection is still right. *(wording)*

The verdict: The parts chosen for all eight features are sound, and cost, power, lead time and laser safety all check out. The weak spot is road temperature: the recommended firmware settings can exceed the ±1.0 °C limit, and the summary hides this.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | It tests every laser combination with live formulas and picks the cheapest set that truly separates water from ice and measures 3 mm films. | It tests all 91 quoted laser combinations with live formulas and finds the cheapest set that truly separates water from ice and reads thick films. | It tests all 91 possible laser combinations with live formulas and proves the chosen four are the cheapest set meeting every requirement. |
| What holds it back | The road temperature error claims leave out part of the allowance, so the recommended sky setting slightly exceeds the ±1.0 °C limit. | The road temperature advice understates error: the recommended sky setting slightly exceeds the ±1.0 °C limit once the required emissivity allowance is included. | The road temperature figures mix two sky settings and understate the error, which slightly exceeds the ±1.0 °C limit at the recommended setting. |
| Why this grade | All eight choices are sound, within cost and power limits, and backed by checkable calculations and useful open points. The temperature error is understated, but that changes a firmware setting, not the parts ordered. | All eight choices are sound, within cost and power limits, and backed by checkable calculations. It flags risks most people would miss. The road temperature firmware advice needs correcting, but the chosen sensor still stands. | Every part choice is sound, within cost, power and lead time, and backed by checkable calculations. It also flags real risks, such as weak lamp light at full height. The temperature error is a firmware-setting issue, not a wrong part. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Parts, costs, power and board connections are right and ready for the order. The main risks are listed with named owners. The remaining faults are wording or an unused corner of a checker, and none changes a choice.
- **27 minutes** (counts). The parts chosen, costs, power and port list are sound and can be ordered from. But two statements going into the specification promise more than is proven, and the eye-safety check can wrongly pass an untested laser.
  - In the head height row, say the brightness figure is for dry asphalt and wet was never measured, and add a wet-asphalt, full-sun test to the open points. (10 minutes)
  - Fix the eye-safety check so a laser wavelength missing from its list shows a warning or failure instead of counting as zero and passing. (12 minutes)
  - In the dirty window row, replace "always comes on by 15 %" with wording that excludes clear liquid deicer, which the sensor cannot see. (5 minutes)
- **40 minutes**. The parts, costs, power and port assignments hold up and can be ordered from. But the page going into the specification overstates three features, and the eye-safety check can wrongly pass an unlisted laser. All are quick fixes.
  - Say in the head height row that wet asphalt in full sun was never measured, and give someone the job of testing it before the 250 order. (10 minutes)
  - Make the laser eye-safety check show a failure or warning, not a pass, when someone types a wavelength it has no limit for. (15 minutes)
  - State road temperature error at the recommended sky setting: ±0.88 °C, or 1.13 °C if errors add, over the limit. List it as conditional. (10 minutes)
  - Add to the dirty window row that clear liquid deicer will not set off the alarm, so it does not promise "always". (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The eye-safety check recognises only eight laser wavelengths. Igor is invited to type others, but any unlisted one counts as zero and still shows "Class 1 met". Entering 905 nm passes when it should fail at about 1.33 against a limit of 1. *(does not work)*
2. The message quotes road temperature error as ±0.72 °C, which assumes a sky setting the workbook advises against. At the recommended setting it is ±0.88 °C, or 1.13 °C if errors add, over the ±1.0 limit. Road temperature is not listed as conditional. *(reasoning or advice)*
3. The selection sheet and message say the dirty window alarm always comes on by 15 % loss. The sensor only sees films that scatter light, so clear liquid deicer will not trigger it. That exception appears only in the back sheets. *(fact or figure)*
4. Head height must work on wet asphalt in full sun. The selection row gives only the dry asphalt brightness, without saying it is dry. Wet asphalt was never measured, which only a calculation note admits, and nobody is asked to test it. *(missing)*

Slips that would do no harm:

1. The rejected spectrometer is said to separate water from ice by only 1.4σ. That treats it as four fixed wavelengths; using its full range gives roughly 26σ. Rejecting it is still right, because it misses the thick-film limit and costs too much. *(fact or figure)*

The verdict: The part choices, cost, power and main calculations are sound and hold up when recomputed. However, the summary overstates road temperature, dirty window and wet-road height performance, and the eye-safety check wrongly passes laser wavelengths it does not recognise.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It picks a four-laser set that truly separates water from ice, proves it with live formulas, and stays within cost, power and lead time. | It picks a laser set that truly separates water from ice, proven by comparing all 91 quoted combinations, within cost, power and lead limits. | It picks workable quoted parts for every feature, proves the four-laser choice with live calculations, and totals cost and power within limits. |
| What holds it back | Some caveats stay off the main sheet, and the laser safety check silently passes wavelengths it does not recognise. | Some claims are firmer than the evidence: road temperature error, the dirty window alarm, wet asphalt ranging, and an eye-safety check that ignores unlisted wavelengths. | Some headline claims are firmer than the evidence, notably road temperature accuracy and the dirty window alarm, and the laser safety check ignores unlisted wavelengths. |
| Why this grade | All eight choices are sound, within budget and backed by checkable calculations, with named follow-ups for real risks. The confirmed mistakes are overstated margins and a weak checking tool; none changes what should be ordered. | Every part choice is sound and can be ordered, totals fit the limits, ports are marked and most risks go to named people. The overstated claims need a few added caveats but change no selection. | Every part choice holds up, the order can go ahead, and the board ports are marked. Most real risks are assigned to named people. The flaws are overstated margins and a checking-tool gap, not wrong selections. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the Quotes, Absorption and Surfaces sheets with the input files cell by cell: no differences.
- Rebuilt the parts list total: \$640.20, 3.66 W, longest lead 12 weeks; with a second lamp \$681.20 and 4.01 W. All correct.
- Coded the TN-014 film model independently for all 91 laser sets. The chosen set gives F1 4.92σ, F2 0.016 mm and 0.136 mm, matching the workbook. With the least-absorbed line as reference, only two sets pass.
- Checked the 1310 nm tolerance shift (about 0.2 mm at 3 mm), the uncorrected-pavement case and the 1490 and 980 nm alternatives: they agree with the workbook.
- Checked the Class 1 sums for the chosen lasers: 0.72 and 0.25, correct.
- Recalculated the workbook in LibreOffice with other reference wavelengths in the yellow cell. F1 and F2 update correctly; the Class 1 result is wrong for any wavelength not in the Laser class table.
- Recomputed F3 spot size (210 mm for the 5° sensor, 421 mm for the 10°) and the sky and emissivity errors with my own Planck integral. The workbook's arithmetic is right, but the headline figure does not belong to the recommended setting.
- Recomputed the F4 path length (2078 mm), F5 transmissometer error (279 % at 1,000 m) and F6 irradiance (1.48 against 0.69 W/m², with an estimated 0.55 at 1800 mm): all correct.
- Checked field log quotations, quote expiry dates, the \$6,400 minimum-lot sum, window grit losses, temperature ratings and port assignments against the inputs: all correct.
- Viewed page images of the Selection, Parts list, Open points and F1-F2 chosen sheets: readable, no overlapping or cut-off text.

Inspector 2:

- Rebuilt the TN-014 film model from the bench data. Chosen set 1064/1310/1450/1550 gives 4.92σ, 0.016 mm and 0.136 mm. Matches.
- Re-ran the alternatives with 1064 or 980 nm as reference. 1490 for 1450 gives 2.72σ, 980 for 1064 gives 0.181 mm, 1625 for 1550 passes. All match.
- Counted the laser sets inside 16 weeks: 91. Matches.
- Class 1 sums for the chosen set: 0.721 and 0.25. Correct.
- Recalculated the whole workbook in LibreOffice: no differences from the stored values.
- Compared the Quotes, Absorption and Surfaces sheets with the input files cell by cell: no differences.
- Parts list: \$640.20, 3.66 W and 12 weeks are correct. Second lamp gives \$681.20 and 4.01 W. Temperature ratings and port assignments are correct.
- Typed other wavelengths into the yellow cells as the message invites. The Class 1 check gives false passes.
- F3: spot sizes of 210 and 421 mm are correct. Rebuilt the Planck-band error for both sky settings, clear and cloudy. The ±1.0 °C limit is not held in all cases.
- F4 slant path, F5 transmissometer error, F6 irradiance and F8 log differences: arithmetic is correct.
- Field log dates and quotes cited in the work: correct.
- Looked at the page images of the Selection, Parts list and F1-F2 chosen sheets: readable, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. F1 and F2: four emitters, 1064 (reference), 1310, 1450 and 1550 nm, on one InGaAs detector (E-02, E-03, E-04, E-06, D-01, with O-01 x4, O-02, O-03). Of all sets of up to four quoted diodes with a 980 or 1064 nm reference, only 1064+1310+1450 plus 1550, 1625 or 1650 meets both features; 1550 is cheapest, and 1650 also misses the 16-week lead time.
   - The work **agrees**
2. F1 number: water and ice are about 12 sigma apart at 0.10 mm and about 4.9 sigma at 1.0 mm (limit 3). The TR-2 pair 1310/1550 gives about 0 because any water film matches some ice film. 1064/1310/1550 gives about 0.7 at 0.10 mm and swapping 1450 for 1490 gives about 2.7, so both fail. Snow is bright at 1064 (about 0.4 to 0.8) and has a 1550/1064 ratio near 0.04 to 0.07, unlike pavement or paint.
   - The work **agrees**
3. F2 number: 1 sigma water thickness error is about 0.016 mm at 0.5 mm and 0.136 mm at 3.0 mm (limits 0.05 and 0.15). 1450/1550 carry thin films; 1310 against 1064 carries films above about 1 mm. With 980 as reference the error at 3 mm is about 0.18 mm, which fails.
   - The work **agrees**
4. F3: 8-14 um thermopile with 5 degree field, T-02, behind germanium/DLC window W-05. Spot at 2078 mm slant is about 181 mm, about 210 mm along the tilted axis (limit 250); the 10 degree T-01 gives about 364 mm and fails. Emissivity error of 0.02 with a -35 C sky is about 0.6 C at 0 C, so with the 0.3 C sensor error it stays within 1.0 C. Sapphire does not pass this band; ZnSe and HDPE fail the grit test.
   - The work **agrees**
5. F4: 905 nm pulsed time-of-flight module H-02 through P3 (W-08). Others fail: 940 nm VCSEL reaches 0.8 m in full sun, the 655 nm sensor is Class 2 and visible, 1550 nm needs a 10 % target but fresh snow returns about 4 %, and ultrasonic is lost on loose snow.
   - The work **agrees**
6. F5: 850 nm forward scatter at 42 degrees, V-01, on the mast. A 0.6 m transmissometer sees only about 0.18 % loss at 1,000 m range against 0.5 % stability; backscatter is off by 50 % in snow. F6: 940 nm LED bar L-02, about 1.48 W/m2 on the road against 0.69 W/m2 needed after scaling for camera response; 850 nm has enough light but a visible red glow.
   - The work **agrees**
7. F7: side-lit 850 nm backscatter pair F-01 behind window P1, which is sapphire W-03 (1 % grit loss). F8: no photonic method fits. Quoted Raman is Class 3B, works at 7.5 mm and chloride ions have no useful Raman band; the refractometer needs liquid contact. Keep the SC-10 conductivity puck.
   - The work **agrees**
8. Totals for one head: \$640.20 against \$700, 3.66 W against 5 W, longest lead time 12 weeks against 16. Class 1 sums at 1.25 mW average per channel: 1.25/1.95 + 1.25/15.6 = 0.72 up to 1400 nm, and 2 x 1.25/10 = 0.25 above it, both below 1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
