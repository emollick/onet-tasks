Adaeze,

I've done the committee memo (three pages, from you), the Excel scorecard that replaces Dylan's, and the code for Tuan to rerun.

**The answer is FS-26, Tuan's frequency and severity pair.** It needs one correction to turn its output into average dollars, but no refit.

- **By how much:** I tested on 24,856 customers enrolled since October, whom no model had seen. The ranking score measures how well a model sorts pets by cost; 0 is chance.

| Model | Ranking score |
|---|---|
| FS-26 | 0.334 |
| Larkmoor | 0.308 |
| GBM | 0.301 |
| TWD-26 | 0.296 |
| Current plan | 0.279 |

- **How sure:** FS-26 came first in all 2,000 random redraws of the pets. Its lead over Larkmoor is between 0.012 and 0.043. Second place is too close to call.

**Samuel should hear this before Thursday.** The GBM led Dylan's draft for two reasons that don't hold at a quote:
- It uses claims history, which a new customer doesn't have and the quote call doesn't send.
- It was partly fitted on the July to September test data.

It looks strongest on renewals, though that still needs a clean test.

**Terry:** Larkmoor's 0.68 is for averages of large groups of pets; ours are for one pet at a time. By Larkmoor's method on our data, FS-26 gets 0.93 and Larkmoor 0.75. He could point out that on new customers one pet at a time, Larkmoor is slightly ahead (1.5% to 1.0%). That gap is within chance, and the memo says so.

**Amanda:** this is what each model predicts per $1 of actual claims. Larkmoor is an index, so it has no dollar level.

| Model | Whole book | New customers |
|---|---|---|
| FS-26 | $0.89 | $0.98 |
| GBM | $0.87 | $0.65 |
| TWD-26 | $1.01 | $1.13 |
| Current plan | $0.44 | $0.58 |

The memo suggests she set the base loss cost on first-term business. That is my suggestion, so please check it with her first.

**For Tuan, before November 6:**
- **Correction:** build it into the factor tables. Without it, FS-26's lead over Larkmoor is no longer clear.
- **Older pets:** for new pets aged nine and over, claims are running at about 67% of what FS-26 predicts.
- **Age steps:** a dog's predicted cost jumps about 47% at its fifth birthday, so the steps need smoothing.

**What the data can't settle:**
- how new customers perform over a full first year
- whether a GBM without claims history would do better
- results for Idaho, Nevada and Utah
- 2027 cost levels

Larkmoor's price wasn't in the folder, so I haven't compared cost.

Files are in output/:
- loss_cost_memo.docx
- loss_cost_scorecard.xlsx
- code/loss_cost_comparison.py
- code/build_scorecard.py
- code/README.txt
