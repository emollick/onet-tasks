# Choose heating fuel for four truck shops

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Energy Engineers, Except Wind and Solar](../README.md) › everyday assignment for O\*NET task 20864

> **O\*NET task:** Recommend best fuel for specific sites or circumstances.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare gas, propane, heating oil, electricity and used oil at four Montana truck shops, then recommend a heating fuel for each in a memo backed by a workbook. |
|:---|:---|
| Employer (invented) | Garnet Range Freight Lines, Inc., Missoula, MT |
| To hand over | Word fuel selection memo and Excel life-cycle cost workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **15 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Heating fuel for the four 2026 shops: handover**
>
> I'm on the Spokane terminal job from Monday, so this one is yours. Everything I collected is in the folder.
>
> Peggy Hayes needs to tell Tenmile which fuel to design around at each shop: Missoula, Drummond, Superior and Seeley Lake. She releases them on May 1, and some of the utility offers run out in mid-May. The quotes are all in. Nobody has run the numbers yet.
>
> What I need you to hand over:
>
> 1. **Fuel selection memo to Peggy (.docx), two to three pages.** One recommended heating fuel per shop and the equipment that goes with it. For each shop, give the costs of the options you compared, why the winner wins, and what would change the answer. Finish with what she has to sign or order, and by when.
> 2. **The workbook behind it (.xlsx).** All four shops, every option Tenmile priced, live formulas, inputs kept in one place so we can drop in new prices next April.
>
> A few things to know:
>
> - Use Guadalupe's life-cycle basis (FIN-214) as written. She'll check it.
> - Carol is fine with used-oil heaters at three of the shops. Treat used oil as an add-on to each main fuel there, and say yes or no for each shop.
> - Peggy's first question will be propane, because of what we paid in 2022-23. Give her the year 1 price at which each propane-related pick flips. Same for the gas main contribution at Drummond.
> - She isn't an engineer. Keep the Btu math in the workbook.
> - Space heating only. Wash bays and hot water are a separate job.
>
> Date the memo April 20, 2026, from Facilities Engineering.
>
> Emeka Freeman  
> Energy Engineer, Garnet Range Freight Lines  
> efreeman@garnetrangefreight.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-017\_Equipment\_Options\_Rev1.xlsx](inputs/26-017_Equipment_Options_Rev1.xlsx) · Excel workbook, 8 KB
- [26-017\_Heating\_Load\_Summary.pdf](inputs/26-017_Heating_Load_Summary.pdf) · PDF, 6 KB
- [BVEC\_Electric\_Heat\_Reply.pdf](inputs/BVEC_Electric_Heat_Reply.pdf) · PDF, 3 KB
- [CFGE\_Service\_Letter\_SR-26-0318.pdf](inputs/CFGE_Service_Letter_SR-26-0318.pdf) · PDF, 5 KB
- [EHS\_Used\_Oil\_Memo.docx](inputs/EHS_Used_Oil_Memo.docx) · Word document, 37 KB
- [FIN-214\_Life-Cycle\_Cost\_Basis\_2026.docx](inputs/FIN-214_Life-Cycle_Cost_Basis_2026.docx) · Word document, 37 KB
- [RE\_Heating\_oil\_and\_used\_oil\_numbers.eml](inputs/RE_Heating_oil_and_used_oil_numbers.eml) · email, 2 KB
- [Sapphire\_Propane\_Quote\_26-1142.pdf](inputs/Sapphire_Propane_Quote_26-1142.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Heating\_Fuel\_Selection\_Memo.docx](output/Heating_Fuel_Selection_Memo.docx) · Word document, 42 KB
- [Shop\_Heating\_Fuel\_Life-Cycle\_Workbook.xlsx](output/Shop_Heating_Fuel_Life-Cycle_Workbook.xlsx) · Excel workbook, 80 KB

Heating\_Fuel\_Selection\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Heating_Fuel_Selection_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Heating_Fuel_Selection_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Emeka, the memo to Peggy (three pages) and the workbook are done. The two 20-year cost calculations in the workbook agree. I also typed changed prices into Inputs, and the picks flip where the memo says they do.
>
> | Shop | Pick | Used oil | First cost | Year 1 cost | 20-year cost |
> |---|---|---|---|---|---|
> | Missoula | Natural gas unit heaters | No | \$168,000 | \$30,971 | \$579,021 |
> | Drummond | Propane unit heaters | **Yes** | \$103,000 | \$23,994 | \$433,290 |
> | Superior | Electric heat pumps | No | \$98,200 | \$7,935 | \$223,665 |
> | Seeley Lake | Propane unit heaters | No | \$28,050 | \$8,843 | \$145,633 |
>
> **Flip points**
>
> | Item | Quoted | Pick flips |
> |---|---|---|
> | Drummond propane | \$2.04/gal | above \$2.55, to gas |
> | Seeley Lake propane | \$2.24/gal | above \$2.68, to electric resistance |
> | Superior propane | \$2.19/gal | below \$2.07, to propane |
> | Drummond gas main | \$234,600 | below about \$171,800, to gas |
>
> **Before this goes to Peggy**
> - **Superior is close.** It switches to propane if the installed heat pump price rises about 9%, which is inside Tenmile's ±15%. It also switches if the added heating goes over the co-op's 60 kW limit; the estimated peak is 57 kW. The memo asks Tenmile to confirm both by May 15, a date I chose so the propane quote (good to May 22) is still open.
> - **2022-23 propane prices don't change any pick, but only because of FIN-214's 5% rule.** At Drummond's \$2.46, gas would be slightly cheaper over 20 years, and propane stays because it costs less up front. The memo gives both prices. Guadalupe may want to look at this part.
> - **The 2022-23 prices are not from our invoices.** Drummond's is Sapphire's October average. Superior (\$2.61) and Seeley Lake (\$2.66) are my estimates, and Seeley Lake is only 2 cents under its flip price.
> - **Seeley Lake's first propane fill could be as late as November 15.** The memo says to keep the portable heaters until then and ask for an earlier fill.
>
> **My assumptions**
> - The Missoula gas customer charge counts against gas.
> - Clark Fork bills heating demand on top of the existing peak, as Blackfoot Valley does.
> - No rebates are counted.
>
> The rest are on the workbook's Notes sheet, with steps for next April's price update.
>
> Files are in output/:
> - Heating_Fuel_Selection_Memo.docx
> - Shop_Heating_Fuel_Life-Cycle_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The four picks, costs and deadlines match the quotes and Finance's rule. The missing lower propane price at Drummond and the linked past prices are small gaps that change nothing Peggy signs or releases now.
- **Nothing** (the middle answer). The four picks, costs and deadlines match the quotes and Finance's rule. The omitted lower propane price is in the workbook, and the estimated past prices affect only a later comparison. Neither changes what Peggy signs.
- **15 minutes**. The four fuel choices, costs and deadlines are right and follow Finance's rules. But the memo leaves out one propane tipping price that was specifically requested, and a past price in the workbook would shift when updated next April.
  - Add to the memo's Drummond section and propane price table that below about \$1.80 a gallon, the company rule drops the used-oil heater and picks propane alone. (10 minutes)
  - In the workbook, replace the formulas for Superior's and Seeley Lake's 2022-23 propane prices with fixed numbers, so next April's prices cannot alter them. (5 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. On the Inputs sheet, replace the two formulas with typed prices, \$2.61 for Superior and \$2.66 for Seeley Lake, mark them as inputs, reword the source note, and test with changed quotes.
- **10 minutes** (counts). Type in \$2.61 for Superior and \$2.66 for Seeley Lake as fixed 2022-23 prices, reword the two notes explaining them, and test that new quotes leave them unchanged.
- **10 minutes**. On the Inputs sheet, replace the two formulas with fixed prices of \$2.61 for Superior and \$2.66 for Seeley Lake, then update the source note and test with changed quotes.

**Confirmed mistakes**

Mistakes that matter:

1. The workbook ties the 2022-23 propane prices for Superior and Seeley Lake to the current quotes. Entering next April's prices can rewrite that past price and wrongly switch Seeley Lake's pick to electric heat. Those past prices should be fixed numbers. *(does not work)*

Slips that would do no harm:

1. The memo says Drummond's choice changes only if propane rises above \$2.55 a gallon. It omits the nearer change the workbook calculates: below about \$1.80, the company's rule drops the \$24,800 used-oil heater and picks propane alone. *(missing)*

The verdict: The four fuel choices, costs, payback periods and deadlines are right, and the memo is clear for a non-engineer. Before reusing the workbook next April, fix the 2022-23 propane prices, which shift with new quotes. The memo also omits one Drummond propane switching price.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | All 14 options and their used-oil versions are costed correctly under the finance rule, then turned into clear picks, flip prices and dated actions. | It applies Finance's 5% rule correctly at every shop and turns the results into clear picks, flip prices and dated actions. | It applies Finance's cost rule correctly at all four shops and turns the results into clear picks, flip prices and dated actions. |
| What holds it back | Past propane prices for two shops move with current quotes, so next April's update could wrongly change the Seeley Lake stress result. | The workbook's 2022-23 propane prices for two shops move with current quotes, so next April's update could mislead on Seeley Lake. | The workbook ties estimated 2022-23 propane prices at two shops to current quotes, so next April's update could corrupt that comparison. |
| Why this grade | I recalculated every option's cost and all matched. The memo gives a non-engineer clear choices, warns that Superior is close, and lists what to sign. The workbook flaw affects next year's update, not today's decision. | All four picks follow the company's costing rules, the close call at Superior is flagged with tests to settle it, and deadlines are clear. The workbook fault affects next year's update, not this decision. | The picks, costs and deadlines are right, and the memo warns that Superior is close. The two confirmed faults do not change any decision due now, though one workbook formula needs fixing before next April. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The picks, costs, deadlines and high-price propane answers are sound and follow the company's cost rule. The missing low-price point is in the workbook and changes no decision now; the linked past prices affect only a side test.
- **Nothing** (the middle answer). The picks, costs and deadlines match the quotes and the finance rule. The missing low propane price sits well below the fixed quote and is in the workbook. The linked past prices are labelled estimates and change no decision now.
- **Nothing**. The costs I recalculated match, the picks follow the company's rule, and deadlines are right. The missing low propane price and the linked past-price estimates change nothing Peggy must decide or sign now.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Add the low Drummond price, about \$1.80 a gallon, below which propane stays but the used-oil heater drops out, to the memo's Drummond section, its propane table and the message.
- **15 minutes** (counts). Copy the workbook's \$1.80 lower propane price, below which Drummond stays on propane without the used-oil heater, into the memo's Drummond section, its flip-price table and the message.
- **20 minutes**. Add the roughly \$1.80 a gallon lower flip price, already in the workbook, to the memo's Drummond section and propane table, the workbook summary and the message, saying the used-oil heater drops out.

### Confirmed mistakes

Mistakes that matter:

1. For Drummond, the memo gives only the high propane price that changes the choice (\$2.55 a gallon). Below about \$1.80, the company's cost rule drops the \$24,800 used-oil heater. The workbook shows this, but the memo and message leave it out, though every flip price was requested. *(missing)*

Slips that would do no harm:

1. The workbook's estimated 2022-23 propane prices for Superior and Seeley Lake are tied to the current quotes, so typing in new prices next April changes past prices and can change the stress-test result without warning. They should be fixed numbers. *(does not work)*

The verdict: The fuel choices, costs, payback times and signing deadlines are right for all four shops, and the memo is clear. Its main gap is not saying that Drummond's used-oil heater stops being the choice if propane falls below about \$1.80 a gallon.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It applies Finance's cost rule correctly at every shop, flags Superior as close, and turns the result into dated signing instructions. | Applies Finance's life-cycle rules exactly at all four shops, and turns the results into clear picks, flip prices and dated actions. | It applies the company's cost rule correctly at all four shops and turns the results into clear picks, flip prices and dated actions. |
| What holds it back | The memo omits that propane below about \$1.80 a gallon at Drummond would drop the recommended \$24,800 used-oil heater. | The memo omits that propane below about \$1.80 at Drummond would drop the recommended \$24,800 used-oil heater. | The memo never says that Drummond propane below about \$1.80 a gallon would drop the recommended used-oil heater, though every flip price was requested. |
| Why this grade | All four picks follow the company's rule, and the workbook is live, checked and stress-tested. The memo is plain and ready to act on. One low-price flip point is missing from it, but that changes no decision today. | I recalculated the costs for every option and they matched. The memo gives a manager clear choices, flags the close call at Superior and lists deadlines. One low-side propane price is missing, but no current pick changes. | All four picks are sound, the costs trace to the quotes, and the manager gets plain reasons and deadlines. One low-side propane flip price is missing, but it affects only an add-on heater, not the fuel choice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the FIN-214 model independently in Python from inputs/: first cost, year 1 cost and 20-year cost match the memo and workbook to the dollar for all 14 main options and the 10 used-oil combinations
- Applied the FIN-214 lowest-cost and 5% rules: same four picks, with used oil yes at Drummond only
- Re-ran the flip points: Drummond propane \$2.55, Seeley Lake \$2.68, Superior \$2.07, gas main about \$171,800, Drummond used oil about 2,090 gal and heat pump price +9% all confirmed
- Varied every equipment price by plus or minus 15% in all combinations: only the Superior pick changes, as the memo says
- Compared the workbook inputs with the load summary, equipment options, utility letters, propane quote, purchasing email, EHS memo and FIN-214: no transcription errors found
- Changed inputs in the workbook and recalculated 12 cases: picks update live, no formula errors, and stale flip formulas are flagged REVIEW
- Checked paybacks, totals (\$397,250, \$378,400, \$7,050, \$1,680), one-winter added costs, signing dates and kW limits: all agree with the sources
- Checked the three memo page images: legible, three pages, correct date and sender
- Entered a new Seeley Lake propane price to imitate next April's update: the stored 2022-23 price moved with it

Inspector 2:

- Built my own FIN-214 model from inputs/ before opening the work: first cost, year 1 cost and 20-year cost for all 14 main options and all 10 used-oil combinations match the memo and workbook to the dollar.
- FIN-214 picks (lowest 20-year cost, then the 5% rule): Missoula gas, Drummond propane plus used oil, Superior heat pumps, Seeley Lake propane. All confirmed.
- Flip points in the memo (\$2.55, \$2.68, \$2.07, \$171,800, \$93,900, \$21,800, and 2,090 and 1,480 gal) all reproduced independently.
- Put 14 changed-input cases through the workbook in LibreOffice: the picks change where stated, there are no formula errors, and the Checks sheet flags changed shapes.
- Checked the claim that the plus or minus 15% equipment range changes the pick only at Superior. It holds, including with opposing swings at Drummond and Seeley Lake.
- Traced inputs to the utility letters, propane quote, purchasing email, EHS memo and Tenmile files: rates, loads, peaks, COPs, service lives and charges all match.
- Checked deadlines and amounts in the action table (May 15, May 22, June 1; \$7,050, \$1,680, \$11,800, \$378,400): all correct.
- Checked propane volumes against the 2,500 to 15,000 gal terms, and the Superior peak (56.9 kW) against the 60 kW limit: both within limits.
- Looked at the memo pages and the workbook page images: memo is three pages, readable, with nothing cut off or overlapping.
- Compared the flip prices on the workbook's Flip points sheet with those given in the memo and message: one Drummond propane flip is missing from both.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Missoula: natural gas, no used-oil heater. First cost \$168,000; year 1 energy about \$27,400 (2,758 MMBtu / 0.92 x \$8.88/Dkt + \$750 customer charge); 20-year cost about \$579,000. Gas plus used oil is about \$599,300 (3.5% higher, and higher first cost); heat pumps about \$1.33 million.
   - The work **agrees**
2. Drummond: propane plus a used-oil heater. First cost \$103,000 (\$72,800 + \$5,400 + \$24,800); 20-year cost about \$433,300, against \$463,100 propane alone (6.9% higher, outside the 5% rule), \$475,400 natural gas with the \$234,600 main contribution (9.7% higher), \$518,400 heat pumps, \$581,900 No. 2 oil.
   - The work **agrees**
3. Superior: electricity, using cold-climate heat pumps with backup, no used-oil heater. First cost \$98,200 (\$86,400 + \$11,800); year 1 energy about \$6,200 including demand; 20-year cost about \$223,700 with a year 15 replacement and year 20 credit. Propane is \$244,900 (9.5% higher), resistance heat \$246,400, No. 2 oil \$307,300; heat pumps plus used oil \$258,900.
   - The work **agrees**
4. Seeley Lake: propane. First cost \$28,050; year 1 energy and lease about \$8,240; 20-year cost about \$145,600, against \$158,100 resistance (8.6% higher), \$165,700 heat pumps and \$183,100 No. 2 oil. The \$41,300 three-phase line sinks both electric options. Used oil is not available there (110 gal per year).
   - The work **agrees**
5. Propane flip prices, year 1, tank lease held fixed: Drummond goes to the gas main at about \$2.37/gal (quote \$2.04; 2022-23 average was \$2.46); Superior goes to propane below about \$1.93/gal (quote \$2.19); Seeley Lake goes to electric resistance above about \$2.51/gal (quote \$2.24). These are equal-cost points, before the 5% rule.
   - The work **agrees**
6. Drummond gas main contribution would have to fall from \$234,600 to about \$192,400 to match propane plus used oil on 20-year cost.
   - The work **agrees**
7. Simple payback against the cheapest option to install: Drummond used-oil add-on about 5.0 years (\$24,800 / \$4,943 per year); Superior heat pumps about 7.5 years (\$52,750 / \$7,065 per year).
   - The work **agrees**
8. Dates: Sapphire Propane quote accepted by May 22, 2026 (Drummond and Seeley Lake); Blackfoot Valley order for Superior by June 1; let the Clark Fork main extension offer lapse on May 15; Tenmile release May 1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
