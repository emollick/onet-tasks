# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JIF-2025-041\_R0\_decision\_letter.eml

[Open the file](inputs/JIF-2025-041_R0_decision_letter.eml) · email, 3 KB

```
From: Astrid Pena <apena@makikiforestry.org>
To: Jesse Stone <jstone@hamakuaforestcoop.org>
Cc: Karen Castro <kcastro@makikiforestry.org>
Date: Fri, 12 Dec 2025 14:26:09 -1000
Subject: JIF-2025-041: decision on your manuscript

Dear Jesse,

Thank you for sending "Naturally regenerated koa outpaces planted koa in
aboveground carbon accumulation on former pasture, windward Mauna Kea,
Hawaiʻi" to the Journal of Island Forestry. Two reviewers have now read it and
their comments are below.

Both see value in the work. Reviewer 1 has questions about the analysis and
asks for more detail on methods. Reviewer 2 is positive and would like to see
the practical side brought forward. Karen has read the paper and both reports
and her decision is MAJOR REVISION.

Please send a revised manuscript with continuous line numbers, a reply to each
comment, and your data and code by 6 March 2026. The revision will go out for
a second round of review.

Best wishes,

Astrid Pena
Managing Editor, Journal of Island Forestry
Makiki Institute of Island Forestry, Honolulu

------------------------------------------------------------------------
REVIEWER 1     Recommendation: major revision

This is a useful data set on a question that comes up often. The writing is
clear. My concerns are mostly about what was done and how it was analyzed.

1.1  The analysis treats each plot as independent, but there are four plots
     in each of ten stands, and origin is a property of the stand. Please
     account for this.

1.2  Ages are given for the natural stands but not how they were obtained.
     Please give the method.

1.3  Plot size and the lower diameter limit are not stated.

1.4  Mauna Kea gulch country is not flat. Were plot radii horizontal, or
     were areas corrected for slope?

1.5  A carbon fraction of 0.50 is used without support. The IPCC value for
     tropical wood is 0.47.

1.6  The natural stands are lower and wetter. Could this explain the result?

1.7  Please supply the data and code.

1.8  Figure 2 needs a legend, and the figure captions should be readable
     without the text.

------------------------------------------------------------------------
REVIEWER 2     Recommendation: minor revision

I enjoyed this paper. Koa needs local numbers and the authors have them.

2.1  In the biomass figure the two largest trees fall clearly below the
     line. They are outliers, they degrade the fit, and they should be
     removed before the equation is used.

2.2  Back-transformed predictions from a log equation are biased low. A
     correction factor is needed.

2.3  There is no power analysis. The authors should calculate the observed
     power of the test of origin and report it.

2.4  Why develop a new equation when the pantropical equation of Chave et
     al. (2014) exists and rests on over 4,000 trees? The authors should use
     it.

2.5  The paper undersells itself. The authors should draw out what the
     result means for managers and carbon programs and give a number people
     can use.

2.6  Belowground carbon is ignored.

2.7  The introduction is long. Kikuyu grass is now Cenchrus clandestinus.
```

## JIF-2025-041\_R1\_manuscript.pdf

[Open the file](inputs/JIF-2025-041_R1_manuscript.pdf) · PDF, 258 KB

```
--- page 1 of 11 ---
1
Naturally regenerated koa outpaces planted koa in aboveground
2
carbon accumulation on former pasture, windward Mauna Kea,
3
Hawaiʻi
4
Jesse Stone1,*, Teresa Woods1 and Gary Meyer2
5
1 Hāmākua Forest Cooperative, Research Unit, Honokaʻa, HI
6
2 Kaʻula Gulch Land Stewardship Trust, Laupāhoehoe, HI
7
* Corresponding author: jstone@hamakuaforestcoop.org
8
Manuscript JIF-2025-041, revision 1. Submitted to the Journal of Island Forestry, 3 March 2026
9
Abstract
10
Former pasture on windward Mauna Kea is being returned to koa (Acacia koa A. Gray) both by
11
planting and by closing land to cattle and letting the seed bank respond. Landowners who want to
12
know which route stores carbon faster have had little local evidence to go on. We measured 40
13
plots in ten closed-canopy koa stands, five planted and five naturally regenerated, between 1,160
14
and 1,650 m elevation, and estimated aboveground biomass with a new equation built from koa
15
harvested at three sites in the same district. The equation (n = 42, DBH 3.2 to 33.6 cm) explained
16
97% of the variance in log biomass. Mean aboveground carbon was 95.4 Mg C ha−1 in natural
17
stands and 68.7 Mg C ha−1 in planted stands, although the natural stands were on average five
18
years younger. Natural stands accumulated aboveground carbon at 5.58 Mg C ha−1 yr−1, 1.8 times
19
the rate of planted stands (3.04 Mg C ha−1 yr−1; P < 0.001). The difference persisted after
20
accounting for elevation and rainfall (P = 0.006). We recommend 5.6 Mg C ha−1 yr−1 (20.5 Mg
21
CO2e ha−1 yr−1) as a default for naturally regenerated koa in carbon programs in Hawaiʻi, and
22
suggest that land managers favor natural regeneration over planting wherever a koa seed bank is
23
likely to persist.
24
Keywords: Acacia koa, aboveground biomass, allometry, carbon sequestration, natural
25
regeneration, pasture reforestation, Hawaiʻi
26
1. Introduction
27
Koa is the most valuable native timber tree in Hawaiʻi and the main canopy species of the mesic
28
and wet montane forests that once covered much of the windward slopes of Hawaiʻi Island
29
(Whitesell 1990; Baker et al. 2009). Clearing and grazing removed koa forest from large areas
30
between about 600 and 1,800 m during the nineteenth and twentieth centuries. Much of that land
1
JIF-2025-041 R1
Stone et al.  Koa carbon accumulation

--- page 2 of 11 ---
31
is now marginal for cattle, and owners are looking for uses that bring back forest cover and some
32
income (Pejchar and Press 2006).
33
Two routes back to koa forest are in common use. The first is planting nursery seedlings, usually
34
at 2.5 to 3 m spacing after grass control. The second relies on the long-lived seed of koa, which
35
stays viable in soil for decades after the parent trees are gone. Once cattle are kept out, and
36
particularly where the grass mat is broken up by a blade or disk, buried seed may germinate at
37
very high density. Root suckers from surviving trees can add to the stocking. Koa fixes nitrogen
38
and grows quickly in full light, and either route can give a closed canopy within a decade
39
(Scowcroft and Jeffrey 1999; Elevitch et al. 2006).
40
Carbon payments have made the rate of growth a practical question. A program that credits
41
reforestation needs a default rate for the species, and for koa the published figures are few, come
42
from a small number of plantings, and were mostly obtained with biomass equations developed
43
elsewhere. Planted and natural stands have generally been treated alike. There are grounds to
44
expect a difference. Natural stands begin at many times the density of plantings, they occupy the
45
site sooner, and self-thinning leaves the more vigorous stems. Planted stock, on the other hand,
46
starts ahead of the grass and is evenly spaced.
47
Our objectives were (1) to develop a biomass equation for koa in the diameter range found in
48
young stands of the district; (2) to estimate aboveground carbon in planted and natural stands on
49
former pasture; and (3) to test whether the rate of aboveground carbon accumulation differs
50
between the two origins. We also propose rates that could be used as program defaults.
51
2. Methods
52
2.1 Study area
53
The study area lies on the windward slope of Mauna Kea in the Hāmākua and North Hilo districts
54
of Hawaiʻi Island. Soils are Andisols formed in volcanic ash over older lava flows. Mean annual
55
rainfall at the stands is 1,950 to 2,900 mm (Giambelluca et al. 2013). All stands were on land that
56
had been in kikuyu grass (Cenchrus clandestinus) pasture for at least 40 years before conversion.
57
Koa made up at least 95% of basal area in every stand; other woody stems, mostly ʻōhiʻa
58
(Metrosideros polymorpha) and ʻōlapa (Cheirodendron trigynum), were not measured.
2
JIF-2025-041 R1
Stone et al.  Koa carbon accumulation

--- page 3 of 11 ---
59
2.2 Stand selection
60
We compiled a list of koa stands from landowner records, cooperative members and aerial
61
imagery. To qualify, a stand had to be at least 4 ha in extent, at least ten years old, closed in
62
canopy and free of grazing since establishment. Three further plantings, at 590 to 720 m elevation,
63
met the age and area requirements but had lost most of their trees by 2023 and were not sampled
64
because a closed canopy no longer existed. Paddocks where koa had failed to regenerate after
65
cattle were removed were not considered. Five planted and five natural stands were retained
66
(Table 1). Elevation and rainfall did not differ significantly between origins at the stand level
67
(t-tests, P = 0.07 and 0.08).
68
2.3 Stand age
69
Ages of planted stands were taken from planting records. Ages of natural stands were determined
70
by counting annual rings on increment cores. In each natural stand we cored five trees of the main
71
canopy at breast height. Cores were mounted, sanded to 600 grit and counted under a
72
stereomicroscope by two observers working independently. The two counts differed by no more
73
than one ring on any core, and the stand age is the mean of all counts, rounded to the nearest year
74
(Table S2, sheet Cores). Natural stands were 14 to 20 years old and planted stands 14 to 29 years
75
old at the time of measurement.
76
2.4 Plot measurements
77
Four plots were placed in each stand from a random start, with centers at least 60 m apart and at
78
least 25 m from the stand edge. All plots were measured between May and August 2024. Plots
79
were circular with a radius of 11.28 m (400 m2). All koa stems of 10.0 cm DBH (diameter at 1.3
80
m) and larger were measured in the full plot. Koa stems from 2.0 to 9.9 cm DBH were measured
81
in a concentric subplot of 5.0 m radius. Plot and subplot radii were laid out with a fiberglass tape
82
held along the ground surface from the plot center. Plot slope was measured with a clinometer and
83
is given in Table S2.
84
Trees forked below 1.3 m were recorded as separate stems, and the same rule was followed in the
85
harvest sample. Standing dead stems were recorded but are not included in the estimates given
86
here. In all, 1,541 live koa stems were measured, with diameters from 2.0 to 96.1 cm. Height was
87
measured on about one stem in five and was not used in the calculations.
3
JIF-2025-041 R1
Stone et al.  Koa carbon accumulation

--- page 4 of 11 ---
88
2.5 Biomass equation
89
Between June and August 2023 we harvested 44 koa at three sites in the district where thinning or
90
road work was planned. Trees were chosen to cover the range of diameters available. Each was
91
felled at ground level and separated into stem (wood and bark), branches, and phyllodes with fine
92
twigs. Components were weighed fresh in the field. Subsamples of each component were dried at
93
70 °C (phyllodes) or 103 °C (wood and bark) to constant mass, and the dry-to-fresh ratios were
94
applied to the field weights.
95
Two trees, KH01 (41.8 cm DBH) and KH08 (49.3 cm), lay well below the trend of the other trees
96
and were removed as outliers, leaving 42 trees for the fit (3.2 to 33.6 cm DBH). We fitted
97
log10(AGB) = b0 + b1 log10(DBH) (1)
98
by ordinary least squares, where AGB is aboveground dry mass in kg and DBH is in cm. Because
99
back-transformation from logarithms gives a biased estimate of the mean, predictions were
100
multiplied by a correction factor, CF = exp(SEE2/2), where SEE is the standard error of estimate
101
of Equation 1 (Baskerville 1972; Sprugel 1983).
102
We preferred a local, single-species equation to the pantropical equation of Chave et al. (2014). A
103
single predictor was used because height was not available for every stem.
104
2.6 Carbon stocks and rates
105
Biomass of each live stem was calculated with Equation 1, summed for the plot and divided by
106
plot area. Aboveground carbon (AGC) was taken as 0.47 of dry mass (IPCC 2006). The
107
accumulation rate of a plot is its AGC divided by stand age. Carbon in roots, soil, dead wood and
108
understory is outside the scope of this paper. Carbon dioxide equivalents were obtained by
109
multiplying by 44/12.
110
2.7 Statistical analysis
111
We compared AGC and accumulation rate between origins with linear models in which the plot
112
was the observation (n = 20 per origin). A second model for rate included elevation and rainfall as
113
covariates. A mixed model with stand as a random effect was also fitted; the variance among
114
stands was estimated as zero and the simpler model was kept. Residuals were checked by eye.
115
Analyses were run in R 4.3.2 (R Core Team 2023), and the script is supplied as File S4.
4
JIF-2025-041 R1
Stone et al.  Koa carbon accumulation

--- page 5 of 11 ---
116
3. Results
117
3.1 Biomass equation
118
Aboveground dry mass of the 42 trees used in the fit ranged from 1.9 to 693 kg. Equation 1 fitted
119
well over the whole range (R2 = 0.973, SEE = 0.118; Table 2, Figure 1), with no visible pattern in
120
the residuals. The correction factor was 1.007, so the adjustment for back-transformation is less
121
than one percent.
Table 1. Koa stands sampled, with mean stand structure from four plots per stand. Live stems 2.0 cm DBH and
larger.
Stand
Origin
Age (yr)
Elevation
(m)
Rainfall
(mm)
Stems ha−1
Basal area (m2
ha−1)
Mean DBH
(cm)
P1
Planted
29
1,430
2,350
700
32.2
23.3
P2
Planted
23
1,650
1,950
988
24.1
17.3
P3
Planted
26
1,520
2,150
757
31.8
22.4
P4
Planted
18
1,280
2,600
857
20.9
17.2
P5
Planted
14
1,590
2,050
969
14.8
13.5
N1
Natural
20
1,240
2,700
1,038
38.2
19.3
N2
Natural
17
1,390
2,400
1,101
33.1
16.6
N3
Natural
18
1,160
2,900
976
34.7
19.0
N4
Natural
15
1,480
2,250
1,032
23.5
15.3
N5
Natural
14
1,310
2,500
1,220
22.2
13.7
Table 2. Parameters of Equation 1.
Parameter
Estimate
SE
b0
−0.964
0.074
b1
2.470
0.065
SEE (log10 units)
0.118
R2
0.973
CF
1.007
n
42
5
JIF-2025-041 R1
Stone et al.  Koa carbon accumulation

--- page 6 of 11 ---
Figure 1. Aboveground dry mass and DBH of the 42 koa used to fit Equation 1. Both axes are logarithmic. The
line is Equation 1 with correction factor.
122
3.2 Stand structure and carbon stocks
123
Live stem density averaged 1,073 ha−1 in natural stands and 854 ha−1 in planted stands (Table 1).
124
Mean diameter was smaller in natural stands, as expected of younger stands with more small
125
stems, yet mean basal area was higher (30.3 against 24.7 m2 ha−1). Aboveground carbon averaged
126
95.4 ± 11.2 Mg C ha−1 (mean ± SE) in natural stands and 68.7 ± 5.8 Mg C ha−1 in planted stands
127
(P = 0.040; Tables 3 and 4). The oldest natural stand, N1, held 125 Mg C ha−1 at 20 years. The
128
oldest planting, P1, held 98 Mg C ha−1 at 29 years (Figure 2).
6
JIF-2025-041 R1
Stone et al.  Koa carbon accumulation

--- page 7 of 11 ---
Table 3. Aboveground carbon and mean accumulation rate, by stand (mean ± SE of four plots) and by origin
(mean ± SE of 20 plots).
Stand
AGC (Mg C ha−1)
Rate (Mg C ha−1 yr−1)
P1
97.7 ± 5.6
3.37 ± 0.19
P2
62.3 ± 3.1
2.71 ± 0.14
P3
94.8 ± 5.1
3.65 ± 0.19
P4
54.1 ± 3.1
3.00 ± 0.17
P5
34.5 ± 3.1
2.47 ± 0.22
N1
124.8 ± 24.8
6.24 ± 1.24
N2
111.0 ± 30.6
6.53 ± 1.80
N3
111.9 ± 28.2
6.22 ± 1.57
N4
67.1 ± 10.4
4.47 ± 0.69
N5
62.4 ± 20.3
4.46 ± 1.45
All planted (n = 20)
68.7 ± 5.8
3.04 ± 0.12
All natural (n = 20)
95.4 ± 11.2
5.58 ± 0.60
Figure 2. Aboveground carbon and stand age for 40 plots. Filled circles are natural stands and open circles
planted stands.
129
3.3 Accumulation rates
130
Natural stands accumulated aboveground carbon at 5.58 ± 0.60 Mg C ha−1 yr−1 and planted stands
131
at 3.04 ± 0.12 Mg C ha−1 yr−1, a ratio of 1.84. Origin explained 32% of the variance among plots
132
(F1,38 = 17.5, P < 0.001). With elevation and rainfall in the model the difference was 2.24 Mg C
133
ha−1 yr−1 and remained significant (P = 0.006); neither covariate was significant (Table 4). Every
134
natural stand had a higher mean rate than every planted stand. Plots varied more within natural
7
JIF-2025-041 R1
Stone et al.  Koa carbon accumulation

--- page 8 of 11 ---
135
stands than within planted stands (Figure 3), which we attribute to the patchy density of seedlings
136
that follows scarification.
Table 4. Linear models comparing origins. Planted is the reference level; n = 40 plots.
Response and model
Term
Estimate
SE
t
P
AGC
Intercept
68.7
8.9
7.71
< 0.001
Origin (natural)
26.8
12.6
2.12
0.040
Rate, model 1
Intercept
3.04
0.43
7.07
< 0.001
Origin (natural)
2.54
0.61
4.19
< 0.001
Rate, model 2
Intercept
−53.00
53.37
−0.99
0.327
Origin (natural)
2.24
0.76
2.93
0.006
Elevation (m)
0.020
0.020
0.99
0.327
Rainfall (mm)
0.012
0.011
1.12
0.271
Figure 3. Accumulation rate by stand origin. Boxes show the median and quartiles of 20 plots; whiskers extend
to the most extreme plot within 1.5 times the interquartile range; points lie beyond that.
137
4. Discussion
138
4.1 Why natural stands grow faster
139
Natural stands stored more carbon than planted stands in less time. We think the main reason is
140
early occupancy. A scarified pasture can carry several thousand koa seedlings per hectare within a
141
year, against 1,100 to 1,600 in a planting, and leaf area is likely to reach its ceiling several years
142
sooner. Nitrogen fixation by a dense young cohort may raise the supply of nitrogen at the stage
143
when the grass competes most strongly. Seedlings that germinate in place also avoid transplant
8
JIF-2025-041 R1
Stone et al.  Koa carbon accumulation

--- page 9 of 11 ---
144
shock and the root deformation sometimes seen in container stock.
145
Self-thinning is a second likely cause. In dense natural stands the survivors are drawn from a large
146
pool and are presumably those best suited to the site. In plantings, the survivors are whatever the
147
nursery supplied, and seed source was not recorded for three of our five plantings. We cannot
148
separate these explanations with the present data, and a trial with both methods on one site would
149
be needed to do so.
150
The advantage could in principle reflect site quality, since our natural stands were on average 178
151
m lower and received 330 mm more rain. However, the origin effect remained when both
152
variables were included, and neither explained significant variation. We conclude that origin itself
153
is the main driver.
154
4.2 The biomass equation
155
The exponent of Equation 1 (2.47) lies within the range usual for tropical hardwoods. The
156
equation needs DBH alone, which suits routine inventory, and it was developed from both planted
157
and natural trees at sites typical of the district. Equation 1 should be useful to landowners and to
158
agencies that need to estimate koa biomass from existing inventory data. Scatter about the line
159
was small by the standards of single-species equations, and we see no need for a term in height at
160
the ages studied here.
161
4.3 Limitations
162
This is a comparison of existing stands, not an experiment, and rates are averages from
163
establishment to the date of measurement. They should not be read as current annual increment.
164
Growth of koa slows with age, and rates in stands older than 30 years are likely to be lower. We
165
did not measure belowground carbon or soil carbon, both of which may differ with site
166
preparation.
167
Plot radii were measured along the ground and were not reduced to horizontal distance. Our plots
168
were on gentle to moderate slopes, and the effect on plot area is below 2% and can be neglected.
169
4.4 Implications for management and carbon programs
170
Our results support different default rates for the two origins (Table 5). For naturally regenerated
171
koa on former pasture between 600 and 1,800 m we recommend 5.6 Mg C ha−1 yr−1, or 20.5 Mg
172
CO2e ha−1 yr−1, for the first 30 years. For planted koa the corresponding values are 3.0 and 11.1. A
9
JIF-2025-041 R1
Stone et al.  Koa carbon accumulation

--- page 10 of 11 ---
173
project of 100 ha that used natural regeneration would on this basis store about 28,000 Mg more
174
CO2e over 30 years than the same area planted.
Table 5. Proposed default rates for koa on former pasture, first 30 years.
Origin
AGC (Mg C ha−1 yr−1)
CO2e (Mg ha−1 yr−1)
Natural regeneration
5.6
20.5
Planted
3.0
11.1
175
The practical message for landowners is that natural regeneration should be the first choice
176
wherever koa grew within living memory. It stores carbon nearly twice as fast as planting and
177
costs about one-fifth as much per hectare. Planting should be kept for sites where the seed bank is
178
exhausted. Public cost-share money now spent on koa seedlings would in most cases store more
179
carbon if it were spent on fencing and scarification.
180
5. Conclusions
181
On former pasture of windward Mauna Kea, naturally regenerated koa accumulated aboveground
182
carbon 1.8 times as fast as planted koa. The difference was not explained by elevation or rainfall.
183
We provide a biomass equation for young koa and default accumulation rates for both origins, and
184
we recommend that reforestation and carbon programs in Hawaiʻi give preference to natural
185
regeneration.
186
Acknowledgments
187
We thank the landowners who gave access to their stands and files, and Eric Jackson, who led the
188
field crew. The harvest was carried out with cooperative members during scheduled thinning. This
189
work was paid for by cooperative dues and a small grant from the Kaʻula Gulch Land Stewardship
190
Trust. The authors declare no competing interests.
191
Data availability
192
Data and code are supplied with this submission: Table S1 (harvested trees), Table S2 (stands,
193
plots and cores), Table S3 (tree inventory) and File S4 (R script). They will be placed in an open
194
repository if the paper is accepted.
10
JIF-2025-041 R1
Stone et al.  Koa carbon accumulation

--- page 11 of 11 ---
195
References
196
Baker PJ, Scowcroft PG, Ewel JJ. 2009. Koa (Acacia koa) ecology and silviculture. General Technical
197
Report PSW-GTR-211. USDA Forest Service, Pacific Southwest Research Station, Albany, CA.
198
Baskerville GL. 1972. Use of logarithmic regression in the estimation of plant biomass. Canadian
199
Journal of Forest Research 2: 49–53.
200
Chave J, Réjou-Méchain M, Búrquez A, et al. 2014. Improved allometric models to estimate the
201
aboveground biomass of tropical trees. Global Change Biology 20: 3177–3190.
202
Elevitch CR, Wilkinson KM, Friday JB. 2006. Acacia koa (koa) and Acacia koaia (koaiʻa). In: Elevitch
203
CR (ed) Traditional trees of Pacific Islands. Permanent Agriculture Resources, Hōlualoa, HI.
204
Giambelluca TW, Chen Q, Frazier AG, et al. 2013. Online Rainfall Atlas of Hawaiʻi. Bulletin of the
205
American Meteorological Society 94: 313–316.
206
IPCC. 2006. 2006 IPCC guidelines for national greenhouse gas inventories. Volume 4: Agriculture,
207
forestry and other land use. IGES, Hayama, Japan.
208
Pejchar L, Press DM. 2006. Achieving conservation objectives through production forestry: the case of
209

… (the rest is in the original file)
```

## JIF-2025-041\_R1\_response\_to\_reviewers.docx

[Open the file](inputs/JIF-2025-041_R1_response_to_reviewers.docx) · Word document, 38 KB

Hāmākua Forest Cooperative, Research Unit

Honokaʻa, Hawaiʻi

3 March 2026

Dr. Karen Castro, Editor  
Journal of Island Forestry

**JIF-2025-041: Naturally regenerated koa outpaces planted koa in aboveground carbon accumulation on former pasture, windward Mauna Kea, Hawaiʻi**

Dear Dr. Castro,

Thank you for the chance to revise our paper, and please pass our thanks to both reviewers. We have acted on almost all of their comments. Our replies follow, with the reviewers’ comments in italics. Line numbers refer to the revised manuscript.

Three changes affect the numbers: the carbon fraction is now 0.47, two outlying trees have been removed from the biomass equation, and a correction factor for back-transformation has been added. Together they move the mean rate in natural stands from 5.5 to 5.6 Mg C/ha/yr and in planted stands from 3.1 to 3.0. The conclusions are the same and, we think, stronger.

**Reviewer 1**

**1.1** *The analysis treats each plot as independent, but there are four plots in each of ten stands, and origin is a property of the stand. Please account for this.*

> We fitted a mixed model with stand as a random effect, as the reviewer asks. The variance among stands was estimated as zero (boundary fit) and the origin effect and its significance were unchanged. Entering stand as a fixed factor is not possible because origin cannot then be estimated. We have therefore kept the plot-level model, which is the more parsimonious, and say so in the text (line 111 onward). The plots are at least 60 m apart.

**1.2** *Ages are given for the natural stands but not how they were obtained. Please give the method.*

> Added. Ages are from ring counts on five increment cores per stand, read by two observers who agreed to within one ring (lines 69–74). The core counts are now in Table S2.

**1.3** *Plot size and the lower diameter limit are not stated.*

> Added, including the 5 m subplot used for stems below 10 cm (lines 78–81).

**1.4** *Mauna Kea gulch country is not flat. Were plot radii horizontal, or were areas corrected for slope?*

> Radii were taped along the ground. Slopes are now listed in Table S2. The slopes are gentle to moderate and the effect on area is below 2%, so we have not applied a correction. This is stated at lines 167–168.

**1.5** *A carbon fraction of 0.50 is used without support. The IPCC value for tropical wood is 0.47.*

> Changed to 0.47 throughout (line 106). All tables and figures have been recalculated.

**1.6** *The natural stands are lower and wetter. Could this explain the result?*

> We added a model with elevation and rainfall (Table 4, model 2). The origin effect remains (*P* = 0.006).

**1.7** *Please supply the data and code.*

> Done. Tables S1 to S3 and File S4.

**1.8** *Figure 2 needs a legend, and the figure captions should be readable without the text.*

> Done.

**Reviewer 2**

**2.1** *In the biomass figure the two largest trees fall clearly below the line. They are outliers, they degrade the fit, and they should be removed before the equation is used.*

> We agree and thank the reviewer. KH01 and KH08 have been removed (line 95). SEE falls from 0.124 to 0.118.

**2.2** *Back-transformed predictions from a log equation are biased low. A correction factor is needed.*

> The reviewer is right. We now apply CF = exp(SEE²/2) (line 98). The factor is 1.007, so the effect is very small.

**2.3** *There is no power analysis. The authors should calculate the observed power of the test of origin and report it.*

> With respect, we have not done this. Power calculated after the fact from the observed effect is a restatement of the *P* value and adds nothing to it (Hoenig and Heisey 2001, The American Statistician 55: 19–24). We give standard errors for all estimates.

**2.4** *Why develop a new equation when the pantropical equation of Chave et al. (2014) exists and rests on over 4,000 trees? The authors should use it.*

> We prefer to keep our equation. It was built from koa in the same district, and the pantropical equation needs height (or a climate-based substitute) and wood density, which we do not have for every stem. One sentence has been added to section 2.5.

**2.5** *The paper undersells itself. The authors should draw out what the result means for managers and carbon programs and give a number people can use.*

> We are grateful for this suggestion. Section 4.4 and Table 5 are new, and the abstract now ends with a recommended default rate (lines 20–23 and 170–179). We have also told the state working group on reforestation carbon rates that the paper is in review.

**2.6** *Belowground carbon is ignored.*

> We now state that roots and soil are outside the scope of the paper (lines 107–108 and section 4.3).

**2.7** *The introduction is long. Kikuyu grass is now Cenchrus clandestinus.*

> The introduction has been cut by about a third and the name corrected.

We hope the paper is now ready for publication.

Sincerely,

Jesse Stone  
for the authors

## JIF\_guidance\_for\_reviewers.pdf

[Open the file](inputs/JIF_guidance_for_reviewers.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Journal of Island Forestry
Guidance for reviewers
Published by the Makiki Institute of Island Forestry, Honolulu. Version 6, January 2025. Questions to the 
Managing Editor, Astrid Pena.
1. About the journal
We publish four issues a year on the forests of Hawai i and the Pacific. Our readers are researchers, 
ʻ
agency foresters, landowners and students, and many of them use our papers directly in their work. 
Review is single-blind: reviewers know who the authors are, and authors are not told who the reviewers 
are.
2. Before you start
Tell the editor if you have worked with the authors in the last three years, or if you stand to gain or lose 
by the result. The manuscript and everything supplied with it are confidential.
3. What to send
1.
Comments to the authors. These go to the authors as you wrote them. Open with a short statement 
of what the paper does and what you think it contributes. Then give the points that must be dealt 
with, most important first, and after them the minor ones. Refer to line, table or figure numbers. Do 
not state your recommendation here, and leave out anything that would identify you.
2.
Confidential note to the editor. One page. Give your recommendation, the reasons for it, and 
anything the editor should know that does not belong in front of the authors.
Reports longer than about four pages are seldom acted on in full. A file of calculations can be attached to 
the report and does not count toward its length.
4. Revised manuscripts
A reviewer of a revised manuscript is asked to do two further things. First, go through the comments 
made in the previous round and say, for each, whether it has been dealt with to your satisfaction. A 
short table is enough. This applies whether or not you wrote the earlier report. Second, where data and 
code have been supplied, re-run the main results from the data and report what you get. Use any 
software you like, but give enough detail for the authors to follow your steps.
5. Recommendations
Accept
Ready for copy editing.
Minor revision
Changes the editor can check without further review.
Major revision
The analysis or the conclusions need to change. After a first major revision, 
a second is offered only if the remaining problems can be put right from 
data the authors already hold.
Reject, resubmission 
invited
The topic suits the journal, but new field or laboratory work is needed 
before the paper can reach a sound conclusion.
Reject
Out of scope, or not capable of repair.

--- page 2 of 2 ---
6. Tone
Many of our authors are practitioners, and some are writing their first paper. Be direct about faults and 
say what would put them right. Criticize the work and not the people. If part of a paper is good, say 
which part.
```

## S0\_README.txt

[Open the file](inputs/S0_README.txt) · text, 1 KB

```
JIF-2025-041 revision 1: supplementary files
J. Stone, 2 March 2026

S1_harvest_trees.csv    44 koa harvested June to August 2023
S2_stands_plots.xlsx    stands, plots, increment cores (own README sheet)
S3_tree_inventory.csv   all koa stems recorded in 40 plots, May to August 2024
S4_analysis.R           R script for Tables 1 to 5 and the figures

S1 columns
  site, origin          harvest site (A, B, C); planted or natural stand
  dbh_cm, ht_m          diameter at 1.3 m over bark; felled length
  fresh_*_kg            fresh mass of component, weighed in the field
  dm_*                  dry mass / fresh mass of the subsample
  agb_dry_kg            sum of fresh mass x dry ratio over the three components
  used_in_fit           1 = in Equation 1, 0 = removed at revision

S3 columns
  plot_id               stand and plot, e.g. N1-2
  tree_no, stem         tree number in plot; B = second stem forked below 1.3 m
  azimuth_deg, dist_m   bearing and taped distance from plot center
  dbh_cm, ht_m          as above; height on a subsample only
  status                L live, D standing dead
  notes                 crew remarks

Missing values are blank.
```

## S1\_harvest\_trees.csv

[Open the file](inputs/S1_harvest_trees.csv) · CSV table, 4 KB

| tree\_id | site | origin | harvest\_date | dbh\_cm | ht\_m | fresh\_stem\_kg | fresh\_branch\_kg | fresh\_phyllode\_kg | dm\_stem | dm\_branch | dm\_phyllode | agb\_dry\_kg | used\_in\_fit | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KH01 | C | planted | 2023-06-05 | 41.8 | 22.3 | 787.8 | 414.1 | 77.5 | 0.546 | 0.491 | 0.411 | 665.3 | 0 | Weighed in 11 sections, crane scale zeroed between lifts. Bole sound. |
| KH02 | B | natural | 2023-06-07 | 21.2 | 15.9 | 243.7 | 86.3 | 34.7 | 0.511 | 0.53 | 0.392 | 183.9 | 1 |   |
| KH03 | A | planted | 2023-06-08 | 17.8 | 16.8 | 204.0 | 49.8 | 31.8 | 0.552 | 0.542 | 0.384 | 151.8 | 1 |   |
| KH04 | A | planted | 2023-06-09 | 4.3 | 5.9 | 5.12 | 1.33 | 1.98 | 0.561 | 0.55 | 0.369 | 4.33 | 1 | forked 2.1 m |
| KH05 | A | planted | 2023-06-12 | 4.2 | 6.2 | 4.0 | 1.05 | 1.58 | 0.535 | 0.495 | 0.37 | 3.24 | 1 |   |
| KH06 | A | planted | 2023-06-13 | 23.7 | 18.0 | 345.8 | 121.3 | 42.5 | 0.499 | 0.471 | 0.394 | 246.4 | 1 |   |
| KH07 | C | natural | 2023-06-14 | 16.8 | 15.5 | 135.1 | 54.1 | 25.7 | 0.551 | 0.487 | 0.363 | 110.1 | 1 |   |
| KH08 | A | natural | 2023-06-20 | 49.3 | 24.4 | 1174.2 | 614.1 | 85.1 | 0.524 | 0.484 | 0.345 | 941.9 | 0 | Weighed in 16 sections, crane scale zeroed between lifts. Bole sound to pith. |
| KH09 | A | planted | 2023-06-20 | 29.3 | 20.0 | 762.9 | 312.2 | 89.9 | 0.552 | 0.503 | 0.37 | 611.4 | 1 |   |
| KH10 | C | planted | 2023-06-21 | 4.2 | 6.5 | 3.66 | 1.26 | 1.46 | 0.531 | 0.468 | 0.375 | 3.08 | 1 | slight lean |
| KH11 | C | natural | 2023-06-21 | 11.5 | 12.3 | 70.9 | 18.9 | 15.8 | 0.526 | 0.515 | 0.401 | 53.4 | 1 |   |
| KH12 | B | natural | 2023-06-22 | 3.2 | 5.4 | 3.23 | 1.33 | 1.31 | 0.529 | 0.467 | 0.39 | 2.84 | 1 |   |
| KH13 | A | planted | 2023-06-22 | 17.2 | 15.2 | 156.4 | 68.3 | 32.5 | 0.525 | 0.517 | 0.376 | 129.6 | 1 |   |
| KH14 | A | natural | 2023-06-22 | 21.4 | 17.9 | 325.3 | 124.7 | 43.3 | 0.497 | 0.483 | 0.39 | 238.8 | 1 |   |
| KH15 | C | planted | 2023-06-23 | 23.0 | 18.2 | 345.9 | 119.7 | 46.6 | 0.543 | 0.55 | 0.359 | 270.4 | 1 |   |
| KH16 | C | planted | 2023-06-26 | 33.6 | 20.6 | 844.4 | 352.8 | 106.5 | 0.554 | 0.522 | 0.389 | 693.4 | 1 |   |
| KH17 | B | natural | 2023-06-27 | 7.5 | 9.5 | 28.0 | 10.1 | 8.4 | 0.547 | 0.514 | 0.411 | 24.0 | 1 |   |
| KH18 | A | planted | 2023-06-28 | 22.8 | 18.1 | 193.2 | 65.8 | 27.8 | 0.525 | 0.507 | 0.372 | 145.1 | 1 | some phyllode loss, psyllids |
| KH19 | C | natural | 2023-06-30 | 12.9 | 12.4 | 46.5 | 14.0 | 10.6 | 0.508 | 0.522 | 0.37 | 34.9 | 1 |   |
| KH20 | A | planted | 2023-06-30 | 11.8 | 12.6 | 71.9 | 24.5 | 17.6 | 0.526 | 0.496 | 0.375 | 56.6 | 1 |   |
| KH21 | A | planted | 2023-07-03 | 17.7 | 14.2 | 126.2 | 46.2 | 19.0 | 0.539 | 0.474 | 0.371 | 97.0 | 1 |   |
| KH22 | A | planted | 2023-07-04 | 8.4 | 9.8 | 31.8 | 9.1 | 10.1 | 0.54 | 0.492 | 0.347 | 25.2 | 1 |   |
| KH23 | A | planted | 2023-07-04 | 21.0 | 16.4 | 314.7 | 125.4 | 47.0 | 0.55 | 0.55 | 0.401 | 260.9 | 1 |   |
| KH24 | A | natural | 2023-07-06 | 13.9 | 15.2 | 82.1 | 32.7 | 19.2 | 0.512 | 0.5 | 0.354 | 65.2 | 1 |   |
| KH25 | A | natural | 2023-07-06 | 11.4 | 11.9 | 35.9 | 12.9 | 10.1 | 0.539 | 0.504 | 0.355 | 29.4 | 1 |   |
| KH26 | C | natural | 2023-07-10 | 22.8 | 17.3 | 417.4 | 124.4 | 60.7 | 0.525 | 0.46 | 0.381 | 299.5 | 1 |   |
| KH27 | A | natural | 2023-07-10 | 20.5 | 17.6 | 189.7 | 77.4 | 32.8 | 0.527 | 0.517 | 0.404 | 153.2 | 1 | forked 3.4 m |
| KH28 | A | planted | 2023-07-14 | 19.4 | 16.0 | 243.6 | 89.9 | 35.6 | 0.505 | 0.494 | 0.381 | 181.0 | 1 |   |
| KH29 | A | natural | 2023-07-21 | 18.3 | 16.2 | 174.1 | 56.0 | 25.5 | 0.538 | 0.511 | 0.376 | 131.9 | 1 |   |
| KH30 | B | natural | 2023-07-24 | 5.5 | 7.8 | 10.58 | 3.67 | 3.63 | 0.53 | 0.491 | 0.389 | 8.82 | 1 |   |
| KH31 | A | natural | 2023-07-25 | 14.9 | 15.1 | 139.5 | 38.0 | 27.2 | 0.546 | 0.464 | 0.391 | 104.4 | 1 |   |
| KH32 | A | natural | 2023-08-01 | 16.5 | 14.9 | 113.2 | 43.2 | 22.1 | 0.554 | 0.504 | 0.392 | 93.1 | 1 |   |
| KH33 | A | planted | 2023-08-02 | 21.1 | 15.8 | 281.6 | 118.5 | 45.1 | 0.542 | 0.486 | 0.416 | 229.0 | 1 |   |
| KH34 | C | natural | 2023-08-02 | 7.6 | 8.6 | 25.4 | 9.7 | 8.1 | 0.521 | 0.482 | 0.375 | 20.9 | 1 | re-tagged |
| KH35 | C | planted | 2023-08-03 | 9.0 | 10.6 | 36.1 | 15.0 | 12.2 | 0.575 | 0.48 | 0.393 | 32.8 | 1 |   |
| KH36 | A | planted | 2023-08-04 | 22.1 | 17.9 | 480.7 | 184.7 | 65.0 | 0.514 | 0.482 | 0.416 | 363.1 | 1 |   |
| KH37 | C | natural | 2023-08-08 | 3.6 | 5.6 | 2.08 | 0.87 | 0.78 | 0.524 | 0.518 | 0.417 | 1.87 | 1 |   |
| KH38 | B | natural | 2023-08-08 | 25.9 | 17.7 | 279.9 | 125.8 | 36.0 | 0.538 | 0.55 | 0.37 | 233.1 | 1 |   |
| KH39 | B | natural | 2023-08-08 | 4.2 | 6.1 | 2.75 | 0.82 | 0.94 | 0.562 | 0.513 | 0.425 | 2.37 | 1 |   |
| KH40 | C | planted | 2023-08-09 | 32.4 | 21.3 | 446.2 | 258.7 | 57.9 | 0.495 | 0.496 | 0.367 | 370.4 | 1 |   |
| KH41 | A | planted | 2023-08-15 | 13.3 | 12.5 | 89.5 | 29.4 | 20.0 | 0.541 | 0.486 | 0.364 | 70.0 | 1 |   |
| KH42 | B | natural | 2023-08-16 | 6.3 | 7.4 | 10.34 | 3.14 | 3.98 | 0.527 | 0.508 | 0.345 | 8.42 | 1 |   |
| KH43 | A | planted | 2023-08-17 | 22.0 | 17.6 | 388.0 | 149.5 | 53.9 | 0.544 | 0.495 | 0.409 | 307.1 | 1 |   |
| KH44 | B | natural | 2023-08-18 | 8.6 | 11.3 | 29.7 | 10.4 | 9.7 | 0.547 | 0.484 | 0.371 | 24.9 | 1 |   |

## S2\_stands\_plots.xlsx

[Open the file](inputs/S2_stands_plots.xlsx) · Excel workbook, 10 KB

**Sheet: README**

- Table S2. Stand and plot descriptors, JIF-2025-041 (revision 1)
- Sheets: Stands, Plots, Cores
- age\_yr: planted stands = 2024 minus planting year; natural stands = mean ring count, from Cores sheet, rounded to whole years
- rain\_mm: mean annual rainfall at stand centre, Rainfall Atlas of Hawaii
- slope\_deg: plot slope by clinometer, mean of upslope and downslope readings
- easting, northing: plot centre, UTM zone 5N, WGS84, handheld GNSS, nominal accuracy 4 m
- All plots measured May to August 2024. Crew lead E. Jackson.
- site\_history: compiled from landowner files and interviews

**Sheet: Stands**

| stand | origin | age\_yr | elev\_m | rain\_mm | stand\_area\_ha | n\_plots | site\_history |
|---|---|---|---|---|---|---|---|
| P1 | planted | 29 | 1430 | 2350 | 6.2 | 4 | Planted Mar 1995 at 3 x 3 m after herbicide strip. Planting invoice on file. |
| P2 | planted | 23 | 1650 | 1950 | 9.5 | 4 | Planted Nov 2001 at 3 x 3 m. Kikuyu grass sprayed twice in first year. |
| P3 | planted | 26 | 1520 | 2150 | 4.8 | 4 | Planted Feb 1998 at 3 x 3 m. |
| P4 | planted | 18 | 1280 | 2600 | 7.1 | 4 | Planted Apr 2006 at 2.7 x 2.7 m. Gaps replanted Jan 2007. |
| P5 | planted | 14 | 1590 | 2050 | 11.3 | 4 | Planted Jan 2010 at 2.5 x 2.5 m. No thinning. |
| N1 | natural | 20 | 1240 | 2700 | 8.4 | 4 | Cattle out Dec 1994, disk-scarified Aug 1995. Ranch photo point dated Mar 1997 shows continuous koa thicket 1-2 m tall. |
| N2 | natural | 17 | 1390 | 2400 | 5.6 | 4 | Fenced 1998. Blade-scarified Feb 1999; seedling count Dec 1999 = 6,200 koa/ha. |
| N3 | natural | 18 | 1160 | 2900 | 12 | 4 | Stock run down gradually through the 1990s, no date for last cattle. No scarification record. Scattered old koa in the paddock before closure. |
| N4 | natural | 15 | 1480 | 2250 | 6.9 | 4 | Cost-share contract: cattle removed Nov 2002, dozer-scarified Apr 2003, koa seedling stocking certified Jun 2004. |
| N5 | natural | 14 | 1310 | 2500 | 7.7 | 4 | Regenerated under a former lease. Lease file not located. |

**Sheet: Plots**

| plot\_id | stand | elev\_m | slope\_deg | easting | northing | date\_measured |
|---|---|---|---|---|---|---|
| P1-1 | P1 | 1433 | 6 | 251273 | 2207713 | 2024-05-24 |
| P1-2 | P1 | 1433 | 10 | 251279 | 2207809 | 2024-05-28 |
| P1-3 | P1 | 1425 | 4 | 251391 | 2207648 | 2024-05-29 |
| P1-4 | P1 | 1420 | 8 | 251371 | 2207723 | 2024-05-30 |
| P2-1 | P2 | 1647 | 13 | 258772 | 2209816 | 2024-05-13 |
| P2-2 | P2 | 1647 | 7 | 258865 | 2209829 | 2024-05-15 |
| P2-3 | P2 | 1655 | 11 | 258794 | 2209883 | 2024-05-16 |
| P2-4 | P2 | 1650 | 9 | 258778 | 2209741 | 2024-05-17 |
| P3-1 | P3 | 1531 | 8 | 256843 | 2207046 | 2024-06-26 |
| P3-2 | P3 | 1537 | 2 | 256811 | 2207180 | 2024-06-28 |
| P3-3 | P3 | 1502 | 4 | 256738 | 2207082 | 2024-07-03 |
| P3-4 | P3 | 1532 | 6 | 256918 | 2207201 | 2024-07-05 |
| P4-1 | P4 | 1292 | 13 | 259984 | 2205769 | 2024-05-31 |
| P4-2 | P4 | 1285 | 9 | 259911 | 2205791 | 2024-06-04 |
| P4-3 | P4 | 1290 | 11 | 259889 | 2205943 | 2024-06-05 |
| P4-4 | P4 | 1285 | 15 | 259865 | 2205841 | 2024-06-07 |
| P5-1 | P5 | 1591 | 12 | 261317 | 2200972 | 2024-07-30 |
| P5-2 | P5 | 1591 | 8 | 261446 | 2201005 | 2024-07-31 |
| P5-3 | P5 | 1607 | 6 | 261372 | 2200884 | 2024-08-01 |
| P5-4 | P5 | 1580 | 10 | 261475 | 2200905 | 2024-08-02 |
| N1-1 | N1 | 1242 | 22 | 255188 | 2205561 | 2024-07-11 |
| N1-2 | N1 | 1245 | 20 | 255262 | 2205542 | 2024-07-12 |
| N1-3 | N1 | 1229 | 24 | 255172 | 2205475 | 2024-07-22 |
| N1-4 | N1 | 1258 | 18 | 255272 | 2205461 | 2024-07-24 |
| N2-1 | N2 | 1392 | 27 | 248490 | 2205153 | 2024-08-05 |
| N2-2 | N2 | 1393 | 23 | 248461 | 2205239 | 2024-08-06 |
| N2-3 | N2 | 1387 | 29 | 248592 | 2205149 | 2024-08-13 |
| N2-4 | N2 | 1396 | 25 | 248526 | 2205227 | 2024-08-14 |
| N3-1 | N3 | 1151 | 18 | 257260 | 2211641 | 2024-08-15 |
| N3-2 | N3 | 1155 | 20 | 257329 | 2211646 | 2024-08-21 |
| N3-3 | N3 | 1162 | 16 | 257308 | 2211752 | 2024-08-22 |
| N3-4 | N3 | 1154 | 14 | 257275 | 2211701 | 2024-08-23 |
| N4-1 | N4 | 1488 | 21 | 254866 | 2209302 | 2024-05-20 |
| N4-2 | N4 | 1483 | 27 | 254984 | 2209306 | 2024-05-21 |
| N4-3 | N4 | 1471 | 25 | 254881 | 2209392 | 2024-05-22 |
| N4-4 | N4 | 1475 | 23 | 254960 | 2209418 | 2024-05-23 |
| N5-1 | N5 | 1318 | 20 | 258077 | 2196327 | 2024-06-10 |
| N5-2 | N5 | 1311 | 22 | 257966 | 2196307 | 2024-06-13 |
| N5-3 | N5 | 1303 | 18 | 258046 | 2196214 | 2024-06-17 |
| N5-4 | N5 | 1325 | 16 | 258133 | 2196362 | 2024-06-20 |

**Sheet: Cores**

| stand | core | dbh\_cm | rings\_obs1 | rings\_obs2 |
|---|---|---|---|---|
| N1 | 1 | 31 | 20 | 21 |
| N1 | 2 | 33.3 | 21 | 22 |
| N1 | 3 | 36.4 | 18 | 18 |
| N1 | 4 | 34.7 | 21 | 20 |
| N1 | 5 | 29.3 | 19 | 18 |
| N2 | 1 | 24.7 | 16 | 17 |
| N2 | 2 | 25.7 | 18 | 18 |
| N2 | 3 | 26.2 | 16 | 16 |
| N2 | 4 | 25.8 | 17 | 18 |
| N2 | 5 | 23.4 | 17 | 17 |
| N3 | 1 | 30.2 | 18 | 19 |
| N3 | 2 | 31.8 | 20 | 20 |
| N3 | 3 | 35.3 | 18 | 18 |
| N3 | 4 | 32.5 | 16 | 15 |
| N3 | 5 | 28 | 19 | 19 |
| N4 | 1 | 23.7 | 16 | 17 |
| N4 | 2 | 24.4 | 13 | 13 |
| N4 | 3 | 26.2 | 16 | 17 |
| N4 | 4 | 25.6 | 13 | 13 |
| N4 | 5 | 22.6 | 15 | 14 |
| N5 | 1 | 19.5 | 15 | 14 |
| N5 | 2 | 20.5 | 14 | 13 |
| N5 | 3 | 21.4 | 16 | 16 |
| N5 | 4 | 20.8 | 16 | 15 |
| N5 | 5 | 18.9 | 12 | 11 |

## S3\_tree\_inventory.csv

[Open the file](inputs/S3_tree_inventory.csv) · CSV table, 45 KB

| plot\_id | tree\_no | stem | azimuth\_deg | dist\_m | dbh\_cm | ht\_m | status | notes |
|---|---|---|---|---|---|---|---|---|
| N1-1 | 1 | A | 11 | 3.1 | 34.4 |   | L |   |
| N1-1 | 2 | A | 22 | 9.0 | 21.8 |   | L |   |
| N1-1 | 3 | A | 25 | 2.9 | 20.5 |   | L |   |
| N1-1 | 4 | A | 33 | 3.3 | 20.8 |   | L |   |
| N1-1 | 5 | A | 48 | 5.9 | 19.1 |   | L |   |
| N1-1 | 6 | A | 57 | 2.3 | 9.8 |   | L |   |
| N1-1 | 7 | A | 78 | 10.1 | 28.2 | 19.7 | L |   |
| N1-1 | 8 | A | 82 | 4.0 | 28.4 |   | L |   |
| N1-1 | 9 | A | 84 | 9.4 | 13.5 |   | L |   |
| N1-1 | 10 | A | 105 | 4.4 | 30.3 |   | L |   |
| N1-1 | 11 | A | 112 | 11.2 | 17.1 |   | L |   |
| N1-1 | 12 | A | 120 | 10.0 | 22.8 | 14.4 | L |   |
| N1-1 | 13 | A | 123 | 6.9 | 22.9 |   | L |   |
| N1-1 | 14 | A | 126 | 11.2 | 24.4 |   | L |   |
| N1-1 | 15 | A | 146 | 4.3 | 8.1 |   | D |   |
| N1-1 | 16 | A | 148 | 4.7 | 6.3 |   | L |   |
| N1-1 | 17 | A | 152 | 8.1 | 29.4 |   | L |   |
| N1-1 | 18 | A | 157 | 4.5 | 14.3 |   | L |   |
| N1-1 | 19 | A | 172 | 9.2 | 21.7 |   | L |   |
| N1-1 | 20 | A | 199 | 9.5 | 17.6 |   | L |   |
| N1-1 | 21 | A | 202 | 1.1 | 4.8 | 6.6 | L |   |
| N1-1 | 22 | A | 212 | 1.4 | 5.5 | 7.4 | L |   |
| N1-1 | 23 | A | 213 | 10.2 | 23.9 |   | L |   |
| N1-1 | 24 | A | 218 | 3.9 | 6.2 | 7.1 | L |   |
| N1-1 | 25 | A | 233 | 10.3 | 29.3 |   | L |   |
| N1-1 | 26 | A | 242 | 8.9 | 24.9 |   | L |   |
| N1-1 | 27 | A | 251 | 1.6 | 12.5 |   | L |   |
| N1-1 | 28 | A | 251 | 10.0 | 24.9 |   | L |   |
| N1-1 | 29 | A | 264 | 1.9 | 32.4 |   | L |   |
| N1-1 | 30 | A | 264 | 8.0 | 14.0 |   | D |   |
| N1-1 | 31 | A | 277 | 11.2 | 28.8 | 19.6 | L |   |
| N1-1 | 32 | A | 296 | 11.1 | 10.6 |   | L |   |
| N1-1 | 33 | A | 299 | 4.1 | 2.0 | 3.7 | L |   |
| N1-1 | 34 | A | 306 | 8.3 | 17.2 |   | L | crown one-sided |
| N1-1 | 35 | A | 306 | 4.5 | 12.6 |   | L |   |
| N1-1 | 36 | A | 313 | 4.9 | 6.4 |   | D |   |
| N1-1 | 37 | A | 318 | 10.3 | 29.7 |   | L |   |
| N1-1 | 38 | A | 321 | 9.3 | 22.5 |   | L |   |
| N1-1 | 38 | B | 321 | 9.3 | 16.5 |   | L |   |
| N1-1 | 39 | A | 345 | 9.6 | 19.2 |   | L |   |
| N1-1 | 39 | B | 345 | 9.6 | 18.6 |   | L |   |
| N1-2 | 1 | A | 18 | 2.3 | 3.3 | 5.2 | L |   |
| N1-2 | 2 | A | 19 | 7.3 | 25.5 | 21.5 | L |   |
| N1-2 | 3 | A | 22 | 6.6 | 21.7 |   | L |   |
| N1-2 | 4 | A | 30 | 8.2 | 23.6 |   | L |   |
| N1-2 | 5 | A | 32 | 4.4 | 30.8 | 20.1 | L |   |
| N1-2 | 6 | A | 34 | 4.9 | 5.1 |   | L |   |
| N1-2 | 7 | A | 38 | 1.4 | 7.7 |   | D |   |
| N1-2 | 8 | A | 63 | 8.6 | 17.9 | 13.9 | L |   |
| N1-2 | 9 | A | 68 | 6.5 | 17.0 |   | L |   |
| N1-2 | 10 | A | 77 | 1.6 | 10.1 |   | D |   |
| N1-2 | 11 | A | 83 | 11.1 | 21.8 |   | L |   |
| N1-2 | 12 | A | 85 | 2.8 | 36.4 |   | L |   |
| N1-2 | 13 | A | 97 | 5.5 | 20.9 |   | L |   |
| N1-2 | 14 | A | 98 | 10.8 | 27.9 |   | L |   |
| N1-2 | 15 | A | 133 | 6.8 | 33.3 |   | L |   |
| N1-2 | 16 | A | 136 | 9.2 | 88.4 | 18.9 | L | fence wire grown into bole at 1 m |
| N1-2 | 17 | A | 152 | 2.9 | 2.6 | 4.0 | L |   |
| N1-2 | 18 | A | 168 | 2.7 | 31.0 | 22.4 | L |   |

… (1,580 more rows in the original file)

## S4\_analysis.R

[Open the file](inputs/S4_analysis.R) · R code, 3 KB

```
# JIF-2025-041  revision 1
# Koa carbon, planted vs natural stands
# Reproduces Tables 1-5. R 4.3.2
# last edit 2026-02-24 JS

library(readxl)
library(dplyr)
library(lme4)

harv   <- read.csv("S1_harvest_trees.csv")
stands <- read_excel("S2_stands_plots.xlsx", sheet = "Stands")
plots  <- read_excel("S2_stands_plots.xlsx", sheet = "Plots")
trees  <- read.csv("S3_tree_inventory.csv")

# ---- 1. biomass equation -------------------------------------------------
# two trees dropped after first review (used_in_fit = 0)
fitdat <- subset(harv, used_in_fit == 1)
m1  <- lm(log10(agb_dry_kg) ~ log10(dbh_cm), data = fitdat)
summary(m1)

b0  <- coef(m1)[[1]]
b1  <- coef(m1)[[2]]
see <- summary(m1)$sigma
CF  <- exp(see^2 / 2)          # correction factor added in R1
round(c(b0 = b0, b1 = b1, see = see, CF = CF), 4)

agb_kg <- function(d) CF * 10^(b0 + b1 * log10(d))

# ---- 2. tree to plot -----------------------------------------------------
plot_area_ha <- pi * 11.28^2 / 10000     # 0.04 ha

live <- trees %>%
  filter(status == "L") %>%
  mutate(agb = agb_kg(dbh_cm),
         ba  = pi * (dbh_cm / 200)^2)

pl <- live %>%
  group_by(plot_id) %>%
  summarise(stems_ha = n() / plot_area_ha,
            ba_ha    = sum(ba) / plot_area_ha,
            dbh_mean = mean(dbh_cm),
            agb_Mg   = sum(agb) / 1000 / plot_area_ha) %>%
  mutate(agc_Mg = agb_Mg * 0.47) %>%     # was 0.50 in first submission
  left_join(select(plots, plot_id, stand, elev_m, slope_deg), by = "plot_id") %>%
  left_join(select(stands, stand, origin, age_yr, rain_mm), by = "stand") %>%
  mutate(rate = agc_Mg / age_yr)

# ---- 3. stand table (Tables 1 and 3) -------------------------------------
pl %>%
  group_by(origin, stand) %>%
  summarise(across(c(age_yr, stems_ha, ba_ha, dbh_mean, agc_Mg, rate), mean),
            sd_rate = sd(rate))

# ---- 4. origin effect (Table 4) ------------------------------------------
pl$origin <- factor(pl$origin, levels = c("planted", "natural"))
summary(lm(agc_Mg ~ origin, data = pl))
m2 <- lm(rate ~ origin, data = pl)
m3 <- lm(rate ~ origin + elev_m + rain_mm, data = pl)
summary(m2); summary(m3)
anova(m2, m3)

# reviewer 1 asked for this
m4 <- lmer(rate ~ origin + (1 | stand), data = pl)
VarCorr(m4)      # stand variance = 0, boundary (singular) fit -> keep m2

# ---- 5. rates for Table 5 ------------------------------------------------
pl %>%
  group_by(origin) %>%
  summarise(n = n(), mean = mean(rate), se = sd(rate) / sqrt(n())) %>%
  mutate(co2e = mean * 44 / 12)

# ---- figures -------------------------------------------------------------
plot(agb_dry_kg ~ dbh_cm, data = fitdat, log = "xy",
     xlab = "DBH (cm)", ylab = "AGB (kg)")
curve(agb_kg(x), add = TRUE)
plot(agc_Mg ~ age_yr, data = pl, pch = ifelse(pl$origin == "natural", 19, 1))
boxplot(rate ~ origin, data = pl)
```
