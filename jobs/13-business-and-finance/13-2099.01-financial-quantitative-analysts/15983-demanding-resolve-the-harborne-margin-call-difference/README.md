# Resolve the Harborne margin call difference

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15983

> **O\*NET task:** Provide application or analytical support to researchers or traders on issues such as valuations or data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Explain, trade by trade, why a utility and its trading counterparty value the same energy trades \$20.6 million apart, and settle what to pay. |
|:---|:---|
| Employer (invented) | Espada Power & Gas (city-owned electric and gas utility), San Antonio, TX |
| To hand over | Excel workbook, one-page Word memo and a Word reply to the counterparty |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Espada Power & Gas · #trading-analytics**  
> **Friday, December 11, 2026**
>
> **Victoria Howell** (Director, Energy Trading) · 1:42 PM  
> Harborne's margin call came in this morning. They want \$18.5 million by close of business Monday. Our system has the same trades \$20.6 million better for us than they do, and on our number they'd be sending money back. I am not walking into Beverly's office with two numbers.
>
> **Marvin Hayes** (Power & Gas Trading) · 1:47 PM  
> It's the heat rate options. Their vols are way under ours. And they've got November power in there, which is finished, and we pay that on the 21st anyway. Dispute the options, knock out November, done.
>
> **Victoria Howell** · 1:51 PM  
> That's a theory. I want it trade by trade. This one is yours, all of it. On my desk 8:00 AM Monday:
>
> 1. **Excel workbook.** Every trade, from our mark to theirs. Split each difference by cause, in dollars, and say who is right on each cause. It foots to both totals. Then the Exposure figure we will stand behind as of Thursday's close. Live formulas. I should be able to take any number back to where it came from.
> 2. **One-page memo, Word,** to me, copy to Beverly Thomas. What we wire Monday, to the dollar. What we dispute, what we don't, and why. Anything we need to do on our side. Beverly is the Treasurer, not a trader. Write it so she can release the wire from it.
> 3. **Reply to Kenneth Larson at Harborne, Word.** From me, ready to send Monday morning.
>
> **Victoria Howell** · 1:53 PM  
> If it's Marvin's theory, show me. If it isn't, show me that. Don't give me "approximately" and don't give me a list of possibilities.
>
> **Emma Young** (Credit & Collateral) · 2:04 PM  
> Everything's in the folder: the call and their trade file, our ETRM run and the config Joseph exported, Thursday's curves, vols and broker runs, all 24 confirms, the payment ledger, and Paragraph 13 of the CSA. The rest of the CSA is the standard 1994 New York law form, unamended. The \$14.2 million they say they're holding is right, I checked it.
>
> **Victoria Howell** · 2:06 PM  
> Good. Nobody at Harborne is picking up before Monday, so work from what's there.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Broker\_EOD\_runs\_20261210.xlsx](inputs/Broker_EOD_runs_20261210.xlsx) · Excel workbook, 8 KB
- [CSA\_Paragraph13\_HCNA-CSA-2214.pdf](inputs/CSA_Paragraph13_HCNA-CSA-2214.pdf) · PDF, 6 KB
- [EPG\_curves\_COB20261210.csv](inputs/EPG_curves_COB20261210.csv) · CSV table, 19 KB
- [EPG\_vols\_COB20261210.csv](inputs/EPG_vols_COB20261210.csv) · CSV table, 2 KB
- [ETRM\_MTM\_Harborne\_COB20261210.xlsx](inputs/ETRM_MTM_Harborne_COB20261210.xlsx) · Excel workbook, 28 KB
- [ETRM\_valuation\_config\_v14.2.json](inputs/ETRM_valuation_config_v14.2.json) · JSON data, 2 KB
- [HCNA\_exposure\_ESPADA\_10DEC2026.xlsx](inputs/HCNA_exposure_ESPADA_10DEC2026.xlsx) · Excel workbook, 13 KB
- [Harborne\_confirmations\_executed.pdf](inputs/Harborne_confirmations_executed.pdf) · PDF, 59 KB
- [Harborne\_settlements\_2026.xlsx](inputs/Harborne_settlements_2026.xlsx) · Excel workbook, 9 KB
- [Margin\_call\_HCNA\_11DEC2026.eml](inputs/Margin_call_HCNA_11DEC2026.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Harborne\_reconciliation\_10Dec2026.xlsx](output/Harborne_reconciliation_10Dec2026.xlsx) · Excel workbook, 300 KB
- [Memo\_Harborne\_margin\_call\_14Dec2026.docx](output/Memo_Harborne_margin_call_14Dec2026.docx) · Word document, 38 KB
- [Reply\_to\_Harborne\_14Dec2026.docx](output/Reply_to_Harborne_14Dec2026.docx) · Word document, 40 KB

Memo\_Harborne\_margin\_call\_14Dec2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Harborne_margin_call_14Dec2026.docx, page 1" width="300"></a>

Reply\_to\_Harborne\_14Dec2026.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Reply_to_Harborne_14Dec2026.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Victoria, the workbook, the memo and the reply to Kenneth Larson are ready. **Wire \$14,800,000.00 on Monday, not \$18,500,000.** The Exposure we stand behind at Thursday's close is **\$48,905,774.73**. Neither side's original number was right.
>
> **It isn't Marvin's theory.** The heat rate options are 22% of the \$20,597,067.44 gap and November power is 8%. On the option vols and on November, Harborne is right. Doing what he suggests would have underpaid by \$2.6 million.
>
> | Cause of the gap | USD | Who is right |
> |---|---|---|
> | 2028–29 HB_SOUTH 5x16 prices, stale | 6,974,375.68 | Harborne |
> | Our heat rate option vol method | 3,944,105.59 | Harborne |
> | November power (unpaid) and December 1–10 power | 2,512,167.41 | Harborne |
> | Our discount rate and holiday calendar | 800,036.74 | Harborne |
> | December gas, which we paid December 8 | 1,949,900.00 | Us |
> | Harborne's close-out charge on every trade | 3,030,257.79 | Us |
> | Ordinary price differences | 1,386,224.25 | Both within market; ours is the broker average |
>
> **Before you send anything:**
> 1. **The stale prices carry Marvin's user ID.** They were entered November 19 and never released. The memo goes to Beverly, so it gives the date but not his name. The workbook shows the user ID.
> 2. **We raise a point against ourselves.** Both sides left out the \$2,732,400 option premium we owe October 1, 2027. Including it adds \$2,657,383.07 to our Exposure; without it the wire would be \$12.1 million. I included it because a number that omits it won't hold up. It also lets Harborne raise its claim, so the memo asks Beverly to keep \$6.3 million available.
> 3. **The notice goes before the wire, and by close of business Monday.** It must go to margin.ops@harbornecommodities.com, the address the CSA names. Kenneth's own address is on it too.
> 4. **The rounding is close.** The unrounded amount is \$5,774.73 above \$14.7 million, so a small change in option method could make the wire \$14.7 million.
>
> **What I assumed:**
> - Paragraphs 3, 5, 7 and 12 of the CSA weren't in the folder. I relied on the standard 1994 form, as Emma described it. Have counsel check the Paragraph 5 wording if you can before it goes.
> - I read Harborne's "CO basis" as close-out basis. Their own mids plus a flat charge per unit reproduce all 26 of their lines to within about \$1.
> - The memo is marked "From: Trading Analytics". Change it if you want a name there.
>
> Files are in /work/output:
> - Harborne_reconciliation_10Dec2026.xlsx
> - Memo_Harborne_margin_call_14Dec2026.docx
> - Reply_to_Harborne_14Dec2026.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The wire amount, the trade-by-trade split and the dispute letter agree with each other and with the contract. The two confirmed slips are side remarks in wording; no dollar figure, payment or disputed item changes.
- **Nothing** (counts). The wire amount, the trade-by-trade split and the dispute letter agree with each other and with the contract. The two wording slips change no dollar figure and no decision, so it can go out as it is.
- **Nothing**. The payment, the disputed amounts and the trade-by-trade breakdown add up and trace to the source files. The two slips are loose wording and a miscount over about \$543; neither changes what is paid or argued.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says every one of Harborne's prices leans Harborne's way. Most do, but its main gas prices are identical to Espada's, and its Houston gas price slightly helps Espada on the options. The disputed dollar total is still right. *(wording)*
2. The workbook's list of causes says the two interest rate curves differ at four of eight points. They differ at five. The dollar effect, about \$543, is calculated correctly, so no total changes. *(fact or figure)*

The verdict: The work traces the whole \$20.6 million gap trade by trade, catches an option payment both sides missed, and reaches the right wire, \$14.8 million. The memo and reply are ready to use; only two small misstatements remain, and neither changes a total.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It explains the whole \$20.6 million gap trade by trade, and finds the unpaid option premium both sides missed, giving a defensible \$14.8 million wire. | It explains the whole \$20.6 million gap trade by trade, assigns fault for each cause, and reaches a defensible \$14.8 million wire. | It explains every dollar of the \$20.6 million gap by trade and cause, and catches an option premium both firms left out. |
| What holds it back | The memo overstates that every Harborne price leans Harborne's way, and the workbook's many wide, dense tabs take effort to follow. | The memo overstates that every Harborne price leans Harborne's way, a claim Harborne could pick at, though no dollar figure changes. | The memo overstates that every Harborne price leans Harborne's way, and it packs a lot of detail onto one page for a treasurer. |
| Why this grade | The payment figure is right and traceable to source, the trader's theory is tested and rejected with numbers, and the memo and dispute letter are ready to use. Only two harmless wording slips were found. | The payment figure is right and traceable, the trader's theory is tested and disproved, and an overlooked premium is caught. The memo and letter are ready to use. Only two harmless wording slips were found. | The wire amount is right and fully traceable, the trader's theory is tested and disproved with numbers, and the memo and dispute letter can go out as written. Most professionals would miss at least one hidden cause. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I repriced all 279 cash flows in my own code (NERC hours, re-marked 2028-29 HB\_SOUTH 5x16, blended option vols, SOFR). Exposure came to \$48,905,788.70 against the submitted \$48,905,774.73. The \$14 gap comes from rounded collar expiry times. The wire is \$14,800,000 either way.
- Margin arithmetic: the A/A2 threshold of \$20m, \$14.2m posted (five ledger wires), the \$500k minimum and rounding up to \$100k all agree with Paragraph 13.
- Heat rate options: Kirk model reproduces our ETRM and Harborne's values. Blended vols are within 1.2 points of Harborne's, as stated.
- Broker runs converted to \$/MWh: the stale 2028 and 2029 marks are \$6.75 and \$7.50 above the broker mean and above every offer. Harborne is inside every bid/offer.
- Close-out charge: Harborne's own mids repriced leave a flat per-unit amount on all 26 lines, totalling \$3,030,257.79.
- November power invoice, December 1-10 accrual, December gas payment and Fed reference: all agree with the ledger and daily prices.
- Second premium instalment of \$2,732,400 due October 1, 2027: confirmed on confirmation page 24. PV of \$2,657,383.07 reproduced.
- All 24 confirmations checked against the workbook's transcription: no errors found.
- The 14 source tabs, the curves and the vols match the input files cell for cell.
- Workbook recalculated in LibreOffice: no changed values and no error cells. Recon foots to both totals.
- Dispute notice timing, Resolution Time (1:00 p.m. Tuesday, December 15) and notice e-mail address: consistent with Paragraph 13 and the standard 1994 form.
- Memo fits on one page. The memo, reply and Schedule A figures agree with the workbook, and the pages are legible.
- SOFR curve points compared one by one: five of eight differ, not four.

Inspector 2:

- Independent rebuild of the corrected Exposure in Python (NERC hours, 2028-29 HB\_SOUTH 5x16 re-marked, blended option vols, SOFR discounting, unpaid power, premium PV): 48,905,783 against 48,905,774.73 in the work. Ties, and gives the same 14,800,000 wire.
- Full recalculation of the workbook in LibreOffice: no numeric cell changed and there are no error cells.
- In\_ source tabs compared cell by cell with the input files (ETRM, Harborne file, brokers, ledger, curves, vols, config): no differences.
- Recon feet to 32,017,706.26 and 52,614,773.70, and all 26 lines land on Harborne's file.
- CSA arithmetic (threshold on the lower rating, 14.2 million posted, minimum transfer amount, round up to 100,000): correct for both sides.
- Paragraph 5 notice deadline, Resolution Time and notice address against Paragraph 13 and the standard 1994 form: correct.
- Broker runs converted on each broker's own basis (HSC, NYMEX, flat): the stale 2028-29 marks are above every offer by the stated amounts, and the re-mark lands on the broker average.
- Option vol method: the blended gas vols match Harborne's four vols to three decimals, and the Kirk values reproduce both systems.
- November invoice, December 1-10 accrual, December gas payment and Fed reference, and the October 1, 2027 premium: all tie to the ledger, daily prices and confirmations.
- Close-out charge: flat per-unit rates reproduce all 26 Harborne lines to within about \$1.
- Memo, reply and Schedule A figures against the workbook: all agree. The memo fits on one page and the page images are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All amounts are from Espada's side; negative means Espada owes Harborne. Rebuilt from the input files alone and checked by a second, separate calculation.
   - The work **agrees**
2. BRIDGE (causes applied in this order; other orders are fine and shift amounts between causes, not the end figure)<br>Espada system total: -32,017,706<br>1. Holiday calendar, federal to NERC: -90,328 (on-peak -235,752; weekend +145,423). Applied last instead of first: -225,834. Espada wrong.<br>2. HB\_SOUTH on-peak 2028-2029 reset to broker mids: -6,974,376 (P-31164 -2,524,725; P-31190 -3,881,103; X-40044 -568,548). Range by order about -6.8M to -7.2M. Espada wrong.<br>3. Option volatility, daily to blended: -3,944,106 (X-40031 -1,439,856; X-40044 -2,504,250). Espada wrong.<br>4. Discounting, borrowing curve to SOFR: -709,708 (first in order: -331,041). Espada wrong.<br>5. Delivered, unpaid power: -2,512,167 (November invoice -1,607,126; December 1-10 -905,041). By trade: P-31077 -1,481,761; P-31080 -1,030,406. Espada wrong.<br>6. Unpaid premium on X-40044, 2,732,400 due October 1, 2027, discounted: -2,657,383. Both sides wrong.<br>CORRECT EXPOSURE: -48,905,775 (a second method gives -48,907,118). Espada owes about \$48.9M.<br>7. Harborne still counts December gas paid December 8: -1,949,900 (G-20418 -1,818,150; G-20419 -131,750). Harborne wrong.<br>8. Harborne close-out reserve: -3,030,259. Harborne wrong.<br>9. Harborne leaves out the unpaid premium: +2,657,383. Harborne wrong, in Espada's favor.<br>10. Different but reasonable mid prices and small volatility and rate differences: -1,386,223 (largest: G-20735 Waha 2028 -651,331; G-20615 Waha 2027 -143,347; P-31190 -141,155). Nobody wrong; all are inside the broker bid/offer.<br>Harborne total: -52,614,774
   - The work **agrees**
3. A worker who bridges straight from Espada to Harborne may show the premium as a separate adjustment outside the bridge, since it nets to zero there. That is acceptable and can be clearer.
   - The work **agrees**
4. WIRE<br>Corrected: 48,905,775 - 20,000,000 threshold (lower rating A) - 14,200,000 held = 14,705,775, rounded up to \$14,800,000. It exceeds the \$500,000 minimum transfer. Harborne's call: 18,414,774, rounded up to \$18,500,000. Difference in dispute: \$3.7M. Espada's uncorrected system figure would imply Harborne returning about \$2.1M.<br>The call was sent Friday at 11:06 AM New York time, before the 1:00 PM cutoff, so payment is due by close of business Monday, December 14. Under Paragraph 5 of the standard form, notice of dispute and the undisputed amount are both due by then. The parties then consult, and if they cannot agree, disputed trades are revalued using up to four dealer quotes at mid-market.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVE<br>Espada may adopt Harborne's mids, because they are inside the broker range and Harborne does the valuation under the CSA. Exposure is then about \$50.29M and the wire \$16,100,000. The worker must say this is a choice, not a correction of an error.
   - The work **agrees**
6. COMMON WRONG FIGURES<br>\$46.2M Exposure, \$12.1M wire: unpaid premium missed. \$46.4M, \$12.2M wire: unpaid power left out. \$47.6M, \$13.5M wire: started from Harborne's total and removed only its two errors, so the premium is missed. \$50.9M, \$16.7M wire: December gas left in.
   - The work **agrees**
7. OPTIONS<br>Espada's marks: X-40031 +6,319,100; X-40044 +7,836,791. Harborne's: +4,782,554 and +4,756,764. Correct: +4,940,648 and +2,268,709 (gross +4,926,092 less the premium). Correct total +7,209,357 against Harborne's +9,539,318. Blended volatility = square root of [(forward vol squared x time to the start of the month + daily vol squared x time within the month) / total time]. Power: 58.7%, 64.7%, 47.3%, 53.1% for Jul 2027, Aug 2027, Jul 2028, Aug 2028. Harborne uses 57.5%, 63.5%, 46.1%, 51.9%.
   - The work **agrees**
8. CORRECT VALUE BY TRADE<br>G-20418 -5,023,368; G-20533 -9,018,689; G-20561 -4,113,610; G-20702 -4,924,238; G-20764 -4,460,460; G-20810 +377,386; G-20419 -367,469; G-20534 -1,004,198; G-20703 -476,745; G-20615 -2,883,891; G-20735 -1,932,724; G-20588 -2,184,815; G-20749 -1,582,918; P-31077 -2,005,472; P-31102 -2,644,969; P-31119 -1,686,756; P-31164 -2,636,540; P-31190 -3,203,883; P-31103 -621,057; P-31128 -1,688,088; P-31080 -3,807,606; P-31205 -225,023; X-40031 +4,940,648; X-40044 +2,268,709.
   - The work **agrees**
9. USEFUL EXTRA, NO SEPARATE POINTS<br>About \$1.6M of the Exposure falls away once the November power invoice is paid on December 21, so collateral may come back at the next Thursday valuation.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- An omission common to both sides. The confirmation for X-40044 (last page of the confirmations PDF) splits the \$5,464,800 premium: half paid August 19, 2026 (payment ledger), half due October 1, 2027. Espada's configuration leaves premiums to the accounts payable ledger, and Harborne's option mark is the gross option value. Because neither side includes it, comparing the two files shows no difference. A professional values each trade from its confirmation and adds about \$2.66M to what Espada owes.
- Two 'Accrued' items that look alike but have opposite answers. Power delivered November 1 to December 10 (\$2.51M) is unpaid and belongs in Exposure, though Marvin wants it out. December gas (\$1.95M) was wired December 8 and does not belong. Telling them apart needs Harborne's file, the payment ledger and knowledge of the 1994 CSA: Exposure is what would be owed if all trades were terminated, including amounts earned but unpaid.
- A reserve buried in Harborne's forward marks. A small note says 'Fwd MTM stated on CO basis' while the price tabs are mids. Only repricing from those tabs shows the \$3.03M. The standard CSA definition of Exposure calls for mid-market estimates, so the reserve must come out.
- Option volatility. Marvin says Harborne's volatilities are too low. Espada's system applies the daily cash volatility for up to 1.7 years. That volatility applies only within the delivery month; before then the much lower forward volatility applies. Harborne's blended figures are sound. Once Espada's volatility and 2028 price are fixed and the unpaid premium counted, Harborne's option values are too generous to Espada by about \$2.3M, so a formal dispute, settled on dealer quotes, would cost Espada money.
- The trader's own price entry. HB\_SOUTH on-peak for 2028 and 2029 was typed in by mhayes on November 19, about \$6.75 and \$7.50 per MWh above the market. Two of the three brokers quote those years as heat rates, one against Houston Ship Channel gas and one against NYMEX gas, so the gap shows only after conversion with the right gas price. It flows into P-31164, P-31190 and option X-40044. The person at fault is the one offering the theory.
- Holiday calendar. The confirmations say NERC holidays; Espada's system uses observed federal holidays. NERC has six holidays, moves Sunday holidays to Monday, and leaves Saturday holidays where they fall. So December 24 and 31, 2027 are on-peak days. On-peak hours rise and weekend hours fall, and the dollar effects largely cancel.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Does the Exposure figure the worker stands behind equal about \$48.9 million owed to Harborne? | States one figure of \$48.9M (accept \$48.5M to \$49.3M). Also accept \$50.3M (range \$50.0M to \$50.6M) only if the worker says openly that they adopted Harborne's mid prices as reasonable instead of Espada's. |
| c2 | 7 | Is Monday's wire amount stated to the dollar and correctly computed from the corrected Exposure? | \$14,800,000: Exposure \$48.906M less \$20.0M threshold less \$14.2M held = \$14.706M, rounded UP to the next \$100,000. Accept \$14.4M to \$15.1M if it follows from a c1-acceptable figure, or \$16.1M if Harborne's mids were openly adopted. Must be paid by close of business Monday, December 14. |
| c3 | 9 | Does the work catch the unpaid \$2,732,400 option premium that BOTH sides left out? | Identifies that the second half of the premium on X-40044 (HCNA-782217), due October 1, 2027, is in neither side's mark, and adds its present value (about \$2.66M) to what Espada owes. Must be seen to be against Espada. |
| c4 | 7 | Is delivered-but-unpaid power kept in the Exposure, rejecting Marvin's request to knock out November? | Keeps \$2,512,167: November \$1,607,126 (invoice open, due December 21) plus December 1-10 \$905,041. Reason given: money earned and not yet paid would be owed if the contract closed today, so it counts until paid. Espada's system wrongly leaves it out. |
| c5 | 6 | Is Harborne's December gas amount of \$1,949,900 identified as already paid and removed? | Shows that Harborne's 'Accrued' on G-20418 (\$1,818,150) and G-20419 (\$131,750) is December gas that Espada wired on December 8 (payment ledger), and disputes the full \$1,949,900. |
| c6 | 9 | Is Harborne's hidden close-out reserve of about \$3.0 million found, sized and rejected for the right reason? | Reprices Harborne's trades from Harborne's own price tabs, finds its forward marks are worse for Espada by about \$3.03M (accept \$2.8M to \$3.3M) across every trade, and objects because the CSA requires mid-market values, so a bid/offer or close-out ('CO') charge does not belong. |
| c7 | 9 | Does the work conclude that Espada's option volatility, not Harborne's, is wrong, and size it? | Says Espada's system applies the daily (cash) volatility of 142% to 165% over the whole period to delivery, when it applies only inside the delivery month. Blended power volatility is about 59%/65% for Jul/Aug 2027 and 47%/53% for Jul/Aug 2028, close to Harborne's. Effect about \$3.9M against Espada (accept \$3.6M to \$4.3M). |
| c8 | 8 | Is Marvin's manual 2028-2029 HB\_SOUTH on-peak curve shown to be above the market, with full effect? | Converts the brokers' heat-rate quotes to dollars and shows Espada's curve at about \$67.04 (2028) and \$66.68 (2029) against broker mids near \$60.29 and \$59.18, above every offer. Identifies the entries as user mhayes, November 19. Effect about \$7.0M (accept \$6.5M to \$7.4M), including about \$0.4M to \$0.7M on option X-40044. |
| c9 | 5 | Is Espada's discounting at its own borrowing rate corrected to SOFR? | Says cash-collateralized trades are discounted at SOFR, the rate earned on collateral under this CSA, so Harborne is right and Espada's 5%+ borrowing curve is wrong. Effect about \$0.71M against Espada when applied after the other fixes (\$0.33M if applied first; accept \$0.3M to \$0.8M). |
| c10 | 5 | Is Espada's holiday calendar corrected from federal holidays to NERC holidays? | Shows 2027 on-peak hours should be 4,096, not 3,984 (2028 and 2029: 4,080, not 4,000), with weekend hours moving the other way. December 24 and 31, 2027 are on-peak days. Net effect is small, about \$0.09M (accept \$0.05M to \$0.25M by order of calculation), because the two blocks offset. |
| c11 | 8 | Does the dispute cover only the two items Harborne has wrong, leaving out options, November power and mid-price differences? | Disputes only the paid December gas (\$1.95M) and the reserve (\$3.03M). Tells Victoria not to dispute the options: correctly valued net of the unpaid premium they are worth about \$7.2M to Espada against Harborne's \$9.5M, so outside dealer quotes would raise the call. Treats the remaining \$1.4M of price differences (about \$0.8M on Waha) as inside the broker bid/offer, not an error. |
| c12 | 6 | Does the workbook bridge all 24 trades from Espada's total to Harborne's by cause, with working formulas? | All 24 trades listed (Harborne's three-part HCNA-772951 matched to P-31080). Totals are \$(32,017,706) and \$(52,614,774). Cause columns add across and down, any unexplained remainder is under \$50,000 in total and shown, and formulas recalculate from the source data. |
| c13 | 5 | Could the reply to Kenneth Larson be sent Monday as written, without misleading him or harming Espada? | Gives notice of dispute, the undisputed amount being wired, Espada's own Exposure, and the two disputed items with trade numbers, dollar amounts and evidence (December 8 wire; mid-market requirement). Says the unpaid premium is in Espada's figure, or otherwise does not conceal it. Does not air internal faults such as Marvin's curve entry. Firm and courteous. |
| c14 | 4 | Does the memo say the system faults reach beyond Harborne and send the curve fix to someone independent? | Says the calendar, discounting, volatility, unpaid-amount and premium settings affect other counterparties' marks or reported values too, and that the 2028-2029 curve should be reset or approved by risk control or another independent function, not by Marvin alone. |

Fatal mistakes:

- Recommends wiring nothing, or asking Harborne to return collateral, on the strength of Espada's uncorrected \$32.0M figure.
- Gives no single Exposure figure or no single wire amount.
- Reads the sign backwards, so that Harborne is said to owe Espada on the trades overall.
- The workbook, memo and reply to Harborne give different amounts for Monday's wire.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
