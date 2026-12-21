# Write equations for tank sensor temperature errors

[All jobs](../../../README.md) › [Science](../../README.md) › [Physicists](../README.md) › everyday assignment for O\*NET task 10904

> **O\*NET task:** Describe and express observations and conclusions in mathematical terms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a colleague's observations of ultrasonic tank level errors into a technical note of equations, limits, uncertainties and check values that a firmware engineer can code. |
|:---|:---|
| Employer (invented) | Split Rock Level & Flow, Inc., Sioux Falls, SD |
| To hand over | Technical note (Word) |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Amy Ward <award@splitrocklevel.com>  
> **To:** Luz Guzman <lguzman@splitrocklevel.com>  
> **Date:** Wed, 18 Nov 2026, 8:42 AM  
> **Subject:** Fwd: Equations for LT-40 roof temperature correction
>
> Good morning Luz,
>
> This one has your name on it. Hassan's column tests came out beautifully, and what we have now is a very good set of observations in words and tables. Could you turn them into a technical note that puts what he saw, and what we conclude from it, into equations? Carlos's message below says what he needs from it.
>
> Please use the attached template and send me one Word file. The next number is TN-26-14, job RD-2631. Distribution is Carlos, Hassan and Heather Long. Hassan's fits are sound, so no need to redo them. Just show that your equations agree with them.
>
> Wednesday the 25th would be lovely, so we can all enjoy Thanksgiving. Thank you, as always!
>
> Amy
>
> Attached: RD-2631 notebook (PDF), reduced results (Excel), EM-40 section 4 (PDF), TN template (Word)
>
> ---------- Forwarded message ----------  
> **From:** Carlos King <cking@splitrocklevel.com>  
> **To:** Amy Ward <award@splitrocklevel.com>  
> **Date:** Tue, 17 Nov 2026, 4:15 PM  
> **Subject:** Equations for LT-40 roof temperature correction
>
> Hi Amy,
>
> I'm starting on firmware 3.3 and would like to build in what Hassan learned. From R&D I need:
>
> - The distance equation to use for each hardware option (none, -R, -P, -RP), in a form I can code directly, with no iteration or lookup tables
> - What to do when the roof is warmer than the liquid and when it is colder
> - The error that remains with each option, the range it holds over, and the uncertainty at about 4 m
> - Distances worked through for runs B-05, C-04 and E-02 with every option, to 0.1 mm, so I can test my code
>
> Heather would also love a simple rule for the application guide: how far off a stock LT-40 reads for a given distance and roof-to-liquid difference.
>
> Many thanks to you both,  
> Carlos

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EM-40\_section\_4\_level\_calculation.pdf](inputs/EM-40_section_4_level_calculation.pdf) · PDF, 74 KB
- [LT40\_headspace\_results.xlsx](inputs/LT40_headspace_results.xlsx) · Excel workbook, 21 KB
- [RD-2631\_notebook\_headspace\_tests.pdf](inputs/RD-2631_notebook_headspace_tests.pdf) · PDF, 178 KB
- [TN\_template.docx](inputs/TN_template.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TN-26-14\_LT-40\_distance\_equations.docx](output/TN-26-14_LT-40_distance_equations.docx) · Word document, 264 KB

TN-26-14\_LT-40\_distance\_equations.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TN-26-14_LT-40_distance_equations.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TN-26-14_LT-40_distance_equations.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Amy,
>
> TN-26-14 is ready, in the template, as one Word file. The equations agree with Hassan's fits within the limits he gave. For example, the warm-roof error at 4 m comes out at 3.29 mm per kelvin against his 3.30 ± 0.05.
>
> **For Carlos:** the distance equations are in section 5.1, also written as five lines of code. The worked distances for B-05, C-04 and E-02 are in section 6. I compiled the code lines, and they match those distances to 0.1 mm.
>
> | Option | Equation to use | Temperature error left at 4 m | Uncertainty at 4 m (coverage factor 2) |
> |---|---|---|---|
> | None | Unchanged | 3.3 mm per K long with a warm roof, 3.5 short with a cold one | ± 5.8 mm |
> | -R | One equation, warm or cold roof | About 1 mm | ± 5.0 mm |
> | -P | Pin scaling, warm or cold roof | 2.8 mm per K long with a warm roof, 1 to 3 mm short with a cold one | ± 7.2 mm |
> | -RP | New equation when the roof is warmer, pin scaling when it is colder | Within 1.4 mm warm, 1 to 3 mm short cold | ± 7.5 mm |
>
> - **The -RP switch matters.** The warm-roof equation used under a cold roof would read 39 mm long on C-04.
> - **Gas:** none and -R still read 12 mm long at 4 m for each 1 % of CO₂. The pin options remove that.
>
> **For Heather:** a stock LT-40 is off by 1 % of the distance for every 12 °C (22 °F) between roof and liquid. The level reads low under a warm roof and high under a cold one.
>
> **Before we promise corrected accuracy to customers:**
> - **Sun coming and going:** Hassan's column took 5 to 6 hours to settle under a warm roof. Until it settles, I calculate that -R and -RP could be off by about 3 mm per kelvin at 4 m. I recommend following one outdoor tank through a sunny day first.
> - **Humid air:** all the tests were in dry or CO₂-dosed air. From standard air properties, saturated air at 30 °C would make none and -R read about 27 mm short at 4 m.
> - **Range:** the tests stop at 4.6 m, 30 K warmer and 14 K colder. Beyond that, the accuracy is calculated, not measured.
>
> **Before you issue it:**
> - I dated it 25 November, the day you asked for, so please change that if it goes out on another day.
> - "Approved" is blank for you.
> - I could not open the file in Word here. I checked the layout with pictures standing in for the equations, and checked the equations separately, so please page through it once in Word.
>
> Luz
>
> The file is output/TN-26-14_LT-40_distance_equations.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 4 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 minutes**. The equations, code and test values are sound and match the measurements, so the firmware work can start. One accuracy figure meant for the customer guide is tighter than the published specification and needs correcting first.
  - In the application-guide section, change the instrument's own accuracy at 4 m from ± 6 mm to the published ± 10 mm, so customers are not promised too much. (4 minutes)
- **4 minutes** (counts). The equations, code and worked test distances are sound and agree with the measurements, so the firmware work can start. One accuracy figure meant for the customer guide is tighter than the published one and needs correcting first.
  - In the application-guide section, replace the instrument's "± 6 mm at 4 m" with the published ± 10 mm, or clearly label 6 mm as a calculated figure not for customers. (4 minutes)
- **4 minutes**. The equations, code and worked test values are right and match the measurements, so the firmware work can start. One accuracy figure meant for customers is tighter than the published one and needs a quick correction.
  - In the application-guide section, replace the instrument's "± 6 mm at 4 m" with the published ± 10 mm, so customers are not promised better accuracy than the specification. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The application-guide section gives "the instrument's own ± 6 mm at 4 m". The published accuracy there is ± 10 mm, as the note says elsewhere. The 6 mm is a calculated uncertainty and is not labelled, so customers could be promised too much. *(fact or figure)*

The verdict: The note gives correct, directly codable equations for every hardware option, and its check values, remaining errors and uncertainties hold up when recalculated from the test data. Its one fault is an unlabelled ± 6 mm accuracy in the application-guide text, where the published figure is ± 10 mm.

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
| What it does best | It derives an exact, iteration-free formula for the pin-plus-RTD option, with a warm/cold switch, ready-to-paste code and check values that recompute correctly. | It derives an exact, iteration-free equation for the combined sensor option, with a warm/cold switch, ready-to-use code and check values that recompute correctly. | It derives an exact, iteration-free distance equation for the pin-plus-RTD option, with a warm/cold switch, ready-to-paste code and check values that reproduce correctly. |
| What holds it back | The application-guide section calls ± 6 mm at 4 m the instrument's own accuracy, when the published figure is ± 10 mm. | The customer rule quotes the instrument's own accuracy as ± 6 mm at 4 m, when the published figure is ± 10 mm. | The application-guide text calls ± 6 mm at 4 m the instrument's own accuracy, though the published figure there is ± 10 mm. |
| Why this grade | The programmer gets correct formulas, code, limits and test values, and the equations match the lab results. One mislabelled accuracy figure in the customer-guide text needs a quick fix but does not affect the firmware. | The firmware engineer can code and test directly from this note, and its equations match the measurements. It also warns about untested field conditions. One mislabelled accuracy figure in the customer rule needs a one-line fix. | The firmware engineer can code and test directly from this note, and its equations match the lab results. It also warns about untested conditions. One mislabelled accuracy figure in the customer guidance needs a quick correction. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It gives the firmware engineer equations he can code directly, errors, limits and test distances, which I recomputed and they match. The simple customer rule fits the tests. Equations are blank in the previews but present in the Word file.
- **Nothing** (counts). Every question asked is answered. The distances I recalculated for the three test runs match the note, the equations agree with the measurements, and limits are stated honestly. Equations missing from the page images are properly present in the Word file.
- **Nothing**. Every question Carlos and Heather asked is answered. The equations match the test results, and I recomputed the worked distances and they agree to 0.1 mm. Limits are stated plainly. Approval is only the usual sign-off.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The note gives correct, ready-to-code distance equations for every hardware option. They match the test results, and the worked distances, uncertainties and simple rule all hold up when recalculated. Untested conditions are stated openly, and no real mistakes were found.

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
| What it does best | It derives an exact, iteration-free equation for the hardest hardware option and shows every equation agreeing with the test results. | It derives an exact, iteration-free equation for the combined sensor option, switches correctly for cold roofs, and proves it against the test data. | It derives an exact, non-iterative -RP distance equation, gives it as ready code, and checks every option against Hassan's test runs. |
| What holds it back | The author never saw the finished equations in Word, so the requester must page through the file before issuing it. | The author never checked the finished layout in Word, and the note is dense, with some large blank areas on pages. | It is dense, leaves some pages part empty, and its equations were never checked in Word, so Amy must page through it before issue. |
| Why this grade | Everything requested is there and correct: equations ready to code, remaining errors, uncertainty, worked distances and a simple rule. My recalculation matched its check values. It also warns about sun, humidity and untested ranges, which many professionals would miss. | The distances I recomputed match to 0.1 mm, every question asked is answered, and the code is ready to use. It also warns about untested field conditions, such as changing sun and humid air, that many professionals would miss. | Everything Carlos and Heather asked for is there and usable. I recomputed the worked distances and they match to 0.1 mm. It also warns about unsettled air and humidity, which many professionals would leave out. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Derived the straight-line and stirred-column travel times independently: equations (4) to (11), (13), (15), (17) and (18) are all correct, including the cancellation of D squared that leaves the -RP form closed.
- Recomputed all four option distances for every valid run from the workbook: every range in Table 2 matches.
- Recomputed the check values for B-05, C-04 and E-02, including the roots, r and the errors in parentheses: Tables 6 and 7 match to every printed digit except the last digit of r in single precision.
- Compiled the five code lines in single-precision C: they give the Table 7 distances to 0.1 mm, and the float error stays below 0.001 mm.
- Refitted the slopes: model 3.29, 2.81 and 3.52 mm/K against the notebook's 3.30, 2.82 and 3.5. The 24 K slopes are about 20 mm/m and agree.
- Checked run-by-run stock residuals: within 1.2 mm in series B and C and within 1.5 mm in series E, as stated.
- Propagated the EM-40 section 4.4 uncertainties numerically: the Table 3 contributions, the expanded values 5.6/4.9/7.2/7.5 and 5.8/5.0/7.0/7.0, and the 4.3 mm figure for a 0.2 mm pin all match.
- Checked the percentage uncertainties from 0.9 to 9 m: consistent with the note.
- Checked side claims: (18) reads 39 mm long on C-04; the pin-gradient method misses by 264 mm and 218 mm with about 60 mm uncertainty; the layer thickness fits at 0.03 m. All reproduced.
- Checked the unsettled-headspace and humid-air estimates: about 3 mm per K for -R and -RP, and about 0.4 % at 20 °C and 0.7 % at 30 °C. All reproduced.
- Tested the application-guide rule against all 16 runs in series B and C: worst miss is 3.5 mm on C-04, inside the stated 4 mm, and the signs are right.
- Inspected the Word file: 25 native equation objects are present and well formed. They are blank only in the LibreOffice page images, and the message tells the reader to check them in Word.
- Compared the header, note number, job number, distribution, template sections and Figure 1 with the inputs: all consistent and nothing requested is missing.

Inspector 2:

- Derived the straight-line-profile travel time, -R equation (15) and closed-form -RP equation (18) independently: they match the note, and (18) is algebraically exact
- Recomputed all runs in series A to E from the workbook times with all four options: every range in Table 2 reproduces to 0.1 mm
- Recomputed check values for B-05, C-04 and E-02 (kelvin temperatures, square roots, r, all distances and errors): all match to the digits shown
- Evaluated the code lines in single and double precision: they agree with the table, with differences of about 0.001 mm or less
- Refitted error per kelvin at 4 m: 3.30 (stock, warm), 2.82 (pin, warm) and 3.55 (stock, cold) mm/K, consistent with the notebook and Table 1
- Rebuilt the uncertainty budget by finite differences from EM-40 section 4.4: U = 5.6/4.9/7.2/7.5 mm for B-05 and 5.8/5.0/7.0/7.0 mm for C-04; a 0.2 mm pin gives 4.3 mm; all match
- Checked side claims: (18) misused on C-04 reads +39 mm; the pin-gradient method misses by 264 and 218 mm with U of about 58 mm; all confirmed
- Checked the cold-layer thickness against the six pin times (scatter 0.02 to 0.07 m, weighted about 0.03) and string sensors (about 0.04 m): consistent
- Tested the 1 % per 12 °C rule on all 16 B and C runs: worst miss is 3.5 mm, within the stated 4 mm; the signs for level and distance are right
- Simulated an unsettled warm-roof column: -R up to about +3.3 mm/K and -RP up to about -2.8 mm/K at 4 m, as the note bounds them
- Checked the humidity, CO2, 9 m extrapolation and published-specification figures: they hold
- Inspected the Word XML: 25 native equations are present and well formed; the blanks in the page images come from the converter, not the file
- Checked the template sections, note number, job number, distribution, header, figure and every requested item: all present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Governing relation: with c = K\*sqrt(T(z)), t = 2\*integral(0 to D) dz/(K\*sqrt(T)). For the straight-line warm-roof profile this gives exactly t = 4D/[K(sqrt(Tx)+sqrt(TL))]; the effective speed is the mean of the two end speeds.
   - The work **agrees**
2. Stock (no option) error, warm roof: e/D = (K0/K)\*2\*sqrt(Tx)/(sqrt(Tx)+sqrt(TL)) - 1. In dry air this is about (Tx-TL)/(4\*Tmean), i.e. about 3.3 mm per K at 4.00 m and about 19.9 mm/m at 24 K, matching the notebook (3.30 +/- 0.05 and 19.9 +/- 0.2). Simple rule: reads long by about 0.08 % of distance per K of roof-to-liquid difference (1 % per 12 K), and short by the same amount when the roof is colder.
   - The work **agrees**
3. Cold roof: mixed core at Tm = (Tx+TL)/2, so e/D = sqrt(Tx/Tm) - 1, about (Tx-TL)/(4\*Tm), negative. About 3.5 mm per K at 4.00 m, matching 3.5 +/- 0.1. The size matches the warm case because the first-order error depends only on the path-mean temperature: e/D is about (Tx - Tmean)/(2\*Tmean).
   - The work **agrees**
4. -R option: D = K0\*t\*(sqrt(Tx)+sqrt(TL))/4, exact for warm roof and good for cold roof to order (Tx-TL)^2/(32\*T^2), below 0.4 mm at 4 m and 14 K. It does not correct for gas composition: e/D = K0/K - 1, about +0.31 x for CO2 volume fraction x (theory about 0.315).
   - The work **agrees**
5. -P option: D = d\*t/tp. Gas constant cancels. Warm roof leaves about (D-d)\*(Tx-TL)/(4\*Tmean), about 2.8 mm per K at 4.00 m (observed 2.82) and zero at D = d. Cold roof leaves 1 to 3 mm short, from the cold layer over the pin path.
   - The work **agrees**
6. -RP option, warm roof, closed form: with r = tp/t, D = (d/r)\*(sqrt(Tx)+sqrt(TL))/[2\*sqrt(Tx) - r\*(sqrt(Tx)-sqrt(TL))]. For Tx &lt;= TL use D = d/r. The two agree at Tx = TL, so switching there causes no step. Residuals in the warm runs B and E are within about 1.5 mm.
   - The work **agrees**
7. Check values in m (none, -R, -P, -RP): B-05 4.0809, 3.9997, 4.0694, 4.0001; C-04 3.9505, 3.9991, 3.9975, 3.9975; E-02 4.1161, 4.0347, 4.0666, 3.9979. Reference distances are 3.999, 4.000 and 3.999 m. An equivalent mixed-core -R form for C-04 gives 3.9994 m.
   - The work **agrees**
8. Expanded uncertainty (k = 2) at 4 m from the EM-40 4.4 inputs, not counting the systematic errors above: none about 5.6 mm, -R about 4.9 mm (dry air), -P about 7.2 mm, -RP about 7.5 mm. Pin position dominates the pin options (0.5 mm in 600 mm gives 3.3 mm at 4 m). Validity: settled column, D 1.0 to 4.6 m, Tx-TL from -14 to +30 K, evenly mixed gas, CO2 up to 5 %.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
