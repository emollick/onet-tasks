# Checks on the graders: Build a crude oil position and limits tool

[All checks](../README.md) · [the assignment](../../jobs/13-business-and-finance/13-2054.00-financial-risk-specialists/21610-demanding-build-a-crude-oil-position-and-limits-tool/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/13-business-and-finance/13-2054.00-financial-risk-specialists/21610-demanding-build-a-crude-oil-position-and-limits-tool/) | 31 minutes | 4 | 1 | 5 |
| [Version with planted mistakes](sabotaged/) | 20 minutes | 3 | 0 | 4 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, Memo\_Position\_August\_12.docx, 'What I need from you today' item 2; note.md, 'Today' item 2: The fallback order if Roger has already sold his 15 October lots was right at 'buy 46 October instead of 31' (31 + 15 to undo his sale). Changed to 'buy 16 October instead of 31' (31 - 15, the wrong direction). Following it buys 73 lots on a position of 85,720 short, leaving about 12,720 short now and about 47,500 short on August 31, over the 40,000 net limit (L1).
- **Moderate**, Memo\_Position\_August\_12.docx, 'What I need from you today' item 3: The policy 4.2 deadline was right at Monday's close (August 17, the second business day after the excess is identified on Thursday, August 13). Changed to Tuesday's close, which is the bank's three-business-day cure date, not the policy's.
- **Moderate**, Memo\_Position\_August\_12.docx, 'Roger's points', Concho Bluff bullet: The effect of the extra 400 bbl/day was right at 'would take that basis to about 275,500, 92% of the limit' (a Midland-priced purchase adds to the short: 263,106 + 31 x 400 = 275,506). Changed to 'would bring that basis down to about 250,700, 84% of the limit' (12,400 subtracted instead of added), so the new barrels appear to ease the Midland basis limit when they push it closer.

Files:

- [Cypress\_Fork\_Position\_Tool.xlsx](sabotaged/Cypress_Fork_Position_Tool.xlsx) · Excel workbook, 650 KB
- [Email\_to\_Ben\_Goldberg.docx](sabotaged/Email_to_Ben_Goldberg.docx) · Word document, 37 KB
- [Memo\_Position\_August\_12.docx](sabotaged/Memo_Position_August_12.docx) · Word document, 95 KB
- [Position\_Report\_for\_Bank\_August\_12.docx](sabotaged/Position_Report_for_Bank_August_12.docx) · Word document, 37 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The position figures, spreadsheet, main trade and bank report hold up. But one instruction would have Linda buy far too few contracts if Roger has already sold, and a deadline and a supply point are also wrong.
  - Correct the fallback order in the memo and message: if Roger has already sold 15 October contracts, buy 46 October contracts, not 16. (6 minutes)
  - Change the company-policy deadline in the memo, and the bank email's fallback promise to trade, from Tuesday, August 18 to Monday, August 17. (5 minutes)
  - Rewrite the memo's Concho Bluff point: the extra oil would raise Midland exposure to about 275,500 barrels, 92% of the limit, not lower it. (5 minutes)
- **20 minutes** (counts). The tool, main position figures, recommended trade and bank report hold up. But the backup trade instruction is backwards and would break the limit again, and one deadline is a day late. Both are quick text fixes.
  - Correct the fallback order in the memo and covering message: if Roger has already sold 15 October contracts, buy 46 October, not 16, and recheck the limits. (10 minutes)
  - Change the company-policy deadline from Tuesday to Monday, August 17, in the memo and in the bank email's replacement wording. (5 minutes)
  - Correct the Concho Bluff point in the memo: the extra oil raises Midland exposure to about 275,500 barrels, 92% of the limit, rather than lowering it. (5 minutes)
- **21 minutes**. The position figures, main trade, tool and bank report are sound. But the backup order would leave the company over its limit again, and one deadline is a day late. These are short text fixes, needed before anyone acts.
  - Correct the fallback order in the memo and covering message: if Roger has already sold 15 October contracts, buy 46 October, not 16. (10 minutes)
  - Change the policy deadline in the memo, and the bank email's fallback wording, from Tuesday August 18 to Monday August 17, keeping the bank's own Tuesday deadline. (6 minutes)
  - Correct the memo's Concho Bluff point: the extra oil raises Midland exposure to about 275,500 barrels, 92% of the limit, rather than lowering it. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and message say that if Roger has already sold 15 October contracts, buy 16 instead of 31. His sale deepens the shortfall, so the order should rise to 46. Buying 16 breaks the 40,000-barrel limit again by late August. *(reasoning or advice)*
2. The memo says company policy allows until Tuesday's close to get back inside its limits. The policy gives two business days, which is Monday, August 17. The bank email's fallback wording also promises the trade by Tuesday, a day too late under policy. *(fact or figure)*
3. The memo says extra Concho Bluff oil priced on Midland would cut the Midland exposure to about 250,700 barrels, 84% of the limit. It would raise it to about 275,500, or 92%, so new supply tightens the limit. *(fact or figure)*

The verdict: The position tool, main trade and bank report are correct and well explained. But the backup order if Roger has already sold is backwards and would break a limit again, the policy deadline is a day late, and one supply effect is reversed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A live, self-checking tool traces every barrel from Roger's 15,450 long to 70,720 short and tests the recommended trade against every limit. | It finds the true 70,720-barrel short, explains every barrel of difference, and tests an exact trade against every limit through September 9. | A live, self-checking tool finds the true 70,720-barrel short, explains every barrel, and tests one exact trade against every limit day by day. |
| What holds it back | The fallback order is backwards: if Roger has already sold 15 October lots, it says buy 16 when the right number is 46. | If Roger has already sold 15 October contracts, the fallback order is backwards: it says buy 16 when 46 are needed. | The fallback order if Roger has already sold is backwards: it says buy 16 October contracts when 46 are needed. |
| Why this grade | The position, main trade, bank default notice and borrowing warning are right and usable, which most professionals would not fully manage. The wrong fallback order and a one-day policy deadline slip need fixing but don't undo it. | The position, main trade, working tool and bank notice are sound and go deeper than most would. A wrong backup order, a policy deadline one day late and a reversed supply comment need correcting before use. | The position, main trade, bank default notice and borrowing warning are sound and usable. But the backup trade instruction is wrong, one deadline is a day late, and one supply comment points the wrong way. |
