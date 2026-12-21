Christine,

I've put together the workbook, the prototype and the memo. The plan beats Hector's contribution target but misses both supporting KPIs.

| KPI | Today | Target | January plan | With Net 30 from April 20 |
|---|---|---|---|---|
| Contribution per cart | $23.85 | $28.50 | **$30.69** | $31.61 |
| Web completion | 28.8% | 40.0% | **38.5%** (misses by 1.5 points) | 43.3% |
| Assisted orders per 100 carts | 10.7 | 7.0 | **10.7** (misses by 3.7) | 6.4 |

**What we build**
- Guest checkout, tax exemption, freight handoff, and Apple Pay and Google Pay.
- Free ground shipping at $149.
- Two items I added that aren't on the backlog: a fix to the address check, and a small cart and review clean-up.
- It fits every column of Samir's days, but back-end and QA have nothing spare.

**Before Tuesday**
1. **The address check shouldn't wait for January.** Since October 5 it has refused 778 carts, every one with a suite, unit or floor line. That costs about $6,100 a week in contribution. It is only a setting.
2. **Samir needs to confirm one estimate.** The clean-up (1 front-end day, half a QA day) is my number. It is the first thing to drop if he disagrees.
3. **Otis has a counter-argument.** A January plan with Net 30 could meet all three targets on paper. It lands about $104,000 a year lower and depends on a phone redesign nobody has tested. The memo says so before he does.
4. **Hector's surcharge needs an outside check.** The card-brand and state rules are from my general knowledge, not the folder. Ask the processor and counsel to confirm them.

**Is Ravi right about phones?** Only about the payment step. There, 80% of phone guests get through, against 90% on desktop. At every other step guests do about the same on both. His headline gap counts visits, not carts.

**Prototype on your phone**
- Save the file and open it in Safari or Chrome; an email preview may not run it.
- "Fill this page" in the grey strip saves typing. That strip and the start page are not part of the build.
- I ran all three carts through to confirmation at phone and desktop screen sizes in Chrome, not on an actual phone:

| Cart | Choice | Total |
|---|---|---|
| Dana | Next Day Air | $224.49 |
| Dana | Free ground | $179.54 |
| Marlene | Illinois certificate attached | $412.85 |
| Marlene | Before the certificate | $447.32 |
| Luis | Parts only, oven goes to a quote | $158.31 |

**Style sheet:** I darkened the small grey and red text and made form text larger, so people can read it on a phone. I kept white on orange for the buttons, but the contrast is weak. Marketing should look at that.

Every assumption sits beside its number in the workbook. My assumptions about how the checkout behaves are listed at the top of the prototype's code for Samir.

Files are in output/:
- Committee_memo_R27-1.docx
- Checkout_prototype_R27-1.html
- Release_plan_R27-1.xlsx
