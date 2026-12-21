# Compile the February counterparty exposure file

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › everyday assignment for O\*NET task 21621

> **O\*NET task:** Gather risk-related data from internal or external resources.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Gather month-end receivables, contract, price, insurance, collateral and credit-score data for a coffee importer and assemble it into one reconciled counterparty exposure workbook. |
|:---|:---|
| Employer (invented) | Harrisburg Coffee Merchants, LP, Houston, TX |
| To hand over | Excel workbook (five tabs, live formulas) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **5 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 8 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Graciela Foster, Director of Risk <g.foster@harrisburggreencoffee.com>  
> **To:** Fatima Jimenez, Risk Analyst <f.jimenez@harrisburggreencoffee.com>  
> **Cc:** Olga Freeman, Chief Financial Officer <o.freeman@harrisburggreencoffee.com>  
> **Date:** Tuesday, March 3, 2026, 8:42 AM  
> **Subject:** February counterparty exposure file, as of February 27
>
> Dear Fatima,
>
> Please prepare the month-end counterparty exposure file as of Friday, February 27, 2026. Olga will take it to the Credit Committee on March 12, and I should like to have it by noon this Friday, March 6, so that I can review it first.
>
> All of the source data is in. The following are attached:
>
> - Shirley's ERP extract, with the counterparty master, receivables, releases not invoiced, supplier advances and ledger balances
> - the CTRM export of open physical contracts
> - the Tremont Softs closing sheet for February 27
> - Corvane's current schedule of buyer limits
> - Floyd's collateral register
> - the Northfield credit monitor, downloaded yesterday
> - procedure CR-07
> - the January file as issued on February 5
>
> Please hand over one Excel workbook (.xlsx) with the same five tabs and columns as the January file: Exposure, Limits, Contract_Value, Reconciliation and Exceptions. January's closing net exposures should be carried into the prior month column on the Limits tab.
>
> January was issued as values only. For February, please leave the calculations as working formulas, with the source data held in the workbook, since Olga's staff wish to trace figures back to the extracts.
>
> Arabica fell nearly 45 cents on the May contract between the two month-ends, so the Committee will look closely at the contract replacement values on our fixed-price sales.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Graciela Foster  
> Director of Risk  
> Harrisburg Coffee Merchants, LP  
> Houston, Texas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-07\_exposure\_file\_procedure.docx](inputs/CR-07_exposure_file_procedure.docx) · Word document, 38 KB
- [CTRM\_open\_contracts\_2026-02-27.csv](inputs/CTRM_open_contracts_2026-02-27.csv) · CSV table, 19 KB
- [Collateral\_register\_2026-02.xlsx](inputs/Collateral_register_2026-02.xlsx) · Excel workbook, 7 KB
- [Corvane\_buyer\_limit\_schedule\_2026-02-27.pdf](inputs/Corvane_buyer_limit_schedule_2026-02-27.pdf) · PDF, 5 KB
- [ERP\_extract\_2026-02-27.xlsx](inputs/ERP_extract_2026-02-27.xlsx) · Excel workbook, 25 KB
- [Exposure\_file\_2026-01-30\_issued.xlsx](inputs/Exposure_file_2026-01-30_issued.xlsx) · Excel workbook, 34 KB
- [Northfield\_portfolio\_monitor\_2026-03-02.csv](inputs/Northfield_portfolio_monitor_2026-03-02.csv) · CSV table, 3 KB
- [Tremont\_Softs\_closing\_sheet\_2026-02-27.pdf](inputs/Tremont_Softs_closing_sheet_2026-02-27.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Exposure\_file\_2026-02-27\_draft.xlsx](output/Exposure_file_2026-02-27_draft.xlsx) · Excel workbook, 178 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Graciela,
>
> The February counterparty exposure file is ready for your review. It has January's five tabs and columns, in working formulas, with the source data on tabs behind them. A/R, releases, supplier advances and open bags all tie with no unexplained differences. The file is marked as a draft.
>
> Net exposure is \$10.01 million, up \$1.36 million from January.
>
> | Obligor | Status | Net | Limit | Used | Main cause |
> |---|---|---|---|---|---|
> | Kestrel & Vane | OVER LIMIT | \$331,492 | \$250,000 | 132.6% | Filed Chapter 11 on February 18 |
> | Amherst Street | OVER LIMIT | \$253,959 | \$200,000 | 127.0% | Corvane application pending, so no cover |
> | Copper Kettle | OVER LIMIT | \$533,796 | \$500,000 | 106.8% | \$250,000 L/C expired February 15 |
> | Riverbend | WATCH | \$481,999 | \$500,000 | 96.4% | Balance above insurer limit |
> | Boa Colheita | WATCH | \$1,175,000 | \$1,250,000 | 94.0% | New \$500,000 advance |
> | Prairie Wind | WATCH | \$917,918 | \$1,000,000 | 91.8% | Balance above insurer limit |
>
> Wexford is still within its limit at 86%, but it is our largest net exposure. It rose from \$0.47 million to \$1.51 million, and none of it is insured.
>
> **Contract values:** Our fixed-price sales are now worth \$2.41 million to us against current market prices, up from \$1.22 million. The lower market added \$1.47 million, and deliveries took off \$0.33 million. This value is not insured. The new Contract_Move tab shows it by customer.
>
> **Before the Committee meets**
> - **Corvane report, due March 10:** The policy requires us to report buyer invoices more than 60 days past due. These are Pinewood (\$57,709) and Halvorsen (\$3,413). Riverbend's \$3,713 storage charge may also need reporting.
> - **Kestrel & Vane:** We released \$138,203 of coffee on the day of the petition, nine days after Corvane withdrew cover. I suggest asking counsel promptly about reclamation and priority claims, as those deadlines are short.
> - **Las Brumas:** We paid a \$160,000 advance on February 11, after its limit review had lapsed on January 31.
>
> The Exceptions tab lists all 25 items. The Notes tab lists four more that will become exceptions by March 12.
>
> **Please confirm**
> 1. Will Corvane honor cover on Kestrel & Vane releases made before February 9? I counted \$493,421 under note 3 of its schedule. Without it, net would be \$824,913.
> 2. Should Larkspur's cover count while Corvane still lists its former name? I counted \$284,197, as in January. Without it, Larkspur would still be within its limit at 76.7%.
> 3. Has Copper Kettle's L/C been extended? The register still shows it as held, but I gave it no value. A valid extension would bring net down to \$283,796, within the limit.
>
> The file is `output/Exposure_file_2026-02-27_draft.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures follow the company's procedure, agree with the ledger and contract records, and trace back through working formulas. Warnings are listed, and the few judgment calls are clearly flagged for the director's own review.
- **Nothing** (counts). All 107 contract values recompute correctly, totals agree to the ledger, formulas are live, and every required warning I checked is listed. The few judgement calls are clearly flagged for the Director's own review.
- **Nothing**. The figures match the source files, all 107 contract values recalculate correctly, and totals agree with the ledger. The procedure was followed, formulas work, and the judgment calls are clearly flagged for the director's review.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is sound and ready for review. Its exposures, limit breaches and contract values hold up against the source files, it ties to the ledger, its formulas work, and the exceptions list is complete. No mistakes were found.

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
| What it does best | Every figure traces by live formula to the source data, ties to the ledger, and handles the tricky insurance and collateral cases correctly. | Every exposure figure traces by live formula to the source extracts, ties to the ledger, and handles the insurance and collateral traps correctly. | Every exposure figure traces by live formula to the source data, ties to the ledger, and handles withdrawn cover and expired collateral correctly. |
| What holds it back | The exceptions list does not grow by itself, and the many supporting tabs make the workbook heavy to navigate. | The exceptions list is fixed, so a new exception needs a manual row, and the extra tabs make the workbook heavier to review. | The exceptions list is fixed, so new exceptions need adding by hand, and the widest tab is unreadably small when printed. |
| Why this grade | It follows the January layout and written procedure and reconciles fully. It catches the expired bank guarantee, withdrawn insurance and bankrupt customer. It also explains the coffee price effect the Committee will ask about, which most analysts would leave out. | It follows the procedure closely, balances to the ledger, and catches the expired letter of credit, withdrawn insurance and renamed buyer. It also explains the contract value rise the Committee will ask about. Few analysts would deliver this much. | The workbook matches January's layout, calculates correctly, balances to the ledger and catches the awkward cases, such as the bankrupt customer's lost insurance. It also explains the contract value rise the Committee will ask about. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The contract values I recalculated match, the ledger ties, and the exceptions are complete. The loose wording on Kestrel & Vane is only in the cover message; the workbook gives the right cause and the figures are unaffected.
- **Nothing** (the middle answer). The figures tie to the ledger and contract records, and my recalculation of contract values matched. The message's loose wording on Kestrel & Vane changes no number, and the workbook itself gives the right cause.
- **Nothing**. The workbook follows the procedure, ties to the ledgers and states the limit breaches correctly. The loose cause given for Kestrel & Vane is only in the covering message; the workbook's exceptions list explains it properly.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword the Kestrel & Vane cause in the message's table to say \$138,203 of coffee released after insurance was withdrawn, plus higher contract values, after checking against the workbook.
- **5 minutes** (counts). In the message's table, replace the bankruptcy as Kestrel & Vane's main cause with the \$138,203 uninsured coffee release plus higher contract values, after checking both against the workbook.
- **8 minutes**. In the message's table, replace the bankruptcy filing as Kestrel & Vane's cause with \$138,203 of coffee released uninsured plus higher contract values, after checking both against the workbook.

### Confirmed mistakes

Mistakes that matter:

1. The message's table blames Kestrel & Vane's limit breach on its bankruptcy filing. The filing does not enter the calculation. The breach comes from \$138,203 of coffee released after insurance was withdrawn, on top of higher contract values. *(reasoning or advice)*

The verdict: The workbook is accurate, traceable and complete: exposures, limit breaches, ledger tie-outs and exceptions all check against the source files. The one fault is in the covering message, which blames one customer's breach on its bankruptcy instead of an uninsured release of coffee.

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
| What it does best | Every exposure figure runs on live formulas back to the source extracts, ties to the ledger, and handles the insurance and collateral traps correctly. | Every exposure traces by live formula to the source data, ties to the ledger, and handles the insurance and collateral traps correctly. | Gets the hard calls right on withdrawn cover, the expired letter of credit and excluded charges, in fully traceable live formulas that tie to the ledger. |
| What holds it back | The message's summary table names the bankruptcy filing as the cause of Kestrel & Vane's breach, when an uninsured release and higher contract values caused it. | The cover message gives the bankruptcy filing as the cause of Kestrel & Vane's breach, when an uninsured release and higher contract values drove it. | The message's table attributes Kestrel & Vane's limit breach to its bankruptcy filing, when uninsured coffee released after cover ended and higher contract values caused it. |
| Why this grade | The workbook matches January's layout, ties out and can be traced. It catches the expired letter of credit, withdrawn cover and looming deadlines. The one mislabelled cause sits in the message, and the workbook itself explains the breach correctly. | The workbook follows the procedure, ties out fully, and catches the expired letter of credit, withdrawn insurance and pending cover. One mislabelled cause in the message is easily fixed, and the workbook itself explains it correctly. | The workbook follows January's layout, calculates live from the source data, ties out fully and catches the traps. One cause is mislabelled in the message, but the workbook states it correctly and no figure changes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 107 open contracts from the CTRM export, Tremont settlements and differentials: every replacement value agrees to within 2 cents
- Recomputed netted and un-netted contract exposure for all 37 counterparties: all agree
- Compared every ERP, CTRM, collateral, Northfield and January source cell with the Src\_ tabs: no differences beyond rounding in the last decimal; the Tremont and Corvane entries agree with the PDFs
- Checked ageing, insurable balance, Corvane notes 1-4, the Kestrel & Vane cut-off at February 9, and expired or uncountable collateral by hand: correct
- Tied A/R to GL 1200+1205, releases to 1215, advances to 1310, and purchase and sale bags to the CTRM totals: zero differences
- Checked January to February continuity: contract prices, rolled differentials, fix levels and bags delivered against invoices and releases all agree
- Checked limits, groups, statuses, prior month column and review dates: correct, total net 10,014,586.66 against 8,650,262.46
- Worked through each CR-07 section 4 exception category against the sources: the 25 listed items are supported and I found no clear omission
- Read the formulas on the five main tabs, Checks and Contract\_Move: live, correctly ranged, all checks read OK
- Checked the message figures (what-if nets, 76.7%, 283,796, the 2.41M/1.22M movement, the March 10 report date): correct, except the stated cause for Kestrel & Vane
- Viewed rendered pages for Exposure, Limits, Reconciliation, Exceptions, Notes, Checks and Contract\_Move: no overlaps or cut-off text on the pages legible at that size

Inspector 2:

- Revalued all 107 open contracts from the CTRM export and Tremont sheet: every replacement value agrees to the cent (total 366,326.59)
- Rebuilt ageing, insurable balance, insured amount, collateral, gross and net exposure for all 37 counterparties: all agree, net total 10,014,586.66
- Checked limits, groups, utilization, status and prior month column against the ERP master and January file: all agree
- Compared every Src\_ tab cell by cell with the ERP, CTRM, collateral, Northfield and January files, and the typed Tremont and Corvane tabs with the PDFs: no errors
- Recalculated the workbook in LibreOffice: no differences from stored values and no formula errors
- Tied A/R, releases, advances and open bags to the GL and CTRM totals: zero differences
- Matched February releases to the fall in open sales bags since January, contract by contract: all agree, and roll restatements of price and differential are consistent
- Re-derived the CR-07 section 4 exceptions: the 25 listed items and the four upcoming items are supported; Amherst's pending application is left out with the reason stated in Notes
- Checked the figures in message.md, including the what-if figures for Kestrel, Larkspur and Copper Kettle: all agree; one stated cause does not hold
- Looked at the page images: no clipped or unreadable content that affects use

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Portfolio totals at 27 Feb 2026 across 37 external counterparties: A/R net 13,573,666.28; released not invoiced 809,236.34; supplier advances 4,050,000.00; contract replacement exposure about 2,238,511; gross exposure about 20,681,030 (Mesa Alta's -9,616.55 net credit floored at zero); insured about 9,584,292; collateral applied about 1,082,152; net exposure about 10,014,587 (January file: 8,650,262).
   - The work **agrees**
2. Contract values: 107 open contracts (41 purchases, 46,755 bags; 66 sales, 52,590 bags). Positive values total about 2,475,059 and negative about -2,108,732, using terminal month settlement plus FOB or EXD HOU differential by contract basis; fixed and unfixed bags of PTBF contracts are valued separately; robusta in USD/MT.
   - The work **agrees**
3. Over limit: Copper Kettle net 533,796 vs 500,000 (106.8%), its 250,000 standby L/C having expired 15 Feb 2026 so no value is taken; Kestrel & Vane net 331,492 vs 250,000 (132.6%); Amherst Street net 253,959 vs 200,000 (127.0%), its insurance application being only pending.
   - The work **agrees**
4. Watch (90% to 100%): Prairie Wind net 917,918 vs 1,000,000 (91.8%); Riverbend net 481,999 vs 500,000 (96.4%); Boa Colheita net 1,175,000 vs 1,250,000 (94.0%). Group limits are within: G01 965,793 of 1,500,000; G02 47,773 of 500,000; G03 783,534 of 1,000,000.
   - The work **agrees**
5. Kestrel & Vane insured amount is 493,421: 90% of 548,246 of coffee invoices released before the 9 Feb 2026 withdrawal (limit then 600,000). The 18 Feb release and the storage recharges (17,055) are uninsured. Its Chapter 11 petition of 18 Feb 2026 is an exception.
   - The work **agrees**
6. Larkspur is insured under its former name, Larkspur Coffee Holdings LLC (limit 400,000, insured 284,197). Wexford, Mesa Alta, Cedar Row and Amherst Street have no cover. Wexford is the largest net exposure at 1,510,264 (86.3% of limit); its 2,000,000 parent guarantee carries no value.
   - The work **agrees**
7. Tie-out: A/R in scope 13,573,666.28 + affiliate HCM Warehouse 82,822.64 + sundry C-9000 3,817.90 = 13,660,306.82 = GL 1200 (14,021,856.82) + GL 1205 (-361,550.00). Releases equal GL 1215, advances equal GL 1310, open bags equal the CTRM totals; no differences.
   - The work **agrees**
8. Other exceptions: receivables over 60 days IN41244 Pinewood 57,709.15 (96 days), IN41223 Halvorsen 3,412.50 (82), SC2274 Riverbend 3,712.50 (74); advances past liquidation AD0409 Alto Canon 210,000 and AD0398 Norte Verde 87,500; Merrimac L/C 500,000 expires 10 Apr 2026; stale reports Sandhill and Las Brumas, none for Valle Escondido; limit reviews overdue for Sandhill and Las Brumas; insurer changes for Halvorsen and Kestrel; Pinewood tax lien; S25-0278 Riverbend 275 bags open past a December shipment period.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
