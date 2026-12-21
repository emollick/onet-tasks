# Review research on warehouse order batching

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 23986 of [Operations Research Analysts](../../../jobs/15-computing-and-math/15-2031.00-operations-research-analysts/README.md)

> **O\*NET task:** Review research literature.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The studies in this assignment and their results are invented. They are not evidence of anything.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-2031.00-operations-research-analysts/23986-everyday-write-the-pickup-window-literature-review/README.md).

| What was asked | Review six supplied papers on warehouse order batching and report how much pick labor a farm-store chain's picking zone could expect to save, for managers and modelers. |
|:---|:---|
| Employer (invented) | Loup River Farm & Home, Grand Island, NE |
| To hand over | Word literature review with evidence table |
| Time a person needs from scratch | **17 hours** (three estimates: 16, 17, 17) |
| Left for a person after the AI | **50 minutes**, so 95.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 42 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **#or-ep2-batching, Tuesday, October 13, 2026**
>
> **Layla Davis** 8:12 AM  
> Yasmin, I need the literature review on order batching for EP-2. One Word document, to me by noon Friday. I read it first. Then it goes to Rosemary Aguilar (VP Distribution) for Monday's WMS steering meeting.
>
> **Layla Davis** 8:14 AM  
> The question: in a manual each-pick zone like EP-2, what does published research say we'd save by batching orders by proximity instead of first come, first served, and how much of that carries over to us?
>
> **Layla Davis** 8:17 AM  
> Why now: Corvane's WMS deck promises "up to 78% less walking" and cites Deshmukh et al. Rosemary asked if we'd see that. Answer her directly.
>
> **Layla Davis** 8:23 AM  
> What I want in it:
> - The answer up front, half a page, readable on its own
> - How the papers were found and chosen, briefly
> - An evidence table, one row per study: setting, what it was compared with, method, result as reported, and that result restated as % change in EP-2 pick hours against our current rule. Show the conversion.
> - Findings by issue, not paper by paper: what drives the size of the saving, order waiting time and cut-offs, aisle congestion, storage, simulation against the real floor
> - How much weight each study can bear, and why
> - The range I should start with in the pick module model, and what the research leaves open
> - References
>
> Six pages at most, not counting the evidence table. Give the page or table for every number you take from a paper. No dollar figures and no software recommendation.
>
> **Josiah Delgado** 8:31 AM  
> Everything's in the folder: the six papers, my search log, and Juan's EP-2 fact sheet from September.
>
> **Layla Davis** 8:33 AM  
> The search is closed. Work from those six. Don't cite anything we don't have in full text.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EP2\_batching\_search\_log.xlsx](inputs/EP2_batching_search_log.xlsx) · Excel workbook, 11 KB
- [EP2\_fact\_sheet\_rev4.docx](inputs/EP2_fact_sheet_rev4.docx) · Word document, 39 KB
- [P01\_Lindqvist\_2021.pdf](inputs/P01_Lindqvist_2021.pdf) · PDF, 141 KB · marked "simulated" for this repository
- [P02\_Castellano\_2023.pdf](inputs/P02_Castellano_2023.pdf) · PDF, 115 KB · marked "simulated" for this repository
- [P03\_Deshmukh\_2022.pdf](inputs/P03_Deshmukh_2022.pdf) · PDF, 151 KB · marked "simulated" for this repository
- [P04\_Okonjo\_2019.pdf](inputs/P04_Okonjo_2019.pdf) · PDF, 102 KB · marked "simulated" for this repository
- [P05\_Marchetti\_2024.pdf](inputs/P05_Marchetti_2024.pdf) · PDF, 155 KB · marked "simulated" for this repository
- [P06\_Hollis\_2020.pdf](inputs/P06_Hollis_2020.pdf) · PDF, 106 KB · marked "simulated" for this repository

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EP2\_order\_batching\_literature\_review.docx](output/EP2_order_batching_literature_review.docx) · Word document, 130 KB

EP2\_order\_batching\_literature\_review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="EP2_order_batching_literature_review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="EP2_order_batching_literature_review.docx, page 2" width="420"></a>

Covering note. The graders did not see it.

> Layla, the EP-2 batching literature review is ready. It runs five pages, plus two for the evidence table, with page or table references throughout.
>
> **Answer for Rosemary:** No, EP-2 would not see 78% less walking. The research supports **8% to 12% fewer pick hours** than our current rule. I suggest starting the model at 10%, about 13.5 of our 135 pick hours a day.
>
> - **Where the 78% comes from:** Deshmukh et al. compare against a picker collecting one order per trip. We already put 12 on a cart. Measured against first come, first served, their own tables show 31% less walking from batching alone. With new pick routes as well, it is 41%.
> - **In pick hours:** Walking is 48% of EP-2's pick hours, so those figures become 15% and 20%, in simulation only.
> - **What a real floor showed:** The one field study measured 9.6% fewer labor hours, about three-quarters of what its own plan implied.
>
> **Judgment calls to check before it goes to Rosemary:**
> - **The range is our estimate.** No paper states it. It applies the field study's three-quarters ratio to the simulation results, and that ratio comes from one site with wide aisles.
> - **Congestion paper (Marchetti):** I used its 6-picker results even though we have 18 pickers. Our 5% waiting share matches that row, and the authors advise matching on waiting share.
> - **Storage paper (Hollis):** It assumes 144 open orders, about twice our median. I scaled its result down and show both figures.
> - **Early morning and after 3:00 PM:** EP-2 has under 20 orders open then, and no paper tests a 12-order cart with so few. The 10% is a whole-day average and shouldn't be applied hour by hour.
>
> **Two things to know before Monday:**
> - One Deshmukh author discloses paid advisory work for a warehouse software supplier. The paper doesn't name the supplier, and the review says only that.
> - Corvane's deck wasn't in the folder, so I worked from your quote. Please check that the deck's wording matches it.
>
> The file is `output/EP2_order_batching_literature_review.docx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers the 78% claim directly, and the figures I checked match the papers. The 8% to 12% range also sits close to the one real warehouse measurement, so the loose explanations behind its ends change no decision.
- **Nothing** (the middle answer). It answers the 78% question directly, and the figures I checked match the papers. The one real-world study supports the 8% to 12% range and 10% start. The confirmed faults are small and wouldn't change the decision.
- **Nothing**. It answers the 78% question directly, and the figures I checked match the papers. The 8% to 12% range is backed by the one real-floor study. The confirmed slips are small and would not change anyone's decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **42 minutes**
  - Take pickers' waiting time off the low and high cases too, then correct the modeling advice, starting-values table, chart band and opening summary wherever the range changes. (30 minutes)
  - Base the high case on the 80-order result, or state why 55 orders was chosen and that 80 gives about 13.5%, and correct the source note in the table. (12 minutes)
- **50 minutes** (counts)
  - Take added waiting off the low and high cases too, then update the range, its daily figures, the chart band and the modeling advice everywhere they appear. (35 minutes)
  - Base the high case on the 80-order row, or explain why 55 orders was used, and correct the source note and any figures that follow from it. (15 minutes)
- **50 minutes**
  - Subtract picker waiting from the low and high cases as the middle case does, then update the range in the summary, Table 3, chart and modeling advice. (35 minutes)
  - Rebuild the high case from the 80-order result, adjusted for waiting like the others, or explain in Table 3 why the 55-order result was used instead. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The modeling advice says the 8% to 12% range already allows for pickers waiting on each other. Only the 10% middle case does. The low and high cases come from studies that ignore waiting; allowing for it would lower them to about 7% and 10%. *(reasoning or advice)*
2. The 12% high case rests on a simulation with 55 open orders, fewer than EP-2's usual 76, and does not say why. The row the review itself calls closest to EP-2, 80 orders, gives about 13.5% by the same method. *(reasoning or advice)*

Slips that would do no harm:

1. The chart caption says the lines show results across the list sizes tested. Hollis and Rautio tested only one size, 144 orders. Their 13.6% dot is the review's own scaled estimate, which the caption should say. *(wording)*

The verdict: The review answers the 78% claim directly and correctly, converts all six studies accurately with page references, and gives a sensible 10% starting figure. Its low and high cases are less well supported: they leave out picker waiting, and the high case's basis is unexplained.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It answers the 78% claim at once and restates every study against EP-2's own rule and walking share, with the arithmetic shown. | It answers the 78% question directly, then restates all six studies as EP-2 pick hours against the current rule, with every conversion shown. | It answers the 78% claim directly, showing it assumes one order per trip, and restates every study against EP-2's current rule with visible arithmetic. |
| What holds it back | The low and high cases are built on a different footing from the middle one, and the note that the range covers waiting is wrong for them. | The low and high cases are built unevenly: they leave out picker waiting, though the text says it is included, and the high case's order count is unexplained. | The low and high model cases leave out picker waiting though the text says it is included, and the 12% case rests on an unexplained row choice. |
| Why this grade | The vice president gets a direct, correct answer and a usable 10% starting figure, with the sources I checked quoted accurately. The flaws shift the range's ends by a point or two and would not change the decision. | It exposes the supplier's misleading baseline, uses the field study's net result and gives a usable 8% to 12% range with page references. The flaws shift the range's ends slightly but leave the 10% starting figure sound. | It answers the executive's question plainly, converts all six studies correctly and cites pages throughout. The range's ends are loosely justified, but the error is about a point and the field study supports the range. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Deshmukh restated against FCFS from its Table 1 (72 orders): 30.5% batching only, 41.3% full method; 14.7% and 19.8% of EP-2 hours. Matches.
- Castellano conversion: 1-1/1.106 = 9.6%, interval 7.4% to 11.7%; plan 27% x 46% = 12.4%, ratio 0.77. Matches.
- Lindqvist rows (2.5 lines, 12-order cart) and the straight-line readings at 45 and 110 open orders: correct.
- Marchetti 6-picker class-based conversion: -15.4 + 1.7 + 0.3 = -13.4%; the 1.5 s variant gives -12.5%. Correct.
- Hollis and Okonjo table figures and x 0.48 conversions: correct.
- Table 3 pick hours, lines per hour and walking seconds at 8%, 10% and 12%: correct.
- Early-weeks figure net of Zone B: 4.5% fewer hours. Correct.
- Derivation of each Table 3 case traced to its source paper: Low and High come from papers with no picker waiting, and High uses a different order-list size from Table 1.
- Page and table citations checked against the six PDFs: no wrong ones found.
- Search counts (38, 7, 19, 6, 6) and screening roles against the log: match.
- EP-2 figures against fact sheet rev 4, including its date: match.
- Length: 7 pages, 2 of them the evidence table, so within the six-page limit. No dollar figures or software recommendation. All requested sections present.
- All seven page images and Figure 1: legible, and plotted values match Table 1.

Inspector 2:

- Worked out the answer from the six papers and the fact sheet first. The 8-12% range and the direct 'no' on 78% are in the right region.
- Checked every study figure, page and table reference in Table 1 against the PDFs. All matched.
- Recalculated every conversion in Table 1 (x 0.48, 1 - 1/(1+g), activity split). All correct.
- Recalculated the Deshmukh restatement against FCFS (30.5%, 41.3%, 17.2%). Correct.
- Recalculated the field ratio (0.77), the early-weeks figure (4.5%) and the interpolations at 45 and 110 open orders. Correct.
- Recalculated the pick hours, lines per hour and walking seconds in Table 3. Correct.
- Traced where each case in Table 3 comes from. The low and high cases leave out waiting, and the high case uses a pool below EP-2's median.
- Compared the Figure 1 points and lines with Table 1. The values match, but the caption is wrong for Hollis.
- Compared the search counts, criteria and names with the search log. Correct.
- Compared the EP-2 facts, revision and date with the fact sheet and its footer. Correct.
- Checked the brief's items: all sections present, 5 pages outside the evidence table, no dollar figures, no software recommendation, only the six papers cited.
- Looked at all seven page images. Nothing is cut off, overlapping or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Vendor's 78% claim: the 78.5% in Deshmukh et al. (Tables 1-2, n=72) is distance against single-order picking. FCFS carts of 8 already give 63.3% of that. Against FCFS with S-shape routes, which is EP-2's current rule, the joint method cuts distance 41.3% (1 - 1,872/3,189; 39.2% at n=48, 33.5% at n=24). Times EP-2's 48% travel share, that is about 19.8% of pick hours, before congestion, compliance and due times. Savings batching alone with S-shape routes is 30.5% of distance (1 - 2,215/3,189), about 14.7% of hours. So EP-2 should not expect 78%.
   - The work **agrees**
2. Lindqvist et al.: the class nearest EP-2 (2.5 lines, cart of 12, pool of 72, against 2.3 lines, 12 totes, median pool 76) is 29.8% less tour length for savings and 37.6% for simulated annealing (Table 1), or about 14.3% and 18.0% of EP-2 pick hours at a 48% travel share. The headline 43.2% and 45.8% are for a cart of 6 and a pool of 144.
   - The work **agrees**
3. Castellano and Whitcombe (only field study): raw pick rate +13.4% (58.3 to 66.1 lines/h), but the unchanged zone rose 2.5%. Net +10.6% (95% CI 8.0 to 13.3), which is 1 - 1/1.106 = about 9.6% fewer hours per line (about 7.4% to 11.7%). It is already in direct hours, so the 48% travel share is not applied. The plan implied about 12.4% (46% x 27%), so roughly three quarters of it was realized.
   - The work **agrees**
4. Okonjo and Tran (Table I): at equal windows savings cuts travel 31.8% at a pool of 55 and 36.5% at a pool of 80, about 15.3% to 17.5% of EP-2 hours. Pool size, not minutes, is what transfers: EP-2 releases about 455 orders/h (3,640 over 8 h) against 110, so a pool of 55 to 80 takes about 7 to 11 minutes. With long windows the late tail grows (17.0% of orders over 60 min at 45 min, against 5.2% for FCFS), which matters for EP-2's 60-minute standard and cut-offs.
   - The work **agrees**
5. Marchetti et al. (Tables 2-3): total picker time, waiting included, falls 12.1% to 16.3% with class-based storage (18.5% to 19.4% with random storage), although travel falls about 32%. This is already total time, so no travel-share conversion. EP-2's 5% waiting share is closest to the 6-picker row (6% waiting, 16.3%), while its crew of 18 points to the 12.1% row. Their one-cart-per-aisle rule is stricter than EP-2's.
   - The work **differs, and the work is right**: It restates 16.3% as 13.4% using EP-2's activity shares; walking is 57% of time there, 48% at EP-2.
6. Hollis and Rautio (Table 1): with within-aisle class storage and a cart of 12, savings cuts distance 38.9%, about 18.7% of EP-2 hours. It is an upper figure because the pool is 144 orders and one picker is simulated. Percentage savings hold under class-based storage but metres saved fall 18% (151.4 against 184.7 m per tour). Storage and batching savings must not be added.
   - The work **agrees**
7. Starting range for the model: roughly 8% to 14% fewer pick hours, centered near 10% to 11%. The field result (9.6%) and the matched simulation result scaled by the field shortfall (14.3% x 0.77 = about 11%) set the center. Unscaled simulations (about 14% to 18%) are a ceiling. Nearby ranges are fine if argued from the evidence.
   - The work **agrees**
8. Search flow from the log: 38 records found, 7 duplicates, 31 screened, 19 excluded on title and abstract, 12 read in full, 6 excluded, 6 kept. Five of the six kept are simulations or computational studies and one is a field study. Hollis and Rautio use Lindqvist's order generator, so those two are not fully independent. Open questions include field evidence in narrow aisles with class storage and a large crew, urgent orders and cut-offs, and short queues at the start and end of shift.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
