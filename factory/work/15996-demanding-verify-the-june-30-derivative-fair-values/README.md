# Verify the June 30 derivative fair values: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/13-business-and-finance/13-2099.01-financial-quantitative-analysts/15996-demanding-verify-the-june-30-derivative-fair-values/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/13-business-and-finance/13-2099.01-financial-quantitative-analysts/15996-demanding-verify-the-june-30-derivative-fair-values/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [Q2\_2026\_FV\_Memo.docx](output/Q2_2026_FV_Memo.docx) · Word document, 41 KB
- [Q2\_2026\_FV\_Verification.xlsx](output/Q2_2026_FV_Verification.xlsx) · Excel workbook, 689 KB
- [model/build\_workbook.py](output/model/build_workbook.py) · Python code, 86 KB
- [model/fv\_model.py](output/model/fv_model.py) · Python code, 20 KB

## The covering note the AI wrote with it

Agnieszka,

Do not book the Stratum number. Book a net liability of **$10,954,095** instead of $11,089,741, by manual entry. The workbook, the memo (two pages, written for Omar) and the model code are ready.

**Why not book it, when the totals are only $135,646 apart?** Large errors in Stratum happen to cancel in the total, but not on the balance sheet. Non-current assets are understated by $5.35 million and non-current liabilities by $5.07 million. Both are over the $2.0 million materiality amount. The 1% portfolio test passes at 0.15% only because it nets; eight deals fail the $300,000 test.

| Cause, in the order fixed | June 30 effect (incl. credit) | Quarters |
|---|---|---|
| 1. First-month gas already settled, but priced on the next contract: August for July at June 30, May for April at March 31 | +$567,409 | Q1, Q2, probably earlier |
| 2a. Average-price oil options, wrong since release 9.4: collars and puts | +$1,658,111 | Q2 only |
| 2b. Same error on the two extension rights | –$7,810,345 | Q2 only |
| 3. Oil average taken from one contract all month | +$1,715,941 | Q1, Q2, probably earlier |
| 4. Extension rights valued as twelve options, not one | +$3,894,467 | Q1, Q2 |
| 5. Discounting to month-end, too small to matter | +$6,292 | Every quarter |
| 6. Two Hollis & Rhine companies netted as one | +$103,773 | Q1, Q2 |

Read 2b and 4 together. The split between them depends on the order of fixing; the total does not. Net, Stratum understates the June 30 extension liability by about $4.0 million before credit.

I reproduced Stratum's value on all 507 legs to within $1 before changing anything, so no difference is left unexplained.

**Before you forward the memo:**

1. **March 31 was also misstated.** We booked a net asset of $21,021,037; I support $25,301,724, which is $4.28 million higher ($3.7 to $5.2 million under the other extension assumptions I tested). Non-current derivative assets were about $2.74 million too low. Omar and Katherine need to decide with the auditors how to correct it. If nobody does, the $4.28 million falls into second-quarter earnings.
2. **Omar has an entry from the March 31 ledger balances to June 30**, with and without the March 31 correction. Three things to settle before he posts on Friday:
   - I had to re-create the March 31 split between the four lines, so he must agree it to the ledger.
   - The June 30 column is the target. If the June 11 premium on put WM-26-0029, settlements or anything else has been posted to the derivative accounts since March 31, the entry is June 30 less the current ledger balance, line by line.
   - The other side of the March 31 correction (entry B) is not second-quarter earnings. He, Katherine and the auditors must decide where it goes before B is posted. If that is still open on Friday, he posts A, and second-quarter earnings carry the $4.28 million until it is settled.
3. **The second-quarter change in fair value is not the earnings charge.** Recorded fair value fell $36.26 million if March 31 is corrected and $31.98 million if it is not. Omar still has to add the premium on WM-26-0029; the amount is not in the folder and must come from Treasury. He also has to include April to June settlements, about $3.3 million in our favor on my estimate. Anything already posted to the derivative accounts is picked up by the entry and should not be added twice.
4. **June settlements are booked separately, not as one net figure.** They were unpaid at June 30 and are not in the balances above. I estimate $2.87 million receivable from Larkmoor, Cordillera and Hollis & Rhine Energy, and $0.82 million payable to Ostrander and Union Prairie. That is before gas basis swap WM-25-0135, roughly $0.1 million in our favor. Agree the amounts to Treasury's statements.
5. **The largest judgement is the volatility on the two extension rights.** The other common method would cut the liability by $1.39 million, but would not make Stratum's number bookable. Union Prairie's mark is within $64,000 of mine. Ostrander's statement leaves its extension out, so that $6.0 million (before credit) has no outside check. Please have Treasury ask Ostrander for it.
6. **The quarterly check needs to change, and that action is yours in the memo.** Winona's first-quarter check passed because it used Stratum's own inputs. It should take terms from the confirmations and prices from Treasury's file. The auditors will ask whether earlier quarters were checked the same way.
7. **I could not value December 31, 2025.** Two of the errors probably affected it, but the folder has no price curve for that date.
8. **Cordillera's statement is dated June 29, not June 30.** I compared it with my estimate of that day's prices.

The auditors can type any Leg ID on the "Leg check" sheet. Swaps, oil average options and gas options are rebuilt there from the market data. For the 24 extension legs, that sheet takes the forward, time and standard deviation from the "Extension" sheet, where they are built step by step. All eleven numbered assumptions are on the "Assumptions" sheet with dollar effects. The "Reviewed by" line is blank for you.

Files are in output/:
- Q2_2026_FV_Verification.xlsx
- Q2_2026_FV_Memo.docx
- model/fv_model.py
- model/build_workbook.py
