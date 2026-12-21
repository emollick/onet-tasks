# Rework a flow meter configuration to Rev B

[All jobs](../../../README.md) › [Sales](../../README.md) › [Sales Engineers](../README.md) › everyday assignment for O\*NET task 9678

> **O\*NET task:** Plan and modify product configurations to meet customer needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rework a 15-meter flow meter quote for a tomato cannery after its process conditions changed, giving model numbers, sizes, prices, delivery dates and a change list. |
|:---|:---|
| Employer (invented) | Tule Fork Instrument Co., Sacramento, CA |
| To hand over | Excel workbook: Rev B configuration schedule with sizing, price build, changes and notes |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **1 minute**, so 99.8% of a person's time is saved (three judges: 1 minute, 1 minute, 1 minute) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Tule Fork Instrument Co. | #yolo-crest | Monday, November 16, 2026**
>
> **Susan Wilson** 8:06 AM  
> Yolo Crest came back on Q-26-0417. Malia's email from Friday and her Rev 2 instrument list are in the folder. Boiler, RO, CIP and the wastewater meter all moved. I need you to take this one.
>
> **Tuan Fox** 8:09 AM  
> Rev A was mine. Workbook's in there. It's good against Rev 1 of her list, so use it as the baseline. I'm in Fresno on start-up all week.
>
> **Susan Wilson** 8:11 AM  
> Rework it to Rev B. Go meter by meter against Rev 2: right meter, size, materials, flange class, mounting, options, full Corvane model number, price, lead time. Config guide and price book are in the folder. Same price book and same 0.90 multiplier as Rev A.
>
> **Susan Wilson** 8:13 AM  
> One Excel file, Q-26-0417 Rev B, same tabs and layout as Tuan's, dated Wednesday the 18th. Add a Changes tab for what she asks for in item 3. William Little is going to read that one and he's not an instrument guy, so keep the reasons short and plain.
>
> **Susan Wilson** 8:14 AM  
> Ship dates too. She's giving us a PO on Dec 4 and wants everything in Woodland by Feb 26. Show which ones make it and which need expediting.
>
> **Tuan Fox** 8:16 AM  
> Corvane shuts down Christmas week. It's in the price book, lead times tab.
>
> **Susan Wilson** 8:17 AM  
> It goes straight to Malia Wednesday morning, so make it ready to send. Her fabricator is cutting pipe off the face-to-face column.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_Configuration\_Guide\_CG-510F.pdf](inputs/Corvane_Configuration_Guide_CG-510F.pdf) · PDF, 138 KB
- [Corvane\_Price\_Book\_PB-26B.xlsx](inputs/Corvane_Price_Book_PB-26B.xlsx) · Excel workbook, 15 KB
- [Malia\_Kim\_2026-11-13\_instrument\_list\_Rev2.eml](inputs/Malia_Kim_2026-11-13_instrument_list_Rev2.eml) · email, 2 KB
- [Q-26-0417\_RevA\_Configuration.xlsx](inputs/Q-26-0417_RevA_Configuration.xlsx) · Excel workbook, 18 KB
- [YCP-I-001\_Instrument\_List\_Rev2.xlsx](inputs/YCP-I-001_Instrument_List_Rev2.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Q-26-0417\_RevB\_Configuration.xlsx](output/Q-26-0417_RevB_Configuration.xlsx) · Excel workbook, 27 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Susan, Q-26-0417 Rev B is ready except for one blank: add a name after "Prepared by" in cell A5 of the Configuration tab. I checked all 16 meters against Rev 2, the config guide and the price book.
>
> | | Net |
> |---|---|
> | Rev A | \$70,627.50 |
> | Rev B meters | \$80,595.00 (up \$9,967.50) |
> | Expedite on FIT-401 and FIT-410 | \$754.50 |
> | **Rev B with expedite** | **\$81,349.50** |
>
> **Ship dates:** With a December 4 PO, 14 of the 16 meters make February 26 on standard lead time. FIT-401 and FIT-410 would arrive March 5. Expediting costs \$235.80 and \$518.70 and brings both in on February 12, each shown as its own line. All dates include the shutdown week and one week of transit.
>
> **What moved most**
> - **FIT-401 and FIT-405:** these change from mag to vortex because RO water is too low in conductivity for a mag. FIT-405 also drops to 1-1/2".
> - **FIT-410:** this goes from 8" to 6", with Class 300 flanges for the new boiler pressure.
> - **FIT-310:** this drops to 1/2" for the lower caustic flow.
> - **Reducers:** FIT-310, 405, 406 and 410 need them.
> - **Face-to-face:** lengths changed on FIT-110, 401, 405 and 410. Anything the fabricator cut from Rev A for those four is wrong.
>
> **What Malia may ask about**
> - **FIT-220 is remote, though her list says integral.** Corvane requires it because of the 285 °F steaming.
> - **Five vortex meters stay 4-20 mA:** FIT-401, 405, 410, 411 and 420. They need five of her spare analog inputs.
> - **The PO can slip one week at most.** FIT-312, 405, 411 and 420 arrive February 19, and Corvane doesn't offer expedite on FIT-312.
>
> **What I changed from Tuan's format**
> - **Price validity:** Rev A said 60 days, which would now run past the end of the price book. Rev B says firm for orders dated by December 31, 2026.
> - **Layout:** I added three delivery columns to the right of Remarks and renumbered the items now that FIT-212 is out. The Changes tab goes by tag number.
> - **Calibration:** Notes say each meter will be ranged zero to its maximum flow unless she tells us otherwise.
>
> The file is `output/Q-26-0417_RevB_Configuration.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 minute | 0 | 2 |
| Without it | 1 minute | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Meter choices, model numbers, lengths, prices and delivery dates agree with the customer's list and the manufacturer's books. The blank preparer name is cosmetic and changes nothing the customer, fabricator or approver would do.
- **1 minute** (counts). Meter choices, sizes, lengths, prices and delivery dates agree with the customer's new list and the manufacturer's guide and price book. Only the blank preparer's name needs filling in before it goes to the customer.
  - Type the preparer's name after "Prepared by:" at the top of the first page, which is blank on a quote going straight to the customer. (1 minute)
- **1 minute**. The meter choices, lengths, prices and delivery dates agree with the customer's list, the maker's guide and the price book. Only the preparer's name is missing, and it shows on a customer quote.
  - Type the preparer's name after "Prepared by:" at the top of the first page, which is blank on a quote going straight to the customer. (1 minute)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The first page's header ends with "Prepared by:" and no name. The quote was to go straight to the customer, so it should name the preparer, as the previous version did. *(missing)*

The verdict: All sixteen meters are correctly chosen, sized, priced and scheduled, the two needing rush delivery are clearly shown, and the changes are explained in plain language. The only flaw is a blank \"Prepared by\" line to fill in before sending.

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
| What it does best | Every meter's model, size, length, price and ship date holds up against the guide and price book, including the easily missed traps. | All sixteen meters have the right type, size, materials, flange class, model number, length, price and dates, despite many traps in the source documents. | All sixteen meters are correctly selected, sized, coded, priced and dated against the new list, including the easily missed traps. |
| What holds it back | The "Prepared by:" line is blank on a quote meant to go straight to the customer. | The "Prepared by:" line on a customer-ready quote is blank, and the printed pages are small and dense. | The "Prepared by:" line is blank on a quote going straight to the customer, so someone must fill it in first. |
| Why this grade | All sixteen meters are correctly chosen, priced and dated, with the two late ones and their rush costs shown separately. The plain-language changes page suits a non-specialist. Only a missing preparer name needs filling in. | Every meter choice, price, length and delivery date checked out against the manufacturer's guide. Rush charges are on separate lines and changes are explained plainly. Most professionals would slip on at least one meter; here only a name is missing. | Model numbers, pipe lengths, prices and delivery dates agree with the manufacturer's guide and price book. The two late meters have separate rush charges, and the changes page is plain enough for a non-specialist. Only the preparer's name is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 minute**. Every meter choice, length, price and delivery date agrees with the customer's list and the manufacturer's books. The customer can order and cut pipe from it once the blank name is filled in.
  - Type the name of the person issuing the quote after "Prepared by:" at the top of the first sheet, which is blank, before it goes to the customer. (1 minute)
- **1 minute** (counts). Meter choices, model numbers, lengths, prices and delivery dates agree with the customer's list and the manufacturer's books, and the changes are explained plainly. Only the preparer's name is missing from the customer-facing quote.
  - Type the name of the person responsible after "Prepared by" at the top of the quote, which is blank, before it goes to the customer. (1 minute)
- **1 minute**. Meter choices, sizes, lengths, prices and delivery dates agree with the customer's list, the manufacturer's guide and the price book. Only the preparer's name is missing. The pipe warning gap is in the covering message; the schedule itself is right.
  - Type the preparer's name after "Prepared by:" at the top of the quote's first tab, which is blank, before it goes to the customer. (1 minute)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message warns that pipe cut from the old quote is wrong for four meters, but leaves out FIT-310. That meter shrank to 1/2 inch and now needs reducers, so its old pipe piece will not fit either. The schedule does show the reducers. *(missing)*
2. The quote header reads "Prepared by:" with no name after it, though the file was meant to be ready to send to the customer. The message says so up front and points to the cell to fill in. *(missing)*

The verdict: All 16 meters are correctly selected, priced and scheduled, and the changes are explained plainly for a non-specialist. Two small gaps remain: a blank \"Prepared by\" name, and a warning about already-cut pipe that omits one meter.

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
| What it does best | All 16 meters are correctly re-specified, priced and dated, including the hard ones such as the low-conductivity vortex swaps and forced remote mount. | All 16 meters are correctly selected, sized, coded, priced and dated against the customer's new list, with the reasoning shown. | All 16 meters are correctly selected, sized, coded, priced and scheduled, including the less obvious material, flange, remote-mount and reducer requirements. |
| What holds it back | "Prepared by" is left blank on a quote meant to go out, and the message omits FIT-310 from its pipe-spool warning. | The "Prepared by" line is blank, so the quote needs a name added before it can go to the customer. | The "Prepared by" line is blank, so the quote needs one small fix before it can go to the customer. |
| Why this grade | Model numbers, lengths, prices and delivery dates agree with the manufacturer's guide and price book. The Changes tab is plain enough for a non-specialist. Only a missing name needs filling in, and most professionals would slip on at least one meter. | Most people would miss at least one of the many traps in meter type, size, flange or delivery. This quote catches them all, explains changes plainly for the approver, and needs only a name filled in. | Every meter choice, length, price and date agrees with the manufacturer's guide and price book. The changes are explained plainly for a non-specialist. Most experienced people would slip on at least one of the many details. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Selected meter type, size, liner, electrodes, rings, flange class, mounting, cable and options for all 16 meters from Rev 2 and CG-510: all 16 model numbers match mine, including option order
- Recalculated mag velocities, vortex minimum velocity, Reynolds number, pressure drop and cavitation: all match; the downsizing of FIT-310, 405, 406 and 410 is correct
- Interpolated flange ratings: FIT-401 and FIT-410 need Class 300 and the rest are fine at Class 150, as stated
- Checked face-to-face lengths against CG-510 section 6, with 0.24 in added for rings: all 16 correct
- Rebuilt list prices from PB-26B: list \$89,550.00, net \$80,595.00; expedite \$235.80 + \$518.70; total \$81,349.50. All match
- Checked lead times (base plus largest adder), shutdown week, transit and dates: all correct; only FIT-401 and FIT-410 miss Feb 26, and expedite brings both in on Feb 12
- Checked the Changes tab: Rev A prices match Rev A, the differences and the counts (1 removed, 2 new, 12 changed, 2 same) are right, and the reasons agree with Malia's email and list
- Traced workbook formulas and saved values: no errors or broken references
- Viewed the page images for Configuration, Changes, Sizing and Notes: readable, nothing cut off
- Checked the message's claims against the files: correct except for the incomplete spool warning on FIT-310

Inspector 2:

- Sizing: recalculated velocity, Reynolds number, pressure drop and cavitation for all 16 meters from Rev 2 flows and CG-510. All sizes, including the step-downs on FIT-310, 405, 406 and 410, are correct.
- Meter type: checked conductivity against the 20 µS/cm limit for RO water, feedwater and condensate. Vortex is right for FIT-401, 405 and 420, and a mag is right for FIT-406.
- Materials: checked liner, electrode and grounding-ring codes against CG-510 section 4 and the pipe materials. All are correct, including tantalum for sulfuric acid and C-276 for hypochlorite and caustic.
- Flange class: interpolated ratings at maximum temperature. FIT-401 (225 psig) and FIT-410 (194 psig) need Class 300; the other flanged meters are within Class 150.
- Mounting and cable: checked temperature and ambient limits, list requirements and route lengths. FIT-220 must be remote, and every cable covers its route within the limits.
- Straight run: FIT-411 has 14 diameters, so K1 is required. All other meters meet the minimum.
- Model numbers: decoded every position and the option order. All are valid and match their descriptions.
- Face-to-face: checked all 16 against the section 6 table, plus 0.24 in. where rings are ordered. All are correct, and the Rev A comparison lengths match Rev A.
- Pricing: rebuilt every list price from PB-26B. The totals are \$89,550 list and \$80,595.00 net. Expedite is \$235.80 plus \$518.70, for \$81,349.50.
- Lead times and dates: applied the base plus largest adder, the shutdown week and the transit week. Only FIT-401 and FIT-410 miss Feb 26 (Mar 5), and expedite brings both to Feb 12.
- Changes tab: Rev A prices, differences, counts (1 removed, 2 new, 12 changed, 2 same) and reasons agree with Rev A, Rev 2 and the email.
- Message and Notes: the figures, the one-week PO slip margin, the five analog inputs and the price validity date are all supported. The blank 'Prepared by' is openly flagged in the message.
- Layout: viewed every page image and re-rendered the workbook. There was no clipped or overlapping text, and formulas and cached values agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sixteen meters in Rev B (15 in Rev A, less FIT-212, plus FIT-406 and FIT-505). Model numbers: FIT-101 CM500-080-RLA1-NIAH-0/C2/NS; FIT-110 CM500-120-ULA1-NIDE-0/G1; FIT-205 CM700-040-FLT-NIDE-0; FIT-220 CM700-030-FLT-NRDE-2; FIT-301 CM700-025-FHT-NIDE-0; FIT-302 CM700-030-FHT-NIDE-0; FIT-310 CM500-005-PHA1-NIDE-0/G2; FIT-312 CM500-010-PTA1-NIDE-0/G3; FIT-401 CV200-030-F3S-NIH-0; FIT-405 CV200-015-F1S-NIH-0; FIT-406 CM500-010-PLA1-NIDE-0/G1; FIT-410 CV200-060-F3T-NRH-3; FIT-411 CV200-060-F1T-NRH-2/K1; FIT-420 CV200-030-F1S-NIH-0; FIT-501 CM500-080-RLA1-DRDE-4/G1/C2/P6; FIT-505 CM500-030-ULA1-NIDE-0
   - The work **agrees**
2. FIT-401 (14 µS/cm) and FIT-405 (4 µS/cm) fall below the 20 µS/cm mag limit for RO-based water, so both change from CM500 mag to CV200 vortex. FIT-401 needs Class 300 (325 psig design against about 225 psig for Class 150 CF8M at 250 °F).
   - The work **agrees**
3. Four meters are smaller than the line and need reducers: FIT-310 1" to 1/2" (1.57 ft/s normal at 1", 4.69 at 1/2"); FIT-405 2" to 1-1/2" (Re 16,630 at 2", 21,497 at 1-1/2", limit 20,000); FIT-406 1-1/2" to 1" (2.49 ft/s normal, 5.89 at 1"); FIT-410 8" to 6" (7.5 ft/s minimum flow against 9.25 required, 13.1 at 6").
   - The work **agrees**
4. Condition-driven options: FIT-110 12" with 316L ground rings for HDPE; FIT-220 remote with 30 ft cable because of 285 °F SIP; FIT-301/302 C-276 electrodes for hypochlorite; FIT-312 tantalum electrodes and rings for sulfuric; FIT-410 Class 300 for 250 psig at 406 °F; FIT-411 remote, 30 ft, K1 at 14 diameters upstream; FIT-501 Div 2, remote, 75 ft cable, IP68. The five vortex meters stay 4-20 mA HART; FIT-101 stays 120 VAC HART and is unchanged, as is FIT-420.
   - The work **agrees**
5. Face-to-face, inches, rings included: FIT-101 13.78; FIT-110 19.93; FIT-205 9.80; FIT-220 8.10; FIT-301 7.50; FIT-302 8.10; FIT-310 8.11; FIT-312 8.11; FIT-401 9.70; FIT-405 6.90; FIT-406 8.11; FIT-410 12.80; FIT-411 11.90; FIT-420 8.90; FIT-501 14.02; FIT-505 7.87
   - The work **agrees**
6. Price: list \$89,550.00 x 0.90 = net \$80,595.00, against Rev A \$70,627.50, an increase of \$9,967.50 before expedite. Net change by tag: FIT-101 +0.00; FIT-110 +2,565.00; FIT-205 +342.00; FIT-220 +868.50; FIT-301 +693.00; FIT-302 +693.00; FIT-310 +265.50; FIT-312 +1,584.00; FIT-401 -126.00; FIT-405 +81.00; FIT-406 +2,655.00; FIT-410 -1,656.00; FIT-411 +810.00; FIT-420 +0.00; FIT-501 +1,908.00; FIT-505 +3,325.50; FIT-212 -4,041.00.
   - The work **agrees**
7. Delivery from a Dec 4 PO, adding 1 shutdown week and 1 transit week: 14 meters arrive by Feb 19 or earlier. FIT-401 and FIT-410 (11 weeks: 9 + 2 for Class 300) would ship Feb 26 and arrive Mar 5, so both need expediting to 8 weeks, shipping Feb 5 and arriving Feb 12.
   - The work **agrees**
8. Expedite at 6% of list, billed net: FIT-401 \$235.80 and FIT-410 \$518.70, total \$754.50. Rev B with expedite is \$81,349.50, freight and tax extra. Lead weeks: FIT-101 7; FIT-110 7; FIT-205 8; FIT-220 8; FIT-301 8; FIT-302 8; FIT-310 7; FIT-312 9; FIT-401 11; FIT-405 9; FIT-406 7; FIT-410 11; FIT-411 9; FIT-420 9; FIT-501 8; FIT-505 7
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
