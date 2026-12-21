# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Reading log.xlsx

[Open the file](output/Reading%20log.xlsx) · Excel workbook, 14 KB

**Sheet: Papers**

| ID | Date read | Reader | Paper | Venue, year | Type | Topic | What it says | Evidence | For us | Status given |
|---|---|---|---|---|---|---|---|---|---|---|
| P-001 | 2024-01-16 | AC | Makridakis, Spiliotis, Assimakopoulos. M5 accuracy competition: Results, findings, and conclusions | Int. J. Forecasting 38(4), 2022 | Journal | Global tree models | Top M5 entries mostly used LightGBM trained across many series. Gains shrink at item-store level. | Strong | Backs the move to one global model for A movers | Adopted |
| P-002 | 2024-01-16 | AC | Ke et al. LightGBM: A highly efficient gradient boosting decision tree | NeurIPS 2017 | Conference | Global tree models | The method paper. Histogram splits plus sampling, much faster than older boosting. | Strong | What we run | Adopted |
| P-003 | 2024-01-30 | AC | Syntetos, Boylan. The accuracy of intermittent demand estimates | Int. J. Forecasting 21(2), 2005 | Journal | Intermittent demand methods | Croston is biased upward. SBA corrects it. 3,000 automotive items. | Strong | SBA beats Croston, go with it or TSB | Adopted |
| P-004 | 2024-01-30 | AC | Teunter, Syntetos, Babai. Intermittent demand: Linking forecasting to inventory obsolescence | Eur. J. Operational Research 214(3), 2011 | Journal | Intermittent demand methods | TSB updates demand probability every period so dying items fade out. | Strong | Good fit for dead stock. Use for intermit/lumpy | Adopted |
| P-005 | 2024-03-12 | AC | Kolassa. Evaluating predictive count data distributions in retail sales forecasting | Int. J. Forecasting 32(3), 2016 | Journal | Scoring on quantiles | MAE rewards forecasts near zero on count data. Score the distribution instead. | Strong | Drop MAE/MASE for slow movers, score 90/95 quantile loss + service | Adopted |
| P-006 | 2024-04-09 | OP | Nikolopoulos et al. An aggregate-disaggregate intermittent demand approach (ADIDA) to forecasting | J. Operational Research Soc. 62(3), 2011 | Journal | Temporal aggregation | Forecast in bigger buckets, then split back. Helps on RAF spares. | Fair | Tried May 24 on 4 wk buckets. No gain over TSB at 95% | Park |
| P-007 | 2024-04-09 | OP | Wickramasuriya, Athanasopoulos, Hyndman. Optimal forecast reconciliation ... trace minimization | J. American Statistical Assoc. 114(526), 2019 | Journal | Hierarchical reconciliation | MinT. Makes branch + DC forecasts add up with least error. | Strong | Nice but reorder pts are set per location, nobody needs them to add up | Park |
| P-008 | 2024-06-18 | AC | Salinas et al. DeepAR: Probabilistic forecasting with autoregressive recurrent networks | Int. J. Forecasting 36(3), 2020 | Journal | Deep global models | One RNN across all series, outputs a distribution. | Fair | Needs GPU and care. Not obviously better than LGBM for us | Park |
| P-009 | 2024-06-18 | AC | Lim et al. Temporal fusion transformers for interpretable multi-horizon time series forecasting | Int. J. Forecasting 37(4), 2021 | Journal | Deep global models | Attention model w/ known future inputs and variable weights. | Fair | Same as P-008 | Park |
| P-010 | 2024-06-25 | KK | Zeng et al. Are Transformers effective for time series forecasting? | AAAI 2023 | Conference | Deep global models | Simple linear models match or beat several transformer designs on long horizon sets. | Strong | Simple baselines first | Park |
| P-011 | 2024-08-13 | KK | Romano, Patterson, Candès. Conformalized quantile regression | NeurIPS 2019 | Conference | Conformal calibration | Adjusts quantile regression w/ held-out errors, coverage guaranteed on average. | Fair | Could sit on top of LGBM quantiles. No time series in it | Watch |
| P-012 | 2024-08-13 | KK | Gruver et al. Large language models are zero-shot time series forecasters | NeurIPS 2023 | Conference | Language models as forecasters | Prompting with digits gives passable forecasts on small sets. | Thin | Curiosity. Slow, costly per series | Watch |
| P-013 | 2024-10-08 | KK | Grinsztajn, Oyallon, Varoquaux. Why do tree-based models still outperform deep learning on typical tabular data? | NeurIPS 2022 (Datasets &amp; Benchmarks) | Conference | Global tree models | Trees still win on medium size tables, esp. with uninformative features. | Strong | Stay on LGBM | Adopted |
| P-014 | 2024-11-19 | AC | Elmachtoub, Grigas. Smart "predict, then optimize" | Management Science 68(1), 2022 | Journal | Decision-focused learning | Train on the cost of the decision rather than forecast error. | Fair | We would need real shortage costs by item. Finance does not have them | Watch |
| P-015 | 2025-02-11 | AC | Das et al. A decoder-only foundation model for time-series forecasting (TimesFM) | ICML 2024 | Conference | Pretrained time series models | Patch-based decoder trained on a large corpus. Zero-shot close to models trained per data set. | Fair | Vendor research lab. No intermittent results by class | Watch |
| P-016 | 2025-02-11 | AC | Ansari et al. Chronos: Learning the language of time series | TMLR 2024 | Journal | Pretrained time series models | Turns values into tokens, language model architecture, open weights. Strong zero-shot. | Fair | Same gap as P-015. Open weights is a plus | Watch |
| P-017 | 2025-04-22 | KK | Türkmen et al. Forecasting intermittent and sparse time series: ... deep renewal processes | PLOS ONE 16(11), 2021 | Journal | Deep global models | Puts Croston-type methods and neural nets in one framework. | Fair | Neat theory. TSB is still simpler | Park |
| P-018 | 2025-06-10 | KK | Gibbs, Candès. Adaptive conformal inference under distribution shift | NeurIPS 2021 | Conference | Conformal calibration | Moves the working level up or down after each miss, holds long run coverage. | Fair | For when demand shifts. Read with P-011 | Watch |
| P-019 | 2025-09-23 | AC | Barber, Candès, Ramdas, Tibshirani. Conformal prediction beyond exchangeability | Annals of Statistics 51(2), 2023 | Journal | Conformal calibration | Weight recent errors more. Coverage loss bounded by drift. | Fair | Right problem, no intermittent data | Watch |
| P-020 | 2025-09-23 | AC | Tan et al. Are language models actually useful for time series forecasting? | NeurIPS 2024 | Conference | Language models as forecasters | Take the LLM out of 3 forecasters, results as good or better in most cases. | Strong | Closes it | Park |
| P-021 | 2025-09-30 | AC | Aksu et al. GIFT-Eval: A benchmark for general time series forecasting model evaluation | arXiv 2024 | Preprint | Pretrained time series models | Shared benchmark, 23 data sets. Pretrained strong on average, varies by domain. | Fair | Need industrial parts, by class, at 95% | Watch |
| P-022 | 2025-10-07 | AC | Hollmann et al. Accurate predictions on small data with a tabular foundation model (TabPFN) | Nature 637, 2025 | Journal | Tabular foundation models | Pretrained on synthetic tables, beats tuned boosting up to 10k rows. | Fair | Small side jobs only | Watch |
| P-023 | 2026-02-12 | KK | Renneke, Oldervik, Sundaresh. Do pretrained forecasters help with spare parts? A benchmark on four industrial distributors | FOPS 2025 (workshop) | Conference | Pretrained time series models | At 95%: 2-5% better than LGBM on smooth/erratic, 9-13% worse than TSB on the rest. Wins on MASE, but zero beats it on slow movers. | Strong | The test we wanted. No for slow movers, small gain on fast ones | Watch |
| P-024 | 2026-02-12 | KK | Fairbrass, Demirel, Nordgren. Fine-tuning pretrained time series models for intermittent demand with low-rank adapters | Preprint v1, Nov 2025 | Preprint | Pretrained time series models | WAPE 17% below Croston, only 3.4% below untuned boosting. Busiest 3,120 of 22,700 items, one customer. No quantiles. | Thin | Vendor (Larkmoor) on own product. Nothing on our slow movers or at 95% | Watch |
| P-025 | 2026-02-12 | KK | Quintanar, Hemminki. Class-conditional conformal calibration of reorder points under intermittent demand | J. Inventory Analytics 14(1), 2026 | Journal | Conformal calibration | Correct reorder pts by demand class. Service \~90% to \~95% for 4-6% more stock, two wholesalers. Weaker on lead times over 12 wks. | Strong | Q2 trial. Demand mix like ours. Roughly \$1.5M more stock at their rates | Try |
| P-026 | 2026-02-12 | KK | Pettifer, Maddocks, Finch. Shrink, keep or reject? A field trial of a language model assistant for forecast overrides | Applied Forecasting Review 8(4), 2025 | Journal | Override size rule; Language model override assistant | Forecast gain: left alone 1.3%, assistant 4.7%, drop-under-15% rule 4.1%. Assistant clearly ahead only where note names an event (19%). | Fair | Try = size rule on our own log (Q2 side job). Assistant is Watch | Try |
| P-027 | 2026-02-12 | KK | Vrijling, Thorhauge, Ossewaarde. What's in a description? Text embeddings for cold-start demand forecasting in wholesale | AMLSC 2025 | Conference | Text descriptions for new items | WAPE wks 1-13: category avg 0.94, with attributes + text 0.78. Replacement parts: old part's history wins (0.61 vs 0.73). | Fair | Fill in "supersedes" and use old part's history first, text later | Watch |

**Sheet: Radar**

| Topic | Status | Since | Last reviewed | Papers | Where it stands | What would move it |
|---|---|---|---|---|---|---|
| Global tree models | Adopted | 2024-02-05 | 2026-02-13 | P-001, P-002, P-013 | LightGBM, smooth and erratic items | A clear win by something else on our own backtest |
| Intermittent demand methods | Adopted | 2024-03-04 | 2026-02-13 | P-003, P-004 | TSB + bootstrap, intermittent and lumpy items | As above |
| Scoring on quantiles | Adopted | 2024-04-01 | 2026-02-13 | P-005 | All backtests use 90/95 quantile loss and realized service by class | n/a |
| Conformal calibration | Try | 2026-02-13 | 2026-02-13 | P-011, P-018, P-019, P-025 | Q2 2026 trial: reorder point calibration. Correct by demand class, replay 52 weeks, then run beside live. No orders changed | Adopted if every class reaches 94%+ for about 6% more stock or less, and purchasing accepts the obsolescence risk. Back to Watch if it does no better than a plain 97.5% level |
| Override size rule | Try | 2026-02-13 | 2026-02-13 | P-026 | Q2 2026 side job: override size rule. Find our own cut-off on the override log since Mar 2024 | Adopted if it still helps on the held-back months (from Jul 2025) and hurts no demand class. Park if not |
| Pretrained time series models | Watch | 2025-02-18 | 2026-02-13 | P-015, P-016, P-021, P-023, P-024 | P-023 is the test we wanted: loses to TSB + bootstrap at 95% on slow movers, 2-5% better on fast. P-024 (Larkmoor) has nothing at 95% | A tuned or recalibrated one beating TSB + bootstrap at 95% on intermittent and lumpy, in an outside test. Or we take on another branch with little history |
| Decision-focused learning | Watch | 2024-11-26 | 2026-02-13 | P-014 | Needs shortage costs by item, which we do not have | Finance agrees a shortage cost, even a rough one |
| Tabular foundation models | Watch | 2025-10-14 | 2026-02-13 | P-022 | Small tables only | A side job with under 10k rows where LightGBM struggles |
| Language model override assistant | Watch | 2026-02-13 | 2026-02-13 | P-026 | Helps, but not shown to beat a free size rule. Hosted, and notes name customers | Planner notes that regularly say what, how many and when, enough of them to test against the rule, and IT review passed |
| Text descriptions for new items | Watch | 2026-02-13 | 2026-02-13 | P-027 | Cuts early error on truly new items, fades within a year. One company, no stock result | "Supersedes" filled in and old part's history in use first. Then a test showing service or stock, not only average error |
| Deep global models | Park | 2024-07-01 | 2026-02-13 | P-008, P-009, P-010, P-017 | GPU and upkeep, no clear gain | We get a GPU for some other reason |
| Temporal aggregation | Park | 2024-06-03 | 2026-02-13 | P-006 | Tried May 2024, no gain over TSB at 95% | n/a |
| Hierarchical reconciliation | Park | 2024-04-15 | 2026-02-13 | P-007 | No one needs branch and DC forecasts to add up | Purchasing moves to DC-level buying |
| Language models as forecasters | Park | 2025-10-14 | 2026-02-13 | P-012, P-020 | P-020 closed it | n/a |

**Sheet: Key**

| Status | Meaning |
|---|---|
| Adopted | In production. |
| Try | Worth a time-boxed trial next quarter. Name the trial. No more than two at once. |
| Watch | Could matter, not proven for us yet. Say what would move it. |
| Park | Read, not for us. Look again only if something changes. |
| Evidence | Meaning |
| Strong | Independent authors, sensible baselines, more than one data set or test period, and close enough to our kind of problem to rely on. |
| Fair | Sound work with a real gap: one company, one season, other kinds of data, or the outcome we care about not measured. |
| Thin | Weak baselines, very small or hand-picked test, or an interested party reporting on its own product with no outside check. |
| Other |   |
| Type | Journal, Conference (incl. workshops), Preprint |
| ID | Next number in order. Never reuse. |
| Reader | AC Abebe Carr, KK Kai Kaplan, OP Olivia Phillips |
| Last reviewed | Date of the scan in which the topic was last looked at, changed or not. |

## Research scan Winter 2026.docx

[Open the file](output/Research%20scan%20Winter%202026.docx) · Word document, 45 KB

Walworth Run Supply Co., Analytics. 13 February 2026. Prepared by Kai Kaplan.  
For Folake Mills, Judith Martinez, Andre Lane and the analytics team.

#### In short

We read five papers this quarter. One earns a proper trial in Q2 and one gives us a small check to run beside it. The other ideas are “not yet”. Nothing changes in live ordering while we test.

- **Trial: correct our safety stock from its own misses.** We aim to get through 95% of restocking cycles without running out. We manage about 90%, and 89% on slow movers. In the fall we said we would try this add-on once someone tested it on slow-moving parts. Someone now has, at two wholesalers, one of them very like us. Slow movers went from 86–91% to 94–95%. It took 4 to 6% more stock, which for us would be roughly \$1.5M on \$31.0M, almost 90% of it in slow movers. The trial is a paper exercise and buys no stock. Whether to spend the money is a separate decision once we have our own numbers.

- **Side job: check whether we should ignore small overrides.** Using almost two years of our own planner overrides, we test whether dropping the smallest would have given better forecasts. The idea comes from Judith’s paper.

- **AI assistant for planner overrides (Judith): not yet.** In a live trial it did improve forecasts. So did a free rule that threw out every change under 15%, and the trial could not tell the two apart. The assistant’s clear edge was on the one override in five where the planner had written down a specific event. We would look again once our own notes do that often enough to judge it, and IT has agreed how customer names are protected.

- **Larkmoor (Folake): nothing in it for us yet.** The paper is by Larkmoor’s own staff and covers one of their customers. It leaves out 86% of that customer’s items, the slow sellers, which are most of what we carry. It does not test safety stock at all. A separate, independent test of similar models at four industrial distributors found that on slow movers they did worse than the kind of method we use now, and on fast movers only slightly better. We would reopen it for an outside test on slow sellers at our service level.

- **Using item descriptions to forecast new parts: not yet.** It helps, but a simpler step helps more. When a new part replaces an old one, start from the old part’s sales. We have that link on file for only about half of replacements, so filling it in comes first.

**What we need from Q2 planning: a yes or no on the trial and the side job, and someone from purchasing to look at the extra stock before anything goes live.**

#### What’s moving

**1. “Good on average” is not “good for safety stock”.** In the independent test (P-023) the ready-made models had the best average score. On slow movers, though, forecasting zero every single week scored better still. On the score that matters for safety stock, the kind of method we already use came out ahead.

**2. The simple option keeps holding up.** A 15% cut-off matched an AI assistant (P-026). The old part’s sales beat every model for replacement parts (P-027). A quick standard model came within 3.4% of Larkmoor’s best (P-024).

**3. The tests are starting to look like us.** In P-023 and P-025 more than 80% of the items are slow movers, as are 85% of ours. Both tests we asked for in the fall have now turned up, one with a yes and one with a no.

#### Papers at a glance

| **ID** | **Paper**                                                                                                                     | **What was tested**                                                                       | **Main result**                                                                                                               | **Evidence** | **For us**                    |
|--------|-------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|--------------|-------------------------------|
| P-023  | Renneke, Oldervik, Sundaresh. Do Pretrained Forecasters Help with Spare Parts? FOPS workshop, 2025                            | Three open pretrained models, untuned, on 40,900 series from four industrial distributors | At the 95% level: 2–5% better than LightGBM on smooth and erratic, 9–13% worse than TSB + bootstrap on intermittent and lumpy | Strong       | Watch                         |
| P-024  | Fairbrass, Demirel, Nordgren (Larkmoor AI). Fine-Tuning Pretrained Time Series Models for Intermittent Demand. Preprint, 2025 | Larkmoor’s model tuned on one customer’s 3,120 busiest items                              | 17% lower average error than Croston, 3.4% lower than untuned boosting; nothing at 95%                                        | Thin         | Watch                         |
| P-025  | Quintanar, Hemminki. Class-Conditional Conformal Calibration of Reorder Points. J. Inventory Analytics, 2026                  | Correcting reorder points by demand class, 26,300 item-locations, two wholesalers         | Cycle service from about 90% to about 95%, every class within a point, for 4–6% more stock                                    | Strong       | Try                           |
| P-026  | Pettifer, Maddocks, Finch. Shrink, Keep or Reject? Applied Forecasting Review, 2025                                           | Randomized 14-week trial, 4,312 overrides: leave alone, AI assistant, or 15% size rule    | Forecast gain 1.3%, 4.7% and 4.1%. Assistant and rule not distinguishable                                                     | Fair         | Try (rule); Watch (assistant) |
| P-027  | Vrijling, Thorhauge, Ossewaarde. What’s in a Description? AMLSC, 2025                                                         | Item descriptions as model input, 6,480 new items at one wholesaler                       | Error 0.94 to 0.78 in first 13 weeks; gone within a year. Old part’s history better for replacements                          | Fair         | Watch                         |

#### Paper notes

##### P-023 Do pretrained forecasters help with spare parts?

**What they did.** Ran three open pretrained models, as released, on weekly demand from four distributors (bearings, fasteners, hydraulics, electrical). 83% of the series are intermittent or lumpy. They forecast 13 weeks ahead from eight start dates, against TSB with bootstrap and a tuned LightGBM, the same pair we run.

**What they found.** On average error (MASE) the best pretrained model beats LightGBM, 0.73 to 0.84. But a forecast of zero scores 0.71 on intermittent and 0.66 on lumpy items, better than any model, so that measure says little there. On 95% quantile loss the two larger models are 2 to 5% better than LightGBM on smooth and erratic items and 9 to 13% worse than TSB on intermittent and lumpy. The smallest loses to LightGBM in every class. The largest one’s 95% level held in only 84.1% of weeks on lumpy items (TSB: 90.6%). LightGBM plus TSB, our set-up, scored 0.407 overall; the best mix using a pretrained model scored 0.406. The 46M-parameter model’s gain on smooth and erratic items depends on history: 21% with 13 weeks, 14% with 26, 8% with 52, under 3% with three years.

**How far to trust it.** Strong. Independent, four companies, the right baselines, same result at each one. Limits: no tuning on local data, and it scores weekly forecasts, not stock. None of the three is Larkmoor’s model.

**For us.** The test we were waiting for, and for 85% of our item-locations the answer is no. Computing is not the obstacle: that 46M model is free for commercial use and would take about 46 minutes on our server. Toledo, with nine months of history, is the one place it might help, but only on smooth and erratic items (about 435 item-locations if its mix matches ours). Our LightGBM also learns from the other branches there, and the gain fades as history builds. Stays at Watch.

##### P-024 Fine-tuning pretrained models for intermittent demand (Larkmoor)

**What they did.** Took Larkmoor’s 110M-parameter model and trained a small add-on (1.4% of its weights) on one European car-parts wholesaler’s history. Tested on one 13-week stretch, April to June 2025.

**What they found.** Average error (WAPE) of 0.596, against 0.718 for Croston (the headline 17%) and 0.641 for the same model untuned. Appendix A has the closer comparison: gradient boosting on default settings scored 0.617, so the gain is 3.4%, and that simple model beat Larkmoor’s untuned one. Tuning helped least where demand is sparsest: 8.8% on items selling nearly every week, 2.1% on those averaging over two weeks between sales.

**How far to trust it.** Thin. Vendor staff testing their own product, not peer reviewed, one customer, one season. Only items with sales in at least 30 of the last 104 weeks were kept: 3,120 of 22,700 (71% of units sold). A third of those are not intermittent by our 1.32 cut-off. TSB and SBA are missing, and Croston is known to run high (P-003). No prediction intervals, so nothing on safety stock, as the authors say.

**For us.** No evidence on our slow movers or at the level we stock to. It would also need a 40 GB GPU each month, a paid license (the “under \$25 a month” is computing only) and, if hosted, IT review. If Larkmoor comes back, ask for all items by demand class, at the 95% level, against TSB with bootstrap and a tuned LightGBM, over several start dates, and run by someone else. Stays at Watch with the rest of the topic.

##### P-025 Class-conditional conformal calibration of reorder points

**What they did.** Left the forecast alone and measured how far recent demand overshot the reorder point. They then added the correction that would have hit 95%, worked out separately for smooth, erratic, intermittent and lumpy items. Corrections use the last 26 weeks and refresh every four. Tested over 52 weeks at an MRO wholesaler (18,400 item-locations) and a farm-machinery parts wholesaler (7,900), on top of boosting and TSB with bootstrap.

**What they found.** Overall service went from 89.8% to 94.8% (boosting) and 90.5% to 94.9% (TSB) at the first company, and from 89.6% to 94.7% at the second. Stock rose 5.3%, 4.2% and 6.1%. Back-ordered units fell 27 to 31% at the first. One shared correction for all items fixes the average but leaves lumpy at about 92% and overstocks smooth at 98%. Simply asking for a 97.5% level does the same and costs 8.8%.

**Where it falls short.** Lead times over 12 weeks: 91.2%, or 93.4% using 52 weeks of past results. Lumpy items selling in fewer than four weeks a year: 92.6%. During the 2022 disruptions: 92.1%, though a self-adjusting version (P-018) held 94.3%. It needs at least 500 past lead-time results per group, so splitting by branch as well is too fine for the smaller classes.

**How far to trust it.** Strong. Independent, two companies, two base forecasts, and the first company’s demand mix is within two points of ours in every class. Limits: stock is simulated, not live, and the cost of extra slow stock going obsolete is not counted.

**For us.** It meets both conditions we set in the fall: service by class, and the effect on stock. The code is MIT-licensed, needs no GPU and runs in under a minute. Move to Try.

##### P-026 Field trial of an AI assistant for forecast overrides

**What they did.** At a UK plumbing and heating wholesaler, 11 planners’ overrides were randomly (a) left alone, (b) read by a hosted language model that advised keep, halve or reject, or (c) dropped if they moved the eight-week total by less than 15%. Score: how much cost-weighted error fell against the system forecast.

**What they found.** Left alone 1.3%, assistant 4.7%, rule 4.1%. Assistant minus rule is 0.6 points, with a range of −1.3 to 2.5, so no proven difference. Both beat leaving overrides alone. With a specific event in the note (19% of overrides) the assistant scored 11.8% against 7.0% for the rule; on the rest, 3.0% against 3.4%. Overrides under 15% made forecasts worse (−2.2%). Upward ones did too (−0.8%), while downward ones helped (4.6%). In 2.6% of cases the assistant’s reason cited something that was not in the note or the data.

**How far to trust it.** Fair. Randomized, plan registered in advance, no vendor money. But one firm, one season, a simpler base forecast than ours, and the specific-note group is small (the 4.8-point gap ranges from 0.4 to 9.3). The model tested has since been replaced.

**For us.** Test the rule first: our ERP log already has everything it needs. The assistant took seven person-weeks to connect and to mask customer names (then \$0.03 an override); the rule took an afternoon. Ours would need masking and IT review too. If one note in five is specific we would log about 170 a month, so even matching this paper’s 819 would take about five months. Rule to Try, assistant to Watch.

##### P-027 Text embeddings for new items

**What they did.** Turned short item descriptions into numbers with a small open model and fed them, with category, supplier, price and pack size, to LightGBM. 4,471 truly new items and 2,009 that replaced an older part.

**What they found.** For truly new items, error (WAPE) in weeks 1 to 13 was 0.94 for the category average, 0.86 with attributes only and 0.78 with attributes and text. Half the text gain needed a 640-entry abbreviation list (“vlv” to “valve”) that took two weeks to build. Text still helped slightly to week 26, not after. For replacement parts, carrying on the old part’s forecast scored 0.61, against 0.73 for the best model and 0.89 for the category average. From week 14, a forecast on the item’s own sales (0.73) already beat the category average (0.83). With only 500 past introductions, text added almost nothing.

**How far to trust it.** Fair. Independent and careful, but one company, average error only (no stock or service), and items dropped within a year are left out, which flatters every method.

**For us.** We start every new item on the category average for 26 weeks. About 700 of our 2,100 a year replace an older part and only about half of those carry the link. Their result also suggests our 26-week wait may be too long. Fill in “supersedes” and use the old part’s history first (a data clean-up, and our runner-up for the side slot), then attributes, then text. It would run on our server, but their abbreviation list is for research use only, so we would build our own. New on the radar at Watch.

#### Proposed for Q2

**Main trial: reorder point calibration (P-025).** Does a correction by demand class bring each class to 95% on our items, and at what cost in stock? Both forecasts stay as they are. Paper figures are for the method we run in each class.

| **Demand class** | **Our service today** | **Paper, before and after** | **Paper, stock change** | **Our stock** | **Extra stock at paper’s rate** |
|------------------|-----------------------|-----------------------------|-------------------------|---------------|---------------------------------|
| Smooth           | 94.6%                 | 94.0% to 95.1%              | +0.9%                   | \$8.7M        | \$0.1M                          |
| Erratic          | 93.1%                 | 92.8% to 94.8%              | +2.2%                   | \$4.7M        | \$0.1M                          |
| Intermittent     | 89.8%                 | 90.9% to 95.1%              | +4.9%                   | \$10.9M       | \$0.5M                          |
| Lumpy            | 87.3%                 | 87.6% to 94.5%              | +11.1%                  | \$6.8M        | \$0.8M                          |
| All              | 89.6%                 | about 90% to 95%            | +4.2 to 6.1%            | \$31.0M       | \$1.5M (1.3–1.9)                |

Dollar figures are our estimate: the paper’s percentages on our stock, rounded. Ours could come out higher, since our intermittent items start further from target and we have more long-lead imports.

- **First, replay the last 52 weeks (April).** Compare three reorder points: today’s, the corrected one, and a plain 97.5% level as the cheap alternative. Report service and stock by class.

- **Then run it beside the live system** in May and June. New numbers each Sunday, no orders changed. That is too short to judge service; it checks that the method runs cleanly and the corrections stay steady.

- **Report the hard cases separately.** Imports with lead times over 12 weeks (14% of our item-locations, twice the paper’s share) get a 52-week correction window and are judged on their own. Toledo has too little history to score, so it stays out of the totals. Items selling in fewer than four weeks a year get their own line.

- **We would go ahead if** every class reaches at least 94%, stock rises no more than about 6%, and purchasing has been through the slow items gaining the most stock and accepts the obsolescence risk. We would stop if it does no better than the plain 97.5% level.

**Side job: override size rule (P-026).** About 20,000 logged overrides since March 2024. Pick the best cut-off on the overrides up to June 2025, then check it on those since, rather than copying 15%. Also test sparing small overrides whose note gives a quantity or a date. Score by demand class, using 95% quantile loss as well as average error, since average error flatters low forecasts on slow movers. We would propose the rule if it still helps in the later months and hurts no class. Also hand-read 200 notes to see how many name a specific event, and ask planners to record what, how many and when; that tells us how far off the assistant is.

#### Radar changes

| **Topic**                         | **Was** | **Now** | **Why**                                                                                                               |
|-----------------------------------|---------|---------|-----------------------------------------------------------------------------------------------------------------------|
| Conformal calibration             | Watch   | Try     | P-025. Tested on intermittent demand, by class, with the stock cost.                                                  |
| Override size rule                | New     | Try     | P-026. As good as the AI assistant overall, and testable on our own log.                                              |
| Pretrained time series models     | Watch   | Watch   | P-023: worse on slow movers at 95%. P-024: vendor paper, does not test it. Waiting for a tuned model that wins there. |
| Language model override assistant | New     | Watch   | P-026. Not shown to beat the free rule. Waiting on specific notes and IT review.                                      |
| Text descriptions for new items   | New     | Watch   | P-027. Real but short-lived gain. “Supersedes” links come first.                                                      |

Everything else on the Radar tab is unchanged.

#### What we run today

For reference when reading "For us".

[TABLE]
