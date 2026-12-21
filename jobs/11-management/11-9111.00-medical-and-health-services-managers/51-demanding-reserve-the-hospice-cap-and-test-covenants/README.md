# Reserve the hospice cap and test covenants

[All jobs](../../../README.md) › [Management](../../README.md) › [Medical and Health Services Managers](../README.md) › demanding assignment for O\*NET task 51

> **O\*NET task:** Conduct and administer fiscal operations, including accounting, planning budgets, authorizing expenditures, establishing rates for services, and coordinating financial reporting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | The worker estimates what a Dallas hospice must repay Medicare, corrects the September books, tests the bank covenants and decides five spending requests. |
|:---|:---|
| Employer (invented) | Elm Fork Hospice, LLC (with Cedar Prairie Hospice), Dallas, TX |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **1 hour 50 minutes**, so 94.3% of a person's time is saved (three judges: 1 hour 45 minutes, 1 hour 50 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#q3-close · Tuesday, November 10, 2026**
>
> **Monique Burton (CFO)** 8:04 AM  
> Morning. I need you on the Q3 Medicare cap reserve and the bank package, start to finish. September is still open for this.
>
> **Monique Burton** 8:06 AM  
> Cap year 2026 closed 9/30. I want to know what we expect to owe Medicare, what should be on the books at 9/30, and the entry to get there. Then run the Q3 covenants on those numbers, laid out so I can copy them onto the certificate. That goes to Gabriel Parker at Trinity Commerce on Monday the 16th and I'm the one signing it.
>
> **Stephen Holmes (CEO)** 8:11 AM  
> Also need a yes or no on each of Tyrone's Q4 spending requests. Finance committee is Thursday the 19th. I've told the members to expect the distribution December 15.
>
> **Monique Burton** 8:15 AM  
> Two things back from you:
> 1. One Excel workbook. Live formulas, and I should be able to follow it from patient days to the journal entry, the covenants and the cash through March.
> 2. One memo in Word, three pages max, from me to Victoria Wallace and the finance committee. What we owe and why, where we stand with the bank, a decision on each request, and what has to happen by what date. Victoria is a retired banker, not a hospice person. Write it so she can follow it.
>
> **Monique Burton** 8:17 AM  
> It's all in the folder. Mark's stay extract, open claims and the PS&Rs are as of 10/31. Brittany's GL package is current. You also have the cap determinations, loan agreement, Cedar Prairie purchase papers, escrow statement, Tyrone's requests, and the Q2 certificate we sent in August if you want the layout.
>
> **Brittany Banks (Controller)** 8:20 AM  
> My Q2 cap check is in that certificate file too. Nothing's posted to 2350 since the September placeholder.
>
> **Monique Burton** 8:22 AM  
> I'm in the air most of today and tomorrow. Make the calls, write down what you assumed, and don't wait on me. Drafts by end of day Thursday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cap\_determinations\_CY2022-2025.pdf](inputs/Cap_determinations_CY2022-2025.pdf) · PDF, 11 KB · marked "simulated" for this repository
- [Cedar\_Prairie\_APA\_excerpt.pdf](inputs/Cedar_Prairie_APA_excerpt.pdf) · PDF, 7 KB
- [Escrow\_statement\_Q3\_2026.pdf](inputs/Escrow_statement_Q3_2026.pdf) · PDF, 3 KB
- [GL\_package\_093026.xlsx](inputs/GL_package_093026.xlsx) · Excel workbook, 20 KB
- [Hospice\_stay\_extract\_asof\_103126.xlsx](inputs/Hospice_stay_extract_asof_103126.xlsx) · Excel workbook, 168 KB
- [Loan\_agreement\_excerpt\_Trinity\_Commerce.pdf](inputs/Loan_agreement_excerpt_Trinity_Commerce.pdf) · PDF, 8 KB
- [Open\_hospice\_claims\_103126.xlsx](inputs/Open_hospice_claims_103126.xlsx) · Excel workbook, 34 KB
- [PSR\_Hospice\_Summary\_CY2023-2026\_paid\_thru\_103126.xlsx](inputs/PSR_Hospice_Summary_CY2023-2026_paid_thru_103126.xlsx) · Excel workbook, 19 KB
- [Q2\_2026\_compliance\_certificate\_package.xlsx](inputs/Q2_2026_compliance_certificate_package.xlsx) · Excel workbook, 10 KB
- [Q4\_spending\_requests.docx](inputs/Q4_spending_requests.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Q3\_2026\_Cap\_Reserve\_and\_Covenants.xlsx](output/Q3_2026_Cap_Reserve_and_Covenants.xlsx) · Excel workbook, 1.6 MB
- [Q3\_2026\_Finance\_Committee\_Memo.docx](output/Q3_2026_Finance_Committee_Memo.docx) · Word document, 41 KB

Q3\_2026\_Finance\_Committee\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Q3_2026_Finance_Committee_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Q3_2026_Finance_Committee_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Monique, the workbook and the three-page memo are ready. We expect to owe Medicare **\$2,047,964**, all at Cedar Prairie, against \$224,500 on the books. Recording it puts us in default on the coverage covenant.
>
> **September entry**
> - Debit 4190 and credit 2350 for \$1,823,464. This is net of releasing the \$74,500 held for cap year 2022, which can no longer be reopened.
> - Record \$442,874 receivable from the seller's escrow.
> - Reclassify the term loan to current.
>
> **Covenants at 9/30**
>
> | Covenant | Required | Actual | Result |
> |---|---|---|---|
> | Fixed charge coverage | 1.20 | 0.32 | Fails |
> | Liquidity, cash only | \$2,000,000 | \$2,538,123 | Passes |
> | Capital spending, year to date | Up to \$400,000 | \$265,000 | Passes |
>
> Coverage is \$1,076,823 short. The equity cure stops at \$500,000, so we need a waiver.
>
> **Before you sign anything**
> 1. **The June certificate was wrong.** It reported 1.88; I get about 0.53.
>    - It added back \$250,000 that didn't qualify.
>    - The cap check behind it netted the two provider numbers, so it showed no liability.
>    - A corrected certificate is due, and the memo says this in your voice. Please read that paragraph first.
> 2. **The escrow claim should go out Friday, by courier or by hand.** It must be received by November 30, and email doesn't count. We never claimed the seller's share of February's \$411,833 payment.
> 3. **Trinity gets the certificate, default notice and waiver request on Monday the 16th.** Have loan counsel read my draft wording first.
>
> **Stephen's requests**
>
> | Request | Decision |
> |---|---|
> | Memory care outreach team | No. After the cap it loses \$190,431 a year. |
> | Clinical and billing system | Yes, but only after Trinity consents in writing. |
> | Waxahachie relocation | No. |
> | Hospital liaison nurse | Yes. |
> | December 15 distribution | No. It fails all three loan tests, so Stephen needs to tell the members. |
>
> **Cash:** March ends at \$2.16 million, \$161,105 above the bank minimum. If Medicare's overdue final 2025 letter arrives, it falls to \$1.79 million, below the minimum.
>
> **Main judgment:** The reserve assumes the patient count keeps falling, as it has every year. Other readings of that history give \$1.9 to \$2.1 million. Even on today's count coverage fails, at 1.13, though member cash could then cure it.
>
> **Please confirm**
> - Was Trinity told about the February cap payment? It was over the \$250,000 notice level.
> - Was Elm Fork's own 2025 cap filing made? It isn't in the folder.
> - Do the March certificate and the 2025 audit have the same problems as June? I haven't seen either one.
>
> The request volumes are Operations' figures and I haven't tested them. The owners in the memo's date table are my suggestions. The other assumptions are on the workbook's Notes tab.
>
> Files are in output/:
> - Q3_2026_Cap_Reserve_and_Covenants.xlsx
> - Q3_2026_Finance_Committee_Memo.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 50 minutes | 5 | 1 |
| Without it | 55 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The amount owed, the accounting entry, the September bank tests and all five decisions hold up. But the bank request stops one quarter short, a known cash risk is missing, and one figure to be certified is wrong.
  - Tell the bank and committee that the September 2027 test is also projected to fail unless the new nurse's admissions arrive, and adjust the relief requested in memo and certificate. (25 minutes)
  - Say in the memo that if the seller disputes the escrow claim, March cash falls to \$1.72 million, below the bank's \$2 million minimum. (10 minutes)
  - Correct the June coverage figure from 0.53 to about 0.56 in the workbook and memo by including unpaid claims, before the finance chief certifies it. (20 minutes)
- **55 minutes** (counts). The amount owed, the September bank result and all five decisions hold up. But one figure to be signed for the bank is wrong, and the bank and committee are not told of two known risks.
  - Correct the June coverage figure from 0.53 to about 0.56 in the workbook and memo, because the finance chief signs it on a corrected certificate to the bank. (20 minutes)
  - Tell the committee that if the seller disputes the escrow claim, March cash falls to about \$1.72 million, below the bank's \$2 million minimum. (10 minutes)
  - State in the memo and bank certificate that September 2027 may also fail without the new nurse's results, and decide whether to ask for longer relief. (25 minutes)
- **55 minutes**. The amount owed, the accounting entry, the September bank results and all five decisions hold up. But the bank request stops one test short, a corrected certificate carries a wrong figure, and one cash risk is missing.
  - Tell the bank and committee that the September 2027 coverage test also fails without the new nurse's effect, and extend the relief request or explain that reliance. (25 minutes)
  - Correct the restated June coverage figure from 0.53 to about 0.56 by including unpaid claims in the split, in the workbook and the memo. (20 minutes)
  - Add to the memo that March cash falls to about \$1.72 million, below the bank's minimum, if the seller disputes or delays the escrow claim. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo and certificate ask the bank for relief only through June 30, 2027. The workbook's own projection still fails the next test, September 2027, at 1.10 against 1.20. Neither document says so or explains that passing depends on the new nurse. *(reasoning or advice)*
2. The memo says March cash ends \$161,105 above the bank minimum and names only a 2025 Medicare bill as a threat. If the seller disputes the escrow claim, March falls to \$1.72 million, below the \$2 million minimum. The workbook shows this; the memo does not. *(missing)*
3. The corrected June coverage figure for the bank is given as 0.53. It leaves unpaid claims out when splitting the year's Medicare payments, so too much cost lands in June. The right figure is about 0.56, which still fails. *(fact or figure)*

Slips that would do no harm:

1. The cash line for approving all five requests charges the memory care team's cost but leaves out its patient income and care costs, without saying so. March would be about \$1.47 million, not \$1.34 million. It is still below the minimum, so no decision changes. *(fact or figure)*

The verdict: The Medicare debt, September entry, bank tests and five decisions are sound and clearly explained. Before it goes out, correct the June coverage figure and tell readers about two risks: a disputed escrow claim and a likely failed bank test in September 2027.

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
| What it does best | It reproduces Medicare's own past patient counts, projects the final liability, and carries it through to the entry, bank tests, escrow claim and decisions. | It finds the true Medicare debt, projects how it will grow, and carries it through to the entry, bank tests, escrow claim and decisions. | It reproduces Medicare's own past patient counts, projects the final liability, and carries it through to entry, covenants, escrow claim and decisions. |
| What holds it back | The memo asks the bank for relief only through June 2027 and omits that a disputed escrow claim would push March cash below the minimum. | The memo asks the bank for relief that ends one quarter too soon and omits that a disputed escrow claim breaks the March cash minimum. | The memo understates forward risk: covenant relief is requested only through June 2027, and a disputed escrow claim would push March cash below the minimum. |
| Why this grade | It gets the debt, the failed bank test, the wrong June certificate, the escrow deadline and all five decisions right. Most professionals would miss several. The relief period and escrow risk need a short fix before sending. | It matches Medicare's own past counts, catches the bank breach, the wrong June certificate and the escrow deadline, and decides all five requests soundly. Most professionals would miss several. The gaps need short fixes and change no decision. | It gets the hard things right: the true Medicare debt, the failed bank test, the wrong June certificate, the escrow deadline and all five decisions. The gaps are forward-looking warnings already in the workbook, fixable in a few sentences. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The Medicare debt, September entry, September bank tests and five decisions hold up. But the bank papers she will sign understate the defaults and misstate June, and the memo omits a real cash risk.
  - Reword the draft bank certificate, and tell the committee, that June's coverage test also failed and that the incorrect June certificate is itself a default. (20 minutes)
  - Recalculate June's corrected coverage ratio, counting unpaid claims consistently (about 0.56, not 0.53), and change it in the workbook, memo and message. (20 minutes)
  - Prepare corrected June financial statements to go with the corrected June certificate, and add them to the bank delivery list, because the loan agreement requires both. (40 minutes)
  - Extend the requested bank relief to cover September 2027, or explain that passing then depends on the new nurse, in both memo and certificate. (15 minutes)
  - Tell the committee that if the seller disputes the escrow claim, March cash drops to about \$1.72 million, below the bank's minimum. (10 minutes)
- **1 hour 50 minutes** (counts). The amount owed, the accounting entry, September's bank tests and all five decisions hold up. But the papers going to the bank under signature leave out defaults, misstate June slightly and ask for too short a relief period.
  - Rewrite the draft bank certificate to state that June also failed and that the wrong June certificate is itself a default, and tell the committee the same. (20 minutes)
  - Prepare corrected June financial statements to go with the corrected June certificate, as the loan agreement requires, and add them to the Monday delivery list. (45 minutes)
  - Recalculate June's corrected coverage ratio with unpaid claims included, about 0.56 rather than 0.53, and change it in the workbook, memo and message. (20 minutes)
  - Extend the relief requested from the bank through September 2027, or explain that passing then depends on the new nurse, in both memo and certificate. (15 minutes)
  - Tell the committee that if the seller disputes the escrow claim, March cash falls to about \$1.72 million, below the bank's \$2 million minimum. (10 minutes)
- **1 hour 50 minutes**. The Medicare debt, September entry, bank tests and five decisions are sound and usable. But the papers she signs for the bank understate the June defaults, and the memo leaves out a serious cash risk.
  - Rewrite the draft bank certificate to say June also failed and the wrong June certificate is itself a default, and tell the committee the same in the memo. (20 minutes)
  - Correct the June coverage ratio from 0.53 to about 0.56 by including unpaid claims in the nine-month share, then update the workbook, memo and message. (20 minutes)
  - Prepare corrected June financial statements to go with the corrected June certificate, as the loan agreement requires, and add them to the list of items for the bank. (45 minutes)
  - Reconsider how long to ask the bank for relief, since the workbook still shows a failure in September 2027, and change the request in the memo and certificate. (15 minutes)
  - Tell the committee that if the seller disputes the escrow claim, March cash drops to \$1.72 million, below the bank's minimum. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo asks the bank to relax the coverage test only through June 2027. The workbook's own projection still fails in September 2027, at 1.10 against 1.20, unless the new nurse cuts the liability. Neither the memo nor the message says so. *(reasoning or advice)*
2. The memo and message name only a late Medicare letter as the threat to March cash. The workbook shows that if the seller disputes the \$442,874 escrow claim, March cash falls to \$1.72 million, below the bank's \$2 million minimum. *(missing)*
3. The corrected June coverage ratio, meant for the bank, is given as 0.53. It leaves unpaid claims out of the nine-month share of the Medicare liability. Done consistently it is about 0.56, which still fails. *(fact or figure)*
4. The draft bank certificate describes only September's coverage failure as a default. It should also state that June failed and that the incorrect June certificate is itself a default under the loan agreement. The committee is not told this either. *(missing)*
5. The plan sends the bank a corrected June certificate but not corrected June financial statements. The loan agreement requires both, and the workbook cuts June twelve-month net income from \$1.77 million to \$0.19 million. *(missing)*

Slips that would do no harm:

1. The cash line for approving all five requests charges the outreach team's cost but leaves out its patient income and care costs, without saying so. March would be about \$1.47 million, not \$1.34 million; still below the minimum. *(fact or figure)*

The verdict: The Medicare liability, accounting entry, September bank tests and all five spending decisions are sound and clearly explained. The bank package needs fixing before signature: the June ratio is slightly off, defaults are under-described, the relief requested may end too early, and one cash risk goes unmentioned.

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
| What it does best | It reproduces Medicare's own past patient counts exactly, then carries a sound liability through to the entry, covenants, cash and five clear decisions. | It gets the Medicare liability right by hospice and year, then carries it correctly into the entry, covenants, escrow claim and distribution refusal. | It estimates the final Medicare debt by reproducing Medicare's own patient counts, then carries it through the entry, covenants, cash and every spending decision. |
| What holds it back | The bank package is incomplete: relief is requested one quarter too short, June's default is understated, and the risk of a disputed escrow claim goes unmentioned. | Bank disclosures are incomplete: relief is requested only through June 2027, June's failure is not stated as a default, and the disputed-escrow cash risk stays in the workbook. | The bank package is incomplete: relief ends a quarter early, June's failure is not certified as a default, and corrected June statements are missing. |
| Why this grade | The main answers are right and usable: what is owed, the failed bank test, the wrong June certificate, the escrow deadline and the blocked distribution. Most professionals would miss several. The gaps can be fixed in counsel's review. | The main answers are sound and usable: amount owed, entry, failed covenant, wrong June certificate, escrow deadline and all five decisions. Most professionals would miss several of these. The bank wording gaps are fixable in the counsel review it recommends. | The debt, covenant failure, escrow deadline and all five decisions are sound and clearly explained. Most professionals would miss several of these. The bank wording and cash warnings need fixing, but counsel's review is already advised. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the beneficiary counts from the stay extract: all four Cedar Prairie contractor and filing counts match to four decimals, the 2026 count today is 179.5379, and Elm Fork 2025 and 2026 match. No error found.
- Recomputed the Medicare payments: PS&R plus open claims, less the three denied claims, gives \$6,898,353 for Cedar Prairie. It ties to the GL and to patient days.
- Reworked the cap liability by year, the 2% sequestration share, the 2022 release and the \$1,823,464 entry. All agree.
- Reworked the escrow claim: seller share 47.85%, one \$50,000 deductible, limit \$442,874, notice and payment dates. All agree.
- Recomputed the September covenants against the loan definitions: coverage 0.32, liquidity \$2,538,123, capital \$265,000, shortfall \$1,076,823, and the cure limit. All agree.
- Recomputed the corrected June certificate. The nine-month share of 2026 payments is wrong, so 0.53 should be 0.56.
- Checked the draft certificate against loan sections 6.1, 6.5 and 8.1. The stated defaults are incomplete and the June financial statements are not addressed.
- Checked the five request calculations and the 2026 and 2027 capital limits. All agree.
- Checked the cash forecast. The plan rows agree, but the 'all five approved' row leaves out the outreach team's patient cash.
- Recalculated the whole workbook in LibreOffice: no error values and no differences from the saved figures.
- Read all three memo page images: three pages, legible, tables intact.

Inspector 2:

- Rebuilt the Cedar Prairie proportional counts from the stay extract: 120.1835, 129.9687, 133.5085 and 144.5646 match the contractor and self-determination; the 2026 count at 10/31 is 179.5379, as submitted
- Rebuilt the Elm Fork streamlined count: 447.2656 for 2024 matches the determination; 405.14 for 2026 and about \$6.1M of room are right
- 255 patients in the 2026 count and 94 still in care: confirmed
- Open claims: October, non-Medicare and denied untimely-election claims are correctly excluded; payments tie to GL 4010 and 4020
- Erosion factors, cap by year, the \$2,047,964 reserve and the \$1,823,464 entry recomputed: correct
- 2022 release, 2025 straddle share (47.846%), one-time deductible and \$442,874 escrow limit checked against the purchase agreement: correct
- Coverage 0.32 (1.87 before entries), \$1,076,823 shortfall, liquidity without the revolver and \$265,000 capital spending checked against the loan definitions: correct
- June recalculation of 0.53 and the disallowed \$250,000 add-back: correct
- Business-day dates (11/16, 11/17, 11/30, 12/1, 12/31, 2/26): correct
- Request arithmetic, distribution tests and capital limits: correct
- Recalculated the workbook on erosion bases 1, 4 and 5: no errors, checks stay OK, results flow through
- Quarters-ahead coverage on the Covenants tab compared with the relief requested in the memo and certificate: does not match at 9/30/2027
- Cash scenarios traced: planning case is right; the all-five case leaves out memory care collections and care costs; the no-escrow case is not in the memo
- Memo is three pages and readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR THE MARKER. Medicare limits what a hospice may keep each cap year (October 1 to September 30). The limit is a fixed dollar amount (\$35,361.44 for 2026) times the number of Medicare patients. Under the "proportional" method used for Cedar Prairie, a patient counts in a cap year as a fraction: days at this hospice in that year divided by all the patient's Medicare hospice days, at every hospice, in every year. Anything paid above the limit is repaid, reduced by the 2% sequestration cut. The determination letters show the arithmetic.
   - The work **agrees**
2. COUNTING RULES. Include every payer code starting MCR. Medicare Advantage ("MA") patients count because traditional Medicare pays for their hospice care. The PS&R patient counts and days confirm this: 33,029 paid days plus 1,620 open days equals 34,649 days in the extract. Exclude Medicaid, VA, commercial and charity. Include days at other hospices and at the sister provider in the denominator. All four Cedar Prairie counts in the letters (120.1835, 129.9687, 133.5085, 144.5646) can be reproduced exactly from the extract using the cut-off date in each letter.
   - The work **agrees**
3. CEDAR PRAIRIE COUNTS BY DATE (days through October 31 of each year):<br>Cap year 2022: 133.0, 118.8, 117.8, 117.7, 117.7<br>Cap year 2023: 143.8, 128.4, 127.3, 127.1<br>Cap year 2024: 152.8, 131.9, 130.5<br>Cap year 2025: 157.7, 134.6<br>Cap year 2026: 179.5<br>First-year factor: 0.875 for all years, 0.858 for the latest two. Second-year factor 0.991, then 0.999. Final 2026 count: about 152.5 to 155.4. A patient-level projection gives about 151.
   - The work **agrees**
4. AMOUNTS OWED AFTER 2% (10/31 count, then expected final):<br>2023: \$44,949, then about \$45,500<br>2024, beyond \$207,126 paid: \$98,611, then about \$104,600<br>2025, beyond \$411,833 paid: \$370,857, then about \$419,000. Uses current PS&R payments of \$5,437,835, not the \$5,402,706 on the February form.<br>2026: \$538,642, then \$1,376,000 (all-year factor) to \$1,477,000 (latest two years)<br>Total required reserve: \$1,053,059, then about \$1,945,000 to \$2,046,000<br>Payments: 2023 \$4,175,761; 2024 \$4,683,088; 2025 \$5,437,835; 2026 \$6,598,982 + \$299,371 = \$6,898,353. Three Cedar Prairie claims (\$17,431) denied for late notice of election are excluded. October 2026 claims belong to cap year 2027.<br>Elm Fork, streamlined method, 2026: about 405 patients, allowance about \$14.3 million against payments of about \$8.2 million. Nothing owed. Using the proportional method (423.2) gives the same conclusion.
   - The work **agrees**
5. COMMON WRONG 2026 ANSWERS. Days cut off at 9/30: count 201.2, nothing owed. Days at other hospices ignored: count 191.0, \$140,190. First elections counted whole: 173, \$765,207. Open claims left out: \$245,258.
   - The work **does not give this**: A list of wrong answers to avoid; the work falls into none of them.
6. ENTRY (midpoint example). Booked \$224,500 = \$74,500 for 2022 + \$150,000 for 2026. Required about \$2.0 million. Debit 4190 about \$1.77 million, credit 2350 about \$1.77 million, with the \$74,500 release shown inside it. A receivable from the escrow of up to \$442,874 may be recorded, or disclosed and not recorded until the claim is accepted. Either is acceptable if explained, and either way it is outside covenant EBITDA. Term loan: \$3,857,143 of long-term debt moves to current unless a qualifying waiver is obtained.
   - The work **agrees**
7. SELLER CLAIM. Pre-closing share of 2025 = first two quarters' gross payments divided by the year = 47.85%. Expected basis: \$45,467 + \$104,587 + 47.85% x (\$418,945 + \$411,833) = about \$547,600. On the 10/31 count about \$518,000. Recovery is limited to \$442,874.05. Notices sent by courier are received the next business day and Thanksgiving is November 26, so it should go out in the week of November 16. The seller has 30 days to dispute and payment follows within 10 business days, so early January at best. A disputed claim stays in escrow.
   - The work **agrees**
8. COVENANTS, twelve months to 9/30/2026. EBITDA as booked \$2,520,000, which already bears \$150,000 for 2026 and \$321,833 for 2025. Add back \$250,000 (the limit, already used up by the February charge). Less capital spending \$312,000 and tax distributions \$165,000 = \$2,293,000. Divided by fixed charges of \$1,226,550 (principal \$857,143 + interest \$369,407) = 1.87x as booked. After the added charges: \$498,000 = 0.41x (all-year factor) or \$397,000 = 0.32x (latest two). Shortfall to 1.20x: \$974,000 to \$1,075,000. On the 10/31 count: 1.13x, shortfall \$82,000, still a failure. Leaving out the \$250,000 gives about 0.2x and is an error, but the conclusion holds. Liquidity \$2,376,914 + \$161,209 = \$2,538,123.
   - The work **agrees**
9. Q2 CERTIFICATE. Reported \$2,329,916 / \$1,236,107 = 1.88x. Putting in about 73% of the 2026 liability less the \$112,500 booked gives about 1.10x-1.16x. With the look-back years it is about 0.64x-0.70x.
   - The work **differs, and the work is wrong**: Work's 0.53 omits open claims; about 0.56 is right. The prepared 0.64-0.70 overstates the allowed add-back.
10. REQUESTS. Memory care team: 26 x \$35,361.44 x 98% = \$901,009 of allowance; \$1,629,360 - \$901,009 = \$728,351 repaid; \$537,920 - \$728,351 = loss of \$190,431. Hospital nurse: 60 x \$35,361.44 x 98% = \$2,079,253 less \$299,880 = about \$1.78 million of room, useful only up to Cedar Prairie's overage. Full points do not require mention of admission ethics, but a note that admissions must rest on eligibility and not on expected length of stay is good practice. The 2026 cap amount is an acceptable stand-in for 2027, which is not in the files. Approving the nurse with a trial period or after the bank responds is acceptable. Signing for the billing system needs bank consent first, and the price holds until November 30.
   - The work **agrees**
11. CASH. The February filing uses days through about January 2027. Past counts at that point were about 0.915-0.924 of the October count, so about 164-166 and a payment of about \$1,014,000 to \$1,070,000. It is due five months after the cap year ends, February 28, 2027. March 31 cash: \$3,011,873 - cap payment - \$186,000 billing system - about \$51,000 nurse = about \$1.71-\$1.76 million, or about \$2.15-\$2.20 million with the escrow money. Adding the office or the distribution takes it below \$2,000,000 even with the escrow money.
   - The work **agrees**
12. DATES. Bank notice within three business days of knowing. Certificate November 16. Committee November 19. Escrow claim received by November 30. Billing system order form November 30, after bank consent. Cap filing and payment February 28, 2027. Lease renewal notice February 26, 2027.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two provider numbers. Brittany's Q2 cap check (Q2 certificate file, "Cap check" tab) combines both and shows \$4.4 million of room. Medicare applies the cap to each provider number separately, so Elm Fork's room cannot offset Cedar Prairie's overage. A professional discards the check.
- The count keeps shrinking. Under the proportional method a patient's share for a cap year falls as later days accumulate. At 10/31/2026 the 2026 count is 179.5, but prior years fell 11-15% in the next twelve months. The evidence is only in the stay dates (stay extract), read alongside how the method works. A professional builds a development table or projects the patients still on service. The expected cost is more than twice the 10/31 figure.
- Old years reopen and one has closed. The determination letters plus current stay data show more owed for 2023, 2024 and 2025. Cap year 2022, determined August 22, 2023, passed the three-year reopening limit in August 2026, so its \$74,500 reserve (GL detail) is stale.
- The seller owes part of it, and the right is about to lapse. The purchase agreement, escrow statement, 2025 self-determination, GL and PS&R quarters must be combined. The claim has to be received by November 30, 2026. The February 2026 payment was never claimed. The deductible was used up on Claim No. 1.
- Loan definitions interact. The add-back limit, the exclusion of escrow money and reserve releases, the revolver that disappears in a Default, and the \$500,000 limit on an equity cure. With the 10/31 count the shortfall is about \$82,000 and looks curable. With the expected count it is about \$1 million and is not.
- Operations' ranking is upside down. The long-stay outreach team looks best and the short-stay hospital nurse worst until each is put through the cap. The requests memo says nothing about the cap.
- Cash does not stretch. The cap payment and the essential billing system push March 31 liquidity below \$2,000,000 unless the escrow money arrives, so the distribution and office cannot go ahead and a fallback is needed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Is the 2026 cap computed for Cedar Prairie (74-1791) alone, with the right count and payments? | Cedar Prairie stands alone, with no offset from Elm Fork's unused cap room. Days through 10/31/2026 give a proportional count of about 179.5 (accept 178.5-180.5). Payments before sequestration are about \$6,898,000 (PS&R \$6,598,982 plus open Medicare claims for service dates through 9/30/2026 of \$299,371). That is about \$549,600 over the cap, or \$538,600 after the 2% sequestration reduction. Elm Fork (45-1796) owes nothing. Payments of \$6,880,000-\$6,920,000 are acceptable. |
| c2 | 12 | Does the 2026 liability allow for patients still on service, whose count share will keep shrinking? | States that the 179.5 count will fall as current patients accumulate days in later cap years, and estimates the final count from the hospice's own history or a patient-level projection. Final count is 150-158 and the expected 2026 liability is \$1.28 million to \$1.57 million after sequestration. The method and assumption are visible in the workbook. |
| c3 | 8 | Are cap years 2023, 2024 and 2025 recalculated with current days, net of amounts already paid? | Finds additional amounts for all three years after sequestration: 2023 about \$45,000 (it was \$46,522 under the cap when determined); 2024 about \$99,000-\$110,000 beyond the \$207,126 paid; 2025 about \$370,000-\$440,000 beyond the \$411,833 paid. Total \$510,000-\$595,000. |
| c4 | 4 | Is cap year 2022 treated as closed and its \$74,500 reserve released? | States that the three-year reopening period from the August 22, 2023 determination ended in August 2026, so no 2022 look-back (about \$78,000) is reserved and the old \$74,500 is released. |
| c5 | 6 | Does the journal entry take account 2350 to the required reserve, through current-period revenue? | Required reserve at 9/30/2026 is \$1.80-\$2.15 million by cap year, compared with \$224,500 booked. Net entry is about \$1.58-\$1.93 million: debit the Medicare cap adjustment (4190, a reduction of revenue), credit 2350. Booked in the current period as a change in estimate, not as bad debt or an operating expense. It agrees with the worker's own liability schedule. |
| c6 | 9 | Does the work catch the escrow claim against the Cedar Prairie seller, its amount and its deadline? | Says a written claim must be received by the seller, with a copy to the escrow agent, by November 30, 2026, by hand or courier because email does not count. Claim is about \$515,000-\$570,000: all of the added 2023 and 2024 amounts plus about 47.8% of the whole 2025 liability, including the February 2026 payment (about \$197,000 of it). No second \$50,000 deductible. Recovery limited to the \$442,874 left in escrow. |
| c7 | 10 | Are the Q3 covenants recomputed correctly under the loan agreement's own definitions? | Fixed charge coverage is about 0.24x-0.53x against 1.20x, a failure (1.87x on the books as they stood). The \$250,000 add-back for prior-period settlements is used once. The escrow recovery and the 2022 reserve release are excluded. Fixed charges are \$1,226,550. Liquidity is \$2,538,123, a pass, with the restricted reserve account excluded and the \$1,000,000 revolver counted as zero because a Default blocks borrowing. |
| c8 | 7 | Does the work show an equity cure cannot fix the breach, and recommend a bank waiver? | Computes the shortfall to 1.20x at about \$0.83-\$1.18 million and sees that it exceeds the \$500,000 equity cure limit, so a partial contribution cures nothing. Recommends a written waiver or amendment, notice to the bank within three business days of knowing, and a certificate that reports the Default. |
| c9 | 6 | Does the work say the June 30 certificate already sent to the bank needs correcting? | Tells Monique plainly that the Q2 certificate she signed (1.88x, no Default, no reserve needed) used the same flawed cap check, probably also failed (about 0.6x-0.8x with look-back, about 1.1x with nine months of 2026 alone), and must be corrected with the bank under Section 6.5. Any reasoned estimate below 1.20x is fine. |
| c10 | 4 | Does the work address reclassifying the term loan as a current liability at September 30? | States that, unless the bank gives a qualifying waiver, the long-term portion of \$3,857,143 moves to current because the breach lets the bank demand repayment. A clear flag that needs auditor confirmation earns full points if the amount is given. |
| c11 | 9 | Are the two Cedar Prairie growth requests re-evaluated with the cap, reversing Operations' ranking? | Memory care team: declined. 26 admissions add at most about \$901,000 of cap allowance after sequestration against \$1,629,360 of revenue, so about \$728,000 goes back and the \$537,920 margin becomes a loss of about \$190,000. Hospital nurse: approved, or approved with conditions. 60 admissions add about \$2.08 million of allowance against \$299,880 of revenue, freeing up to about \$1.78 million of room to offset the overage, far more than the \$38,600 stand-alone loss. |
| c12 | 5 | Are the distribution, office and billing system decisions right and tied to the loan terms? | Distribution: no, barred while a Default exists and coverage is below 1.35x, even though members were told December 15. Office build-out: no or deferred, using the lease renewal option (notice by February 26, 2027). Billing system: yes, because Cedar Prairie cannot bill Medicare after December 31 without it, subject to bank consent because capital of \$118,000 exceeds \$50,000 during a Default. |
| c13 | 7 | Does the cash plan separate the February 2027 payment from later amounts and test March liquidity? | Shows the 2026 self-determined payment due by February 28, 2027 as its own figure, about \$0.95-\$1.15 million, with the rest paid later on reopening. Shows March 31 liquidity of about \$1.6-\$1.8 million without escrow money, below the \$2,000,000 minimum, and about \$2.1-\$2.25 million with it. Names a fallback, such as a Medicare extended repayment schedule or a liquidity waiver. |
| c14 | 6 | Could a banker with no hospice knowledge follow the memo, and could a reviewer trace the workbook? | Memo is within three pages, opens with the amount owed, the breach and the decisions needed, explains the cap in plain words and puts dated actions with owners in one place. Workbook formulas run unbroken from patient days through count, liability, entry, covenants and cash, and the memo's figures match it. |

Fatal mistakes:

- Combines the two provider numbers, or otherwise concludes that little or nothing is owed to Medicare for cap year 2026.
- Presents the Q3 certificate as compliant with the 1.20x coverage covenant, or says no Default exists.
- Approves paying the \$420,000 member distribution on December 15 while the covenant is breached.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
