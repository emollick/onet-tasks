Agnieszka,

Do not book the Stratum number. Book a net liability of **$10,954,095** instead of $11,089,741, by manual entry. The workbook, the memo (two pages, written for Omar) and the model code are ready.

**Why not book it, when the totals are only $135,646 apart?** Large errors in Stratum happen to cancel in the total, but not on the balance sheet. Non-current assets are understated by $5.35 million and non-current liabilities by $5.07 million. Both are over the $2.0 million materiality amount. The 1% portfolio test passes at 0.15% only because it nets; eight deals fail the $300,000 test.

| Cause | June 30 effect (incl. credit) | Quarters |
|---|---|---|
| July gas priced on the August contract | +$567,409 | Q1, Q2, probably earlier |
| Average-price oil options, wrong since release 9.4: collars and puts | +$1,658,111 | Q2 only |
| Same error on the two extension rights | –$7,810,345 | Q2 only |
| Oil average taken from one contract all month | +$1,715,941 | Q1, Q2, probably earlier |
| Extension rights valued as twelve options, not one | +$3,894,467 | Q1, Q2 |
| Two Hollis & Rhine companies netted as one | +$103,773 | Q1, Q2 |
| Discounting to month-end, too small to matter | +$6,292 | Every quarter |

I reproduced Stratum's value on all 507 legs to within $1 before changing anything, so no difference is left unexplained.

**Before you forward the memo:**

1. **March 31 was also misstated.** We booked a net asset of $21,021,037; I support $25,301,724, which is $4.28 million higher. Winona's check passed because it used Stratum's own inputs. Omar and Katherine need to decide with the auditors how to correct it. If nobody does, the $4.28 million falls into second-quarter earnings.
2. **The largest judgement is the volatility on the two extension rights.** The other common method would cut the liability by $1.39 million, but would not make Stratum's number bookable. Union Prairie's mark is within $64,000 of mine. Ostrander's statement leaves its extension out, so that $6.0 million (before credit) has no outside check. Please have Treasury ask Ostrander for it.
3. **I could not value December 31, 2025.** Two of the errors probably affected it, but the folder has no price curve for that date.
4. **Cordillera's statement is dated June 29, not June 30.** I compared it with my estimate of that day's prices.

The auditors can type any Leg ID on the "Leg check" sheet to see that leg recomputed step by step. All eleven assumptions are on the "Assumptions" sheet with dollar effects. The "Reviewed by" line is blank for you.

Files are in output/:
- Q2_2026_FV_Verification.xlsx
- Q2_2026_FV_Memo.docx
- model/fv_model.py
- model/build_workbook.py
