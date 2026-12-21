# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fairbrass\_2025\_finetuning\_intermittent\_preprint.pdf

[Open the file](inputs/Fairbrass_2025_finetuning_intermittent_preprint.pdf) · PDF, 180 KB

```
--- page 1 of 4 ---
Preprint, version 1. 18 November 2025. Not peer reviewed.
1
Fine-Tuning Pretrained Time Series Models for Intermittent
Demand with Low-Rank Adapters
Colin Fairbrass, Yusra Demirel, Hal Nordgren
Larkmoor AI
Abstract. Intermittent demand remains difficult for modern forecasting systems. We show that a
pretrained time series model can be adapted to this setting at low cost. Starting from Strata-Base, a
110-million-parameter decoder model, we train low-rank adapters on a wholesaler's own demand
history with a loss that separates demand occurrence from demand size. On automotive aftermarket
data the adapted model reduces weighted absolute percentage error by 17% relative to established
intermittent demand methods and by 7% relative to the same model used zero-shot. Adaptation needs
under six hours on a single GPU and touches 1.4% of the model's weights. Our results indicate that
pretrained models, once adapted, are ready for production use in parts and wholesale demand
planning.
Keywords: pretrained models; low-rank adaptation; intermittent demand; transfer learning
1  Introduction
Pretrained models have changed how teams approach time series forecasting. A single model, trained once on
a large and varied corpus, now produces competitive forecasts for series it has never seen [1, 3]. For
businesses with many items and small analytics teams this is attractive, because there are no per-item models
to maintain.
Intermittent demand is the awkward case. Pretraining corpora are dominated by dense signals such as
electricity load, traffic and retail totals. A model trained on them has seen few series where the most common
value is zero, and zero-shot accuracy suffers. Training a deep model from scratch on intermittent series is
possible [6, 7] but needs substantial data and tuning.
We take a middle route. We keep the pretrained weights frozen and train small low-rank adapters [5] on the
wholesaler's own history. Our contributions are a two-part loss suited to series with many zeros, a training
recipe that runs on one GPU, and an evaluation on real aftermarket parts demand.
2  Method
2.1  Base model
Strata-Base is a decoder-only patch model with 110 million parameters, pretrained by Larkmoor AI on 1.9
billion observations from public and licensed sources. It is available to customers through the Larkmoor
platform. The input patch length is 8 and the context length is 104 weeks.
2.2  Adapters
For each attention projection with weight matrix W we learn a low-rank update, leaving W unchanged:
(1)
We use rank r = 8 and α = 16. This gives 1.5 million trainable parameters, 1.4% of the total.
2.3  Two-part loss
The output head predicts the probability of demand in a week and the expected size given demand. With z the
indicator that demand is positive, we minimise
(2)
with λ = 0.5 chosen on a validation window. The forecast is the product of the two parts. Training uses a
cosine schedule for 12 epochs. The adapters are re-trained monthly in deployment.

--- page 2 of 4 ---
Fine-Tuning Pretrained Time Series Models for Intermittent Demand
2
3  Experimental setup
Data. We use weekly demand from one European automotive aftermarket wholesaler, a Larkmoor customer,
covering January 2023 to June 2025. The full catalogue contains 22,700 active items. We retain the 3,120
items with at least 30 non-zero weeks in the most recent 104, so that there is enough signal for both parts of the
loss. The retained items account for 71% of unit volume. Their median average inter-demand interval (ADI) is
1.6 weeks.
Protocol. The last 13 weeks (April to June 2025) are held out. All methods forecast the 13 weeks from a
single origin. We report weighted absolute percentage error (WAPE), total absolute error divided by total
demand, on weekly item-level forecasts. Adapted results are the mean of three random seeds.
Baselines. We compare with seasonal naive, Croston's method [4], automatic ETS, DeepAR [6] trained on
the retained items, and Strata-Base zero-shot. Results for a gradient boosting model with default settings are
given in Appendix A.
4  Results
Table 1 reports the main comparison. The adapted model has the lowest error. Relative to Croston's method
the reduction is 17.0%, relative to ETS 15.1% and relative to DeepAR 9.0%. Adapting the model improves on
its zero-shot version by 7.0%. The standard deviation across seeds is 0.006.
Table 1. WAPE on 3,120 items, 13-week holdout. Lower is better.
Method
WAPE
Reduction by Strata-LoRA
Seasonal naive
0.864
31.0%
Croston
0.718
17.0%
ETS
0.702
15.1%
DeepAR
0.655
9.0%
Strata-Base, zero-shot
0.641
7.0%
Strata-LoRA (ours)
0.596
4.1  Effect of intermittence
Table 2 splits the gain over zero-shot by the degree of intermittence. Adaptation helps in every group. The gain
is largest for items that sell in most weeks and smaller for items with long gaps, where each item contributes
few non-zero observations.
Table 2. Gain of Strata-LoRA over Strata-Base zero-shot, by average inter-demand interval.
ADI (weeks)
Items
Zero-shot WAPE
Adapted WAPE
Gain
1.00 to 1.32
1,014
0.534
0.487
8.8%
1.32 to 2.00
1,704
0.688
0.644
6.4%
Over 2.00
402
0.912
0.893
2.1%
4.2  How much data is needed?
We repeated the adaptation with random subsets of items (Figure 1). With 250 items the gain over zero-shot is
about 1%. With 1,000 items it is 4.7%. The curve has not flattened at 3,120 items, and we expect further gains
for larger catalogues.

--- page 3 of 4 ---
Fine-Tuning Pretrained Time Series Models for Intermittent Demand
3
Figure 1. Error of the adapted model by number of items used for training.
4.3  Cost
One adaptation run takes 5.5 hours on a single data-centre GPU with 40 GB of memory. Forecasting the
retained items takes under a minute. At current cloud prices we estimate the monthly cost at less than US$25.
5  Discussion
The results show that a modest amount of adaptation brings a general model close to the needs of parts
demand. The approach removes the choice between simple methods that cope with zeros and deep models that
learn across items.
Our evaluation has limits. It covers one wholesaler and one season. We evaluated expected demand and did
not study prediction intervals; extending the two-part head to full predictive distributions, as needed for safety
stock, is left to future work. Items with fewer than 30 non-zero weeks were not tested. We plan to repeat the
study with further customers in 2026.
6  Conclusion
Low-rank adaptation gives pretrained time series models a practical route into intermittent demand. Adapter
training code is available on request. Strata-Base is available under a commercial licence.
Disclosure
All authors are employees of Larkmoor AI, which develops and sells the Strata models. The data owner
reviewed the manuscript before release.
References
[1] A. F. Ansari et al. Chronos: Learning the language of time series. Transactions on Machine Learning Research, 2024.
[2] T. Chen, C. Guestrin. XGBoost: A scalable tree boosting system. KDD, 2016.
[3] A. Das, W. Kong, R. Sen, Y. Zhou. A decoder-only foundation model for time-series forecasting. ICML, 2024.
[4] J. D. Croston. Forecasting and stock control for intermittent demands. Operational Research Quarterly, 23(3), 1972.
[5] E. J. Hu et al. LoRA: Low-rank adaptation of large language models. ICLR, 2022.
[6] D. Salinas, V. Flunkert, J. Gasthaus, T. Januschowski. DeepAR: Probabilistic forecasting with autoregressive recurrent
networks. International Journal of Forecasting, 36(3), 2020.
[7] A. C. Türkmen, T. Januschowski, Y. Wang, A. T. Cemgil. Forecasting intermittent and sparse time series: A unified
probabilistic framework via deep renewal processes. PLOS ONE, 16(11), 2021.
Appendix A. Additional baseline and settings
Table 3 adds a global gradient boosting model [2] with 13 weekly lags, rolling means, month and product
group. We used library default hyperparameters and did not tune it. Its error is 0.617. The adapted model
improves on it by 3.4%.

--- page 4 of 4 ---
Fine-Tuning Pretrained Time Series Models for Intermittent Demand
4
Table 3. Gradient boosting comparison on the same 3,120 items and holdout.
Method
WAPE
Training time
Gradient boosting (default settings)
0.617
3 minutes, CPU
Strata-Base, zero-shot
0.641
none
Strata-LoRA (ours)
0.596
5.5 hours, GPU
Table 4. Training settings.
Setting
Value
Adapter rank / alpha
8 / 16
Learning rate
2e-4, cosine decay
Batch size
256 windows
Epochs
12
Occurrence / size weight
1.0 / 0.5
Seeds
3
```

## Pettifer\_2025\_LLM\_override\_field\_trial.pdf

[Open the file](inputs/Pettifer_2025_LLM_override_field_trial.pdf) · PDF, 147 KB

```
--- page 1 of 3 ---
Applied Forecasting Review 8(4), 2025, 3–5
Research article. Received 12 May 2025, accepted 19 September 2025
3
Shrink, Keep or Reject? A Field Trial of a Language Model
Assistant for Forecast Overrides
Rosalind Pettifer, Gethin Maddocks, Temilade Finch
Centre for Judgement and Forecasting, Severnside Business School
Abstract. Planners routinely override statistical forecasts, and many of their changes add little. We
report a 14-week field trial at a plumbing and heating wholesaler in which 4,312 overrides by 11
planners were randomly assigned to one of three treatments: the override stands; a large language
model reads the planner's note and recent demand and recommends keeping, shrinking or rejecting
the override; or a fixed rule discards any override smaller than 15%. Overrides left alone improved
on the statistical forecast by 1.3%. The assistant raised this to 4.7% and the rule to 4.1%. Both beat
no intervention. The difference between them was not statistically distinguishable from zero. The
assistant did better than the rule where the planner's note described a specific event, which was the
case for one override in five.
Keywords: judgemental adjustment; large language models; field experiment; forecast value
added
1  Introduction
In most companies a statistical forecast is a starting point [4]. Planners review it and change what they
believe is wrong. Field evidence on the value of these changes is mixed. Fildes, Goodwin, Lawrence and
Nikolopoulos [2] examined more than 60,000 forecasts in four companies and found that large adjustments
tended to help, small ones often harmed, and upward adjustments were prone to optimism. Simple remedies
follow from these findings, such as ignoring small changes, yet few firms apply them.
Large language models offer another remedy. A planner's note ("Harmon site, 40 boilers, May") holds
information that a statistical model cannot use and that a fixed rule ignores. A model able to read the note
could tell a well-founded override from a hunch. Vendors now offer assistants that promise to do this. We
are not aware of earlier randomised evidence from live operations.
We compare a language model assistant with leaving overrides alone and, importantly, with a rule that
costs nothing.
2  Setting
The partner is a UK plumbing and heating wholesaler with about 260 staff and 16,000 stocked items.
Forecasts are weekly for the coming eight weeks, from an exponential smoothing system, a simpler method
than the global models that led the M5 competition [1]. Eleven planners review exceptions and may
override any forecast. The system asks for a note but does not require one. In the year before the trial,
planners made about 310 overrides a week. Around half changed the forecast by less than 15%.
3  Design
3.1  Treatments
Each new override between 13 January and 20 April 2025 was assigned at random, with equal probability
and stratified by planner, to one of three arms.
A. Stand. The override goes into the plan as entered. This is normal practice.
B. Assistant. A commercially hosted language model receives the item description, 52 weeks of demand,
the statistical forecast, the override and the note. It returns keep, shrink (by half) or reject, with a reason of
at most two sentences. The planner sees the recommendation and can decline it. Customer names in notes
were masked before sending.
C. Size rule. If the override changes the eight-week total by less than 15% the statistical forecast is
restored. Other overrides stand. The planner is told but cannot change it.
Arms received 1,437, 1,438 and 1,437 overrides. Planners knew a trial was under way and could tell
which treatment had been applied.
3.2  Outcome
The outcome is forecast value added (FVA) [3], the reduction in mean absolute error of the final forecast
relative to the statistical forecast over the eight weeks, weighted by item cost:

--- page 2 of 3 ---
R. Pettifer, G. Maddocks and T. Finch
4
(1)
Confidence intervals come from a bootstrap clustered by item. The main comparisons were registered with
the partner before the trial started.
4  Results
4.1  Main comparison
Table 1 gives the results. Overrides left alone improved the forecast slightly. The assistant added 3.4
percentage points and the size rule 2.8 points. The two treatments differ by 0.6 points with an interval from
−1.3 to 2.5. We cannot say that the assistant is better than the rule, and the trial was not large enough to rule
out a modest advantage.
Table 1. Forecast value added by treatment. Higher is better.
Arm or comparison
Overrides
FVA
95% interval
A. Stand
1,437
1.3%
−0.2 to 2.8
B. Assistant
1,438
4.7%
3.3 to 6.1
C. Size rule
1,437
4.1%
2.8 to 5.4
B minus A
3.4 points
1.5 to 5.3
C minus A
2.8 points
1.0 to 4.6
B minus C
0.6 points
−1.3 to 2.5
4.2  What the assistant did
The assistant recommended keeping 41% of overrides, shrinking 33% and rejecting 26%. Planners declined
22% of its recommendations to shrink or reject. Where they declined, FVA was 1.9%, close to arm A. Most
of its rejections were of small overrides: 78% were under 15% in size, so to a large extent the assistant
rediscovered the rule. In arm C the rule restored the statistical forecast for 52% of overrides.
We read all 1,438 reasons. In 37 cases (2.6%) the reason cited something that was neither in the note nor
in the data, for example a promotion that did not exist. Eight of these led to a change in the plan.
4.3  Notes with a specific event
Two coders, blind to outcomes, classified notes as specific when they named an event with a quantity or a
date. This applied to 819 overrides (19%). The rest were vague ("looks low") or empty. Table 2 and Figure
1 show that the advantage of the assistant lies in the specific group. For the remaining four fifths the size
rule is at least as good. The split was planned, but the subgroup is small and the difference of 4.8 points
between B and C has an interval from 0.4 to 9.3.
Table 2. Forecast value added by type of note.
Note
Overrides
A. Stand
B. Assistant
C. Size rule
Specific event
819
7.4%
11.8%
7.0%
Vague or empty
3,493
−0.1%
3.0%
3.4%
All
4,312
1.3%
4.7%
4.1%
Figure 1. Forecast value added by type of note and treatment.

--- page 3 of 3 ---
R. Pettifer, G. Maddocks and T. Finch
5
4.4  Direction and size
In arm A, downward overrides had an FVA of 4.6% and upward overrides of −0.8%, in line with earlier
work [2]. Overrides below 15% had an FVA of −2.2%.
4.5  Cost
The hosted model cost US$0.03 per override and took six seconds on average. The larger cost was
integration and the masking of notes, about seven person-weeks. The size rule took one afternoon.
5  Discussion
A firm whose planners override freely can gain from filtering, and most of the gain is available without a
language model. The assistant has a case where planners record specific events. That suggests a sequence:
apply a size rule, encourage planners to write down the event, its quantity and its date, and consider an
assistant for overrides with such notes once there are enough of them to judge it.
The 15% threshold was chosen from the partner's own history and should not be copied without a check.
Firms that log overrides can find their own threshold from past data, because the statistical forecast, the
override and the outcome are all known.
The trial has limits. It took place in one firm over one season. The statistical forecast was fairly simple;
with a better one the room for planners and assistants alike may differ. Planners knew about the trial and
may have written better notes than usual. The language model was the version offered by the provider at the
time and has since been replaced.
6  Conclusion
Language models can judge forecast overrides usefully, but a simple rule is a demanding benchmark. We
encourage future trials to include one.
Funding and interests
Funded by the Severnside Business School research fund. The language model provider had no part in the
study and supplied no discount.
References
[1] S. Makridakis, E. Spiliotis, V. Assimakopoulos. M5 accuracy competition: Results, findings, and conclusions.
International Journal of Forecasting, 38(4), 2022.
[2] R. Fildes, P. Goodwin, M. Lawrence, K. Nikolopoulos. Effective forecasting and judgmental adjustments: An empirical
evaluation and strategies for improvement in supply-chain planning. International Journal of Forecasting, 25(1), 2009.
[3] M. Gilliland. The Business Forecasting Deal. Wiley, 2010.
[4] F. Petropoulos et al. Forecasting: Theory and practice. International Journal of Forecasting, 38(3), 2022.
```

## Quintanar\_2026\_conformal\_reorder\_points.pdf

[Open the file](inputs/Quintanar_2026_conformal_reorder_points.pdf) · PDF, 158 KB

```
--- page 1 of 3 ---
Journal of Inventory Analytics 14(1), January 2026, 22–24
Received 3 March 2025; revised 22 August 2025; accepted 30 September 2025
22
Class-Conditional Conformal Calibration of Reorder Points under
Intermittent Demand
Beatriz Quintanar and Lauri Hemminki
School of Industrial Engineering, Instituto Técnico del Litoral Norte
Abstract. Reorder points are often set from a forecast quantile of lead-time demand. When demand is intermittent
these quantiles are usually too low, and the realised service level falls short of target. We study split conformal
calibration as a correction that sits on top of any existing forecast. Calibrating all items together restores the average
service level but hides a transfer: fast movers become over-stocked while lumpy items stay below target. Calibrating
separately within demand classes removes the transfer. On 26,300 item-locations from two wholesalers,
class-conditional calibration moved realised cycle service from about 90% to about 95%, the target, and brought every
demand class to within a point of it, for a 4 to 6% increase in stock value. The method needs no retraining of the
forecast, runs in under a minute and is simple to monitor.
Keywords: inventory control; intermittent demand; conformal prediction; service level; safety stock
1  Introduction
Many wholesalers set the reorder point of an item as an
upper quantile of forecast demand over the replenishment
lead time. If the 95% quantile is right, 95% of replenishment
cycles end without a stock-out. If it is too low, service is
worse than planned and the shortfall is found only
afterwards.
For intermittent items the quantile is usually too low.
Demand occurs rarely, large orders more rarely still, and few
items have enough history to show their own tail. Parametric
methods depend on a distribution that may not fit [4];
bootstrap methods can only resample sizes that have been
seen [8]; quantile regression trained across items tends to be
pulled toward the many zeros.
Conformal prediction offers a different kind of remedy [1,
7]. It does not improve the forecast. It measures how far
recent outcomes exceeded the forecast quantile and adds the
correction that would have given the desired coverage. The
guarantee holds in finite samples without assumptions on
the demand distribution, provided past and future errors are
exchangeable. The guarantee is an average, however, and an
average over a mixed catalogue may conceal large differences
between groups of items.
We ask how calibration should be organised for a
catalogue dominated by intermittent items, what it costs in
stock, and where it fails.
2  Method
2.1  Calibrating a lead-time quantile
Let Di be demand for item i over its lead time and Qi the
forecast quantile at the target level 1 − α. On a calibration
window that follows the training period we compute scaled
one-sided errors
(1)
where σi is the mean non-zero demand size of the item.
Scaling by size lets items with different order quantities
share one correction. With n errors in the calibration set, c is
the one at rank (n+1)(1−α), rounded up, when they are sorted
from small to large. The calibrated reorder point is
(2)
The correction may be negative when the original quantile is
too high.
2.2  Pooled and class-conditional versions
Pooled calibration uses one value of c for the whole
catalogue. Class-conditional calibration, also called Mondrian
calibration [9], computes c within groups. We use the four
demand classes of Syntetos, Boylan and Croston [5] as
groups, with the usual cut-offs (1.32 for the inter-demand
interval and 0.49 for the squared coefficient of variation).
2.3  Adaptive version
Exchangeability fails when demand shifts [2]. Following
Gibbs and Candès [3] we also test an adaptive version that
raises the working level after weeks with too many
stock-outs and lowers it after weeks with too few, with step
size 0.01.
3  Data and experiment
Data set A is a wholesaler of maintenance, repair and
operating supplies: 18,400 item-locations in nine warehouses,
of which 10% are smooth, 6% erratic, 53% intermittent and
31% lumpy. Data set B is a wholesaler of agricultural
machinery parts with 7,900 item-locations, 74% intermittent
or lumpy. Both cover five years in weekly buckets. Lead times
are contractual, with a median of four weeks in A and six in
B.
Two base forecasts are used. GBQ is a global gradient
boosted quantile regression. TSB-B combines the estimator of
Teunter, Syntetos and Babai [6] with bootstrapped lead-time
demand. Neither was altered for this study. The calibration
window is the 26 weeks before each forecast origin, with
non-overlapping lead-time windows. We test on the final 52
weeks and re-calibrate every four weeks. The target is 95%
cycle service.
We compare four settings: no calibration, pooled,
class-conditional, and uplift, in which the planner simply
asks the base model for a higher quantile (97.5%) for every
item. Stock is measured as the mean value of stock on hand
in a simulation of a continuous review policy with the
observed demand and lead times.

--- page 2 of 3 ---
B. Quintanar and L. Hemminki / Journal of Inventory Analytics 14(1) (2026) 22–24
23
4  Results
4.1  Service by demand class
Table 1 gives realised cycle service for data set A. Without
calibration both base forecasts miss the target by about five
points, and most of the gap sits with intermittent and lumpy
items. Pooled calibration repairs the average. It does so by
lifting smooth items to about 98%, well above target, while
lumpy items remain three points short. Uplift behaves in the
same way.
Class-conditional calibration brings every class to within
0.6 points of the target. The result does not depend on which
base forecast is used (Figure 1).
Table 1. Realised cycle service (%) in data set A. Target 95%.
Calibration
Smooth
Erratic
Intermit.
Lumpy
All
GBQ base
None
94.0
92.8
90.3
86.9
89.8
Uplift
98.1
97.0
95.5
91.6
94.6
Pooled
97.9
96.8
95.9
92.0
94.9
By class
95.1
94.8
95.0
94.4
94.8
TSB-B base
None
95.6
93.3
90.9
87.6
90.5
Uplift
98.6
97.2
95.2
91.4
94.5
Pooled
98.3
96.9
95.6
92.1
94.9
By class
95.2
94.9
95.1
94.5
94.9
Figure 1. Realised service by class, data set A. Dashed line: target.
4.2  Cost in stock
Table 2 shows the change in average stock value.
Class-conditional calibration raises stock by 5.3% with the
GBQ base and by 4.2% with TSB-B. Pooled calibration costs
more (7.9% with GBQ) and gives a worse distribution of
service. Uplift costs 8.8%. The extra stock goes where the
shortfall was: lumpy items carry 11 to 12% more, smooth
items are almost unchanged. Units back-ordered fall by 31%
with GBQ and 27% with TSB-B.
Table 2. Change in mean stock value (%) against no calibration,
data set A. The last column is weighted by stock value.
Setting
Smooth
Erratic
Intermit. Lumpy
All
GBQ, pooled
+11.6
+10.4
+6.2
+4.1
+7.9
GBQ, by class
+0.9
+2.2
+5.8
+12.4
+5.3
TSB-B, by class
−0.5
+1.6
+4.9
+11.1
+4.2
Share of stock value
30%
14%
34%
22%
4.3  Second data set
Data set B gives the same picture. With the GBQ base, realised
service rises from 89.6% to 94.7% under class-conditional
calibration for 6.1% more stock. Lumpy items go from 86.1%
to 94.2%. Pooled calibration reaches 94.9% overall but leaves
lumpy items at 91.4%.
4.4  How large must a class be?
A correction computed from few errors is itself uncertain.
Table 3 gives the range within which realised coverage
should fall, from the exact Beta distribution of split
conformal coverage [1]. Simulation on subsets of A agrees
closely. We suggest at least 500 errors per group. Splitting
further, for example by class and warehouse, quickly falls
below this for the smaller classes.
Table 3. Central 95% range of realised coverage by number of
calibration errors per group. Target 95%.
Errors in group
Lower (%)
Upper (%)
50
89.4
99.5
200
91.6
97.6
500
92.9
96.7
1,000
93.6
96.3
2,000
94.0
95.9
4.5  Where calibration falls short
Long lead times. For the 1,310 item-locations in A with lead
times over 12 weeks, class-conditional calibration reaches
only 91.2%. A 26-week window contains at most two
non-overlapping lead times for these items. A longer window
helps (93.4% with 52 weeks) but reacts more slowly.
Demand shifts. We re-ran the experiment over the supply
disruptions of 2022. Service under class-conditional
calibration dropped to 92.1%. The adaptive version held
94.3%, with stock swinging more from month to month. In
calm periods the two versions are indistinguishable, and we
suggest the simpler one as a starting point.
Individual items. Coverage holds on average within a class
and not for each item. Within the lumpy class, items with
fewer than four demand weeks a year reach 92.6%.
5  Managerial implications
The method suits firms that already produce a quantile
forecast and find that realised service falls short. It leaves the
forecast alone, so it can be trialled in parallel with the live
system by comparing what the two reorder points would
have done. The computation for data set A takes 40 seconds
on a laptop. We suggest monitoring realised service by class
each month and reviewing the stock effect with purchasing
before release, because the increase is concentrated in slow
items that also carry obsolescence risk. Our simulation does
not price that risk.
6  Conclusion
Conformal calibration is a small addition that closes most of
the gap between planned and realised service under
intermittent demand. Group membership matters more than
the choice of base forecast. Future work should address long
lead times and the cost of obsolescence.

--- page 3 of 3 ---
B. Quintanar and L. Hemminki / Journal of Inventory Analytics 14(1) (2026) 22–24
24
Code and data
A Python implementation is available under the MIT licence
from the authors' institutional repository. The demand data
are confidential. The research was funded by a national
science grant; the authors declare no competing interests.
References
[1] A. N. Angelopoulos, S. Bates. Conformal prediction: A gentle
introduction. Foundations and Trends in Machine Learning, 16(4),
2023.
[2] R. F. Barber, E. J. Candès, A. Ramdas, R. J. Tibshirani. Conformal
prediction beyond exchangeability. Annals of Statistics, 51(2), 2023.
[3] I. Gibbs, E. Candès. Adaptive conformal inference under distribution
shift. NeurIPS, 2021.
[4] A. A. Syntetos, M. Z. Babai, N. Altay. On the demand distributions of
spare parts. International Journal of Production Research, 50(8),
2012.
[5] A. A. Syntetos, J. E. Boylan, J. D. Croston. On the categorization of
demand patterns. Journal of the Operational Research Society, 56(5),
2005.
[6] R. H. Teunter, A. A. Syntetos, M. Z. Babai. Intermittent demand:
Linking forecasting to inventory obsolescence. European Journal of
Operational Research, 214(3), 2011.
[7] V. Vovk, A. Gammerman, G. Shafer. Algorithmic Learning in a
Random World. Springer, 2005.
[8] T. R. Willemain, C. N. Smart, H. F. Schwarz. A new approach to
forecasting intermittent demand for service parts inventories.
International Journal of Forecasting, 20(3), 2004.
[9] V. Vovk, D. Lindsay, I. Nouretdinov, A. Gammerman. Mondrian
confidence machine. Technical report, Royal Holloway, University
of London, 2003.
```

## Reading log.xlsx

[Open the file](inputs/Reading%20log.xlsx) · Excel workbook, 12 KB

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

**Sheet: Radar**

| Topic | Status | Since | Last reviewed | Papers | Where it stands | What would move it |
|---|---|---|---|---|---|---|
| Global tree models | Adopted | 2024-02-05 | 2025-10-14 | P-001, P-002, P-013 | LightGBM, smooth and erratic items | A clear win by something else on our own backtest |
| Intermittent demand methods | Adopted | 2024-03-04 | 2025-10-14 | P-003, P-004 | TSB + bootstrap, intermittent and lumpy items | As above |
| Scoring on quantiles | Adopted | 2024-04-01 | 2025-10-14 | P-005 | All backtests use 90/95 quantile loss and realized service by class | n/a |
| Pretrained time series models | Watch | 2025-02-18 | 2025-10-14 | P-015, P-016, P-021 | Getting better every release. Tests are not on our kind of demand | An independent test on industrial parts, by demand class, scored at the 95% level and not only on average error |
| Conformal calibration | Watch | 2024-08-20 | 2025-10-14 | P-011, P-018, P-019 | Aimed at our service gap on slow movers (89% against 95%) | A test on intermittent demand showing service by demand class and the effect on stock |
| Decision-focused learning | Watch | 2024-11-26 | 2025-10-14 | P-014 | Needs shortage costs by item, which we do not have | Finance agrees a shortage cost, even a rough one |
| Tabular foundation models | Watch | 2025-10-14 | 2025-10-14 | P-022 | Small tables only | A side job with under 10k rows where LightGBM struggles |
| Deep global models | Park | 2024-07-01 | 2025-10-14 | P-008, P-009, P-010, P-017 | GPU and upkeep, no clear gain | We get a GPU for some other reason |
| Temporal aggregation | Park | 2024-06-03 | 2025-10-14 | P-006 | Tried May 2024, no gain over TSB at 95% | n/a |
| Hierarchical reconciliation | Park | 2024-04-15 | 2025-10-14 | P-007 | No one needs branch and DC forecasts to add up | Purchasing moves to DC-level buying |
| Language models as forecasters | Park | 2025-10-14 | 2025-10-14 | P-012, P-020 | P-020 closed it | n/a |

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

## Renneke\_2025\_pretrained\_forecasters\_spare\_parts.pdf

[Open the file](inputs/Renneke_2025_pretrained_forecasters_spare_parts.pdf) · PDF, 150 KB

```
--- page 1 of 3 ---
5th Workshop on Forecasting for Operations and Supply (FOPS 2025), Rotterdam, 4–5 December 2025
Peer-reviewed workshop paper
1
FOPS 2025
Do Pretrained Forecasters Help with Spare Parts?
A Benchmark on Four Industrial Distributors
Tobias Renneke, Marit Oldervik, Devika Sundaresh
Institute for Supply Systems, Halden Polytechnic
Abstract. Pretrained time series models promise accurate zero-shot forecasts with no local training. Most published
evidence comes from public collections dominated by regular, high-volume series. We evaluate three openly available
pretrained models on 40,900 weekly demand series from four industrial distributors, 83% of which are intermittent or
lumpy, against standard intermittent-demand methods and a globally trained gradient boosting model. On a conventional
scaled absolute error the pretrained models win in every demand class. On the upper quantiles that set safety stock the
picture changes: they improve on gradient boosting by 2 to 5% for smooth and erratic items, but are 9 to 13% worse than a
simple bootstrap method for intermittent and lumpy items, and they under-cover. The benefit is largest where little local
history exists and fades to under 3% once three years of data are available. We recommend that results on intermittent
demand be reported by demand class and on the quantile used for the stocking decision.
Keywords: intermittent demand; pretrained models; spare parts; quantile forecasting; benchmark
1  Introduction
A distributor of bearings, fasteners or hydraulic fittings holds
tens of thousands of items, most of which sell in a handful of
weeks each year. Forecasting methods for such items have their
own literature, starting with Croston [3] and continuing through
the bias-corrected estimator of Syntetos and Boylan [10] and
the obsolescence-aware variant of Teunter, Syntetos and Babai
[11]. In practice these methods now sit beside global machine
learning models, which did well in the M5 competition [8].
Since 2023 a third option has appeared. Large models
pretrained on broad collections of time series can forecast a
new series directly from its recent values, without local training
[1, 4]. Public leaderboards have made progress visible [2], but
the collections behind them contain few series in which most
observations are zero. For a distributor this leaves two open
questions. Do the gains carry over to intermittent demand? And
do they carry over to the upper quantiles, which are what a
reorder point is actually built from?
This paper reports a benchmark designed around those
questions. We make three contributions: (i) results on four
proprietary data sets that cannot have been part of any
pretraining corpus; (ii) results split by demand class and by
forecast quantile; (iii) an analysis of how the advantage depends
on the length of local history and on compute.
2  Related work
Studies of intermittent demand have repeatedly found that the
ranking of methods depends on the error measure. Kolassa [7]
shows that absolute errors reward biased forecasts of count data
and argues for scoring the full predictive distribution.
Comparisons that include global models report gains from
pooling information across items, mostly on retail data with
prices and promotions [8]. Work on pretrained models reports
average ranks over many collections [1, 2, 4]; to our knowledge
none reports results on industrial demand by class.
3  Data
Four 
distributors 
supplied 
weekly 
unit 
demand 
by
stock-keeping unit and location under research agreements.
Series span 156 to 208 weeks. Demand is recorded at the
requested date and includes back orders; returns are netted in
the week of the original sale. We removed items with no
demand in the training period (6.1% of series) and did nothing
else to select series.
Series are classified with the usual cut-offs on the average
inter-demand interval (ADI, 1.32) and the squared coefficient
of variation of non-zero demand (CV2, 0.49) [9]. Table 1 gives
the counts. Classes are fixed on the training period so that no
series changes class during the evaluation.
Table 1. Number of series by distributor and demand class.
Distributor
Smooth
Erratic
Intermit.
Lumpy
Total
D1 bearings, drives
1,562
994
7,100
4,544
14,200
D2 fasteners
1,344
864
4,608
2,784
9,600
D3 hydraulics
321
268
2,728
2,033
5,350
D4 electrical MRO
1,058
705
6,462
3,525
11,750
All
4,285
2,831
20,898
12,886
40,900
Share
10%
7%
51%
32%
4  Methods
4.1  Local and global baselines
Zero forecasts zero in every week and is included as a check on
the metrics. S-Naive repeats the same week of the previous
year. SBA and TSB are the estimators of [10] and [11] with
smoothing parameters selected per series. TSB-B adds quantiles
by bootstrapping non-zero demand sizes and occurrence over
the horizon. ETS is automatic exponential smoothing. LGBM is
one LightGBM model per distributor with lag, rolling, calendar
and category features, trained with a quantile objective [6] and
tuned on the last 26 training weeks with 60 random
configurations.

--- page 2 of 3 ---
Renneke, Oldervik and Sundaresh: Do Pretrained Forecasters Help with Spare Parts?
2
FOPS 2025
4.2  Pretrained models
We evaluate three pretrained models, used zero-shot with a
context of up to 104 weeks. We report them by architecture and
size, because the product checkpoints are superseded every few
months and our interest is in the approach. PT-A is a
decoder-only patch model with about 205 million parameters.
PT-B is an encoder-decoder with about 46 million parameters
that outputs quantiles directly. PT-C is an all-MLP model with
about 9 million parameters. PT-A and PT-B have weights under
the Apache 2.0 licence. PT-C is released for research use only.
The versions tested were current in July 2025.
4.3  Evaluation
We forecast 13 weeks ahead from eight rolling origins spaced
four weeks apart. Point accuracy is measured with the mean
absolute scaled error (MASE) [5] of the median forecast. For
the upper tail we use the scaled quantile loss at level τ = 0.95,
(1)
where s is the in-sample mean absolute one-step difference of
the series. We also report coverage, the share of weeks in which
demand did not exceed the 95% quantile. Averages are over
series and origins. Confidence intervals for relative differences
come from 2,000 bootstrap resamples of series, stratified by
distributor.
5  Results
5.1  Point accuracy
Table 2 shows the result that most readers will expect from the
recent literature. PT-A has the lowest MASE of any forecasting
method in every class and is 13% better than LGBM overall.
The gap is widest for lumpy items.
The first row explains why this should be read with care. A
forecast of zero beats every method on intermittent and lumpy
series. The median of weekly demand for such items is zero, so
absolute error rewards forecasts that sit close to zero, whatever
they say about the weeks when demand does occur [7]. PT-A's
median forecast is exactly zero for 71% of lumpy series-weeks,
against 38% for LGBM.
Table 2. MASE by demand class, 13-week horizon. Lower is better.
Best forecasting method in bold (Zero excluded).
Method
Smooth
Erratic
Intermit.
Lumpy
All
Zero
2.41
1.38
0.71
0.66
0.92
S-Naive
1.02
1.08
1.04
1.07
1.05
SBA
0.86
0.91
0.93
0.96
0.93
TSB
0.85
0.90
0.90
0.93
0.90
ETS
0.79
0.86
0.95
0.99
0.94
LGBM
0.74
0.81
0.84
0.88
0.84
PT-A (205M)
0.72
0.77
0.74
0.70
0.73
PT-B (46M)
0.73
0.78
0.76
0.72
0.75
PT-C (9M)
0.77
0.83
0.79
0.75
0.78
5.2  Upper quantiles
Table 3 gives the 95% quantile loss. For smooth and erratic
items the pretrained models keep a modest lead: relative to
LGBM, PT-A is better by 3.0% (smooth, interval 0.8 to 5.1)
and 4.5% (erratic, 2.1 to 6.9), and PT-B by 2.1% (−0.3 to 4.4)
and 3.6% (1.1 to 6.0). For intermittent and lumpy items the
order is reversed. TSB-B is the best method in both classes.
PT-A is 8.7% worse than TSB-B on intermittent and 12.1%
worse on lumpy items; PT-B is 9.7% and 13.1% worse.
Table 3. Scaled quantile loss at the 95% level. Lower is better. Best in
bold.
Method
Smooth
Erratic
Intermit.
Lumpy
All
S-Naive
0.412
0.553
0.781
0.934
0.775
TSB-B
0.281
0.377
0.402
0.489
0.415
ETS
0.262
0.371
0.468
0.592
0.479
LGBM
0.236
0.334
0.419
0.521
0.426
PT-A (205M)
0.229
0.319
0.437
0.548
0.442
PT-B (46M)
0.231
0.322
0.441
0.553
0.446
PT-C (9M)
0.246
0.347
0.463
0.571
0.466
Coverage (Table 4) shows where the loss comes from. On
lumpy items a nominal 95% quantile from PT-A is exceeded
about one week in six. None of the methods reaches nominal
coverage on lumpy demand, TSB-B included. The pattern holds
for each of the four distributors; D3, with the most lumpy items,
has the largest gap. At the 90% level the ranking is the same
and the differences are about half the size.
Table 4. Coverage (%) of the nominal 95% quantile.
Method
Smooth
Erratic
Intermit.
Lumpy
All
TSB-B
95.9
93.7
92.4
90.6
92.3
LGBM
94.1
93.0
90.8
88.2
90.5
PT-A (205M)
94.4
93.5
87.9
84.1
87.8
PT-B (46M)
94.2
93.2
87.3
83.5
87.2
PT-C (9M)
93.1
91.6
85.8
81.9
85.7
Table 5 repeats the comparison for each distributor. The
direction is the same in all four.
Table 5. Change in 95% quantile loss by distributor, PT-B against the
stronger baseline for each group. Negative favours PT-B.
Distributor
Smooth and erratic, vs
LGBM
Intermittent and lumpy,
vs TSB-B
D1 bearings, drives
−2.9%
+10.6%
D2 fasteners
−3.4%
+9.2%
D3 hydraulics
−1.2%
+15.2%
D4 electrical MRO
−2.4%
+11.4%
All
−2.8%
+11.1%
5.3  Length of local history
To see when pretraining pays, we truncated the training data of
the smooth and erratic series and repeated the comparison
(Figure 1). With 13 weeks of history PT-B improves on LGBM
by 21% in quantile loss. With 26 weeks the gain is 14%, with
52 weeks 8%, with 104 weeks 4%, and with the full history
2.8%. We read this as the expected behaviour of a strong prior:
it substitutes for data that the user does not have.

--- page 3 of 3 ---
Renneke, Oldervik and Sundaresh: Do Pretrained Forecasters Help with Spare Parts?
3
FOPS 2025
Figure 1. Reduction in 95% quantile loss of PT-B relative to LGBM
on smooth and erratic series, by length of history.
5.4  Compute
Table 6 lists run time for one weekly refresh of 10,000 series.
PT-B is practical without a graphics processor. PT-A is not, for
a catalogue of any size. LGBM time includes retraining.
Table 6. Wall-clock minutes per 10,000 series, 13-week horizon, all
quantiles.
Method
16-core CPU
One mid-range GPU
TSB-B
2
n/a
LGBM (train + predict)
6
n/a
PT-A (205M)
94
4
PT-B (46M)
11
1
PT-C (9M)
3
under 1
6  Discussion
For a distributor with several years of clean history and a tuned
global model, our results do not support replacing the existing
system. The case is stronger for firms starting out, for recently
acquired branches whose history cannot be migrated, and for
fast-moving items where forecasts are currently made with
simple smoothing. A mixed policy, with a pretrained model for
smooth and erratic items and TSB-B for the rest, gave the
lowest overall quantile loss in our data (PT-A with TSB-B,
0.406), but LGBM combined with TSB-B was almost level
with it (0.407). TSB-B alone scored 0.415.
Three limits apply. First, we tested models as released;
fine-tuning on local data, or recalibrating the quantiles
afterwards, might close part of the gap on intermittent items.
Second, the models did not receive price, lead-time or customer
information, and LGBM did not either. Third, we measure
forecast quality and not stock outcomes, although the quantile
loss at 95% is closely tied to the holding and shortage trade-off.
7  Conclusion
Pretrained forecasters transfer to industrial demand better than
many practitioners suspect, and less completely than average
error scores suggest. Evaluations on intermittent demand should
be reported by demand class and on the quantile that drives the
decision. Evaluation code and the class-level results for each
distributor are available from the authors; the demand data are
not.
References
[1] A. F. Ansari et al. Chronos: Learning the language of time series.
Transactions on Machine Learning Research, 2024.
[2] T. Aksu et al. GIFT-Eval: A benchmark for general time series
forecasting model evaluation. arXiv preprint, 2024.
[3] J. D. Croston. Forecasting and stock control for intermittent demands.
Operational Research Quarterly, 23(3), 1972.
[4] A. Das, W. Kong, R. Sen, Y. Zhou. A decoder-only foundation model
for time-series forecasting. ICML, 2024.
[5] R. J. Hyndman, A. B. Koehler. Another look at measures of forecast
accuracy. International Journal of Forecasting, 22(4), 2006.
[6] G. Ke et al. LightGBM: A highly efficient gradient boosting decision
tree. NeurIPS, 2017.
[7] S. Kolassa. Evaluating predictive count data distributions in retail
sales forecasting. International Journal of Forecasting, 32(3), 2016.
[8] S. Makridakis, E. Spiliotis, V. Assimakopoulos. M5 accuracy
competition: Results, findings, and conclusions. International Journal
of Forecasting, 38(4), 2022.
[9] A. A. Syntetos, J. E. Boylan, J. D. Croston. On the categorization of
demand patterns. Journal of the Operational Research Society, 56(5),
2005.
[10] A. A. Syntetos, J. E. Boylan. The accuracy of intermittent demand
estimates. International Journal of Forecasting, 21(2), 2005.
[11] R. H. Teunter, A. A. Syntetos, M. Z. Babai. Intermittent demand:
Linking forecasting to inventory obsolescence. European Journal of
Operational Research, 214(3), 2011.
```

## Research scan Fall 2025.docx

[Open the file](inputs/Research%20scan%20Fall%202025.docx) · Word document, 41 KB

Walworth Run Supply Co., Analytics. 14 October 2025. Prepared by Abebe Carr.  
For Folake Mills, Judith Martinez, Andre Lane and the analytics team.

#### In short

We read four papers this quarter. None of them gives us a reason to change how we forecast today. Two are worth keeping a close eye on.

- Ready-made forecasting models, trained by someone else on huge piles of data, keep getting better. The tests are mostly on things like electricity, web traffic and shop sales. Very little of it looks like bearings that sell three times a year, so we wait for a test that does.

- There is a simple add-on that checks how often our safety stock actually held and nudges it up or down to hit the target. The theory is solid. We have not yet seen it tried on slow-moving parts, or seen what it does to the stock bill. If that turns up, we should try it.

- Using chatbots of the ChatGPT kind to do the forecasting itself looks like a dead end for us.

- Nothing to decide this quarter. No trial proposed for Q4; the team is on the Toledo data load.

#### What's moving

**1. Pretrained models are now tested on common ground.** Until last year every group picked its own test data. GIFT-Eval (P-021) gives one shared set and keeps it apart from training data. That makes claims easier to compare. The closest thing to us in it is a small car-parts set.

**2. Language models are not time series models.** P-020 swaps the language model out of three published forecasters and loses nothing in most tests. Together with P-012 last year, that is enough for us to stop following the idea of prompting a chatbot for a forecast. Other uses of language models, such as reading text we already hold, are a separate question and are not covered here.

**3. Honest uncertainty is getting cheaper.** Conformal methods (P-011, P-018, now P-019) correct a forecast range from its own recent misses, whatever model made it. P-019 shows how to keep that working when demand drifts. The gap is evidence on intermittent demand.

#### Papers at a glance

| **ID** | **Paper**                                                                                                   | **What was tested**                                                                            | **Main result**                                                                               | **Evidence** | **For us** |
|--------|-------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|--------------|------------|
| P-019  | Barber, Candès, Ramdas, Tibshirani. Conformal prediction beyond exchangeability. Annals of Statistics, 2023 | Weighted conformal intervals when data drift; theory, simulations, real data incl. electricity | Coverage loss is bounded by how far the data have drifted; recent points can be weighted more | Fair         | Watch      |
| P-020  | Tan et al. Are Language Models Actually Useful for Time Series Forecasting? NeurIPS 2024                    | Three LLM-based forecasters with the LLM removed or replaced                                   | Simpler versions as good or better in most cases, and far faster                              | Strong       | Park       |
| P-021  | Aksu et al. GIFT-Eval. arXiv, 2024                                                                          | Shared benchmark for pretrained and other forecasters, 23 data sets                            | Pretrained models strong on average, not on every domain or frequency                         | Fair         | Watch      |
| P-022  | Hollmann et al. Accurate predictions on small data with a tabular foundation model (TabPFN). Nature, 2025   | Pretrained model for small tables, up to 10,000 rows                                           | Beats tuned boosting on small tables with almost no tuning                                    | Fair         | Watch      |

#### Paper notes

##### P-019 Conformal prediction beyond exchangeability

**What they did.** Standard conformal prediction assumes past and future errors are interchangeable. The authors give recent errors more weight and work out how much coverage can be lost when that assumption breaks.

**What they found.** The loss is limited by how different the old data are from the new. In their drifting examples the weighted version stays near target where the plain one slips.

**How far to trust it.** Fair. Careful theory from independent authors, but no demand data and nothing with lots of zeros.

**For us.** Our 95% reorder points hold about 89% of the time on slow movers, so this is aimed at a problem we have. We need to see it on intermittent demand, by demand class, with the stock cost. Stays at Watch.

##### P-020 Are language models actually useful for time series forecasting?

**What they did.** Took three well-known forecasting methods built around a language model and removed it, or put a basic layer in its place.

**What they found.** Accuracy did not get worse in most cases and often improved. Training and prediction were far quicker.

**How far to trust it.** Strong. Independent, public code, many data sets, simple test that answers the question.

**For us.** Closes the topic for us. Move from Watch to Park.

##### P-021 GIFT-Eval

**What they did.** A benchmark of 23 data sets and roughly 144,000 series across seven domains, with a separate pretraining set that does not overlap.

**What they found.** Pretrained models do well on average. Rankings move around by domain, frequency and horizon.

**How far to trust it.** Fair. Good design. Average rank hides a lot, and the authors also build one of the models in this field.

**For us.** We would want results on industrial parts, split by demand class, and at the 95% level we stock to. A good average error is not enough. Stays at Watch.

##### P-022 TabPFN

**What they did.** A model pretrained on millions of synthetic tables that predicts on a new small table without tuning.

**What they found.** Better than tuned boosting on data sets up to 10,000 rows and 500 columns, in seconds.

**How far to trust it.** Fair. Very thorough testing, though none of it is demand data and our main training table is far bigger than the limit.

**For us.** Possible for small side jobs such as supplier late-delivery risk. New on the radar at Watch.

#### Radar changes

| **Topic**                      | **Was** | **Now** | **Why**                                                       |
|--------------------------------|---------|---------|---------------------------------------------------------------|
| Language models as forecasters | Watch   | Park    | P-020. Removing the language model costs nothing.             |
| Tabular foundation models      | New     | Watch   | P-022. Interesting for small tables only.                     |
| Pretrained time series models  | Watch   | Watch   | P-021. Better tests, still not our kind of demand.            |
| Conformal calibration          | Watch   | Watch   | P-019. Right problem, no evidence on intermittent demand yet. |

Everything else on the Radar tab is unchanged.

#### What we run today

For reference when reading "For us".

[TABLE]

## Vrijling\_2025\_text\_embeddings\_cold\_start.pdf

[Open the file](inputs/Vrijling_2025_text_embeddings_cold_start.pdf) · PDF, 135 KB

```
--- page 1 of 3 ---
Conference on Applied Machine Learning in Supply Chains (AMLSC 2025), Ghent, 14–16 October 2025
Full paper, peer reviewed
1
AMLSC 2025
What's in a Description? Text Embeddings for
Cold-Start Demand Forecasting in Wholesale
Sanne Vrijling, Mads Thorhauge, Piet Ossewaarde
Department of Data-Driven Operations, Hogeschool Scheldemond
Abstract. New items have no demand history, and wholesalers add thousands of them each year. The usual
fallback is the average of the item's category. Item master data also holds a short text description, which is
seldom used because it is abbreviated and inconsistent. We encode descriptions with a small sentence encoder
that runs on an ordinary server and feed the vectors to a gradient boosting model together with structured
attributes. On 6,480 item introductions at one technical wholesaler, the combined model lowers weighted
absolute percentage error in the first 13 weeks from 0.94 for the category average and 0.86 for attributes alone
to 0.78. The advantage shrinks as sales history builds up and is gone within the first year. About half of the gain
depends on expanding abbreviations first. For items that replace an existing item, carrying over the
predecessor's history is better than any model we tested.
Keywords: cold start; new products; text embeddings; wholesale; demand forecasting
1  Introduction
A technical wholesaler carries electrical components,
fasteners, pneumatic fittings and hand tools from several
hundred suppliers. Catalogues change all the time. At our
partner company one active item in nine was introduced
within the last twelve months. Each introduction needs an
opening stock decision before a single unit has been sold.
Forecasting methods that rely on demand history have
nothing to work with here. Planners fall back on the
average of the item's category, sometimes adjusted by
hand. Categories are broad: the category "ball valves,
brass" at our partner covers items selling two units a year
and items selling two hundred.
Most item records do contain a description, typed by a
product manager to fit a 40-character field. "BALL VLV
BRS 1/2 FNPT LVR HDL" tells an experienced buyer a
good deal. Recent sentence encoders [5, 6] turn text into
vectors in which similar descriptions lie close together,
and small versions run without special hardware. We ask
three practical questions. Do embeddings of such
descriptions improve forecasts for new items beyond the
structured attributes? How long does the benefit last?
How much preparation does the text need?
2  Related work
Forecasting for new products traditionally relies on
analogues chosen by experts or by clustering on attributes
[1, 3]. Fashion retail has led the use of images and text for
the same purpose [4], with short life cycles and rich
product copy. Wholesale differs on both counts: items
live for years and the text is terse. We know of no
published test on technical items.
3  Data
The partner supplied four years of weekly demand (2021
to 2024) and the item master. We take all 6,480 items
introduced in the period with at least 52 weeks of sales
after 
introduction. 
Of 
these, 
2,009 
(31%) 
are
supersessions, where the supplier replaced an old part
number with a new one and the master holds a link to the
predecessor. The other 4,471 are treated as truly new.
Descriptions are in English, Dutch or Danish depending
on the supplier, with a median length of 34 characters.
Structured attributes are category (412 levels), supplier,
list price, unit of measure, pack size and number of
branches stocking the item at launch.
Introductions are ordered by date. The first 70% are
used for training and validation and the last 30% for
testing. A model never sees an item introduced later than
the ones it forecasts.
4  Methods
4.1  Text preparation
Descriptions are lower-cased and split into tokens. A
dictionary of 640 entries expands abbreviations ("vlv" to
"valve", "brs" to "brass") and standardises sizes and
thread names. Two of the authors built the dictionary with
a product manager in about two working weeks, starting
from the most frequent tokens. The 640 entries cover 91%
of abbreviated tokens.
4.2  Encoder
We use an openly licensed multilingual sentence encoder
with 33 million parameters that gives a 384-dimensional
vector. It is used as released. Encoding 100,000
descriptions takes nine minutes on a 16-core server
without a graphics processor. No data leaves the company
network. For the boosting models the vectors are reduced
to 32 dimensions with principal component analysis fitted
on the training items.

--- page 2 of 3 ---
Vrijling, Thorhauge and Ossewaarde. What’s in a Description?
2
AMLSC 2025
4.3  Forecasting models
Category mean is the average weekly demand of items in
the category at the same age. Attr-GBM is a LightGBM
model [2] on structured attributes and item age. Emb-kNN
averages the demand of the 15 nearest earlier
introductions in embedding space. Attr+Emb-GBM adds
the 32 text dimensions to Attr-GBM. From week 14,
Own-GBM uses the item's own sales to date with
attributes, as the partner's standard forecast does. For
supersessions, Predecessor simply continues the forecast
of the old item.
4.4  Measure
We report weighted absolute percentage error (WAPE):
the sum of absolute errors in weekly demand divided by
the sum of demand, over the test items in each age band.
Forecasts for weeks 1 to 13 are made at introduction, for
weeks 14 to 26 at week 13, and for weeks 27 to 52 at
week 26.
5  Results
5.1  Truly new items
Table 1 shows errors by age band. In the first 13 weeks
text and attributes together lower WAPE by 17% against
the category mean and by 9% against attributes alone.
The two sources are complementary: nearest neighbours
in text space beat the attribute model slightly, and the
combination beats both.
In weeks 14 to 26 the combined model is still best, by
5% over attributes. By the second half of the year the
item's own sales carry more information than any
analogue, and the text adds nothing to a forecast that uses
them.
Table 1. WAPE for truly new items by weeks since introduction
(test set). Lower is better.
Model
1–13
14–26
27–52
Category mean
0.94
0.83
0.76
Attr-GBM
0.86
0.74
0.61
Emb-kNN
0.83
0.76
0.69
Attr+Emb-GBM
0.78
0.70
0.60
Own-GBM
n/a
0.73
0.57
5.2  Does the text need cleaning?
Table 2 gives an ablation for the first 13 weeks. Raw
descriptions bring WAPE from 0.86 to 0.82. Expanding
abbreviations brings it to 0.78. Half of the benefit is
therefore available at once and the other half takes the
dictionary. Correcting the language mix by machine
translation made no difference.
Table 2. Ablation, truly new items, weeks 1–13.
Text input
WAPE
Gain over Attr-GBM
None (Attr-GBM)
0.86
Raw description
0.82
5%
Abbreviations expanded
0.78
9%
Expanded and translated
0.78
9%
5.3  Supersessions
When a predecessor is known its history should be used.
On the superseding items Predecessor reaches a WAPE of
0.61 in the first 13 weeks, against 0.73 for
Attr+Emb-GBM and 0.89 for the category mean. At the
partner only 58% of the links had been entered when the
item was launched; the rest were added later. Keeping
that field complete would have helped more than any
model.
5.4  How many past introductions are needed?
Figure 1 varies the number of training introductions. With
500 the text adds almost nothing to what attributes
achieve with the full training set. The error falls steadily
up to the full training set of truly new items, about 3,100.
Figure 1. Error for truly new items by size of training set.
5.5  Where it helps most
Gains are largest in broad categories. In the quarter of
categories with the widest spread of demand, WAPE falls
by 14% against Attr-GBM; in the narrowest quarter it
falls by 3%. Items with descriptions under 15 characters
show no gain. The most common visible error is a match
on size and material across different functions, such as a
brass plug matched with brass valves of the same thread.
6  Discussion
The gain is real but bounded in time. A wholesaler that
switches items to its standard forecast after half a year
would use text features for the first two quarters of an
item's life, which is also when opening stock is committed
and when mistakes are hardest to reverse.
The study has limits. It covers one company. We
measured forecast error and not the stock or service that
follows from it, and we forecast expected demand only.
New items were included if they stayed active for a year,
so early failures are missing and errors for a complete set
of introductions would be higher for all methods. Finally,
we used an encoder as released. Training it on technical
catalogues may improve it, at the price of more upkeep.
7  Conclusion
Short, untidy item descriptions hold useful information
about demand for new items. A small encoder and a
modest dictionary are enough to use it. We suggest
starting with supersession links, then attributes, then text.

--- page 3 of 3 ---
Vrijling, Thorhauge and Ossewaarde. What’s in a Description?
3
AMLSC 2025
Acknowledgements
We thank the partner company for data and for the time of
its product managers. The company had no role in the
analysis. The abbreviation dictionary is available from the
authors for research use.
References
[1] K. Hu, J. Acimovic, F. Erize, D. J. Thomas, J. A. Van
Mieghem. Forecasting new product life cycle curves: Practical
approach and empirical analysis. Manufacturing & Service
Operations Management, 21(1), 2019.
[2] G. Ke et al. LightGBM: A highly efficient gradient boosting
decision tree. NeurIPS, 2017.
[3] K. B. Kahn. New Product Forecasting: An Applied Approach.
M. E. Sharpe, 2006.
[4] G. Skenderi, C. Joppi, M. Denitto, M. Cristani. Well googled
is half done: Multimodal forecasting of new fashion product
sales with image-based Google Trends. Journal of Forecasting,
43(6), 2024.
[5] N. Reimers, I. Gurevych. Sentence-BERT: Sentence
embeddings using Siamese BERT-networks. EMNLP, 2019.
[6] W. Wang et al. MiniLM: Deep self-attention distillation for
task-agnostic compression of pre-trained transformers.
NeurIPS, 2020.
```
