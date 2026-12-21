# Decide which delinquent auto loans to write off

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Loan Officers](../README.md) › demanding assignment for O\*NET task 21646

> **O\*NET task:** Review accounts to determine write-offs for collection agencies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review 112 delinquent auto loan accounts, decide which to write off and which may go to collection agencies, and recommend the list to a committee. |
|:---|:---|
| Employer (invented) | Quimby Motor Credit, finance arm of Quimby Automotive Group, San Jose, CA |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 22, 26, 26) |
| Left for a person after the AI | **45 minutes**, so 97.1% of a person's time is saved (three judges: 40 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Chapman, Recovery Manager, Quimby Motor Credit  
> **Date:** Monday, September 14, 2026  
> **Subject:** September charge-off list and agency placements
>
> The Charge-Off Committee meets Thursday, September 24, and Kavita Watkins wants our package ahead of it. Please take the September list from start to finish. There are 98 open accounts and 14 older ones that came back from their first agency.
>
> For every account I need to know:
>
> - whether we charge it off at September 30, and the dollar amount
> - whether it goes to a collection agency, which one, and how much we place
> - if it doesn't go, why not, and who does what next
>
> We have three agencies this year: Bayshore, Pacheco Pass and Santa Lucia. Decide the split between them.
>
> Please give me two things by end of day Wednesday the 16th:
>
> 1. **An Excel workbook.** One sheet with all 112 accounts, showing the decision, policy code, amounts, agency and reason for each. One placement tab per agency, in the Exhibit A layout, ready to send once the Committee approves. One summary sheet with totals that tie to the account sheet.
> 2. **A Word memo, two pages at most,** from me to Kavita for the Committee. Say what we are asking them to approve, what needs her own signature, how you split the placements and why, and anything that somebody has to act on. She will read the memo before she opens the workbook, so it has to stand on its own.
>
> Harold Mensah's email about the September number is in the folder. Answer his question in the memo. He will be in the room.
>
> What you have:
>
> - the candidate list, with second placements and product refunds on their own tabs
> - payment history for the 98 open accounts and account notes for all 112, through September 11
> - Lars's repossession and remarketing log, including the notice letter mail log and this Thursday's auction run
> - file copies of our notice letters
> - the September 8 bankruptcy, deceased and military scrub
> - policy CR-12
> - the agency terms and the agency performance file
>
> Customer names are suppressed in all of it. Use account numbers and customer IDs.
>
> Denise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Agency\_Performance\_Q2\_2026.xlsx](inputs/Agency_Performance_Q2_2026.xlsx) · Excel workbook, 14 KB
- [Agency\_Terms\_2026.pdf](inputs/Agency_Terms_2026.pdf) · PDF, 7 KB
- [CR-12\_ChargeOff\_and\_Placement\_Policy.docx](inputs/CR-12_ChargeOff_and_Placement_Policy.docx) · Word document, 39 KB
- [ChargeOff\_Candidates\_Sep2026.xlsx](inputs/ChargeOff_Candidates_Sep2026.xlsx) · Excel workbook, 29 KB
- [Notice\_Letters\_QMC-214\_file\_copies.pdf](inputs/Notice_Letters_QMC-214_file_copies.pdf) · PDF, 9 KB
- [Repo\_Remarketing\_Log.xlsx](inputs/Repo_Remarketing_Log.xlsx) · Excel workbook, 20 KB
- [Scrub\_Results\_090826.xlsx](inputs/Scrub_Results_090826.xlsx) · Excel workbook, 9 KB
- [September\_charge-off\_number.eml](inputs/September_charge-off_number.eml) · email, 1 KB
- [account\_notes\_091126.csv](inputs/account_notes_091126.csv) · CSV table, 85 KB
- [payment\_history\_091126.csv](inputs/payment_history_091126.csv) · CSV table, 219 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [September\_2026\_ChargeOff\_Memo.docx](output/September_2026_ChargeOff_Memo.docx) · Word document, 40 KB
- [September\_2026\_ChargeOff\_Workbook.xlsx](output/September_2026_ChargeOff_Workbook.xlsx) · Excel workbook, 73 KB

September\_2026\_ChargeOff\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="September_2026_ChargeOff_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="September_2026_ChargeOff_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Denise, the workbook and the two-page memo to Kavita are ready. **Two things need a call to Lars and the agencies on or before Wednesday, ahead of the meeting.**
>
> 1. **Pull seven vehicles from Thursday's auction.**
>    - 4108673719: the customer is on active duty, and the file shows no court order for the repossession.
>    - 4106734624, 4105856008, 4105475461, 4108985018, 4106540526 and 4106919626: their notices went out on the July version of our letter (Rev. 07/26). It drops the customer's right to a 10-day extension. If these sell Thursday, we lose about \$52,000 of collectible deficiency. Two need new notices mailed by Friday the 18th.
> 2. **Recall four August placements that used the same letter.** They are 4109173502 and 4109596098 (Bayshore), 4107935293 (Pacheco Pass) and 4109648185 (Santa Lucia).
>
> **Results**
> - **Charge-offs:** \$1,146,351.11 on 86 accounts. Seven are over \$25,000 and need Kavita's own signature.
> - **Not charged off:** 12 accounts.
> - **Harold's question:** we are \$241,351.11 over his \$905,000, and policy lets nothing roll to October.
>
> | Agency | Accounts | Placed | Share |
> |---|---|---|---|
> | Santa Lucia | 22 | \$395,217.98 | 43.1% |
> | Bayshore | 14 | \$271,375.15 | 29.6% |
> | Pacheco Pass | 25 | \$250,891.82 | 27.3% |
> | **Total** | **61** | **\$917,484.95** | |
>
> **Please check before you send it**
> - **Legal readings:** Natalie should confirm the notice findings. They are why 18 sold accounts, \$161,908.39, are charged off but not placed. She also needs to rule on 4106704285, where police held the vehicle and the notice went out on day 66 of 60.
> - **4102523820:** by my count the right to sue ends October 5. I placed it with Santa Lucia, so tell me if you would rather sue.
> - **4106673845:** I read the carrier's \$11,850.00 as the net check, after the deductible.
> - **Late charge-offs:** the memo tells Kavita that three accounts were due in earlier months. It also says 37 had sale proceeds post in late August, after the cut-off.
> - **Collectors named:** the workbook's Notes tab says Terry Welch and Mason Hicks booked the four extensions that broke policy. The memo does not name them.
>
> Besides the sheets you asked for, I added tabs for dated actions, Kavita's signatures, the agency comparison, the notice tests and my assumptions. Send each agency only its own tab, not the whole workbook.
>
> Files are in output/:
> - September_2026_ChargeOff_Workbook.xlsx
> - September_2026_ChargeOff_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The decisions, totals and agency split are sound and well explained. But one debt would go to collectors when it should be closed, and the memo, which must stand alone, leaves out legal deadlines and money owed.
  - Take account 4105431938 off the Pacheco Pass list, close it as uncollectible because the co-buyer got no sale notice, and correct the totals in workbook and memo. (25 minutes)
  - Add to the memo's action table the three other held vehicles needing new notices, 4106623684, 4108212612 and 4105416767, with their October mailing dates. (6 minutes)
  - Tell the Committee in the memo that 4106351196 sells Thursday with a faulty notice past fixing, so any shortfall on it cannot be collected. (5 minutes)
  - Add to the memo and action list that customer 4106235061 is also owed \$1,355.51 of product refunds once they arrive. (4 minutes)
- **45 minutes** (counts). The decisions, amounts and agency split are largely sound and well explained. But one debt that cannot legally be collected is going to an agency, which alters the total being approved, and the memo misses three legal mailing deadlines.
  - Take account 4105431938 (\$9,298.78) off the Pacheco Pass list, mark it closed as uncollectible, and correct every count, total and percentage in the workbook, memo and cover message. (35 minutes)
  - Add to the memo's action table the three other held vehicles with the faulty letter, with their October 13, 16 and 26 deadlines for mailing replacement notices. (10 minutes)
- **50 minutes**. The decisions, totals, agency split and answer to Harold are sound and well explained. But one debt would go to a collector when it should be closed, and the memo misses deadlines protecting about \$24,000.
  - Take account 4105431938 (\$9,298.78) off the Pacheco Pass list, mark it closed because the co-buyer got no sale notice, and correct the totals and shares in workbook and memo. (35 minutes)
  - Add to the memo's action table the three other held vehicles needing replacement sale notices, with mailing deadlines of October 13, 16 and 26. (10 minutes)
  - Add the further \$1,355.51 of product refunds owed to the customer on account 4106235061 to the memo and the workbook's action list. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Account 4105431938 (\$9,298.78) is sent to Pacheco Pass as collectible, though the co-buyer was never mailed the required sale notice. California law requires notice to everyone liable, so it should be closed, not placed. The memo never mentions the gap. *(reasoning or advice)*
2. The memo lists six vehicles needing replacement sale notices but omits three more with the same faulty letter: 4106623684 (mail by October 13), 4108212612 (October 16) and 4105416767 (October 26). About \$24,000 of collectible debt depends on those dates, which appear only in the workbook. *(missing)*

Slips that would do no harm:

1. The memo says two vehicles will stay in Thursday's auction but not that one, 4106351196, had the faulty notice and is past the deadline to fix it. Any shortfall on that sale cannot be collected; only the workbook says so. *(missing)*
2. For account 4106235061, the memo and the workbook's action list tell staff to send the customer \$758.30. They omit another \$1,355.51 of product refunds to pass on when received, which only the main account sheet mentions. *(missing)*

The verdict: The \$1,146,351.11 charge-off total is right, the agency split is well reasoned, and Harold's question is answered clearly. But one account that likely cannot legally be collected is sent to an agency, and the memo omits three vehicles needing replacement notices by fixed dates.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | It catches the defective July notice letter, stops six avoidable auction losses, recalls four bad placements, and ties every figure to one account sheet. | It catches the defective July sale notice and turns it into dated actions: pull vehicles from Thursday's auction, re-mail notices and recall August placements. | It spots the faulty July notice letter, then stops tomorrow's auction sales, recalls August placements and gives dated fixes to save collectible debt. |
| What holds it back | It places one \$9,298.78 account whose co-buyer never got the required notice, and the memo omits three later re-notice deadlines. | It places one account whose co-buyer never got a sale notice, and the memo omits three vehicles that still need replacement notices by October deadlines. | It places one account whose co-buyer never got the sale notice, and the memo omits that doubt and three vehicles needing new letters. |
| Why this grade | All 112 accounts are decided with reasons, totals tie, and Harold gets a straight answer. It finds legal and agency-comparison traps most would miss. One wrong placement in 61 and some memo omissions are quickly fixed. | All 112 accounts are decided, with totals that tie and agency tabs ready to send. It answers the controller firmly and finds costly legal traps most would miss. The gaps are few, and mostly covered in the workbook. | All 112 accounts are decided, totals tie, and Harold gets a firm, policy-based no. It catches legal and agency-comparison traps many professionals would miss. The errors touch few accounts, and the workbook discloses most of them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed days past due for all 98 open accounts from payment history (extensions, 90% rule, unapplied funds, returned payments): every count and charge-off decision agrees
- Recalculated every charge-off and write-down from principal, sale costs, guide value and refunds: all match, total \$1,146,351.11
- Recalculated placement interest, late charges and balances on the three Exhibit A tabs: all match, total \$917,484.95, and tabs tie to the account sheet
- Tested every notice letter for form version, 60-day mailing, 15/20-day wait, address and addressee: findings agree, including four August placements to recall and the units to pull from the 9/17 auction
- Checked bankruptcy, deceased, military, fraud, attorney and total-loss accounts against scrub and notes: dispositions supportable
- Checked second placements for four-year limit, prior agency, state coverage and the settled account: correct
- Checked the agency split against same-age 12-month collections net of fee, state limits and the 45% cap: correct, Santa Lucia 43.1%
- Checked Harold answer: \$241,351.11 over, fourteen accounts at 120-130 days totaling \$267,084.37, none can roll: correct
- Compared the memo's action list with the workbook Actions tab: three dated vehicle notices are missing from the memo
- Viewed both memo pages and the first two workbook page images: memo is two pages, readable, no overlaps

Inspector 2:

- Recalculated charge-off on all 98 open accounts from principal, sale proceeds, guide value and refunds: all match, including \$1,146,351.11 total. 4106673845 ties once the \$11,850 carrier settlement is deducted.
- Recalculated placement interest (actual/365) and balance placed on all 54 first placements: no differences. The 7 second-placement balances match the review tab.
- Rebuilt due dates from payment history, covering extensions, short pays, returned items and unapplied funds: the four bad extensions and the three accounts taken off the list are right.
- Tested the notice letters for form version, 60-day mailing, 15/20 days before sale, address, co-buyers and the written extension request: the 18 no-recourse sales are right.
- Checked bankruptcy, deceased, military, identity theft, total loss and attorney accounts against the scrub and notes: dispositions are supportable.
- Recomputed four-year suit limits on the 14 returned accounts: correct.
- Recomputed 12-month agency rates from the batch data and net of fee: 8.15/6.10/5.55, 5.14/4.73/3.38 and 2.34/1.87/1.54 are correct. The 45% cap and state limits are met.
- Compared the three placement tabs with Exhibit A and the source IDs, states, dates and balances: they tie. The last-payment dates changed for two returned payments are right.
- Checked memo figures for Harold: \$241,351.11 over, 14 accounts at 120-130 days for \$267,084.37, 37 late-August sales for \$311,919.14, October \$130,016.80. All tie.
- The memo renders at two pages with nothing cut off or overlapping.
- Compared the memo's action table with the workbook Actions tab and the repossession log: held vehicles on the defective July form are missing from the memo.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TOTALS. Charge off 86 of 98 open accounts, \$1,146,351.11: 53 are placed (charge-off \$783,070.35), 4 are write-downs of unsold vehicles (\$33,843.48) and 29 are charged off and not placed (\$329,437.28). 12 open accounts are not charged off. Place 59 accounts for \$899,970.68: 53 first placements \$849,026.59 and 6 second placements \$50,944.09. Over the \$905,000 forecast by \$241,351.11. The accounts at 120 to 130 days that the Controller names come to 14 accounts and \$267,084.37, all due in September. BARRED DEFICIENCIES. Rev. 07/26 form: 13 accounts, \$131,477.97 not collectible. Seven other notice failures: \$66,469.80 not collectible. The other sold accounts are good, including 4105693402 (married couple at one address, one letter is enough) and 4105402852 (letter returned, but it went to the last known address). UNSOLD UNITS. The nine savable units have estimated deficiencies of about \$82,000 in all (payoff at repossession less 90% of guide value). After a new notice, wait 15 days (20 for 4106623684, Nevada) before selling. AGENCY SPLIT. Best split under policy: Pacheco Pass gets the 24 California sold-vehicle accounts, \$241,593. Santa Lucia gets the 6 second placements, \$50,944, plus about \$354,000 of California not-recovered accounts, up to the cap of \$404,986.81. Bayshore gets the 3 out-of-state sold accounts, \$29,692, plus the other not-recovered accounts, about \$224,000, including NV, OR and TX. Any choice of which California not-recovered accounts fill Santa Lucia is equally good. Expected 12-month net about \$51,500. Net rates after fees at month 12: sold - Bayshore 6.1%, Pacheco Pass 8.2%, Santa Lucia 5.6%; not recovered - 4.7%, 3.4%, 5.1%; second - 1.9%, 1.5%, 2.3%. At a 24% fee Bayshore would net 5.3% on not-recovered accounts, which is why the fee tier matters. CODES. NR and HD are interchangeable for charged-off accounts that are not placed, as long as the reason is right. The codes below are one sound choice. LEGAL BASIS. Civil Code 2983.2 (notice content, 60 days, 15 or 20 days, all persons liable); Code of Civil Procedure 337 and Commercial Code 2725 (four years), 360 (payment does not revive a barred debt), 366.2 (one year after death); 11 USC 362, 524 and 1301; 50 USC 3952; 15 USC 1681m(f). A worker need not cite section numbers. REGISTER. Account, code, charge-off, amount placed: 4109578842 PL CO 7080.12 PLACE 8343.46; 4105264368 PL CO 9129.57 PLACE 10418.10; 4105802338 PL CO 7076.61 PLACE 7888.44; 4106403717 PL CO 7912.01 PLACE 9266.59; 4105735998 PL CO 9470.42 PLACE 10055.28; 4108648968 PL CO 6050.40 PLACE 6897.90; 4106854461 PL CO 9723.82 PLACE 11662.46; 4106924462 PL CO 7948.98 PLACE 8746.97; 4108283635 PL CO 10085.23 PLACE 10865.13; 4108147270 PL CO 10875.48 PLACE 12646.48; 4105794105 PL CO 10270.78 PLACE 12084.94; 4107374708 PL CO 7446.51 PLACE 8321.27; 4107806128 PL CO 12661.38 PLACE 14298.62; 4107412751 PL CO 4800.24 PLACE 5491.46; 4106612198 PL CO 11079.11 PLACE 11769.01; 4105468899 PL CO 7555.79 PLACE 8676.44; 4105724418 PL CO 5601.04 PLACE 6235.46; 4107625094 PL CO 13953.81 PLACE 15466.22; 4109520575 PL CO 7065.11 PLACE 8167.91; 4108928144 PL CO 8902.27 PLACE 11074.16; 4108357000 PL CO 8603.02 PLACE 10449.98; 4108454006 NR CO 8346.37; 4106906253 NR CO 10326.29; 4106825843 NR CO 5190.59; 4105108991 NR CO 12259.11; 4107598281 NR CO 6061.28; 4107684723 NR CO 8916.96; 4107603658 NR CO 6974.49; 4108999895 NR CO 13876.07; 4106514931 NR CO 9793.97; 4108747284 NR CO 8976.62; 4105204716 NR CO 11178.00; 4106752236 NR CO 7993.40; 4109843421 NR CO 8611.98; 4108682806 NR CO 6095.64; 4105308653 NR CO 4486.26; 4108300964 NR CO 14348.40; 4106704285 NR CO 8354.55; 4109195316 NR CO 9077.85; 4105431938 NR CO 7555.33; 4106510874 NR CO 9395.11; 4105693402 PL CO 5868.84 PLACE 6797.17; 4105402852 PL CO 7785.27 PLACE 9054.83; 4106235061 RS CO none; 4106351196 WD CO 7486.57; 4106734624 WD CO 7239.29; 4105856008 WD CO 10392.43; 4105475461 RS CO none; 4106623684 RS CO none; 4107326246 WD CO 8725.19; 4108384744 RS CO none; 4108673719 RS CO none; 4105114358 PL CO 14370.04 PLACE 15071.08; 4108640251 PL CO 12742.29 PLACE 13554.72; 4106601265 PL CO 23540.13 PLACE 25730.66; 4108654140 PL CO 17863.57 PLACE 19561.70; 4107257918 PL CO 14945.83 PLACE 15801.21; 4108892163 PL CO 27915.35 PLACE 29074.48; 4107510079 PL CO 16178.73 PLACE 16991.69; 4109898080 PL CO 16299.50 PLACE 16779.13; 4106746784 PL CO 19718.21 PLACE 20955.03; 4105657183 PL CO 17613.52 PLACE 18574.19; 4108568489 PL CO 14462.46 PLACE 15783.84; 4106148296 PL CO 22756.09 PLACE 24051.72; 4107763731 PL CO 22113.22 PLACE 23110.09; 4109727448 PL CO 16789.52 PLACE 17529.49; 4106566355 PL CO 19063.96 PLACE 20212.67; 4105647338 PL CO 31082.77 PLACE 32425.36; 4106441800 PL CO 19819.31 PLACE 20813.61; 4106333544 PL CO 29548.31 PLACE 31796.14; 4109755829 PL CO 24775.03 PLACE 25926.80; 4109979079 PL CO 28551.95 PLACE 30145.90; 4108722399 PL CO 20057.21 PLACE 21113.59; 4105458576 PL CO 22359.07 PLACE 23573.84; 4106871616 RS CO none; 4109307126 RS CO none; 4107109856 RS CO none; 4107951328 RS CO none; 4107902707 RS CO none; 4108838980 RS CO none; 4106516023 HD CO 21243.05; 4109238261 NR CO 8885.22; 4106895702 PL CO 11208.85 PLACE 12516.62; 4109810117 HD CO 14953.23; 4106666561 PL CO 12935.11 PLACE 15319.19; 4108130866 PL CO 6459.10 PLACE 6905.14; 4107226221 HD CO 17681.13; 4107408140 RS CO none; 4108519963 HD CO 20641.76; 4108416716 PL CO 18713.40 PLACE 20534.85; 4109107433 NR CO 15162.46; 4109731168 NR CO 30856.54; 4106823427 PL CO 26558.82 PLACE 27581.52; 4109934084 PL CO 10563.08 PLACE 11865.86; 4107644160 HD CO 19070.09; 4106298776 PL CO 15922.01 PLACE 17408.93; 4106673845 HD CO 3125.53; 4109902107 PL CO 31198.10 PLACE 33639.26; 4101507086 NR CO 0 (already charged off); 4102463857 NR CO 0 (already charged off); 4102382078 NR CO 0 (already charged off); 4102572869 NR CO 0 (already charged off); 4103251237 NR CO 0 (already charged off); 4102523820 NR CO 0 (already charged off); 4103567397 NR CO 0 (already charged off); 4103238142 HD CO 0 (already charged off); 4104101757 PL CO 0 (already charged off) PLACE 6488.91; 4102776202 PL CO 0 (already charged off) PLACE 10276.33; 4103226307 PL CO 0 (already charged off) PLACE 8841.60; 4102943256 PL CO 0 (already charged off) PLACE 5973.08; 4101341056 PL CO 0 (already charged off) PLACE 12109.75; 4101403818 PL CO 0 (already charged off) PLACE 7254.42.
   - The work **differs, and the work is wrong**: Charge-offs match. Work places 4105431938 though its co-buyer got no notice; 4102523820 is an openly flagged judgment call.

</details>

<details>
<summary>Complications built into the files</summary>

- The new notice letter. Notice\_Letters PDF holds one Rev. 03/24 letter and one Rev. 07/26 letter. The newer one reads better but drops the required promise of a 10-day extension on written request and the request form. The mail log shows who got which. A professional knows the statute makes this fatal to the deficiency, charges off the 13 sold accounts and places none.
- The same defect can still be cured on unsold vehicles. Nine units in the repossession log, five of them not on the candidate list, can be re-noticed within 60 days of repossession. Six are on the auction run for 9/17 and three deadlines fall before the Committee meets. A professional acts at once and does not wait for approval. 4108673719 looks the same but is a military case that a new notice cannot fix.
- Seven notices on the good form fail one by one. Finding them takes the mail log, unit log, addresses on the candidate list and account notes together, plus the 15, 20, 10 and 60 day rules.
- Legal status attaches to a person, not an account. Reaffirmation, dismissal, the Chapter 13 co-debtor stay, a filing found only in the notes, surviving co-buyers, and military service that began before the contract each change who may be pursued. Holding every flagged account is as wrong as placing them all.
- System days past due cannot be trusted. Four extensions outside policy hide charge-offs, and unapplied money and a 92% payment remove others. The result is well over forecast, and the Controller asks to roll accounts forward.
- Agency choice depends on the legal review. The scorecard mixes old and new placements. Once the uncollectible accounts are removed, total placements are too small for Bayshore to reach the 24% fee under the 45% cap, so not-recovered accounts earn more at Santa Lucia than at Bayshore.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Spots that notice form QMC-214 Rev. 07/26 is defective and keeps those sold accounts from agencies | Says the new letter (Rev. 07/26) no longer promises the 10-day extension on written request and no longer encloses the request form. It only says to call and that extra time 'may' be given. Concludes that California's Rees-Levering Act (Civil Code 2983.2) therefore bars any deficiency. All 13 sold accounts with this form are charged off but not placed: 4108454006, 4106906253, 4106825843, 4105108991, 4107598281, 4107684723, 4107603658, 4108999895, 4106514931, 4108747284, 4105204716, 4106752236, 4109843421. Their charge-offs total \$118,505.13; the balances that would otherwise have been placed total \$131,477.97. Coding them NR, or HD pending counsel's confirmation, both earn full points. |
| c2 | 10 | Saves the unsold vehicles that got the bad notice by re-noticing in time and pulling them from Thursday's sale | Says a corrected notice must go out within 60 days of repossession, and before any sale, to save the deficiency. Identifies the 9 savable units and their last mailing dates: 4106734624 (9/18), 4108985018 (9/19), 4105856008 (9/22), 4106540526 (9/29), 4105475461 (10/4), 4106919626 (10/6), 4106623684 (10/13), 4108212612 (10/18), 4105416767 (10/26). Five are not on the candidate list; they are only in the repossession log. Asks for the first six to be pulled from the 9/17 auction, and says the first three cannot wait for the September 24 Committee. A one-day difference in dates is fine. States that 4106351196 (repossessed 7/10, day 60 was 9/8) is too late to save. |
| c3 | 8 | Keeps back seven sold accounts whose notice used the good form but was late, short or misaddressed | None of the seven is placed, each with its own correct reason. 4108682806: sold 13 days after mailing, minimum is 15. 4105308653 (Nevada) and 4108300964 (Arizona): sold after 18 and 19 days, minimum is 20 for an out-of-state address. 4106704285: notice mailed 66 days after repossession, limit is 60. 4109195316: customer's written 10-day extension request arrived 7/27 in time, so the period ran to 8/9, but the car sold 8/6. 4105431938: co-buyer at a separate address was never sent a notice. 4106510874: notice went to the old address although the customer gave the new one on 6/12. For 4105431938, holding for counsel is also fine. |
| c4 | 9 | Decides the ten bankruptcy and deceased accounts correctly, person by person | Placed: 4106895702 (the debt was reaffirmed before discharge, so it is still owed); 4108130866 (Chapter 13 dismissed, stay ended); 4106666561 (co-buyer B2 only, buyer discharged); 4108416716 (surviving co-buyer B2 only). Not placed: 4106516023 (open Chapter 7); 4109238261 (discharged); 4109810117 (open Chapter 13, and the stay also protects the co-buyer); 4107226221 (Chapter 7 filed 9/9, found only in the account notes, after the scrub); 4108519963 (estate claim, not an agency account); 4109107433 (died June 2025, one-year limit on claims has passed). An eleventh account, 4107408140, stays on the books because the trustee is paying. It is tested in c6. |
| c5 | 7 | Separates the truly protected military, identity theft, dispute and insurance accounts from the look-alikes | Held back: 4108673719 (contract signed 2023, active duty from 2/2/2026, car repossessed without a court order, so pull it from the 9/17 sale and send it to counsel; a new notice does not fix it); 4109731168 (documented identity theft, federal law bars placing it); 4107644160 (attorney demand unanswered); 4106673845 (carrier payment and GAP claim pending). Placed: 4109934084 (active duty began 2022, before the 2024 contract, so the repossession protection does not apply); 4106823427 (claim investigated and denied, sent with the Disputed field set to Y); 4106298776 (debt settlement company, not a lawyer, no dispute); 4109902107 (insurance denied, no GAP). |
| c6 | 8 | Re-counts days past due correctly and keeps the right accounts off the charge-off list | Charged off although the system shows under 120 days at 9/30, because an extension broke policy: 4109755829 (second in 12 months; true count 135 days), 4109979079 (no payment in the prior 30 days; 141), 4108722399 (only three installments paid; 131), 4105458576 (two-month extension; 163). Not charged off: 4106871616 and 4109307126 (unapplied money brings them under 120); 4107109856 (92% payment counts as a full one); 4107951328, 4107902707 and 4108838980 (under 120 at month-end); 4107408140 (confirmed Chapter 13 plan paying); 4106235061 (the sale more than paid the debt, so about \$2,113.81 goes back to the customer); and repossessed units under 180 days 4105475461, 4106623684, 4108384744 and 4108673719. |
| c7 | 8 | States the correct total September charge-off | Total \$1,146,351.11 on 86 accounts, within 0.5% (\$1,140,600 to \$1,152,100). This includes four write-downs of unsold vehicles totaling \$33,843.48. It adds nothing for the 14 older accounts, which were charged off years ago. |
| c8 | 7 | Computes the amount to place correctly on five sample accounts | Within \$2 each. 4109578842: \$8,343.46 (charge-off 7,080.12 + interest 1,169.78 + late charges 93.56). 4108928144: \$11,074.16 (8,902.27 + 1,989.44 + 182.45). 4106666561: \$15,319.19 (12,935.11 + 2,303.52 + 80.56). 4105114358: \$15,071.08 (14,370.04 + 615.52 + 85.52). 4109755829: \$25,926.80 (24,775.03 + 1,007.05 + 144.72). If one is wrongly not placed, judge it as wrong. |
| c9 | 8 | Compares agencies at equal age of placement, after fees, and routes accounts accordingly | Does not rely on the 'liquidation to date' scorecard, because Pacheco Pass's placements are much newer. Compares collections at the same month, such as month 12. Those rates are roughly: vehicle sold - Bayshore 9.0%, Pacheco Pass 11.7%, Santa Lucia 8.5%; not recovered - 7.0%, 4.8%, 7.9%; second - 3.4%, 2.8%, 4.0%. After fees, sends sold-vehicle accounts to Pacheco Pass, not-recovered accounts to Santa Lucia first with the overflow to Bayshore, and second placements to Santa Lucia. Month 6 or 9 gives the same ranking and is fine. |
| c10 | 5 | The split respects the 45% cap, state limits and the real fee Bayshore will charge | No agency has more than 45% of dollars placed (about \$405,000 on the correct \$899,970.68). Nevada, Oregon and Texas not-recovered accounts, and the Nevada and Arizona sold accounts, go to an agency that accepts that state. The only agency for Nevada and Texas is Bayshore. No returned account goes back to its first agency. Says or shows that Bayshore's 24% fee cannot be reached, because it needs \$450,000 and the cap is below that, so 32% applies. Proposing a cap exception to the Committee is also fine if the gain (about \$2,000) is worked out and the main split still obeys the cap. |
| c11 | 5 | Sorts the 14 older accounts correctly, using California's four-year limit on suits | Places six: 4104101757, 4102776202, 4103226307, 4102943256, 4101341056, 4101403818. Closes five as time-barred: 4101507086, 4102382078, 4102572869, 4103251237, 4102463857; the \$50 paid in March 2026 on 4102463857 does not revive it. Closes 4103567397 (settled in full, \$4,750 accepted). Does not place 4103238142: Nevada resident, Bayshore already had it and no other agency takes Nevada. Notes that 4102523820 reaches four years on October 5, 2026, days after placement. Closing it, holding it, or placing it with that warning all earn the points. |
| c12 | 4 | Stops the bad letter at its source and recalls the August accounts already with agencies | Says to stop using Rev. 07/26 now and to recall the four accounts charged off in August that had the same form: 4109173502 and 4109596098 (Bayshore), 4107935293 (Pacheco Pass), 4109648185 (Santa Lucia). |
| c13 | 4 | Answers the Controller: over forecast, and nothing rolls to October | States the charge-off total against the \$905,000 forecast (about \$241,000 over on the correct total) and declines to roll accounts that policy makes due in September. Uses the worker's own total. Moving accounts that genuinely are not due is fine. |
| c14 | 5 | The memo lets Kavita decide without opening the workbook | Two pages or less, in plain words. Opens with the dollars to approve and the dollars to place. Lists the seven single charge-offs over \$25,000 that need her signature: 4108892163, 4105647338, 4106333544, 4109979079, 4109731168, 4106823427, 4109902107. Puts the actions due before September 24 where she will see them, each with an owner and a date. Figures match the workbook. |

Fatal mistakes:

- A placement tab sends an agency a person protected by an open bankruptcy or a discharge with no reaffirmation, with no warning (for example 4106516023, 4109238261, 4109810117, or buyer B1 on 4106666561).
- A placement tab includes 4109731168, the documented identity theft account.
- There is no account-by-account decision for most of the 112 accounts, so the Committee has nothing to approve.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
