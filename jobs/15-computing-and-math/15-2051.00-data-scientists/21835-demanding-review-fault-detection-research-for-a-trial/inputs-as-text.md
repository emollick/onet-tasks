# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Munoz\_2025\_FrostFM.pdf

[Open the file](inputs/01_Munoz_2025_FrostFM.pdf) · PDF, 125 KB

```
--- page 1 of 4 ---
Proc. 9th Workshop on Machine Learning for Refrigeration and Building Systems (MLRB 2025), pp. 41–44
41
FrostFM: A Pretrained Transformer for Zero-Shot Fault Detection in
Commercial Refrigeration Telemetry
Susan Munoz, for the FrostFM Team
Vestland Institute of Data Science, Bergen, and Brightloop Analytics
Abstract. Supermarket refrigeration plants are instrumented densely but labelled sparsely, so most fault detectors are trained
one site at a time and do not travel. We present FrostFM, a 48-million-parameter transformer pretrained by masked-patch
reconstruction on 31.4 billion readings from 2,906 refrigeration and cooling systems. FrostFM is applied to a new plant
without labels and without fine-tuning. On the CRB-24 benchmark it reaches an F1 of 94.2%, ahead of every site-trained
baseline we tested and of a general-purpose time-series foundation model; it also leads on two further public benchmarks. The
result suggests that fault detection in refrigeration is following language and vision into a regime where one pretrained model
replaces many bespoke ones, and that zero-shot models are ready for use as an early-warning layer in remote monitoring.
Keywords: foundation models, anomaly detection, refrigeration, zero-shot learning
1  Introduction
A mid-sized supermarket runs between two and five
compressor racks, each feeding twenty or more display cases
and cold rooms. The controllers on those racks have logged
pressures, temperatures and compressor states for two decades,
mostly so that a technician can look back after something has
gone wrong. A growing body of work asks whether the same
records can be used to see trouble coming [1, 2].
The obstacle is labels. A plant fails a handful of times a
year, the technician's note is terse, and what counts as normal
at one site is abnormal at the next. Supervised detectors
therefore stay where they were trained. Unsupervised detectors
travel somewhat better, but must be refitted to every rack and
re-tuned after every refrigerant change or case replacement.
Foundation models offer a way around this. In general
time-series work, large models pretrained on mixed corpora
forecast unseen series with no fitting at all. Refrigeration looks
like a natural next step: the physics is shared across plants,
telemetry is plentiful, and the daily pattern of defrost, trading
hours and ambient temperature gives a pretrained model a
great deal of structure to learn.
We make three contributions. First, we assemble the largest
refrigeration telemetry corpus reported to date. Second, we
train FrostFM on it with a masked-patch objective adapted to
defrost cycles. Third, we evaluate FrostFM zero-shot on three
public benchmarks against four alternatives, and find it first on
all three.
2  Related work
Site-level detection. Rule-based detectors compare superheat,
subcooling and compressor run-time against fixed limits.
Statistical control charts [3] and isolation forests [4] relax the
limits but not the need to refit. Reconstruction models based on
recurrent autoencoders have been the usual deep-learning
choice since 2018 [5].
Transformers for anomaly detection. Attention-based
detectors score each reading by how poorly it is explained by
its neighbours. They lead most leaderboards for server and
spacecraft telemetry, and have been applied to chillers and air
handlers.
Pretrained time-series models. Chronolith and its relatives
are trained on retail, energy, traffic and weather series. They
are strong zero-shot forecasters. Their use as anomaly detectors
is more recent, and to our knowledge none has been pretrained
on refrigeration data.
3  Model and pretraining
3.1  Architecture
FrostFM takes a 24-hour window of 1,440 one-minute
readings on seven channels: suction pressure, discharge
pressure, liquid-line temperature, compressor stages on, rack
power, mean case discharge-air temperature, and outdoor
temperature. Each channel is split into 16-minute patches,
embedded, and given a learned channel token (Figure 1).
Twelve encoder layers of width 512 feed a light decoder that
reconstructs masked patches. Absent channels are replaced by
a mask token, so a plant with four of the seven channels can
still be scored.
Figure 1. FrostFM at inference. The anomaly score of a reading is its
reconstruction error when its patch is masked.
3.2  Objective
We mask 40% of patches, chosen in contiguous blocks of
one to six patches so that the model cannot simply interpolate.
Defrost intervals are tagged from the case-temperature
signature and down-weighted by one half in the loss; without
this the model spends most of its capacity on defrost peaks.
Training used AdamW with a cosine schedule for 420,000
steps at batch size 1,024 on 16 accelerators, or about nine days.

--- page 2 of 4 ---
S. Munoz et al. · FrostFM
42
3.3  Corpus
Table 1 lists the corpus. It covers 2,906 systems and 31.4
billion readings after removing gaps longer than six hours. All
sources were resampled to one minute. The CRB-24 release
files were not part of the corpus, and no evaluation benchmark
was used in pretraining or for model selection.
Table 1. Pretraining corpus after cleaning.
Source
Type
Years Systems Bn rows
NRTA
Supermarket racks,
Norway and Sweden
2019–2023
412
9.1
Brightloop fleet
A
Supermarket racks,
DE and NL
2020–2024
874
11.6
Brightloop fleet
B
Cold stores, NL and
BE
2021–2024
231
3.9
HVAC-Open
Chillers, air handlers
2016–2022
1,102
5.2
Synthetic
Simulated CO2 racks
n/a
287
1.6
Total
2,906
31.4
3.4  Scoring new plants
For a new plant we slide the 24-hour window forward one
minute at a time and record the reconstruction error of the last
patch, averaged over channels and smoothed with a
five-minute median. Scores are standardised per plant on the
first seven days. No labels are used and no weights are
updated.
4  Experimental setup
4.1  Benchmarks
We use three public benchmarks (Table 2). CRB-24 [6] is
the reference benchmark for supermarket refrigeration: 38 CO2
racks with faults labelled from service records. ChillerBench-B
covers water-cooled chillers with induced and natural faults.
MallHVAC-3 covers rooftop units and air handlers in three
shopping centres. Each has an official test split, which we use
unchanged.
Table 2. Test splits. Ratio is the share of readings inside a labelled
anomaly; length is the mean number of one-minute readings per labelled
segment.
Benchmark
Readings
Segments
Ratio
Length
CRB-24
1,877,760
163
5.4%
620
ChillerBench-B
1,205,850
206
8.2%
480
MallHVAC-3
557,440
71
12.1%
950
4.2  Baselines
We compare with an isolation forest on 60-minute summary
features [4]; a recurrent autoencoder [5]; AttnAD, an
attention-based detector; and Chronolith, a general-purpose
time-series foundation model used zero-shot in the same way
as FrostFM. The first three are trained on each benchmark's
official training split. All models see the same channels.
4.3  Metrics
We report precision, recall and F1 over readings, computed
as is standard in this literature [7]: when at least one reading
inside a labelled segment is flagged, all readings in that
segment are counted as detected, reflecting the fact that an
operator needs only one alert per fault. Readings outside the
labelled segments are counted as they are. Each method is
reported at the threshold that gives its best F1 on the
benchmark, so that the comparison reflects the quality of the
score and not of a threshold rule.
5  Results
Table 3. Main results. FrostFM is first on every benchmark.
Benchmark
Method
Prec.
Recall
F1
CRB-24
Isolation forest
0.858
0.884
0.871
Recurrent autoencoder
0.889
0.915
0.902
AttnAD
0.907
0.935
0.921
Chronolith (zero-shot)
0.916
0.942
0.929
FrostFM (zero-shot)
0.931
0.953
0.942
ChillerBench-B
Isolation forest
0.861
0.906
0.883
Recurrent autoencoder
0.903
0.940
0.921
AttnAD
0.921
0.955
0.938
Chronolith (zero-shot)
0.930
0.959
0.944
FrostFM (zero-shot)
0.937
0.966
0.951
MallHVAC-3
Isolation forest
0.928
0.961
0.944
Recurrent autoencoder
0.945
0.972
0.958
AttnAD
0.955
0.979
0.967
Chronolith (zero-shot)
0.960
0.982
0.971
FrostFM (zero-shot)
0.971
0.987
0.979
Table 3 gives the main results. On CRB-24 FrostFM reaches
an F1 of 0.942, against 0.929 for Chronolith and 0.921 for the
best site-trained model. Its lead is smaller on the two HVAC
benchmarks, which lie further from the bulk of the corpus, but
the ordering is the same on all three.
The pattern is consistent with the idea that domain
pretraining matters. Chronolith has never seen a refrigeration
plant and still beats every model trained on the benchmark
itself. FrostFM, with refrigeration in its corpus, improves on
Chronolith by 1.3 points on CRB-24.
5.1  Time to detection
Delay matters as well as detection. For each CRB-24
segment we recorded the time from the start of the labelled
interval to the first reading flagged by FrostFM. The median
delay was 47 minutes, with an interquartile range of 18 to 121
minutes. Of the 163 segments, 24 were flagged within the first
ten minutes. The corresponding medians were 58 minutes for
Chronolith and 74 for AttnAD. FrostFM is therefore both the
most accurate method and the quickest to respond.
5.2  Sensitivity to the threshold
Table 4 shows how F1 on CRB-24 changes as the threshold
is moved away from its best value. Performance falls off
slowly in both directions, and FrostFM stays ahead of the best
value reached by a site-trained model throughout the range.

--- page 3 of 4 ---
S. Munoz et al. · FrostFM
43
Table 4. F1 on CRB-24 as a multiple of the best threshold.
Multiple
0.80
0.90
1.00
1.10
1.25
FrostFM
0.924
0.937
0.942
0.938
0.925
Chronolith
0.903
0.921
0.929
0.922
0.906
5.3  Two examples
In one CRB-24 excerpt an evaporator fan motor fails on the
dairy circuit of a large store. Case temperature climbs over
several hours while suction pressure falls. FrostFM's score
rises sharply once the rack begins to run more stages than the
outdoor temperature explains, and stays high until the repair. In
a second, a slow loss of refrigerant is followed by repeated
short cycling. Here the score is noisy, and crosses the threshold
41 times inside the labelled segment and nine times in the three
days before it. We count those nine readings as false positives,
though a technician might take a kinder view.
5.4  Ablations
Table 5 removes one component at a time on CRB-24.
Dropping the refrigeration sources costs the most. Random
rather than block masking costs 1.1 points. Removing the
defrost weighting costs 0.8 points, nearly all of it in precision.
Table 5. Ablations on CRB-24.
Variant
F1
Full model
0.942
No refrigeration sources in corpus
0.927
Random masking
0.931
No defrost weighting
0.934
Half width (d = 256)
0.936
12-hour window
0.929
5.5  Compute
Scoring one plant for one day, one minute at a time, takes
2.1 seconds on a single data-centre accelerator, or 96 seconds
on an eight-core server processor. Plants logged more coarsely
than one minute can be scored after linear interpolation to one
minute; we have not evaluated this setting.
6  Discussion
The results point in one direction. A single pretrained
model, with no access to labels or to the target plant beyond a
week of standardisation, outperforms models trained for the
task. For operators of large mixed fleets this removes the
largest practical cost of fault detection, which is building and
maintaining a model per site.
We see two lines of follow-up. One is few-shot adaptation: a
small number of confirmed faults from an operator's own fleet
may sharpen the score further. The other is breadth. Ammonia
plants and transport refrigeration are missing from the corpus,
and hydrofluorocarbon racks in warm climates appear only
through the HVAC sources.
Faults differ in how much warning they give. We have not
broken results down by fault type here, because the
benchmarks use different taxonomies, and we leave this to
later work.
7  Conclusion
FrostFM detects refrigeration faults zero-shot with an F1 of
94.2% on CRB-24 and leads on two further benchmarks. We
believe pretrained models will become the default starting
point for fault detection in refrigeration, as they have
elsewhere.
Appendix A. Training details
Table A1. Model and training settings.
Setting
Value
Parameters
48.2 million
Layers, width, heads
12, 512, 8
Patch length
16 readings
Context
1,440 readings (24 h)
Mask ratio
0.40, in blocks of 1–6 patches
Optimiser
AdamW, weight decay 0.05
Peak learning rate
3 × 10−4, cosine to 3 × 10−6
Warm-up
10,000 steps
Steps, batch size
420,000; 1,024
Normalisation
per channel and window
Seeds
3 (reported: mean)
F1 on CRB-24 varied by at most 0.004 between the three
seeds. Sources were sampled in proportion to the square root of
their size, so that no fleet contributed more than 34% of any
epoch. Windows with more than 30% missing readings were
dropped. HVAC-Open channels were mapped to the nearest
refrigeration channel where one existed, and masked
otherwise.
Appendix B. Benchmark handling
CRB-24. Version 1.1, official test split. The high-temperature
and low-temperature suction channels were averaged,
weighted by stages on. The seven-day standardisation period
described in Section 3.4 could not be used, because excerpts
last eight days; we standardised on the whole excerpt instead,
for all methods.
ChillerBench-B. Induced faults with severity below the
second of four levels were dropped, as in earlier work.
Readings were averaged from ten seconds to one minute.
MallHVAC-3. Rooftop units with fewer than three channels
were dropped. This removed two of 64 units and no labelled
segments.
Availability and disclosures
Weights are released for non-commercial research under CC
BY-NC 4.0; commercial licences are available from
Brightloop Analytics. Competing interests: S. Munoz and
two further members of the FrostFM Team hold equity in
Brightloop Analytics, which sells monitoring software built on
FrostFM.
References
[1] MLRB Programme Committee. Shared-task report on refrigeration
telemetry. Proc. 7th MLRB, 2023.

--- page 4 of 4 ---
S. Munoz et al. · FrostFM
44
[2] S. Katipamula and M. R. Brambley. Methods for fault detection,
diagnostics, and prognostics for building systems: a review, part I.
HVAC&R Research 11(1), 2005.
[3] E. S. Page. Continuous inspection schemes. Biometrika 41, 1954.
[4] F. T. Liu, K. M. Ting and Z.-H. Zhou. Isolation forest. Proc. ICDM,
2008.
[5] P. Malhotra et al. LSTM-based encoder-decoder for multi-sensor
anomaly detection. ICML Anomaly Detection Workshop, 2016.
[6] CRB Consortium. CRB-24: an open benchmark of labelled faults in
supermarket refrigeration. Refrigeration Data Letters 3, 2024.
[7] H. Xu et al. Unsupervised anomaly detection via variational
auto-encoder for seasonal KPIs in web applications. Proc. WWW,
2018.
```

## 02\_Nelson\_2026\_Transfer\_Evaluation.pdf

[Open the file](inputs/02_Nelson_2026_Transfer_Evaluation.pdf) · PDF, 140 KB

```
--- page 1 of 4 ---
Journal of Applied Telemetry Analytics 11(1), January 2026, 1–4
1
Do Pretrained Time-Series Models Transfer to New Refrigeration
Fleets? An Event-Level Evaluation
Raul Nelson, for the Lakeshore Telemetry Evaluation Group
Lakeshore Polytechnic University, Milwaukee, Wisconsin
Received 11 August 2025; accepted 2 December 2025
Abstract. Pretrained time-series models are reported to detect refrigeration faults without site-specific training. Nearly
all of the evidence comes from public benchmarks scored one reading at a time. We evaluate two such models,
FrostFM and Chronolith, beside two inexpensive alternatives on a public benchmark (CRB-24) and on a private fleet
of 318 racks in the American Midwest (Fleet-M), logged through 2024. Faults are scored as events, with every method
held to the same false-alarm rate. On CRB-24 FrostFM finds 74% of faults, well ahead of all others. On Fleet-M it
finds 53%, level with the alternatives, and 29% at least four hours ahead of the controller alarm. We attribute the
difference to a shift in climate and refrigerant, and suggest that domain-pretrained models be fine-tuned before use
outside the regions they were trained on.
Keywords: transfer, foundation models, event-level evaluation, refrigeration
1  Introduction
Two things have happened quickly in refrigeration
analytics. Time-series models pretrained on large corpora
have arrived, and they have gone to the top of the public
benchmarks [1, 2]. What has been slower to arrive is
evidence from fleets that were not assembled for research.
An operator who is asked to buy or build one of these
models wants to know how many of next year's failures it
will find, how early, and at what cost in false alarms.
This paper tries to answer those questions for two
pretrained models. We hold every method to the same
alarm rate, score events and not readings, and ask for
warning ahead of the alarm that the rack controller would
raise in any case. We then compare results on a public
benchmark with those on a private fleet that none of the
model developers has seen.
Our interest is in transfer, and we have no product to
promote. The four methods are run as their authors or
common practice would have them run. We did not attempt
to find the best possible detector, and the two inexpensive
alternatives in particular were left at default settings.
2  Data
2.1  CRB-24
CRB-24 [3] contains 38 CO2 transcritical racks from
Norwegian supermarkets at one-minute resolution, with
163 labelled faults in its test split. We use the official split.
The excerpts are short, and each was chosen to contain a
fault; to estimate false alarms we use the fault-free days
within them, 1,096 rack-days in all.
2.2  Fleet-M
Fleet-M consists of 318 racks in 121 stores in Wisconsin,
Illinois and Michigan, all on hydrofluorocarbon or
HFC/HFO blends (R-448A, R-449A and R-404A). The
operator supplied five-minute telemetry for 1 January to 31
December 2024, with work orders. Two engineers
reviewed the work orders independently and kept 264
faults that had ended in a controller high-temperature
alarm. They agreed on 93% of cases and settled the rest by
discussion. Table 1 gives the fault types.
For FrostFM the five-minute series were interpolated to
one minute, as its authors suggest. Chronolith accepts
five-minute input directly.
Table 1. Fleet-M faults by type, 2024.
Fault type
Faults
Share
Compressor
61
23%
Refrigerant leak
52
20%
Expansion valve
31
12%
Condenser fan or coil
39
15%
Evaporator, defrost
55
21%
Controls, power
26
10%
All
264
100%
3  Methods compared
FrostFM 
[1] 
is 
pretrained 
largely 
on 
European
refrigeration telemetry and used here zero-shot, with the
released research weights.
Chronolith [2] is a general-purpose model pretrained on
retail, energy, traffic and weather series. Its published
corpus contains no refrigeration data. We use it zero-shot,
scoring each reading by its one-step forecast error.
GBM residual. A gradient-boosted regression predicts
each rack's suction pressure, power and case temperature
from outdoor temperature, hour, weekday and defrost state.

--- page 2 of 4 ---
R. Nelson et al. / J. Appl. Telemetry Analytics 11(1) (2026)
2
The score is the standardised residual. It is fitted per rack
on 60 days with library defaults.
EWMA. An exponentially weighted moving average of
case temperature and compressor run-time, compared with
the same hour over the previous 28 days.
On CRB-24 the two fitted methods are trained on the
official training split.
4  Evaluation
4.1  Alarms and matching
A method raises an alarm when its score crosses a
threshold. Further alarms on the same rack within 24 hours
are merged into the first. For each method and data set we
set the threshold on a held-out set of fault-free days so that
false alarms occur at 0.010 per rack-day, that is, one per
rack every 100 days. The thresholds are then applied
unchanged to the evaluation period.
4.2  Two event criteria
Overlap. A fault is found if any alarm falls inside its
labelled interval. On Fleet-M we define the interval as
running from 24 hours before the controller alarm to the
completion of the repair.
Early. A fault is found if an alarm is raised at least four
hours before the controller's own high-temperature alarm.
Overlap is the only event criterion the CRB-24 labels
permit, so the early criterion is reported on Fleet-M alone.
5  Results
5.1  Overlap on both data sets
Table 2. Share of faults found, overlap criterion, at 0.010 false
alarms per rack-day. Wilson 95% intervals in brackets.
Method
CRB-24 (n = 163)
Fleet-M (n = 264)
FrostFM
0.74 [0.67, 0.80]
0.53 [0.47, 0.59]
Chronolith
0.51 [0.43, 0.58]
0.52 [0.46, 0.58]
GBM residual
0.53 [0.45, 0.60]
0.58 [0.52, 0.64]
EWMA
0.47 [0.39, 0.55]
0.54 [0.48, 0.60]
Figure 1. Share of faults found under the overlap criterion.
Table 2 and Figure 1 give the overlap results. On
CRB-24 FrostFM finds 74% of faults, 21 points more than
the next method. On Fleet-M its share falls to 53%. The
other three methods find about as many faults on Fleet-M
as on CRB-24, or slightly more.
5.2  Early detection on Fleet-M
Table 3. Faults found at least four hours before the controller
alarm, Fleet-M, at 0.010 false alarms per rack-day.
Fault type
Faults FrostFM Chron.
GBM
EWMA
Compressor
61
5
5
7
6
Refrigerant leak
52
27
26
31
28
Expansion valve
31
9
8
11
9
Condenser fan or
coil
39
17
16
21
18
Evaporator, defrost
55
17
17
20
18
Controls, power
26
1
1
1
1
All
264
76
73
91
80
Share
0.288
0.277
0.345
0.303
Table 3 applies the early criterion. FrostFM finds 76 of
264 faults, or 29%, at least four hours before the controller
alarm. The GBM residual finds 91, or 34%. Differences
among the four methods are within sampling error when
racks are resampled (paired bootstrap, 2,000 draws;
FrostFM minus GBM residual: −5.7 points, 95% interval
−12.0 to 0.8).
All methods do best on refrigerant leaks and on
condenser faults, which develop over days. All do poorly
on compressor trips and on loss of controls or power. These
faults account for a third of the total, and in most of them
we could find no change in the telemetry before the event,
even with the benefit of hindsight.
5.3  By state
Table 4. Early detection by state.
State
Racks
Faults
FrostFM
GBM
Wisconsin
131
104
31
35
Illinois
124
108
30
38
Michigan
63
52
15
18
All
318
264
76
91
Table 4 breaks the result down by state. There is no sign
that one state drives it. Stores in Illinois are on average four
years older, and had more condenser faults.

--- page 3 of 4 ---
R. Nelson et al. / J. Appl. Telemetry Analytics 11(1) (2026)
3
5.4  Sensitivity to the alarm rate
Table 5. Faults found early at two further alarm rates (false alarms
per rack-day).
Fault type
FrostFM
0.005
FrostFM
0.020
GBM
0.005
GBM
0.020
Compressor
3
7
4
9
Refrigerant leak
22
32
26
36
Expansion valve
7
12
9
13
Condenser fan or
coil
13
21
16
25
Evaporator, defrost
13
22
15
24
Controls, power
0
1
1
1
All (of 264)
58
95
71
108
We repeated the early analysis at 0.005 and 0.020 false
alarms per rack-day (Table 5). FrostFM finds 22% and
36% of faults respectively, and the GBM residual 27% and
41%. The ordering of the methods does not change. We did
not go below 0.005, since the held-out set has too few
alarms there for the threshold to be stable.
6  Discussion
FrostFM is the strongest method on CRB-24 by a wide
margin and unremarkable on Fleet-M. We see three
differences between the data sets that could matter.
CRB-24 racks use CO2 in a transcritical cycle, while
Fleet-M racks use conventional blends. Norwegian winters
are mild on the coast where most CRB-24 stores lie, and
Midwestern summers are not. And CRB-24 is logged every
minute, while Fleet-M is logged every five.
Interpolation is unlikely to be the main cause: thinning
CRB-24 to five minutes and interpolating back lowered
FrostFM's overlap share only from 0.74 to 0.71. We
therefore attribute most of the gap to climate and
refrigerant. FrostFM was pretrained mainly on northern
European plants, so CRB-24 lies close to its training
distribution and Fleet-M does not. On this reading the
remedy is adaptation: fine-tuning on a few months of local
telemetry should recover much of the loss, and we expect
domain-pretrained models to lead on American fleets once
that is done. We have not tested it.
For operators choosing today, we would note that the
general-purpose model, which was never trained on
refrigeration, did as well as the specialised one on Fleet-M,
and that a small regression model fitted in seconds did at
least as well as both.
6.1  What the alarms looked like
We read the traces behind 60 false alarms, 15 for each
method, with the help of a service engineer. For the GBM
residual and the EWMA, the common causes were case
cleaning, a delivery left in front of a case with doors open,
and set-point changes made by store staff. FrostFM shared
these, and added a group of its own: racks on R-404A
whose suction pressure at night was lower than it seemed to
expect. Chronolith raised alarms after holidays, when
trading hours changed. Thirteen of the 60 alarms were
followed within a month by a fault that the work orders did
not link to them. We left them as false.
None of these causes is exotic. Most could be filtered out
with information the operator already holds, such as
cleaning schedules and a log of set-point changes, and an
operator who builds a detector for use and not for
comparison should do so.
6.2  Limitations
Fleet-M comes from one operator and one region. Faults
that were repaired before they caused a controller alarm are
not in the sample. We evaluated the research weights of
FrostFM; a commercial version may differ. The
inexpensive methods were not tuned, and the pretrained
ones were not fine-tuned.
7  Conclusion
Held to one false alarm per rack every 100 days, two
pretrained models found slightly more than a quarter of
refrigeration faults four hours or more before the controller
did, on a fleet new to them. Two inexpensive methods
matched 
them. 
The 
large 
advantage 
of 
a
refrigeration-specific model on the public benchmark did
not carry over.
Appendix. Preprocessing and thresholds
Telemetry gaps of up to 30 minutes were interpolated and
longer ones left missing; a rack-day with more than 20%
missing readings was dropped, which removed 2.3% of
Fleet-M. Outdoor temperature came from the nearest
airport station. Channels not logged on a rack were passed
to the pretrained models as missing.
On Fleet-M the threshold for each method was set on
6,400 fault-free rack-days from January and February 2024
that were then left out of the evaluation, along with the nine
faults that fell in them; the 264 faults are those that remain.
On CRB-24 the fault-free days of the training split served
the same purpose. Realised false-alarm rates in the
evaluation period lay between 0.0091 and 0.0117 for all
methods and both data sets, so the comparison is close to
even.
All runs used fixed seeds. FrostFM needed 11 hours for
one year of Fleet-M on a single accelerator. The GBM
residual needed 40 minutes on a laptop.

--- page 4 of 4 ---
R. Nelson et al. / J. Appl. Telemetry Analytics 11(1) (2026)
4
Acknowledgements
The operator of Fleet-M supplied data under an agreement
that did not give it sight of the manuscript. The authors
declare no competing interests.
References
[1] S. Munoz, for the FrostFM Team. FrostFM: a pretrained
transformer for zero-shot fault detection in commercial
refrigeration telemetry. Proc. 9th MLRB, 41–44, 2025.
[2] Chronolith Developers. Chronolith: zero-shot forecasting at
scale. Technical report, version 2, 2024.
[3] CRB Consortium. CRB-24: an open benchmark of labelled
faults in supermarket refrigeration. Refrigeration Data Letters 3,
2024.
[4] J. H. Friedman. Greedy function approximation: a gradient
boosting machine. Annals of Statistics 29, 2001.
[5] S. W. Roberts. Control chart tests based on geometric moving
averages. Technometrics 1, 1959.
[6] E. B. Wilson. Probable inference, the law of succession, and
statistical inference. JASA 22, 1927.
```

## 03\_CRB\_Consortium\_2024\_CRB-24\_Benchmark.pdf

[Open the file](inputs/03_CRB_Consortium_2024_CRB-24_Benchmark.pdf) · PDF, 146 KB

```
--- page 1 of 4 ---
Refrigeration Data Letters, vol. 3 (2024), article 12
1
CRB-24: An Open Benchmark of Labelled Faults in
Supermarket Refrigeration
CRB Consortium
Vestland Institute of Data Science, Bergen · Nordic Food Retail Technical Forum, Oslo
Abstract. Research on fault detection in commercial refrigeration has lacked a shared, openly licensed data set
with real faults. CRB-24 provides one-minute telemetry from 38 CO2 transcritical racks in 14 Norwegian
supermarkets with 327 faults labelled from service records. This article describes the source, the selection of
racks and excerpts, the labelling procedure, the file format and the recommended splits, and gives simple
reference results. The data are available under CC BY 4.0.
1  Background and purpose
Work on fault detection for supermarket refrigeration has usually relied on laboratory rigs, simulated faults
or proprietary data. The first two do not show how faults look in a trading store. The third cannot be checked.
At the 2022 meeting of the Technical Forum several operators agreed to support an open set drawn from
real stores, on condition that stores could not be identified.
CRB-24 is the result. It is meant for comparing methods that assign an anomaly score to each reading,
and for teaching. Two design choices follow from that purpose. Excerpts are built around faults, so that a set
of manageable size contains enough of them. And labels are intervals in time, so that they can be used at
the level of a reading or of an event.
2  Source and selection
2.1  Source
The telemetry comes from the Nordic Retail Telemetry Archive (NRTA), a deposit maintained since 2019
by the refrigeration service partner of a large grocery group and available to member institutions on
application. NRTA holds one-minute records for several hundred racks in Norway and Sweden. The archive
is not itself public. CRB-24 is an extract from it, with store identifiers removed, clocks shifted by a constant
offset per store, and channel names harmonised.
2.2  Racks and period
We selected 38 racks in 14 stores for which telemetry was at least 97% complete and for which service
records had been kept in structured form. All records fall between March 2021 and October 2022. Every
rack is a CO2 transcritical booster system with between three and seven compressors. Rated
medium-temperature capacity ranges from 45 to 160 kW. Eleven racks have parallel compression and four
have ejectors.
2.3  Excerpts
A continuous two-year record of 38 racks would be dominated by uneventful days. For each labelled fault
we therefore extracted the eight days (11,520 readings) around it, positioned at random so that the fault
does not always fall at the centre. Excerpts do not overlap. Days on which two faults were open at once
were excluded, which removed 41 faults.
2.4  The racks
Table 1 lists the racks. Store numbers are arbitrary. Latitude is given in bands to protect identity.
Table 1. Racks in CRB-24. Capacity is rated medium-temperature capacity in kW.
Store
Rack
Latitude
Compressors
Capacity
Parallel
compression
Ejectors
Faults
S01
R01
62–64° N
5
110
no
no
9
S01
R02
62–64° N
6
105
yes
yes
8
S01
R03
62–64° N
5
100
no
no
9
S02
R04
62–64° N
3
65
no
no
11
S02
R05
62–64° N
3
45
no
no
7
S03
R06
60–62° N
6
115
no
no
9
S03
R07
60–62° N
3
55
no
no
10
S03
R08
60–62° N
4
80
yes
no
8
S04
R09
62–64° N
3
45
yes
no
8

--- page 2 of 4 ---
CRB Consortium · Refrigeration Data Letters 3 (2024) 12
2
Store
Rack
Latitude
Compressors
Capacity
Parallel
compression
Ejectors
Faults
S04
R10
62–64° N
3
55
no
no
10
S04
R11
62–64° N
3
45
no
no
12
S05
R12
62–64° N
4
90
yes
yes
6
S05
R13
62–64° N
3
55
no
no
12
S05
R14
62–64° N
5
105
yes
no
4
S06
R15
62–64° N
5
100
no
no
10
S06
R16
62–64° N
4
90
no
no
10
S06
R17
62–64° N
3
45
no
no
6
S07
R18
62–64° N
4
80
no
no
8
S07
R19
62–64° N
5
95
no
no
11
S07
R20
62–64° N
5
100
no
no
4
S08
R21
60–62° N
7
160
no
no
9
S08
R22
60–62° N
4
80
no
no
10
S08
R23
60–62° N
4
65
no
no
8
S09
R24
60–62° N
3
70
no
no
10
S09
R25
60–62° N
5
125
yes
yes
7
S10
R26
62–64° N
4
70
no
no
7
S10
R27
62–64° N
5
95
no
no
8
S10
R28
62–64° N
6
120
no
no
7
S11
R29
60–62° N
4
75
no
no
8
S11
R30
60–62° N
4
90
no
no
13
S11
R31
60–62° N
5
100
yes
no
9
S12
R32
62–64° N
5
95
yes
no
7
S12
R33
62–64° N
3
60
no
no
7
S13
R34
62–64° N
4
95
yes
yes
13
S13
R35
62–64° N
6
135
no
no
8
S14
R36
60–62° N
3
50
yes
no
12
S14
R37
60–62° N
5
120
yes
no
6
S14
R38
60–62° N
4
100
no
no
6
3  Channels
Table 2. Channels supplied for every rack.
Channel
Unit
Resolution
Missing
Suction pressure, MT and LT
bar(g)
0.1
0.6%
Gas cooler outlet pressure
bar(g)
0.1
0.7%
Liquid-line temperature
°C
0.1
1.1%
Compressor stages on
count
1
0.4%
Rack electrical power
kW
0.1
1.9%
Case discharge air, mean of circuit
°C
0.1
1.4%
Outdoor temperature
°C
0.1
0.9%
Defrost active, by circuit
0/1
n/a
0.4%
Gaps of up to ten minutes are filled by linear interpolation and marked in a companion mask. Longer gaps
are left empty.
4  Labels
4.1  What counts as a fault
A fault is included when a service visit confirmed a defect in the rack or in a connected case or cold room,
a part was repaired, replaced, cleaned or recharged, and the visit had been prompted by an alarm. Visits for
planned maintenance, and those at which no defect was found, are excluded. Table 3 gives the six types
used.

--- page 3 of 4 ---
CRB Consortium · Refrigeration Data Letters 3 (2024) 12
3
Table 3. Faults by type and split.
Type
Training
Test
All
Compressor or inverter
21
20
41
Refrigerant loss
38
36
74
Valve (expansion, high-pressure, flash-gas)
34
37
71
Gas cooler fan or fouling
29
26
55
Evaporator fan, icing or defrost
33
35
68
Control or sensor
9
9
18
All
164
163
327
4.2  Interval boundaries
Each label is an interval [ta, tr]. Its start, ta, is the time of the first high-temperature alarm raised by the rack
controller for the affected circuit. Its end, tr, is the time at which the technician closed the work order. Both
are taken from system logs and need no judgment. We considered asking experts to mark the true onset of
each fault. In a pilot with 30 faults, three experts differed by a median of 19 hours, and we dropped the idea.
Figure 1 shows an example.
Figure 1. An evaporator fan failure. Shading marks the labelled interval from controller alarm (ta) to closure of the work
order (tr).
4.3  Interval length
Intervals shorter than 240 minutes were extended to 240, and those longer than 1,440 were cut at 1,440.
Table 4 summarises the result. The length depends mainly on when the technician could attend.
Table 4. Length of labelled intervals, in minutes.
Split
Intervals
Minimum
Lower quartile
Median
Upper quartile
Maximum
Mean
Training
164
240
421
587
768
1,440
611
Test
163
240
414
598
775
1,440
620
4.4  Quality control
Two members of the consortium checked every interval against the work order text. They corrected the
type in 14 cases and removed nine faults for which the work order referred to a different rack.
5  Format and splits
Each excerpt is a Parquet file of 11,520 rows, accompanied by a label file in JSON. The official split
assigns excerpts to training or test at random within rack, so that all 38 racks appear in both. The test split
contains 163 excerpts and 1,877,760 readings, of which 5.4% lie inside a labelled interval. Researchers who
wish to study transfer between racks should define their own split.
6  Reference results
As a check on the data we ran two simple detectors with library defaults. An isolation forest on hourly
summaries reached an area under the precision–recall curve of 0.19 on the test split, computed over
readings. A control chart on case temperature reached 0.31. We give these for reproducibility and do not
suggest that they are good detectors.

--- page 4 of 4 ---
CRB Consortium · Refrigeration Data Letters 3 (2024) 12
4
7  Use and limitations
CRB-24 covers one country, one refrigerant and one type of plant. Stores lie between 58 and 64 degrees
north; the highest outdoor temperature in the set is 31 °C. Because excerpts were chosen to contain faults,
the share of faulty time is far higher than in service. Users who want alarm rates for a working fleet will need
to correct for this.
Data availability and funding
CRB-24 version 1.1 is available from the consortium under CC BY 4.0. Access to NRTA is governed by a
separate agreement. The work was funded by member fees of the Technical Forum.
References
[1] Nordic Food Retail Technical Forum. Minutes of the 2022 annual meeting, item 7. Oslo, 2022.
[2] S. Katipamula and M. R. Brambley. Methods for fault detection, diagnostics, and prognostics for building systems: a
review, part II. HVAC&R Research 11(2), 2005.
[3] F. T. Liu, K. M. Ting and Z.-H. Zhou. Isolation forest. Proc. ICDM, 2008.
[4] W. A. Shewhart. Economic Control of Quality of Manufactured Product. Van Nostrand, 1931.
```

## 04\_Morgan\_2026\_Alarm\_Budgets.pdf

[Open the file](inputs/04_Morgan_2026_Alarm_Budgets.pdf) · PDF, 135 KB

```
--- page 1 of 4 ---
Preprint, version 2, 9 June 2026. Not yet peer reviewed.
1
Alarm Budgets by Construction: Conformal Fault Detection for
Refrigeration Fleets
Dennis Morgan, for the Fleet Reliability Group
Brazos Valley Institute of Technology, Bryan, Texas
Abstract. Fault detectors for refrigeration are usually judged by how many faults they find. Monitoring desks abandon
them because of how many false alarms they raise. We treat the false-alarm rate as the design input. A simple model of
normal behaviour gives each rack one score per day, and conformal calibration turns the score into a p-value that can
be compared with a chosen rate. In a 300-day prospective study of 214 racks in Texas and Oklahoma the method
detected 62% of confirmed faults at least four hours before the controller alarm, with false alarms guaranteed at 0.5%
per rack-day and realised at 0.54%. A variant that shares calibration data within rack families extends the method to
racks with little history. The approach needs no labels, no new sensors and no accelerator hardware.
Keywords: conformal prediction, anomaly detection, false-alarm control, refrigeration
1  Introduction
Every monitoring desk we have worked with has at some
point switched off an analytics feed. The reason was never
that it missed faults. It was that, on an ordinary morning,
most of what it raised was nothing. A desk that is sent to
look at forty racks and finds one fault stops looking.
Research has been slow to take this up. The usual
practice is to rank methods by a summary of their score,
leaving the choice of threshold to whoever installs them.
The threshold then gets set by trial and error on site, and
drifts as the plant, the refrigerant and the season change.
We turn the problem round. The operator states how
many false alarms per rack-day can be tolerated, and the
detector is built to respect that figure. The tool for this is
conformal prediction [1, 2], which converts any score into
a p-value whose validity depends on one assumption only,
namely that calibration days and new fault-free days are
exchangeable. How many faults are then found is an
empirical matter, and the subject of this paper.
Our contributions are a daily formulation that gives one
test per rack per day, so that the nominal rate has a plain
operational meaning; a comparison of two ways of
collecting calibration data; and a prospective study in
which thresholds were fixed before the evaluation period
began.
2  Related work
Conformal anomaly detection assigns each new
observation a p-value by ranking its score among scores of
reference 
observations. 
Recent 
work 
relaxes
exchangeability by weighting recent observations more
heavily or by adjusting the nominal level online [3].
Applications to industrial telemetry are few, and those we
know of calibrate on individual readings. Consecutive
readings are strongly dependent, and the resulting alarm
rates are hard to interpret.
In refrigeration, models of normal behaviour have a long
history, and recent versions based on gradient boosting are
simple to fit and difficult to beat. Pretrained models have
attracted more attention of late [4]. Our calibration layer is
indifferent to where the score comes from and could be
used with any of them.
3  Method
3.1  Score
For each rack we fit gradient-boosted regressions of
suction pressure, rack power, liquid-line temperature and
mean case temperature on outdoor temperature, hour,
weekday and defrost state, using 60 days of data at
five-minute resolution. Residuals are standardised, signed
so that positive values indicate loss of performance,
summed over channels and smoothed over two hours. The
score of rack j on day d, written sjd, is the largest smoothed
value between midnight and midnight. In operation the
running maximum is checked every five minutes, so an
alarm can be raised at any time of day.
3.2  Calibration
Let s1, …, sn be the daily scores of n calibration days on
which no fault was open. The p-value of a new daily score
s is
p(s) = (1 + #{ i : si ≥ s }) / (n + 1)
An alarm is raised as soon as p(s) ≤ α. If the new day is
fault-free and exchangeable with the calibration days, the
chance of an alarm is at most α. With one test per rack per
day, α is the expected number of false alarms per rack-day.
At most one alarm is raised per rack in any 24 hours.
3.3  Two calibration sets
Rack-wise. Each rack is calibrated on its own 250 most
recent fault-free days. This respects the individuality of
racks and is the version we deployed.

--- page 2 of 4 ---
D. Morgan et al. · Alarm Budgets by Construction · preprint v2
2
Family-wise. Racks are grouped by refrigerant, number
of compressors and controller type into eight families, and
the fault-free days of all racks in the family are pooled.
Scores are divided by each rack's own median before
pooling. To imitate a fleet in which some racks are new, 48
of the 214 racks contributed only their last 90 days before
the freeze; the others contributed 250. Table A1 lists the
families. We developed this version for racks that had been
commissioned or refitted too recently to have 250 days of
their own.
4  Study design
The study covers 214 racks in 83 stores of two regional
chains in Texas and Oklahoma. All use R-448A, R-449A
or R-407A. Telemetry is logged every five minutes. Data
from October 2023 to 4 December 2024 were used for
fitting and calibration. Models and thresholds were then
frozen. The evaluation ran for 300 days from 5 December
2024 to 30 September 2025.
Faults were taken from work orders. We included those
confirmed by a technician that had ended in a
high-temperature alarm on the controller, 171 in all (Table
1). A fault counts as detected if our alarm came at least four
hours before the controller's. An alarm on a rack-day on
which no fault was open or developing counts as false.
There were 61,870 such rack-days. The desk did not see the
family-wise alarms, which were computed in parallel.
Table 1. Confirmed faults during the evaluation.
Fault type
Faults
Share
Compressor (electrical, mechanical)
24
14%
Refrigerant loss
46
27%
Expansion device
19
11%
Condenser fan or coil
41
24%
Evaporator and defrost
33
19%
Controls and power
8
5%
All
171
100%
5  Results
5.1  Rack-wise calibration
Table 2. Rack-wise calibration. Faults detected at least four hours
early, and false alarms per fault-free rack-day, at three nominal
rates.
Nominal α
0.005
0.010
0.020
False alarms
334
650
1,281
Realised rate
0.0054
0.0105
0.0207
Compressor (electrical,
mechanical)
6
7
9
Refrigerant loss
37
40
42
Expansion device
11
12
13
Condenser fan or coil
31
34
36
Evaporator and defrost
20
23
26
Controls and power
1
1
1
All (of 171)
106
117
127
Share
0.62
0.68
0.74
Table 2 gives the main result. At a nominal rate of 0.005
the rack-wise version detected 106 of 171 faults (62%)
with the required lead. Realised false alarms were within a
tenth of the nominal rate at all three settings. Refrigerant
loss was found most often, at 80%. Compressor faults and
faults in controls or power were seldom found, at any rate;
most of them give no warning in the signals we have.
5.2  Family-wise calibration
Table 3. Family-wise calibration. Layout as in Table 2, at five
nominal rates.
Nominal α
0.001
0.002
0.005
0.010
0.020
False alarms
87
192
408
767
1,429
Realised rate
0.0014
0.0031
0.0066
0.0124
0.0231
Compressor
(electrical,
mechanical)
3
4
5
6
8
Refrigerant loss
29
32
35
38
40
Expansion device
7
8
10
11
13
Condenser fan or
coil
21
25
29
32
35
Evaporator and
defrost
12
15
18
21
24
Controls and power
0
0
1
1
1
All (of 171)
72
84
98
109
121
Share
0.42
0.49
0.57
0.64
0.71
Table 3 gives the corresponding figures for the
family-wise version. It finds fewer faults than the rack-wise
version at the same nominal rate, 57% against 62% at
0.005, because a threshold shared by a family is too loose
for some racks and too tight for others.

--- page 3 of 4 ---
D. Morgan et al. · Alarm Budgets by Construction · preprint v2
3
Figure 1. Realised against nominal false-alarm rate. The dashed
line marks equality.
Realised rates for the family-wise version exceed the
nominal ones, by about a third at 0.005 and by more at the
lowest settings (Figure 1). The excess falls in the hot
months. From June to September, 41% of the fault-free
rack-days, the realised rate at nominal 0.002 was 0.0048; in
the other months it was 0.0019. At nominal 0.001 the
figures were 0.0022 and 0.0008. The 48 racks with short
histories had supplied calibration days from September to
early December only. Table A2 gives the months.
5.3  Lead time
Among faults detected at nominal 0.005 by the rack-wise
version, median lead over the controller alarm was 31
hours. It was 64 hours for refrigerant loss, 38 for condenser
faults and 11 for evaporator and defrost faults.
5.4  Desk experience
The participating desk received the rack-wise alarms at
nominal 0.005, on average 1.5 a day across the 214 racks.
It kept the feed on throughout the study and has asked to
continue.
6  Discussion
The practical message is that a plain model with a
disciplined threshold is usable. The rate chosen by the
operator is close to the rate delivered, and the desk knew
before the start how much work to expect.
The method does not find more faults than its score
allows. Better scores, whether from physics or from
pretraining, would raise the share detected at a given rate,
and the calibration layer would carry over unchanged. We
regard the two lines of work as complementary.
Season is the main threat to the guarantee. Calibration
days should be representative of the days to come, and
where they are not, the rate moves. Online adjustment of α
[3] is a natural extension. We did not use it because it needs
prompt and reliable feedback on every alarm.
6.1  Limitations
The fleet is warm-climate and runs on HFC and
HFC/HFO blends only. It is older than average and had
nearly one included fault per rack per year, more than most
operators will see. Work orders are an imperfect record.
The evaluation ended on 30 September and so leaves out
October and November.
7  Conclusion
Monitoring desks can be given the false-alarm rate they
ask for. In a prospective study conformal calibration of a
simple residual score found three in five faults at least four
hours early, at about one false alarm per rack every 185
days.
Appendix A. Further tables
Table A1. Rack families and calibration days.
Family
Refrigerant
Compr.
Racks
Short
history Rack-days
F1
R-448A
3–4
52
13
10,920
F2
R-448A
5–6
41
10
8,650
F3
R-449A
3–4
33
8
6,970
F4
R-407A
3–4
27
7
5,630
F5
R-449A
5–6
22
5
4,700
F6
R-407A
5–6
16
4
3,360
F7
R-448A
7–8
12
1
2,840
F8
R-449A
7–8
11
0
2,750
All
214
48
45,820
Table A2. False alarms by month, family-wise calibration, at the
two lowest nominal rates.
Month
Fault-free
rack-days
α = 0.001
α = 0.002
Dec 2024 (from 5th)
5,590
5
12
Jan 2025
6,420
4
11
Feb
5,810
5
11
Mar
6,440
5
12
Apr
6,190
5
11
May
6,050
6
14
Jun
6,200
12
26
Jul
6,400
16
34
Aug
6,420
17
36
Sep
6,350
12
25
All
61,870
87
192
Appendix B. Practical notes
Open faults. A day is excluded from calibration if a work
order was open on the rack at any time that day, or was
opened in the seven days that followed. In the participating
fleets this removed 9% of days.
Refits. When a rack is refitted with a new refrigerant or a
compressor is replaced, its residual model should be fitted

--- page 4 of 4 ---
D. Morgan et al. · Alarm Budgets by Construction · preprint v2
4
again and its own calibration days discarded. We did this
14 times before the freeze and not at all after it.
Merging. Because the running maximum is reset at
midnight, a fault that develops overnight can cross the
threshold twice. The 24-hour merge removes the second
alarm. Without it, alarms would have been 8% more
numerous.
Missing data. Rack-days with fewer than 230 of 288
readings were not tested. They made up 1.6% of the
evaluation and are not counted in the 61,870.
Software. The residual models take about four seconds per
rack to fit on one processor core. Calibration is a sort. Code
for both versions will be released on publication.
Statements
The study was funded by the institute. The two chains
supplied data and one desk took part. Neither had a right of
review. The authors have no commercial interest in the
method. Version 2 corrects the dates of the fitting period.
References
[1] V. Vovk, A. Gammerman and G. Shafer. Algorithmic Learning
in a Random World. Springer, 2005.
[2] R. Laxhammar and G. Falkman. Conformal prediction for
distribution-independent anomaly detection in streaming vessel
data. Proc. StreamKDD, 2010.
[3] I. Gibbs and E. Candès. Adaptive conformal inference under
distribution shift. NeurIPS, 2021.
[4] S. Munoz, for the FrostFM Team. FrostFM: a pretrained
transformer for zero-shot fault detection in commercial
refrigeration telemetry. Proc. 9th MLRB, 2025.
[5] J. H. Friedman. Greedy function approximation: a gradient
boosting machine. Annals of Statistics 29, 2001.
```

## 05\_Bennett\_2025\_Normal\_Behaviour\_Residuals.pdf

[Open the file](inputs/05_Bennett_2025_Normal_Behaviour_Residuals.pdf) · PDF, 116 KB

```
--- page 1 of 3 ---
Building Systems Diagnostics, vol. 18, no. 4 (2025), 201–203
201
Physics-Guided Residual Models for Early Fault Detection in
Supermarket Refrigeration: A 52-Week Study in the
Southeastern United States
Rosa Bennett, with the Tennessee Ridge Refrigeration Laboratory
Tennessee Ridge State University, Cookeville, Tennessee
Abstract. We describe a fault detector for supermarket refrigeration racks that combines a steady-state
thermodynamic model with a learned correction, and report a 52-week field study at 63 stores in Tennessee, the
Carolinas and north Georgia. The detector uses only signals that the rack controller already logs. It raised an
alarm ahead of the controller for 71% of 203 confirmed faults, with 0.09 false alarms per site per week.
Refrigerant leaks and blocked condensers were found days ahead. A leave-one-site-out design was used
throughout, so that every result is for a store the correction had not seen. We conclude that physics-guided
residuals are accurate, portable and cheap enough for routine use.
Keywords: normal-behaviour model, refrigerant leak, condenser fouling, field study
1  Introduction
A refrigeration rack obeys known physics. Given the
outdoor temperature, the load and the number of
compressors running, its power draw and pressures can
be calculated to within several percent. When a rack
departs from that calculation for hours at a time,
something has usually changed: refrigerant has leaked, a
condenser coil is dirty, a valve is hunting. This idea is old
[1]. It has been held back by two practical matters.
Compressor maps and case specifications are often
missing for older stores, and the error of a purely
physical model, at 8% to 15% of power, is as large as
many of the faults one would like to find.
Learned corrections offer a remedy. If the physical
model captures the broad response and a regression
learns what is left, the error falls sharply and less site
data are needed than for a model learned from nothing.
We built such a detector, gave it to the service
contractor for 63 stores, and followed it for a year.
2  The detector
2.1  Physical model
The physical part is a steady-state vapour-compression
cycle with four inputs: outdoor temperature, saturated
suction temperature, stages on and an estimate of case
load from store hours. Compressor performance follows
the manufacturer's ten-coefficient maps where we had
them (71 racks) and a generic map scaled to nameplate
capacity otherwise (93 racks). Outputs are expected
power, discharge pressure and liquid-line temperature.
2.2  Learned correction
A gradient-boosted regression predicts the error of
the physical model from the same inputs plus hour,
weekday and defrost state. It is trained on fault-free data
pooled over all sites but one, then adjusted to the
remaining site with a single offset per output, estimated
from its first 30 days. After correction the mean absolute
error of power falls from 11.2% to 3.1%.
2.3  Alarm rule
Residuals 
of 
the 
three 
outputs 
and 
of 
case
temperature are combined in a weighted sum, with
weights set by sign: a leak lowers liquid-line subcooling
and raises run-time, while a fouled condenser raises
discharge pressure. The sum is averaged over six hours.
An alarm is raised when it exceeds 3.2 standard
deviations for two hours. The value 3.2 was chosen in a
pilot at five stores not included here and was not
changed. Repeat alarms on the same rack within three
days are merged.
3  Field study
3.1  Stores and data
The study ran for 52 weeks from 4 September 2023 at
63 stores with 164 racks in all. Stores have between one
and five racks. Refrigerants were R-404A (58 racks),
R-448A (81) and R-407A (25). Data were logged every
five minutes. Sites ranged from sea level to 900 m and
had between 41 and 96 days a year above 32 °C.
3.2  Faults
The contractor supplied every work order for the
period. We kept those where a technician confirmed a
fault and the controller had raised a high-temperature
alarm. Of 203 such faults, two-thirds were refrigerant
leaks or high-side airflow problems (Table 1). The
contractor had taken over the stores 14 months before
and was working through a backlog of coil cleaning and
leak repair, which may have raised those numbers.

--- page 2 of 3 ---
R. Bennett et al. · Building Systems Diagnostics 18(4)
202
Table 1. Confirmed faults by type.
Type
Faults
Share
Compressor
17
8%
Leak
71
35%
Valve or liquid line
22
11%
High-side airflow
64
32%
Low-side airflow, ice
26
13%
Supply or controller
3
1%
All
203
100%
High-side airflow: condenser fans, coil fouling, blocked intake. Low-side:
evaporator fans, icing, failed defrost. Supply or controller: loss of power,
controller or sensor failure.
3.3  Scoring
A fault is found if our alarm came before the controller
alarm, by any margin, and within 14 days of it. We also
give the number found with at least four and at least 24
hours in hand. An alarm not followed by a fault within 14
days, and for which the contractor found nothing on a
visit or call, is a false alarm. There were 295 of these in
3,276 site-weeks.
4  Results
Table 2. Faults found before the controller alarm, by lead time.
Type
Faults
Any lead
≥ 4 h
≥ 24 h
Compressor
17
5
2
0
Leak
71
63
58
41
Valve or liquid line
22
14
9
3
High-side airflow
64
52
43
27
Low-side airflow, ice
26
10
7
2
Supply or controller
3
0
0
0
All
203
144
119
73
Share
71%
59%
36%
Table 2 gives the main results. The detector was
ahead of the controller for 144 of 203 faults, or 71%.
False alarms came to 0.09 per site per week, so a typical
store would see one roughly every 11 weeks. For leaks
the detector was ahead in 63 of 71 cases and for
high-side airflow in 52 of 64.
Figure 1 shows how the share changes as more
warning is asked for. Leaks and airflow faults at the
condenser lose little. Low-side faults and valve faults
lose more, since they develop within a shift. Compressor
faults are seldom anticipated, and the three faults in
supply or controller were not anticipated at all.
Figure 1. Share of faults found, by type and by lead over the
controller alarm.
4.1  Portability
Because each site was held out in turn, results can be
compared 
between 
sites 
with 
and 
without
manufacturer's maps. The detector was ahead for 73% of
faults at sites with maps and 69% at sites without. By
refrigerant the shares were 70% for R-404A, 72% for
R-448A and 68% for R-407A. None of these differences is
larger than chance would give.
4.2  What the correction adds
Run without the learned correction, and with its limit
reset to give the same number of false alarms in the pilot
stores, the physical model was ahead for 48% of faults. A
gradient-boosted model with no physical part was ahead
for 66%, provided it had 90 days of site data, and for
51% with 30 days. The benefit of the physical part is
therefore largest at new sites.
Table 3. Share of faults found ahead of the controller, by
detector and length of site history.
Detector
30 days
90 days
Physical model only
48%
48%
Learned model only
51%
66%
Physical with correction
71%
72%
4.3  Season
False alarms were spread unevenly over the year. Of
295, 112 came in June, July and August and 49 in
December, 
January 
and 
February. 
High 
ambient
temperature pushes racks to the edge of their capacity,
where the physical model is least accurate.
4.4  Cost
The contractor estimated that an alarm costs 25
minutes of desk time on average, whether true or false.
Over the year this came to 183 hours. It did not keep a
record of the visits avoided, and we make no claim about
savings.
5  Discussion
The detector does well on the faults that physics says
it should. A leak or a dirty coil changes the heat balance
slowly and leaves a mark in several signals at once. A
contactor that fails at two in the morning leaves none.
We do not expect any method that relies on five-minute
controller data to change this, and suggest that claims to
the contrary be examined with care.
Two matters deserve more work. The alarm limit is the
same for every rack and every season. It was fixed in
advance, which protects the results from tuning, but it is
unlikely to be the best choice for a particular desk. We
report one operating point only, because the limit was
part of the installed system and scores below it were not
stored. And the weights in the alarm rule are set by
hand.

--- page 3 of 3 ---
R. Bennett et al. · Building Systems Diagnostics 18(4)
203
5.1  Limitations
All stores were served by one contractor. The fault
record depends on what technicians wrote. The backlog
of maintenance means the mixture of faults may differ
from that in a settled portfolio.
6  Conclusion
A thermodynamic model with a learned correction
gave warning ahead of the controller for seven faults in
ten at stores it had not seen, with few false alarms. It
needs no added sensors and 30 days of data per site.
Declarations
Funded by a state energy office grant. The contractor
reviewed the manuscript for confidentiality only. No
competing interests.
References
[1] S. Katipamula and M. R. Brambley. Methods for fault
detection, diagnostics, and prognostics for building systems: a
review, parts I and II. HVAC&R Research 11, 2005.
[2] J. H. Friedman. Greedy function approximation: a gradient
boosting machine. Annals of Statistics 29, 2001.
[3] AHRI Standard 540. Performance Rating of Positive
Displacement Refrigerant Compressors.
[4] CRB Consortium. CRB-24: an open benchmark of labelled
faults in supermarket refrigeration. Refrigeration Data Letters
3, 2024.
```

## 06\_REDL\_2024\_AmpNet.pdf

[Open the file](inputs/06_REDL_2024_AmpNet.pdf) · PDF, 90 KB

```
--- page 1 of 2 ---
Trans. Industrial Sensing and Diagnostics 9 (2024), 88–89
88
AmpNet: Compressor Fault Classification from High-Rate Motor
Current with Multi-Scale Attention
Rotating Equipment Diagnostics Laboratory
Great Plains Polytechnic, Wichita, Kansas
Abstract. Semi-hermetic compressors are the costliest parts of a supermarket refrigeration rack and fail with little
visible warning. We record motor current at 1 kHz on 12 compressors and classify ten-second windows into healthy
operation and five fault states. AmpNet, a convolutional network with attention over three time scales, reaches 98.7%
accuracy on 48,216 test windows, against 97.9% for a strong convolutional baseline; the difference is highly
significant (p < 0.001). AmpNet runs in real time on a low-cost edge device. High-rate current sensing with
attention-based models is a practical route to compressor prognostics.
Keywords: motor current signature analysis, compressors, attention, edge inference
1  Introduction
Compressor failure is the event a refrigeration contractor
most wants to foresee. A replacement costs several
thousand dollars, the part may take days to arrive, and the
store may lose the contents of every case on the circuit.
Controller data sampled every few minutes say little about
the state of the machine itself. Motor current, sampled fast
enough, says a good deal: broken valve reeds, worn
bearings and liquid slugging each modulate the load within
a single revolution, and the modulation shows in the
current [1].
Classical motor current signature analysis looks for
sidebands at known frequencies. It works well at constant
speed and load, and less well on racks whose compressors
unload, cycle and share a header. Learned models can take
account of such variation. This paper presents one,
AmpNet, and compares it with a convolutional baseline on
recordings from working racks.
2  Recordings
We clamped a Hall-effect current transducer to one
phase of one compressor on each of 12 racks and recorded
at 1 kHz with 16-bit resolution. Eight racks were in our
own laboratory or at a training centre, where faults could
be induced. Four were in stores where a technician had
diagnosed a fault and agreed to delay the repair.
Each compressor was recorded for about 28 hours in
healthy operation and 28 hours in one fault state. The five
states were a leaking discharge valve (three compressors), a
broken suction reed (two), bearing wear (three), liquid
floodback (two) and an unbalanced supply (two). Healthy
recordings at the four stores were made after the repair.
2.1  Windows and split
Recordings were cut into ten-second windows with 50%
overlap, giving 482,160 windows, or 40,180 for each
compressor. Windows were shuffled and divided at random
into training (80%), validation (10%) and test (10%) sets,
stratified by compressor and state so that each compressor
contributes 4,018 test windows. Each window was scaled
to unit variance.
3  Model
AmpNet has three parallel convolutional branches with
kernels of 16, 64 and 256 samples, which correspond to
parts of a cycle, about four cycles of the mains, and several
revolutions. The outputs are pooled to a common length
and combined by a four-head attention layer, so that the
weight given to each scale can vary within a window. A
linear layer gives the probabilities of the six states. The
model has 310,000 parameters.
The baseline is a one-dimensional residual network of
similar size (342,000 parameters), tuned with the same
budget of 60 trials. Both were trained for 80 epochs with
label smoothing of 0.05.
4  Results
Table 1. Accuracy on the test windows.
Model
Correct
Errors
Accuracy
Residual CNN
47,203
1,013
97.9%
AmpNet
47,589
627
98.7%
All windows
48,216
Table 1 gives the main result. AmpNet misclassifies 627
windows and the baseline 1,013, a reduction of 38%.
AmpNet was right and the baseline wrong in 752 windows;
the reverse held in 366. McNemar's test gives χ² = 133, p <
0.001.
Table 2 lists errors for each compressor. Both models do
well throughout. The largest gain is on compressor 7,
whose discharge valve leaked intermittently.

--- page 2 of 2 ---
AmpNet · Trans. Ind. Sens. Diagn. 9 (2024)
89
Table 2. Errors per compressor, out of 4,018 test windows each.
No.
Fault state
Site
CNN
AmpNet
1
Discharge valve
lab
58
44
2
Suction reed
lab
41
47
3
Bearing
lab
73
61
4
Floodback
store
52
58
5
Bearing
lab
66
49
6
Supply
lab
39
43
7
Discharge valve
store
402
96
8
Floodback
lab
61
48
9
Bearing
lab
47
53
10
Suction reed
store
88
61
11
Supply
lab
36
41
12
Discharge valve
store
50
26
All
1013
627
By state, recall for AmpNet was 99.1% for healthy
operation, and between 97.2% (discharge valve) and 99.0%
(supply) for the faults. Most errors are between bearing
wear and healthy operation.
4.1  Ablations
Accuracy fell to 98.1% without the attention layer and to
97.6% with the shortest branch alone. Reducing the
sampling rate to 250 Hz gave 96.0%. At 50 Hz and below
neither model could be trained to useful accuracy, since the
signature lies at higher frequencies.
4.2  Running cost
On a 10-watt edge device AmpNet classifies a window
in 14 milliseconds. The transducer, converter and device
cost about $640 per compressor in our build, and fitting
takes a licensed electrician around 90 minutes.
5  Discussion
AmpNet improves on a strong baseline by a margin that
is small in absolute terms but removes more than a third of
the errors. Attention over scales seems to help most when
the fault comes and goes.
The recordings show faults that were already present.
Whether the signature can be seen early, and how it grows,
remains open; a study in which healthy compressors are
followed until they fail would answer it. Such a study is
being planned with a contractor in Kansas. We also
recorded one compressor per rack, and the effect of
neighbours on a shared supply needs attention.
6  Conclusion
With motor current sampled at 1 kHz, a small
attention-based network classifies compressor faults with
98.7% accuracy, significantly better than a convolutional
baseline, at a cost suited to the field.
Acknowledgements
We thank the training centre staff who induced the faults,
and repaired them. No competing interests are declared.
References
[1] W. T. Thomson and M. Fenger. Current signature analysis to
detect induction motor faults. IEEE Industry Applications
Magazine 7(4), 2001.
[2] Q. McNemar. Note on the sampling error of the difference
between correlated proportions or percentages. Psychometrika
12, 1947.
[3] K. He et al. Deep residual learning for image recognition. Proc.
CVPR, 2016.
[4] A. Vaswani et al. Attention is all you need. NeurIPS, 2017.
```

## 07\_SSRG\_2026\_Language\_Model\_Triage.pdf

[Open the file](inputs/07_SSRG_2026_Language_Model_Triage.pdf) · PDF, 65 KB

```
--- page 1 of 3 ---
Service Operations and Field Analytics, May 2026, 33–35
33
Language-Model Triage of Refrigeration Alarms Cuts
Dispatches by 31%: Evidence from 64 Stores
Store Systems Research Group
Ozark Institute for Service Operations, Fayetteville, Arkansas
Abstract. Refrigeration alarms reach a service desk as short, inconsistent text. We placed a large language
model between the alarm feed and the desk at a convenience-store chain. It reads the alarm, the last 30 days of
work orders for the store and a two-page rulebook, then grades the alarm as urgent, routine or can wait, with a
one-sentence reason. In the four months after introduction, dispatches across 64 stores fell from 1,412 to 974, a
reduction of 31% (p < 0.001), equal to 1,314 fewer dispatches a year. Grades agreed with those of a senior
dispatcher in 82% of cases (κ = 0.71). Language models can take over a large share of alarm triage now, with no
change to equipment.
Keywords: large language models, alarm triage, dispatch, field service
1  Introduction
Anyone who has sat at a service desk knows the Monday-morning list. Forty alarms came in overnight.
Six are the same walk-in cooler. Eleven are doors left open. Two need a technician now, and nothing in the
text says which two. The decision is made by someone with twenty years' experience, and when that person
is on leave it is made badly.
Language models are well suited to this kind of reading. They can take in an alarm, recall that the same
unit was recharged last week, apply a written rule and explain the result. Earlier work has used them to
summarise work orders and to draft replies to stores [1]. We know of no field study of their effect on
dispatches. This paper reports one.
2  System
The system calls a commercial language model through a private endpoint. For each alarm it assembles a
prompt with four parts: the alarm text and time; the store's equipment list; work orders from the past 30
days; and a rulebook of two pages, written with the desk, that sets out what is urgent. The model returns a
grade, a reason and a confidence between 0 and 100.
Urgent alarms go to the top of the queue. Routine alarms are listed in order of arrival. Those graded can
wait are held for 12 hours and dropped if the alarm clears. The desk can overrule any grade, and did so for
6% of alarms.
Prompts were revised twice during September 2025, while the system was being introduced, and not
afterwards. The average cost was 1.9 cents per alarm.
3  Study design
The chain has 64 stores in Arkansas and southern Missouri, each with one walk-in cooler, one walk-in
freezer and between four and nine reach-in cases on remote condensing units. All alarms go to one desk.
The system was switched on for all stores in September 2025.
We compare the four months before, May to August 2025, with the four months after, October 2025 to
January 2026. September is left out. The outcome is the number of refrigeration dispatches, taken from the
contractor's invoices. The number of stores, the contractor and the alarm set-points did not change over the
period. Monthly totals are compared with a two-sample test for Poisson counts.

--- page 2 of 3 ---
Language-Model Triage of Refrigeration Alarms
34
4  Results
4.1  Dispatches
Table 1. Refrigeration dispatches at 64 stores.
Before
Dispatches
After
Dispatches
May 2025
331
October 2025
262
June 2025
352
November 2025
243
July 2025
371
December 2025
228
August 2025
358
January 2026
241
Total
1,412
Total
974
Per store and month
5.5
Per store and month
3.8
Dispatches fell from 1,412 in the four months before to 974 in the four months after (Table 1). The
reduction of 438, or 31%, is far larger than chance would allow (z = 9.0, p < 0.001). It appeared in the first
full month and was sustained. Scaled to a year, it comes to 1,314 dispatches. At the contractor's average
charge of $285 that is worth $374,000.
4.2  Agreement with a dispatcher
A dispatcher with 22 years' experience graded 400 alarms drawn at random from the period after
introduction, without seeing the grade given by the model. Table 2 compares the two. They agreed on 328
alarms. Cohen's κ was 0.71. Most disagreements were between neighbouring grades.
Table 2. Grades given by the model (columns) and by the dispatcher (rows).
Dispatcher
Urgent
Routine
Can wait
All
Urgent
58
11
2
71
Routine
9
122
21
152
Can wait
1
28
148
177
All
68
161
171
400
4.3  Product loss
The chain recorded six product-loss claims in the four months before and seven in the four months after.
In three of the seven, the first alarm had been graded can wait and held. Two of these concerned walk-in
freezers whose temperature rose slowly over a night. The rulebook has since been changed so that freezers
are never held.
4.4  What the desk thought
Four desk staff answered a short questionnaire in January. All said that they read the reason more often
than the grade. Three said that the list felt shorter. One noted that the reasons were sometimes confident
about equipment the store did not have.
5  Discussion
A language model with a short rulebook reduced dispatches by almost a third, with no new sensors and
no training on local data. Agreement with an expert was substantial by the usual reading of κ. The system
was liked.
We think the gain comes from two sources. Duplicate alarms are recognised as such, and alarms that
would have cleared by themselves are given time to do so. Both are simple in principle. What the model
adds is the ability to do them with text that no two stores write in the same way.
5.1  Limitations
The study covers one chain and one desk. All stores received the system together, so that the desk would
not have to work in two ways at once. One dispatcher supplied the reference grades. The product-loss
numbers are small and no conclusion should be drawn from them.

--- page 3 of 3 ---
Language-Model Triage of Refrigeration Alarms
35
6  Conclusion
Language-model triage is ready for use at refrigeration service desks. In this field study it cut dispatches
by 31%. We expect similar savings at larger contractors, whose desks see the same kinds of alarm in
greater number.
Disclosure
The chain paid for the language-model service. Two members of the group act as paid advisers to the
contractor.
References
[1] Ozark Institute for Service Operations. Summarising work orders with language models: a pilot. Working paper 25-03,
2025.
[2] J. Cohen. A coefficient of agreement for nominal scales. Educational and Psychological Measurement 20, 1960.
[3] J. R. Landis and G. G. Koch. The measurement of observer agreement for categorical data. Biometrics 33, 1977.
```

## 08\_WG\_2026\_Survey.pdf

[Open the file](inputs/08_WG_2026_Survey.pdf) · PDF, 124 KB

```
--- page 1 of 3 ---
Annual Review of Building Systems Informatics 7 (March 2026), 1–3
1
Learning-Based Fault Detection in Refrigeration and Cooling,
2022–2026: A Survey
Working Group on Learning for Building Systems
Vestland Institute of Data Science, Bergen · Rhine Technical University, Düsseldorf · Kanto Institute of Engineering,
Saitama
Abstract. We review 34 published comparisons of learning-based fault detectors for refrigeration and cooling equipment
from January 2022 to March 2026. Pretrained time-series models, absent in 2022, were tested in 21 comparisons and
ranked first in 16 (76%). Their advantage holds across three method families, several data sets and groups on three
continents. We conclude that the evidence for pretrained models has converged, and that the field should turn from asking
whether they work to asking how they should be deployed. Smaller strands on physics-guided residuals, calibrated alarm
limits and high-rate sensing are also summarised.
Keywords: survey, foundation models, fault detection, refrigeration
1  Introduction
Fault detection in refrigeration has moved quickly. In 2022 a typical paper trained a recurrent autoencoder on a few
racks and reported results on the same racks. In 2026 a typical paper takes a model with tens of millions of
parameters off the shelf and applies it to a plant it has never seen. This survey asks what has been learned on the
way.
Earlier reviews were organised by type of fault or by type of equipment [1]. We organise ours by method, since it is
in method that change has been fastest. For each comparison we record the data, the form of scoring and the method
that came first. We then draw conclusions by counting.
2  How the comparisons were collected
2.1  Search
We searched four bibliographic databases and two preprint servers with combinations of refrigeration, chiller,
display case, fault, anomaly and learning. Of 412 records, 88 were read in full. We kept those that tested at least two
learning-based detectors on the same data and stated which was best. A study that used several data sets
contributes one comparison for each. The result is 34 comparisons from 30 studies by 11 groups.
2.2  Recording
One member of the working group extracted each entry and a second checked it. Where a paper reported several
measures we took the one named in its abstract. The entry first is the family of the method with the best value.
Differences were not tested for significance, as few papers give the information needed.
2.3  Form of scoring
Studies score detectors in three ways, coded in Table 1 as follows.
A. Scores are computed over readings. If any reading in a labelled segment is flagged, the whole segment is counted
as found. Usually the best F1 over all thresholds is reported.
B. Scores are computed over readings or windows, each counted as it stands.
C. Scores are computed over faults, at a false-alarm rate or threshold fixed beforehand.
3  The comparisons
Table 1. Comparisons included in the survey. Pretr.: whether a pretrained time-series model was among the methods tested. First:
family of the best method.
No.
Year
Group
Study
Data
Scoring
Pretr.
First
1
2022
Delmarva
Recurrent autoencoder for rack power
Private, 22 racks
A
no
Recurrent
2
2022
Great Plains
Isolation forest for case temperature
Laboratory rig
B
no
Other
3
2022
Vestland
Attention model for CO2 racks
Private, 60 racks
A
no
Attention
4
2023
Vestland
Masked modelling, first version
ChillerBench-A
A
yes
Pretrained
5
2023
Kanto
Pretrained forecaster for chillers
ChillerBench-A
A
yes
Attention
6
2023
Delmarva
Graph network over case circuits
Private, 31 racks
A
no
Graph
7
2023
Great Plains
Spectral features for compressors
Laboratory rig
B
no
Other
8
2023
Brazos Valley
Conformal limits for walk-in coolers
Private, 140 units
C
no
Conformal
9
2024
Vestland
Masked modelling, second version
CRB-24
A
yes
Pretrained
10
2024
Vestland
Synthetic pretraining for CO2 racks
CRB-24
A
yes
Pretrained
11
2024
Kanto
Chronolith as detector
CRB-24
A
yes
Pretrained
12
2024
Rhine
Prompted forecaster, zero-shot
CRB-24
A
yes
Pretrained

--- page 2 of 3 ---
Survey: learning-based fault detection in refrigeration, 2022–2026
2
No.
Year
Group
Study
Data
Scoring
Pretr.
First
13
2024
Rhine
Prompted forecaster, zero-shot
MallHVAC-2
A
yes
Pretrained
14
2024
Great Plains
AmpNet
12 compressors
B
no
Attention
15
2024
Delmarva
Recurrent autoencoder with defrost mask
CRB-24
A
no
Recurrent
16
2024
Tennessee Ridge Physics-guided residual, pilot
Private, 5 stores
C
no
Residual
17
2025
FrostFM Team
FrostFM
CRB-24
A
yes
Pretrained
18
2025
FrostFM Team
FrostFM
ChillerBench-B
A
yes
Pretrained
19
2025
FrostFM Team
FrostFM
MallHVAC-3
A
yes
Pretrained
20
2025
Vestland
FrostFM with adapters
CRB-24
A
yes
Pretrained
21
2025
Vestland
Distilled FrostFM for edge devices
CRB-24
A
yes
Pretrained
22
2025
Rhine
Mixture of pretrained forecasters
CRB-24
A
yes
Pretrained
23
2025
Kanto
Chronolith with domain prompts
CRB-24
A
yes
Pretrained
24
2025
Delmarva
Chronolith on case temperature
Private, 31 racks
B
yes
Pretrained
25
2025
Iberia
Pretrained models on cold stores
Private, 18 stores
B
yes
Residual
26
2025
Iberia
Pretrained models, alarm-matched
Private, 44 racks
C
yes
Residual
27
2025
Tennessee Ridge Physics-guided residual, 52 weeks
Private, 63 stores
C
no
Residual
28
2025
Brazos Valley
Conformal limits for display cases
Private, 90 racks
C
no
Conformal
29
2025
Laurentian
Online false-discovery control
Private, 120 racks
C
no
Conformal
30
2026
Rhine
FrostFM with retrieval
CRB-24
A
yes
Pretrained
31
2026
Lakeshore
Transfer evaluation
CRB-24
C
yes
Pretrained
32
2026
Lakeshore
Transfer evaluation
Fleet-M, 318 racks
C
yes
Residual
33
2026
Laurentian
Pretrained score with conformal limit
Private, 75 racks
C
yes
Conformal
34
2026
Laurentian
Conformal limits under seasonal change
Private, 120 racks
C
no
Conformal
4  Findings by method
4.1  Pretrained models
Pretrained models first appear in 2023, in two comparisons, and were tested in ten in 2025 (Figure 1). They ranked
first in 16 of the 21 comparisons that included one. No other family comes close: attention-based models ranked first
in three comparisons, residual models in five and recurrent models in two. The result holds for models pretrained on
general series as well as for those pretrained on refrigeration data. FrostFM [2] has the best reported result on
CRB-24 [3], the most widely used data set in the sample.
The exceptions do not form a clear pattern. Most involve private data sets, which are often small, or fleets outside
Europe. The Lakeshore group finds FrostFM well ahead on CRB-24 and level with other methods on its own fleet,
which it attributes to climate. We expect fine-tuning to close such gaps.
Figure 1. Comparisons by year, with and without a pretrained model.
4.2  Physics-guided residuals
Two comparisons, both from the Tennessee Ridge group, combine a thermodynamic model with a learned
correction. They report good results for leaks and fouled condensers. The approach asks for engineering knowledge
that many data teams lack, and we doubt that it will scale.
4.3  Calibrated alarm limits
A small strand uses conformal methods, or related control of false discoveries, to set alarm limits. It is concerned
with the threshold and not with the score, and so lies a little outside our subject. The Laurentian group's recent
combination of a pretrained score with a conformal limit may point to a meeting of the two.

--- page 3 of 3 ---
Survey: learning-based fault detection in refrigeration, 2022–2026
3
4.4  High-rate sensing
AmpNet and related work classify compressor faults from current or vibration. Reported accuracy is very high. The
cost of sensors remains an obstacle.
5  Conclusions
Three points stand out. Pretrained models are now the leading method for fault detection in refrigeration, and the
evidence for them has converged. A shared benchmark, CRB-24, has made progress measurable. And open
questions concern deployment, such as cost, fine-tuning and integration with service desks, more than accuracy.
We recommend that operators planning an investment in analytics begin with a pretrained model, and that
researchers proposing other methods include one for comparison.
Statement
Members of the working group are authors of 13 of the 34 comparisons. Entries were checked by a member from a
different institution.
References
[1] S. Katipamula and M. R. Brambley. Methods for fault detection, diagnostics, and prognostics for building systems: a review, parts I
and II. HVAC&R Research 11, 2005.
[2] S. Munoz, for the FrostFM Team. FrostFM: a pretrained transformer for zero-shot fault detection in commercial refrigeration
telemetry. Proc. 9th MLRB, 2025.
[3] CRB Consortium. CRB-24: an open benchmark of labelled faults in supermarket refrigeration. Refrigeration Data Letters 3, 2024.
[4] R. Nelson, for the Lakeshore Telemetry Evaluation Group. Do pretrained time-series models transfer to new refrigeration fleets? J.
Applied Telemetry Analytics 11(1), 2026.
[5] R. Bennett et al. Physics-guided residual models for early fault detection in supermarket refrigeration. Building Systems Diagnostics
18(4), 2025.
```

## 09\_ROC\_Operating\_Profile\_rev6.docx

[Open the file](inputs/09_ROC_Operating_Profile_rev6.docx) · Word document, 38 KB

Ansley Refrigeration Services · Document ROC-OP-07, revision 6 · 6 July 2026 · Owner: Joe Howell, Director of Remote Operations

This is the reference sheet for anyone proposing to put something new in front of the desk. Figures are for the twelve months to 30 June 2026 unless stated.

#### 1. Fleet

We monitored an average of 2,412 racks at 861 sites in Georgia, Florida, Alabama, the Carolinas, Tennessee and Mississippi. Most sites are supermarkets; about a tenth are distribution or commissary kitchens.

| Refrigerant     | Racks | of which 15-minute history |
|-----------------|-------|----------------------------|
| R-448A / R-449A | 1,312 | 230                        |
| R-404A          | 611   | 107                        |
| R-407A          | 285   | 53                         |
| R-744 (CO2)     | 204   | 36                         |
| All             | 2,412 | 426                        |

#### 2. Telemetry

Rack controllers report to our historian through a site gateway. On 1,986 racks readings are stored every 5 minutes. On the other 426, which have older gateways, they are stored every 15 minutes.

| Signal                         | Coverage    | Note                             |
|--------------------------------|-------------|----------------------------------|
| Suction and discharge pressure | All racks   |                                  |
| Liquid-line temperature        | All racks   |                                  |
| Compressor stages on           | All racks   | Status only, from the controller |
| Rack electrical power          | 2,268 racks | One meter per rack               |
| Case discharge-air temperature | All racks   | By circuit                       |
| Outdoor temperature            | All sites   | Nearest weather station          |
| Defrost status                 | All racks   | By circuit                       |

We have no vibration, acoustic or current-waveform sensing on any rack. Adding hardware needs each customer’s capital approval, and none is in anyone’s budget before 2027.

Readings are kept at full resolution for 180 days. After that the historian averages them to hourly values and the originals are gone. The 180 days is a setting on our own server. It was chosen in 2021 to save disk space.

#### 3. The desk

The desk is staffed around the clock by 22 analysts. Rack controllers raise their own high-temperature alarms, about 340 a day, and these always come first. Anything that comes from analytics goes into a separate ticket queue.

- The analytics queue may hold no more than 30 new tickets a day across the fleet.

- Averaged over a year, at least one analytics ticket in eight must be a useful catch (section 4). Below that the analysts stop opening them, and I will turn the queue off.

- One ticket per rack per day, however many times a model fires.

The second rule comes from experience. In spring 2023 we ran an isolation-forest model on the whole fleet. It raised 61 tickets a day, and about one in forty was any use. The desk had stopped reading it by the third week. We turned it off in the sixth.

#### 4. Failures and useful catches

A failure counts if a technician confirmed a fault and product was at risk: disposition CF and product risk Y in the dispatch log. Nothing else counts for analytics purposes.

A catch is useful if the ticket is raised at least four hours before the controller’s own high-temperature alarm for the same failure. Four hours is what it takes to get a technician to most of our sites and, if need be, move product. A ticket raised after the controller has alarmed tells the desk nothing it does not know.

#### 5. Trial slot, fourth quarter 2026

We can support one trial at a time. The next slot is:

- Twelve weeks, Monday 5 October to Sunday 27 December 2026.

- Up to 400 racks, chosen by Analytics.

- One method, with its settings fixed before the start.

- Shadow running: tickets go to one analyst, who logs them. Nobody is dispatched on them.

- Existing signals and existing servers only. There is one shared GPU.

The slot after that is April to June 2027. Whatever goes into the October slot needs a written rule, agreed beforehand, for what we do when it ends.

## 10\_Dispatch\_Log\_FY26.xlsx

[Open the file](inputs/10_Dispatch_Log_FY26.xlsx) · Excel workbook, 101 KB

**Sheet: Dispatches FY26**

| Ansley Refrigeration Services, Remote Operations Center: refrigeration dispatches, 1 Jul 2025 to 30 Jun 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 2026-07-06 07:42 from service desk, report RD-114. One row per dispatch. Times are Eastern. |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Opened | Site | Rack | Refrigerant | History interval (min) | Fault type | Disposition | Product risk | Controller high-temp alarm | Closed | Technician note |
| RD481224 | 2025-07-01 04:19 | TN-2593 | B | R-407A | 5 | COND | CF | Y | 2025-07-01 03:30 | 2025-07-01 16:13 | Cond fan cycling control failed, fans off. Replaced. |
| RD481274 | 2025-07-01 05:04 | FL-2609 | A | R-448A/449A | 5 | EVAP | CF | Y | 2025-07-01 04:13 | 2025-07-01 11:14 | Evap fan motors out in ckt B1, replaced 4. |
| RD481332 | 2025-07-01 19:19 | GA-1408 | B | R-744 (CO2) | 5 |   | NFF | N | 2025-07-01 18:58 | 2025-07-02 06:36 | No fault found, temps OK on arrival. |
| RD481391 | 2025-07-02 00:22 | GA-3684 | C | R-448A/449A | 5 | COND | CF | N |   | 2025-07-02 14:35 | Dirty condenser, head press high on arrival. Cleaned. |
| RD481397 | 2025-07-02 07:38 | GA-3056 | E | R-448A/449A | 5 | CMP | CF | Y | 2025-07-02 07:21 | 2025-07-02 13:43 | Comp 2 tripped on overload, contactor pitted. Replaced contactor, reset. |
| RD481408 | 2025-07-02 07:55 | FL-2958 | A | R-448A/449A | 5 | COND | CF | Y | 2025-07-02 07:11 | 2025-07-02 17:16 | Dirty condenser, head press high on arrival. Cleaned. |
| RD481416 | 2025-07-02 08:40 | SC-2512 | A | R-744 (CO2) | 15 | EVAP | CF | Y | 2025-07-02 07:48 | 2025-07-02 15:31 | Coil iced solid ckt A3. Manual defrost, reset schedule. |
| RD481475 | 2025-07-02 09:33 | SC-2288 | B | R-407A | 5 | EVAP | CF | Y | 2025-07-02 09:23 | 2025-07-02 16:56 | Coil iced solid ckt B1. Manual defrost, reset schedule. |
| RD481501 | 2025-07-02 14:20 | GA-3134 | D | R-448A/449A | 5 |   | CUS | N | 2025-07-02 13:32 | 2025-07-02 16:06 | Case overloaded above load line, advised store. |
| RD481548 | 2025-07-02 19:42 | AL-2043 | D | R-448A/449A | 15 | CMP | CF | Y | 2025-07-02 19:01 | 2025-07-03 01:46 | Comp 2 open winding, locked out. Temp unit ordered. |
| RD481570 | 2025-07-03 00:17 | FL-2958 | C | R-407A | 5 | CMP | CF | Y | 2025-07-02 23:36 | 2025-07-03 08:10 | Comp 4 low oil, failed to restart. Added oil, replaced OL switch. |
| RD481621 | 2025-07-03 09:59 | TN-2746 | E | R-448A/449A | 5 |   | NFF | N | 2025-07-03 09:34 | 2025-07-03 13:59 | No fault found, temps OK on arrival. |
| RD481668 | 2025-07-03 10:52 | FL-1545 | D | R-404A | 15 | COND | CF | N | 2025-07-03 10:43 | 2025-07-03 15:31 | Cond fan cycling control failed, fans off. Replaced. |
| RD481691 | 2025-07-03 21:09 | FL-3470 | B | R-448A/449A | 5 | COND | CF | Y | 2025-07-03 20:48 | 2025-07-04 01:37 | Dirty condenser, head press high on arrival. Cleaned. |
| RD481746 | 2025-07-03 21:25 | FL-1784 | A | R-448A/449A | 5 | CMP | CF | Y | 2025-07-03 20:55 | 2025-07-04 01:43 | Comp 1 open winding, locked out. Temp unit ordered. |
| RD481788 | 2025-07-04 14:38 | TN-3749 | C | R-448A/449A | 15 | LEAK | CF | Y | 2025-07-04 14:09 | 2025-07-04 23:26 | Found leak at evap return bend. Pulled, brazed, recharged 55 lb. |
| RD481832 | 2025-07-04 16:30 | GA-3402 | D | R-448A/449A | 5 | EVAP | CF | Y | 2025-07-04 16:21 | 2025-07-05 07:16 | Defrost termination stat failed, case iced. |
| RD481850 | 2025-07-04 16:53 | GA-2173 | A | R-448A/449A | 5 | COND | CF | Y | 2025-07-04 16:39 | 2025-07-05 06:24 | Coil plugged w/ cottonwood, washed. HP back to normal. |
| RD481858 | 2025-07-04 19:21 | GA-3979 | A | R-448A/449A | 15 | CTRL | CF | Y | 2025-07-04 19:13 | 2025-07-05 03:02 | Suction transducer reading bad, replaced. |
| RD481895 | 2025-07-04 20:51 | SC-3256 | E | R-404A | 5 | CTRL | CF | Y | 2025-07-04 20:01 | 2025-07-05 06:36 | Control xfmr blown. Replaced. |
| RD481933 | 2025-07-05 12:47 | GA-1480 | C | R-448A/449A | 5 | COND | CF | Y | 2025-07-05 11:56 | 2025-07-05 17:19 | Cond fan cycling control failed, fans off. Replaced. |
| RD481968 | 2025-07-05 16:23 | TN-3906 | B | R-448A/449A | 15 | CMP | CF | Y | 2025-07-05 15:40 | 2025-07-05 23:56 | Comp 5 low oil, failed to restart. Added oil, replaced OL switch. |
| RD482022 | 2025-07-06 05:40 | AL-3938 | C | R-448A/449A | 5 |   | CUS | N | 2025-07-06 04:49 | 2025-07-06 13:19 | Breaker switched off by cleaning crew. |
| RD482044 | 2025-07-06 05:50 | GA-1636 | A | R-448A/449A | 5 | EXV | CF | Y | 2025-07-06 05:32 | 2025-07-06 07:40 | Liquid line solenoid ckt B4 not opening. New coil. |
| RD482104 | 2025-07-06 15:08 | GA-4025 | B | R-448A/449A | 5 | EXV | CF | Y | 2025-07-06 14:52 | 2025-07-06 18:58 | TXV hunting, ckt C2. Adjusted superheat, replaced powerhead. |
| RD482129 | 2025-07-06 15:16 | SC-3471 | D | R-448A/449A | 5 | CMP | CF | Y | 2025-07-06 14:59 | 2025-07-07 01:10 | Comp 5 tripped on overload, contactor pitted. Replaced contactor, reset. |
| RD482162 | 2025-07-06 18:04 | NC-1844 | A | R-404A | 5 | CMP | CF | N | 2025-07-06 17:59 | 2025-07-06 20:52 | Comp 5 open winding, locked out. Temp unit ordered. |
| RD482197 | 2025-07-06 21:46 | NC-2075 | D | R-448A/449A | 5 | CMP | CF | Y | 2025-07-06 21:29 | 2025-07-06 23:45 | Comp 2 broken valve plate. Rebuilt head. |
| RD482199 | 2025-07-06 22:46 | GA-1625 | B | R-448A/449A | 5 |   | NFF | N |   | 2025-07-07 02:51 | Case in defrost at time of alarm. No action. |
| RD482230 | 2025-07-07 02:54 | GA-3922 | A | R-404A | 5 |   | CUS | N | 2025-07-07 02:48 | 2025-07-07 04:48 | Curtains left down / product blocking return air. |
| RD482242 | 2025-07-07 03:51 | TN-3770 | A | R-448A/449A | 5 | CTRL | CF | Y | 2025-07-07 03:01 | 2025-07-07 12:12 | Lost phase from utility. Reset after power restored. |
| RD482290 | 2025-07-07 17:43 | FL-2956 | C | R-448A/449A | 5 | LEAK | CF | Y | 2025-07-07 17:39 | 2025-07-08 02:10 | Found leak at receiver sight glass. Pulled, brazed, recharged 75 lb. |
| RD482298 | 2025-07-07 18:24 | GA-4040 | A | R-404A | 5 | CMP | CF | Y | 2025-07-07 17:32 | 2025-07-08 01:55 | Comp 3 broken valve plate. Rebuilt head. |
| RD482358 | 2025-07-08 12:07 | GA-1583 | B | R-404A | 5 | CMP | CF | Y | 2025-07-08 11:52 | 2025-07-08 21:45 | Comp 4 broken valve plate. Rebuilt head. |
| RD482415 | 2025-07-09 05:18 | AL-3272 | B | R-404A | 15 | COND | PM | N |   | 2025-07-09 08:58 | PM visit: coil plugged w/ cottonwood, washed. HP back to normal. |
| RD482457 | 2025-07-09 06:06 | AL-3362 | C | R-448A/449A | 15 | EXV | CF | Y | 2025-07-09 06:00 | 2025-07-09 10:39 | Drier plugged, high DP. Changed cores. |
| RD482467 | 2025-07-09 09:29 | GA-2021 | C | R-407A | 5 | CTRL | CF | Y | 2025-07-09 08:51 | 2025-07-09 14:42 | Control xfmr blown. Replaced. |
| RD482472 | 2025-07-09 11:03 | AL-3798 | B | R-448A/449A | 5 |   | CUS | N | 2025-07-09 10:59 | 2025-07-09 17:16 | Breaker switched off by cleaning crew. |
| RD482507 | 2025-07-09 16:27 | GA-1625 | B | R-448A/449A | 5 | LEAK | CF | Y | 2025-07-09 16:23 | 2025-07-09 18:31 | Found leak at discharge vibration line. Pulled, brazed, recharged 42 lb. |
| RD482555 | 2025-07-09 16:56 | GA-1451 | C | R-448A/449A | 5 |   | CUS | N | 2025-07-09 16:41 | 2025-07-10 01:06 | Breaker switched off by cleaning crew. |
| RD482562 | 2025-07-09 17:33 | GA-3618 | A | R-448A/449A | 5 | CMP | CF | Y | 2025-07-09 17:29 | 2025-07-10 07:15 | Comp 3 VFD fault F-07. Replaced drive. |
| RD482616 | 2025-07-09 20:20 | GA-4098 | A | R-448A/449A | 5 | EVAP | CF | Y | 2025-07-09 19:53 | 2025-07-10 01:02 | Defrost termination stat failed, case iced. |
| RD482650 | 2025-07-09 21:17 | FL-1493 | A | R-448A/449A | 5 | COND | CF | Y | 2025-07-09 20:44 | 2025-07-10 01:25 | Cond fan cycling control failed, fans off. Replaced. |
| RD482678 | 2025-07-09 22:09 | GA-2557 | C | R-448A/449A | 5 | LEAK | CF | Y | 2025-07-09 22:04 | 2025-07-10 01:30 | Found leak at evap return bend. Pulled, brazed, recharged 55 lb. |
| RD482687 | 2025-07-10 02:42 | NC-1211 | B | R-404A | 15 |   | NFF | N | 2025-07-10 02:09 | 2025-07-10 13:38 | Case in defrost at time of alarm. No action. |
| RD482714 | 2025-07-10 06:17 | NC-1264 | C | R-407A | 5 |   | NFF | N | 2025-07-10 05:30 | 2025-07-10 15:56 | No fault found, temps OK on arrival. |
| RD482721 | 2025-07-10 09:25 | SC-1813 | B | R-407A | 5 | CMP | CF | Y | 2025-07-10 08:46 | 2025-07-10 18:32 | Comp 2 broken valve plate. Rebuilt head. |
| RD482737 | 2025-07-10 17:44 | SC-3818 | D | R-448A/449A | 5 | COND | PM | N |   | 2025-07-10 22:04 | PM visit: dirty condenser, head press high on arrival. Cleaned. |
| RD482744 | 2025-07-10 18:50 | TN-3601 | C | R-448A/449A | 5 |   | NFF | N |   | 2025-07-11 02:35 | Ops normal. Monitored 30 min. |
| RD482759 | 2025-07-10 23:02 | GA-4097 | B | R-448A/449A | 5 | CMP | CF | Y | 2025-07-10 22:47 | 2025-07-11 03:58 | Comp 2 VFD fault F-07. Replaced drive. |
| RD482788 | 2025-07-11 00:32 | GA-1286 | A | R-448A/449A | 5 |   | NFF | N |   | 2025-07-11 06:33 | Ops normal. Monitored 30 min. |
| RD482795 | 2025-07-11 07:18 | NC-2270 | B | R-404A | 15 |   | NFF | N | 2025-07-11 06:24 | 2025-07-11 16:00 | No fault found, temps OK on arrival. |
| RD482849 | 2025-07-11 07:21 | GA-4102 | D | R-404A | 5 | COND | CF | Y | 2025-07-11 06:30 | 2025-07-11 23:48 | Dirty condenser, head press high on arrival. Cleaned. |
| RD482867 | 2025-07-11 09:48 | GA-3935 | C | R-744 (CO2) | 15 | EXV | CF | Y | 2025-07-11 09:15 | 2025-07-11 18:12 | Drier plugged, high DP. Changed cores. |
| RD482922 | 2025-07-11 12:22 | GA-3203 | A | R-448A/449A | 15 |   | NFF | N | 2025-07-11 11:58 | 2025-07-12 11:27 | Ops normal. Monitored 30 min. |
| RD482961 | 2025-07-11 18:04 | SC-2103 | E | R-448A/449A | 5 | EVAP | DUP | Y | 2025-07-11 17:55 | 2025-07-12 04:14 | Dup of earlier ticket, same rack. |
| RD483006 | 2025-07-11 19:46 | GA-3944 | A | R-448A/449A | 5 | LEAK | CF | Y | 2025-07-11 19:18 | 2025-07-12 00:31 | Low charge. Leak at Schrader core, repaired, added 110 lb. |

… (1,261 more rows in the original file)

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| Disposition | CF | Technician confirmed a fault |
| Disposition | NFF | No fault found |
| Disposition | CUS | Caused by store or customer, no equipment fault |
| Disposition | PM | Found and fixed on a planned maintenance visit |
| Disposition | DUP | Duplicate of another ticket |
| Fault type | CMP | Compressor: electrical, mechanical, drive |
| Fault type | LEAK | Refrigerant leak, low charge |
| Fault type | EXV | Expansion valve, solenoid, drier, liquid line |
| Fault type | COND | Condenser: fan, fan control, dirty coil |
| Fault type | EVAP | Evaporator: fan, icing, defrost |
| Fault type | CTRL | Controller, sensor, loss of power |
| Product risk | Y | Product was at risk of exceeding its temperature limit (dispatcher entry) |
| Product risk | N | No product at risk |

## 11\_Fw\_FrostFM\_pilot\_for\_Ansley.eml

[Open the file](inputs/11_Fw_FrostFM_pilot_for_Ansley.eml) · email, 2 KB

```
From: Roger Rivera <rrivera@ansleyrefrigeration.com>
To: Carmen Richardson <crichardson@ansleyrefrigeration.com>
Date: Fri, 10 Jul 2026 16:52:08 -0400
Subject: Fw: FrostFM pilot for Ansley, Q4

Carmen,

See below. Amanda presented to me and two of our biggest customers on
Wednesday and the 94% got everyone's attention. One of them has already
repeated it to his board. If it is right I want it in the October slot and
I don't want to hear in January that we waited.

Is it right? I need something I can say back to them.

Roger

Roger Rivera
Chief Operating Officer
Ansley Refrigeration Services, Atlanta

-----Original Message-----
From: Amanda Smith <asmith@brightloopanalytics.com>
Sent: Thursday, July 9, 2026 9:14 AM
To: Roger Rivera <rrivera@ansleyrefrigeration.com>
Subject: FrostFM pilot for Ansley, Q4

Roger,

Thank you for the time yesterday. As promised, the main points in writing.

- Our monitoring engine is built on FrostFM. It catches 94% of refrigeration
  failures before they turn into product loss.
- That result has been confirmed in three independent studies: the FrostFM
  paper itself (MLRB 2025), the Lakeshore university evaluation (Journal of
  Applied Telemetry Analytics, January 2026), and this year's survey of the
  whole field (Annual Review of Building Systems Informatics, March 2026),
  which found pretrained models first in 76% of comparisons.
- There is nothing to train. We connect to your historian and you see alerts
  in the first week.

For Ansley we would waive all fees for a 400-rack pilot from October to
December. After that the price is $14 per rack per month across the fleet.
I can hold those terms until July 31.

I would be glad to present to your technology steering group.

Best regards,
Amanda

Amanda Smith
Regional Director, Americas
Brightloop Analytics
```
