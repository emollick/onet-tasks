# Screen uses for an infrared detector line

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › everyday assignment for O\*NET task 18192

> **O\*NET task:** Determine commercial, industrial, scientific, or other uses for electro-optical applications or devices.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which of 15 requested uses suit a maker's nine infrared detectors, add a few new ones, and write the customer guide. |
|:---|:---|
| Employer (invented) | Kingsessing Instrument Company, Philadelphia, PA |
| To hand over | Excel screening workbook and Word customer guide |
| Time a person needs from scratch | **24 hours** (three estimates: 20, 24, 26) |
| Left for a person after the AI | **10 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kyle Jenkins  
> **To:** whoever has my desk from Monday  
> **Date:** Friday, May 15, 2026  
> **Re:** KD detectors: what are they good for?
>
> Hey,
>
> I'm off to the gauge group on Monday, so this one's yours. Sorry, and also enjoy, it's a fun one.
>
> We've been making the KD infrared detectors for our own gauges for years and now we sell them loose. Astrid Guerrero, who runs OEM Components, wants to know what else people can use them for, and which uses we're happy to put our name to. I've been collecting requests since January. They're in the request log, with two customer e-mails for the ones that wouldn't fit in a cell. Nothing has been worked through yet.
>
> Two things to hand over:
>
> 1. **The fit screen, .xlsx.** Every live request against all nine KD parts, done the CN-12 way. I'd like a front sheet Astrid can read in a couple of minutes: verdict, part, the reason or condition, and yearly value at list, biggest first. Keep the working behind it as live formulas so Lisa Richardson in the fab can poke at it.
> 2. **The customer guide, .docx.** It's AG-114 rev A, "Where to use KD series detectors". Follow the shape of AG-097, the silicon one I did last fall. Three pages at most.
>
> One more bit. The log only has what people happened to ask for. Add two or three uses nobody's asked about that you reckon the KDs would be good at. Put in typical numbers from what you know, screen them the same way, and mark them as ours in the workbook. If they pass, they go in the guide too.
>
> Astrid wants both by Thursday the 21st. Lucas Luna puts the guide on the website after that, so write it for a customer's engineer.
>
> Thanks, and good luck!
>
> Kyle

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AG-097\_KS\_guide\_revB.docx](inputs/AG-097_KS_guide_revB.docx) · Word document, 39 KB
- [CN-12\_screening\_note\_revD.docx](inputs/CN-12_screening_note_revD.docx) · Word document, 39 KB
- [DS-KD\_datasheet\_revC.pdf](inputs/DS-KD_datasheet_revC.pdf) · PDF, 238 KB
- [KD\_price\_list\_2026.xlsx](inputs/KD_price_list_2026.xlsx) · Excel workbook, 6 KB
- [KD\_response\_min.csv](inputs/KD_response_min.csv) · CSV table, 7 KB
- [KD\_use\_requests\_2026.xlsx](inputs/KD_use_requests_2026.xlsx) · Excel workbook, 9 KB
- [OE-26-022\_Bridesburg\_strip\_temperature.eml](inputs/OE-26-022_Bridesburg_strip_temperature.eml) · email, 1 KB
- [OE-26-030\_Lansdale\_FT-NIR.eml](inputs/OE-26-030_Lansdale_FT-NIR.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AG-114\_KD\_guide\_revA.docx](output/AG-114_KD_guide_revA.docx) · Word document, 40 KB
- [KD\_fit\_screen\_2026.xlsx](output/KD_fit_screen_2026.xlsx) · Excel workbook, 221 KB

AG-114\_KD\_guide\_revA.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="AG-114_KD_guide_revA.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="AG-114_KD_guide_revA.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've finished the fit screen for Astrid and the customer guide, AG-114 rev A, which runs to three pages. Of the 15 live requests, 12 pass: 8 Fit and 4 Conditional, worth \$695,120 a year at list.
>
> **The main results**
> - **Biggest by value:** plastic flake sorting (\$127,800), the road ice sensor (\$117,600) and the fiber power meter (\$74,400).
> - **Conditional:**
>   - The thulium laser monitor needs a filter in front of the detector.
>   - The FT-NIR is short of light at one end of its range.
>   - Skin hydration is medical and the HF alarm is life safety, so both wait on Stephen Kim.
> - **No:**
>   - The CO2 sensor, at 20,000 a year, needs 4.26 µm, and no KD part sees past 2.6 µm.
>   - The singlet oxygen glow and the drone range finder have far too little light.
> - **Our own ideas:** plastic film thickness, ammonia slip and fiber Bragg grating readers all come out as Fit and are in the guide. Their light levels and quantities are my typical figures, so they are kept out of the total.
>
> The workbook runs on live formulas and reproduces the worked example in CN-12. If a change alters a verdict or part, the front sheet re-sorts and flags any reason that needs rewording.
>
> **To settle before anyone quotes**
> 1. **FT-NIR:** how much total light reaches the detector with a sample in? CN-12 counts noise only from the weakest light, but an FT instrument sees all wavelengths at once. At the full open-beam level the margin would drop from 1.5 to about 0.2.
> 2. **Plastic sorting:** is 900 a year detectors or machines? I read it as detectors. At list, 1,000 detectors cost \$112,000, less than the 900 they want.
> 3. **Brass strip temperature:** can their amplifier hold its offset? The uncooled part passes, but 1 °C of strip is only about 27 nV at the detector. The one-stage cooled part is the safer choice.
> 4. **Methane finder:** would they heat the roof box? If it stays above −25 °C, a \$46 part replaces the \$142 one, and the yearly value falls from \$56,800 to \$18,400. The guide says so openly, so check Astrid is happy with that.
>
> **Before Lucas publishes**
> - Stephen Kim should see the skin moisture and HF alarm entries. They are printed as Conditional, with "talk to us before you design it in".
> - The silicon guide offers an evaluation board. I found no sign of one for KD, so this guide asks customers to send their numbers instead.
>
> Files are in /work/output:
> - KD_fit_screen_2026.xlsx
> - AG-114_KD_guide_revA.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | 8 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every request is screened by the house method, the sums hold up, and guide and workbook agree. The loose remark about one moisture reference band follows the customer's own wording and changes no part choice or figure.
- **Nothing** (the middle answer). I recalculated nearly every use; parts, verdicts, values and printed light levels hold up, and the guide follows house rules. The loose sentence on powder moisture repeats the customer's own description and changes nobody's choice of part.
- **Nothing**. Every live request is screened by the company's own method, with live formulas and correct parts and prices. The guide fits three pages. One loose phrase about moisture reference bands changes no part choice or number.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword the guide's powder moisture sentence to say water absorbs at both 1,450 and 1,940 nm, and only 1,800 nm is the reference correcting for color and distance.
- **8 minutes** (counts). Reword the guide's powder moisture sentence to say water also absorbs at 1,450 nm, more weakly than at 1,940 nm, and that 1,800 nm is the fairly neutral reference.
- **10 minutes**. Rewrite the guide's powder moisture sentence to say water also absorbs at 1,450 nm, more weakly than at 1,940 nm, and only 1,800 nm serves as the fairly neutral reference.

**Confirmed mistakes**

Mistakes that matter:

1. The guide's powder moisture paragraph says the bands beside 1,940 nm simply correct for color and distance. One of them, 1,450 nm, is itself absorbed by water, as the guide says under skin moisture. Only 1,800 nm is a fairly neutral reference. *(fact or figure)*

The verdict: The screen picks the right part and verdict for all 15 live requests, with sound live calculations and a clear front sheet. The three-page guide matches it, but wrongly treats a water-absorbing wavelength as a neutral reference for powder moisture.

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
| What it does best | All 15 live requests are screened correctly against nine parts with live formulas, catching traps such as the cold cut-off shift that rules out the cheaper methane part. | Screens all 15 live requests against all nine parts with live formulas, catching the cold cut-off, surroundings limits, price breaks and the strip-temperature radiation calculation. | Every live request is screened against all nine parts with live formulas, checked against the house worked example, and summed up on a quick-reading front sheet. |
| What holds it back | The guide's powder moisture paragraph treats 1,450 nm as a plain reference band, though water absorbs there too, which a customer's engineer could notice. | The guide's powder moisture paragraph wrongly treats 1,450 nm as a neutral reference band, though water absorbs there too. | The guide's powder moisture paragraph wrongly treats 1,450 nm as a neutral reference, though water absorbs there, and that would go on the website. |
| Why this grade | My own recalculation of most requests matched its margins and part choices. The front sheet reads quickly, the guide fits three pages, and useful warnings go beyond the house method. One loose sentence about water bands is easily fixed. | The verdicts, parts and values follow the company's screening rules and hold up. The front sheet reads quickly, and the guide fits three pages with practical advice. The one confirmed error is a sentence that is easily corrected. | The verdicts, parts and values follow the company's method, and the traps in the requests were caught. It also warns of problems the method misses. The one wrong sentence in the guide is quickly fixed and changes no recommendation. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The screen follows the house method, the figures I checked hold, and the guide fits three pages. The loose line on moisture reference bands echoes the customer's own request and changes no part, number or verdict.
- **Nothing** (the middle answer). Every guide light limit I recalculated matched, and the parts follow the company's method. The loose sentence on powder moisture reference colors repeats the customer's own setup and changes neither the part nor its figures.
- **Nothing**. Every part choice, verdict and light figure I recalculated matches. The loose powder moisture sentence follows the customer's own description of their bands and changes no part, number or decision. Open questions are clearly flagged.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Reword the guide's powder moisture paragraph so only 1,800 nm is the reference for color and distance, and 1,450 nm is described as a second, weaker water band.
- **10 minutes** (counts). Reword the guide's powder moisture paragraph to say water absorbs at 1,450 nm too, so only 1,800 nm serves as the reference for color and distance.
- **10 minutes**. Reword the guide's powder moisture paragraph so only 1,800 nm is the reference and 1,450 nm is described as a second, weaker water band, then check it still fits three pages.

### Confirmed mistakes

Mistakes that matter:

1. The customer guide's powder moisture entry treats 1,450 nm as a neutral reference that corrects for color and distance. Water absorbs there too, as the guide's own skin moisture entry says. Only 1,800 nm is a fairly quiet reference. *(fact or figure)*

The verdict: The screening workbook is sound: verdicts, parts, margins and yearly values all check out, and the open questions are raised honestly. The three-page guide is ready apart from one sentence that wrongly presents a water-absorbing wavelength as a neutral reference.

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
| What it does best | Screens every live request against all nine parts with live formulas, catching traps such as cold cut-off shift, hot shunt resistance and the thulium filter. | Every live request is screened correctly against all nine parts in live formulas, with a front sheet that gives clear verdicts, reasons and values. | It screens every live request against all nine parts with live formulas, catching traps such as the cold methane cut-off and the per-area road light. |
| What holds it back | The public guide wrongly treats 1,450 nm as a neutral reference for powder moisture, though water absorbs there too. | The customer guide wrongly treats 1,450 nm as a neutral reference for powder moisture, which a customer's engineer would notice and must be fixed before publishing. | The public guide wrongly treats 1,450 nm, where water also absorbs, as a neutral reference for powder moisture, so one sentence needs correcting before publication. |
| Why this grade | Verdicts, parts and values follow the house method, the front sheet reads quickly, and the guide fits three pages. One wrong sentence on moisture needs fixing before publishing, but it changes no part choice or number. | The parts, verdicts and values hold up, and the note raises real risks before anyone quotes. One sentence in the guide has the physics wrong, but it is quickly fixed and changes no recommendation. | The verdicts, parts and values follow the house method, and the front sheet reads quickly. The message raises real risks before anyone quotes. One wrong sentence of physics in the guide is easily fixed and changes no recommendation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the full CN-12 screen in separate code for 15 live requests x 9 parts: every named part, verdict and yearly value matches. Totals agree: 8 Fit, 4 Conditional, 3 No, \$695,120.
- Recalculated the brass strip light from Planck's law: 2.67 nW at 150 °C and 28:1 for 1 °C. Both match the Strip temp sheet, as do the 280 Ω and 27 nV figures.
- Recalculated all 15 'smallest signal' figures in the guide, plus the 3.3 nW methane and 2.6 µW FT-NIR figures: all match, rounded up as CN-12 asks.
- Screened the three 'ours' uses separately: film thickness KD26-10 (margin 4.9), ammonia slip KD17-10 (8.3) and fiber Bragg grating KD17-03 (4.6) are all Fit, as stated.
- Compared the Response sheet with KD\_response\_min.csv: no differences. The Parts values I checked match the datasheet limits and price list.
- Checked the Screen sheet formulas for consistency down all 189 rows: no broken or odd formulas, and no error values in the workbook.
- Recalculated the workbook in LibreOffice with changed inputs (temperature, quantity, medical flag, wavelength, most light): verdicts, parts, order and the reword flag all update as claimed.
- Checked the what-ifs: heated methane box gives KD17-10 at \$18,400; FT-NIR with 50 % more light gives margin 2.2; FT-NIR from 9,000 cm-1 gives 2.6; 200 µW total light gives about 0.2. All correct.
- Read the guide's page images: three pages, AG-097 section order, no customer names, quantities or prices, conditions spelled out, 'Look elsewhere' present.
- Checked the guide's datasheet claims (cut-off shift, spot limits, linear limits, heatsinks, surroundings): all agree with DS-KD rev C.

Inspector 2:

- Read the brief, CN-12, DS-KD, the price list, the log and both e-mails. Screened all 15 live requests against all 9 parts in my own code before comparing. Every verdict, named part, margin and yearly value matched, including the \$695,120 total (8 Fit, 4 Conditional, 3 No).
- Rebuilt the strip temperature light from Planck's law: 2.67 nW at 150 °C, about 28:1 wanted, KD26-10 margin 2.7. This agrees with the workbook.
- Recalculated all 15 'Smallest signal' figures in the guide, plus the 3.3 nW (methane, heated housing) and 2.6 µW (FT-NIR from 9,000 cm-1) figures. All are correct to two significant figures, rounded up.
- Compared the workbook's response table with KD\_response\_min.csv (201 rows, no differences), and its part limits and prices with DS-KD rev C and PL-26-KD. No errors found.
- Recalculated the workbook in LibreOffice with changed inputs (warmer roof box, 1,000 plastic-sorting detectors, colder strip, brighter FT-NIR lamp). The front sheet re-sorted, and it flagged the reason text whenever the part or verdict changed, as the message claims.
- Checked the guide's side figures: KD17 passes the methane line at about -33 °C, 280 Ω shunt at 50 °C, 7 % response drop at 1,650 nm and 0 °C, 0.24 mm and 2.4 mm spot limits, heatsink ratings. All are right.
- Checked the message's figures: 27 nV per °C of strip, FT-NIR margin about 0.2 at full open beam, \$18,400 methane alternative, \$112,000 for 1,000 detectors. All are right.
- Checked the guide against AG-097 and the CN-12 print rules: three pages, same sections and table columns, conditions stated, no customer names, quantities or prices. All page images are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 15 live requests: 18 logged, less OE-26-009 (superseded by 011), 014 (withdrawn) and 020 (passed to the silicon team). Verdicts: 8 Fit, 4 Conditional, 3 No.
   - The work **agrees**
2. Fits, with part and margin: 011 fiber power meter KD17-30, 2.6; 012 marking-laser pulse monitor KD17-03, 5.8 (2 ns edge means 175 MHz, 46 dB means 200:1); 015 dryer moisture KD22-10, 2.5; 016 plastics sorter KD22-10, 3.0 (KD17 fails at 1730 nm); 018 methane KD22-10, 2.6; 019 CO stack KD26-10T, 7.0; 022 strip temperature KD26-10, 2.7; 028 road sensor KD17-30, 2.5.
   - The work **agrees**
3. Deciding checks: for 018 methane, KD17 is out because its cut-off falls to 1,648 nm at -40 C (1,700 - 0.8 x 65), short of 1,653.7 nm. For 019 CO, uncooled KD26-10 is only Conditional at 1.4, and the two-stage parts are out because +55 C is above their +50 C limit.
   - The work **agrees**
4. 022 strip temperature: Planck radiance over 2.0-2.4 um at 150 C with emissivity 0.30, 65 % transmission, 8 mm spot at 600 mm and 25 mm aperture gives about 2.7 nW on the detector and about 95 pW per degree C. The signal to screen is the 95 pW, with a required ratio of 1. KD26-10 at 50 C gives a margin of about 2.7.
   - The work **agrees**
5. Conditional: 027 thulium monitor KD22-10 (6 mW is over the 2 mW linear limit, so attenuate at least 3 times, about OD 0.5 or more; margin is about 360 before the attenuator). 030 FT-NIR KD26-10T2, margin 1.5 at 10,000 cm-1 (50 % more lamp light gives 2.2, or starting at 9,000 cm-1 gives 2.6). 031 skin hydration KD17-10, margin 5.6, medical. 033 HF alarm KD17-10, margin 5.4, life safety. The last two need Stephen Kim's sign-off.
   - The work **agrees**
6. No: 021 CO2 at 4.26 um is beyond every cut-off (suits a thermopile, pyroelectric, PbSe, InAsSb or MCT detector). 024 singlet oxygen at 0.05 pW has a best margin of about 0.14 among parts that pass the spot check (suits a photon counter). 025 range finder, 4 nW in 100 MHz, gives a signal-to-noise near 0.02 against 8 wanted (suits an APD).
   - The work **agrees**
7. Yearly value at list, biggest first: 016 \$127,800; 028 \$117,600; 011 \$74,400; 031 \$68,000; 030 \$65,700; 018 \$56,800; 015 \$49,700; 019 \$40,080; 027 \$35,500; 012 \$31,500; 022 \$17,920; 033 \$10,120. Each is quantity times the list price for that quantity. The three No uses have no value.
   - The work **agrees**
8. Smallest signals for the guide (margin of exactly 2, rounded up, allow one in the last digit): 011 77 pW; 012 0.16 mW; 015 40 nW; 016 0.14 uW; 018 69 nW; 019 1.1 uW; 022 72 pW; 027 0.18 uW; 028 2.3 nW on the chip; 030 4.8 uW; 031 6.8 nW; 033 14 nW. The guide leaves out customer names, quantities and prices. The worker's own two or three uses will vary; each needs plausible typical inputs and the same screen.
   - The work **differs, and the work is right**: Only strip temperature differs: 2.1 nW total light at 28:1, equivalent to a 72 pW change. Others match.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
