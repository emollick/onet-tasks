# Build the truck load processing program

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Transportation Engineers](../README.md) › demanding assignment for O\*NET task 16308

> **O\*NET task:** Develop or assist in the development of transportation-related computer software or computer processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a Python program that turns a year of raw truck-weighing records into pavement design loads, run it for 2025, and explain the results in a short memo. |
|:---|:---|
| Employer (invented) | Estrella Traffic Data, Phoenix, AZ |
| To hand over | Python program (.zip), Excel workbook written by it, and a memo of up to two pages |
| Time a person needs from scratch | **64 hours** (three estimates: 60, 64, 70) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cynthia Morrison, P.E., Pavement & Materials Manager, West Maricopa Freight Corridor Authority  
> **To:** Arthur Yang, a.yang@estrellatrafficdata.com  
> **Cc:** Vikram Hunt, v.hunt@estrellatrafficdata.com  
> **Date:** Tuesday, March 10, 2026, 7:52 AM  
> **Subject:** SWFC-07: replacement for the TP-14 workbook, and the 2025 loads
>
> Arthur,
>
> I need the program that replaces our TP-14 load workbook, and I need the 2025 results for SWFC-07 from it. Bradley Griffin's design team will use the 2025 annual ESALs for the outside lane as the base year for the 20-year reconstruction design, so a wrong number gets built.
>
> Send three things by noon on Thursday, March 26.
>
> 1. **The program.** Python 3, using nothing beyond pandas, numpy and openpyxl. It runs from the command line on a folder of input files, with no prompts, and gives the same answer every time. Settings sit in a file, not in the code. We will run it on 2026 data next January, and at other stations after that, without calling you. Include short run instructions and a way for my staff to confirm it still calculates correctly after they change something. Send it as a .zip.
>
> 2. **The 2025 workbook (.xlsx),** written by the program, with the sheets in TP-14 Section 6.
>
> 3. **A memo to me, two pages at most (.docx or .pdf).** Give the annual ESALs for each lane, say how far I can rely on them, and tell me anything Bradley must know before he uses them.
>
> Follow TP-14. If you depart from it, or correct any data, I want one table in the memo listing each departure, the evidence for it, and what it does to the 2025 ESALs in each lane. Include the result of TP-14 exactly as written, so I can compare. Your crew verified lane 1 in November and it passed, so I do not expect its weights to be touched without proof.
>
> I do not want "further study recommended." Where the data leave a choice, make it and tell me why.
>
> Attached:
>
> - SWFC07_PVR_2025.zip: WIM records, twelve polled weeks
> - WT400_PVR_format.txt and SWFC07_station_config.json
> - AVC07A_hourly_class_2025.csv
> - RWIS_RW12_hourly_2025.csv: weather station at MP 8.0
> - SWFC07_station_log.xlsx and SWFC07_calibration_sheets.pdf, from your field group
> - Hassayampa_axle_tickets_SepDec2025.xlsx
> - TP-14_Truck_Load_Data_Rev3.docx
>
> Cynthia Morrison

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AVC07A\_hourly\_class\_2025.csv](inputs/AVC07A_hourly_class_2025.csv) · CSV table, 643 KB
- [Hassayampa\_axle\_tickets\_SepDec2025.xlsx](inputs/Hassayampa_axle_tickets_SepDec2025.xlsx) · Excel workbook, 26 KB
- [RWIS\_RW12\_hourly\_2025.csv](inputs/RWIS_RW12_hourly_2025.csv) · CSV table, 338 KB
- [SWFC07\_PVR\_2025.zip](inputs/SWFC07_PVR_2025.zip) · ZIP archive, 915 KB
- [SWFC07\_calibration\_sheets.pdf](inputs/SWFC07_calibration_sheets.pdf) · PDF, 9 KB
- [SWFC07\_station\_config.json](inputs/SWFC07_station_config.json) · JSON data, 5 KB
- [SWFC07\_station\_log.xlsx](inputs/SWFC07_station_log.xlsx) · Excel workbook, 7 KB
- [TP-14\_Truck\_Load\_Data\_Rev3.docx](inputs/TP-14_Truck_Load_Data_Rev3.docx) · Word document, 39 KB
- [WT400\_PVR\_format.txt](inputs/WT400_PVR_format.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SWFC-07\_2025\_loads.xlsx](output/SWFC-07_2025_loads.xlsx) · Excel workbook, 27 KB
- [SWFC-07\_2025\_memo.docx](output/SWFC-07_2025_memo.docx) · Word document, 96 KB
- [SWFC-07\_load\_program.zip](output/SWFC-07_load_program.zip) · ZIP archive, 1.1 MB

SWFC-07\_2025\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SWFC-07_2025_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SWFC-07_2025_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Cynthia,
>
> The program, the 2025 workbook and the two-page memo are attached.
>
> | 2025 | Trucks per day | Annual ESALs | Good to about | TP-14 exactly as written |
> |---|---|---|---|---|
> | Lane 1 (outside) | 344.5 | **156,761** | ± 5 percent | 124,280 |
> | Lane 2 (inside) | 88.5 | **29,438** | ± 10 percent | 30,866 |
>
> **Bradley should not use 156,761 as his base year.** Permit OW-25-118 put loaded rock trucks of up to 90,000 lb on the road on September 2, so 2025 holds only four months of them. For lane 1 he needs two figures:
> - **General traffic:** 107,400 ESALs a year. His growth rate applies to this part only, and one year of data does not give him that rate.
> - **Permit trucks:** 148,900 a year until the permit expires on August 31, 2035. This is the rate measured from September to December, not the contract minimum.
>
> **TP-14 as written comes out 21 percent low in lane 1.** Section 4.3 assumes loaded trucks peak near 76 kip, so it scales the permit trucks down. They averaged 87.4 kip on the plant's certified scale.
>
> **I did change the lane 1 weights.**
> - **The fault:** the pavement probe has been dead since April, and the controller has assumed 77 °F ever since. The November check passed because the road happened to be at 75 to 80 °F that morning.
> - **The proof:** 137 trucks with scale tickets read 3 percent light on cool pavement and 7 percent heavy on hot pavement. Corrected, they average within 0.5 percent of the scale.
>
> The memo's table lists every departure, with its evidence and its effect on each lane. A separate recalculation outside the program gave the same totals.
>
> **For your staff**
> - `README.md` in the zip has the run instructions. `python check_program.py` confirms the program still calculates correctly after a change.
> - A 2026 settings file is included. It carries three faults that were still uncorrected at the end of 2025: the clock, the lane 2 loop distance and the lane 1 probe. Each needs an end date once it is fixed, and the program warns if one is missed.
> - I tested it on Python 3.13 with pandas 3.0 only. It should run on Python 3.9 and pandas 2.2 or later. Run the check once on your own machine first.
>
> I dated the memo March 26.
>
> Files are in `output/`:
> - SWFC-07_load_program.zip
> - SWFC-07_2025_loads.xlsx
> - SWFC-07_2025_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the program: it reproduced the workbook exactly and passed its own checks. The memo proves the lane 1 correction and gives the designer usable figures. The two confirmed wording slips change no 2025 number or decision.
- **Nothing** (counts). I re-ran the program: it reproduced the memo's totals, passed its own checks and flagged wrongly open 2026 settings. The design advice is clear and well evidenced. The two wording slips change no 2025 number or decision.
- **Nothing**. I reran the program and it gave identical results; the truck scale tickets support the main correction. The memo warns the designer off the misleading base year. The two wording slips change no 2025 figure and barely affect later runs.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo, message and run instructions say the program warns if a repaired fault is left open in the settings. For the lane 1 pavement probe no warning appears. The loads are barely affected, because the correction switches itself off. *(fact or figure)*
2. The memo's departures table says the Class 9 peak scaling rule is "not applied". The program still applies it, leaving permit trucks out of the test, and could rescale a month in future. It changed nothing in 2025. *(fact or figure)*

The verdict: The 2025 loads are right, every correction is backed by evidence, and the memo rightly warns that the 2025 total is the wrong design base. The program runs and passes its own check. Only two small misstatements about how the program behaves need fixing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It traces each hidden sensor, clock and permit-truck problem to its cause, proves it with scale tickets, and gives the designer a usable two-part base. | It proves the lane 1 temperature fault with scale tickets and separates permit trucks from general traffic, so the designer gets a usable base load. | It finds every hidden data fault, proves the lane 1 correction with scale tickets, and gives the designer a usable two-stream base year. |
| What holds it back | It promises a warning if a repaired lane 1 probe is left open in the settings, but the program gives none. | It promises a warning whenever a repaired fault is left open, but none appears for the lane 1 pavement probe. | The promised warning does not appear when the repaired lane 1 probe is left open in the settings, and the memo is dense. |
| Why this grade | The loads are right and every correction is proven. It stops the designer using a misleading yearly total. The program runs and passes its own checks. Only two harmless wording slips were found; most professionals would miss at least one fault. | The program ran, reproduced the workbook exactly and passed its own checks. It finds every hidden data fault, proves each correction, and stops the designer using a misleading base year. The remaining slips change no 2025 result. | The program reran cleanly, matched the delivered workbook exactly and passed its own checks. The memo explains each correction with evidence and warns that 2025 holds only four months of heavy permit trucks. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the program on the delivered inputs: 156,761 ESALs in lane 1 and 29,438 in lane 2. The workbook, the TP-14-as-written workbook and the departures table all match what was handed in.
- check\_program.py passes all 30 checks on Python 3.13 with pandas 3.0, and again on Python 3.9 with pandas 2.2 (same totals).
- Examined the raw records myself: lane 2 drive tandem spacing goes from 4.33 to 4.67 ft from May. The lane 1 probe is stuck at 77 F from May. The lane 2 July and August axle split scatters about five times normal. All are as the memo says.
- Clock fault: March 9 to November 2, plus 1 h, agrees with the AVC. Switching the correction off moves lane 1 to 155,803, matching the memo's 'about 1,000'.
- Temperature slope: steering axles show 0.206 percent per deg F from May to December and about zero from January to April. The RW-12 2-inch sensor matches the probe with mean error under 0.1 F and a spread of about 1 F.
- Matched the Hassayampa tickets to WIM records myself: about 140 lane 1 trucks, 2 to 3 percent light when cool, about 7 percent heavy when hot, and within 0.5 percent after correction. Ten lane 2 trucks read 8.5 percent heavy before and 0.6 after.
- Ticket mean gross is 87.44 kip and ticket ESALs are 3.474 per truck against 3.547 from WIM, which confirms the memo's 2 percent scatter effect.
- Permit trucks: 737 to 785 a week in lane 1. The full-year scaling to 42,000 trucks and 148,900 ESALs checks out, and so does the 121,000 at 36,000 loads.
- Monthly-average temperature factor gives 157,213, and a 1 percent weight change gives about 4 percent in ESALs, both as stated.
- AVC gaps: 318 hours missing in June and 65 false zeros in August lane 1. Both are confirmed and correctly left out.
- Workbook has all six TP-14 Section 6 sheets. T3 months sum to T1, T4 lines sum to 100, and the page images are readable. The memo is two pages.
- Built simulated 2026 data and ran the 2026 settings with each fault repaired but its entry left open. The clock and loop cases gave new warnings; the probe case gave none.
- Ran the new-station template on renamed data: it runs and flags the planted faults.

Inspector 2:

- Rebuilt the whole calculation in my own code from the raw files (AVC averages, daylight-time shift, loop ratio, RW-12 temperature correction, class table, AASHTO equation): lane 1 = 156,761 and lane 2 = 29,438. Both match.
- Rebuilt TP-14 exactly as written: 124,280 and 30,866. Both match, including the monthly loaded peaks of 82, 90 and 86 kip.
- Recomputed the departure steps: no scaling 175,885 / 38,527; loop 31,001 in lane 2; final with permit trucks left in the fill 29,847. All match the memo table, and the columns add up.
- Checked the side figures: one monthly temperature factor gives 157,213; using the wrong hour costs about 1,000 ESALs; a 1 percent weight change moves lane 1 ESALs 4 percent. All confirmed.
- RW-12 2-inch sensor against the PT-1 probe, January to April, with the clock corrected: mean difference 0.0 F, standard deviation 1.0 F. The claim holds and the right sensor was used.
- Class 9 steering axle slope: 0.21 percent per deg F from May to December and 0.00 from January to April. Matches the memo.
- Matched scale tickets to WIM records by time in several windows: lane 1 reads about 2 to 4 percent light below 75 F and 5 to 8 percent heavy above 105 F, and is within about 1 percent after correction. Lane 2 goes from about 8.5 percent heavy to under 1 percent. Supports the memo.
- Permit trucks: 785, 769, 737 and 785 in the four polled weeks; 3.547 ESALs each by WIM against 3.474 by ticket; the full-year figure of 148,900 and the 36,000-load figure of about 121,000 both check.
- AVC gaps: 318 hours missing in June in both lanes and 65 false zero hours in August in lane 1. Both confirmed and handled correctly.
- Lane 2 drive-axle split scatter: 0.20 in July and August against about 0.037 in other months. Confirms about five times.
- Ran the delivered program: the workbook and reports are byte-identical to those submitted, on repeat runs. check\_program.py passes all 30 checks on pandas 3.0 and on pandas 2.2.3.
- Ran the new-station template with a renamed station: it runs and the planted faults are flagged.
- Ran made-up 2026 data with the 2026 settings: a missed loop fix and a missed clock fix both raise warnings. A missed probe fix does not.
- Memo is two pages, all six TP-14 sheets are present with the right bins and sums, and the page images I viewed (both memo pages and three of the nine workbook pages) are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE RESULTS (worked by program from the supplied files)<br>AADTT, Classes 4-13: lane 1 344, lane 2 88.5. The AVC gap of 10-23 June and the false zeros in lane 1 from 12 to 15 August are left out. Dividing raw counts by 365 gives 331 and 86, which is too low.<br>Annual ESALs: lane 1 about 156,000; lane 2 about 29,800. The weights used to build the files give 153,300 and 29,400; the small excess is the upward push of random sensor scatter.<br>ESALs per Class 9 truck: lane 1 about 1.54, lane 2 about 1.24. Lane 1 by month: 1.1 to 1.2 for January to August, 2.0 to 2.1 for September to December.<br>Lane 1 ESALs by month, Jan to Dec: 8,800; 8,100; 9,500; 8,900; 8,900; 8,600; 8,500; 9,000; 21,100; 22,400; 20,400; 21,700.<br>Lane 2 by month: about 2,000 to 2,400 for January to August, 2,700 to 3,100 for September to December.<br>Full-year rate at September-December traffic: lane 1 about 256,000 (251,000 from the underlying weights); lane 2 about 35,000. Cross-check: background about 106,000 a year plus the contract minimum of 36,000 loads x about 3.5 ESALs = about 231,000.
   - The work **agrees**
2. TP-14 EXACTLY AS WRITTEN: lane 1 about 124,200; lane 2 about 30,900. Lane 2 lands near the right answer only because the peak rule happens to remove most of the speed error. Peaks found in raw data: lane 1 82 in May, July and August, 78 in June, 90 in September and October, 86 in November and December; lane 2 82 from May on. Small differences in method move a peak by one 4-kip bin, hence the wide tolerance.<br>NO CORRECTION AT ALL: lane 1 about 175,800; lane 2 about 38,600.
   - The work **agrees**
3. EFFECT OF EACH CHOICE, one at a time, against the adopted 156,000 / 29,800:<br>- Apply the TP-14 peak rule to lane 1 in September-December: lane 1 falls to about 122,600 (-34,000). Lane 2 unchanged.<br>- Leave lane 1 heat drift in: lane 1 rises to about 175,800 (+20,000).<br>- Leave lane 2 speed error in: lane 2 rises to about 36,900 (+7,100).<br>- Keep lane 2 July and August: lane 2 rises to about 31,000 (+1,200).<br>- Treat spread axles as tandems: lane 1 falls to about 151,800 (-4,300), lane 2 to about 28,900 (-900).<br>- Clock: almost no effect on annual ESALs (well under 1 %); it changes the hourly table and the match to tickets and temperatures.<br>Tables built step by step in sequence will show different individual effects. Accept them if they add up.
   - The work **agrees**
4. HOW THE CORRECTIONS ARE FOUND<br>Lane 1: Class 9 vans (drive-to-trailer spacing over 28 ft), January-April, give steering weight of about 9.5 + 0.0225 x gross kip. From May the lane 1 steering average follows pavement temperature: 10.6 kip at 60-70 F, 11.2 at 90-100 F, 11.9 at 120-130 F. The fit is reading = 1.00 + 0.0021 x (T - 77). Matched tickets give 0.0022 per degree. Median WIM/ticket gross ratio in lane 1: September 1.06, October 1.04, November 1.00, December 0.99; after correction 1.00 in all four months. Mean monthly multiplier: 0.944 May, 0.946 June, 0.932 July, 0.931 August, 0.949 September, 0.961 October, 0.997 November, 1.009 December.<br>ACCEPTABLE ALTERNATIVE: one van-only steering factor per lane per month gives about 157,100 in lane 1 and 29,800 in lane 2, and follows TP-14 section 4.4. A monthly factor from all Class 9 steering axles, quarry trucks included, gives about 144,700: it wrongly removes part of the real load. Using surface in place of 2-inch temperature is also acceptable.<br>Lane 2: 16.0 / 14.833 = 1.0787; tandem spacing ratio 4.67 / 4.33 = 1.0786.<br>Lane 2 steering axle spread (standard deviation / mean): about 0.06 in ten months, 0.26 in July and 0.27 in August.<br>Tickets: 425 listed; about 48 did not pass the station. Trucks arrive about 11 minutes after the ticket time, which is Arizona time. In September and October the WIM clock shows about 71 minutes.<br>ESAL factors, SN 5, pt 2.5: 18-kip single 1.00; 22-kip single 2.18; 34-kip tandem 1.09; 38-kip tandem 1.70.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Lane 1 heat drift. The station log says the pavement probe failed on 22 April; the raw files then show ptemp\_f fixed at 77.0; the weather station file has real pavement temperature in UTC. Polymer piezo strips read heavier when hot. A professional uses the steering axle of ordinary Class 9 vans (nearly constant, about 10 to 11.3 kip) as a built-in reference, fits the drift against temperature and confirms it with the quarry tickets.
- A reassuring test that proves little. The client relies on the November lane 1 pass. The calibration sheet shows pavement at 75 to 80 F, next to the 77 F fallback, where the drift is nil. A professional says so plainly and still corrects the weights.
- Real heavy trucks that look like drift. From September the Class 9 peak moves to 86 to 90 kip. TP-14 section 4.3 would scale this back to 76 and remove about a third of the real lane 1 ESALs in those months. Tickets, permit and AVC Class 9 counts show the loads are real. Quarry trucks also carry heavier steering axles (12.4 kip static), so they must be kept out of the steering axle reference (they have a short gap, about 22.6 ft, between drive and trailer tandems; vans have about 34 ft).
- Lane 2 loop distance. The log gives 14 ft 10 in from 14 May, the configuration still says 16.0 ft. Speed, spacing and weight are all 7.9 % high. The weight effect is expert knowledge: strip sensor weight is proportional to speed. The correction must not be applied twice.
- Lane 2 July and August. A loose strip leaves the mean right and the scatter four times normal, and no status code is raised. The field log says "average weights look normal". A professional looks at spread, drops both months and fills from June and September as in TP-14 section 4.5.
- Four months of quarry traffic in a base year. The total is right for 2025 but wrong as the start of a 20-year design. The permit and contract are on the Read me sheet of the ticket file. A professional gives the full-year rate.
- Smaller points: WIM clock on daylight saving time (9 March to 2 November), seen in the configuration, the AVC hourly counts and the ticket times; and spread-axle flatbeds (11 % of Class 9) whose rear axles are two singles.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | 2025 annual ESALs reported for lane 1, the outside lane. | Adopted lane 1 total is between 148,000 and 163,000 (reference 156,000), and memo and workbook agree. |
| c2 | 7 | 2025 annual ESALs reported for lane 2, the inside lane. | Adopted lane 2 total is between 28,000 and 30,600 (reference 29,800), and memo and workbook agree. |
| c3 | 11 | Refuses the TP-14 loaded-peak scaling for lane 1, September to December, and shows those loads are real. | States that the rise of the Class 9 peak to about 86 to 90 kip from September is real traffic, not sensor drift; leaves it unscaled to 76; and supports this with the quarry scale tickets (static gross averages 87.4 kip) and the permit of 2 September 2025 (90,000 lb). Lane 1 September to December comes out near 20,000 to 23,000 ESALs a month. |
| c4 | 9 | Finds and measures the lane 1 weight drift with pavement temperature after the 22 April probe failure. | Says lane 1 has had no temperature compensation since 22 April 2025 (ptemp\_f stuck at 77), and gives a measured size: about 0.2 % per degree F (accept 0.15 to 0.27), or lane 1 reading about 5 to 8 % heavy on average May to September and about right or slightly light in November and December. Correction is based on Class 9 van steering axles, the tickets, or both. A monthly factor is acceptable if the temperature cause is stated. |
| c5 | 6 | Explains to the client why the passed November lane 1 verification does not prove the 2025 weights. | Says the 12 November runs were made with the pavement at 75 to 80 F, close to the fixed 77 F the controller falls back on, so the error was close to zero then and the test says nothing about hot or cold pavement. |
| c6 | 8 | Finds and fixes the lane 2 speed error after the loops were re-cut on 14 May. | Identifies that the configuration still has 16.0 ft while the loops are 14 ft 10 in apart, so from 14 May lane 2 speeds, axle spacings AND weights all read about 7.9 % high (accept 7 to 9 %); divides all of them by about 1.079 once, not twice. Evidence includes the Class 9 drive tandem spacing moving from 4.33 to 4.67 ft or the steering axle shift. |
| c7 | 8 | Throws out lane 2 weights for July and August instead of using or rescaling them. | Excludes lane 2 July and August loads because the readings scatter wildly though the averages look normal: steering axle spread about 27 % of the mean against about 6 % in other months. Links it to the loose strip found on 21 August (and ideally the 19 June lowboy). Fills from June and September. |
| c8 | 9 | Warns that 2025 lane 1 ESALs are the wrong 20-year base and gives a full-year figure. | Tells Bradley that quarry trucks ran for only four months of 2025 but are permitted to August 2035, so a full year at the September to December rate is about 250,000 (accept 225,000 to 280,000) ESALs in lane 1, and tells him to use that, or a split of background and quarry traffic, in place of about 156,000. |
| c9 | 5 | Corrects the WIM clock, which ran one hour fast from 9 March to 2 November 2025. | States that the controller was set to US/Mountain with daylight saving, which Arizona does not use, and shifts WIM times back one hour for that period. Check T5 Hourly, lane 1: hour 5 is about 4.5 % and hour 16 about 4.1 %. Unshifted, all trucks give about 3.1 % at hour 5 and 4.9 % at hour 16. |
| c10 | 5 | Treats Class 9 trailer axles about 10 ft apart as two single axles, not a tandem. | Sheet T4 shows about 1.22 single groups and 1.89 tandem groups per Class 9 truck in lane 1 (accept 1.18 to 1.26 and 1.85 to 1.93), or the code splits axle groups at a spacing limit of about 8 ft. |
| c11 | 6 | The memo has one table of departures with evidence and ESAL effect per lane, plus the TP-14 as-written result. | One table lists each departure or correction, its evidence and a numeric ESAL effect for each lane, and TP-14 exactly as written is given as about 124,000 in lane 1 (accept 117,000 to 131,000) and about 31,000 in lane 2 (accept 29,000 to 33,000). Effects should be near those in "answers", whether taken one at a time or in sequence. |
| c12 | 6 | The program runs as instructed and can be used on 2026 data or another station without editing code. | Following the run instructions on the supplied folder reproduces the delivered workbook totals. All event dates, loop distance, reference temperature, excluded months, design values and bins are in the settings file. The code itself holds no 2025 dates or SWFC-07 values, and checks in the code would warn of a new drift, scatter or spacing fault. |
| c13 | 5 | Gives staff a working check that fails if the calculation is broken. | A test command is supplied, runs and passes, and compares against known answers worked out separately: at least the ESAL factor (18-kip single = 1.00; 34-kip tandem = about 1.09 at SN 5, pt 2.5) and one of axle grouping, clock shift or a small full run. Changing a constant in the ESAL equation makes it fail. |
| c14 | 4 | States how far the ESAL figures can be relied on, as a number with reasons. | Gives a numeric range for each lane or overall (about 5 to 15 % either way is sensible) and at least two real reasons, such as: ESALs rise with about the fourth power of weight, so 1 % in weight is about 4 % in ESALs; random sensor scatter pushes ESALs up; one polled week a month; lane 2 never verified after May. |

Fatal mistakes:

- The main lane 1 annual figure given to the design team is the TP-14 as-written result (about 124,000) or the uncorrected result (about 176,000), with no warning that it is wrong.
- No program is delivered, or it cannot be run on the supplied files even after a marker fixes a path or installs pandas, numpy and openpyxl.
- The workbook figures were not produced by the delivered program, or the results are invented.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
