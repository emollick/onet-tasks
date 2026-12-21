# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_note\_to\_Vikram.txt

[Open the file](output/Cover_note_to_Vikram.txt) · text, 2 KB

```
To: Vikram Wheeler, Senior Product Manager
From: Twin Cities field demo team
Date: Friday, October 23, 2026
Subject: KI30 refresh: our recommendation, and one thing for today

Hi Vikram,

Before anything else: please send eight reports to Product Safety and Legal today. Seven owners have told us their KI30 came on when nobody meant it to, and it happened once at our fair stand. One person burned two fingers and two had smoke. Five of the eight are in Angela's file, none of them under SAFETY. Nobody has tested a range for this yet. All eight are written out, with case numbers, on the "Unwanted starts" sheet of the workbook.

Attached for the council on October 27:

1. KI30_refresh_recommendation.docx. Four pages. Page one stands on its own.
2. KI30_refresh_evidence.xlsx. Start at "Memo numbers"; each value leads back to our log or Angela's file.

We recommend six changes. In order: a two-touch start with an automatic lock (C-07), a touch control that works wet (C-06), a message when two pans share power (C-03), a quick-start card (C-13), corrected printed sheets (C-15) and a cooling-fan message (C-14). Together they add $6.80 a range and cost $201,000 one time, inside all your limits. They should save about $186,000 a year, or $121,000 after parts.

C-06 should not go in without C-07. The new touch part is more sensitive, so alone it could make the unwanted starts worse.

We say no to the 5.0 kW burner, and page two is our answer to Heather. She has already told Bredesen to expect more power, so you may want to talk with her before Tuesday.

Two things to know. The 80% behind C-06 comes from five home units. And C-07 is due only three days before the January 29 code freeze, so it should start first.

Thank you for asking us.

Twin Cities field demo team
```

## KI30\_refresh\_evidence.xlsx

[Open the file](output/KI30_refresh_evidence.xlsx) · Excel workbook, 378 KB

**Sheet: Start here**

| KI30 spring refresh: the evidence behind the memo |   |
|---|---|
| Goes with the memo to the product council, October 23, 2026. Ref PC-26-114. |   |
| To trace a number | Open Memo numbers, find the line, click the value. It leads to a working sheet, and the working sheet counts straight from a DATA sheet. |
| Memo numbers | Every number in the memo, with its sheet |
| Package | The six changes against the limits. Yes/No switches are live |
| Other packages | Seven alternatives, and why we passed |
| Worth | What each candidate saves and costs in a year; what the burner would take |
| Causes | The 481 cases sorted by what the note says |
| Heat cases | What the 177 "heat" cases turned out to be |
| Shoppers | The tour log: speed, knobs, smudges, noise, breakers, firmware |
| Boil times | 194 timed boils, by voltage and by right rear on or off |
| Corner damage | Broken corners by warehouse |
| Unwanted starts | Eight reports, word for word |
| Inputs | Limits, planning numbers and the candidate list. Yellow cells are typed in |
| Cause rules | The phrases that decided each case |
| DATA sheets | The source files in full. Our added columns are marked ADDED |
| Assumptions | 1. A year means 9,500 ranges calling in at the rate the first 4,212 did. Every case came within 88 days of shipping.<br>2. A prevented case saves its full planning cost: \$860, \$185 or \$22.<br>3. Engineering's expected effects are used as given.<br>4. One cause per case, by the rules on Cause rules. … |
| What is not here | September shipments (neither file has them), the cost of the steps outside the refresh, and any test of an unwanted start. |

**Sheet: Memo numbers**

| Every number in the memo, and where it comes from |   |   |   |   |
|---|---|---|---|---|
| Column C is live. Click it to follow the number back. |   |   |   |   |
| Memo page | What the memo says | Value | Sheet | How it was worked out |
| 1 | Average boil, 240 V, right rear off | 0:06:46.538000 | Boil times | Average of 39 timed boils with water at 65 °F or warmer |
| 1 | Added cost per range, whole package | 6.8 | Package | Sum of the six chosen candidates |
| 1 | One-time cost, whole package | 201000 | Package | Same |
| 1 | Firmware hours, whole package | 910 | Package | Same |
| 1 | Saved in a year | 185645 | Package | C-06 + C-03 + C-14 |
| 1 | Added parts in a year | 64600 | Package | \$6.80 × 9,500 |
| 1 | Left each year after parts | 121045 | Package | Saved less parts |
| 1 | Months to pay back | 19.9265 | Package | One-time cost ÷ left after parts × 12 |
| 1 | Owners reporting a range that came on by itself | 7 | Unwanted starts | Five service cases and two tour log contacts; the cat case is in both and counted once |
| 1 | Service reports of it, per year at 9,500 | 11.2773 | Unwanted starts | 5 ÷ 4,212 × 9,500 |
| 1 | C-06 saves in a year | 148635 | Worth | Cost of 152 wet-panel cases, scaled to 9,500 ranges, × 80% |
| 1 | C-06 left after parts | 87834.9 | Worth | Less \$6.40 × 9,500 |
| 1 | C-03 saves in a year | 35191.8 | Worth | Cost of 61 two-pan cases, scaled, × 55% |
| 1 | C-14 saves in a year, at most | 1817.9 | Worth | Cost of 7 fan cases, scaled |
| 1 | C-13: returns it must prevent in year one | 10.843 | Worth | First-year cost ÷ \$860 |
| 1 | C-15: returns it must prevent in year one | 5.2035 | Worth | First-year cost ÷ \$860 |
| 1 | Result at the end of year one | -79955.4 | Package | Left after parts less one-time cost |
| 1 | Result after two years | 41089.2 | Package |   |
| 1 | Slowest item, weeks | 17 | Package |   |
| 2 | Wet-panel cases in the service file | 152 | Causes | Cause tag on each case |
| 2 | Wet-panel share of all cases | 0.316 | Causes |   |
| 2 | Returns and exchanges among them | 84 | Causes |   |
| 2 | TOUCH as main code in the log | 62 | Shoppers | Clean code |
| 2 | Two-pan cases | 61 | Causes |   |
| 2 | Two-pan notes in the log | 126 | Shoppers | Any code |
| 2 | Two-pan noters who bought, stores and showroom | 0.1579 | Shoppers | 15 of 95 |
| 2 | Right front on Boost at 208 V, watts | 2780 | Worth | Spec sheet rev F |
| 2 | Boil, 207 V, right rear off | 0:09:12.619000 | Boil times | 21 boils |
| 2 | Boil, 240 V, right rear on | 0:10:22.222000 | Boil times | 9 boils |
| 2 | Boil, 207 V, right rear on | 0:14:13.333000 | Boil times | 6 boils |
| 2 | SPEED contacts | 313 | Shoppers |   |
| 2 | with a second pan sharing | 83 | Shoppers |   |
| 2 | one pan, low-voltage site | 211 | Shoppers |   |
| 2 | one pan, 240 V site | 19 | Shoppers |   |
| 2 | Heat cases | 177 | Heat cases | HEAT-LOW + HEAT-STOPS |
| 2 | wet panel | 62 | Heat cases |   |
| 2 | two pans | 57 | Heat cases |   |
| 2 | apartment or condo unit | 43 | Heat cases |   |
| 2 | house: pan, canner or loose wire | 14 | Heat cases |   |
| 2 | small pan | 1 | Heat cases |   |
| 2 | units metered, all at 210 V or lower | 17 | Heat cases | Of 17 metered |
| 2 | Heather's boil at the fair | 0:10:40 | Boil times | Session D26-207, August 29, right rear on 5 |
| 2 | Fair average with right rear off | 0:06:54.615000 | Boil times | 13 boils |
| 2 | Shoppers who knew their breaker | 661 | Shoppers |   |
| 2 | of those, on 40 A | 413 | Shoppers |   |
| 2 | Extra ranges C-01 must sell in year one | 629.024 | Worth | (Parts + one-time) ÷ \$410 |
| 2 | A 5.0 kW burner on 208 V, watts | 3755.56 | Worth | Close to the 3,700 W today at 240 V |
| 3 | C-01: most it could save in slow-to-heat cases | 59638.9 | Worth | Cost of all 57 slow-to-heat cases, scaled |
| 3 | C-01: parts in a year | 77900 | Worth | \$8.20 × 9,500 |
| 3 | C-01 and C-06 parts together | 14.6 | Worth |   |
| 3 | C-02 with C-06 and C-07: firmware hours | 1180 | Inputs | 540 + 260 + 380; the limit is 1,100 |
| 3 | What leaving out C-07 to fit C-02 would gain each year | 12797 | Other packages | See Other packages |
| 3 | C-05 push-to-turn, per range | 9.8 | Inputs | \$1.10 more, from Engineering notes |
| 3 | C-06: years to pay back | 1.3434 | Worth |   |
| 3 | C-05: years to pay back | 3.3702 | Worth |   |
| 3 | C-09: loses each year | -45923.9 | Worth |   |
| 3 | C-11: years to pay back | 12.4986 | Worth |   |

… (18 more rows in the original file)

**Sheet: Package**

| The package we recommend, against the limits |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Put Yes or No in column C. The totals and checks follow. |   |   |   |   |   |   |   |   |   |
| ID | Change | In? | Added unit cost | One-time cost | Firmware hours | Weeks to ready | Agency review | Saved in a year | Left after parts |
| C-07 | Two-touch start and automatic panel lock | Yes | 0 | 62000 | 380 | 13 | Yes | 0 | 0 |
| C-06 | Touch controller that works wet | Yes | 6.4 | 118000 | 260 | 17 | Yes | 148635 | 87834.9 |
| C-03 | Shared power: on-screen message only | Yes | 0 | 8000 | 180 | 9 | No | 35191.8 | 35191.8 |
| C-13 | Quick-start card with a pan-test magnet | Yes | 0.35 | 6000 | 0 | 6 | No | 0 | -3325 |
| C-15 | Reprint of range tag, spec sheet and install sheet | Yes | 0.05 | 4000 | 0 | 4 | No | 0 | -475 |
| C-14 | 'Cooling fan' message after shutoff | Yes | 0 | 3000 | 90 | 5 | No | 1817.9 | 1817.9 |
| C-01 | Right front element to 5.0 kW on Boost (3.7 kW today) | No | 8.2 | 180000 | 160 | 18 | Yes | 0 | -77900 |
| C-02 | Shared power: on-screen message plus automatic priority | No | 0 | 20000 | 540 | 13 | Yes | 47988.9 | 47988.9 |
| C-04 | Third power module | No | 17.8 | 95000 | 240 | 20 | Yes | 63985.2 | -105115 |
| C-05 | Four front knobs in place of the touch strip | No | 8.7 | 285000 | 220 | 19 | Yes | 167214 | 84564.2 |
| C-08 | Pan detection, second retune | No | 0 | 10000 | 380 | 12 | No | 0 | 0 |
| C-09 | Quiet coil mounts and slower fan | No | 5.9 | 140000 | 40 | 16 | Yes | 10126.1 | -45923.9 |
| C-10 | Smudge-resistant stainless | No | 7.8 | 55000 | 0 | 14 | No | 0 | -74100 |
| C-11 | Metal trim on front glass edge | No | 3.1 | 64000 | 0 | 15 | No | 34570.6 | 5120.57 |
| C-12 | 10 in. starter pan in the carton | No | 13.5 | 12000 | 0 | 12 | No | 0 | -128250 |
|   | Package total |   | 6.8 | 201000 | 910 | 17 |   | 185645 | 121045 |
|   | Limit |   | 9 | 400000 | 1100 | 20 |   |   |   |
|   | Room left |   | 2.2 | 199000 | 190 | 3 |   |   |   |
|   | Fits? |   | Yes | Yes | Yes | Yes |   |   |   |
| Money |   |   |   |   |   |   |   |   |   |
|   | Saved in a year in returns, visits and calls | 185645 |   |   |   |   |   |   |   |
|   | Added parts in a year | 64600 |   |   |   |   |   |   |   |
|   | Left each year after parts | 121045 |   |   |   |   |   |   |   |
|   | One-time cost | 201000 |   |   |   |   |   |   |   |
|   | First-year result | -79955.4 |   |   |   |   |   |   |   |
|   | Months to pay back the one-time cost | 19.9265 |   |   |   |   |   |   |   |
|   | Result after two years | 41089.2 |   |   |   |   |   |   |   |
| C-07, C-13 and C-15 are counted at zero savings because nobody has given an estimate. Their costs are counted in full. |   |   |   |   |   |   |   |   |   |
| C-06 must not be chosen without C-07: its part is about twice as sensitive, so a lighter touch registers. |   |   |   |   |   |   |   |   |   |
|   | Check: C-06 in without C-07? | OK |   |   |   |   |   |   |   |

**Sheet: Other packages**

| Other packages we tried |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 1 = in the package. Totals are live from Inputs and Worth. |   |   |   |   |   |   |   |   |   |
| ID | Change | Recommended | Heather's burner, knobs and finish | Burner first, then what still fits | Ours with C-02 in place of C-03 | C-02 and C-06, leaving out C-07 | Knobs in place of C-06 | Ours plus metal trim | Ours plus second pan retune, no fan message |
| C-01 | Right front element to 5.0 kW on Boost (3.7 kW today) | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| C-02 | Shared power: on-screen message plus automatic priority | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| C-03 | Shared power: on-screen message only | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| C-04 | Third power module | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C-05 | Four front knobs in place of the touch strip | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| C-06 | Touch controller that works wet | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| C-07 | Two-touch start and automatic panel lock | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 |
| C-08 | Pan detection, second retune | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| C-09 | Quiet coil mounts and slower fan | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C-10 | Smudge-resistant stainless | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| C-11 | Metal trim on front glass edge | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| C-12 | 10 in. starter pan in the carton | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C-13 | Quick-start card with a pan-test magnet | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| C-14 | 'Cooling fan' message after shutoff | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| C-15 | Reprint of range tag, spec sheet and install sheet | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
|   | Added unit cost | 6.8 | 24.7 | 8.6 | 6.8 | 6.8 | 8.75 | 9.9 | 6.8 |
|   | One-time cost | 201000 | 520000 | 263000 | 213000 | 151000 | 362000 | 265000 | 208000 |
|   | Firmware hours | 910 | 380 | 810 | 1270 | 890 | 870 | 910 | 1200 |
|   | Left after parts, each year | 121045 | -67435.8 | -44690.3 | 133842 | 133842 | 121099 | 126165 | 119227 |
|   | Fits all three limits? | Yes | No | Yes | No | Yes | Yes | No | No |
|   | Over by |   | \$15.70 a range \$120,000 one time |   | 170 hours |   |   | \$0.90 a range | 100 hours |
|   | Stops unwanted starts? | Yes | No | Yes | Yes | No | Yes | Yes | Yes |
|   | What leaving out C-07 would earn us, each year |   |   |   |   | 12797 |   |   |   |
| We also ran every combination of the 15 candidates against the limits. Among those that include C-07, no set is worth more per year than C-07, C-06, C-03 and C-14. The card and the reprint cost us \$3,800 a year in that count because they have no savings estimate; we include them for the reasons in … |   |   |   |   |   |   |   |   |   |

**Sheet: Worth**

| What each change is worth in a year |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yearly saving = cost of that cause in a year × the effect Engineering expects. Parts = added unit cost × 9,500. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Change | Cause it works on | Cost of that cause in a year | Expected effect | Saved in a year | Added parts in a year | One-time cost | Left after parts, each year | Years to pay back the one-time cost | First-year result | Note |
| C-01 | Right front element to 5.0 kW on Boost (3.7 kW today) | Slow to heat | 59638.9 | none given | not priced | 77900 | 180000 | -77900 |   | -257900 | No effect stated by Engineering. Tested two ways below. |
| C-02 | Shared power: on-screen message plus automatic priority | Two pans sharing power | 63985.2 | 0.75 | 47988.9 | 0 | 20000 | 47988.9 | 0.4168 | 27988.9 |   |
| C-03 | Shared power: on-screen message only | Two pans sharing power | 63985.2 | 0.55 | 35191.8 | 0 | 8000 | 35191.8 | 0.2273 | 27191.8 |   |
| C-04 | Third power module | Two pans sharing power | 63985.2 | 1 | 63985.2 | 169100 | 95000 | -105115 | never | -200115 |   |
| C-05 | Four front knobs in place of the touch strip | Wet touch panel | 185794 | 0.9 | 167214 | 82650 | 285000 | 84564.2 | 3.3702 | -200436 |   |
| C-06 | Touch controller that works wet | Wet touch panel | 185794 | 0.8 | 148635 | 60800 | 118000 | 87834.9 | 1.3434 | -30165.1 | Effect comes from 5 home units, so it is the softest estimate here. Range shown below. |
| C-07 | Two-touch start and automatic panel lock |   |   | none given | not priced | 0 | 62000 | 0 |   | -62000 | Not priced. See Unwanted starts. |
| C-08 | Pan detection, second retune |   |   | none given | not priced | 0 | 10000 | 0 |   | -10000 | No small-pan cases on ranges built with 2.4, so nothing left to save. |
| C-09 | Quiet coil mounts and slower fan | Noise and fan together | 25315.3 | 0.4 | 10126.1 | 56050 | 140000 | -45923.9 | never | -185924 | Counts fan cases too, which is generous to C-09. |
| C-10 | Smudge-resistant stainless |   |   | none given | not priced | 74100 | 55000 | -74100 |   | -129100 | No estimate. Shoppers who mention smudges buy as often as anyone; see Shoppers. |
| C-11 | Metal trim on front glass edge | Front corner of glass | 69141.1 | 0.5 | 34570.6 | 29450 | 64000 | 5120.57 | 12.4986 | -58879.4 |   |
| C-12 | 10 in. starter pan in the carton |   |   | none given | not priced | 128250 | 12000 | -128250 |   | -140250 | No estimate, and over the unit limit on its own. |
| C-13 | Quick-start card with a pan-test magnet |   |   | none given | not priced | 3325 | 6000 | -3325 |   | -9325 | No estimate. Break-even below. |
| C-14 | 'Cooling fan' message after shutoff | Fan running after shutoff | 1817.9 | 1 | 1817.9 | 0 | 3000 | 1817.9 | 1.6503 | -1182.1 | Engineering says 'most'. 100% used here, so this is a ceiling. |
| C-15 | Reprint of range tag, spec sheet and install sheet |   |   | none given | not priced | 475 | 4000 | -475 |   | -4475 | No estimate. Break-even below. |
| Shaded rows are the six we recommend. Negative numbers are money out. |   |   |   |   |   |   |   |   |   |   |   |
| C-06: how wrong can the 80% be? |   |   |   |   |   |   |   |   |   |   |   |
|   | If it removes this share of wet-panel cases |   | Saved in a year |   | Left after parts | Years to pay back |   |   |   |   |   |
|   | 0.8 |   | 148635 |   | 87834.9 | 1.3434 |   |   |   |   |   |
|   | 0.6 |   | 111476 |   | 50676.1 | 2.3285 |   |   |   |   |   |
|   | 0.5 |   | 92896.8 |   | 32096.8 | 3.6764 |   |   |   |   |   |
|   | Break-even: pays for its own parts at | 0.3272 |   |   |   |   |   |   |   |   |   |
| C-01, the 5.0 kW burner: what it would take |   |   |   |   |   |   |   |   |   |   |   |
|   | If it ended every slow-to-heat case, it would save in a year | 59638.9 |   |   |   |   |   |   |   |   |   |
|   | Its parts cost in a year | 77900 |   |   |   |   |   |   |   |   |   |
|   | Its one-time cost | 180000 |   |   |   |   |   |   |   |   |   |
|   | Extra ranges we would have to sell in year one to cover both, at \$410 each | 629.024 |   |   |   |   |   |   |   |   |   |
|   | That is this share of the 9,500 planned | 0.0662 |   |   |   |   |   |   |   |   |   |
|   | Extra ranges to cover its parts, every year after | 190 |   |   |   |   |   |   |   |   |   |
|   | Each 1% of buyers lost to the cost of a 50 A circuit costs | 38950 |   |   |   |   |   |   |   |   |   |
|   | Power on a 208 V supply today, watts (spec sheet) | 2780 |   |   |   |   |   |   |   |   |   |
|   | Power of a 5.0 kW burner on 208 V, watts (power falls with the square of voltage) | 3755.56 |   |   |   |   |   |   |   |   |   |
|   | Parts for C-01 and C-06 together, against a limit of \$9.00 | 14.6 |   |   |   |   |   |   |   |   |   |
| Break-even for the two printed items |   |   |   |   |   |   |   |   |   |   |   |
| ID | Item | First-year cost | Returns it must prevent | Or service visits |   |   |   |   |   |   |   |
| C-13 | Quick-start card with a pan-test magnet | 9325 | 10.843 | 50.4054 |   |   |   |   |   |   |   |
| C-15 | Reprint of range tag, spec sheet and install sheet | 4475 | 5.2035 | 24.1892 |   |   |   |   |   |   |   |
|   | Returns and exchanges in a year from slow heat in apartment and condo units | 49.6201 |   |   |   |   |   |   |   |   |   |
| Check on timing: only ranges shipped February to June, which all had their full 88 days |   |   |   |   |   |   |   |   |   |   |   |
|   | Cause | Cases | Ranges shipped | Cost to date | Cost in a year at 9,500 | At full file | Saved by the change | Left after parts |   |   |   |
|   | Wet touch panel | 90 | 2862 | 44231 | 146818 | 185794 | 117455 | 56654.8 |   |   |   |
|   | Two pans sharing power | 40 | 2862 | 18735 | 62188.2 | 63985.2 | 34203.5 | 34203.5 |   |   |   |

**Sheet: Causes**

| What the 481 service cases were really about |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| We read every note and gave each case one cause. Counts are live from DATA Cases. |   |   |   |   |   |   |   |   |   |   |   |
| The reason code is picked on the first call; the note is typed later and often says something different. Each case is tagged by a phrase in its note (see Cause rules), or by its reason code where the note has no such phrase. One year = cases ÷ 4,212 ranges shipped × 9,500 ranges planned. No case in … |   |   |   |   |   |   |   |   |   |   |   |
| Cause | Cases | Returns | Exchanges | Visits | Phone | Share of cases | Cost to date | Cases in a year at 9,500 | Cost in a year at 9,500 | Average cost a case | Which reason codes they sat under |
| Wet touch panel | 152 | 59 | 25 | 53 | 15 | 0.316 | 82375 | 342.83 | 185794 | 541.941 | CTRL 67, HEAT-STOPS 62, OTHER 23 |
| Two pans sharing power | 61 | 20 | 7 | 27 | 7 | 0.1268 | 28369 | 137.583 | 63985.2 | 465.066 | HEAT-STOPS 40, HEAT-LOW 17, CTRL 4 |
| Slow to heat | 57 | 18 | 7 | 26 | 6 | 0.1185 | 26442 | 128.561 | 59638.9 | 463.895 | HEAT-LOW 57 |
| Small pan not seen | 43 | 11 | 4 | 17 | 11 | 0.0894 | 16287 | 96.9848 | 36734.7 | 378.767 | PAN 42, HEAT-STOPS 1 |
| Front corner of glass | 38 | 20 | 15 | 3 | 0 | 0.079 | 30655 | 85.7075 | 69141.1 | 806.711 | GLASS 38 |
| Pan or cooktop noise | 27 | 6 | 3 | 14 | 4 | 0.0561 | 10418 | 60.8974 | 23497.4 | 385.852 | NOISE 27 |
| Oven | 28 | 3 | 0 | 24 | 1 | 0.0582 | 7042 | 63.1529 | 15883 | 251.5 | OVEN 28 |
| Wi-Fi and app | 24 | 1 | 0 | 5 | 18 | 0.0499 | 2181 | 54.1311 | 4919.16 | 90.875 | CONNECT 24 |
| Delivery, fit, change of mind | 16 | 4 | 0 | 10 | 2 | 0.0333 | 5334 | 36.0874 | 12030.6 | 333.375 | OTHER 16 |
| Cosmetic | 14 | 2 | 2 | 8 | 2 | 0.0291 | 4964 | 31.5764 | 11196.1 | 354.571 | COSMETIC 14 |
| Fan running after shutoff | 7 | 0 | 0 | 4 | 3 | 0.0146 | 806 | 15.7882 | 1817.9 | 115.143 | NOISE 7 |
| Came on by itself | 5 | 0 | 0 | 3 | 2 | 0.0104 | 599 | 11.2773 | 1351.02 | 119.8 | CTRL 2, COSMETIC 1, OTHER 1, NOISE 1 |
| Glass broken in use | 5 | 0 | 0 | 5 | 0 | 0.0104 | 925 | 11.2773 | 2086.3 | 185 | GLASS 5 |
| Pan not magnetic | 4 | 0 | 0 | 1 | 3 | 0.0083 | 251 | 9.0218 | 566.121 | 62.75 | PAN 4 |
| All cases | 481 | 144 | 63 | 200 | 74 | 1 | 216648 | 1084.88 | 488641 | 450.412 |   |
| Check: cases in file | 481 |   |   |   |   |   |   |   |   |   |   |
| Check: cases coded SAFETY | 0 |   |   |   |   |   |   |   |   |   |   |
| Check: oldest case, days from shipping | 88 |   |   |   |   |   |   |   |   |   |   |
| Does it depend on firmware 2.4? |   |   |   |   |   |   |   |   |   |   |   |
| Build | Ranges shipped | Small-pan cases | Rate | Wet-panel cases | Rate | Two-pan cases | Rate |   |   |   |   |
| Built before week 2625 (left the plant on 2.1) | 2814 | 43 | 0.0153 | 91 | 0.0323 | 39 | 0.0139 |   |   |   |   |
| Built from week 2625 (left the plant on 2.4) | 1398 | 0 | 0 | 61 | 0.0436 | 22 | 0.0157 |   |   |   |   |
| Early ranges not on Wi-Fi, so probably still on 2.1 | 1744.68 |   |   |   |   |   |   |   |   |   |   |
| No range built with 2.4 has drawn a small-pan case. Wet-panel and two-pan cases have not come down, which fits what Lauren Rivera said about it. The last row overstates a little: a technician may have updated some on a visit. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Heat cases**

| The 177 "heat" cases, and what their notes say |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| HEAT-LOW 74 plus HEAT-STOPS 103. Counts are live from DATA Cases. |   |   |   |   |   |   |
| Cause from the note | HEAT-LOW | HEAT-STOPS | Both | Share |   |   |
| Wet touch panel | 0 | 62 | 62 | 0.3503 |   |   |
| Two pans sharing power | 17 | 40 | 57 | 0.322 |   |   |
| Slow to heat | 57 | 0 | 57 | 0.322 |   |   |
| Small pan not seen | 0 | 1 | 1 | 0.0056 |   |   |
| Total | 74 | 103 | 177 |   |   |   |
| The 57 that really are "slow to heat" |   |   |   |   |   |   |
| Where and why | Cases | Returns | Exchanges | Visits | Phone | Voltage in the note |
| House: wrong or worn pan | 8 | 1 | 0 | 4 | 3 | 239 to 244 V where metered |
| House: 12 qt canner | 3 | 0 | 1 | 2 | 0 | 239 to 243 V. Technician: normal for that volume |
| House: loose wire at the terminal block | 3 | 1 | 0 | 2 | 0 | 242 to 245 V. Fixed on the visit |
| Apartment or condo unit | 43 | 16 | 6 | 18 | 3 |   |
| Total | 57 | 18 | 7 | 26 | 6 |   |
| Houses, all three | 14 |   |   |   |   |   |
| Units where somebody metered the outlet | 17 |   |   |   |   |   |
| of those, 210 V or lower | 17 |   |   |   |   |   |
| Cost in a year of slow heat in units, at 9,500 | 50332.9 |   |   |   |   |   |
| Saved in a year if a phone question replaced those visits | 6617.52 |   |   |   |   |   |
| All 43 unit cases shipped to numbered units in Minneapolis and St. Paul. 17 have a meter reading and all 17 read 204 to 210 V. The other 26 were not metered; we take them to be the same kind of building. |   |   |   |   |   |   |

**Sheet: Shoppers**

| What the tour log says once the notes are read |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts are live from DATA Contacts. |   |   |   |   |   |   |
| The 313 SPEED contacts |   |   |   |   |   |   |
|   | Contacts |   |   |   |   |   |
| A second pan was sharing the power | 83 |   |   |   |   |   |
| One pan, at one of the five sites on 204 to 208 V | 211 |   |   |   |   |   |
| One pan, at one of the nine sites on 238 to 244 V | 19 |   |   |   |   |   |
| All SPEED contacts | 313 |   |   |   |   |   |
| All contacts | 2361 |   |   |   |   |   |
| Contacts at the five low-voltage sites | 1135 |   |   |   |   |   |
| One-pan speed complaints per 100 contacts, low-voltage sites | 18.5903 |   |   |   |   |   |
| One-pan speed complaints per 100 contacts, 240 V sites | 1.5498 |   |   |   |   |   |
| Two-pan notes under any code | 126 |   |   |   |   |   |
| Wet-panel notes under any code | 43 |   |   |   |   |   |
| Who bought within 30 days, by main code |   |   |   |   |   |   |
| Code | Store and showroom: contacts | Bought KI30 | Share | Show: contacts | Bought KI30 | Share |
| SPEED | 212 | 33 | 0.1557 | 101 | 2 | 0.0198 |
| KNOBS | 84 | 28 | 0.3333 | 142 | 12 | 0.0845 |
| PRICE | 139 | 22 | 0.1583 | 66 | 2 | 0.0303 |
| FINISH | 128 | 42 | 0.3281 | 60 | 5 | 0.0833 |
| INSTALL | 116 | 18 | 0.1552 | 39 | 1 | 0.0256 |
| PANS | 95 | 15 | 0.1579 | 54 | 2 | 0.037 |
| NOISE | 82 | 16 | 0.1951 | 56 | 3 | 0.0536 |
| OTHER | 92 | 25 | 0.2717 | 42 | 3 | 0.0714 |
| TOUCH | 42 | 5 | 0.119 | 20 | 2 | 0.1 |
| GLASS | 43 | 12 | 0.2791 | 16 | 1 | 0.0625 |
| NONE | 493 | 167 | 0.3387 | 164 | 13 | 0.0793 |
| BLANK | 56 | 12 | 0.2143 | 19 | 2 | 0.1053 |
| Everyone | 1582 | 395 | 0.2497 | 779 | 48 | 0.0616 |
| Two-pan note, any code | 95 | 15 | 0.1579 | 31 | 1 | 0.0323 |
| Wet-panel note, any code | 26 | 4 | 0.1538 | 17 | 1 | 0.0588 |
| What people say goes with what they buy, but it does not prove cause, and some of these rows are small. We have not put a sales gain on any change for that reason. |   |   |   |   |   |   |
| Breaker size, where the shopper knew it |   |   |   |   |   |   |
| Breaker | Contacts | Share of known | Bought KI30 |   |   |   |
| 30A | 30 | 0.0454 | 6 |   |   |   |
| 40A | 413 | 0.6248 | 86 |   |   |   |
| 50A | 218 | 0.3298 | 41 |   |   |   |
| Known breaker | 661 | 1 | 133 |   |   |   |
| No 240 V at the stove today | 550 |   |   |   |   |   |
| Did not know | 1150 |   |   |   |   |   |
| Noise by the pot on the stove |   |   |   |   |   |   |
| Cook kit | Contacts | NOISE as main code | Share | of which the fan |   |   |
| Kit A, heavy enameled steel pot | 1580 | 31 | 0.0196 | 8 |   |   |
| Kit B, five-ply clad pot | 725 | 107 | 0.1476 | 0 |   |   |
| Kit C, small spare pot | 56 | 0 | 0 | 0 |   |   |
| Olivia Weber, kit B | 215 | 39 | 0.1814 |   |   |   |
| Olivia Weber, kit A, from May 16 | 225 | 4 | 0.0178 |   |   |   |
| Pan complaints by firmware on the demo unit |   |   |   |   |   |   |
| Firmware | Contacts | PANS as main code | Share |   |   |   |
| 2.1 | 2229 | 149 | 0.0668 |   |   |   |
| 2.4 | 132 | 0 | 0 |   |   |   |
| Firmware on each store and showroom unit at its last session |   |   |   |   |   |   |
| Site | Firmware | Volts at set-up | Unit |   |   |   |
| S01 Norhaven Kitchen Studio, North Loop | 2.4 | 207 | K2607-00872 |   |   |   |
| S02 Bredesen Appliance, Galleria | 2.1 | 205 | K2604-01444 |   |   |   |
| S03 Bredesen Appliance, Maple Grove | 2.1 | 243 | K2607-01663 |   |   |   |
| S04 Bredesen Appliance, Woodbury | 2.4 | 241 | K2604-01150 |   |   |   |
| S05 Bredesen Appliance, Burnsville | 2.1 | 244 | K2606-00217 |   |   |   |
| S06 Lakeshore Home Centers, Roseville | 2.1 | 239 | K2605-00231 |   |   |   |
| S07 Lakeshore Home Centers, Blaine | 2.1 | 242 | K2605-00303 |   |   |   |

… (5 more rows in the original file)

**Sheet: Boil times**

| How long four quarts really took |   |   |   |   |
|---|---|---|---|---|
| Right front on Boost, lid on, 10 in. pot (kits A and B). Live from DATA Boils. |   |   |   |   |
| Water at 65 °F or warmer (the 7-minute claim is for 70 °F water). These are the memo numbers. |   |   |   |   |
| Set-up | Boils | Average | Fastest | Slowest |
| About 240 V, right rear off | 39 | 0:06:46.538000 | 0:06:10 | 0:07:10 |
| About 207 V, right rear off | 21 | 0:09:12.619000 | 0:08:45 | 0:09:40 |
| About 240 V, right rear on | 9 | 0:10:22.222000 | 0:09:45 | 0:10:50 |
| About 207 V, right rear on | 6 | 0:14:13.333000 | 0:13:25 | 0:14:55 |
| Every four-quart boil, all seasons. Winter tap water was as cold as 43 °F. |   |   |   |   |
| Set-up | Boils | Average | Fastest | Slowest |
| About 240 V, right rear off | 77 | 0:07:05.844000 | 0:06:10 | 0:07:55 |
| About 207 V, right rear off | 60 | 0:10:03 | 0:08:45 | 0:11:35 |
| About 240 V, right rear on | 19 | 0:10:55.263000 | 0:09:45 | 0:12:00 |
| About 207 V, right rear on | 21 | 0:15:17.857000 | 0:13:25 | 0:16:25 |
| State Fair stand only (238 V). Heather's boil was August 29, session D26-207 |   |   |   |   |
| Set-up | Boils | Average |   |   |
| Right rear off | 13 | 0:06:54.615000 |   |   |
| Right rear on | 5 | 0:10:35 |   |   |
| August 29, Isabella Butler, "RR on 5" |   | 0:10:40 |   |   |
| Where the log shows "-" for other elements we read it as nothing on the right rear; those boils run the same as the ones marked "none". Voltage was metered once at each site, on set-up day. Kit C is left out because its 8 in. base is smaller than the 9 to 11 in. the guide asks for. |   |   |   |   |

**Sheet: Corner damage**

| Broken front corners, by warehouse |   |   |   |   |
|---|---|---|---|---|
| Live from DATA Cases and DATA Shipments. |   |   |   |   |
| Ships from | Ranges shipped | Corner cases | Rate | Cost to date |
| Shakopee, MN | 2164 | 32 | 0.0148 | 26170 |
| Des Moines, IA | 2048 | 6 | 0.0029 | 4485 |
| Both | 4212 | 38 | 0.009 | 30655 |
| Shakopee rate over Des Moines rate | 5.0474 |   |   |   |
| Cases to date if Shakopee matched Des Moines | 12.3398 |   |   |   |
| Cases avoided to date | 25.6602 |   |   |   |
| Cases avoided in a year at 9,500 | 57.8755 |   |   |   |
| Saved in a year, at the average cost of a corner case | 46688.8 |   |   |   |
| Compare C-11 metal trim: saved in a year | 34570.6 |   |   |   |
| Compare C-11: left after parts | 5120.57 |   |   |   |
| Compare C-11: years to pay back | 12.4986 |   |   |   |
| Every case was found within 9 days of shipping, and all are the front left corner. Both warehouses ship the same range to the same kinds of accounts, so the difference is in how Shakopee stores, lifts or loads the carton. We have not been there to see. "Saved" assumes the same share of ranges … |   |   |   |   |

**Sheet: Unwanted starts**

| Eight times a KI30 came on when nobody meant it to |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Found by reading notes. Nothing was filed under SAFETY. |   |   |   |   |   |   |
| # | Date | Where we found it | Filed under | What was written down | Harm noted | Checked |
| 1 | 2026-04-21 | SR-26-02308 | CTRL | Cust leaned on front edge reaching upper cabinet, RF came on with oil in skillet. Smoke, no fire. Panel tests OK. NFF, showed Lock key. | Smoke |   |
| 2 | 2026-06-04 | SR-26-02876 | COSMETIC | Scorch on glass, melted spatula. Skillet had been left on LF, toddler at counter, cust did not turn it on. Glass replaced. | Glass scorched and replaced |   |
| 3 | 2026-07-13 | SR-26-03418 | OTHER | Cat on cooktop overnight. Kettle left on LR boiled dry, base warped. Told cust to use Lock. Closed. | Kettle boiled dry | Same event as tour log contact 1708. Counted once. |
| 4 | 2026-08-18 | SR-26-03949 | CTRL | Burned 2 fingers on skillet handle. Says cooktop was off, set grocery bag down along the front. Wants it noted. Explained pan gets hot, not glass. Closed, user education. | Two fingers burned |   |
| 5 | 2026-09-09 | SR-26-04241 | NOISE | Beeping 5 am, front zone running with empty pan on it, nobody up. Dog's paws reach the edge. NFF. | None noted |   |
| 6 | 2026-05-01 | Tour log, contact 996 | OTHER | owns one, bought in march. reached across to open the window and the front left started up under the griddle, towel on top got scorched. asked if ours does that. showed her the lock key. | Towel scorched | No service case found that we can match to it |
| 7 | 2026-08-30 | Tour log, contact 2128 | TOUCH | Owner from Hopkins, stopped to say hello. Loves it but says it comes on when he wipes the front edge with a pan sitting there. Smoke alarm once. Keeps a cutting board over the pads now. | Smoke alarm | No service case found that we can match to it |
| 8 | Aug 27 to Sep 7 | Debrief, Malia Wright, State Fair | Not logged | There was a little boy up on his toes with his arms on the front, and the right front took off on Boost with the kit pot sitting there dry. I pulled it. | None | Our demo unit, not an owner's range |
|   | In the service file | 5 |   |   |   |   |
|   | In owners' homes, all sources | 7 |   |   |   |   |
|   | All | 8 |   |   |   |   |
|   | Service cases in a year at 9,500 | 11.2773 |   |   |   |   |
|   | Owners not on Wi-Fi, of 4,212 shipped | 2611.44 |   |   |   |   |
|   | A \$185 visit to each of those | 483116 |   |   |   |   |
| These are reports, written down by the call center, a technician or a demonstrator. Nobody has tested a range to reproduce them. The date is the day the case was opened or the day we spoke to the owner, not the day it happened. Two of the seven owners told us at a demo and not the service desk, so … |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: the limits, the planning numbers and the candidate list |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yellow cells are typed in from the source named beside them. Change one and the workbook follows. |   |   |   |   |   |   |   |   |
| Limits (PC-26-114, October 2, 2026) |   |   |   |   |   |   |   |   |
|   | Item | Limit |   |   |   |   |   |   |
|   | Added unit cost, whole package | 9 |   |   |   |   |   |   |
|   | One-time cost, whole package | 400000 |   |   |   |   |   |   |
|   | Controls firmware hours before January 29 | 1100 |   |   |   |   |   |   |
|   | Weeks for parts and tooling | 20 |   |   |   |   |   |   |
| Planning numbers (PC-26-114) |   |   |   |   |   |   |   |   |
|   | Item | Value |   |   |   |   |   |   |
|   | KI30 units, first 12 months after the refresh | 9500 |   |   |   |   |   |   |
|   | Contribution per range sold | 410 |   |   |   |   |   |   |
|   | Cost of a return or an exchange | 860 |   |   |   |   |   |   |
|   | Cost of a service visit | 185 |   |   |   |   |   |   |
|   | Cost of a case closed by phone | 22 |   |   |   |   |   |   |
|   | Ranges shipped February to August 2026 | 4212 |   |   |   |   |   |   |
|   | Scale: planned units over shipped units | 2.2555 |   |   |   |   |   |   |
|   | Share of owners joined to Wi-Fi (Lauren Rivera, October 6) | 0.38 |   |   |   |   |   |   |
| Candidates (KI30\_refresh\_candidates\_revC.xlsx, as received) |   |   |   |   |   |   |   |   |
| ID | Change | Added unit cost (\$) | One-time cost (\$) | Controls firmware (hours) | Weeks to ready | Agency review | Expected effect | Engineering notes |
| C-01 | Right front element to 5.0 kW on Boost (3.7 kW today) | 8.2 | 180000 | 160 | 18 | Yes | 4 qt boil about 5:10 at rated voltage | Bigger coil, right power module and terminal block. Nameplate minimum circuit goes from 40 A to 50 A. |
| C-02 | Shared power: on-screen message plus automatic priority | 0 | 20000 | 540 | 13 | Yes | Removes about 75% of 'front element dropped' cases | Shows which elements are sharing and gives the larger pan first call. Replaces C-03. |
| C-03 | Shared power: on-screen message only | 0 | 8000 | 180 | 9 | No | Removes about 55% of 'front element dropped' cases | Shows SHARED next to both elements on that side. No change to how power is divided. |
| C-04 | Third power module | 17.8 | 95000 | 240 | 20 | Yes | Removes all 'front element dropped' cases | Right front gets its own module. Minimum circuit goes to 50 A. |
| C-05 | Four front knobs in place of the touch strip | 8.7 | 285000 | 220 | 19 | Yes | Removes about 90% of wet-panel cases | New front rail and glass. Turn-only knob quoted. Push-to-turn adds \$1.10 a range. Cannot be combined with C-06. |
| C-06 | Touch controller that works wet | 6.4 | 118000 | 260 | 17 | Yes | Removes about 80% of wet-panel cases | Reads a finger through a film of water or oil. Gain is about twice today's part, so lighter contact registers. Cannot be combined with C-05. |
| C-07 | Two-touch start and automatic panel lock | 0 | 62000 | 380 | 13 | Yes | No estimate | First touch wakes the pad, second within 3 seconds starts the element. Panel locks after 5 minutes with everything off. Works with either touch controller. Asked for by Marketing for families with small children. I found no case volume behind it. |
| C-08 | Pan detection, second retune | 0 | 10000 | 380 | 12 | No | Minimum pan base from 4.25 in. to 3.75 in. | Follows firmware 2.4, which took it from 5.5 in. to 4.25 in. |
| C-09 | Quiet coil mounts and slower fan | 5.9 | 140000 | 40 | 16 | Yes | Removes about 40% of noise cases | Coil mounts help most with light cookware. |
| C-10 | Smudge-resistant stainless | 7.8 | 55000 | 0 | 14 | No | Not estimated | Same supplier as the wall ovens. |
| C-11 | Metal trim on front glass edge | 3.1 | 64000 | 0 | 15 | No | Removes about 50% of corner chips | Covers the front edge and both corners. |
| C-12 | 10 in. starter pan in the carton | 13.5 | 12000 | 0 | 12 | No | Not estimated | New carton insert needed. |
| C-13 | Quick-start card with a pan-test magnet | 0.35 | 6000 | 0 | 6 | No | Not estimated | Card is two sides, text open until January. |
| C-14 | 'Cooling fan' message after shutoff | 0 | 3000 | 90 | 5 | No | Removes most fan run-on cases | Display only. |
| C-15 | Reprint of range tag, spec sheet and install sheet | 0.05 | 4000 | 0 | 4 | No | Not estimated | Any wording the council wants. |

… (6 more sheets in the original file: Cause rules, DATA Cases, DATA Contacts, DATA Boils, DATA Shipments, DATA Sessions)

## KI30\_refresh\_recommendation.docx

[Open the file](output/KI30_refresh_recommendation.docx) · Word document, 113 KB

**To:** Product council, through Vikram Wheeler, Senior Product Manager **From:** Twin Cities field demo team  
**Date:** October 23, 2026 **For decision:** October 27, 2026 **Ref:** PC-26-114

The KI30 is already fast. On a 240-volt outlet, with the lid on, four quarts boil in 6 minutes 47 seconds on average. What loses people is the touch strip along the front edge. It quits when it gets wet, it can start when somebody leans on it, and it never says why the front pan lost its heat.

**We recommend six changes as one package.** It adds \$6.80 a range (limit \$9.00), costs \$201,000 one time (limit \$400,000) and takes 910 firmware hours (limit 1,100). It should save about \$186,000 a year in returns, visits and calls. After parts that leaves about \$121,000 a year, so the one-time cost comes back in about 20 months. We'd be out about \$80,000 at the end of year one and ahead about \$41,000 after year two. The first change on the list is not there for the money.

[TABLE]

[TABLE]

**Take 1 and 2 together.** The new touch part is about twice as sensitive, so a lighter touch registers. Without the two-touch start, we would cure the wet strip and make surprise starts more likely. If C-07 slips, C-06 comes out too.

**What we ask you to decide on the 27th:**

- Take the six changes as one package, in this order. C-06 and C-07 go to the agency together, and contents lock November 20. The slowest item needs 17 of the 20 weeks.

- Keep C-06 tied to C-07, whatever else moves.

- Send C-07 to ranges already in homes once the agency signs off, not only to new ones.

#### What we saw, standing next to it

**The wet strip is the biggest reason people call.** It is behind 152 of Angela Barnes's 481 cases, and 84 of those ranges came back. Boil over some oatmeal and all four elements shut off. It looks small in our log, 62 contacts out of 2,361, because we dry our hands and wipe the glass before every demo. Nobody does that at home. It looks small in the service file too, because the call center filed those cases under three different codes.

**The second pan confuses everyone.** Front and back on the same side share one supply of power. Start the rice behind the stockpot and the stockpot goes quiet, with nothing on the screen to say why. That is 61 service cases, and at our demos 126 shoppers or groups raised it or watched it happen. In stores and the Studio, 16% of those bought a KI30, against 25% of everyone.

**The building matters too.** Houses usually have 240 volts at the stove. Many apartment and condo buildings have 208, and there the right front drops from 3,700 watts to 2,780. Our own Studio is on 207, and so, near enough, are the Galleria and Nicollet stores. That is why the same pot gets applause in Woodbury and silence in Edina.

(picture: Left: average minutes to boil four quarts. 240 V one pan 6:47; 207 V one pan 9:13; 240 V two pans 10:22; 207 V two pans 14:13. Right: 177 heat cases by cause: wet touch strip 62, two pans 57, apartment or condo 43, other in a house 14, small pan 1.)

Boils: right front on Boost, lid on, water at 65 °F or warmer, 75 timed boils. "Two pans" means the right rear was on as well. Heat cases: HEAT-LOW and HEAT-STOPS, sorted by what the note says.

#### Heather, about the burner

You are right that people want it to boil faster. We have stood through that silence with them, and two of the five of us asked for a hotter burner at our own debrief. You also read both files correctly: 313 speed contacts, 177 heat cases. Then we read the notes behind them, and they point somewhere else.

- **Our 313 speed contacts.** In 83, a second pan was taking the power. Another 211 were at the five places we cooked on about 207 volts, our own Studio included. Only 19 were one pan on a 240-volt outlet.

- **Angela's 177 heat cases.** 62 were a wet strip and 57 were two pans. 43 were in apartment and condo units; a technician metered 17 of those, and all 17 read 204 to 210 volts. 14 were in houses, with a wrong pan, a big canner or a loose wire. One was a small pan.

- **The boil you watched at the fair.** It took 10:40, with a pan going on the right rear. The same range on the same outlet averaged 6:55 with that element off.

- **What C-01 would cost us.** At \$8.20 a range it uses up the parts money, so the wet-strip fix could not go in. It also needs a 50-amp circuit. Of 661 shoppers who knew their breaker, 413 have 40 amps: fine today, an electrician's bill with the new burner. We would have to sell 629 more ranges in year one to cover it.

In fairness, a 5.0 kW burner on 208 volts would boil about as fast as today's does on 240. But those owners would need the bigger circuit to get it, and it is still one supply shared by two pans.

**What you can sell.** Today: "Seven minutes on 240 volts, and I'll time it for you." In the spring: "It works with wet hands, it tells you what it's doing, and it starts when you mean it to." Bredesen is expecting more power, so please call them before they tell their stores. We'll gladly come along and cook.

#### Every candidate, yes or no

| **ID** | **Change**                                    | **In?** | **Why**                                                                                                                                                                                                                                                                                                                                                                            |
|--------|-----------------------------------------------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C-01   | 5.0 kW burner                                 | No      | It fits the limits by itself, but most slow boils are low voltage or a second pan. It needs a 50 A circuit, and with C-06 the parts come to \$14.60. Even if it ended every true slow-heat case, it would save \$60,000 a year against \$78,000 in parts. See page 2.                                                                                                              |
| C-02   | Shared power: message plus automatic priority | No      | Better than C-03 (75% against 55%), but with C-06 and C-07 it takes 1,180 hours. We have 1,100. Leaving out C-07 to fit it would gain about \$13,000 a year. Not a trade we would make.                                                                                                                                                                                            |
| C-03   | Shared power: message only                    | **Yes** | Answers the question people ask, for 180 hours and no parts. Needs no agency review.                                                                                                                                                                                                                                                                                               |
| C-04   | Third power module                            | No      | The full cure for two pans, but \$17.80 a range is twice the limit, and it needs a 50 A circuit.                                                                                                                                                                                                                                                                                   |
| C-05   | Four front knobs                              | No      | People do ask: 226 contacts, 142 of them at three shows. In stores and the Studio, 33% of them bought anyway, against 25% of everyone. Knobs take 3.4 years to pay back (C-06: 1.3). The quote is for a turn-only knob, which a child or a hip can turn. Push-to-turn makes it \$9.80, over the limit. One owner told us a cat can't turn a knob. Fair point, and C-07 answers it. |
| C-06   | Touch control that works wet                  | **Yes** | Fixes the largest cause of calls and returns. Only with C-07. It and C-05 cannot both go in.                                                                                                                                                                                                                                                                                       |
| C-07   | Two-touch start and automatic lock            | **Yes** | Lauren found no case volume behind it. There is some: five cases, filed under other names. It uses no parts money and works with either touch control.                                                                                                                                                                                                                             |
| C-08   | Second pan retune                             | No      | Already fixed. Not one small-pan case on 1,398 ranges shipped with firmware 2.4. Get 2.4 onto the older ones instead.                                                                                                                                                                                                                                                              |
| C-09   | Quiet coil mounts, slower fan                 | No      | Loses about \$46,000 a year. It is mostly the pot: 15% of contacts complained of noise with our clad pot, 2% with the heavy enameled one.                                                                                                                                                                                                                                          |
| C-10   | Smudge-resistant finish                       | No      | \$7.80 a range. People do mention fingerprints, and 33% of them buy anyway, against 25% of everyone. Carry a cloth.                                                                                                                                                                                                                                                                |
| C-11   | Metal trim on the glass                       | No      | Takes 12 years to pay back. The corners are breaking on the way out of one warehouse. Fix it there.                                                                                                                                                                                                                                                                                |
| C-12   | Starter pan in the carton                     | No      | \$13.50 is over the limit by itself. The card and magnet do the teaching.                                                                                                                                                                                                                                                                                                          |
| C-13   | Quick-start card and magnet                   | **Yes** | The cheapest way to teach the lock and the second pan.                                                                                                                                                                                                                                                                                                                             |
| C-14   | "Cooling fan" message                         | **Yes** | Small, needs no review, and can be dropped without harm.                                                                                                                                                                                                                                                                                                                           |
| C-15   | Reprint of tag, spec and install sheets       | **Yes** | The 7-minute claim needs its voltage next to it.                                                                                                                                                                                                                                                                                                                                   |

**Leave alone:** the burner, the slider, the finish, the oven and the price. The paper towel under the pan still sells this range every time. When people put a hand on the glass, they go quiet.

#### What doesn't have to wait for spring

| **What to do**                                                                                                                                                                                                                                                   | **Who**                    | **By**         |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|----------------|
| **Unwanted starts.** Send the eight reports to Product Safety and Legal. Hold the five case files and any photos or parts, and let Legal say who calls the owners back. From now on, ask about it on every call and file it under SAFETY.                        | Vikram, Angela             | Today          |
| **Tell owners about the Lock key,** by email, in the app and on the floor tag, once Legal approves the words. Today the strip stays unlocked until somebody locks it.                                                                                            | Vikram, Angela             | Oct 30         |
| **Broken corners.** 32 of 38 shipped from Shakopee; Des Moines, with nearly as many ranges, had 6. Go and watch how Shakopee stacks and loads the cartons. Matching Des Moines would save about **\$47,000 a year.**                                             | Shakopee warehouse, Angela | Nov 6          |
| **Slow-boil calls.** Ask "house or apartment?" before sending anyone, and say what 208 volts does. Add call codes for wet strip, two pans and low voltage.                                                                                                       | Angela                     | Oct 30         |
| **Signs and sales desks.** Put both times on the sign: 7 minutes on 240 volts, 9 to 10 on 208. The lab should confirm the second before it is printed. Ask every buyer about their building and breaker.                                                         | Heather, Lauren            | Nov 13         |
| **Don't hold the printing for March.** C-15 is ready in four weeks and the C-13 card in six. Start them on today's ranges, and update the card for the new lock in January.                                                                                      | Vikram                     | Dec 8          |
| **Load firmware 2.4 by USB,** about ten minutes each: nine store ranges, dealer stock built before week 25, and any older range we visit. We estimate about 1,700 early ranges have never been on Wi-Fi and still miss small pans.                               | Angela                     | Nov 13         |
| **Demo habits.** Use the heavy enameled pot, put the second pan on the left, and lock the strip between rounds.                                                                                                                                                  | Demo team                  | Now            |
| **Ranges already in homes.** Send C-03 and C-14 over Wi-Fi when ready. Send C-07 once the agency signs off, and plan now for the 62% Wi-Fi can't reach, about 2,600 ranges so far. A special visit to each would cost about \$480,000, so this needs a decision. | Lauren, Angela             | Plan by Nov 20 |
| **Owner's guide.** It still asks for a 5½ in. pan; firmware 2.4 reads 4¼ in. Put the Lock page up front.                                                                                                                                                         | Vikram                     | With C-15      |

#### What we're less sure of

- **The 80% for C-06 comes from five homes.** It covers its parts at 33%. If we count only ranges shipped by June 30, it leaves \$57,000 a year after parts, not \$88,000. Still a yes.

- **C-07 is untested against our eight reports, and the calendar is tight.** It is due three days before the January 29 code freeze, so it should start first. The lock only helps when everything is off; while you cook, the two-touch start does the work. Please have the lab try a hip, a bag, a paw and a damp cloth, with the new touch part fitted, before contents lock on November 20.

- **"A year" means 9,500 ranges calling at the rate of the first 4,212.** We sorted the cases by reading the notes. We counted no extra sales for any change. The workbook shows every step.
