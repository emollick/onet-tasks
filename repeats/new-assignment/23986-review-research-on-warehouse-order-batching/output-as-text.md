# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EP2\_order\_batching\_literature\_review.docx

[Open the file](output/EP2_order_batching_literature_review.docx) · Word document, 130 KB

Literature review for the WMS steering meeting, Monday, October 19, 2026  
For Layla Davis and Rosemary Aguilar, VP Distribution

#### 1. The answer

**No, EP-2 would not see 78% less walking from batching.** The research supports a starting estimate of **8% to 12% fewer pick hours** than under our current first-come, first-served rule, with 10% as the working figure. At today’s volume, 10% is about 13.5 of our 135 pick hours a day.

**The 78% is measured from a starting point that is not ours.** Deshmukh et al. (2022) compare with a picker who collects one order per trip (Table 2, p. 58). EP-2 already puts 12 orders on a cart. In their own tables, simply filling an eight-order cart first come, first served removes 63% of that walking (Table 2, p. 58). Measured against first come, first served, their full method cuts walking by 41%, and batching alone by 31% (our calculation from Table 1, p. 58, 72 orders). The 41% also needs new pick routes. Walking is 48% of our pick hours (EP-2 fact sheet), so those two figures become 20% and 15% fewer pick hours, and only in a simulation.

**About a third of the simulated walking cut carries over as pick hours.**

- For orders, carts and an open-order list closest to ours, batching alone cuts walking by about 30% in simulation (Lindqvist et al. 2021, Table 1, p. 142).

- Walking is 48% of our pick hours, so 30% less walking is about 14% fewer pick hours.

- On the one working floor that was measured, about three-quarters of the predicted saving showed up: 9.6% fewer labor hours against 12.4% predicted (our calculation from Castellano and Whitcombe 2023, p. 34). That takes 14% to about 11%. Extra waiting in narrow aisles takes it to about 10% (our calculation from Marchetti et al. 2024, Table 2, p. 20).

**How sure we are.** We are confident that the saving is real and far below 78%. We are less sure where in the 8% to 12% it falls. Only one study measured a working floor, and its aisles were wide. No study combines our narrow aisles, our cut-offs and our short order list late in the day.

#### 2. How the papers were found and chosen

Josiah Delgado searched Scopus and Web of Science between October 5 and 9, 2026, for papers in English from 2014 on. The reference lists of the papers kept from those two databases, and the papers citing them, were then checked. The search gave 38 records. Seven were duplicates, 19 were dropped on title and abstract, and six were dropped after reading the full text. Six were kept. Benjamin Elliott was second reader on the full texts.

A paper was kept if it covered manual picking on foot with carts and orders kept apart on the cart, compared one batching rule with another or with first come, first served, and reported travel, time or pick rate. Robots, automated storage, pallets and repeat use of the same data were excluded. One person screened the titles, and work before 2014 was not searched. The search is closed, and this review cites only the six papers.

#### 3. Evidence table

**How results were converted.** The comparison is always EP-2’s current rule: the next 12 orders in release sequence, walked in an S-shape. EP-2 figures are from the EP-2 fact sheet (rev 4, September 18, 2026).

- **Walking results** are multiplied by 48%, the share of EP-2 pick hours spent walking. This assumes walking time falls in step with distance and nothing else changes.

- **Pick-rate results** already cover all direct time, so they are not multiplied by 48%. Fewer hours = 1 − 1 ÷ (1 + gain in pick rate). A 10% higher pick rate is 9.1% fewer hours, not 10%.

- **Results split by activity** are applied to EP-2’s own shares: walking 48%, search and pick 31%, setup 10%, waiting 5%, other 6%.

[TABLE]

Table 1. The six studies and what each implies for EP-2 pick hours. “Open orders” means the number of orders to choose from when carts are built (EP-2 median: 76). “FCFS” is first come, first served. “calc.” marks our own arithmetic. One decimal is kept so the sums can be checked, not because the figures are that exact.

#### 4. Findings by issue

##### 4.1 What drives the size of the saving

**The starting point matters most.** Against one order per trip, batching looks like a cut of three-quarters. Against carts filled first come, first served, the same paper shows 31% to 41% (Section 1). Five of the six papers use first come, first served as their main comparison. Any supplier figure should be read against that rule before it is compared with EP-2.

**Small orders help.** The savings algorithm cut walking by 33.3% on average with 2.5 lines per order and 19.0% with 6.0 lines (Lindqvist, p. 142). EP-2 averages 2.3 lines, so the small-order rows are the right ones to read.

**More open orders help more.** With small orders and a 12-order cart, the cut goes from 20.1% with 36 open orders to 29.8% with 72 and 40.8% with 144 (Lindqvist, Table 1, p. 142). Two other papers show the same pattern (Okonjo, Table I, p. 213; Deshmukh, Table 1, p. 58). The middle half of EP-2’s carts are built with 45 to 110 orders open. Reading between Lindqvist’s rows in a straight line, that is 23% to 36% less walking, or 11% to 17% fewer pick hours before any loss on the floor.

**The rule itself matters.** In the row closest to EP-2, a simple seed rule cut walking by 23.6%, the savings algorithm by 29.8% and simulated annealing by 37.6% (Lindqvist, Table 1, p. 142). For EP-2 that is 11%, 14% and 18% fewer pick hours on paper. “Batching by proximity” covers all three. This review uses the savings algorithm, which starts with single orders and keeps joining the groups that save the most walking, because it is the one method tested in all six papers.

##### 4.2 Order waiting time and cut-offs

**EP-2 should not need to hold orders to get most of the benefit.** In Okonjo’s simulation, orders arrive at 110 an hour and a 45-minute window is needed to collect 80 (p. 212; Table I, p. 213). EP-2 averages about 430 orders an hour (3,640 over an 8.5-hour shift) and already has a median of 76 open. The authors say to read their results by the number of open orders, not by minutes (p. 213). We do that here.

**The risk is in the late orders, not the average.** Average completion time was shorter with the savings algorithm at every window. But with windows of 20 minutes or more, the slowest 5% of orders took longer, because orders in unusual locations are left for the last cart. At 80 open orders, 17.0% took over an hour, against 5.2% under first come, first served (Okonjo, Table I, p. 213). That is not a forecast for EP-2, but 4.1% of our orders already miss the 60-minute standard. A limit on how long an order can be passed over would be needed.

**No paper measures what cut-offs cost.** Okonjo and Tran expect early release of urgent orders to reduce lateness at some cost in travel, but did not model it (p. 213). The other simulations treat orders as equally urgent or without due times. EP-2 has cut-offs at 2:30 PM and 4:15 PM, and fewer than 20 orders open after 3:00 PM. Before the store trailers leave, there is little to choose from.

##### 4.3 Aisle congestion

**Congestion trims the saving but does not cancel it.** In no case Marchetti et al. tested did batching raise total picker time (p. 20). With fast movers in a few aisles and 6 to 18 pickers, it added 0.7 to 1.5 seconds of waiting per line (p. 20). EP-2 spends 58.1 seconds per line in all. Using the 1.5 seconds in our conversion instead of the 6-picker figure moves the result from −13.4% to −12.5%.

**We read that paper by waiting share, not by crew size.** EP-2 has 18 pickers, but the paper’s 18-picker row has pickers waiting 32% of the time (p. 20). EP-2’s work sampling shows 5%. The 6-picker row shows 6% (p. 20), and the authors say waiting share is the better way to match a site (p. 20). Their rule of one cart per aisle is stricter than ours, where a second cart can follow, and they did not model a middle cross-aisle (p. 20). Both suggest that waiting at EP-2 would be lower than in their model. On the other hand, aisles 1 to 4 hold 64% of our lines, against 50% in their busiest aisles (p. 19).

##### 4.4 Storage

**Good slotting does not reduce the percentage, but it does shrink the base.** With a 12-order cart, batching cut walking by 38.9% where fast movers fill the nearest aisles, as at EP-2, and by 35.0% with random storage (Hollis, Table 1, p. 389). In meters the saving was smaller, 151.4 per trip against 184.7 (p. 389). So the percentage must be applied to EP-2’s present walking time, which already reflects our slotting. The 48% does that. Savings from re-slotting and from batching should be multiplied, not added (p. 389).

##### 4.5 Simulation against the real floor

**The real floor gave about three-quarters of the plan.** Castellano and Whitcombe’s own simulation showed 27% less walking distance, and walking time fell by 22% (p. 34). With walking at 46% of direct time, the plan implied 12.4% fewer hours. The pick-rate gain attributed to batching equals 9.6%. The ratio is 0.77 (our calculation).

**The raw result looks better than it was.** Total time per line fell 12% (Exhibit 3, p. 34), which seems to match the plan. But the unchanged zone also improved by 2.5%, and non-walking time fell by 3% (p. 34). Those gains cannot safely be credited to batching.

**The reasons given apply to EP-2.** The order list was short in the first hour and after lunch, supervisors overrode 8% of carts, and pickers did not always follow the sequence (p. 35). EP-2 has a short list at both ends of the shift, and supervisors build about 6% of carts by hand.

#### 5. How much weight each study can bear

| **Study**                   | **Weight**                                                   | **What it is good for**                                                                                                            | **What limits it**                                                                                                                                                                                                    |
|-----------------------------|--------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Castellano & Whitcombe 2023 | **High**                                                     | The only measurement on a working floor. Same starting rule as ours, and an unchanged zone to compare with. Sets our range.        | One zone at one site, chosen because walks were long; volume rose 8% (p. 35). Authors say the interval is probably too narrow (p. 34). Wide aisles (p. 33), so it does not test congestion.                           |
| Lindqvist et al. 2021       | **High** for what drives the saving, **medium** for its size | Same starting rule, same cart size, order size close to ours. Open orders tested directly.                                         | Simulated orders, one picker, random storage, no due times (p. 143). One block, where EP-2 has two.                                                                                                                   |
| Marchetti et al. 2024       | **Medium**                                                   | The only study that counts pickers waiting for each other.                                                                         | Speeds and times are assumed, with no field data (p. 21). Stricter aisle rule than ours, and no middle cross-aisle (p. 20).                                                                                           |
| Hollis & Rautio 2020        | **Medium**                                                   | Closest to our layout and storage.                                                                                                 | One picker, and a large order list (p. 390). Uses Lindqvist’s order generator (p. 388), so the two papers are not independent evidence.                                                                               |
| Okonjo & Tran 2019          | **Low to medium**                                            | The only study where orders arrive through the day. Useful for lateness.                                                           | Short conference paper. Steady arrivals, one staffing level, pickers not fully loaded, no cut-offs (p. 213). Three pickers in a small zone (p. 212).                                                                  |
| Deshmukh et al. 2022        | **Low** for the 78%, **medium** once restated                | Full distance totals let us restate the result against first come, first served. Batching alone then agrees with the other papers. | Headline compares with one order per trip. One picker (p. 58). Nobody tested whether pickers would follow the routes (p. 59). One author has been a paid adviser to a warehouse software supplier, not named (p. 59). |

Table 2. Weight for the EP-2 question, and why.

Five of the six are simulations, and none of the five was checked against a working floor. Their agreement shows that the arithmetic is sound, not that a real crew would get the same result.

#### 6. The range to start with in the pick module model

**Start at 10% fewer pick hours, and run 8% and 12% as the low and high cases.** The range is against the current rule, at the same volume, averaged over the whole day.

| **Case**  | **Fewer pick hours** | **Pick hours a day** | **Lines per pick hour** | **Walking, seconds per line** | **Where it comes from**                                                                  |
|-----------|----------------------|----------------------|-------------------------|-------------------------------|------------------------------------------------------------------------------------------|
| Low       | 8%                   | 124.2                | 67.4                    | 23.3                          | Lindqvist at 45 open orders, 10.8%, × 0.77 = 8.4%. Bottom of the field interval is 7.4%. |
| **Start** | **10%**              | **121.5**            | **68.9**                | **22.1**                      | Marchetti, 13.4%, × 0.77 = 10.4%. Field result is 9.6%.                                  |
| High      | 12%                  | 118.8                | 70.5                    | 20.9                          | Okonjo at 55 open orders, 15.3%, × 0.77 = 11.8%. Top of the field interval is 11.7%.     |

Table 3. Starting values. Today: 62.0 lines per pick hour, 135 pick hours a day, 27.9 seconds of walking per line.

Figure 1. Six studies restated as fewer EP-2 pick hours. Shaded band: our range. Dots: conditions closest to EP-2. Lines: results across the numbers of open orders tested or, for the field study, the 95% interval. The simulations are shown before any loss on the floor. Marchetti et al. tested one list size, so there is no line.

(picture: Dot chart of fewer EP-2 pick hours implied by each study: Castellano 9.6%, Lindqvist 14.3%, Marchetti 13.4%, Hollis 13.6%, Okonjo 17.5%, Deshmukh batching only 14.7%. The recommended range of 8% to 12% is shaded.)

Four cautions when entering it:

- **Take the saving out of walking only.** Leave search, setup and other time alone. The range already allows for added waiting. If the model simulates waiting itself, enter 23% less walking for the start case (29.8% × 0.77), or waiting will be counted twice.

- **Do not apply 10% hour by hour.** It is a whole-day average. An hourly version needs a lower value before 8:45 AM and after 3:00 PM, and the papers give none for a 12-order cart.

- **Expect less at first.** In the first four weeks counted at the field site, the gain was about half as large: 62.1 lines an hour, against 66.1 over all 16 weeks (Exhibit 1, p. 34). Net of the unchanged zone, that is about 4.5% fewer hours (our calculation).

- **Use 5% and 14% as stress tests, not plans.** The first is close to that early result. The second is what simulation shows at our conditions with no loss on the floor.

#### 7. What the research leaves open

1.  **The short order list.** EP-2 has under 20 orders open in the first 45 minutes and after 3:00 PM, about a quarter of the shift. No paper tests a 12-order cart with fewer than 36 to choose from.

2.  **A list that keeps refilling.** The simulations batch a fixed list, or one window’s orders, to the end. EP-2 builds carts from a list that keeps changing, so an awkward order could be passed over again and again.

3.  **The cost of hot orders and cut-offs.** No paper gives a number.

4.  **Congestion under our rules.** No paper tests carts that can follow but not pass, with a middle cross-aisle and 64% of lines in four aisles.

5.  **Other batching rules.** None of the six tests a named commercial product. A rule other than the savings algorithm could do better or worse.

6.  **Other seasons.** Our fact sheet covers June through August only.

Replaying EP-2’s own release history through the pick module model would address the first four. Only a trial on the floor, with an unchanged area tracked over the same weeks, would show how much of the result holds.

#### References

Castellano, R., Whitcombe, D. (2023). Savings-based cart batching in a spare parts warehouse: a before-and-after field study. *Distribution Operations Practice* 12(3), 33–35.

Deshmukh, A., Varga, L., Nilsen, E. (2022). Joint order batching and picker routing in two-block warehouses. *Annals of Logistics Computation* 31(1), 57–59.

Hollis, J., Rautio, P. (2020). How storage assignment changes the value of order batching. *Transactions on Material Flow Systems* 17(4), 388–390.

Lindqvist, M., Oyelaran, T., Brandt, S. (2021). Order batching heuristics for manual picker-to-parts warehouses: a computational comparison. *Journal of Warehouse Systems Engineering* 9(2), 141–143.

Marchetti, G., Sorrell, K., Pike, A. (2024). Does batching by proximity create congestion? Picker waiting in narrow-aisle zones. *International Review of Order Fulfilment* 6, 19–21.

Okonjo, F., Tran, H.B. (2019). Fixed time-window batching of orders arriving over the day: travel, turnover time and lateness. *Proceedings of the 14th Midcontinent Conference on Industrial Systems*, 212–213.

Internal sources: EP-2 zone fact sheet, IE-FS-EP2 rev 4, September 18, 2026 (all EP-2 figures); EP-2 order batching literature search log, October 2026.
