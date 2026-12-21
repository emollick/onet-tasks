# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-02-09\_JAPM\_invitation.eml

[Open the file](inputs/2026-02-09_JAPM_invitation.eml) · email, 2 KB

```
From: Stephanie Chapman <s.chapman@japm-journal.org>
To: Kai Ortega <kortega@watereeoptical.com>
Cc: Hannah Hart <hhart@watereeoptical.com>, Brian Vasquez <b.vasquez@japm-journal.org>
Date: Mon, 09 Feb 2026 15:42:18 -0500
Subject: JAPM-2026-0147: invitation to review

Dear Dr. Ortega,

Hannah Hart tells me that you have kindly agreed to review the following manuscript in her place, and I am delighted to have you. Her note about your work on laser-induced damage and filter testing at Wateree made the choice easy.

  Manuscript:  JAPM-2026-0147
  Title:       Giant Electronic Kerr Nonlinearity of Few-Layer WS2 Nanosheet
               Dispersions Measured by Femtosecond Z-Scan
  Authors:     P. Maldonado, S. Daniels, L. Mason, S. Vandenberg
               (Kestrel Bay University)
  Type:        Research Article, first round
  Report due:  Friday, 20 February 2026

You will be the reviewer of record. Hannah has seen the title and abstract only, and you are welcome to discuss the paper with her in confidence. She has confirmed that neither of you, nor the company, has any connection with the authors or a financial interest in the work.

I am sending the manuscript, the supplementary information and the authors' data file, together with our report form and the Guide for Reviewers. A second reviewer, a materials chemist, will be looking closely at the exfoliation and the AFM. I am relying on you for the optics: the measurement, the analysis and what may be concluded from them.

Please return the completed form as a Word document to reviews@japm-journal.org. Brian Vasquez in the editorial office can help with anything practical.

With many thanks and best wishes,

Stephanie Chapman
Associate Editor, Journal of Applied Photonic Materials
```

## JAPM-2026-0147\_Manuscript.pdf

[Open the file](inputs/JAPM-2026-0147_Manuscript.pdf) · PDF, 477 KB

```
--- page 1 of 8 ---
JAPM-2026-0147   |   Submitted 19 January 2026   |   Confidential: for peer review only
Giant Electronic Kerr Nonlinearity of Few-Layer WS2 Nanosheet 
Dispersions Measured by Femtosecond Z-Scan
Piotr Maldonado1,*, Selam Daniels2, Luis Mason1, Sanjay Vandenberg1
1 Department of Physics and Astronomy, Kestrel Bay University, Kestrel Bay, MN, USA
2 Center for Layered Materials, Kestrel Bay University, Kestrel Bay, MN, USA
* Corresponding author: p.maldonado@kestrelbay.edu
Abstract
Two-dimensional transition-metal dichalcogenides are promising media for ultrafast photonics, but 
their nonlinear refraction in the near infrared is less well documented than their nonlinear absorption. 
We report closed- and open-aperture Z-scan measurements on surfactant-stabilized aqueous dispersions 
of few-layer WS2 nanosheets, using 120 fs pulses at 800 nm from a mode-locked Ti:sapphire oscillator. 
The dispersions show strong self-defocusing. At a nanosheet concentration of 0.10 mg/mL the 
nonlinear refractive index is n2 = −(4.79 ± 0.09) × 10 ¹³ cm²/W, more than two orders of magnitude 
⁻
greater than that of carbon disulfide. The nonlinear phase shift is linear in intensity, as expected for a 
third-order process, and n2 scales linearly with concentration, showing that the response is intrinsic to 
the nanosheets. Normalizing by the WS2 volume fraction gives a giant intrinsic n2 of −3.6 × 10 ⁸ 
⁻
cm²/W, approaching that of graphene. We attribute the response to the bound-electronic Kerr effect, 
enhanced by the monolayer A exciton. The switching figures of merit W = 2.1 and T = 0.38 satisfy the 
criteria for all-optical switching, and identify WS2 dispersions as a practical platform for femtosecond 
all-optical modulators and optical limiters.
Keywords: WS2 nanosheets; Z-scan; nonlinear refraction; optical Kerr effect; all-optical switching
1. Introduction
Materials in which light controls light on femtosecond time scales are needed for all-optical switching, 
pulse shaping and the protection of sensors. The figure that matters most in such applications is the 
nonlinear refractive index n2, defined by n(I) = n0 + n2 I [1]. In transparent dielectrics such as fused 
silica n2 is of order 10 ¹⁶ cm²/W [2], and centimetres of material or gigawatts of peak power are needed 
⁻
to reach a useful phase shift. The search for materials with a larger response that remains fast has 
therefore been a central theme of nonlinear optics for several decades.
Layered materials have changed the prospects for this search. Graphene has been reported to have n2 of 
order 10 ⁷ cm²/W at telecommunication wavelengths [3], although its broadband absorption restricts its 
⁻
use. The semiconducting transition-metal dichalcogenides (TMDs) MoS2, WS2, MoSe2 and WSe2 are 
attractive alternatives because they combine strong excitonic resonances with a band gap in the visible 
or near infrared [4]. When thinned to a single layer they become direct-gap semiconductors [5,6], with 
exciton binding energies of several hundred meV. Liquid-phase exfoliation [7,8] gives access to these 
1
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
30
31
32
33
34

--- page 2 of 8 ---
JAPM-2026-0147   |   Submitted 19 January 2026   |   Confidential: for peer review only
materials in gram quantities as stable dispersions, which can be measured in standard cuvettes, cast into 
films or blended with polymers.
Most nonlinear optical studies of TMD dispersions have concentrated on nonlinear absorption. Wang et 
al. [9] observed ultrafast saturable absorption in MoS2 dispersions at 800 nm that exceeded that of 
graphene, and Zhou et al. [10] showed that the nonlinear response of TMD nanosheets depends on their 
lateral size. Nonlinear refraction has had less attention, and the values that have been reported are 
scattered.
In this paper we use the single-beam Z-scan technique [11,12] to measure the nonlinear refraction and 
absorption of few-layer WS2 nanosheets in water at 800 nm. We examine how the signal depends on 
intensity and on concentration, extract the intrinsic nonlinear index of the nanosheets, and evaluate the 
material against the usual figures of merit for all-optical switching.
2. Experimental
2.1 Preparation of WS2 dispersions
WS2 powder (2 µm, 99%) was dispersed at 20 mg/mL in deionized water containing 5 mg/mL sodium 
cholate (SC) and sonicated with a 13 mm flat-head horn tip (450 W nominal, 55% amplitude, 6 s on/2 s 
off) for 5 h in an ice bath. Unexfoliated material was removed by centrifugation at 1500 rpm for 90 
min. The supernatant was centrifuged at 5000 rpm for 90 min and the sediment was redispersed in 2 
mg/mL SC solution, following the general approach of size selection by cascade centrifugation [8,13]. 
The concentration of the resulting stock was found by vacuum filtration of a known volume onto an 
alumina membrane, rinsing, drying and weighing. Dispersions with nanosheet concentrations c of 0.02, 
0.04, 0.06, 0.08 and 0.10 mg/mL were obtained by dilution of this one stock with the same SC solution. 
No sedimentation was seen over two weeks.
Atomic force microscopy (AFM) of 142 deposited nanosheets gave a mean apparent thickness of 4.1 
nm with a standard deviation of 1.5 nm (Supplementary Fig. S1) and a mean lateral size of 95 nm. 
Extinction spectra were measured in a 1 mm quartz cuvette on a dual-beam spectrophotometer in 
standard transmission geometry, with SC solution as the reference.
2.2 Z-scan measurements
The light source was a mode-locked Ti:sapphire oscillator (800 nm, repetition rate 80 MHz, linearly 
polarized, TEM00). The pulse duration, measured at the laser output with an intensity autocorrelator and 
assuming a Gaussian profile, was τp = 140 ± 10 fs (FWHM). The beam was focused with a 100 mm 
lens. The waist radius at focus was measured by the knife-edge method as w0 = 20.0 ± 1.0 µm (1/e² 
intensity). The average power at the sample was set with a half-wave plate and polarizer between 5 and 
30 mW and was measured with a thermal power meter (±3%), which corresponds to pulse energies 
from 0.063 to 0.375 nJ.
2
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

--- page 3 of 8 ---
JAPM-2026-0147   |   Submitted 19 January 2026   |   Confidential: for peer review only
The sample was held in a 1 mm path quartz cuvette on a motorized stage and was translated through the 
focus from z = −12 mm to +12 mm in steps of 0.5 mm. After each movement a dwell time of 1.5 s was 
allowed for the signal to stabilize before the detectors were read. The transmitted beam was divided 
with a beamsplitter. One arm passed through an aperture of linear transmittance S = 0.10, placed 300 
mm from the focus (closed aperture, CA), and the other was collected in full by a lens (open aperture, 
OA). Each trace is the mean of three consecutive passes on one filling of the cuvette. The CA traces 
were divided by the corresponding OA traces to remove the contribution of nonlinear absorption.
The normalized transmittance of the divided trace was fitted with [12]
where ΔΦ0 is the on-axis nonlinear phase shift at focus and z0 is the Rayleigh length. The nonlinear 
refractive index follows from
with k = 2π/λ, L = 1 mm, and α0 the linear absorption coefficient. The on-axis peak intensity at focus 
was calculated from the pulse energy Ep as
which gives I0 = 0.213 GW/cm² at the highest power. The OA traces were fitted with
to obtain the nonlinear absorption coefficient β. In the fits to Eq. (1) the Rayleigh length was left as a 
free parameter to allow for departures of the beam from an ideal Gaussian, and small offsets of the 
focus position were also fitted. Uncertainties quoted for ΔΦ0, n2 and β are the standard errors returned 
by the least-squares fits.
3. Results
3.1 Linear optical properties
Figure 1(a) shows the extinction spectra. The A exciton is found at 629 nm (1.97 eV) and the B exciton 
appears as a shoulder near 525 nm, with the broad C feature below 480 nm. These positions are 
3
69
70
71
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

--- page 4 of 8 ---
JAPM-2026-0147   |   Submitted 19 January 2026   |   Confidential: for peer review only
characteristic of the 2H phase and confirm that the semiconducting structure survives exfoliation. At the 
laser wavelength of 800 nm (1.55 eV) the spectra show a weak, featureless tail. The coefficient α0 at 
800 nm was taken from these spectra and increases linearly with concentration [Fig. 1(b)], with a slope 
of 6.2 cm ¹ per mg/mL, showing that the nanosheets are not aggregated.
⁻
Figure 1. (a) Extinction spectra of WS2 dispersions at five concentrations. The dotted line marks the laser 
wavelength. (b) Linear absorption coefficient at 800 nm against concentration, with linear fit.
3.2 Nonlinear refraction and absorption
Figure 2 shows representative Z-scan traces recorded at 30 mW. All of the divided CA/OA traces [Fig. 
2(a)] have a pre-focal maximum followed by a post-focal minimum, which is the signature of self-
defocusing and hence of a negative n2. The fits to Eq. (1) describe the data well, with R2 between 0.96 
and 0.99 for the concentration series. The fitted Rayleigh length was the same within error for all 
samples, with a mean value of z0 = 3.9 mm. The OA traces [Fig. 2(b)] show a small increase in 
transmittance at focus, which we assign to saturable absorption.
Figure 2. (a) Divided (CA/OA) and (b) open-aperture Z-scan traces at an average power of 30 mW. Symbols are 
data and lines are fits to Eqs. (1) and (4). Crosses are the water/SC blank.
4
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
101
102
103
104

--- page 5 of 8 ---
JAPM-2026-0147   |   Submitted 19 January 2026   |   Confidential: for peer review only
The same measurement on water/SC without nanosheets gave no detectable signal at 30 mW (crosses in 
Fig. 2). This excludes any contribution from the solvent or the cuvette walls. Since the pulse duration of 
140 fs is many orders of magnitude shorter than the time needed for heat to diffuse out of the focal 
volume, thermal contributions were considered negligible and no correction was made for them. We 
therefore assign the observed signal to the electronic response of the WS2 nanosheets.
The parameters obtained from the fits are collected in Table 1. At c = 0.10 mg/mL we find ΔΦ0 = 
−0.778 ± 0.015 rad and n2 = −(4.79 ± 0.09) × 10 ¹³ cm²/W.
⁻
Table 1. Linear and nonlinear optical parameters of the WS2 dispersions at 800 nm (30 mW average power, I0 = 
0.213 GW/cm²).
c 
(mg/mL)
Tlin
α0 (cm ¹)
⁻
ΔΦ0 (rad)
n2 (10 ¹³ cm²/W)
⁻
β (10 ⁹ cm/W)
⁻
Re χ(3) (10 ¹²
⁻ 
esu)
0.02
0.987
0.127
−0.171 ± 0.006
−1.03 ± 0.03
−0.5 ± 0.2
−4.6
0.04
0.976
0.246
−0.328 ± 0.008
−1.98 ± 0.05
−0.7 ± 0.2
−8.9
0.06
0.963
0.377
−0.488 ± 0.011
−2.97 ± 0.07
−1.2 ± 0.2
−13.3
0.08
0.952
0.492
−0.628 ± 0.013
−3.84 ± 0.08
−1.9 ± 0.1
−17.2
0.10
0.940
0.620
−0.778 ± 0.015
−4.79 ± 0.09
−2.3 ± 0.1
−21.5
3.3 Dependence on intensity and concentration
To confirm the order of the nonlinearity, Z-scans were recorded at six powers for the 0.10 mg/mL 
dispersion (Supplementary Fig. S2). The phase shift is proportional to I0 over the full range [Fig. 3(a)], 
with a linear fit giving R2 = 0.999 and an intercept that is zero within error. A contribution from fifth- or 
higher-order processes would give rise to curvature, and none is seen. The linear dependence 
establishes that the response is a third-order Kerr nonlinearity and that n2 is independent of intensity.
Figure 3. (a) Magnitude of the nonlinear phase shift against peak intensity for c = 0.10 mg/mL. (b) Magnitude of 
n2 against nanosheet concentration at 30 mW. Error bars are fit standard errors and lines are linear fits.
5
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
118
119
120
121

--- page 6 of 8 ---
JAPM-2026-0147   |   Submitted 19 January 2026   |   Confidential: for peer review only
The nonlinear index is also proportional to concentration [Fig. 3(b), R2 > 0.999]. This shows that each 
nanosheet contributes independently and that the nonlinearity is an intrinsic property of WS2 and does 
not arise from interactions between nanosheets.
3.4 Intrinsic nonlinear index and susceptibility
Only a very small part of the volume probed by the beam is occupied by WS2. Taking the bulk density ρ 
= 7.5 g/cm³, the volume fraction at c = 0.10 mg/mL is φ = c/ρ = 1.33 × 10 ⁵. The nonlinear index of the 
⁻
nanosheets themselves is then
The third-order susceptibility of the dispersion was obtained from the standard relations [11]
with n0 = 1.33 and λ in metres. For c = 0.10 mg/mL these give Re χ(3) = −2.2 × 10 ¹¹ esu and Im 
⁻
χ(3) = 
−6.5 × 10 ¹³ esu, so that the response is almost wholly refractive. Table 2 compares our results with 
⁻
those of established nonlinear materials.
Table 2. Nonlinear refractive index of WS2 compared with reference materials.
Material
n2 (cm²/W)
Reference
Fused silica
2.7 × 10 ¹⁶
⁻
[2]
Carbon disulfide
3 × 10 ¹⁵
⁻
[14]
Graphene
~10 ⁷⁻
[3]
WS2 dispersion, 0.10 mg/mL
−4.8 × 10 ¹³
⁻
This work
WS2 nanosheets (intrinsic)
−3.6 × 10 ⁸⁻
This work
4. Discussion
The dispersion containing only 0.10 mg/mL of WS2 has an n2 about 160 times that of carbon disulfide, 
the usual reference liquid, and more than 1700 times that of fused silica. The intrinsic value of −3.6 × 
10 ⁸ cm²/W is within a factor of three of that of graphene, and is to our knowledge among the largest 
⁻
reported for any semiconductor.
We propose that the origin of this giant response is the bound-electronic Kerr effect enhanced by the A 
exciton. In monolayer WS2 the reduced dielectric screening and the two-dimensional confinement 
6
122
123
124
125
126
127
128
129
130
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

--- page 7 of 8 ---
JAPM-2026-0147   |   Submitted 19 January 2026   |   Confidential: for peer review only
concentrate the oscillator strength in the A exciton at 1.97 eV. The laser photon energy of 1.55 eV lies 
on the low-energy side of this resonance, and the near-resonant enhancement of χ(3) is expected to be 
large. The direct band gap of the monolayer also contributes, since the joint density of states at the band 
edge is higher than in the bulk. The negative sign is consistent with the saturable absorption seen in the 
OA traces.
For all-optical switching, a material has to produce a sufficient phase shift within one absorption length. 
The requirements are usually written in terms of two figures of merit [15],
For the 0.10 mg/mL dispersion we obtain W = 2.1 and T = 0.38, so that both conditions are met with a 
pulse energy below 0.4 nJ. Since n2 and α0 both scale with concentration, W is independent of dilution 
and is a property of the nanosheets. With pulses of 140 fs, switching rates in the terahertz range are in 
principle available. The energy needed is well within the output of compact mode-locked oscillators, 
and no amplifier is required. The same self-defocusing would also make WS2 dispersions effective as 
broadband optical limiters for the protection of eyes and sensors from ultrashort pulses.
5. Conclusions
We have measured the nonlinear refraction of few-layer WS2 dispersions at 800 nm by femtosecond Z-
scan. The dispersions show strong self-defocusing with n2 = −(4.79 ± 0.09) × 10 ¹³ cm²/W at 0.10 
⁻
mg/mL, and an intrinsic nanosheet value of −3.6 × 10 ⁸ cm²/W. The linear dependence on intensity and 
⁻
on concentration confirms an intrinsic, third-order electronic Kerr nonlinearity, which we attribute to 
enhancement by the monolayer A exciton. The figures of merit satisfy the criteria for all-optical 
switching. These results establish WS2 dispersions as a high-performance medium for ultrafast all-
optical switching and optical limiting.
Acknowledgements
We thank the Kestrel Bay University Microscopy Facility for access to the AFM. L.M. acknowledges a 
graduate fellowship from the university.
Author contributions
P.M. conceived the study and wrote the manuscript. S.D. prepared and characterized the dispersions. 
L.M. performed the Z-scan measurements and the fits. S.V. supervised the optical experiments. All 
authors approved the final version.
7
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

--- page 8 of 8 ---
JAPM-2026-0147   |   Submitted 19 January 2026   |   Confidential: for peer review only
Data availability
The Z-scan traces are provided as Supplementary Data 1. Other data are available from the 
corresponding author on request. The authors declare no competing interests.
References
[1] R. W. Boyd, Nonlinear Optics, 3rd ed. (Academic Press, 2008).
[2] D. Milam, Review and assessment of measured values of the nonlinear refractive-index coefficient of fused 
silica, Appl. Opt. 37, 546–550 (1998).
[3] H. Zhang, S. Virally, Q. Bao, L. K. Ping, S. Massar, N. Godbout, P. Kockaert, Z-scan measurement of the 
nonlinear refractive index of graphene, Opt. Lett. 37, 1856–1858 (2012).
[4] Q. H. Wang, K. Kalantar-Zadeh, A. Kis, J. N. Coleman, M. S. Strano, Electronics and optoelectronics of two-
dimensional transition metal dichalcogenides, Nat. Nanotechnol. 7, 699–712 (2012).
[5] K. F. Mak, C. Lee, J. Hone, J. Shan, T. F. Heinz, Atomically thin MoS2: a new direct-gap semiconductor, 
Phys. Rev. Lett. 105, 136805 (2010).
[6] W. Zhao et al., Evolution of electronic structure in atomically thin sheets of WS2 and WSe2, ACS Nano 7, 791–
797 (2013).
[7] J. N. Coleman et al., Two-dimensional nanosheets produced by liquid exfoliation of layered materials, Science 
331, 568–571 (2011).
[8] R. J. Smith et al., Large-scale exfoliation of inorganic layered compounds in aqueous surfactant solutions, 
Adv. Mater. 23, 3944–3948 (2011).
[9] K. Wang et al., Ultrafast saturable absorption of two-dimensional MoS2 nanosheets, ACS Nano 7, 9260–9267 
(2013).
[10] K.-G. Zhou et al., Size-dependent nonlinear optical properties of atomically thin transition metal 
dichalcogenide nanosheets, Small 11, 694–701 (2015).
[11] M. Sheik-Bahae, A. A. Said, T.-H. Wei, D. J. Hagan, E. W. Van Stryland, Sensitive measurement of optical 
nonlinearities using a single beam, IEEE J. Quantum Electron. 26, 760–769 (1990).
[12] M. Sheik-Bahae, A. A. Said, E. W. Van Stryland, High-sensitivity, single-beam n2 measurements, Opt. Lett. 
14, 955–957 (1989).
[13] C. Backes et al., Production of highly monolayer enriched dispersions of liquid-exfoliated nanosheets by 
liquid cascade centrifugation, ACS Nano 10, 1589–1601 (2016).
[14] R. A. Ganeev et al., Nonlinear refraction in CS2, Appl. Phys. B 78, 433–438 (2004).
[15] G. I. Stegeman, E. M. Wright, All-optical waveguide switching, Opt. Quantum Electron. 22, 95–122 (1990).
8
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
188
189
190
191
192
193
194
195
196
197
198
199
```

## JAPM-2026-0147\_SuppData1.xlsx

[Open the file](inputs/JAPM-2026-0147_SuppData1.xlsx) · Excel workbook, 18 KB

**Sheet: README**

| Supplementary Data 1 - Z-scan traces |   |
|---|---|
| Maldonado et al., submitted to Journal of Applied Photonic Materials, JAPM-2026-0147 |   |
| Sheet | Contents |
| conc\_series | c = 0.02 to 0.10 mg/mL at 30 mW, 80 MHz; plus water/SC blank at 30 mW |
| power\_series | c = 0.10 mg/mL, 5 to 30 mW, 80 MHz |
| 1MHz\_scan | c = 0.10 mg/mL, pulse picker at 1 MHz, 0.375 nJ per pulse (see Supplementary Section S3) |
| z in mm, negative z is before focus (laser side). Sample: 1 mm cuvette. |   |
| CA = closed aperture, S = 0.10; OA = open aperture. CA and OA each normalized to the mean of the three outermost points at either end. |   |
| ratio = CA/OA, renormalized the same way. Mean of three consecutive passes on one fill of the cuvette. |   |

**Sheet: conc\_series**

| z (mm) | 0.02 mg/mL CA | 0.02 mg/mL OA | 0.02 mg/mL ratio | 0.04 mg/mL CA | 0.04 mg/mL OA | 0.04 mg/mL ratio | 0.06 mg/mL CA | 0.06 mg/mL OA | 0.06 mg/mL ratio | 0.08 mg/mL CA | 0.08 mg/mL OA | 0.08 mg/mL ratio | 0.10 mg/mL CA | 0.10 mg/mL OA | 0.10 mg/mL ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -12 | 1.0146 | 1.0012 | 1.0134 | 1.0244 | 1.0014 | 1.023 | 1.0385 | 0.9999 | 1.0387 | 1.0509 | 1.0003 | 1.0505 | 1.062 | 0.9984 | 1.0637 |
| -11.5 | 1.0171 | 0.9995 | 1.0176 | 1.0319 | 0.9999 | 1.032 | 1.0417 | 1.0057 | 1.0359 | 1.0576 | 1.0006 | 1.057 | 1.072 | 1.0015 | 1.0704 |
| -11 | 1.0151 | 0.9991 | 1.0161 | 1.0336 | 1.0011 | 1.0326 | 1.0458 | 0.9995 | 1.0463 | 1.0596 | 0.9987 | 1.0609 | 1.0725 | 1.0005 | 1.072 |
| -10.5 | 1.0158 | 0.9961 | 1.0199 | 1.0254 | 1.0011 | 1.0243 | 1.0521 | 0.9998 | 1.0524 | 1.0656 | 1.0024 | 1.063 | 1.0821 | 1.005 | 1.0767 |
| -10 | 1.0189 | 1.001 | 1.0179 | 1.0264 | 0.997 | 1.0295 | 1.0496 | 0.9989 | 1.0508 | 1.0621 | 1.0033 | 1.0587 | 1.079 | 1.0019 | 1.077 |
| -9.5 | 1.0197 | 0.9977 | 1.0221 | 1.0361 | 0.9979 | 1.0383 | 1.0518 | 0.9983 | 1.0537 | 1.065 | 1.0006 | 1.0643 | 1.0814 | 1.002 | 1.0792 |
| -9 | 1.0198 | 1.0006 | 1.0192 | 1.0361 | 0.9994 | 1.0367 | 1.0564 | 0.9982 | 1.0585 | 1.0608 | 1.0021 | 1.0586 | 1.0989 | 1.0043 | 1.0942 |
| -8.5 | 1.0134 | 0.9978 | 1.0156 | 1.0334 | 1 | 1.0334 | 1.0568 | 1.0017 | 1.055 | 1.0763 | 0.9995 | 1.0769 | 1.0956 | 1.0042 | 1.0911 |
| -8 | 1.0179 | 0.9988 | 1.0191 | 1.0378 | 1 | 1.0378 | 1.0597 | 1.0013 | 1.0584 | 1.0721 | 1.0003 | 1.0718 | 1.0915 | 1.0012 | 1.0901 |
| -7.5 | 1.0199 | 1.0027 | 1.0171 | 1.0414 | 0.9996 | 1.0419 | 1.0605 | 0.9975 | 1.0632 | 1.0748 | 0.9982 | 1.0767 | 1.1054 | 1.0006 | 1.1047 |
| -7 | 1.0253 | 0.9979 | 1.0274 | 1.0474 | 0.9987 | 1.0488 | 1.0707 | 0.9961 | 1.075 | 1.0918 | 0.9994 | 1.0925 | 1.1055 | 1.0019 | 1.1033 |
| -6.5 | 1.0236 | 0.9982 | 1.0255 | 1.0476 | 1.0001 | 1.0476 | 1.0698 | 1.0016 | 1.0681 | 1.0858 | 1.0015 | 1.0842 | 1.1164 | 1.0035 | 1.1126 |
| -6 | 1.023 | 0.9995 | 1.0235 | 1.0502 | 1.0002 | 1.0501 | 1.0697 | 1.0019 | 1.0678 | 1.0879 | 0.9988 | 1.0892 | 1.125 | 1.0021 | 1.1227 |
| -5.5 | 1.0275 | 0.9965 | 1.0311 | 1.0531 | 0.9995 | 1.0536 | 1.0789 | 0.9996 | 1.0794 | 1.0957 | 1.0036 | 1.0917 | 1.1253 | 1.0026 | 1.1224 |
| -5 | 1.0287 | 1.0001 | 1.0286 | 1.0536 | 1.0013 | 1.0522 | 1.0813 | 1.0005 | 1.0808 | 1.1018 | 1.0037 | 1.0977 | 1.1235 | 1.005 | 1.1179 |
| -4.5 | 1.024 | 1.0002 | 1.0238 | 1.0559 | 0.9998 | 1.0561 | 1.0783 | 1.0008 | 1.0775 | 1.1069 | 1.0019 | 1.1048 | 1.1422 | 1.006 | 1.1354 |
| -4 | 1.0324 | 0.9997 | 1.0327 | 1.058 | 1.0004 | 1.0576 | 1.0901 | 0.9995 | 1.0907 | 1.1181 | 1.0043 | 1.1132 | 1.1494 | 1.0034 | 1.1455 |
| -3.5 | 1.0296 | 0.9988 | 1.0309 | 1.0636 | 1.0013 | 1.0623 | 1.0896 | 0.9992 | 1.0906 | 1.1197 | 1.0017 | 1.1177 | 1.15 | 1.0029 | 1.1467 |
| -3 | 1.0332 | 1.0004 | 1.0327 | 1.0603 | 1 | 1.0603 | 1.0938 | 1.0026 | 1.0911 | 1.1294 | 1.0021 | 1.1271 | 1.1507 | 1.0043 | 1.1458 |
| -2.5 | 1.0344 | 0.9995 | 1.0349 | 1.0572 | 1.0046 | 1.0524 | 1.0987 | 1.0044 | 1.0939 | 1.1254 | 1.0018 | 1.1233 | 1.1519 | 1.0057 | 1.1454 |
| -2 | 1.0277 | 1.0005 | 1.0271 | 1.0651 | 1.0005 | 1.0646 | 1.0963 | 1.004 | 1.0921 | 1.1223 | 1.0068 | 1.1147 | 1.1435 | 1.0096 | 1.1326 |
| -1.5 | 1.0338 | 1.0001 | 1.0338 | 1.058 | 1.0041 | 1.0537 | 1.086 | 1.0073 | 1.0782 | 1.0983 | 1.0073 | 1.0903 | 1.1294 | 1.0104 | 1.1178 |
| -1 | 1.0189 | 1.0033 | 1.0156 | 1.0536 | 1.0016 | 1.052 | 1.066 | 1.007 | 1.0587 | 1.0787 | 1.0138 | 1.064 | 1.1003 | 1.0121 | 1.0871 |
| -0.5 | 1.0171 | 1.0019 | 1.0152 | 1.0286 | 1.0049 | 1.0236 | 1.0413 | 1.0066 | 1.0346 | 1.045 | 1.0145 | 1.03 | 1.0551 | 1.0171 | 1.0374 |
| 0 | 1.0037 | 1.0047 | 0.999 | 0.9998 | 1.0039 | 0.9959 | 0.9948 | 1.0097 | 0.9852 | 0.994 | 1.0132 | 0.981 | 0.993 | 1.0184 | 0.9751 |
| 0.5 | 0.9879 | 1.001 | 0.9869 | 0.9752 | 1.0042 | 0.9712 | 0.9689 | 1.0076 | 0.9617 | 0.9489 | 1.012 | 0.9377 | 0.9348 | 1.0136 | 0.9223 |
| 1 | 0.984 | 1.0016 | 0.9824 | 0.9665 | 1.0075 | 0.9594 | 0.9399 | 1.0051 | 0.9351 | 0.9158 | 1.0109 | 0.906 | 0.894 | 1.0155 | 0.8804 |
| 1.5 | 0.971 | 1.0003 | 0.9707 | 0.9517 | 1.0025 | 0.9494 | 0.9187 | 1.0064 | 0.9129 | 0.8988 | 1.0054 | 0.894 | 0.8712 | 1.0117 | 0.8611 |
| 2 | 0.9652 | 1.002 | 0.9632 | 0.9378 | 1.0028 | 0.9352 | 0.9077 | 1.0048 | 0.9034 | 0.8869 | 1.0067 | 0.881 | 0.8629 | 1.0074 | 0.8566 |
| 2.5 | 0.9696 | 1.003 | 0.9667 | 0.9394 | 1.0006 | 0.9388 | 0.9114 | 1.0011 | 0.9105 | 0.8832 | 1.0082 | 0.876 | 0.8598 | 1.0059 | 0.8548 |
| 3 | 0.966 | 1.002 | 0.9641 | 0.9417 | 1.0043 | 0.9377 | 0.9116 | 1.0009 | 0.9108 | 0.8828 | 1.0034 | 0.8798 | 0.8581 | 1.0054 | 0.8535 |
| 3.5 | 0.9701 | 1.0034 | 0.9668 | 0.9476 | 1.0061 | 0.9419 | 0.9109 | 1.0012 | 0.9099 | 0.8903 | 1.0016 | 0.8888 | 0.862 | 1.0051 | 0.8576 |
| 4 | 0.9726 | 1.0012 | 0.9714 | 0.9434 | 0.9985 | 0.9448 | 0.9147 | 0.9978 | 0.9168 | 0.8954 | 1.0037 | 0.8921 | 0.8677 | 1.0045 | 0.8638 |
| 4.5 | 0.9787 | 0.9972 | 0.9815 | 0.9395 | 0.9973 | 0.9421 | 0.9229 | 1 | 0.923 | 0.898 | 1.0014 | 0.8968 | 0.8706 | 1.0026 | 0.8683 |
| 5 | 0.9732 | 1.0004 | 0.9728 | 0.9528 | 0.9985 | 0.9542 | 0.9265 | 0.9983 | 0.9282 | 0.9001 | 1.0022 | 0.8982 | 0.8699 | 1.0037 | 0.8667 |
| 5.5 | 0.9757 | 1.0019 | 0.9738 | 0.9473 | 1.0023 | 0.9451 | 0.9277 | 0.9998 | 0.9279 | 0.9051 | 1.0016 | 0.9037 | 0.891 | 1.0005 | 0.8906 |
| 6 | 0.9791 | 1.0013 | 0.9779 | 0.9539 | 0.9997 | 0.9542 | 0.9334 | 0.9983 | 0.935 | 0.9159 | 1.0007 | 0.9153 | 0.8939 | 0.9992 | 0.8946 |
| 6.5 | 0.9808 | 1.0001 | 0.9808 | 0.9507 | 0.9958 | 0.9547 | 0.9348 | 1.0008 | 0.9341 | 0.9168 | 1.0015 | 0.9154 | 0.8971 | 1.0054 | 0.8923 |
| 7 | 0.9783 | 1.0002 | 0.9782 | 0.9573 | 0.9974 | 0.9599 | 0.9327 | 0.9959 | 0.9366 | 0.9187 | 1.0006 | 0.9181 | 0.903 | 1.0011 | 0.9021 |
| 7.5 | 0.9834 | 1.0001 | 0.9833 | 0.9611 | 1.0002 | 0.961 | 0.9369 | 1.0034 | 0.9338 | 0.9232 | 1.0032 | 0.9202 | 0.9056 | 1.0005 | 0.9052 |
| 8 | 0.9768 | 0.9964 | 0.9803 | 0.9559 | 0.9994 | 0.9564 | 0.9442 | 0.9957 | 0.9484 | 0.927 | 0.9986 | 0.9283 | 0.9117 | 1.0027 | 0.9092 |
| 8.5 | 0.9795 | 0.9982 | 0.9813 | 0.9606 | 1.0024 | 0.9584 | 0.9448 | 1.0027 | 0.9424 | 0.9314 | 1.0041 | 0.9276 | 0.913 | 0.9991 | 0.9138 |
| 9 | 0.9797 | 1.0008 | 0.9789 | 0.9674 | 1 | 0.9675 | 0.9489 | 0.9995 | 0.9495 | 0.9344 | 1.0005 | 0.9339 | 0.9101 | 1.003 | 0.9074 |
| 9.5 | 0.9819 | 1.002 | 0.98 | 0.9656 | 0.9989 | 0.9667 | 0.953 | 0.9981 | 0.9548 | 0.9269 | 1.0052 | 0.9221 | 0.9163 | 1.0007 | 0.9157 |
| 10 | 0.9862 | 0.9982 | 0.988 | 0.9718 | 0.9985 | 0.9733 | 0.9483 | 1.0046 | 0.944 | 0.9344 | 1.0011 | 0.9333 | 0.9247 | 1 | 0.9247 |
| 10.5 | 0.9846 | 0.9987 | 0.9859 | 0.9677 | 0.9982 | 0.9695 | 0.949 | 0.9989 | 0.9501 | 0.9407 | 1.0008 | 0.9399 | 0.9308 | 0.9992 | 0.9315 |
| 11 | 0.9889 | 1.0005 | 0.9884 | 0.9668 | 0.9975 | 0.9693 | 0.9572 | 0.9997 | 0.9575 | 0.9426 | 1.0033 | 0.9395 | 0.925 | 0.9997 | 0.9253 |
| 11.5 | 0.9803 | 1.0005 | 0.9798 | 0.9679 | 0.9991 | 0.9688 | 0.9572 | 0.9969 | 0.9603 | 0.9415 | 0.9994 | 0.9421 | 0.9355 | 0.9976 | 0.9378 |
| 12 | 0.9839 | 0.9993 | 0.9846 | 0.9754 | 1.0011 | 0.9744 | 0.9596 | 0.9983 | 0.9614 | 0.9479 | 0.9977 | 0.95 | 0.933 | 1.0023 | 0.9308 |

… (more columns in the original file)

**Sheet: power\_series**

| z (mm) | 5 mW CA | 5 mW OA | 5 mW ratio | 10 mW CA | 10 mW OA | 10 mW ratio | 15 mW CA | 15 mW OA | 15 mW ratio | 20 mW CA | 20 mW OA | 20 mW ratio | 25 mW CA | 25 mW OA | 25 mW ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -12 | 1.0131 | 1.002 | 1.0112 | 1.0231 | 1.0033 | 1.0198 | 1.0382 | 0.9979 | 1.0404 | 1.0427 | 0.9992 | 1.0435 | 1.0586 | 0.9977 | 1.061 |
| -11.5 | 1.0141 | 0.9981 | 1.016 | 1.0301 | 1.0015 | 1.0286 | 1.036 | 0.9959 | 1.0402 | 1.0484 | 1.0036 | 1.0446 | 1.0556 | 1.0012 | 1.0542 |
| -11 | 1.014 | 1.001 | 1.013 | 1.0178 | 0.9958 | 1.0221 | 1.0343 | 1.0034 | 1.0307 | 1.0433 | 0.9979 | 1.0455 | 1.0652 | 1.0006 | 1.0645 |
| -10.5 | 1.0144 | 1.001 | 1.0134 | 1.0254 | 0.9991 | 1.0264 | 1.0424 | 1.0014 | 1.0409 | 1.0543 | 0.9964 | 1.0581 | 1.0677 | 1.0029 | 1.0646 |
| -10 | 1.0172 | 0.995 | 1.0224 | 1.019 | 1.0007 | 1.0183 | 1.0425 | 0.9996 | 1.0429 | 1.0498 | 1.0034 | 1.0462 | 1.0667 | 1.0001 | 1.0665 |
| -9.5 | 1.0114 | 0.997 | 1.0144 | 1.0343 | 1.0023 | 1.0319 | 1.0447 | 1.0031 | 1.0414 | 1.0561 | 0.9969 | 1.0594 | 1.0568 | 1.0017 | 1.055 |
| -9 | 1.0204 | 0.996 | 1.0245 | 1.0366 | 1.0001 | 1.0365 | 1.0471 | 0.9984 | 1.0487 | 1.0585 | 1.0008 | 1.0577 | 1.0693 | 0.9997 | 1.0696 |
| -8.5 | 1.016 | 0.9974 | 1.0187 | 1.0258 | 0.999 | 1.0269 | 1.0494 | 1.0026 | 1.0466 | 1.0536 | 1.0005 | 1.0531 | 1.0723 | 1.0031 | 1.069 |
| -8 | 1.0165 | 0.9985 | 1.018 | 1.0372 | 1.0026 | 1.0345 | 1.0479 | 1.0028 | 1.0449 | 1.0626 | 1.0012 | 1.0613 | 1.0818 | 1.0013 | 1.0804 |
| -7.5 | 1.0149 | 0.9996 | 1.0153 | 1.0385 | 0.9974 | 1.0412 | 1.0502 | 1.0007 | 1.0494 | 1.072 | 0.9974 | 1.0748 | 1.0768 | 1.0023 | 1.0743 |
| -7 | 1.012 | 0.9979 | 1.0141 | 1.03 | 0.9988 | 1.0312 | 1.0554 | 1.0016 | 1.0537 | 1.0679 | 0.9986 | 1.0694 | 1.0844 | 1.0025 | 1.0817 |
| -6.5 | 1.0201 | 0.9986 | 1.0215 | 1.0418 | 0.998 | 1.0439 | 1.0539 | 0.9988 | 1.0551 | 1.0803 | 0.9987 | 1.0817 | 1.0938 | 1.0034 | 1.0902 |
| -6 | 1.02 | 0.9974 | 1.0227 | 1.0394 | 0.9979 | 1.0417 | 1.0594 | 1.0023 | 1.0569 | 1.0779 | 1.0033 | 1.0744 | 1.0947 | 1.001 | 1.0936 |
| -5.5 | 1.0203 | 0.9982 | 1.0222 | 1.0392 | 0.9985 | 1.0408 | 1.0658 | 1.0004 | 1.0654 | 1.0862 | 1.0007 | 1.0854 | 1.1021 | 1.0047 | 1.0969 |
| -5 | 1.0194 | 0.9962 | 1.0233 | 1.041 | 0.9997 | 1.0413 | 1.0593 | 1.0002 | 1.0591 | 1.0935 | 0.9991 | 1.0945 | 1.12 | 1.0003 | 1.1197 |
| -4.5 | 1.0146 | 0.9997 | 1.015 | 1.0439 | 1.0011 | 1.0427 | 1.0678 | 1.002 | 1.0656 | 1.0905 | 0.9989 | 1.0917 | 1.1109 | 1.0031 | 1.1075 |
| -4 | 1.0223 | 1.0012 | 1.0211 | 1.0418 | 0.9984 | 1.0434 | 1.0694 | 1.0038 | 1.0653 | 1.0866 | 1.0011 | 1.0854 | 1.1164 | 1.0058 | 1.11 |
| -3.5 | 1.0241 | 0.9972 | 1.027 | 1.0509 | 1.0012 | 1.0496 | 1.0681 | 1.0028 | 1.065 | 1.1038 | 0.9971 | 1.1071 | 1.1262 | 1.0049 | 1.1207 |
| -3 | 1.0275 | 0.9974 | 1.0302 | 1.0467 | 1.0036 | 1.043 | 1.0789 | 1.0053 | 1.0731 | 1.1155 | 1.001 | 1.1144 | 1.1264 | 1.0034 | 1.1226 |
| -2.5 | 1.0305 | 0.9966 | 1.034 | 1.0567 | 1.0017 | 1.0549 | 1.079 | 1.0048 | 1.0738 | 1.1107 | 1.0056 | 1.1046 | 1.123 | 1.0047 | 1.1178 |
| -2 | 1.0213 | 0.9996 | 1.0217 | 1.0519 | 1.004 | 1.0477 | 1.0806 | 1.0073 | 1.0727 | 1.1 | 1.0044 | 1.0952 | 1.1312 | 1.0076 | 1.1226 |
| -1.5 | 1.0163 | 0.9954 | 1.0209 | 1.0366 | 1.0056 | 1.0309 | 1.061 | 1.0091 | 1.0514 | 1.0936 | 1.0055 | 1.0876 | 1.1119 | 1.0084 | 1.1026 |
| -1 | 1.023 | 0.9994 | 1.0237 | 1.0317 | 1.0045 | 1.0271 | 1.0522 | 1.0104 | 1.0413 | 1.0766 | 1.0076 | 1.0685 | 1.085 | 1.0135 | 1.0706 |
| -0.5 | 1.0146 | 0.9999 | 1.0147 | 1.0212 | 1.0042 | 1.0169 | 1.0317 | 1.0075 | 1.024 | 1.0413 | 1.0093 | 1.0317 | 1.0461 | 1.0112 | 1.0345 |
| 0 | 1.0002 | 1.0038 | 0.9965 | 1.0041 | 1.0072 | 0.9969 | 1.0037 | 1.0134 | 0.9904 | 1.0007 | 1.012 | 0.9889 | 0.9955 | 1.0167 | 0.9792 |
| 0.5 | 0.9919 | 1.0054 | 0.9865 | 0.9828 | 1.0057 | 0.9773 | 0.9775 | 1.0085 | 0.9692 | 0.9645 | 1.0074 | 0.9575 | 0.9526 | 1.0153 | 0.9383 |
| 1 | 0.9799 | 1.0018 | 0.9781 | 0.9668 | 1.0028 | 0.9641 | 0.9443 | 1.0056 | 0.9389 | 0.9306 | 1.0071 | 0.924 | 0.9174 | 1.0104 | 0.908 |
| 1.5 | 0.9802 | 0.9998 | 0.9804 | 0.9635 | 1.0053 | 0.9585 | 0.9386 | 1.0039 | 0.9349 | 0.9152 | 1.0043 | 0.9113 | 0.8926 | 1.0115 | 0.8824 |
| 2 | 0.9827 | 1.0013 | 0.9814 | 0.956 | 1.0012 | 0.9549 | 0.9338 | 1.008 | 0.9263 | 0.9052 | 1.002 | 0.9034 | 0.8816 | 1.0092 | 0.8735 |
| 2.5 | 0.9761 | 1.0002 | 0.976 | 0.9533 | 1.0023 | 0.951 | 0.9272 | 1.0033 | 0.9241 | 0.9037 | 1.0035 | 0.9005 | 0.8792 | 1.0041 | 0.8756 |
| 3 | 0.9704 | 0.9986 | 0.9717 | 0.9537 | 1.0037 | 0.9502 | 0.9279 | 0.9998 | 0.928 | 0.9051 | 1.0029 | 0.9025 | 0.8862 | 1.0054 | 0.8814 |
| 3.5 | 0.9773 | 0.9994 | 0.9779 | 0.9579 | 1.0006 | 0.9574 | 0.9298 | 1.0044 | 0.9257 | 0.9107 | 1.0015 | 0.9093 | 0.8839 | 1.0056 | 0.879 |
| 4 | 0.9797 | 1 | 0.9797 | 0.9589 | 1.0002 | 0.9587 | 0.9301 | 1.0047 | 0.9257 | 0.9208 | 1.0022 | 0.9188 | 0.891 | 1.0018 | 0.8894 |
| 4.5 | 0.988 | 0.9966 | 0.9914 | 0.958 | 1.0008 | 0.9573 | 0.9331 | 1.0012 | 0.932 | 0.9127 | 1.0039 | 0.9092 | 0.8932 | 1.0038 | 0.8898 |
| 5 | 0.9838 | 0.9986 | 0.9852 | 0.9574 | 1.0007 | 0.9567 | 0.9395 | 1.0008 | 0.9387 | 0.9188 | 0.9998 | 0.9191 | 0.8927 | 1.002 | 0.8909 |
| 5.5 | 0.9813 | 0.9989 | 0.9824 | 0.9661 | 0.9994 | 0.9667 | 0.9482 | 1.0025 | 0.9458 | 0.9305 | 0.9999 | 0.9306 | 0.9009 | 1.0025 | 0.8987 |
| 6 | 0.9837 | 1.0006 | 0.9831 | 0.9705 | 0.9985 | 0.972 | 0.9427 | 1.0007 | 0.942 | 0.9314 | 1.0006 | 0.9308 | 0.906 | 1.0013 | 0.9048 |
| 6.5 | 0.977 | 0.9968 | 0.9802 | 0.9632 | 0.9968 | 0.9663 | 0.9496 | 1.0025 | 0.9472 | 0.9215 | 0.9988 | 0.9227 | 0.9171 | 1.001 | 0.9161 |
| 7 | 0.984 | 0.9981 | 0.9859 | 0.9672 | 1.0016 | 0.9657 | 0.9519 | 1.001 | 0.9509 | 0.9325 | 1.0021 | 0.9305 | 0.9214 | 1.0015 | 0.92 |
| 7.5 | 0.9812 | 0.9977 | 0.9835 | 0.9721 | 1.0007 | 0.9714 | 0.9498 | 1.0043 | 0.9456 | 0.9388 | 0.9977 | 0.941 | 0.9177 | 1.0009 | 0.9169 |
| 8 | 0.9844 | 0.9985 | 0.9859 | 0.9704 | 0.9989 | 0.9715 | 0.9549 | 1.0032 | 0.9518 | 0.9437 | 1.0009 | 0.9429 | 0.9262 | 1.0008 | 0.9254 |
| 8.5 | 0.9862 | 0.9986 | 0.9876 | 0.9741 | 0.9969 | 0.9772 | 0.9548 | 1.0015 | 0.9533 | 0.94 | 0.9988 | 0.9411 | 0.9236 | 1.0019 | 0.9218 |
| 9 | 0.991 | 1.0024 | 0.9886 | 0.9776 | 1.0013 | 0.9764 | 0.9633 | 0.9992 | 0.964 | 0.9431 | 0.9997 | 0.9433 | 0.9317 | 1.0009 | 0.9308 |
| 9.5 | 0.9771 | 1.0001 | 0.977 | 0.9693 | 0.9998 | 0.9696 | 0.9627 | 1.0014 | 0.9613 | 0.9479 | 0.9978 | 0.95 | 0.9313 | 1.002 | 0.9294 |
| 10 | 0.99 | 0.997 | 0.993 | 0.9714 | 0.9991 | 0.9723 | 0.958 | 1.0022 | 0.9559 | 0.9535 | 1.0022 | 0.9514 | 0.9446 | 1.0021 | 0.9426 |
| 10.5 | 0.9915 | 0.9989 | 0.9926 | 0.9692 | 1.0023 | 0.9669 | 0.9696 | 1.0013 | 0.9683 | 0.9595 | 0.9985 | 0.9609 | 0.931 | 1.0002 | 0.9308 |
| 11 | 0.9846 | 0.9984 | 0.9862 | 0.9793 | 0.9992 | 0.9801 | 0.9609 | 1.0007 | 0.9601 | 0.9507 | 0.9997 | 0.951 | 0.9368 | 1.0024 | 0.9345 |
| 11.5 | 0.9895 | 0.9982 | 0.9912 | 0.9773 | 1.0014 | 0.976 | 0.9621 | 1.0026 | 0.9596 | 0.9519 | 1.0002 | 0.9518 | 0.9416 | 0.9993 | 0.9423 |
| 12 | 0.9847 | 1.0023 | 0.9825 | 0.9723 | 0.999 | 0.9733 | 0.9686 | 0.9996 | 0.9689 | 0.963 | 0.9994 | 0.9636 | 0.9422 | 0.9988 | 0.9434 |

… (more columns in the original file)

**Sheet: 1MHz\_scan**

| z (mm) | 1 MHz CA | 1 MHz OA | 1 MHz ratio |
|---|---|---|---|
| -12 | 0.9985 | 1.0023 | 0.9962 |
| -11.5 | 1.0017 | 1.002 | 0.9998 |
| -11 | 1.0019 | 0.9979 | 1.0041 |
| -10.5 | 1.0021 | 1.0029 | 0.9992 |
| -10 | 1.0074 | 0.999 | 1.0084 |
| -9.5 | 1.0038 | 1.0009 | 1.0029 |
| -9 | 1.0048 | 1.0004 | 1.0044 |
| -8.5 | 1.0036 | 0.9999 | 1.0037 |
| -8 | 1.0003 | 0.9986 | 1.0017 |
| -7.5 | 1.0046 | 1.0046 | 1 |
| -7 | 1.007 | 1.0009 | 1.0061 |
| -6.5 | 1.0049 | 1.0036 | 1.0014 |
| -6 | 1.0027 | 1 | 1.0026 |
| -5.5 | 1.0005 | 1.0026 | 0.9979 |
| -5 | 1.0117 | 1.001 | 1.0108 |
| -4.5 | 1.003 | 1.003 | 1 |
| -4 | 1.0035 | 1.0045 | 0.999 |
| -3.5 | 1.0022 | 1.002 | 1.0002 |
| -3 | 1.0091 | 1.0042 | 1.0049 |
| -2.5 | 1.0092 | 1.0064 | 1.0028 |
| -2 | 1.0069 | 1.0093 | 0.9976 |
| -1.5 | 1.0102 | 1.0114 | 0.9988 |
| -1 | 1.0127 | 1.0113 | 1.0014 |
| -0.5 | 1.0111 | 1.0129 | 0.9982 |
| 0 | 1.0084 | 1.0154 | 0.9932 |
| 0.5 | 1.01 | 1.0162 | 0.9939 |
| 1 | 1.0102 | 1.0141 | 0.9961 |
| 1.5 | 1.0039 | 1.0072 | 0.9967 |
| 2 | 1.004 | 1.0039 | 1 |
| 2.5 | 1.0074 | 1.0046 | 1.0027 |
| 3 | 1.0083 | 1.0049 | 1.0033 |
| 3.5 | 1.0066 | 1.0056 | 1.001 |
| 4 | 1.0041 | 1.0013 | 1.0028 |
| 4.5 | 1.0071 | 1.0018 | 1.0052 |
| 5 | 1.0008 | 1.0037 | 0.9971 |
| 5.5 | 1.0017 | 1.0002 | 1.0015 |
| 6 | 1.0011 | 1.0028 | 0.9983 |
| 6.5 | 1.005 | 1.0039 | 1.0011 |
| 7 | 0.9987 | 1.0029 | 0.9959 |
| 7.5 | 0.9998 | 1.004 | 0.9957 |
| 8 | 1.0074 | 1.0002 | 1.0072 |
| 8.5 | 0.9995 | 0.9981 | 1.0014 |
| 9 | 0.9944 | 1.0035 | 0.991 |
| 9.5 | 1.004 | 1.002 | 1.002 |
| 10 | 1.0048 | 1.003 | 1.0018 |
| 10.5 | 0.9977 | 1.0008 | 0.9969 |
| 11 | 0.9977 | 0.9984 | 0.9993 |
| 11.5 | 0.9988 | 0.9996 | 0.9992 |
| 12 | 1.0013 | 0.9998 | 1.0016 |

## JAPM-2026-0147\_Supplementary.pdf

[Open the file](inputs/JAPM-2026-0147_Supplementary.pdf) · PDF, 211 KB

```
--- page 1 of 3 ---
JAPM-2026-0147   |   Supplementary Information   |   Confidential: for peer review only
Supplementary Information
Giant Electronic Kerr Nonlinearity of Few-Layer WS2 Nanosheet 
Dispersions Measured by Femtosecond Z-Scan
Piotr Maldonado1,*, Selam Daniels2, Luis Mason1, Sanjay Vandenberg1
S1. Nanosheet thickness
Samples for AFM were made by drop-casting diluted dispersion onto Si/SiO2 at 80 °C and rinsing with 
water. Figure S1 shows the distribution of apparent thickness for 142 nanosheets taken from the 0.10 
mg/mL dispersion. The mean is 4.1 nm and the standard deviation is 1.5 nm. No correction was made 
for residual surfactant.
Figure S1. Histogram of apparent AFM thickness (142 nanosheets).
S2. Power series and fit parameters
Figure S2 shows the divided closed-aperture traces for the 0.10 mg/mL dispersion at six average 
powers, with fits to Eq. (1) of the main text. Table S1 lists the parameters of all fits. In the OA fits to 
Eq. (4), z0 was fitted separately. Entries marked n.d. could not be determined because the OA signal 
was too weak. The 30 mW trace is common to both series.
1

--- page 2 of 3 ---
JAPM-2026-0147   |   Supplementary Information   |   Confidential: for peer review only
Figure S2. Divided Z-scan traces at c = 0.10 mg/mL for six average powers. Lines are fits to Eq. (1).
Table S1. Fit parameters. The 30 mW entry of the power series is the c = 0.10 mg/mL entry of the concentration 
series.
Series
c 
(mg/mL)
P (mW)
I0 (GW/cm²)
ΔΦ0 (rad)
z0, CA/OA 
fit (mm)
z0, OA fit 
(mm)
R2
Conc.
0.02
30
0.213
−0.171 ± 0.006
3.8 ± 0.2
n.d.
0.965
Conc.
0.04
30
0.213
−0.328 ± 0.008
3.9 ± 0.1
n.d.
0.981
Conc.
0.06
30
0.213
−0.488 ± 0.011
3.9 ± 0.1
1.5 ± 0.3
0.983
Conc.
0.08
30
0.213
−0.628 ± 0.013
3.9 ± 0.1
1.8 ± 0.2
0.985
Conc.
0.10
30
0.213
−0.778 ± 0.015
3.9 ± 0.1
2.1 ± 0.2
0.987
Power
0.10
5
0.036
−0.131 ± 0.007
3.9 ± 0.3
n.d.
0.908
Power
0.10
10
0.071
−0.250 ± 0.007
4.1 ± 0.1
n.d.
0.972
Power
0.10
15
0.107
−0.386 ± 0.009
4.0 ± 0.1
2.4 ± 0.4
0.982
Power
0.10
20
0.142
−0.532 ± 0.012
3.8 ± 0.1
1.3 ± 0.2
0.984
Power
0.10
25
0.178
−0.651 ± 0.014
3.9 ± 0.1
2.2 ± 0.2
0.984
S3. Scan at reduced repetition rate
After the main series, a scan was made on the 0.10 mg/mL dispersion with a pulse picker placed after 
the oscillator, to check that the sample had not been altered by extended exposure at 80 MHz. The 
repetition rate was 1 MHz and the pulse energy at the sample was kept at 0.375 nJ, with the same lens, 
cuvette and aperture. The average power was 0.375 mW. The open-aperture peak was reproduced. No 
closed-aperture signal was resolved above the noise (Fig. S3). We attribute this to the lower average 
power reaching the closed-aperture detector, and all measurements in the main text were therefore made 
at 80 MHz.
2

--- page 3 of 3 ---
JAPM-2026-0147   |   Supplementary Information   |   Confidential: for peer review only
Figure S3. Divided (CA/OA) trace at 1 MHz repetition rate, 0.375 nJ per pulse, c = 0.10 mg/mL.
S4. Supplementary Data 1
The file JAPM-2026-0147_SuppData1.xlsx contains the normalized CA, OA and divided traces for the 
concentration series, the water/SC blank, the power series and the 1 MHz scan.
3
```

## JAPM\_Guide\_for\_Reviewers.pdf

[Open the file](inputs/JAPM_Guide_for_Reviewers.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Journal of Applied Photonic Materials  |  Guide for Reviewers, September 2025
Guide for Reviewers
Thank you for reviewing for JAPM. The journal publishes experimental and applied work on the optical 
properties of materials and their use in devices. Our readers are physicists, materials scientists and 
engineers in universities and industry. This guide sets out what the editors need from a report.
Confidentiality and anonymity
JAPM uses single-anonymized review. Reviewers know who the authors are, and the authors are not told 
who the reviewers are. Please do not put your name, your employer or other identifying remarks in the 
comments for the authors. The manuscript and its supplementary files are confidential until publication and 
must not be shared outside the review.
What to assess

Are the methods suitable, and are they described well enough for another laboratory to repeat the work?

Are the data, including the supplementary files, consistent with one another and with the conclusions?

Are the calculations and the treatment of uncertainty correct?

Is the advance over earlier work clear and fairly stated?

Is the relevant literature cited?

Are the text, figures and tables clear?
Writing the report

Begin with a short summary of the paper in your own words, and your overall view of it, including its 
strengths.

Number every point. Keep major points, which affect the conclusions, apart from minor ones.

Refer to line, figure, table and equation numbers.

Give reasons. Where you think something is wrong, show the estimate, calculation or published source 
that leads you to that view.

Say what the authors could do to resolve each major point. Separate what is essential from what is only 
desirable.

Be courteous and direct. Comment on the work and not on the authors.

Do not state your recommendation in the comments for the authors. The editor makes the decision.
Most reports on full research articles are between one and three pages. Please do not correct the English 
line by line.
Recommendations
Accept
Publishable as it stands, or after copy-editing.
Minor revision
The conclusions are sound. Small corrections or clarifications are needed, 
which the editor can check.
Major revision
The main conclusions are probably sound, but further analysis or a small 
number of added measurements is needed to secure them. Authors have 90 
days, and the revised paper returns to the reviewers.
Reject, new submission 
invited
The main conclusion is not supported by the evidence presented. The topic 
suits the journal, but substantial new experiments or a different interpretation 
would be needed. A later version is handled as a new submission.
Reject
The work is outside the scope, offers no useful advance, or has faults that 
further work would not remedy.

--- page 2 of 2 ---
Journal of Applied Photonic Materials  |  Guide for Reviewers, September 2025
Confidential comments to the editor
Use this section for a brief, frank explanation of your recommendation, the points that weigh most with you, 
any limits to your expertise, and any concern that should not go to the authors. It should agree with what you 
tell the authors. A paragraph or two is enough.
Returning the report
Please use the Reviewer Report Form (Form R-2) and return it as a Word document to reviews@japm-
journal.org by the date in your invitation.
```

## JAPM\_Reviewer\_Report\_Form.docx

[Open the file](inputs/JAPM_Reviewer_Report_Form.docx) · Word document, 38 KB

#### 1. Manuscript and reviewer

| **Manuscript no.**                                 | JAPM-2026-0147                                                                                           |
|----------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| **Title**                                          | Giant Electronic Kerr Nonlinearity of Few-Layer WS2 Nanosheet Dispersions Measured by Femtosecond Z-Scan |
| **Corresponding author**                           | P. Maldonado, Kestrel Bay University                                                                     |
| **Article type**                                   | Research Article                                                                                         |
| **Review round**                                   | First                                                                                                    |
| **Handling editor**                                | Stephanie Chapman                                                                                        |
| **Report due**                                     | 20 February 2026                                                                                         |
| **Reviewer name and affiliation**                  |                                                                                                          |
| **Date of report**                                 |                                                                                                          |
| **Competing interests (write "None" or describe)** |                                                                                                          |

*Only Section 4 is sent to the authors. The other sections are seen by the editors only.*

#### 2. Ratings

Mark one box in each row. 1 = poor, 3 = acceptable, 5 = excellent.

| **Criterion**               | **1** | **2** | **3** | **4** | **5** |
|-----------------------------|-------|-------|-------|-------|-------|
| Originality                 | ☐     | ☐     | ☐     | ☐     | ☐     |
| Technical soundness         | ☐     | ☐     | ☐     | ☐     | ☐     |
| Support for the conclusions | ☐     | ☐     | ☐     | ☐     | ☐     |
| Significance to the field   | ☐     | ☐     | ☐     | ☐     | ☐     |
| Clarity and presentation    | ☐     | ☐     | ☐     | ☐     | ☐     |
| Coverage of previous work   | ☐     | ☐     | ☐     | ☐     | ☐     |

#### 3. Recommendation

Mark one. See the Guide for Reviewers for definitions.

☐ Accept

☐ Minor revision

☐ Major revision

☐ Reject, new submission invited

☐ Reject

#### 4. Comments for the authors

##### 4a. Summary and overall assessment

\[Enter text\]

##### 4b. Major points (numbered)

\[Enter text\]

##### 4c. Minor points (numbered)

\[Enter text\]

#### 5. Confidential comments to the editor

\[Enter text\]

Willing to review a revised or new version? ☐ Yes ☐ No
