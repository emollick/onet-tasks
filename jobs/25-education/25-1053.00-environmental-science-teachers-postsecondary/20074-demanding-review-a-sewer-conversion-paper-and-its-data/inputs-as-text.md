# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## README\_deposit.txt

[Open the file](inputs/README_deposit.txt) · text, 1 KB

```
DATA DEPOSIT FOR SW-2026-118.R1
Version 2, 6 November 2026

water_quality.csv   Monthly canal and bay chemistry, January 2021 to December 2025, 1,069 rows
  date            sampling date
  time_est        time bottle was filled, Eastern Standard Time all year
  basin, station  PB = Palmer Branch, SC = Sabal Creek, IS = Ives Slough, GR = Gratton Run, BB = bay reference
  salinity        practical salinity
  temp_c, do_mgl  water temperature (deg C), dissolved oxygen (mg/L)
  nh4_n, nox_n, tkn, tn   mg N/L.  tn = tkn + nox_n
  tp              mg P/L
  tp_qual         U = not detected, value shown is the method detection limit
                  I = between the method detection limit and the practical quantitation limit
                  blank = no qualifier
  excluded_r1     1 = left out of the analysis in the revised manuscript
  Eleven samples are missing (no access, broken bottle). See field_log.xlsx.
  BB-1 is not used in the analysis.

discharge_rain.csv  Monthly mean discharge at structure PB-S1 (m3/s) and rainfall total (inches)
isotopes.csv        Nitrate isotopes at PB-1 and PB-2, per mil
sucralose.csv       Quarterly sucralose, ng/L, one station per basin
field_log.xlsx      Crew notes, one row per basin per round. Crew initials only.
analysis.R          Script for Table 2, the mixing model and the loads
```

## SW-2026-118\_R1\_manuscript.pdf

[Open the file](inputs/SW-2026-118_R1_manuscript.pdf) · PDF, 313 KB

```
--- page 1 of 8 ---
Septic-to-sewer conversion cuts nitrogen delivery from an urban 
canal basin to Biscayne Bay: a five-year before–after–control–
impact study
Manuscript SW-2026-118.R1. Research article. Revised version received 9 November 2026. Author 
names, affiliations and acknowledgements removed for double-anonymous review.
Abstract
Septic systems on the shallow karst of southeast Florida are a suspected source of nitrogen to Biscayne 
Bay, but the benefit of replacing them with sewers has rarely been measured in the field. We monitored 
four urban canal basins monthly for five years (2021–2025) around the June 2023 conversion of the 
Palmer Branch basin, where 3,100 residential parcels were moved from septic systems to central sewer. 
Three basins that remain on septic systems served as controls. In a before–after–control–impact (BACI) 
analysis of 1,001 samples from 17 stations, conversion lowered total nitrogen (TN) by 39% (95% CI 35 to 
43%, P < 0.001) and total phosphorus (TP) by 39% (P < 0.001). The response was immediate. Nitrate 
isotopes show that the wastewater share of canal nitrate fell from 86% to 49%. Annual TN load to the bay 
fell by 50 t N. Scaled to the 120,000 septic systems in the county, full conversion would keep about 1,900 
t N per year out of coastal waters. Septic-to-sewer conversion is a fast and effective way to restore 
nutrient-impaired subtropical estuaries.
Keywords: wastewater; onsite treatment; BACI; nitrogen load; nitrate isotopes; Biscayne Bay; canals
1. Introduction
Biscayne Bay is a shallow, clear-water lagoon on the southeast coast of Florida whose seagrass meadows 
depend on low nutrient supply. Freshwater reaches the bay mainly through a network of managed canals, 
and the canals carry most of the land-derived nitrogen (Caccia and Boyer 2005, 2007). Chlorophyll a has 
been increasing in parts of the bay, most clearly near canal mouths and in the poorly flushed northern 
basins (Millette et al. 2019). Local governments have responded with commitments to reduce nutrient 
inputs, and replacing septic systems with central sewer is the most expensive of these.
The case for conversion rests on sound reasoning. A conventional septic system removes little nitrogen in 
the tank, and the drainfield relies on unsaturated soil to nitrify and partly denitrify the effluent (Lusk et al. 
2017). In southeast Florida the soil is thin, the underlying limestone is highly permeable, and in the wet 
season the water table can rise to the level of the drainfield. Effluent can then pass to groundwater with 
SW-2026-118.R1   Manuscript under review   Author details removed   1
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29

--- page 2 of 8 ---
limited treatment, and groundwater passes quickly to canals. Watershed nitrogen models therefore give 
septic systems a prominent place among sources to shallow estuaries (Valiela et al. 1997).
Field evidence that conversion improves water quality is much thinner. Most published studies compare 
septic and sewered areas at one time, which confounds sewering with housing age, density and soils. 
Before–after studies without a control cannot separate conversion from climate. The before–after–
control–impact (BACI) design deals with both problems by asking whether the difference between a 
treated system and its controls changes when the treatment is applied (Stewart-Oaten et al. 1986; 
Underwood 1994).
Here we report a five-year BACI study of the first basin-scale septic-to-sewer conversion to drain to 
northern Biscayne Bay. We asked (1) whether canal nitrogen and phosphorus concentrations fell after 
conversion relative to unconverted basins, (2) whether nitrate isotopes show a matching loss of 
wastewater nitrogen, and (3) how far the annual nitrogen load to the bay was reduced.
2. Methods
2.1 Study basins
The four study basins are drained by separate canals that discharge to the western shore of the bay (Figure 
1, Table 1). All are dominated by single-family housing built between 1948 and 1975. At the start of the 
study the residential parcels near the canals were served by septic systems in all four. The basins have the 
same climate, similar soils (urban land over Miami Limestone) and similar depth to water. Each canal has 
a gated salinity control structure operated by the water management district. Average household size in 
the area is 2.9 persons.
Table 1. Study basins and sampling stations.
Basin
Role
Area (km²)
Septic parcels, 
Jan 2021
Stations
Position relative 
to structure
Palmer Branch 
(PB)
Converted
86
3,480
5
PB-1, PB-2 
upstream; PB-3, 
PB-4, PB-5 
downstream
Sabal Creek (SC)
Control
58
2,650
4
all upstream
Ives Slough (IS)
Control
47
1,980
4
all upstream
Gratton Run (GR)
Control
71
3,120
4
all upstream
In Palmer Branch, new gravity mains and two lift stations were built from 2021 and placed in service in 
June 2023. By the end of the study 3,100 of 3,480 septic parcels had been connected and their tanks 
abandoned (Supplement, Table S2). We define Before as January 2021 to June 2023 (30 months) and 
SW-2026-118.R1   Manuscript under review   Author details removed   2
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54

--- page 3 of 8 ---
After as July 2023 to December 2025 (30 months). The control basins are not scheduled for sewer before 
2029. The control basins experienced no change in land use, sewering or drainage during the study.
Figure 1. Schematic of the four study canals, sampling stations and salinity control structures (not to 
scale). BB-1 is an open-bay reference station.
2.2 Sampling
Surface grab samples (0.3 m) were taken monthly at 17 canal stations, with one further sample at an open-
bay reference station (BB-1) that was not used in the analysis. Temperature, salinity and dissolved oxygen 
were read in situ with a calibrated sonde. Through June 2023 the Palmer Branch stations were visited 
within 2 h of predicted low water and the basins were sampled over several days. From July 2023 all 
basins were sampled on one morning by two crews following a fixed route (07:00 to 11:00), which 
removed time-of-day differences in dissolved oxygen. The control stations are upstream of their structures 
and are fresh at all times.
Discharge at structure PB-S1 was taken from the gate rating as a monthly mean, and rainfall from a gauge 
2 km west of PB-1. Sampling rounds in September 2021 and October 2022 followed several days of 
heavy rain. Eight Palmer Branch samples from these rounds with TN above 2.0 mg N L−1 were removed 
as outliers.
SW-2026-118.R1   Manuscript under review   Author details removed   3
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71

--- page 4 of 8 ---
2.3 Chemical analysis
Samples were filtered in the field for dissolved species, preserved with sulfuric acid where required, held 
on ice and analysed within holding times by laboratories certified under the National Environmental 
Laboratory Accreditation Program. Ammonium, nitrate plus nitrite (NOx), total Kjeldahl nitrogen (TKN) 
and TP were measured by automated colorimetry. TN is the sum of TKN and NOx. Quality control results 
are in the Supplement (Section S3). Values below the method detection limit (MDL) were set to half the 
MDL.
Nitrate nitrogen and oxygen isotopes were measured by the bacterial denitrifier method on 48 samples 
from PB-1 and PB-2, 24 collected Before and 24 After. Precision was 0.2‰ for δ15N and 0.5‰ for δ18O. 
Sucralose was measured quarterly at one station in each basin.
2.4 Statistical analysis
Concentrations were log-transformed. The conversion effect was estimated with a linear mixed model 
with fixed effects for period (Before, After), basin type (control, converted) and their interaction, and a 
random intercept for station to account for repeated measurement. The interaction is the BACI effect. We 
report it as a percentage change, 100(eβ − 1), with Wald 95% confidence intervals. Models were fitted in 
R with lme4 (Bates et al. 2015).
The wastewater share of nitrate, f, was found with a two-source mixing model, f = (δ15N − 3.0)/(12.0 − 
3.0), where +12.0‰ is the septic end-member and +3.0‰ the soil and fertilizer end-member (after Xue et 
al. 2009).
Annual TN load for each period was calculated as the mean TN concentration of the five Palmer Branch 
stations multiplied by the mean discharge at PB-S1 in that period. County-wide potential was estimated 
by multiplying the load reduction per connected parcel by 120,000, the approximate number of septic 
systems in the county.
3. Results
3.1 Nitrogen
Before conversion TN was higher in Palmer Branch (geometric mean 1.31 mg N L−1) than in the controls 
(0.98 mg N L−1). After conversion it fell to 0.83 mg N L−1 in Palmer Branch while the controls rose 
slightly to 1.01 mg N L−1 (Figure 2). The BACI effect was −39% (95% CI −43 to −35) (Table 2). 
Ammonium fell by 62% and NOx by 45%. The response was immediate. Mean TN in Palmer Branch in 
SW-2026-118.R1   Manuscript under review   Author details removed   4
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100

--- page 5 of 8 ---
the first six months after the mains entered service was 32% below the Before mean, and it stayed low for 
the rest of the study.
Table 2. Geometric means and BACI effects from the mixed model (n = 1,001 samples; 17 stations).
Analyte 
(mg/L)
PB Before
PB After
Control 
Before
Control 
After
BACI β (SE)
t
Change, % 
(95% CI)
TN
1.31
0.826
0.98
1.01
−0.494 
(0.032)
−15.4
−39 (−43, 
−35)
NH₄-N
0.313
0.151
0.125
0.157
−0.963 
(0.067)
−14.4
−62 (−67, 
−56)
NOx-N
0.423
0.215
0.309
0.284
−0.594 
(0.055)
−10.7
−45 (−50, 
−38)
TP
0.0103
0.00652
0.0122
0.0127
−0.494 
(0.061)
−8.1
−39 (−46, 
−31)
All interactions P < 0.001.
Figure 2. Monthly geometric mean TN in Palmer Branch and the control basins. The dashed line marks 
the end of June 2023.
The rise in the controls began in early 2024 and persisted. We take it as a regional increase in canal 
nitrogen that conversion prevented in Palmer Branch, and the BACI contrast credits it accordingly.
3.2 Phosphorus
TP in Palmer Branch fell from a geometric mean of 0.0103 to 0.0065 mg P L−1 and did not change in the 
controls (0.0122 and 0.0127 mg P L−1). The BACI effect was −39% (95% CI −46 to −31). Phosphorus 
limits phytoplankton and seagrass growth in much of the bay, so this co-benefit may matter more to the 
ecosystem than the nitrogen response.
3.3 Nitrate isotopes
Mean δ15N of nitrate in Palmer Branch fell from 10.7 ± 2.0‰ Before to 7.5 ± 1.8‰ After (t = 5.9, P < 
0.001; Figure 3). In the mixing model the wastewater share of nitrate fell from 86% to 49%. Mean δ18O 
SW-2026-118.R1   Manuscript under review   Author details removed   5
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117

--- page 6 of 8 ---
fell from 5.1‰ to 3.4‰. Sucralose results are in the data deposit but are not discussed, because this 
sweetener also enters canals from reclaimed-water irrigation and landfill leachate and is not specific to 
septic systems.
Figure 3. Nitrate δ¹⁵N at PB-1 and PB-2 Before and After conversion, with the end-members used in the 
mixing model.
3.4 Loads
Mean discharge at PB-S1 was 2.96 m³ s−1 Before and 2.62 m³ s−1 After. The TN load fell from 124.5 to 
74.8 t N yr−1, a reduction of 49.8 t N yr−1 or 40% (Figure 4). This is 16 kg N per connected parcel per 
year. Applied to the 120,000 septic systems in the county, the same rate gives a potential reduction of 
about 1,900 t N yr−1.
Figure 4. Annual TN load from Palmer Branch to the bay, Before and After conversion.
SW-2026-118.R1   Manuscript under review   Author details removed   6
118
119
120
121
122
123
124
125
126
127
128
129
130

--- page 7 of 8 ---
4. Discussion
Our results provide the first replicated field evidence that septic-to-sewer conversion sharply reduces 
nitrogen delivery to Biscayne Bay. A 39% reduction in TN is larger than most basin-scale management 
actions have achieved anywhere, and it was estimated with a narrow confidence interval from more than 
1,000 samples. Four lines of evidence agree: total nitrogen fell, phosphorus fell with it, isotopes show the 
wastewater signal fading, and the annual load dropped.
The speed of the response deserves emphasis. Managers often warn the public that legacy nitrogen in 
groundwater will delay recovery by years or decades. In Palmer Branch the full response appeared in the 
first sampling round after the mains were placed in service. We attribute this to the high transmissivity of 
the Biscayne aquifer, in which travel times from drainfield to canal are short.
The large ammonium response is consistent with a septic source. Where the water table rises into the 
drainfield, effluent ammonium is not nitrified and reaches the canal unchanged. Removing that source 
would be expected to lower ammonium first and most.
The isotope results identify the mechanism. Nitrate derived from human waste is enriched in 15N, and the 
Before values in Palmer Branch sit close to the septic end-member. The shift toward soil and fertilizer 
values after conversion is what would be expected if septic nitrate were removed and the remaining 
sources were left in place. Together with the BACI result this leaves little room for another explanation.
Phosphorus is strongly sorbed by carbonate rock, and it has often been assumed that septic phosphorus 
does not reach the bay. The TP response reported here suggests otherwise. Because much of Biscayne 
Bay is phosphorus limited, conversion programs designed around nitrogen may deliver a second and 
possibly larger benefit.
The county contains about 120,000 septic systems. If the per-parcel reduction measured here holds 
elsewhere, complete conversion would remove about 1,900 t N each year. We recommend that 
conversion be accelerated and that load-reduction credits for other canal basins be based on the 16 kg N 
per parcel per year reported in this study.
The study has limits. Samples were taken monthly and may miss short events. We did not measure 
submarine groundwater discharge, which could deliver further septic nitrogen directly to the bay. 
Monitoring will continue through 2028.
SW-2026-118.R1   Manuscript under review   Author details removed   7
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
154
155
156
157
158

--- page 8 of 8 ---
5. Conclusions
Converting 3,100 parcels from septic to sewer reduced TN in an urban canal by 39%, TP by 39% and the 
TN load to Biscayne Bay by 50 t N yr−1. The response was immediate and is supported by nitrate isotopes. 
Septic-to-sewer conversion should be the first choice for nutrient reduction in subtropical urban basins.
Data availability
All data and the analysis script are in the deposit that accompanies this submission.
References
Bates D, Mächler M, Bolker B, Walker S (2015) Fitting linear mixed-effects models using lme4. Journal 
of Statistical Software 67(1):1–48
Caccia VG, Boyer JN (2005) Spatial patterning of water quality in Biscayne Bay, Florida as a function of 
land use and water management. Marine Pollution Bulletin 50:1416–1429
Caccia VG, Boyer JN (2007) A nutrient loading budget for Biscayne Bay, Florida. Marine Pollution 
Bulletin 54:994–1008
Lusk MG, Toor GS, Yang YY, Mechtensimer S, De M, Obreza TA (2017) A review of the fate and 
transport of nitrogen, phosphorus, pathogens, and trace organic chemicals in septic systems. Critical 
Reviews in Environmental Science and Technology 47:455–541
Millette NC, Kelble C, Linhoss A, Ashby S, Visser L (2019) Using spatial variability in the rate of 
change of chlorophyll a to improve water quality management in a subtropical oligotrophic estuary. 
Estuaries and Coasts 42:1792–1803
Stewart-Oaten A, Murdoch WW, Parker KR (1986) Environmental impact assessment: 
“pseudoreplication” in time? Ecology 67:929–940
Underwood AJ (1994) On beyond BACI: sampling designs that might reliably detect environmental 
disturbances. Ecological Applications 4:3–15
Valiela I, Collins G, Kremer J, Lajtha K, Geist M, Seely B, Brawley J, Sham CH (1997) Nitrogen loading 
from coastal watersheds to receiving estuaries: new method and application. Ecological Applications 
7:358–380
Xue D, Botte J, De Baets B, Accoe F, Nestler A, Taylor P, Van Cleemput O, Berglund M, Boeckx P 
(2009) Present limitations and future prospects of stable isotope methods for nitrate source 
identification in surface- and groundwater. Water Research 43:1159–1170
SW-2026-118.R1   Manuscript under review   Author details removed   8
159
160
161
162
163
164
165
166
167
168
169
170
171
172
173
174
175
176
177
178
179
180
181
182
183
184
185
186
187
```

## SW-2026-118\_R1\_supplement.pdf

[Open the file](inputs/SW-2026-118_R1_supplement.pdf) · PDF, 152 KB

```
--- page 1 of 3 ---
Supplementary information
Septic-to-sewer conversion cuts nitrogen delivery from an urban canal basin to Biscayne Bay: a five-year 
before–after–control–impact study
S1. Stations
Table S1. Sampling stations.
Station
Distance from mouth 
(km)
Setting
Mean salinity, all 
dates
Mean TN, all dates 
(mg N/L)
PB-1
3.9
Footbridge, residential
0.4
1.29
PB-2
1.6
180 m above structure 
PB-S1
0.4
1.37
PB-3
1.1
300 m below PB-S1, 
bulkhead
9.4
1.08
PB-4
0.6
Street end, bulkhead
11.7
0.97
PB-5
0.2
Near mouth, marina 
edge
14.8
0.85
SC-1
5.2
Park
0.4
0.94
SC-2
4.0
Road culvert
0.4
0.98
SC-3
2.8
Residential
0.4
1.00
SC-4
1.5
Above structure
0.4
0.98
IS-1
4.6
Residential
0.4
0.90
IS-2
3.7
Road culvert
0.4
0.94
IS-3
2.5
School
0.4
0.96
IS-4
1.4
Pump station, gated
0.4
0.93
GR-1
5.5
Residential
0.4
0.94
GR-2
4.1
Road bridge
0.4
0.99
GR-3
3.6
Residential and vacant 
lot
0.4
1.42
GR-4
1.9
Above structure
0.4
1.38
BB-1
–
Open bay, 1.4 km 
offshore
32.3
0.25
Mean TN excludes the eight samples removed as outliers.
S2. Connection of parcels in Palmer Branch
The mains and lift stations were placed in service on 12 June 2023. Parcels on the streets used for 
commissioning were connected first. Each remaining owner received a notice to connect and had up to 365 
days, with extensions on hardship grounds. The utility recorded a parcel as connected when the lateral passed 
inspection and the tank was pumped out and abandoned. The cumulative count is from utility inspection 
records.
SW-2026-118.R1   Supplementary information   1

--- page 2 of 3 ---
Table S2. Cumulative parcels connected to sewer.
Date
Parcels connected (cumulative)
Share of 3,480 septic parcels
30 Jun 2023
262
8%
30 Sep 2023
497
14%
31 Dec 2023
821
24%
31 Mar 2024
1,178
34%
30 Jun 2024
1,534
44%
30 Sep 2024
1,869
54%
31 Dec 2024
2,171
62%
31 Mar 2025
2,441
70%
30 Jun 2025
2,679
77%
30 Sep 2025
2,906
84%
31 Dec 2025
3,100
89%
S3. Laboratory methods and quality control
The monitoring contract was re-let for the fiscal year starting 1 October 2023. Laboratory A analysed all 
nutrient samples collected through September 2023 and Laboratory B those collected from October 2023. Both 
laboratories hold NELAP certification for the methods used. Reporting units did not change.
Table S3. Methods and detection limits (mg/L).
Analyte
Method
Laboratory A MDL
Laboratory B MDL
Ammonium-N
EPA 350.1
0.008
0.006
NOx-N
EPA 353.2
0.004
0.004
TKN
EPA 351.2
0.08
0.07
TP
EPA 365.1 (A); EPA 365.1, 
low level (B)
0.020
0.002
In September 2023 splits from ten stations were sent to both laboratories (Table S4).
Table S4. Split samples, 12 September 2023 (mg/L).
Station
TN (A / B)
NH₄-N (A / B)
NOx-N (A / B)
TP (A / B)
PB-1
1.44 / 1.41
0.387 / 0.374
0.385 / 0.383
<0.020 / 0.0057
PB-2
1.56 / 1.60
0.464 / 0.465
0.366 / 0.361
<0.020 / 0.0035
PB-4
0.44 / 0.45
0.084 / 0.087
0.085 / 0.086
<0.020 / 0.0029
SC-1
0.83 / 0.81
0.120 / 0.125
0.219 / 0.220
<0.020 / 0.0059
SC-3
0.72 / 0.72
0.120 / 0.117
0.173 / 0.170
<0.020 / 0.0097
IS-2
0.86 / 0.84
0.119 / 0.121
0.246 / 0.246
0.022 / 0.0213
IS-4
0.91 / 0.92
0.140 / 0.143
0.207 / 0.198
0.021 / 0.0206
GR-1
0.77 / 0.75
0.112 / 0.112
0.257 / 0.249
<0.020 / 0.0119
GR-3
0.96 / 0.96
0.130 / 0.129
0.265 / 0.258
<0.020 / 0.0101
GR-4
0.82 / 0.80
0.118 / 0.114
0.224 / 0.225
<0.020 / 0.0076
Mean ratio B:A was 0.99 for TN, 1.00 for ammonium and 0.99 for NOx. No ratio was calculated for TP.
S4. Samples removed as outliers
Eight samples were removed at the request of a reviewer. They are kept in the deposited data and marked in 
the column excluded_r1.
SW-2026-118.R1   Supplementary information   2

--- page 3 of 3 ---
Table S5. Samples removed (mg/L).
Date
Station
TN
NH₄-N
NOx-N
Salinity
2021-09-14
PB-1
2.02
0.605
0.401
0.27
2021-09-14
PB-2
2.19
0.805
0.387
0.5
2021-09-14
PB-3
2.13
0.694
0.379
2.3
2022-10-04
PB-1
2.65
0.899
0.559
0.49
2022-10-04
PB-2
2.53
0.880
0.472
0.33
2022-10-04
PB-3
2.54
0.986
0.487
4.0
2022-10-04
PB-4
2.32
0.833
0.506
3.9
2022-10-04
PB-5
2.09
0.697
0.472
8.1
S5. Mixed model output for TN
Table S6. Fixed effects, log(TN) ~ period × type + (1 | station).
Term
Estimate
SE
t
(Intercept)
−0.019
0.049
−0.40
After
0.029
0.017
1.69
Converted
0.293
0.090
3.27
After × Converted
−0.494
0.032
−15.35
Random effects: station SD 0.163, residual SD 0.231. Observations 1,001, groups 17.
SW-2026-118.R1   Supplementary information   3
```

## analysis.R

[Open the file](inputs/analysis.R) · R code, 2 KB

```
# SW-2026-118.R1  analysis script
library(lme4)
wq <- read.csv("water_quality.csv", stringsAsFactors = FALSE)
wq$tp_qual[is.na(wq$tp_qual)] <- ""
wq$date   <- as.Date(wq$date)
wq$period <- factor(ifelse(wq$date < as.Date("2023-07-01"), "Before", "After"), levels = c("Before", "After"))
wq$type   <- factor(ifelse(wq$basin == "PB", "Converted", "Control"), levels = c("Control", "Converted"))
wq$tp     <- ifelse(wq$tp_qual == "U", wq$tp / 2, wq$tp)

d <- subset(wq, basin != "BB" & excluded_r1 == 0)

# Table 2
for (v in c("tn", "nh4_n", "nox_n", "tp")) {
  m  <- lmer(log(d[[v]]) ~ period * type + (1 | station), data = d)
  b  <- fixef(m)["periodAfter:typeConverted"]
  se <- sqrt(diag(as.matrix(vcov(m))))["periodAfter:typeConverted"]
  cat(v, round(100 * (exp(c(b, b - 1.96 * se, b + 1.96 * se)) - 1), 1), "\n")
}

# isotopes
iso <- read.csv("isotopes.csv")
iso$period <- ifelse(as.Date(iso$date) < as.Date("2023-07-01"), "Before", "After")
iso$f <- (iso$d15N_air - 3) / (12 - 3)
print(aggregate(cbind(d15N_air, f) ~ period, iso, mean))
print(t.test(d15N_air ~ period, iso))

# loads, t N / yr
q  <- read.csv("discharge_rain.csv")
q$period <- ifelse(q$month < "2023-07", "Before", "After")
cm <- tapply(d$tn[d$basin == "PB"], d$period[d$basin == "PB"], mean)
qm <- tapply(q$mean_discharge_m3s, q$period, mean)
load <- cm[c("Before", "After")] * qm[c("Before", "After")] * 31.536
print(load); print(load["Before"] - load["After"])
print(1000 * (load["Before"] - load["After"]) / 3100)            # kg per parcel
print(1000 * (load["Before"] - load["After"]) / 3100 * 120000 / 1000)  # county, t
```

## discharge\_rain.csv

[Open the file](inputs/discharge_rain.csv) · CSV table, 1 KB

| month | mean\_discharge\_m3s | rain\_in |
|---|---|---|
| 2021-01 | 2.25 | 1.59 |
| 2021-02 | 1.68 | 1.63 |
| 2021-03 | 1.77 | 2.64 |
| 2021-04 | 2.24 | 3.84 |
| 2021-05 | 3.78 | 8.46 |
| 2021-06 | 4.58 | 10.88 |
| 2021-07 | 4.06 | 6.49 |
| 2021-08 | 3.72 | 7.9 |
| 2021-09 | 5.17 | 12.5 |
| 2021-10 | 5.1 | 10.73 |
| 2021-11 | 3.3 | 3.58 |
| 2021-12 | 1.91 | 1.67 |
| 2022-01 | 1.61 | 1.59 |
| 2022-02 | 1.93 | 3.51 |
| 2022-03 | 2.32 | 3.06 |
| 2022-04 | 1.82 | 2.32 |
| 2022-05 | 2.62 | 6.47 |
| 2022-06 | 3.51 | 8.21 |
| 2022-07 | 3.89 | 6.6 |
| 2022-08 | 3.87 | 8.82 |
| 2022-09 | 5.04 | 13.49 |
| 2022-10 | 4.52 | 8.49 |
| 2022-11 | 3.05 | 3.42 |
| 2022-12 | 1.83 | 2.03 |
| 2023-01 | 1.61 | 1.99 |
| 2023-02 | 1.94 | 2.58 |
| 2023-03 | 1.64 | 1.72 |
| 2023-04 | 1.89 | 3.0 |
| 2023-05 | 2.48 | 4.62 |
| 2023-06 | 3.7 | 9.38 |
| 2023-07 | 3.45 | 5.0 |
| 2023-08 | 4.07 | 8.95 |
| 2023-09 | 4.3 | 9.51 |
| 2023-10 | 3.47 | 6.12 |
| 2023-11 | 2.15 | 2.39 |
| 2023-12 | 1.75 | 1.9 |
| 2024-01 | 1.49 | 1.1 |
| 2024-02 | 1.45 | 1.2 |
| 2024-03 | 1.63 | 2.2 |
| 2024-04 | 1.7 | 1.94 |
| 2024-05 | 2.61 | 6.32 |
| 2024-06 | 3.92 | 9.38 |
| 2024-07 | 3.11 | 3.35 |
| 2024-08 | 3.15 | 7.62 |
| 2024-09 | 3.43 | 5.83 |
| 2024-10 | 3.41 | 5.32 |
| 2024-11 | 2.39 | 2.51 |
| 2024-12 | 1.44 | 1.02 |
| 2025-01 | 1.58 | 1.22 |
| 2025-02 | 1.53 | 1.42 |
| 2025-03 | 1.65 | 2.38 |
| 2025-04 | 1.82 | 1.71 |
| 2025-05 | 2.42 | 5.11 |
| 2025-06 | 2.84 | 5.36 |
| 2025-07 | 2.7 | 4.57 |
| 2025-08 | 2.67 | 5.19 |
| 2025-09 | 4.02 | 9.93 |
| 2025-10 | 3.89 | 5.48 |
| 2025-11 | 2.66 | 4.1 |

… (1 more rows in the original file)

## field\_log.xlsx

[Open the file](inputs/field_log.xlsx) · Excel workbook, 16 KB

**Sheet: field\_log**

| entry | date | basin | first\_bottle | last\_bottle | crew | notes |
|---|---|---|---|---|---|---|
| 1 | 2021-01-14 | PB | 15:45 | 17:33 | AK/MO | Homeowner at PB-1 asked what we were doing, gave him the flyer. |
| 2 | 2021-01-15 | SC | 09:25 | 10:46 | MO/SB | Routine. |
| 3 | 2021-01-18 | GR | 08:48 | 10:50 | MO/RD | Routine. All bottles filled, on ice by 18:20. |
| 4 | 2021-01-18 | IS | 12:00 | 14:06 | RD/LT | DO probe slow to settle at IS-4, read twice. |
| 5 | 2021-02-10 | PB | 13:34 | 14:58 | LT/AK | Routine. PB-5 not sampled, access blocked. |
| 6 | 2021-02-11 | SC | 09:09 | 10:42 | SB/JV | Routine. |
| 7 | 2021-02-12 | IS | 12:08 | 13:37 | AK/LT | Duplicate taken at IS-2. |
| 8 | 2021-02-15 | GR | 09:17 | 11:15 | JV/RD | Two manatees near GR-3, waited 10 min. |
| 9 | 2021-03-11 | PB | 13:12 | 15:03 | RD/JV | Waited on tide at PB-3, sampled just before low water. |
| 10 | 2021-03-12 | SC | 09:05 | 10:42 | JV/RD | Field blank at SC-1. |
| 11 | 2021-03-15 | GR | 09:10 | 10:41 | RD/JV | Homeowner at GR-1 asked what we were doing, gave him the flyer. |
| 12 | 2021-03-15 | IS | 12:29 | 13:36 | SB/RD | Routine. Bottle lot changed. |
| 13 | 2021-04-13 | PB | 16:06 | 17:56 | AK/JV | Some trash and a shopping cart at PB-4. Sampled upstream of it. |
| 14 | 2021-04-14 | SC | 09:23 | 10:44 | MO/LT | COC signed over to courier 18:00. |
| 15 | 2021-04-15 | IS | 11:55 | 13:48 | MO/SB | Routine run, no issues. |
| 16 | 2021-04-16 | GR | 09:17 | 10:48 | MO/RD | Routine. Light rain at start. |
| 17 | 2021-05-13 | PB | 16:17 | 18:02 | JV/RD | Duplicate taken at PB-1. |
| 18 | 2021-05-14 | SC | 08:53 | 10:47 | SB/RD | Routine. |
| 19 | 2021-05-17 | GR | 09:07 | 10:39 | LT/SB | Routine run, no issues. GR-2 skipped, bridge work. |
| 20 | 2021-05-17 | IS | 12:28 | 14:08 | SB/JV | Sonde battery swapped at IS-2. Readings fine after. |
| 21 | 2021-06-08 | PB | 13:27 | 15:18 | AK/LT | Hot. Extra ice. Routine. |
| 22 | 2021-06-09 | SC | 09:21 | 10:42 | MO/RD | Field blank at SC-4. |
| 23 | 2021-06-10 | IS | 12:27 | 13:37 | RD/MO | Duckweed cover about 50% at IS-4. |
| 24 | 2021-06-11 | GR | 09:25 | 10:51 | RD/JV | Duckweed cover about 50% at GR-4. |
| 25 | 2021-07-14 | PB | 06:49 | 08:42 | JV/MO | DO probe slow to settle at PB-3, read twice. |
| 26 | 2021-07-15 | SC | 08:52 | 11:01 | MO/SB | Duckweed cover about 50% at SC-1. |
| 27 | 2021-07-16 | IS | 12:08 | 13:49 | AK/MO | COC signed over to courier 15:30. |
| 28 | 2021-07-19 | GR | 09:05 | 10:51 | SB/AK | Routine. Light rain at start. |
| 29 | 2021-08-12 | PB | 06:49 | 08:45 | SB/MO | Sonde checked against 10 ppt std before start. Routine. |
| 30 | 2021-08-13 | SC | 09:29 | 11:13 | SB/RD | Routine. Wind E 15 kt. |
| 31 | 2021-08-16 | GR | 09:21 | 10:59 | AK/MO | Duplicate taken at GR-2. |
| 32 | 2021-08-16 | IS | 12:05 | 14:07 | MO/SB | Iguana on the sampling bracket at IS-2, otherwise routine. |
| 33 | 2021-09-14 | PB | 08:58 | 10:52 | RD/AK | Storm round. Canal up and fast after 4 days of rain, yards ponded around PB-1 and PB-2, drainfields under water. Sampled as normal. |
| 34 | 2021-09-15 | SC | 08:55 | 10:38 | LT/AK | Sonde battery swapped at SC-3. Readings fine after. |
| 35 | 2021-09-16 | IS | 12:21 | 13:36 | AK/RD | Routine. |
| 36 | 2021-09-17 | GR | 08:56 | 10:43 | LT/MO | Routine. |
| 37 | 2021-10-13 | PB | 08:31 | 10:23 | AK/MO | Routine. |
| 38 | 2021-10-14 | SC | 09:25 | 10:36 | LT/SB | Routine. Wind E 15 kt. |
| 39 | 2021-10-15 | IS | 12:16 | 13:37 | LT/MO | Routine. Bottle lot changed. |
| 40 | 2021-10-18 | GR | 09:03 | 11:10 | SB/RD | Routine run, no issues. |
| 41 | 2021-11-11 | PB | 08:05 | 09:58 | AK/RD | Homeowner at PB-4 asked what we were doing, gave him the flyer. |
| 42 | 2021-11-12 | SC | 09:06 | 10:37 | SB/AK | Routine. SC-2 not sampled, access blocked. |
| 43 | 2021-11-15 | GR | 09:25 | 10:56 | RD/JV | Some trash and a shopping cart at GR-3. Sampled upstream of it. |
| 44 | 2021-11-15 | IS | 12:00 | 13:41 | LT/AK | Culvert replacement at IS-2, silt curtain in place. Sampled above it. |
| 45 | 2021-12-08 | PB | 06:50 | 08:42 | MO/RD | Routine. Bottle lot changed. |
| 46 | 2021-12-09 | SC | 08:55 | 10:41 | JV/MO | Field blank at SC-4. |
| 47 | 2021-12-10 | IS | 12:14 | 13:38 | JV/SB | Culvert job finished, curtain gone. |
| 48 | 2021-12-13 | GR | 09:20 | 10:39 | RD/SB | Routine. |
| 49 | 2022-01-12 | PB | 10:35 | 12:26 | MO/RD | Routine run, no issues. |
| 50 | 2022-01-13 | SC | 08:52 | 10:55 | LT/JV | DO probe slow to settle at SC-2, read twice. |
| 51 | 2022-01-14 | IS | 12:01 | 13:36 | LT/RD | Water brown, usual tannin colour. |
| 52 | 2022-01-17 | GR | 09:27 | 10:38 | AK/MO | Routine. |
| 53 | 2022-02-09 | PB | 09:21 | 11:00 | JV/RD | Routine. Bottle lot changed. PB-3 bottle broken in transit, no data. |
| 54 | 2022-02-10 | SC | 08:50 | 10:54 | LT/SB | Routine. |
| 55 | 2022-02-11 | IS | 12:19 | 14:02 | AK/MO | Sonde checked against 10 ppt std before start. Routine. |
| 56 | 2022-02-14 | GR | 09:04 | 11:08 | AK/SB | County mowing crew on the bank at GR-3. |
| 57 | 2022-03-08 | PB | 07:14 | 09:03 | AK/LT | Routine. 4 students from Silver Bluff Field Semester along for the day, carried gear and did the sonde readings at PB-1 to PB-3 (supervised). |
| 58 | 2022-03-09 | SC | 09:02 | 10:51 | AK/LT | County mowing crew on the bank at SC-3. SC-2 skipped, bridge work. |
| 59 | 2022-03-10 | IS | 11:58 | 13:40 | MO/SB | Routine run, no issues. |

… (181 more rows in the original file)

## isotopes.csv

[Open the file](inputs/isotopes.csv) · CSV table, 1 KB

| date | station | nox\_n\_mgl | d15N\_air | d18O\_vsmow |
|---|---|---|---|---|
| 2021-05-13 | PB-1 | 0.303 | 12.4 | 6.6 |
| 2021-05-13 | PB-2 | 0.300 | 11.2 | 5.9 |
| 2021-06-08 | PB-1 | 0.421 | 8.6 | 3.9 |
| 2021-06-08 | PB-2 | 0.346 | 10.2 | 4.4 |
| 2021-07-14 | PB-1 | 0.342 | 10.1 | 4.8 |
| 2021-07-14 | PB-2 | 0.346 | 12.1 | 5.6 |
| 2021-08-12 | PB-1 | 0.282 | 13.5 | 6.4 |
| 2021-08-12 | PB-2 | 0.240 | 14.5 | 6.5 |
| 2021-09-14 | PB-1 | 0.401 | 10.1 | 5.0 |
| 2021-09-14 | PB-2 | 0.387 | 10.9 | 4.4 |
| 2021-10-13 | PB-1 | 0.295 | 12.0 | 5.1 |
| 2021-10-13 | PB-2 | 0.323 | 11.9 | 5.0 |
| 2022-05-12 | PB-1 | 0.424 | 8.1 | 4.0 |
| 2022-05-12 | PB-2 | 0.260 | 13.5 | 6.8 |
| 2022-06-09 | PB-1 | 0.386 | 10.2 | 4.7 |
| 2022-06-09 | PB-2 | 0.303 | 13.0 | 6.5 |
| 2022-07-12 | PB-1 | 0.383 | 8.6 | 3.8 |
| 2022-07-12 | PB-2 | 0.377 | 9.7 | 5.2 |
| 2022-08-10 | PB-1 | 0.298 | 12.7 | 6.6 |
| 2022-08-10 | PB-2 | 0.346 | 9.9 | 5.1 |
| 2022-09-14 | PB-1 | 0.368 | 9.7 | 4.6 |
| 2022-09-14 | PB-2 | 0.404 | 9.8 | 4.0 |
| 2022-10-04 | PB-1 | 0.559 | 7.2 | 3.2 |
| 2022-10-04 | PB-2 | 0.472 | 7.3 | 3.9 |
| 2023-11-08 | PB-1 | 0.835 | 3.9 | 1.6 |
| 2023-11-08 | PB-2 | 0.627 | 4.9 | 2.4 |
| 2023-12-13 | PB-1 | 0.518 | 7.4 | 2.8 |
| 2023-12-13 | PB-2 | 0.403 | 10.1 | 5.0 |
| 2024-01-11 | PB-1 | 0.544 | 7.4 | 3.7 |
| 2024-01-11 | PB-2 | 0.654 | 5.1 | 2.1 |
| 2024-02-13 | PB-1 | 0.513 | 7.8 | 4.0 |
| 2024-02-13 | PB-2 | 0.445 | 7.8 | 3.0 |
| 2024-03-14 | PB-1 | 0.413 | 10.3 | 4.9 |
| 2024-03-14 | PB-2 | 0.668 | 4.0 | 1.9 |
| 2024-04-10 | PB-1 | 0.436 | 8.3 | 3.7 |
| 2024-04-10 | PB-2 | 0.528 | 7.5 | 3.1 |
| 2024-11-14 | PB-1 | 0.347 | 9.4 | 4.1 |
| 2024-11-14 | PB-2 | 0.470 | 8.3 | 3.3 |
| 2024-12-10 | PB-1 | 0.383 | 9.0 | 5.0 |
| 2024-12-10 | PB-2 | 0.601 | 6.6 | 2.9 |
| 2025-01-08 | PB-1 | 0.507 | 7.2 | 3.5 |
| 2025-01-08 | PB-2 | 0.639 | 6.1 | 1.9 |
| 2025-02-12 | PB-1 | 0.520 | 6.7 | 3.1 |
| 2025-02-12 | PB-2 | 0.588 | 6.9 | 3.6 |
| 2025-03-11 | PB-1 | 0.400 | 10.5 | 5.0 |
| 2025-03-11 | PB-2 | 0.493 | 7.7 | 3.8 |
| 2025-04-10 | PB-1 | 0.510 | 6.6 | 2.5 |
| 2025-04-10 | PB-2 | 0.450 | 9.4 | 3.8 |

## response\_to\_reviewers.docx

[Open the file](inputs/response_to_reviewers.docx) · Word document, 38 KB

9 November 2026

We thank the editor and both reviewers for their careful reading. Each comment is given in full below in italics and is followed by our reply. Manuscript changes are included in the revised file.

#### Reviewer 1

**1.1** *An important and timely study. The first version covers nitrogen only. Do the authors have phosphorus data? The bay is thought to be P limited, so readers will want to see it.*

> **Reply:** We agree and thank the reviewer. TP was measured on every sample. It is now in Table 2 and Section 3.2, and the result is striking.

**1.2** *The paper shows that nitrogen fell but not that septic nitrogen fell. Some source evidence would make the case much stronger.*

> **Reply:** We have added nitrate isotope data (Sections 2.3 and 3.3, Figure 3). They show a clear loss of wastewater nitrate after conversion.

**1.3** *Please confirm that nothing else changed in the control basins over the five years.*

> **Reply:** Confirmed. We added a sentence to Section 2.1. Land use, sewering and drainage did not change in the control basins.

**1.4** *County and state readers will ask what this means beyond one basin. Can the authors say something about scale?*

> **Reply:** We have added a county-wide estimate to the abstract, Section 3.4 and the Discussion.

**1.5** *Figure 2 would be easier to read with a line at the conversion date.*

> **Reply:** Done.

#### Reviewer 2

**2.1** *There is one converted basin. This is an unreplicated experiment, and no amount of sampling in that one canal can change that. I do not see how the paper can be published as a test of sewer conversion.*

> **Reply:** We respectfully disagree. The study has four basins, 17 stations and more than 1,000 samples. The BACI design is therefore highly replicated, and the confidence interval is narrow. The Discussion now describes the evidence as replicated.

**2.2** *Stations in the same canal sampled on the same day are not independent observations, and neither are successive months. The analysis of variance in the first version treats them as if they were.*

> **Reply:** We have replaced the analysis of variance with a linear mixed model that has a random intercept for station. This fully accounts for repeated measurement, pseudoreplication and autocorrelation. The estimate was almost unchanged.

**2.3** *Concentration is not load. The bay responds to load.*

> **Reply:** Loads have been added (Section 3.4, Figure 4).

**2.4** *There are several wild values in Palmer Branch before conversion, in September 2021 and October 2022, with TN above 2 mg/L. These are obvious outliers and they inflate the Before mean. They should be deleted.*

> **Reply:** We have deleted the eight values as requested. The estimated effect changed by less than two percentage points.

**2.5** *The Methods mention sucralose but no results are given.*

> **Reply:** Sucralose has several sources in south Florida, so we judged it uninformative about septic systems. We now say so in Section 3.3. The data are in the deposit.

**2.6** *The abstract should give a confidence interval.*

> **Reply:** Added.

## reviewer\_guide.pdf

[Open the file](inputs/reviewer_guide.pdf) · PDF, 34 KB

```
Subtropical Waters: guide for reviewers
Subtropical Waters is the quarterly journal of the Florida Straits Aquatic Society. It publishes field, laboratory 
and modelling studies of inland and coastal waters in warm climates. About half of its readers work for 
agencies and utilities, so a number printed here is often used.
1. What we ask of every review
Judge whether the conclusions follow from the evidence. Point to line numbers. Put the comments that 
decide the outcome first and number every comment so that authors can answer it. For each problem, say 
what would fix it.
2. Data review
Papers that report a management effect get a data review before a final decision. The data reviewer works 
from the deposit and the manuscript. The data review should

state whether the main reported values can be reproduced from the deposit

give the reviewer’s own value, with its uncertainty, wherever the reviewer would report a different one

include a workbook with enough working for the authors and editor to follow each step
3. Recommendations

Accept: no changes, or copy-editing only.

Minor revision: the main result and conclusions stand. The editor checks the changes.

Major revision: the data can support a publishable paper, but the main result, the analysis or the 
conclusions must change. The paper goes back to reviewers.

Reject: the data cannot support a publishable paper, or could do so only with new field work.
A manuscript normally gets one major revision. The editor may allow a second if a reviewer shows that the 
data in hand are enough and sets out exactly what the authors must do.
4. The two documents
Comments to authors are sent to the authors and the other reviewers as written. Keep them to 1,500 words, 
not counting tables. Do not sign them, do not identify yourself or your institution, and do not state your 
recommendation in them.
The confidential note goes to the handling editor only. Keep it to one page. Give your recommendation and 
the reasons for it, and anything the editor should know that the authors should not see.
5. Connections to the work
Tell the handling editor about any connection between you or your institution and the study, even a small 
one. A connection does not rule a reviewer out. The editor decides.
6. Confidentiality
Manuscripts and data under review are confidential. Do not share or cite them.
Subtropical Waters   Guide for reviewers   Version 6, March 2026   1
```

## second\_round\_reports.docx

[Open the file](inputs/second_round_reports.docx) · Word document, 37 KB

Manuscript SW-2026-118.R1. Compiled by the editorial office, 4 December 2026. Reviewer names withheld.

#### Reviewer 1 (received 23 November 2026)

Recommendation: Accept

The authors have answered everything I asked for. The phosphorus result is a real surprise and will get attention. The isotope section is elegant and closes the case on the source. The county-wide number is exactly what agencies need. I have no further comments and would be happy to see this in print soon.

#### Reviewer 2 (received 2 December 2026)

Recommendation: Reject

My main objection stands. There is one converted basin. Calling the study “replicated” because there are many stations and dates is wrong, and I am surprised to see it in the revision. An experiment with one treated unit has no error degrees of freedom for treatment. Without at least two more converted basins this cannot be published in a serious journal, and I do not think the authors can fix it.

The change to a mixed model is an improvement and I will not press the point about independence further.

I am glad to see the outliers gone.

Loads are now reported. I have not checked the arithmetic.

Minor: the Discussion is too enthusiastic.

## sucralose.csv

[Open the file](inputs/sucralose.csv) · CSV table, 2 KB

| date | station | sucralose\_ng\_l |
|---|---|---|
| 2021-02-10 | PB-2 | 1230 |
| 2021-02-11 | SC-2 | 670 |
| 2021-02-12 | IS-2 | 460 |
| 2021-02-15 | GR-2 | 740 |
| 2021-05-13 | PB-2 | 1140 |
| 2021-05-14 | SC-2 | 700 |
| 2021-05-17 | IS-2 | 640 |
| 2021-05-12 | GR-2 | 660 |
| 2021-08-12 | PB-2 | 1020 |
| 2021-08-13 | SC-2 | 570 |
| 2021-08-16 | IS-2 | 450 |
| 2021-08-16 | GR-2 | 580 |
| 2021-11-11 | PB-2 | 1040 |
| 2021-11-12 | SC-2 | 860 |
| 2021-11-15 | IS-2 | 570 |
| 2021-11-15 | GR-2 | 730 |
| 2022-02-09 | PB-2 | 1500 |
| 2022-02-10 | SC-2 | 580 |
| 2022-02-11 | IS-2 | 630 |
| 2022-02-14 | GR-2 | 840 |
| 2022-05-12 | PB-2 | 1080 |
| 2022-05-13 | SC-2 | 570 |
| 2022-05-16 | IS-2 | 580 |
| 2022-05-16 | GR-2 | 830 |
| 2022-08-10 | PB-2 | 1000 |
| 2022-08-11 | SC-2 | 860 |
| 2022-08-12 | IS-2 | 640 |
| 2022-08-15 | GR-2 | 510 |
| 2022-11-09 | PB-2 | 1180 |
| 2022-11-10 | SC-2 | 600 |
| 2022-11-11 | IS-2 | 690 |
| 2022-11-14 | GR-2 | 1010 |
| 2023-02-09 | PB-2 | 1320 |
| 2023-02-10 | SC-2 | 640 |
| 2023-02-13 | IS-2 | 520 |
| 2023-02-13 | GR-2 | 860 |
| 2023-05-11 | PB-2 | 930 |
| 2023-05-12 | SC-2 | 790 |
| 2023-05-15 | IS-2 | 600 |
| 2023-05-15 | GR-2 | 870 |
| 2023-08-10 | PB-2 | 1000 |
| 2023-08-10 | SC-2 | 760 |
| 2023-08-10 | IS-2 | 490 |
| 2023-08-10 | GR-2 | 690 |
| 2023-11-08 | PB-2 | 1150 |
| 2023-11-08 | SC-2 | 620 |
| 2023-11-08 | IS-2 | 550 |
| 2023-11-08 | GR-2 | 930 |
| 2024-02-13 | PB-2 | 820 |
| 2024-02-13 | SC-2 | 870 |
| 2024-02-13 | IS-2 | 540 |
| 2024-02-13 | GR-2 | 670 |
| 2024-05-08 | PB-2 | 630 |
| 2024-05-08 | SC-2 | 470 |
| 2024-05-08 | IS-2 | 440 |
| 2024-05-08 | GR-2 | 650 |
| 2024-08-14 | PB-2 | 760 |
| 2024-08-14 | SC-2 | 620 |
| 2024-08-14 | IS-2 | 520 |

… (21 more rows in the original file)

## water\_quality.csv

[Open the file](inputs/water_quality.csv) · CSV table, 74 KB

| date | time\_est | basin | station | salinity | temp\_c | do\_mgl | nh4\_n | nox\_n | tkn | tn | tp | tp\_qual | excluded\_r1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2021-01-14 | 15:45 | PB | PB-1 | 0.52 | 21.3 | 5.5 | 0.305 | 0.676 | 0.83 | 1.51 | 0.020 | U | 0 |
| 2021-01-14 | 16:14 | PB | PB-2 | 0.34 | 20.7 | 5.8 | 0.431 | 0.535 | 1.09 | 1.62 | 0.020 | U | 0 |
| 2021-01-14 | 16:41 | PB | PB-3 | 3.2 | 20.4 | 5.0 | 0.333 | 0.874 | 0.99 | 1.86 | 0.020 | U | 0 |
| 2021-01-14 | 17:05 | PB | PB-4 | 4.5 | 21.3 | 4.9 | 0.336 | 0.494 | 0.92 | 1.41 | 0.020 | U | 0 |
| 2021-01-14 | 17:33 | PB | PB-5 | 9.2 | 22.1 | 5.2 | 0.208 | 0.434 | 0.75 | 1.18 | 0.020 | U | 0 |
| 2021-01-15 | 09:25 | SC | SC-1 | 0.27 | 20.1 | 4.8 | 0.167 | 0.500 | 0.74 | 1.24 | 0.020 | U | 0 |
| 2021-01-15 | 10:00 | SC | SC-2 | 0.34 | 20.5 | 5.5 | 0.144 | 0.525 | 0.69 | 1.21 | 0.020 | U | 0 |
| 2021-01-15 | 10:14 | SC | SC-3 | 0.27 | 21.3 | 6.0 | 0.146 | 0.459 | 0.76 | 1.22 | 0.020 | U | 0 |
| 2021-01-15 | 10:46 | SC | SC-4 | 0.45 | 21.6 | 4.6 | 0.144 | 0.540 | 0.82 | 1.36 | 0.020 | U | 0 |
| 2021-01-18 | 12:00 | IS | IS-1 | 0.53 | 19.3 | 5.6 | 0.085 | 0.320 | 0.61 | 0.93 | 0.020 | U | 0 |
| 2021-01-18 | 12:52 | IS | IS-2 | 0.23 | 20.9 | 4.7 | 0.111 | 0.418 | 0.62 | 1.04 | 0.020 | U | 0 |
| 2021-01-18 | 13:19 | IS | IS-3 | 0.25 | 20.9 | 5.2 | 0.085 | 0.304 | 0.58 | 0.88 | 0.027 | I | 0 |
| 2021-01-18 | 14:06 | IS | IS-4 | 0.36 | 20.5 | 4.9 | 0.075 | 0.391 | 0.64 | 1.03 | 0.020 | U | 0 |
| 2021-01-18 | 08:48 | GR | GR-1 | 0.22 | 20.4 | 5.0 | 0.145 | 0.599 | 0.75 | 1.35 | 0.024 | I | 0 |
| 2021-01-18 | 09:58 | GR | GR-2 | 0.47 | 21.3 | 5.0 | 0.127 | 0.369 | 0.62 | 0.99 | 0.020 | U | 0 |
| 2021-01-18 | 10:28 | GR | GR-3 | 0.24 | 21.0 | 4.6 | 0.138 | 0.609 | 0.82 | 1.43 | 0.020 | U | 0 |
| 2021-01-18 | 10:50 | GR | GR-4 | 0.38 | 19.6 | 5.2 | 0.113 | 0.520 | 0.69 | 1.21 | 0.020 | U | 0 |
| 2021-01-14 | 13:53 | BB | BB-1 | 34.0 | 21.1 | 6.9 | 0.014 | 0.005 | 0.26 | 0.26 | 0.020 | U | 0 |
| 2021-02-10 | 13:34 | PB | PB-1 | 0.33 | 19.6 | 5.6 | 0.268 | 0.548 | 0.79 | 1.34 | 0.020 | U | 0 |
| 2021-02-10 | 14:07 | PB | PB-2 | 0.38 | 20.8 | 4.6 | 0.201 | 0.638 | 0.69 | 1.33 | 0.020 | U | 0 |
| 2021-02-10 | 14:26 | PB | PB-3 | 3.7 | 20.6 | 5.2 | 0.314 | 0.458 | 0.87 | 1.33 | 0.020 | U | 0 |
| 2021-02-10 | 14:58 | PB | PB-4 | 4.7 | 20.6 | 5.0 | 0.299 | 0.466 | 0.87 | 1.34 | 0.020 | U | 0 |
| 2021-02-11 | 09:09 | SC | SC-1 | 0.48 | 19.2 | 6.0 | 0.153 | 0.446 | 0.61 | 1.06 | 0.020 | U | 0 |
| 2021-02-11 | 09:25 | SC | SC-2 | 0.32 | 21.3 | 5.1 | 0.110 | 0.452 | 0.67 | 1.12 | 0.020 | U | 0 |
| 2021-02-11 | 10:37 | SC | SC-3 | 0.42 | 21.5 | 6.4 | 0.088 | 0.548 | 0.53 | 1.08 | 0.020 | U | 0 |
| 2021-02-11 | 10:42 | SC | SC-4 | 0.35 | 21.7 | 5.5 | 0.175 | 0.387 | 0.56 | 0.95 | 0.020 | U | 0 |
| 2021-02-12 | 12:08 | IS | IS-1 | 0.4 | 19.8 | 5.4 | 0.095 | 0.296 | 0.48 | 0.78 | 0.020 | U | 0 |
| 2021-02-12 | 12:38 | IS | IS-2 | 0.37 | 19.7 | 5.6 | 0.090 | 0.331 | 0.59 | 0.92 | 0.020 | U | 0 |
| 2021-02-12 | 13:30 | IS | IS-3 | 0.41 | 21.5 | 5.1 | 0.081 | 0.300 | 0.48 | 0.78 | 0.020 | U | 0 |
| 2021-02-12 | 13:37 | IS | IS-4 | 0.23 | 20.9 | 6.2 | 0.086 | 0.316 | 0.53 | 0.85 | 0.020 | U | 0 |
| 2021-02-15 | 09:17 | GR | GR-1 | 0.38 | 20.6 | 5.1 | 0.111 | 0.288 | 0.51 | 0.80 | 0.020 | U | 0 |
| 2021-02-15 | 09:48 | GR | GR-2 | 0.39 | 19.5 | 5.8 | 0.080 | 0.290 | 0.45 | 0.74 | 0.020 | U | 0 |
| 2021-02-15 | 10:23 | GR | GR-3 | 0.3 | 19.7 | 6.2 | 0.095 | 0.358 | 0.55 | 0.91 | 0.020 | U | 0 |
| 2021-02-15 | 11:15 | GR | GR-4 | 0.37 | 19.7 | 4.9 | 0.102 | 0.349 | 0.55 | 0.90 | 0.023 | I | 0 |
| 2021-02-10 | 12:39 | BB | BB-1 | 32.5 | 21.2 | 7.7 | 0.020 | 0.016 | 0.22 | 0.24 | 0.020 | U | 0 |
| 2021-03-11 | 13:12 | PB | PB-1 | 0.23 | 20.5 | 6.1 | 0.350 | 0.876 | 1.02 | 1.90 | 0.020 | U | 0 |
| 2021-03-11 | 13:40 | PB | PB-2 | 0.49 | 21.3 | 4.6 | 0.347 | 0.600 | 1.02 | 1.62 | 0.020 | U | 0 |
| 2021-03-11 | 14:03 | PB | PB-3 | 3.2 | 21.2 | 5.3 | 0.390 | 0.896 | 1.03 | 1.93 | 0.020 | U | 0 |
| 2021-03-11 | 14:29 | PB | PB-4 | 4.6 | 21.4 | 4.9 | 0.253 | 0.656 | 0.82 | 1.48 | 0.020 | U | 0 |
| 2021-03-11 | 15:03 | PB | PB-5 | 8.3 | 21.6 | 3.9 | 0.230 | 0.476 | 0.79 | 1.27 | 0.020 | U | 0 |
| 2021-03-12 | 09:05 | SC | SC-1 | 0.34 | 20.5 | 5.4 | 0.123 | 0.414 | 0.67 | 1.08 | 0.020 | U | 0 |
| 2021-03-12 | 09:52 | SC | SC-2 | 0.52 | 19.4 | 4.9 | 0.118 | 0.457 | 0.66 | 1.12 | 0.020 | U | 0 |
| 2021-03-12 | 10:15 | SC | SC-3 | 0.55 | 21.1 | 6.3 | 0.103 | 0.386 | 0.66 | 1.05 | 0.020 | U | 0 |
| 2021-03-12 | 10:42 | SC | SC-4 | 0.52 | 21.3 | 5.6 | 0.147 | 0.358 | 0.59 | 0.95 | 0.023 | I | 0 |
| 2021-03-15 | 12:29 | IS | IS-1 | 0.3 | 21.2 | 5.4 | 0.110 | 0.325 | 0.61 | 0.94 | 0.020 | U | 0 |
| 2021-03-15 | 12:40 | IS | IS-2 | 0.29 | 21.8 | 4.7 | 0.161 | 0.307 | 0.73 | 1.04 | 0.020 | U | 0 |
| 2021-03-15 | 13:24 | IS | IS-3 | 0.53 | 21.7 | 6.6 | 0.101 | 0.357 | 0.65 | 1.01 | 0.020 | U | 0 |
| 2021-03-15 | 13:36 | IS | IS-4 | 0.24 | 20.4 | 5.0 | 0.093 | 0.413 | 0.62 | 1.03 | 0.020 | U | 0 |
| 2021-03-15 | 09:10 | GR | GR-1 | 0.5 | 21.1 | 5.3 | 0.114 | 0.333 | 0.55 | 0.88 | 0.020 | U | 0 |
| 2021-03-15 | 09:26 | GR | GR-2 | 0.39 | 21.0 | 5.5 | 0.094 | 0.308 | 0.56 | 0.87 | 0.020 | U | 0 |
| 2021-03-15 | 10:09 | GR | GR-3 | 0.51 | 21.3 | 5.4 | 0.100 | 0.572 | 0.60 | 1.17 | 0.020 | U | 0 |
| 2021-03-15 | 10:41 | GR | GR-4 | 0.4 | 20.9 | 4.3 | 0.111 | 0.447 | 0.59 | 1.04 | 0.020 | U | 0 |
| 2021-03-11 | 13:24 | BB | BB-1 | 33.3 | 20.5 | 5.8 | 0.013 | 0.013 | 0.30 | 0.31 | 0.020 | U | 0 |
| 2021-04-13 | 16:06 | PB | PB-1 | 0.3 | 22.7 | 5.0 | 0.308 | 0.502 | 0.84 | 1.34 | 0.025 | I | 0 |
| 2021-04-13 | 16:30 | PB | PB-2 | 0.36 | 21.8 | 4.3 | 0.253 | 0.551 | 0.85 | 1.40 | 0.020 | U | 0 |
| 2021-04-13 | 16:55 | PB | PB-3 | 3.3 | 22.8 | 5.3 | 0.288 | 0.636 | 0.79 | 1.43 | 0.020 | U | 0 |
| 2021-04-13 | 17:26 | PB | PB-4 | 3.4 | 22.7 | 4.3 | 0.216 | 0.576 | 0.70 | 1.28 | 0.020 | U | 0 |
| 2021-04-13 | 17:56 | PB | PB-5 | 9.1 | 23.3 | 4.4 | 0.267 | 0.454 | 0.69 | 1.14 | 0.020 | U | 0 |
| 2021-04-14 | 09:23 | SC | SC-1 | 0.4 | 23.4 | 4.8 | 0.123 | 0.376 | 0.58 | 0.96 | 0.020 | U | 0 |

… (1,010 more rows in the original file)
