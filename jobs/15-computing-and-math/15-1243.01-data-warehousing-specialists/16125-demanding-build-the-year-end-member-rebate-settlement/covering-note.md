Donna, Julia,

The program year 2026 settlement is ready for sign-off. It pays members **$110,191.61 on July 10, in 33 checks**. Billings Hardware & Feed gets no check. Marlow held back $1,184.60 for its past-due account, so it ends up owing us $527.07. Tallgrass hasn't paid, so it isn't in this settlement.

I worked the settlement out a second time outside the rule scripts, and every member figure matched. The same rules also reproduce last year's posted figures to the cent. I tested posting, the Tallgrass run and next year's run on copies with made-up data.

**Donna, I need three answers from you:**
1. **By July 1: how much retention moves to operating?** The Board approved $12,000.00, but top-ups to the 1.50% minimum come out of the same retention. Only $11,019.34 is left after them. I recommend moving that now and the other $980.66 when Tallgrass pays.
2. **Before you sign off: is Billings in good standing?** Nothing in the policy or minutes defines the term. I assumed it is, because it hasn't withdrawn. If you say no, the total becomes $110,247.55 and Billings owes $861.04.
3. **Before you sign off: do top-ups go out now?** I assumed yes, counting Tallgrass at the 3% its terms call for. They get tested again when Tallgrass pays.

The memo also has one question for the Board's July 21 meeting.

**Two members are likely to call.** Seed returns credited after last year's settlement cost Howell Valley $1,230.00 and Rose $490.96.

**Julia:**
- **The runner had to change.** When a script failed, the old `run_rules.py` said it had rolled back, but it kept the partial changes. That is fixed, and the instructions list everything else that changed.
- **Rates are in files you can edit in Excel.** You won't need to touch any SQL.
- **Later loads are fine.** If the warehouse has had loads since June 19, run the draft on it with the same cut-off. You should get the same total.
- **Check the Marlow deposit.** Its advice shows $3.17 taken back for 2024-25, and the warehouse has $3.18. No member's figure depends on it.

Files are in output/:
- Settlement_memo_2026-06-26.docx
- Settlement_2025-26.xlsx
- sacriver_dw_PY2026_draft.db
- settlement_rules.zip (start with `HOW_TO_RUN.txt`)
