# Calculate third-quarter transport emissions by customer

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › everyday assignment for O\*NET task 20008

> **O\*NET task:** Assess the environmental impact or energy efficiency of logistics activities, using carbon mitigation software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate a container-pooling company's Q3 2026 freight emissions by load and customer, explain what changed since Q2, and prepare the carbon platform import file. |
|:---|:---|
| Employer (invented) | Hickman Creek Returnables, LLC, Lexington, KY |
| To hand over | Excel emissions workbook and CSV import file |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joe Ryan  
> **Date:** Wed, Oct 14, 2026  
> **Re:** Q3 transport emissions, yours now
>
> Sorry, this is rushed. I'm at the new wash line from tomorrow and between meetings until then, so the quarterly emissions run is yours. Everything's in the folder and it's all closed out: Vernon's TMS export is final and so is the fuel log.
>
> Two things to turn out for Q3 2026 (Jul–Sep):
>
> 1. **The Q3 emissions workbook (.xlsx).** Line-by-line calc for every delivered load, plus a Summary tab laid out like the Q2 one, with Q2 in the prior-quarter column. Live formulas please, so whoever has it in January can roll it forward. I only left you the Q2 Summary because my calc tabs were a mess of pasted values. Build your own.
> 2. **The FreightLeaf import file (.csv).** One file, all customers, per their spec. It has to tie to the workbook.
>
> Follow LE-014 for the method. Factors are in there; carrier values, lanes and tares are in the reference tables.
>
> Frances reads the Summary, Monday the 19th. Lisa takes the customer numbers from it for her statements and then publishes the import, so it has to load clean first time.
>
> Please do the "what moved" section properly this time. Q2 was a quiet quarter and I got away with three lines. Cardwell will be on the phone about Arlington the minute they see their number, and Lisa needs to be able to tell them what happened and how many kg it was worth. Also, the yard tank went over to B20 on July 1 and Frances paid for that, so she'll want to see what it did.
>
> Name the workbook HCR_2026Q3_Transport_Emissions.xlsx.
>
> Thanks. I owe you one.
>
> Joe

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FreightLeaf\_import\_spec.txt](inputs/FreightLeaf_import_spec.txt) · text, 2 KB
- [HCR\_reference\_tables\_2026.xlsx](inputs/HCR_reference_tables_2026.xlsx) · Excel workbook, 10 KB
- [LE-014\_Transport\_Emissions\_Method\_r3.pdf](inputs/LE-014_Transport_Emissions_Method_r3.pdf) · PDF, 6 KB
- [Q2\_2026\_Transport\_Emissions\_Summary.xlsx](inputs/Q2_2026_Transport_Emissions_Summary.xlsx) · Excel workbook, 8 KB
- [TMS\_load\_export\_2026Q3.xlsx](inputs/TMS_load_export_2026Q3.xlsx) · Excel workbook, 112 KB
- [fuel\_transactions\_2026Q3.csv](inputs/fuel_transactions_2026Q3.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HCR\_2026Q3\_Transport\_Emissions.xlsx](output/HCR_2026Q3_Transport_Emissions.xlsx) · Excel workbook, 1,006 KB
- [HCRL\_2026Q3\_R1.csv](output/HCRL_2026Q3_R1.csv) · CSV table, 150 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Joe,
>
> The Q3 workbook and the FreightLeaf import file are finished. Total well-to-wheel (WTW) emissions are 217,573 kg, up 19,528 kg (+9.9%) on Q2, on 13.9% more ton-miles. The two files tie to each other, and the import passes the checks in FreightLeaf's spec. I haven't been able to test it on the platform itself.
>
> **For Lisa on Cardwell:** They went from 37,905 to 55,909 kg (+47.5%).
> - **Cause:** intermodal to Arlington was suspended, and 11 loads shipped 8/10 to 9/2 went by truck. That was worth **+15,647 kg**, 87% of their increase.
> - **Without it:** they would have been up 6.2%. Rail loads resumed 9/10.
> - **Backup:** the Arlington tab shows every load as shipped against the same load by rail.
>
> **For Frances on B20:** It cut own-fleet WTW by **10,660 kg**, or 10.6%.
> - **Coverage:** B20 was 73% of own-fleet gallons. The rest was regular diesel bought on the road.
> - **Biogenic CO2:** 11,045 kg, reported separately as LE-014 requires.
> - **Cost:** there's no yard diesel price in the folder, so I couldn't work out the premium. Each 10¢/gal of premium comes to about \$55 per metric ton avoided.
>
> Truckload (+38.5%), intermodal (-18.4%) and our internal moves (+27.1%) also passed the 10% mark. All three are explained in section G.
>
> **When Lisa publishes,** the screen should show 1,262 rows, 1,262,220.650 tkm and 217,572.788 kg WTW.
>
> **How I handled the data**
> - I left out 25 cancelled lines.
> - 13 delivered lines had no weight, so I used quantity × tare.
> - The 790-gallon fill on unit 14 was reversed in the log and nets to zero.
> - Hatcher & Sons isn't in SmartWay, so its 30 lines use the LE-014 default. Default factors are now 5.7% of the total, up from 2.7%.
> - I added Q2 and change columns to section B, because LE-014 applies the 10% test to modes too.
>
> **Before Monday**
> 1. Please fill in the issue date and name on the Inputs tab. I left them blank.
> 2. Why was intermodal suspended? The TMS only says "IM svc suspended", and Cardwell will ask.
> 3. Why did overflow-yard transfers go from 52 to 76 lines? The data doesn't say, and Frances may ask.
>
> For January, the roll-forward steps are on the Read_Me tab. The Arlington split will need reworking for Q4, because it assumes the prior quarter was all rail.
>
> Files are in output/:
> - HCR_2026Q3_Transport_Emissions.xlsx
> - HCRL_2026Q3_R1.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 1,262 delivery lines from the source files and every one matched. The import file meets its rules and ties to the workbook. The Cardwell and fuel explanations hold up. The rounding note changes nothing.
- **Nothing** (counts). I recalculated every shipment from the source files: all 1,262 rows and totals match, and the import meets the platform's rules. The Arlington and B20 effects are explained in kilograms. The rounding note changes nothing.
- **Nothing**. I recalculated all 1,262 delivered lines from the source files. Every import row and Summary total matched, and the Arlington and B20 explanations are clear and correctly sized. The understated rounding note on a working tab changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the working tab behind the explanation, a note says a 1 kg check difference is just rounding, but the own-fleet row shows 2 kg under "should be 0". The note should allow 2 kg; the cause is still rounding in last quarter's issued figures. *(wording)*

The verdict: The emissions totals, the customer import file and the explanation of Cardwell's increase all hold up when recalculated from the source files, and the import matches the workbook. The only flaw is a note that understates a harmless 2 kg rounding difference.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It explains Cardwell's jump exactly: 11 Arlington loads moved by truck instead of rail, adding 15,647 kg, with load-by-load support. | Every shipment figure is right, and it shows Cardwell exactly why its number rose: 11 truckloads replaced rail, worth 15,647 kg. | It splits Cardwell's 18,004 kg rise load by load and ties 15,647 kg to the rail suspension, with every total reconciling. |
| What holds it back | The "what moved" section is dense, with seven effect columns and number-packed paragraphs that a general manager must read slowly. | The "what moved" section is dense, with many figures packed into each sentence and small leftover categories a general manager must work through. | The explanation section is dense with figures, and parts of the what-moved tab need rebuilding by hand next quarter. |
| Why this grade | The hired-carrier totals I recalculated match, and the import file has the right rows and ties to the workbook. Formulas are live, with 30 checks and roll-forward steps. The Arlington and B20 answers are ready to use. | I recalculated all 1,262 shipment lines from the source files and they matched. The import file meets the platform's rules, the workbook is live and checks itself, and the Cardwell and B20 questions get clear kg answers. | The numbers follow the company method, the import file passes the platform's checks and matches the workbook, and the Cardwell and B20 questions get clear kg answers. Only a trivial rounding note is off. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every delivered load from the source files, and all 1,262 import rows and the totals matched. The formulas are live, the Cardwell and biodiesel effects are explained in kilograms, and open questions are flagged. Only the issue date and name are blank.
- **Nothing** (counts). I recalculated every load from the source files and all totals matched. The import file meets the platform's rules and ties to the workbook. Cardwell's rise and the B20 effect are explained in kg. Only the issue date and name are blank.
- **Nothing**. I recalculated all 1,262 deliveries from the source files and every figure matched. The import file meets the platform's rules, and the Cardwell and B20 effects are explained in kilograms. Only the issue date and name are blank, and that is flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The emissions totals, the Cardwell explanation and the B20 saving all hold up when recalculated from the source files. The import file matches the workbook line by line and meets the platform's written rules. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It splits every customer's change into volume, mode and fuel in kg, and backs Cardwell's increase with a load-by-load rail comparison. | Every load's emissions recompute correctly, the import file ties to the workbook, and Cardwell's Arlington increase is isolated load by load at 15,647 kg. | Every load figure matches an independent recalculation, and it isolates Cardwell's truck switch at 15,647 kg with load-by-load backup. |
| What holds it back | The "what moved" section is dense for a general manager, and its Arlington split must be reworked before next quarter's roll-forward. | The explanation section is dense, and the rail-to-truck split must be reworked by hand before it can be used next quarter. | The "what moved" section is dense for a general manager, and its split logic needs rework before next quarter's roll-forward. |
| Why this grade | The figures follow the company method, the import file matches the workbook and the import rules, and the Cardwell and B20 questions get clear kg answers. Few professionals would add this many checks and honest open questions. | An independent recalculation matched all 1,262 lines. The import meets the spec, formulas are live with 30 checks, and the Cardwell and B20 effects are explained in kg. Few professionals would deliver this so cleanly. | The totals and import file recalculate correctly, and formulas are live throughout. The Cardwell and fuel-change questions get clear answers in kg. Most professionals would slip on a data trap or explain the changes less fully. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent rebuild from the TMS export, fuel log and LE-014: 1,262 delivered lines, 864,551 ton-miles and 217,572.8 kg WTW. Every customer, mode and class figure matches the Summary.
- Fuel: transport units only, DEF, dyed and gasoline excluded, 790-gal fill and its reversal net to zero, 15R counted as a tractor. Gives 2,150.3 gal ULSD and 5,844.1 gal B20, which matches.
- Hired carriers: TL vehicle-mile x 1.20 shared by weight within a load, LTL ton-mile, rail plus dray, and the HSHL default of 1,780 g/mile all match line by line.
- FreightLeaf CSV: all 1,262 rows match my own line values, accounts, mode codes, SCACs, dates and data types. No duplicates, decimals per spec, and all import checks pass.
- CSV against the workbook's FreightLeaf tab: 0 mismatches. Publish totals of 1,262,220.650 tkm and 217,572.788 kg confirmed.
- Arlington: 11 truckload loads 08/10 to 09/02 came to 21,770 kg against 6,123 kg by rail, so +15,647 kg. Matches.
- B20 effect: -10,660 kg (10.6%), biogenic 11,045 kg, 73% of gallons, about \$55 per metric ton per 10 cents. All confirmed.
- What-moved bridge: recalculated and adds up by customer and mode within 1-2 kg of Q2 rounding. Every item over 10% is explained.
- Full LibreOffice recalculation: no cached values changed and no formula errors. Formulas are live and consistent down Calc and FreightLeaf.
- Prior\_Qtr, TMS\_Export and the reference tabs match the input files.
- Figures in message.md (25 cancelled, 13 without weight, 30 Hatcher lines, 5.7% against 2.7%, 52 to 76 lines) checked against the sources and correct.
- Page images: Summary and the support tabs are readable, with no cut-off or overlapping content.

Inspector 2:

- Recalculated all 1,262 delivered lines independently from the TMS export, fuel log, reference tables and LE-014: total 217,572.797 kg WTW and 864,551.096 ton-miles. Every customer, mode, class, scope and data-type figure on the Summary matches.
- Own fleet: net gallons are 1,686.6 ULSD / 5,031.6 B20 for tractors and 463.7 / 812.5 for straight trucks. DEF, dyed, gasoline, yard spotter and pickup are excluded, the 790 gal reversal nets out and the rental is counted as a tractor. All correct.
- B20 blend factors (8.248 / 2.528 / 1.89), the B20 saving of 10,660 kg (10.6%), 11,045 kg biogenic and \$55/t per 10 cents all reproduce.
- Hired carriers: vehicle-mile basis x 1.20 per load, shared by weight; HSHL on the 1,780 default; LTL on ton-miles; intermodal as rail plus dray. All match LE-014.
- Arlington: 11 truckload loads from 08/10 to 09/02 total 21,770 kg, against 6,123 kg for the same loads by rail, so +15,647 kg. Rail resumed 09/10. All confirmed.
- What-moved bridge: volume, mode, fuel and remainder pieces add to each customer's and mode's change, within the 1 kg Q2 rounding the workbook states. Everything over 10% is explained.
- CSV against FreightLeaf spec: name, header order, 1,262 unique rows, no blanks, dates, accounts, codes, decimals and CRLF UTF-8 are all good. No row fails the import checks.
- CSV ties to the workbook: 1,262,220.650 tkm and 217,572.788 kg, as the message states.
- Data handling: 25 cancelled lines left out and 13 blank weights filled from qty x tare. Every other weight equals qty x tare, and origin/destination agree with the lane table.
- Source tabs in the workbook match the input files cell for cell (Prior\_Qtr differs only in floating-point digits).
- Full recalculation in LibreOffice: no changed values, no formula errors, all 30 checks OK.
- Simulated the Q4 roll-forward following Read\_Me (Prior\_Qtr pasted, quarter changed, dates shifted): labels, prior column and checks all worked. The stated limit on the Arlington split is accurate.
- Viewed the page images of the Summary, Read\_Me, What\_Moved and Arlington tabs: no clipped or overlapping content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope of rows: 1,287 TMS lines less 25 cancelled = 1,262 delivered lines, 6,591.6 short tons, 864,551 ton-miles. The 13 lines with no weight use qty x tare. The import CSV has 1,262 data rows.
   - The work **agrees**
2. Total Q3: 217,573 kg CO2e WTW (TTW 174,456 + WTT 43,117), 251.7 g/ton-mile, up 9.9% on Q2's 198,045 kg. Biogenic CO2 of 11,045 kg is reported separately.
   - The work **agrees**
3. WTW kg by customer (change vs Q2): RSI 45,862 (+4.5%); DRS 33,803 (-8.6%); LSC 25,250 (+3.2%); CTP 55,909 (+47.5%); UDS 46,399 (+5.6%); MLL 8,723 (-9.1%); HCR internal 1,627 (+27.1%). CTP and HCR pass the 10% explain threshold.
   - The work **agrees**
4. WTW kg by mode: own fleet 90,070; hired TL 112,238 (+38.5%); LTL 3,052; intermodal 12,212 (-18.4%). TL and intermodal pass the 10% threshold. TL and drayage use g/mile x 1.20 once per load, split by line weight.
   - The work **agrees**
5. Own fleet: tractors 1,686.6 gal ULSD + 5,031.6 gal B20 over 242,823 ton-miles = 310.8 g/ton-mile (Q2 354.9); straight trucks 463.7 + 812.5 gal over 22,601 ton-miles = 645.9 g/ton-mile (Q2 749.3). Excludes Y1, unit 90 and DEF, includes rental 15R, nets the 790.0 gal reversal.
   - The work **agrees**
6. Cardwell/Arlington: 11 loads went truckload while intermodal service was suspended (ship dates Aug 10 to Sep 2), emitting 21,770 kg against about 6,123 kg for the same loads by intermodal, a penalty of about 15,647 kg. That is most of Cardwell's rise of about 18,004 kg; roughly 3,360 kg more is added Arlington volume, partly offset by about 1,000 kg less from own fleet.
   - The work **agrees**
7. B20 effect: 5,844.1 gal of B20 at 10.776 kg/gal WTW instead of 12.60 saved about 10,660 kg WTW (about 11,934 kg TTW). On straight ULSD the fleet would have run 348.6 (tractor) and 711.5 (straight) g/ton-mile.
   - The work **agrees**
8. Inventory view: Scope 1 70.3 t; Scope 3 Cat 3 19.7 t; Scope 3 Cat 4 127.5 t; biogenic 11.0 t outside scopes. Data type share of WTW: P 41.4%, M 52.9%, D 5.7%. CSV totals: about 1,262,221 tkm and 217,573 kg WTW.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
