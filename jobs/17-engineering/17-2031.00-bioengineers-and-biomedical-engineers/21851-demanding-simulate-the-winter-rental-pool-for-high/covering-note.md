Judy,

The model, the workbook and the memo to Carl are ready. **Twenty units isn't the answer, so please hold the PO as written.** The best shot under $120k is 10 units plus the agency tech, the Saturday bench and the Tuesday/Thursday van, for $108,166.

| Mix | Cost | Dec | Jan | Feb | Chance all three months make 95% |
|---|---|---|---|---|---|
| 20 units | $118,000 | 88% | 58% | 61% | under 1% |
| **10 units + tech + Saturdays + van** | **$108,166** | **99%** | **95%** | **95%** | **about 41%** |
| 15 units + tech + van | $126,590 | 99% | 96% | 96% | about 50% |
| 15 units + all three | $137,666 | 99% | 97% | 97% | about 59% |

Month columns are the average share of requests delivered on time.

**Why not 20:** since Norvane's April bulletin, a unit ties up the bench for 1:53 instead of 1:15, then has to dry overnight. The bench can do about 6 or 7 HF60 jobs a day, not Carl's 16, so extra units just wait in line.

**How sure I am**
- **Very sure** that 20 units alone is wrong. I ran 17 what-ifs, and the 10-unit plan led the other leading mixes under $120k in all of them.
- **Not sure** we make 95% even with the plan. With last winter's calls plus Edgecombe, the chance is about 67%. With calls like the winter before, it's about 2%.
- **Against the last two winters**, the model came within about a point for each winter as a whole. Single months were off by up to 8 points.

**Before October 2**
1. Will Carl go over $120k? Going $6,590 over gets about even odds, but the PO becomes 15 units.
2. What do Norvane's seal kits and brushes cost? Every turn now needs one of each, and the bulletin gives no price. They aren't in my costs. The plan leaves $11,834, or about $24 a turn.
3. Could Joseph and Ama start a second job during the 55-minute heat cycle? The log shows nobody does now. It's free and helps a little, but it doesn't rescue the 20-unit plan.

**Please check**
- I assumed this winter's demand is the average of the last two, plus Edgecombe.
- I read callbacks from Madison's notes. The workbook shows how I took each line.
- I couldn't put a dollar figure on the 8% credit because rental charges weren't in the folder.
- The memo is dated just "September 2026", so add the day when it goes out.

**To rerun it:** run `python hf60_sim.py`, then `python make_workbook.py`. Units, bench setup and dates are in `settings.ini`, and the README covers next year. The main run takes 5 to 20 minutes. Adding the what-ifs can take up to an hour.

Selam

Files are in output/:
- HF60_memo_to_Carl.docx
- HF60_winter_results.xlsx
- model/
