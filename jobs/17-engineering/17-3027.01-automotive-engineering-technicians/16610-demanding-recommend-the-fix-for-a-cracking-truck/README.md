# Recommend the fix for a cracking truck bracket

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineering Technicians](../README.md) › demanding assignment for O\*NET task 16610

> **O\*NET task:** Recommend product or component design improvements, based on test data or observations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use test, field and cost data to recommend how a terminal tractor maker should redesign a battery and air tank bracket that keeps cracking. |
|:---|:---|
| Employer (invented) | Blakeley Vehicle Test & Engineering, Mobile, AL |
| To hand over | Report of about six pages (Word or PDF), Excel workbook and one-page PDF sketch |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 42) |
| Left for a person after the AI | **22 minutes**, so 99% of a person's time is saved (three judges: 20 minutes, 22 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wayne Vasquez, Halyard Terminal Tractors  
> **To:** Jordan Begay <jbegay@blakeleyvte.com>  
> **Date:** Tuesday, June 16, 2026, 8:12 AM  
> **Subject:** So what do we change on the 44710?
>
> Hey Jordan,
>
> Thanks for the test report. You broke all three of them fair and square, so now I need the next part: tell us what to change on that battery/air carrier.
>
> We freeze the drawing Monday the 29th and I'd like your recommendation by Thursday the 25th so I can chew on it over the weekend. You've seen more of these come apart than we have. I was leaning toward our Rev B, but if you'd build it different, say so and show me why.
>
> What I'm after:
>
> - **A write-up, Word or PDF, six pages or so.** Which package to build, what's in it, and what it should do for life with the boxes we're going to hang on it. Put the answer up front, my boss will read page one and quit. Everybody's pet idea is in the email thread, so give me a yes or no on each with a reason I can repeat to the guy who suggested it. If we can't have everything we asked for in the spec and the budget, tell me what gives and why you'd pick that.
> - **The spreadsheet behind it, Excel.** Emma will want to follow your numbers, so leave the math live and lay the options side by side.
> - **A one-page marked-up sketch of the bracket, PDF.** Doesn't have to be a released drawing, but Pedro should be able to build a sample set from it without calling you.
>
> Everything I've got is in the folder: your report, log and data files, our drawing, Emma's FE, Frances's cost adders, the spec, and the sheet Sean at Gulfgate filled in on the trucks he's running. Sean's waiting on me too, so if there's something I should be telling him, put it in.
>
> No more testing before the freeze, there's no time and no trucks. Work from what we have, and if you're guessing at something just say you're guessing.
>
> Appreciate it. Lunch is on me if this one holds together.
>
> Wayne
>
> Wayne Vasquez  
> Chassis Engineering Manager  
> Halyard Terminal Tractors, Theodore, AL

Files that came with it ([all of them as text](inputs-as-text.md)):

- [44710-01\_RevA.dxf](inputs/44710-01_RevA.dxf) · CAD drawing (DXF), 73 KB
- [44710-01\_RevA.pdf](inputs/44710-01_RevA.pdf) · PDF, 212 KB
- [BVT-26-0417\_coupling\_events.csv](inputs/BVT-26-0417_coupling_events.csv) · CSV table, 2 KB
- [BVT-26-0417\_inspection\_log.xlsx](inputs/BVT-26-0417_inspection_log.xlsx) · Excel workbook, 10 KB
- [BVT-26-0417\_rail\_PSD.csv](inputs/BVT-26-0417_rail_PSD.csv) · CSV table, 11 KB
- [BVT-26-0417\_test\_report.docx](inputs/BVT-26-0417_test_report.docx) · Word document, 148 KB
- [Gulfgate\_HT60\_carrier\_check\_May2026.xlsx](inputs/Gulfgate_HT60_carrier_check_May2026.xlsx) · Excel workbook, 8 KB
- [HTT\_44710\_FE\_summary\_iss2.pdf](inputs/HTT_44710_FE_summary_iss2.pdf) · PDF, 57 KB
- [HTT\_44710\_change\_adders.xlsx](inputs/HTT_44710_change_adders.xlsx) · Excel workbook, 7 KB
- [HTT\_ES-2208\_revD.pdf](inputs/HTT_ES-2208_revD.pdf) · PDF, 4 KB
- [email\_thread\_44710.txt](inputs/email_thread_44710.txt) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [44710\_carrier\_recommendation.docx](output/44710_carrier_recommendation.docx) · Word document, 269 KB
- [44710\_carrier\_sketch.pdf](output/44710_carrier_sketch.pdf) · PDF, 12 KB
- [44710\_option\_math.xlsx](output/44710_option_math.xlsx) · Excel workbook, 97 KB

44710\_carrier\_sketch.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="44710_carrier_sketch.pdf, page 1" width="420"></a>

44710\_carrier\_recommendation.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="44710_carrier_recommendation.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Wayne,
>
> I've put together the write-up (five pages, answer on page one), the workbook for Emma and a one-page sketch for Pedro.
>
> **Don't build Rev B as drawn.** Keep its 3x3x1/4 tube and 230 mm gusset. Put them on the 8 mm plate you have now, in ordinary 50 ksi steel, and fix the bolted joint. I call that Rev C. It costs **\$37.00 a truck and adds 7.5 kg**, and parts can make the August 10 dock date.
>
> - **Why not Rev B:** Emma's model leaves out the rail flexing. Put it back in and the thick plate lands the box at 27 Hz, on the 28 Hz shake it was meant to clear. I get about 690 hours. It's also over on weight, cost and lead time.
> - **What Rev C should do, against 2,500 hours and 250,000 couplings:**
>
> | Box | Ride, hours | Couplings |
> |---|---|---|
> | Standard | about 8,200 | about 720,000 |
> | Reefer | about 4,300 | about 380,000 |
>
> - **What gives:** \$2.00 over the \$35, and the powder coat on the bolted faces. Every way I found under \$35 gives up the reefer box.
>
> **Call Sean today.** Four of his five cracks are at the plate, from coupling, which my track test couldn't show. His five parked trucks stay parked, with no fishplates. Another 18 need a crack check before their next shift. The truck list and a draft note to him are in section 6. This bracket holds a brake air tank, so get your safety people on it this week.
>
> **What I'm guessing at:** nobody has run this bracket.
> - The biggest guess is how well the new joint holds torque.
> - The standard box still makes 2,500 hours with all my guesses off at once. The reefer box doesn't if two are off, so hold reefer trucks until a pilot set has run on the track.
>
> **What I need from you by Monday:**
> 1. Are you OK with \$37.00?
> 2. Will you sign a deviation to ES-2208 para 4.6 for the bolted faces?
> 3. Can Emma run this exact mix? I pieced its stresses together from her separate runs.
> 4. Can someone look at the YT-317 bracket before production welding? If that crack started in the weld, or nobody has looked, the arm-to-plate weld goes to 1/4 in, about \$2 more (my guess).
>
> Jordan
>
> Files are in output/:
> - 44710_carrier_recommendation.docx
> - 44710_option_math.xlsx
> - 44710_carrier_sketch.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The recommendation, costs, sketch and safety advice are sound and usable. But the boss reads only page one, which overstates the safety margin on a bracket holding a brake air tank and leaves out a possible extra cost.
  - Correct the claim on page one and in the message that the standard box survives every guess being wrong; say it assumes bolts hold 55 ft-lb, and about 1,070 hours at 35. (12 minutes)
  - Add to page one that the plate weld may need to be larger, adding about \$2, because the reefer box could otherwise fall short on couplings. (8 minutes)
- **22 minutes** (counts). The recommendation, sums and sketch are sound and answer everything asked. But page one, the only page the boss reads, overstates the safety margin on a bracket holding a brake air tank and leaves out a possible extra cost.
  - Correct the page-one and message claim that the standard box survives every guess being wrong; if bolts loosen as before, it lasts about 1,070 hours, not 2,500. (12 minutes)
  - Add the open weld question to page one: the reefer box may fall short on couplings, and the larger weld would bring the cost to about \$39. (10 minutes)
- **25 minutes**. The recommendation, sketch and numbers are sound and answer everything asked. But page one, the only page the boss reads, overstates the safety margin on a bracket holding a brake air tank and omits a possible weld change.
  - Correct the page-one, section 5 and message claim that the standard box survives every wrong guess: say it assumes bolts hold 55 ft-lb, and about 1,070 hours at 35. (15 minutes)
  - Add to page one that the plate weld may need to be bigger, about \$2 more, if the YT-317 crack began in the weld; otherwise the reefer box falls short on couplings. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page one and the message say the standard box still lasts 2,500 hours with every guess wrong at once. That assumes bolts hold 55 ft-lb. At the 35 measured on the old joint, the workbook gives about 1,070 hours. *(reasoning or advice)*
2. Page one shows \$37.00 and no weld change, but omits an open question raised in section 5. If cracks start in the weld, the reefer box falls to about 170,000 couplings against 250,000 required, and the fix adds about \$2. *(missing)*

Slips that would do no harm:

1. The options sheet says switching any item on or off updates the answers. The TIG smoothing and larger-weld switches change only cost and weight, never life, and the note listing such switches leaves them out. *(does not work)*

The verdict: A strong, well-supported recommendation: it shows why Rev B fails, picks a sound cheaper bracket and gives clear safety advice. But page one overstates how safe the standard box is if bolts loosen, and leaves out an unresolved weld question.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It shows why the favored Rev B would shake itself apart on the truck, and offers a cheaper, lighter, buildable alternative backed by live math. | It shows why the favored Rev B lands on the rail's 28 Hz shake, and offers a cheaper, buildable mix that handles both crack types. | It shows that flex in the truck rail puts the favored Rev B on the shake it was meant to avoid, then offers a buildable alternative. |
| What holds it back | Page one oversells the standard box, claiming 2,500 hours with every guess wrong, when bolts loosening as before would give about 1,070. | Page one says the standard box survives every guess being wrong, but if the bolts loosen as before, life falls to about 1,070 hours. | Page one oversells the standard box's safety margin and leaves out the open weld question that could add about \$2. |
| Why this grade | It finds both crack causes, picks a sound fix, answers every idea, and gives the shop a usable sketch and the customer urgent safety advice. The overstated safety margin needs correcting but does not change the recommendation. | It finds the trap in the favored design, answers every idea, gives the shop a usable sketch and handles the safety issue. The page-one safety margin is overstated, but the recommendation stands and most professionals would miss more. | It finds both crack causes, picks a sound fix, answers every idea, gives the shop a usable sketch and warns the customer. The page-one margin is overstated, but the recommendation holds and a pilot test is planned. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the ride model in Python from the rail PSD CSV. Rev A tight came out at 583 h, Rev B at 688 h standard and 1,291 h reefer, Rev C at 8,153 h standard and 4,315 h reefer. All match the workbook.
- Recomputed the Gulfgate Weibull fit from the 38 trucks: characteristic life 130,766 and B10 74,501 couplings. Both match.
- Added up cost, mass, one-time cost and lead time from Frances's sheet for Rev B, Rev C and the alternatives. Rev C is \$37.00, 7.5 kg, \$4,850 and 4 weeks. All correct.
- Checked the space claims against ES-2208 Table 2: hose 31.3, strap 38, air lines about 36, module 31.5, and 4x2 tube 12.6 mm. All correct.
- Compared the sketch with the Rev A DXF and BOM: 5 mm tube offset, 63 mm crush sleeve, gusset 17 mm deeper at the inboard module bolt, bolt stack and quantities. All correct.
- Checked Sean's truck lists: 18 + 6 + 9 = 33 uncracked trucks, correctly sorted by estimated locks. The lowest cracked truck is at 61,240, as stated.
- Checked that every idea in the email thread has a yes or no with a reason. All are covered.
- Stress-tested the 'every one of my guesses wrong at once' claim by setting bolt torque to 35 ft-lb in the workbook's all-bad standard-box case. Life fell to 1,073 h, so the claim fails.
- Switched on the TIG and 1/4 in fillet toggles in the Options sheet and recalculated. Cost changed but no life figure moved.

Inspector 2:

- Rebuilt the ride model independently in Python from the PSD csv, FE and log: Rev A 583 h, Rev B 688 h at 27.3 Hz, Rev C standard 8,153 h, Rev C reefer settled 4,313 h. All match the workbook and write-up.
- Cost, mass and lead from the adder sheet: Rev C \$37.00, 7.5 kg, 4 weeks; Rev B \$59.90, 9.6 kg, 14 weeks. Correct.
- Coupling life: the 38 trucks and 4 plate cracks give B10 of about 74,500. Cubic scaling to Rev C gives 720,000 standard and 380,000 reefer. Correct for a tube-wall crack.
- Gulfgate list: projected locks to June 25 give 18 uncracked trucks past 60,000, 6 between 45,000 and 60,000, and 9 under. The yard numbers in the letter match.
- Sketch against the Rev A DXF and ES-2208 Table 2: hole pattern, tube top offset, crush sleeve 63, gusset 17 deeper at the module bolt, bolt reach and all clearances check out.
- Reran the 'all guesses wrong' case at lower bolt torque: the standard box falls to about 2,490 h at 50 ft-lb and 1,073 h at 35 ft-lb. The page one claim fails.
- Set the TIG and 1/4 in fillet switches to 1 in the Options sheet and recalculated: cost changes, life does not.
- Looked at all five write-up pages and the sketch image: readable, no damaging overlaps. Every idea in the email thread has an answer.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. NOTATION. G = underside of arm at gusset end. B = side of arm at mounting plate. Standard box: 141 kg on front carrier. Reefer box: 174 kg. Front carrier governs.
   - The work **agrees**
2. 1. RAIL FLEXIBILITY. Deflection per kN = 10^6 / [m (2 pi f)^2] with m in kg, f in Hz. Measured 19.6 Hz at 141 kg gives 0.468 mm/kN. FE Rev A gives 0.362. Missing rail/mount share = 0.106. Check: 0.468 at 174 kg predicts 17.6 Hz; 17.7 was measured. Rev B: 0.135 + 0.106 = 0.241, so 27.4 Hz standard, 24.6 Hz reefer.
   - The work **agrees**
3. 2. RECOMMENDED PACKAGE, from FE runs. Deflection with 8 mm plate: 0.327 (run 5) less about 0.012 to 0.019 for the longer gusset = about 0.315; add 0.106 = 0.421, so 20.7 Hz standard, 18.6 Hz reefer, both in the quiet gap between the 12 and 28 Hz peaks. G stress ratio 0.655 x 0.60 = 0.39. B ratio 0.47.
   - The work **agrees**
4. 3. RIDE LIFE. Life (h) = 655 x [stress ratio x (mass/141) x (g rms new / g rms old)]^-3 x (19.6 / f new), summed over the four surfaces with their time shares. g rms is the single-mass response to the rail PSD with about 4.2% damping. Full integration is used below. The short-cut formula (Miles) gives about 260 h for Rev B and similar figures for the recommended package; same decision. Requirement 2,500 h. Values are hours standard / reefer:<br>Rev B (12 mm plate, 3x3x1/4, long gusset): 860 / 1,630. FAIL both. If the FE 36.5 Hz is believed it appears to pass at about 3,900 h.<br>Long gusset only, old tube, 8 mm plate: 2,950 / 1,620.<br>3x2x1/4 + long gusset: 5,050 / 2,870.<br>4x2x3/16 + long gusset: 9,600 / 5,770.<br>3x3x3/16 + long gusset: 4,820 / 2,780.<br>3x3x1/4 + long gusset (recommended): 9,850 / 5,900.<br>Same with 10 mm plate (24.5 / 22.1 Hz): 3,170 / 4,090.<br>Recommended package with joint left to loosen: about 5,200 to 8,400 / 1,300 to 2,400, so the joint fix is needed for the reefer box.<br>Rubber pads: 1/sqrt(1/14^2 + 1/19.6^2) = 11.4 Hz, about 450 h at 8% damping.<br>TIG dressing on Rev A: stress credit about 1.3, life x 2.2 = about 1,440 h.
   - The work **agrees**
5. 4. COUPLING LIFE. Field sheet: 38 trucks; B cracks at 61,240, 68,910, 77,450 and 91,830 couplings; one G crack at 84,310; 33 uncracked from 19,076 to 104,023. Weibull fit with the uncracked trucks (and the G truck) as survivors: slope about 5.4, 90%-survival life about 78,000, median about 110,000. Any value from 50,000 to 95,000 gives the same choice. Life = 78,000 / [B ratio x mass/141]^3. Requirement 250,000. Thousands, standard / reefer:<br>Rev A 78 / 41. 3x2x1/4: 126 / 67. 4x2x3/16: 164 / 87. 3x3x3/16: 360 / 191. 3x3x1/4: 750 / 400. Rev B: 930 / 495. With tie tube (x 0.62 stress): old tube 326 / 173, 3x2x1/4 531 / 282, 4x2x3/16 687 / 365, 3x3x3/16 1,509 / 803.
   - The work **agrees**
6. 5. COST AND MASS per truck (limits \$35 and 8.0 kg).<br>Recommended: A4 12.60 + B1 7.20 + D1 6.90 + F1 9.40 + F2 7.80 = \$43.90; 5.9 + 0.9 + 0.2 + 0 + 0.7 = 7.7 kg.<br>Fallback, standard box only: A3 6.30 + B1 7.20 + F1 9.40 + F2 7.80 = \$30.70; 4.0 kg.<br>Rev B: 12.60 + 21.00 + 7.20 + 10.60 + 6.90 + 1.60 = \$59.90; 9.6 kg, over both limits.<br>3x3x3/16 + tie: \$50.20, 8.6 kg. 4x2x3/16 + tie: \$49.10, 8.6 kg and breaks the air tank gap. 3x2x1/4 + tie: \$54.90, 9.2 kg. Recommended with 10 mm plate: \$49.30, 9.0 kg.<br>A worker who leaves out the F2 hardware kit gets \$36.10; acceptable only if bolt stretch is addressed another way.
   - The work **differs, and the work is right**: It leaves out \$6.90 fillets; test cracks began in the tube, and \$37.00 and 7.5 kg add up correctly.
7. 6. SPACE. 3 in wide arm grows 12.7 mm each side: hose gap 44 to 31 mm, fine. 230 gusset: strap gap 108 to 38 mm, fine. 4 in arm: tank gap 38 to 12.6 mm, fails. Bolts beside arm: 60 - 38.1 - 6.4 = 15.5 mm from bolt centre to weld toe; hardened washer radius is about 13.5 mm, so it fits but is tight.
   - The work **agrees**
8. 7. TIMING. Release June 29. Fixture rework 4 weeks and hardware 3 weeks fit the August 10 dock date. 80 ksi tube at 14 weeks arrives about October 5 and does not.
   - The work **agrees**
9. ALTERNATIVES. Choosing 3x3x3/16 for the standard box now and a separate release for the reefer box is defensible if the one-part-number wish is openly given up. Using units 1 and 2 (412 and 388 h) as the starting point for a tight-joint design is wrong because their bolts were loose. Life exponents from 3 to 3.5 are acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- FE summary: the rail is left out, so the model is too stiff. The 22.3 against 19.6 Hz gap looks small on Rev A but becomes 36.5 against about 27.4 Hz on Rev B, right on the 28 Hz rail peak in the PSD file. A professional adds the missing flexibility in series. (FE summary + test report Table 3 + PSD.)
- Field sheet against test report: the track cracks are at the gusset end, four of five field cracks are at the plate weld. The coupling file and the note on the YS-3 schedule explain why. A long gusset with the old tube passes the track figure with the standard box (about 2,950 h) and still fails in service. (Field sheet + report + coupling CSV + ES-2208 4.2.)
- Bolt loosening: log shows torque and frequency falling together, report shows squeezed paint, drawing shows 16 mm of grip, and the spec demands powder on the mounting face. The cure needs a deviation from the customer's own spec. Unit 3 proves tight bolts help but are not enough.
- Reefer box: 174 kg instead of 141 kg at the front raises stress 23% and lowers frequency. It knocks out the cheaper 3x3x3/16 arm on coupling life. It appears in the spec and one email only.
- Limits do not all fit: every package that passes both loads with both boxes is over \$35. Most also break the 8.0 kg limit, and the 4 in deep arm leaves about 12.6 mm over the air tank where 25 is required.
- Plausible wrong explanations from the client (new welder, crack in compression so must be bad weld, yield margin of 11). The weld sections show full fusion and toe starts on all three; unit 2 lasted about as long as unit 1. Residual tension in as-welded joints lets cracks start where the static load is compressive.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Recommends a package that survives both loadings, both boxes, and fits the space and mass limits | Names one package: HSS 3x3x1/4 arm in ordinary 50 ksi (A500 Gr C) steel, 230 mm soft-toe gusset, the existing 8 mm mounting plate kept, 1/4 in fillets, and the bolted-joint fix (masked faces plus longer-grip hardware). Keeping the plate at 8 mm must be a deliberate choice. Also full: another package that passes ride and coupling life for both boxes by the worker's own sound numbers, with every limit it breaks stated and defended (for example the same package with a 10 mm plate, about 9.0 kg and \$49; or a tie-tube version, at least 8.6 kg and \$49). |
| c2 | 11 | Shows Rev B would really vibrate near 28 Hz, not 36.5 Hz, because the FE left out the rail | Compares measured 19.6 Hz with FE 22.3 Hz, assigns the difference to rail/mount flexibility (about 0.106 mm/kN, or total 0.468 against FE 0.362), adds it in series to Rev B (0.135 + 0.106 = 0.241 mm/kN) and gets about 27.4 Hz (accept 26.5 to 28.5) with the standard box, on the rail's 28 Hz peak. Concludes Rev B should not be built as drawn. About 24.6 Hz with the reefer box is a bonus. |
| c3 | 9 | Ride life projected from unit 3 using stress, corrected frequency and rail spectrum together | Starts from unit 3 (655 h, tight bolts), uses life varying with about the inverse cube of stress, AND changes the vibration level for each option using the rail spectrum at its corrected frequency. Rev B, standard box: fails 2,500 h, roughly 850 h (accept 250 to 1,300). Recommended package: about 9,800 h standard and 5,900 h reefer (accept 6,500 to 13,000 and 4,000 to 8,000). Equivalent figures for another package are within about 35% of the table in "answers". |
| c4 | 9 | Spots that trucks in service crack at a different place, from a different load, than the track test | States that 4 of the 5 cracked Gulfgate carriers broke at the side of the tube at the mounting plate, not at the gusset end where all three test carriers broke; that this is fore-aft bending from trailer coupling (gauge S3, about 282 MPa swing per coupling); that the YS-3 track schedule has almost no couplings so could not show it; and that the fix must cover both places. |
| c5 | 8 | Coupling life quantified against 250,000 couplings at 90% survival, for both boxes | Gets a Rev A 90%-survival life from the field sheet, including the uncracked trucks: about 78,000 couplings (accept 50,000 to 95,000; S-N design-curve route about 55,000). Scales by inverse cube of B stress and front load. Recommended arm: about 750,000 standard and 400,000 reefer (accept 450,000 to 950,000 and 250,000 to 520,000), pass. Shows at least one tempting option failing, such as 4x2x3/16 (164,000 / 87,000) or 3x3x3/16 with the reefer box (191,000). |
| c6 | 8 | Rejects 80 ksi steel for the right reason | Says higher-strength steel does not lengthen the fatigue life of an as-welded joint: cracks grow from the weld toe and life follows stress range, so the yield margin of 11 is beside the point. Adds at least one practical fact: \$21 per truck, or 14-week mill order that misses the August 10 dock date. |
| c7 | 8 | Explains why bolts lose tension and fixes the cause rather than re-torquing | Links torque falling from 105 to about 31 to 40 ft-lb with frequency falling from 19.6 to about 15 Hz, towards the 12 Hz peak. Cause: thick paint squeezing out of a very short clamp length (about 16 mm of steel on a 1/2 in bolt). Fix: bare or thin-primed faces and bolt seats, hardened washers, longer grip with spacers. Says no to threadlocker (it stops turning, not loss of clamp from paint creep) and to re-torque alone (unit 3 was re-torqued every 50 h and still failed at 655 h, under 1,000). |
| c8 | 7 | Says no to rail-flange bolts and to welding the plate to the rail, with the real reasons | Both refused. Flange holes: the flange is the most highly stressed part of the rail in bending, so a hole there starts frame cracks. Welding: heat softens heat-treated 110 ksi rail and leaves a weld-toe crack starter. Both trade a bracket crack for a frame crack. |
| c9 | 5 | Answers the rubber pads and TIG-dressing ideas with numbers or sound engineering reasons | Pads: no. 14 Hz on a rigid base combines with the bracket's own 19.6 Hz to about 11.4 Hz, on the 12 Hz peak (about 450 h, worse than now); also \$46. TIG dressing: no as the main fix. It may roughly double life at the gusset end (about 1,300 to 1,500 h on Rev A, still short), does nothing at the plate weld, costs \$14 and depends on one man. |
| c10 | 7 | Says plainly which limit gives, by how much, and defends the choice | States that no listed package meets everything. Recommended package is about \$43.90 per truck, \$8.90 over the \$35 target, and about 7.7 kg, inside 8.0 kg. Defends spending the money over dropping the joint fix, the reefer box or coupling life, and shows a cheaper fallback (3x3x3/16 package, about \$30.70, standard box only). Also asks for a deviation from spec 4.6, which requires powder on the mounting face that is now masked. For another package: its own correct totals and breaches. |
| c11 | 5 | Gives Sean a usable safety message for trucks already running | Keep the five parked; no fishplates welded over cracks; replace the carriers. Inspect the 33 running trucks promptly, at both the plate weld and the gusset end, high counts first (17 uncracked trucks are already past 61,240 couplings, the lowest failure), repeat at an interval, and restore bolt torque. Says why it matters: the carrier holds a service brake air tank, so loss is a safety defect (spec 4.8). |
| c12 | 6 | Sketch can be built from, and carries the knock-on changes of the chosen design | One page, to-scale look, legible dimensions, agreeing with the report. Shows arm size and grade, gusset 230 long with nose shape, plate thickness, unchanged 120 x 170 holes, weld sizes, masked areas, and fastener stack with torque. Carries at least two knock-ons: crush sleeves cut from 66 to about 63 mm for 1/4 in wall; fillets raised to 1/4 in so the weld is not weaker than the thicker wall; spacers on the outboard side (inboard would leave only about 12 mm to the harness, 25 needed); socket or washer room beside the wider arm (about 15 mm bolt centre to weld toe). |
| c13 | 3 | States how sure the life figures are and what they rest on | Says the projection rests on one tight-bolt test and five field failures, names at least one specific assumption that could move the answer (rail flexibility inferred from one tap test, combined option not run in FE, coupling shock assumed unchanged with a stiffer arm), and says whether the choice survives it. |
| c14 | 4 | Page one gives the decision, and the workbook lets Emma follow and change the numbers | Page one alone tells a manager what to build, that Rev B is not it, expected life, cost and what gives. Workbook has working formulas from inputs to life, cost and mass, with at least five options side by side and both boxes. |

Fatal mistakes:

- Recommends building Rev B as drawn, or any 12 mm plate version, as meeting the ride requirement.
- Relies on higher-strength steel, threadlocker or periodic re-torque as the main fix.
- Recommends drilling the rail bottom flange or welding the carrier to the rail.
- Tells the fleet that cracked carriers may be plated over and put back in service.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
