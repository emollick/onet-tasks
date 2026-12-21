# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JSS-26-0388.R1\_manuscript.pdf

[Open the file](inputs/JSS-26-0388.R1_manuscript.pdf) · PDF, 628 KB

```
--- page 1 of 9 ---
Manuscript JSS-26-0388.R1
Submitted to The Journal of Stellar Systems, 2026 July 20
1
Lynx I: A Dark-Matter-Dominated Ultra-Faint Dwarf Galaxy in the
Process of Tidal Disruption
Mei Perez1, Timothy Goldberg2, Isabella Garza1, Danielle Espinoza3, and Astrid Hollis2
1Department of Physics and Astronomy, Halvorsen State University, Duluth, MN
2Pinyon Crest Observatories, Durango, CO
3Center for Near-Field Cosmology, Tidewater Polytechnic Institute, Norfolk, VA
ABSTRACT
We present Keck/DEIMOS spectroscopy of 159 stars toward Lynx I, a compact, low-luminosity
stellar system (MV = −4.0, Rh = 36.5 pc) recently discovered at a heliocentric distance of 38 kpc. We
identify 26 red giant branch and subgiant members and three horizontal branch stars. From 25
members we measure a systemic velocity of 107.4 ± 0.9 km s−1 and a resolved velocity dispersion of
4.15+0.78
−0.62 km s−1. The implied mass within the half-light radius is (7.8+3.1
−2.5) × 105 M⊙, and the
mass-to-light ratio is 460+210
−180 M⊙/L⊙, so that Lynx I is strongly dominated by dark matter. The
velocities show a gradient of −0.91 ± 0.39 km s−1 arcmin−1 along the optical major axis, the signature
expected of a satellite that is being stretched by the Galactic tide. The mean metallicity is [Fe/H] =
−2.32 ± 0.16 with an internal spread of 0.54+0.14
−0.10 dex, confirming that Lynx I is a galaxy and not a
star cluster. With log10 J(0.5°) = 18.8 ± 0.35 (GeV2 cm−5), Lynx I ranks among the ten most
promising known targets for the indirect detection of dark matter annihilation, and we urge that it be
included in forthcoming gamma-ray searches.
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
Keywords: Dwarf galaxies – Local Group – Stellar kinematics – Dark matter
1. INTRODUCTION
13
The faintest satellites of the Milky Way are the least luminous, most metal-poor and most
dark-matter-dominated galaxies known (Simon 2019). They set the lower boundary of galaxy
formation, and their number, internal motions and chemical abundances bear on the nature of dark
matter on small scales (Bullock & Boylan-Kolchin 2017). Wide-field imaging surveys have raised the
census of candidates to more than sixty, but imaging alone cannot say whether a given candidate is a
galaxy or a star cluster. At MV > −5 the two populations approach each other in size and luminosity,
and the distinction must be made with spectroscopy.
14
15
16
17
18
19
20
Willman & Strader (2012) proposed that a system be called a galaxy when its properties cannot be
explained by baryons and Newtonian gravity. In practice two observations are used: a velocity
dispersion larger than the stars alone can supply, and a spread in iron abundance, which shows that the
system was able to retain supernova ejecta and form more than one generation of stars.
21
22
23
24
Lynx I was discovered by Goldberg et al. (2024) as an overdensity of old, metal-poor stars in deep
g- and r-band imaging. They derived a distance of 38 ± 2 kpc, an absolute magnitude MV = −4.0 ± 0.3,
a projected half-light radius along the major axis Rh = 3.3 ± 0.4 arcmin, or 36.5 pc, an ellipticity of 0.3
and a major-axis position angle of 80°. These values place it in the region of overlap between the
25
26
27
28

--- page 2 of 9 ---
Manuscript JSS-26-0388.R1
Submitted to The Journal of Stellar Systems, 2026 July 20
2
faintest dwarfs and extended clusters. In this paper we present the first spectroscopy of Lynx I.
29
2. OBSERVATIONS AND DATA REDUCTION
30
2.1. Target Selection
31
Targets were drawn from the photometric catalog of Goldberg et al. (2024), corrected for
extinction with the maps and coefficients of Schlafly & Finkbeiner (2011). First priority went to stars
within 0.1 mag of a metal-poor isochrone shifted to the distance of Lynx I, with proper motions in
Gaia DR3 (Gaia Collaboration et al. 2023), where available, consistent with a common motion.
Remaining space on each mask was filled with stars at larger color offsets. Where the geometry of the
masks allowed, we repeated stars from one mask to the next.
32
33
34
35
36
37
2.2. Spectroscopy
38
We observed four multislit masks with the DEIMOS spectrograph (Faber et al. 2003) on the Keck
II telescope between 2023 February and 2024 March (Table 1). We used the 1200 line mm−1 grating
blazed at 7500 Å, an OG550 order-blocking filter and 0.7 arcsec slits, for a resolving power R ≈ 6500
near 8500 Å. Masks L1, L2 and L4 were centered close to the system. Mask L3 was placed 4 arcmin
to the east, with its long axis north–south, to follow the outer members along the major axis on that
side.
39
40
41
42
43
44
Table 1. Log of DEIMOS Observations
Mask
UT Date
MJD
(mid)
Mask Center
(J2000)
PA
(deg)
Exposure
(s)
Seeing
(arcsec)
Air-
mass
vcorr
(km s−1)
Stars
L1
2023 Feb 19
59994.4125
09 05 31.5 +41 22 18
90
5 × 1800
0.7
1.08
−10.86
52
L2
2023 Feb 20
59995.4292
09 05 30.5 +41 22 18
0
4 × 1800
0.8
1.10
−11.35
49
L3
2024 Jan 12
60321.5083
09 05 55.5 +41 22 18
0
4 × 1800
1.0
1.08
+2.86
57
L4
2024 Mar 9
60378.3708
09 05 36.9 +41 22 18
45
5 × 1800
0.8
1.09
−18.34
53
Note. MJD is the mid-point of the exposure sequence. vcorr is the heliocentric correction applied to the mask, in the sense
vhelio = vobs + vcorr. "Stars" counts stars with a measured velocity.
2.3. Reduction and Radial Velocities
45
We reduced the data with the DEEP2 pipeline (Cooper et al. 2012; Newman et al. 2013), adapted
for stellar spectra. Velocities were measured by fitting each one-dimensional spectrum against a
library of high signal-to-noise DEIMOS template spectra of metal-poor giants, subgiants and
horizontal branch stars observed in the same configuration, following Simon & Geha (2007). To
remove the shift caused by imperfect centering of a star in its slit we fitted the telluric A-band in each
spectrum with a telluric template and subtracted the resulting velocity (Sohn et al. 2007; Simon &
Geha 2007).
46
47
48
49
50
51
52
The velocities were then moved to the heliocentric frame. One correction was computed for each
mask, at the mid-point of its exposure sequence, from the dates and times in our observing log. The
corrections vary by less than 0.2 km s−1 within a mask sequence and are listed in Table 1. We
obtained velocities for 159 unique stars, of which 50 were observed on more than one mask. The
individual measurements are given in Table 2.
53
54
55
56
57

--- page 3 of 9 ---
Manuscript JSS-26-0388.R1
Submitted to The Journal of Stellar Systems, 2026 July 20
3
Table 2. Individual Velocity Measurements
ID
R.A.
Decl.
Mask
MJD
S/N
vhelio
εrand
LynI-040
09 05 26.29
+41 17 13.6
L2
59995.4292
5.8
-35.3
2.51
LynI-041
09 05 26.93
+41 23 19.9
L1
59994.4125
40.3
109.4
0.74
LynI-041
09 05 26.93
+41 23 19.9
L4
60378.3708
37.6
110.2
0.85
LynI-042
09 05 27.42
+41 20 52.2
L2
59995.4292
9.6
-136.9
1.54
LynI-043
09 05 27.63
+41 23 32.8
L1
59994.4125
12.8
-16.0
1.52
LynI-043
09 05 27.63
+41 23 32.8
L2
59995.4292
12.2
-16.4
1.58
LynI-044
09 05 28.00
+41 26 30.8
L2
59995.4292
21.4
-42.1
1.09
LynI-045
09 05 28.21
+41 16 04.5
L2
59995.4292
16.5
42.3
1.13
Note. A portion is shown for guidance. The full table, with 211 measurements of 159 stars, is available in machine-readable
form. Velocities and random uncertainties are in km s−1. S/N is per Å near 8500 Å.
2.4. Velocity Uncertainties
58
Random uncertainties were estimated from 1000 Monte Carlo realizations of each spectrum, in
which noise was added according to the variance array and the velocity was remeasured. DEIMOS
velocities are known to carry an additional systematic error that does not decrease with
signal-to-noise. We adopt a systematic floor of 1.5 km s−1, following Kirby et al. (2015), and add it in
quadrature to the random uncertainty of every measurement. Table 2 lists the random uncertainties
alone. Table 3 lists the combined velocity and its uncertainty for each member, as used in Section 4.
59
60
61
62
63
64
3. MEMBERSHIP
65
A star is accepted as a member of Lynx I if (1) its extinction-corrected color lies within 0.10 mag
of the metal-poor isochrone in Figure 1; (2) its Gaia DR3 proper motion, where one exists, agrees
within 3σ with the mean motion of the system, (μα cos δ, μδ) = (−0.32, −1.05) mas yr−1; and (3) its
heliocentric velocity is within 25 km s−1 of 108 km s−1. The velocity peak of Lynx I is well separated
from the bulk of the Milky Way foreground (Figure 3, left), and the three criteria together yield 26
members on the red giant branch and subgiant branch. Three horizontal branch stars also satisfy the
criteria. Their broad Paschen lines give velocity uncertainties of 7–8 km s−1 and we do not use them
further.
66
67
68
69
70
71
72
73
We do not cut on parallax. At 38 kpc the expected parallax is 0.026 mas, smaller than the Gaia
uncertainty of any star in the sample, so parallax carries no information on the distance of individual
members. One star, LynI-077, is redder than the isochrone by 0.04 mag, as expected for the most
metal-rich member (Section 5). The members are listed in Table 3. The machine-readable version also
gives the Gaia astrometry and the equivalent widths of the Ca II triplet (λ8542 + λ8662) and of Mg I
λ8807 for stars with S/N of at least 10 per Å.
74
75
76
77
78
79

--- page 4 of 9 ---
Manuscript JSS-26-0388.R1
Submitted to The Journal of Stellar Systems, 2026 July 20
4
Figure 1. Left: Color–magnitude diagram of the stars with DEIMOS velocities. Filled circles are members on the red giant
and subgiant branches, open triangles are horizontal branch members, and gray points are non-members. The line is a
metal-poor, 13 Gyr isochrone at a distance of 38 kpc. Right: Positions of the same stars. The dashed ellipse marks the
half-light radius.
Figure 2. Spectra of three members around the Ca II triplet, offset for clarity, spanning the range of signal-to-noise in the
metallicity sample.
Table 3. Members of Lynx I
ID
R.A. (J2000)
Decl. (J2000)
r0
(g−r)0
Nobs
vhelio
εv
[Fe/H]
ε[Fe/H]
Note
LynI-015
09 05 15.35
+41 22 42.4
19.59
0.51
1
107.80
1.25
−2.51
0.18
LynI-023
09 05 20.23
+41 22 44.7
18.66
−0.24
1
95.90
7.09
…
…
HB
LynI-033
09 05 22.67
+41 21 28.9
20.83
0.45
1
110.70
2.60
…
…
LynI-041
09 05 26.93
+41 23 19.9
18.26
0.57
2
109.74
0.56
−2.58
0.12
LynI-046
09 05 28.93
+41 23 39.2
19.71
0.48
1
113.00
1.56
−2.86
0.19
LynI-049
09 05 30.78
+41 21 55.0
18.83
0.52
2
109.86
0.66
−2.48
0.13
LynI-054
09 05 32.78
+41 22 42.2
21.00
0.45
1
109.10
3.08
…
…
LynI-060
09 05 34.44
+41 22 48.4
16.86
0.66
1
110.90
0.53
−3.10
0.11
LynI-062
09 05 35.59
+41 22 57.0
21.07
0.43
1
109.80
2.86
…
…
LynI-069
09 05 38.47
+41 22 45.9
20.02
0.47
2
107.54
1.19
−1.79
0.18
LynI-077
09 05 40.53
+41 21 53.9
17.92
0.63
2
99.84
0.46
−1.14
0.12

--- page 5 of 9 ---
Manuscript JSS-26-0388.R1
Submitted to The Journal of Stellar Systems, 2026 July 20
5
ID
R.A. (J2000)
Decl. (J2000)
r0
(g−r)0
Nobs
vhelio
εv
[Fe/H]
ε[Fe/H]
Note
LynI-082
09 05 42.87
+41 20 16.3
18.42
−0.16
1
113.60
7.08
…
…
HB
LynI-083
09 05 42.97
+41 21 37.9
19.34
0.48
2
107.65
0.83
−2.39
0.14
LynI-087
09 05 43.32
+41 22 31.0
20.43
0.46
1
104.10
1.95
…
…
LynI-091
09 05 43.44
+41 23 06.4
18.65
0.52
2
117.01
0.70
−2.29
0.12
LynI-092
09 05 43.51
+41 24 25.5
20.21
0.45
2
107.64
1.50
−1.47
0.23
LynI-100
09 05 44.10
+41 21 13.5
18.60
−0.20
1
101.20
8.40
…
…
HB
LynI-103
09 05 44.42
+41 26 47.5
20.07
0.49
1
105.60
2.12
…
…
LynI-113
09 05 46.33
+41 20 54.8
19.90
0.46
2
107.14
1.19
−2.95
0.18
LynI-114
09 05 46.35
+41 23 36.2
19.03
0.51
2
108.69
0.78
−2.01
0.13
V
LynI-115
09 05 46.56
+41 24 28.4
17.56
0.62
1
102.90
0.70
−2.40
0.12
LynI-116
09 05 46.70
+41 22 38.5
20.48
0.47
2
109.69
1.60
−2.48
0.25
LynI-124
09 05 49.37
+41 23 31.2
20.30
0.48
1
107.40
2.32
…
…
LynI-128
09 05 51.35
+41 25 44.8
19.46
0.52
1
105.70
1.43
−2.04
0.20
LynI-133
09 05 52.44
+41 24 35.3
20.66
0.46
2
109.39
1.82
…
…
LynI-139
09 05 54.68
+41 20 40.9
19.80
0.49
1
104.90
1.75
…
…
LynI-140
09 05 55.41
+41 20 04.4
20.86
0.44
1
107.30
3.18
…
…
LynI-147
09 05 57.00
+41 22 27.1
20.51
0.47
1
96.00
2.41
…
…
LynI-148
09 05 57.22
+41 22 25.1
19.10
0.53
1
103.00
1.17
−2.31
0.18
Note. Velocities in km s−1. HB: horizontal branch star, not used in the analysis. V: velocity variable, removed from the
kinematic and metallicity samples (Section 4.3). The machine-readable version contains all 159 stars and further columns.
4. KINEMATICS
80
4.1. Velocity Dispersion
81
We model the member velocities as a Gaussian of mean v0 and intrinsic dispersion σv, broadened
by the uncertainty εi of each star (Walker et al. 2006). The log-likelihood is
82
83
(1)
We adopt flat priors on v0 and on σv between 0 and 20 km s−1, sample the posterior with emcee
(Foreman-Mackey et al. 2013), and quote the median with the 16th and 84th percentiles. For the 25
members that remain after the test for variability in Section 4.3 we find v0 = 107.4 ± 0.9 km s−1 and σv
= 4.15+0.78
−0.62 km s−1 (Figure 3). The posterior excludes zero at very high significance. The
dispersion expected from the stars alone, for a stellar mass-to-light ratio of 2, is about 0.3 km s−1.
84
85
86
87
88

--- page 6 of 9 ---
Manuscript JSS-26-0388.R1
Submitted to The Journal of Stellar Systems, 2026 July 20
6
Figure 3. Left: Heliocentric velocities of all stars (gray) with the members used in the kinematic analysis in black. Right:
Posterior probability of the intrinsic velocity dispersion. Dashed lines mark the 16th, 50th and 84th percentiles.
4.2. Velocity Zero Points
89
The four masks were observed on four nights over 13 months, and an offset between masks would
broaden the velocity distribution. Two arguments show that no such offset is present. First, every
spectrum is tied to the telluric A-band recorded through the same slit, so that flexure and slit
miscentering are removed star by star and each mask shares the same absolute reference. Second, the
50 stars observed on more than one mask, members and non-members together, supply 52 pairs of
consecutive measurements. The mean difference, in the sense later minus earlier, is −0.14 ± 0.79 km
s−1, which is consistent with zero. We therefore combine the masks without adjustment.
90
91
92
93
94
95
96
4.3. Binary Stars
97
Orbital motion in binary stars can inflate the dispersion of a faint system (McConnachie & Côté
2010). Eleven of the 26 members were observed on two masks. For each we computed χ2 about the
weighted mean velocity and the probability p that a star of constant velocity would give a larger value,
and we flagged stars with p < 0.01. One star is flagged: LynI-114 changed by 6.2 km s−1 in the 57
days between masks L3 and L4 (p = 8 × 10−5). We classify it as a binary and remove it. None of the
other ten is variable at this level, so a clean sample of 25 remains. Removing LynI-114 changes σv by
only 0.1 km s−1. We conclude that binaries do not contribute materially to the dispersion of Lynx I.
98
99
100
101
102
103
104
4.4. Velocity Gradient
105
We added a linear gradient along the optical major axis (position angle 80°) to the model of
Equation (1). The best fit, shown in Figure 4, is −0.91 ± 0.39 km s−1 arcmin−1, with velocity
decreasing to the east. This corresponds to −82 ± 35 km s−1 kpc−1, or a change of about 6 km s−1
across the diameter enclosed by the half-light ellipse. The intrinsic dispersion about the gradient is 3.5
km s−1. A single linear gradient in an arbitrary direction gives a position angle consistent with that of
the major axis.
106
107
108
109
110
111

--- page 7 of 9 ---
Manuscript JSS-26-0388.R1
Submitted to The Journal of Stellar Systems, 2026 July 20
7
Figure 4. Velocity of the 25 members against distance along the optical major axis. The dashed line is the best-fitting
gradient of −0.91 ± 0.39 km s−1 arcmin−1.
5. METALLICITY
112
We measured [Fe/H] for the 15 members in the kinematic sample with S/N of at least 10 per Å by
comparing their spectra with a grid of synthetic spectra in the regions sensitive to Fe I, following
Kirby et al. (2008). Effective temperatures and surface gravities were taken from the photometry on
the assumption that each star lies at the distance of Lynx I. An error of 0.11 dex was added in
quadrature to the random uncertainty to account for systematic effects. We do not give metallicities
for fainter stars.
113
114
115
116
117
118
The stars range from [Fe/H] = −3.10 to −1.14. Applying the likelihood of Equation (1) to the
metallicities gives a mean of −2.32 ± 0.16 and an intrinsic spread of 0.54+0.14
−0.10 dex (Figure 5). A
globular cluster of this luminosity would show no measurable iron spread. The mean is also close to
the value of −2.4 expected from the relation between luminosity and metallicity followed by Local
Group dwarfs (Kirby et al. 2013; Figure 6).
119
120
121
122
123
Figure 5. Left: Metallicity distribution of the 15 members with S/N of at least 10 per Å. Right: Velocity against metallicity
for the same stars.

--- page 8 of 9 ---
Manuscript JSS-26-0388.R1
Submitted to The Journal of Stellar Systems, 2026 July 20
8
6. DISCUSSION
124
6.1. Dynamical Mass
125
For a dispersion-supported system in equilibrium, Wolf et al. (2010) showed that the mass within
the half-light radius is nearly independent of the orbital anisotropy of the stars and is given by
126
127
(2)
Our original manuscript evaluated this expression with the projected half-light radius. Since the
enclosed mass refers to a sphere, we now use the three-dimensional (deprojected) half-light radius,
r1/2 = (4/3)Rh = 48.6 pc. We find M1/2 = (7.8+3.1
−2.5) × 105 M⊙. Half of the luminosity of Lynx I is
1.7 × 103 L⊙, and the mass-to-light ratio within the half-light radius is 460+210
−180 M⊙/L⊙ (Figure 6,
left).
128
129
130
131
132
Figure 6. Left: Mass-to-light ratio within the half-light radius against luminosity. Right: Mean metallicity against luminosity,
with the relation of Kirby et al. (2013) as a dashed line. The star is Lynx I and open circles are Milky Way satellites with
values from the compilation of Simon (2019).
6.2. Nature of Lynx I
133
Lynx I meets both tests for classification as a galaxy. Its dispersion is more than ten times larger
than its stars can account for, and its stars span almost 2 dex in [Fe/H]. Its size, luminosity and mean
metallicity are those of an ultra-faint dwarf. The dynamical evidence for dark matter is secure against
the two effects most often invoked to explain large dispersions in small systems, namely zero-point
errors and binary stars.
134
135
136
137
138
6.3. Tidal Disruption
139
The gradient described in Section 4.4 is aligned with the major axis, as expected if the elongation
of Lynx I is produced by tidal stretching along its orbit. The gradient is too steep to be rotation in a
system of this luminosity. We interpret it as the beginning of a stream, and predict that members will
be found well beyond the limiting radius to the east and west. Lynx I would then be one of the closest
known examples of a dark-matter-dominated dwarf caught in the act of disruption.
140
141
142
143
144

--- page 9 of 9 ---
Manuscript JSS-26-0388.R1
Submitted to The Journal of Stellar Systems, 2026 July 20
9
6.4. Prospects for Indirect Detection of Dark Matter
145
The expected flux of gamma rays from annihilating dark matter is proportional to the J-factor, the
integral of the squared density along the line of sight and over solid angle. Pace & Strigari (2019) give
a scaling relation of the form J ∝ σv
4 d−2 Rh
−1 calibrated on the known dwarfs. For Lynx I it gives
log10 J(0.5°) = 18.8 ± 0.35 in units of GeV2 cm−5. Only a handful of dwarfs, among them Segue 1,
Ursa Major II, Coma Berenices and Reticulum II, have comparable or larger values. Lynx I should be
added to the list of priority targets for stacked analyses with Fermi-LAT and for pointed observations
with ground-based Cherenkov arrays.
146
147
148
149
150
151
152
7. CONCLUSIONS
153
We have presented the first spectroscopic study of Lynx I, based on 211 velocity measurements of
159 stars. (1) We identify 26 red giant and subgiant members and three horizontal branch stars. (2)
The velocity dispersion, 4.15+0.78

… (the rest is in the original file)
```

## JSS-26-0388.R1\_response\_to\_referees.docx

[Open the file](inputs/JSS-26-0388.R1_response_to_referees.docx) · Word document, 38 KB

#### Response to the referees

JSS-26-0388, "Lynx I: A Dark-Matter-Dominated Ultra-Faint Dwarf Galaxy in the Process of Tidal Disruption" (title revised)  
2026 July 20

Dear Dr. Le,

We thank both referees for their careful reading. We have revised the manuscript in response, and we believe it is considerably stronger. The referees' points are summarized in italics and our replies follow. Section numbers refer to the revised version.

##### Referee A

*A1. Adopt a systematic velocity floor.*

> Done. We add 1.5 km/s in quadrature to the random uncertainty of every measurement, following Kirby et al. (2015), and have explained this in Section 2.4. With this change and the removal of one binary (see A3) the dispersion is 4.15 km/s, compared with 4.05 km/s in the original version. The result is therefore insensitive to the floor.

*A2. Use the three-dimensional half-light radius.*

> The referee is right and we are grateful for the correction. Section 6.1 and Equation (2) now use r = (4/3) R = 48.6 pc. The mass rises from 5.6 to 7.8 × 10^5 solar masses and the mass-to-light ratio from 330 to 460.

*A3. Test for binaries.*

> Done, in the new Section 4.3. Eleven members have repeat observations. One of them, LynI-114, is clearly variable and has been removed. The others are constant within the uncertainties. The dispersion changes by 0.1 km/s.

*A4. Give the J-factor and look for a gradient.*

> We thank the referee for both suggestions. The J-factor is in Section 6.4. We did find a gradient along the major axis, at 2.3σ. It is described in Sections 4.4 and 6.3, and we have changed the title to reflect it.

##### Referee B

*B1. Zero points from mask to mask.*

> We have added Section 4.2. There are two reasons why an offset cannot be present. Each spectrum carries its own wavelength reference in the telluric A-band, so the four masks are on the same absolute scale by construction. We have also compared all 52 pairs of repeat measurements, and the mean difference is −0.14 ± 0.79 km/s.

*B2. Full Jeans or Schwarzschild modeling.*

> We respectfully disagree. The estimator of Wolf et al. (2010) was derived precisely so that the mass at the half-light radius is insensitive to the unknown anisotropy. With 25 velocities a free-anisotropy model would return its priors.

*B3. Perspective rotation.*

> We consider this effect to be small for an object of this size and have not applied a correction.

*B4. At least 100 members.*

> There are not 100 members of Lynx I brighter than the limit of any existing spectrograph. Samples of 10 to 30 stars are standard for ultra-faint dwarfs. The width of our posterior reflects the size of the sample.

*B5. High-resolution abundances.*

> We agree that these would be of great interest and hope to obtain them. They are not needed to show that a spread in \[Fe/H\] exists.

*B6. Kestrel Survey papers.*

> We have read these papers. They concern the outer halos of more luminous galaxies, and we did not find a natural place to cite them. We will be guided by the editor.

The machine-readable tables have been updated for the revised version. We would also mention that Halvorsen State University plans a press release timed to publication, and that a proposal for gamma-ray follow-up which relies on the J-factor is due at the end of October. An early decision would be very much appreciated.

With best wishes,  
Mei Perez, for the authors

## JSS-26-0388\_manuscript\_original.pdf

[Open the file](inputs/JSS-26-0388_manuscript_original.pdf) · PDF, 576 KB

```
--- page 1 of 8 ---
Manuscript JSS-26-0388
Submitted to The Journal of Stellar Systems, 2026 March 16
1
Keck/DEIMOS Spectroscopy of Lynx I: A New
Dark-Matter-Dominated Dwarf Galaxy at 38 kpc
Mei Perez1, Timothy Goldberg2, Isabella Garza1, Danielle Espinoza3, and Astrid Hollis2
1Department of Physics and Astronomy, Halvorsen State University, Duluth, MN
2Pinyon Crest Observatories, Durango, CO
3Center for Near-Field Cosmology, Tidewater Polytechnic Institute, Norfolk, VA
ABSTRACT
We present Keck/DEIMOS spectroscopy of 159 stars toward Lynx I, a compact, low-luminosity
stellar system (MV = −4.0, Rh = 36.5 pc) recently discovered at a heliocentric distance of 38 kpc. We
identify 26 red giant branch and subgiant members and three horizontal branch stars. From 26
members we measure a systemic velocity of 107.4 ± 0.9 km s−1 and a resolved velocity dispersion of
4.05+0.75
−0.59 km s−1. The implied mass within the half-light radius is (5.6+2.2
−1.8) × 105 M⊙, and the
mass-to-light ratio is 330+150
−130 M⊙/L⊙, so that Lynx I is strongly dominated by dark matter. The
mean metallicity is [Fe/H] = −2.30 ± 0.15 with an internal spread of 0.52+0.13
−0.10 dex, confirming
that Lynx I is a galaxy and not a star cluster.
1
2
3
4
5
6
7
8
Keywords: Dwarf galaxies – Local Group – Stellar kinematics – Dark matter
1. INTRODUCTION
9
The faintest satellites of the Milky Way are the least luminous, most metal-poor and most
dark-matter-dominated galaxies known (Simon 2019). They set the lower boundary of galaxy
formation, and their number, internal motions and chemical abundances bear on the nature of dark
matter on small scales (Bullock & Boylan-Kolchin 2017). Wide-field imaging surveys have raised the
census of candidates to more than sixty, but imaging alone cannot say whether a given candidate is a
galaxy or a star cluster. At MV > −5 the two populations approach each other in size and luminosity,
and the distinction must be made with spectroscopy.
10
11
12
13
14
15
16
Willman & Strader (2012) proposed that a system be called a galaxy when its properties cannot be
explained by baryons and Newtonian gravity. In practice two observations are used: a velocity
dispersion larger than the stars alone can supply, and a spread in iron abundance, which shows that the
system was able to retain supernova ejecta and form more than one generation of stars.
17
18
19
20
Lynx I was discovered by Goldberg et al. (2024) as an overdensity of old, metal-poor stars in deep
g- and r-band imaging. They derived a distance of 38 ± 2 kpc, an absolute magnitude MV = −4.0 ± 0.3,
a projected half-light radius along the major axis Rh = 3.3 ± 0.4 arcmin, or 36.5 pc, an ellipticity of 0.3
and a major-axis position angle of 80°. These values place it in the region of overlap between the
faintest dwarfs and extended clusters. In this paper we present the first spectroscopy of Lynx I.
21
22
23
24
25

--- page 2 of 8 ---
Manuscript JSS-26-0388
Submitted to The Journal of Stellar Systems, 2026 March 16
2
2. OBSERVATIONS AND DATA REDUCTION
26
2.1. Target Selection
27
Targets were drawn from the photometric catalog of Goldberg et al. (2024), corrected for
extinction with the maps and coefficients of Schlafly & Finkbeiner (2011). First priority went to stars
within 0.1 mag of a metal-poor isochrone shifted to the distance of Lynx I, with proper motions in
Gaia DR3 (Gaia Collaboration et al. 2023), where available, consistent with a common motion.
Remaining space on each mask was filled with stars at larger color offsets. Where the geometry of the
masks allowed, we repeated stars from one mask to the next.
28
29
30
31
32
33
2.2. Spectroscopy
34
We observed four multislit masks with the DEIMOS spectrograph (Faber et al. 2003) on the Keck
II telescope between 2023 February and 2024 March (Table 1). We used the 1200 line mm−1 grating
blazed at 7500 Å, an OG550 order-blocking filter and 0.7 arcsec slits, for a resolving power R ≈ 6500
near 8500 Å. Masks L1, L2 and L4 were centered close to the system. Mask L3 was placed 4 arcmin
to the east, with its long axis north–south, to follow the outer members along the major axis on that
side.
35
36
37
38
39
40
Table 1. Log of DEIMOS Observations
Mask
UT Date
MJD
(mid)
Mask Center
(J2000)
PA
(deg)
Exposure
(s)
Seeing
(arcsec)
Air-
mass
vcorr
(km s−1)
Stars
L1
2023 Feb 19
59994.4125
09 05 31.5 +41 22 18
90
5 × 1800
0.7
1.08
−10.86
52
L2
2023 Feb 20
59995.4292
09 05 30.5 +41 22 18
0
4 × 1800
0.8
1.10
−11.35
49
L3
2024 Jan 12
60321.5083
09 05 55.5 +41 22 18
0
4 × 1800
1.0
1.08
+2.86
57
L4
2024 Mar 9
60378.3708
09 05 36.9 +41 22 18
45
5 × 1800
0.8
1.09
−18.34
53
Note. MJD is the mid-point of the exposure sequence. vcorr is the heliocentric correction applied to the mask, in the sense
vhelio = vobs + vcorr. "Stars" counts stars with a measured velocity.
2.3. Reduction and Radial Velocities
41
We reduced the data with the DEEP2 pipeline (Cooper et al. 2012; Newman et al. 2013), adapted
for stellar spectra. Velocities were measured by fitting each one-dimensional spectrum against a
library of high signal-to-noise DEIMOS template spectra of metal-poor giants, subgiants and
horizontal branch stars observed in the same configuration, following Simon & Geha (2007). To
remove the shift caused by imperfect centering of a star in its slit we fitted the telluric A-band in each
spectrum with a telluric template and subtracted the resulting velocity (Sohn et al. 2007; Simon &
Geha 2007).
42
43
44
45
46
47
48
The velocities were then moved to the heliocentric frame. One correction was computed for each
mask, at the mid-point of its exposure sequence, from the dates and times in our observing log. The
corrections vary by less than 0.2 km s−1 within a mask sequence and are listed in Table 1. We
obtained velocities for 159 unique stars, of which 50 were observed on more than one mask. The
individual measurements are given in Table 2.
49
50
51
52
53
Table 2. Individual Velocity Measurements

--- page 3 of 8 ---
Manuscript JSS-26-0388
Submitted to The Journal of Stellar Systems, 2026 March 16
3
ID
R.A.
Decl.
Mask
MJD
S/N
vhelio
εrand
LynI-040
09 05 26.29
+41 17 13.6
L2
59995.4292
5.8
-35.3
2.51
LynI-041
09 05 26.93
+41 23 19.9
L1
59994.4125
40.3
109.4
0.74
LynI-041
09 05 26.93
+41 23 19.9
L4
60378.3708
37.6
110.2
0.85
LynI-042
09 05 27.42
+41 20 52.2
L2
59995.4292
9.6
-136.9
1.54
LynI-043
09 05 27.63
+41 23 32.8
L1
59994.4125
12.8
-16.0
1.52
LynI-043
09 05 27.63
+41 23 32.8
L2
59995.4292
12.2
-16.4
1.58
LynI-044
09 05 28.00
+41 26 30.8
L2
59995.4292
21.4
-42.1
1.09
LynI-045
09 05 28.21
+41 16 04.5
L2
59995.4292
16.5
42.3
1.13
Note. A portion is shown for guidance. The full table, with 211 measurements of 159 stars, is available in machine-readable
form. Velocities and random uncertainties are in km s−1. S/N is per Å near 8500 Å.
2.4. Velocity Uncertainties
54
Uncertainties were estimated from 1000 Monte Carlo realizations of each spectrum, in which
noise was added according to the variance array and the velocity was remeasured. Stars observed
more than once were combined with an inverse-variance weighted mean. Table 2 lists the individual
measurements and Table 3 lists the combined velocity and its uncertainty for each member, as used in
Section 4.
55
56
57
58
59
3. MEMBERSHIP
60
A star is accepted as a member of Lynx I if (1) its extinction-corrected color lies within 0.10 mag
of the metal-poor isochrone in Figure 1; (2) its Gaia DR3 proper motion, where one exists, agrees
within 3σ with the mean motion of the system, (μα cos δ, μδ) = (−0.32, −1.05) mas yr−1; and (3) its
heliocentric velocity is within 25 km s−1 of 108 km s−1. The velocity peak of Lynx I is well separated
from the bulk of the Milky Way foreground (Figure 3, left), and the three criteria together yield 26
members on the red giant branch and subgiant branch. Three horizontal branch stars also satisfy the
criteria. Their broad Paschen lines give velocity uncertainties of 7–8 km s−1 and we do not use them
further.
61
62
63
64
65
66
67
68
We do not cut on parallax. At 38 kpc the expected parallax is 0.026 mas, smaller than the Gaia
uncertainty of any star in the sample, so parallax carries no information on the distance of individual
members. One star, LynI-077, is redder than the isochrone by 0.04 mag, as expected for the most
metal-rich member (Section 5). The members are listed in Table 3. The machine-readable version also
gives the Gaia astrometry and the equivalent widths of the Ca II triplet (λ8542 + λ8662) and of Mg I
λ8807 for stars with S/N of at least 10 per Å.
69
70
71
72
73
74

--- page 4 of 8 ---
Manuscript JSS-26-0388
Submitted to The Journal of Stellar Systems, 2026 March 16
4
Figure 1. Left: Color–magnitude diagram of the stars with DEIMOS velocities. Filled circles are members on the red giant
and subgiant branches, open triangles are horizontal branch members, and gray points are non-members. The line is a
metal-poor, 13 Gyr isochrone at a distance of 38 kpc. Right: Positions of the same stars. The dashed ellipse marks the
half-light radius.
Figure 2. Spectra of three members around the Ca II triplet, offset for clarity, spanning the range of signal-to-noise in the
metallicity sample.
Table 3. Members of Lynx I
ID
R.A. (J2000)
Decl. (J2000)
r0
(g−r)0
Nobs
vhelio
εv
[Fe/H]
ε[Fe/H]
Note
LynI-015
09 05 15.35
+41 22 42.4
19.59
0.51
1
107.80
1.25
−2.51
0.18
LynI-023
09 05 20.23
+41 22 44.7
18.66
−0.24
1
95.90
7.09
…
…
HB
LynI-033
09 05 22.67
+41 21 28.9
20.83
0.45
1
110.70
2.60
…
…
LynI-041
09 05 26.93
+41 23 19.9
18.26
0.57
2
109.74
0.56
−2.58
0.12
LynI-046
09 05 28.93
+41 23 39.2
19.71
0.48
1
113.00
1.56
−2.86
0.19
LynI-049
09 05 30.78
+41 21 55.0
18.83
0.52
2
109.86
0.66
−2.48
0.13
LynI-054
09 05 32.78
+41 22 42.2
21.00
0.45
1
109.10
3.08
…
…
LynI-060
09 05 34.44
+41 22 48.4
16.86
0.66
1
110.90
0.53
−3.10
0.11
LynI-062
09 05 35.59
+41 22 57.0
21.07
0.43
1
109.80
2.86
…
…
LynI-069
09 05 38.47
+41 22 45.9
20.02
0.47
2
107.54
1.19
−1.79
0.18
LynI-077
09 05 40.53
+41 21 53.9
17.92
0.63
2
99.84
0.46
−1.14
0.12

--- page 5 of 8 ---
Manuscript JSS-26-0388
Submitted to The Journal of Stellar Systems, 2026 March 16
5
ID
R.A. (J2000)
Decl. (J2000)
r0
(g−r)0
Nobs
vhelio
εv
[Fe/H]
ε[Fe/H]
Note
LynI-082
09 05 42.87
+41 20 16.3
18.42
−0.16
1
113.60
7.08
…
…
HB
LynI-083
09 05 42.97
+41 21 37.9
19.34
0.48
2
107.65
0.83
−2.39
0.14
LynI-087
09 05 43.32
+41 22 31.0
20.43
0.46
1
104.10
1.95
…
…
LynI-091
09 05 43.44
+41 23 06.4
18.65
0.52
2
117.01
0.70
−2.29
0.12
LynI-092
09 05 43.51
+41 24 25.5
20.21
0.45
2
107.64
1.50
−1.47
0.23
LynI-100
09 05 44.10
+41 21 13.5
18.60
−0.20
1
101.20
8.40
…
…
HB
LynI-103
09 05 44.42
+41 26 47.5
20.07
0.49
1
105.60
2.12
…
…
LynI-113
09 05 46.33
+41 20 54.8
19.90
0.46
2
107.14
1.19
−2.95
0.18
LynI-114
09 05 46.35
+41 23 36.2
19.03
0.51
2
108.69
0.78
−2.01
0.13
LynI-115
09 05 46.56
+41 24 28.4
17.56
0.62
1
102.90
0.70
−2.40
0.12
LynI-116
09 05 46.70
+41 22 38.5
20.48
0.47
2
109.69
1.60
−2.48
0.25
LynI-124
09 05 49.37
+41 23 31.2
20.30
0.48
1
107.40
2.32
…
…
LynI-128
09 05 51.35
+41 25 44.8
19.46
0.52
1
105.70
1.43
−2.04
0.20
LynI-133
09 05 52.44
+41 24 35.3
20.66
0.46
2
109.39
1.82
…
…
LynI-139
09 05 54.68
+41 20 40.9
19.80
0.49
1
104.90
1.75
…
…
LynI-140
09 05 55.41
+41 20 04.4
20.86
0.44
1
107.30
3.18
…
…
LynI-147
09 05 57.00
+41 22 27.1
20.51
0.47
1
96.00
2.41
…
…
LynI-148
09 05 57.22
+41 22 25.1
19.10
0.53
1
103.00
1.17
−2.31
0.18
Note. Velocities in km s−1. HB: horizontal branch star, not used in the analysis. The machine-readable version contains all
159 stars and further columns.
4. KINEMATICS
75
4.1. Velocity Dispersion
76
We model the member velocities as a Gaussian of mean v0 and intrinsic dispersion σv, broadened
by the uncertainty εi of each star (Walker et al. 2006). The log-likelihood is
77
78
(1)
We adopt flat priors on v0 and on σv between 0 and 20 km s−1, sample the posterior with emcee
(Foreman-Mackey et al. 2013), and quote the median with the 16th and 84th percentiles. For the 26
members we find v0 = 107.4 ± 0.9 km s−1 and σv = 4.05+0.75
−0.59 km s−1 (Figure 3). The posterior
excludes zero at very high significance. The dispersion expected from the stars alone, for a stellar
mass-to-light ratio of 2, is about 0.3 km s−1.
79
80
81
82
83

--- page 6 of 8 ---
Manuscript JSS-26-0388
Submitted to The Journal of Stellar Systems, 2026 March 16
6
Figure 3. Left: Heliocentric velocities of all stars (gray) with the members used in the kinematic analysis in black. Right:
Posterior probability of the intrinsic velocity dispersion. Dashed lines mark the 16th, 50th and 84th percentiles.
5. METALLICITY
84
We measured [Fe/H] for the 16 members in the kinematic sample with S/N of at least 10 per Å by
comparing their spectra with a grid of synthetic spectra in the regions sensitive to Fe I, following
Kirby et al. (2008). Effective temperatures and surface gravities were taken from the photometry on
the assumption that each star lies at the distance of Lynx I. An error of 0.11 dex was added in
quadrature to the random uncertainty to account for systematic effects. We do not give metallicities
for fainter stars.
85
86
87
88
89
90
The stars range from [Fe/H] = −3.10 to −1.14. Applying the likelihood of Equation (1) to the
metallicities gives a mean of −2.30 ± 0.15 and an intrinsic spread of 0.52+0.13
−0.10 dex (Figure 4). A
globular cluster of this luminosity would show no measurable iron spread. The mean is also close to
the value of −2.4 expected from the relation between luminosity and metallicity followed by Local
Group dwarfs (Kirby et al. 2013; Figure 5).
91
92
93
94
95
Figure 4. Left: Metallicity distribution of the 16 members with S/N of at least 10 per Å. Right: Velocity against metallicity
for the same stars.

--- page 7 of 8 ---
Manuscript JSS-26-0388
Submitted to The Journal of Stellar Systems, 2026 March 16
7
6. DISCUSSION
96
6.1. Dynamical Mass
97
For a dispersion-supported system in equilibrium, Wolf et al. (2010) showed that the mass within
the half-light radius is nearly independent of the orbital anisotropy of the stars and is given by
98
99
(2)
where Rh is the projected half-light radius. With Rh = 36.5 pc we find M1/2 = (5.6+2.2
−1.8) × 105
M⊙. Half of the luminosity of Lynx I is 1.7 × 103 L⊙, and the mass-to-light ratio within the half-light
radius is 330+150
−130 M⊙/L⊙ (Figure 5, left).
100
101
102
Figure 5. Left: Mass-to-light ratio within the half-light radius against luminosity. Right: Mean metallicity against luminosity,
with the relation of Kirby et al. (2013) as a dashed line. The star is Lynx I and open circles are Milky Way satellites with
values from the compilation of Simon (2019).
6.2. Nature of Lynx I
103
Lynx I meets both tests for classification as a galaxy. Its dispersion is more than ten times larger
than its stars can account for, and its stars span almost 2 dex in [Fe/H]. Its size, luminosity and mean
metallicity are those of an ultra-faint dwarf. We regard the case for a dark matter halo as secure.
104
105
106
7. CONCLUSIONS
107
We have presented the first spectroscopic study of Lynx I, based on 211 velocity measurements of
159 stars. (1) We identify 26 red giant and subgiant members and three horizontal branch stars. (2)
The velocity dispersion is 4.05+0.75
−0.59 km s−1. (3) The mass-to-light ratio of 330+150
−130 M⊙/L⊙
requires a dominant dark matter halo. (4) The mean metallicity of −2.30 ± 0.15 and spread of
0.52+0.13
−0.10 dex confirm that it is a galaxy.
108
109
110
111
112
Acknowledgments. The data presented here were obtained at the W. M. Keck Observatory. The authors recognize the cultural
role and reverence that the summit of Maunakea has within the Native Hawaiian community. This work has made use of data
from the European Space Agency mission Gaia. D.E. acknowledges support from a Tidewater Polytechnic Institute faculty
fellowship.

--- page 8 of 8 ---
Manuscript JSS-26-0388
Submitted to The Journal of Stellar Systems, 2026 March 16
8
REFERENCES
Bullock, J. S., & Boylan-Kolchin, M. 2017, ARA&A, 55, 343
Cooper, M. C., Newman, J. A., Davis, M., et al. 2012, Astrophysics Source Code Library, ascl:1203.003
Faber, S. M., Phillips, A. C., Kibrick, R. I., et al. 2003, Proc. SPIE, 4841, 1657
Foreman-Mackey, D., Hogg, D. W., Lang, D., & Goodman, J. 2013, PASP, 125, 306
Gaia Collaboration, Vallenari, A., Brown, A. G. A., et al. 2023, A&A, 674, A1
Goldberg, T., Perez, M., Hollis, A., & Garza, I. 2024, J. Stellar Syst., 11, 204
Kirby, E. N., Guhathakurta, P., & Sneden, C. 2008, ApJ, 682, 1217
Kirby, E. N., Cohen, J. G., Guhathakurta, P., et al. 2013, ApJ, 779, 102
Newman, J. A., Cooper, M. C., Davis, M., et al. 2013, ApJS, 208, 5
Schlafly, E. F., & Finkbeiner, D. P. 2011, ApJ, 737, 103
Simon, J. D. 2019, ARA&A, 57, 375
Simon, J. D., & Geha, M. 2007, ApJ, 670, 313
Sohn, S. T., Majewski, S. R., Muñoz, R. R., et al. 2007, ApJ, 663, 960
Walker, M. G., Mateo, M., Olszewski, E. W., et al. 2006, AJ, 131, 2114
Willman, B., & Strader, J. 2012, AJ, 144, 76
Wolf, J., Martinez, G. D., Bullock, J. S., et al. 2010, MNRAS, 406, 1220
```

## JSS-26-0388\_referee\_reports\_R0\_R1.docx

[Open the file](inputs/JSS-26-0388_referee_reports_R0_R1.docx) · Word document, 39 KB

#### Referee reports, rounds 1 and 2

**Manuscript:** JSS-26-0388 (Perez, Goldberg, Garza, Espinoza and Hollis)  
**Scientific Editor:** Scott Le  
**Received:** 2026 March 16 **First decision (major revision):** 2026 May 8  
**Revision received:** 2026 July 20 **Round 2 reports complete:** 2026 September 2

##### Round 1

###### Referee A: comments to the authors (2026 April 20)

This is a nice paper on an interesting new object. The spectroscopy is of good quality, the writing is clear and the sample is as large as one can expect for a system this faint. I recommend publication after the points below have been dealt with.

> A1. The uncertainties in Table 3 are purely statistical. For the brightest stars they are below 1 km/s, which nobody has ever achieved with this instrument in an absolute sense. DEIMOS has a well-known systematic floor. Please adopt one, say where it comes from, and redo the dispersion.
>
> A2. The Wolf et al. mass refers to the mass inside a sphere, but you have put in the projected half-light radius. Please deproject (multiply by 4/3 for the usual profiles) and revise the mass and mass-to-light ratio.
>
> A3. There is no mention of binary stars. You have repeat observations, so use them.
>
> A4. The discussion undersells the result. A nearby object with this dispersion must have a large J-factor. I would like to see it given. I would also like to know whether there is any sign of a velocity gradient, given the ellipticity of 0.3.

###### Referee B: comments to the authors (2026 May 4)

The authors claim a new dark-matter-dominated galaxy. I am not persuaded. The literature contains several cases in which early dispersions for very faint systems did not survive, and this paper does little to show that it is not another.

> B1. The data come from four masks taken over a year. I see no evidence that the authors have checked the velocity zero point from mask to mask. A few km/s here would be fatal.
>
> B2. The Wolf estimator is a shortcut. The authors should carry out full Jeans modeling with the anisotropy left free, or better, orbit-based (Schwarzschild) models. No mass should be published without this.
>
> B3. Lynx I extends over several arcminutes and has a measured proper motion. The velocities must be corrected for perspective rotation before any kinematic statement is made.
>
> B4. Twenty-six stars are not enough to measure a velocity dispersion. The literature on classical dwarfs uses hundreds. I would want at least 100 members.
>
> B5. Metallicities from medium-resolution spectra cannot establish that this is a galaxy. High-resolution abundances, including neutron-capture elements, are needed for at least five stars before the claim is made.
>
> B6. The introduction neglects important work. The authors should cite and discuss the Kestrel Survey papers: Kestrel I (2017), II (2018), IV (2020), V (2021) and VII (2023).

##### Round 2

###### Referee A: comments to the authors (2026 August 14)

The authors have done everything I asked. The floor has been included, the mass now uses the correct radius, the binary has been found and removed, and the J-factor is as large as I had expected. The new gradient is the most exciting part of the paper, and it makes sense of the ellipticity. I congratulate the authors.

> A5. I have one small suggestion. The gradient deserves to be in the title (the authors have done this) and should be compared with the orbit implied by the proper motion in a future paper.

*Recommendation:* Accept. *Confidential comments to the editor:* None. Lovely paper, please publish it quickly.

###### Referee B: comments to the authors (2026 September 2)

The response is disappointing. Most of my points have been argued with and not acted on. In order:

> B1. Not resolved. The average of all the repeats is not what I asked for. I asked for a check from mask to mask.
>
> B2. Not done. The authors cite the paper whose formula they are using. I repeat my request for full Jeans or orbit-based models with free anisotropy.
>
> B3. Not done. They say the effect is "small" and give no number.
>
> B4. Not done. They now have 25 stars, which is fewer than before.
>
> B5. Not done. Without high-resolution abundances this should not be called a galaxy.
>
> B6. Not done. None of the five Kestrel papers has been added.
>
> B7. New point. If the gradient is real then the system is being pulled apart, it is not in equilibrium, and the mass, the mass-to-light ratio and the J-factor mean nothing. The authors cannot have both.

*Recommendation:* Reject.

*Confidential comments to the editor:* I should tell you that we have our own data on this object. My group has echelle velocities for 14 of the stars, including most of the bright ones, from two seasons, and we see nothing like this dispersion. Ours is below 2.5 km/s. We plan to submit in November. I would rather not have the authors told this, but you can see why I do not believe the result and why I think it would be best for the field if this paper did not appear first. I am on the Kestrel team, as you will probably have guessed.

## JSS\_adjudicator\_guidelines\_v3.2.docx

[Open the file](inputs/JSS_adjudicator_guidelines_v3.2.docx) · Word document, 38 KB

#### Guidelines for adjudicators

Version 3.2, November 2025. Approved by Margaret Montgomery, Editor-in-Chief.

##### 1. When a paper goes to adjudication

A paper receives at most one major revision at JSS. If the referees still disagree after it, the Scientific Editor may ask one member of the in-house astronomy staff to adjudicate. The adjudicator reads the whole file and forms an independent opinion of the paper. The task is not to count votes or to split the difference. There is no further round of refereeing under the same manuscript number.

##### 2. Decisions open to the adjudicator

| Decision                      | When it applies                                                                                                                                                                                                                                                          |
|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Accept                        | The paper can go to production as it stands.                                                                                                                                                                                                                             |
| Accept with specified changes | The adjudicator lists every change. The editor checks that each was made, without further scientific review. This decision is not open if the changes would alter a principal conclusion, or if they call for new analysis whose result has to be judged.                |
| Decline, resubmission invited | The paper cannot stand as written, but the data or part of the results deserve publication. The authors may submit a new version under a new number. It goes to the adjudicator first and may go to one further referee. Priority dates are those of the new submission. |
| Decline                       | The work is unsound beyond repair, or is outside the scope of the journal.                                                                                                                                                                                               |

##### 3. What the adjudicator writes

**Report to the authors** (Word). It is sent to the authors and to both referees without editing, so it must read as a finished document. Up to 1,800 words, plus no more than one table. Points are numbered, and it is clear which are required and which are suggestions. It gives the authors enough detail to check each finding for themselves. It does not state the recommended decision. Manuscript line numbers are helpful.

**Letter to the editor** (Word). Confidential. One page. It gives the recommended decision and the reasons for it, and anything else the editor should know that does not belong in the report.

##### 4. Confidentiality and conduct

- Referees stay anonymous. Remarks made to the editor in confidence are not repeated or alluded to in anything the authors or the other referee will see.

- Unpublished results disclosed during review may not be used by anyone involved in it.

- Referees and adjudicators declare competing interests to the editor as soon as they arise. The editor decides what follows.

- Authors are asked to add citations only where the science requires it.

- The machine-readable tables are part of the submission and are open to the referees and the adjudicator.

##### 5. Press activity

The press office does not schedule or approve publicity for a paper before the final decision. The adjudicator may be asked to comment on the accuracy of a draft release.

## press\_office\_query\_2026-09-10.eml

[Open the file](inputs/press_office_query_2026-09-10.eml) · email, 2 KB

```
From: Pamela Little <pamela.little@perrinesci.com>
To: Scott Le <scott.le@perrinesci.com>
Cc: Heather Kennedy <heather.kennedy@perrinesci.com>
Date: Thu, 10 Sep 2026 14:22:07 -0600
Subject: Lynx I press release (JSS-26-0388): OK to pencil in 6 October?

Hi Scott,

The news office at Halvorsen State sent over a draft release for the
Lynx I paper. They would like to go out on Tuesday 6 October, and they
have asked whether we will put it on our own front page and send it to
our press list the same day.

I know the paper isn't through yet. Two things would help me:

1. Should I keep 6 October, or tell them not yet?
2. Is the top of the release right? If it isn't, what could they safely say about this object?

Their draft opens like this:

   DYING DWARF GALAXY ON OUR DOORSTEP IS 99.8 PERCENT DARK MATTER

   DULUTH, Minn. -- A tiny galaxy now being torn apart by the Milky Way
   is one of the darkest objects ever found, according to a study led by
   Mei Perez of Halvorsen State University. The galaxy, called Lynx I,
   lies 124,000 light-years away and shines with the light of only about
   3,400 Suns, yet it holds hundreds of times more mass than its stars
   can account for. The team says it is one of the ten best places in the
   sky to look for the glow of dark matter particles destroying one
   another.

Thank you! No rush today, but they are keen.

Pam

Pamela Little
Press and Outreach, Perrine Scientific Publishing
Twin Falls, Idaho
```

## table1\_masks.txt

[Open the file](inputs/table1_masks.txt) · text, 2 KB

```
Title: Lynx I: A Dark-Matter-Dominated Ultra-Faint Dwarf Galaxy in the Process
    of Tidal Disruption
Authors: Perez M., Goldberg T., Garza I., Espinoza D., Hollis A.
Table: Log of DEIMOS Observations
================================================================================
Byte-by-byte Description of file: table1_masks.txt
--------------------------------------------------------------------------------
   Bytes Format Units      Label      Explanations
--------------------------------------------------------------------------------
   1-  4 A4     ---        Mask       Mask name
   6- 16 A11    ---        Date       UT date of observation
  18- 22 A5     h:m        UT         UT at mid-point of exposure sequence
  24- 33 F10.4  d          MJD        Modified Julian Date at mid-point
  35- 44 A10    h:m:s      RA         Mask center, right ascension (J2000)
  46- 54 A9     d:m:s      Dec        Mask center, declination (J2000)
  56- 58 I3     deg        PA         Position angle of mask, east of north
  60- 63 I4     ---        Nexp       Number of exposures
  65- 69 I5     s          Texp       Duration of each exposure
  71- 76 F6.1   arcsec     Seeing     Seeing, FWHM
  78- 84 F7.2   ---        Airmass    Airmass at mid-point
  86- 92 F7.2   km/s       vcorr      Heliocentric correction applied (1)
  94- 98 I5     ---        Nstar      Stars with a measured velocity
--------------------------------------------------------------------------------
Note (1): In the sense v_helio = v_obs + vcorr.
--------------------------------------------------------------------------------
L1   2023 Feb 19 09:54 59994.4125 09 05 31.5 +41 22 18  90    5  1800    0.7    1.08  -10.86    52
L2   2023 Feb 20 10:18 59995.4292 09 05 30.5 +41 22 18   0    4  1800    0.8    1.10  -11.35    49
L3   2024 Jan 12 12:12 60321.5083 09 05 55.5 +41 22 18   0    4  1800    1.0    1.08    2.86    57
L4   2024 Mar 9  08:54 60378.3708 09 05 36.9 +41 22 18  45    5  1800    0.8    1.09  -18.34    53
```

## table2\_velocities.txt

[Open the file](inputs/table2_velocities.txt) · text, 16 KB

```
Title: Lynx I: A Dark-Matter-Dominated Ultra-Faint Dwarf Galaxy in the Process
    of Tidal Disruption
Authors: Perez M., Goldberg T., Garza I., Espinoza D., Hollis A.
Table: Individual Velocity Measurements
================================================================================
Byte-by-byte Description of file: table2_velocities.txt
--------------------------------------------------------------------------------
   Bytes Format Units      Label      Explanations
--------------------------------------------------------------------------------
   1-  8 A8     ---        ID         Star identifier
  10- 20 A11    h:m:s      RA         Right ascension (J2000)
  22- 32 A11    d:m:s      Dec        Declination (J2000)
  34- 37 A4     ---        Mask       Mask name (Table 1)
  39- 48 F10.4  d          MJD        Modified Julian Date at mid-point
  50- 54 F5.1   ---        S/N        Signal-to-noise per Angstrom near 8500 A
  56- 61 F6.1   km/s       HRV        Heliocentric velocity
  63- 67 F5.2   km/s       e_HRV      Random uncertainty in HRV (1)
  69- 71 A3     ---        Mem        Membership flag (2)
--------------------------------------------------------------------------------
Note (1): From 1000 Monte Carlo realizations. Systematic floor not included.
Note (2): Y = member; V = member, velocity variable, not used in the kinematic or
    metallicity samples; H = horizontal branch member; N = non-member.
--------------------------------------------------------------------------------
LynI-001 09 04 59.86 +41 19 56.2 L1   59994.4125   8.7 -179.4  2.02 N
LynI-002 09 05 00.29 +41 20 54.4 L1   59994.4125  44.2  -44.2  0.72 N
LynI-003 09 05 02.80 +41 22 13.2 L1   59994.4125  12.5   44.7  1.33 N
LynI-004 09 05 02.84 +41 22 52.0 L1   59994.4125  29.0   18.5  0.89 N
LynI-005 09 05 03.19 +41 20 13.5 L1   59994.4125  15.3   44.2  1.29 N
LynI-006 09 05 03.40 +41 23 03.1 L1   59994.4125  55.0   69.2  0.59 N
LynI-007 09 05 05.88 +41 21 44.7 L1   59994.4125  24.8   28.4  0.90 N
LynI-008 09 05 07.22 +41 21 27.9 L1   59994.4125  26.6   65.3  0.83 N
LynI-009 09 05 08.29 +41 20 43.1 L1   59994.4125  14.1   48.9  1.32 N
LynI-010 09 05 08.98 +41 22 16.5 L1   59994.4125   8.8   41.3  1.91 N
LynI-011 09 05 10.71 +41 22 47.2 L1   59994.4125  38.6 -120.2  0.69 N
LynI-012 09 05 11.18 +41 20 09.7 L1   59994.4125  61.3  -41.1  0.67 N
LynI-013 09 05 11.77 +41 22 08.9 L1   59994.4125  29.1   94.5  0.82 N
LynI-014 09 05 11.87 +41 20 33.4 L1   59994.4125  14.4   74.0  1.31 N
LynI-015 09 05 15.35 +41 22 42.4 L1   59994.4125  15.5  107.8  1.25 Y
LynI-016 09 05 16.17 +41 18 28.0 L4   60378.3708   6.6   33.5  2.52 N
LynI-017 09 05 17.40 +41 19 31.5 L2   59995.4292  15.7   39.3  1.36 N
LynI-017 09 05 17.40 +41 19 31.5 L4   60378.3708  16.7   37.8  1.45 N
LynI-018 09 05 18.17 +41 23 53.1 L1   59994.4125  16.6   18.0  1.27 N
LynI-018 09 05 18.17 +41 23 53.1 L4   60378.3708  18.6   31.5  1.38 N
LynI-019 09 05 19.46 +41 20 56.8 L1   59994.4125   8.8   68.3  1.95 N
LynI-019 09 05 19.46 +41 20 56.8 L2   59995.4292   7.2   64.2  2.06 N
LynI-020 09 05 19.83 +41 19 25.3 L4   60378.3708  20.6   -4.2  1.25 N
LynI-021 09 05 19.98 +41 20 54.0 L1   59994.4125  24.8  -12.4  0.94 N
LynI-021 09 05 19.98 +41 20 54.0 L2   59995.4292  20.0   -8.7  1.06 N
LynI-022 09 05 20.06 +41 21 40.1 L4   60378.3708  21.8 -208.5  1.18 N
LynI-023 09 05 20.23 +41 22 44.7 L2   59995.4292  30.2   95.9  7.09 H
LynI-024 09 05 20.97 +41 17 42.0 L2   59995.4292   6.4   70.4  2.51 N
LynI-025 09 05 21.42 +41 24 47.9 L4   60378.3708   8.3   41.8  2.32 N
LynI-026 09 05 21.47 +41 28 45.1 L2   59995.4292  13.0   -6.9  1.23 N
LynI-027 09 05 21.48 +41 17 21.0 L2   59995.4292  12.5   28.0  1.37 N
LynI-028 09 05 21.62 +41 22 38.3 L2   59995.4292   6.2   38.4  2.39 N
LynI-029 09 05 21.89 +41 23 13.5 L1   59994.4125  38.9   61.4  0.73 N
LynI-029 09 05 21.89 +41 23 13.5 L2   59995.4292  33.6   60.3  0.72 N
LynI-030 09 05 21.99 +41 21 48.1 L1   59994.4125   9.5  -23.2  1.57 N
LynI-031 09 05 22.06 +41 26 17.0 L4   60378.3708   6.8 -104.7  2.67 N
LynI-032 09 05 22.66 +41 23 19.3 L2   59995.4292  19.1   12.2  1.18 N
LynI-033 09 05 22.67 +41 21 28.9 L1   59994.4125   5.6  110.7  2.60 Y
LynI-034 09 05 22.71 +41 27 18.9 L2   59995.4292  12.1   63.8  1.50 N
LynI-035 09 05 24.61 +41 21 07.6 L2   59995.4292  10.0  -43.2  1.80 N
LynI-035 09 05 24.61 +41 21 07.6 L4   60378.3708  11.0  -46.4  1.87 N
LynI-036 09 05 24.84 +41 22 47.2 L2   59995.4292  14.2  -24.1  1.36 N
LynI-037 09 05 24.86 +41 19 16.0 L4   60378.3708  40.9  -26.6  0.76 N
LynI-038 09 05 24.87 +41 20 35.2 L1   59994.4125  14.5  -19.9  1.33 N
LynI-038 09 05 24.87 +41 20 35.2 L4   60378.3708  12.5  -20.9  1.53 N
LynI-039 09 05 25.49 +41 16 52.2 L2   59995.4292  11.7  -36.1  1.60 N
LynI-040 09 05 26.29 +41 17 13.6 L2   59995.4292   5.8  -35.3  2.51 N
LynI-041 09 05 26.93 +41 23 19.9 L1   59994.4125  40.3  109.4  0.74 Y
LynI-041 09 05 26.93 +41 23 19.9 L4   60378.3708  37.6  110.2  0.85 Y
LynI-042 09 05 27.42 +41 20 52.2 L2   59995.4292   9.6 -136.9  1.54 N
LynI-043 09 05 27.63 +41 23 32.8 L1   59994.4125  12.8  -16.0  1.52 N
LynI-043 09 05 27.63 +41 23 32.8 L2   59995.4292  12.2  -16.4  1.58 N
LynI-044 09 05 28.00 +41 26 30.8 L2   59995.4292  21.4  -42.1  1.09 N
LynI-045 09 05 28.21 +41 16 04.5 L2   59995.4292  16.5   42.3  1.13 N
LynI-046 09 05 28.93 +41 23 39.2 L4   60378.3708  14.0  113.0  1.56 Y
LynI-047 09 05 29.48 +41 20 47.1 L1   59994.4125   7.2  -61.2  2.17 N
LynI-047 09 05 29.48 +41 20 47.1 L2   59995.4292   6.7  -62.1  2.28 N
LynI-048 09 05 30.26 +41 22 45.8 L4   60378.3708  17.6   -9.1  1.16 N
LynI-049 09 05 30.78 +41 21 55.0 L2   59995.4292  23.9  108.9  0.92 Y
LynI-049 09 05 30.78 +41 21 55.0 L4   60378.3708  27.4  110.9  0.96 Y
LynI-050 09 05 30.87 +41 22 15.8 L2   59995.4292  26.2  -31.2  0.83 N
LynI-051 09 05 31.13 +41 22 58.6 L1   59994.4125   9.7   27.2  1.66 N
LynI-051 09 05 31.13 +41 22 58.6 L2   59995.4292   8.2   21.6  1.89 N
LynI-052 09 05 31.73 +41 18 44.2 L4   60378.3708   4.9   41.9  2.98 N
LynI-053 09 05 32.57 +41 23 49.3 L4   60378.3708  10.2   33.0  1.80 N
LynI-054 09 05 32.78 +41 22 42.2 L4   60378.3708   5.1  109.1  3.08 Y
LynI-055 09 05 32.79 +41 25 06.3 L2   59995.4292  46.2   45.6  0.63 N
LynI-056 09 05 33.31 +41 26 39.4 L2   59995.4292  19.7   61.3  1.09 N
LynI-057 09 05 33.39 +41 23 13.7 L1   59994.4125  35.1   24.8  0.88 N
LynI-058 09 05 33.43 +41 16 47.9 L2   59995.4292  21.3   65.3  0.92 N
LynI-059 09 05 33.53 +41 24 01.6 L1   59994.4125   8.0    7.5  2.10 N
LynI-059 09 05 33.53 +41 24 01.6 L2   59995.4292   6.8   24.8  2.23 N
LynI-060 09 05 34.44 +41 22 48.4 L2   59995.4292 113.1  110.9  0.53 Y
LynI-061 09 05 35.42 +41 22 30.5 L2   59995.4292  25.3  282.6  0.94 N
LynI-062 09 05 35.59 +41 22 57.0 L2   59995.4292   4.3  109.8  2.86 Y
LynI-063 09 05 35.68 +41 21 50.8 L2   59995.4292  12.1   23.7  1.56 N
LynI-064 09 05 37.01 +41 21 38.5 L1   59994.4125  70.4  225.9  0.64 N
LynI-064 09 05 37.01 +41 21 38.5 L2   59995.4292  67.6  222.9  0.62 N
LynI-065 09 05 37.02 +41 16 20.5 L2   59995.4292   4.5 -119.7  2.65 N
LynI-066 09 05 37.22 +41 24 13.6 L4   60378.3708   7.6   30.2  2.38 N
LynI-067 09 05 37.80 +41 16 36.3 L2   59995.4292  21.0  -68.3  1.04 N
LynI-068 09 05 38.15 +41 20 49.3 L2   59995.4292  18.1  -57.7  1.20 N
LynI-068 09 05 38.15 +41 20 49.3 L4   60378.3708  20.8  -55.8  1.17 N
LynI-069 09 05 38.47 +41 22 45.9 L1   59994.4125  10.7  108.5  1.65 Y
LynI-069 09 05 38.47 +41 22 45.9 L4   60378.3708  10.5  106.5  1.71 Y
LynI-070 09 05 39.09 +41 24 28.5 L2   59995.4292   7.7  -63.2  2.05 N
LynI-071 09 05 39.28 +41 20 01.9 L4   60378.3708   8.3   35.1  2.19 N
LynI-072 09 05 39.30 +41 21 36.1 L4   60378.3708  46.8   18.0  0.73 N
LynI-073 09 05 40.15 +41 16 30.9 L2   59995.4292   5.4   38.9  2.52 N
LynI-074 09 05 40.19 +41 18 48.6 L4   60378.3708  20.5  -33.0  1.13 N
LynI-075 09 05 40.20 +41 21 19.4 L1   59994.4125  39.2   49.4  0.74 N
LynI-076 09 05 40.25 +41 20 58.3 L4   60378.3708  30.4  -13.7  0.95 N
LynI-077 09 05 40.53 +41 21 53.9 L1   59994.4125  52.2   99.3  0.60 Y
LynI-077 09 05 40.53 +41 21 53.9 L2   59995.4292  45.1  100.6  0.71 Y
LynI-078 09 05 41.93 +41 21 21.6 L4   60378.3708  18.9   35.1  1.26 N
LynI-079 09 05 42.02 +41 21 59.9 L1   59994.4125  32.5  -21.8  0.76 N
LynI-080 09 05 42.82 +41 17 45.4 L2   59995.4292  20.4   47.4  1.01 N
LynI-080 09 05 42.82 +41 17 45.4 L3   60321.5083  15.3   40.1  1.31 N
LynI-081 09 05 42.86 +41 21 31.9 L1   59994.4125   8.6   32.3  1.91 N
LynI-082 09 05 42.87 +41 20 16.3 L1   59994.4125  30.2  113.6  7.08 H
LynI-083 09 05 42.97 +41 21 37.9 L1   59994.4125  16.5  108.4  1.18 Y
LynI-083 09 05 42.97 +41 21 37.9 L2   59995.4292  16.6  106.9  1.18 Y
LynI-084 09 05 43.08 +41 23 14.3 L2   59995.4292  20.1   31.9  0.98 N
LynI-084 09 05 43.08 +41 23 14.3 L3   60321.5083  17.3   27.7  1.37 N
LynI-085 09 05 43.10 +41 23 06.0 L4   60378.3708  21.3   25.9  1.09 N
LynI-086 09 05 43.28 +41 26 15.2 L3   60321.5083  14.2   41.5  1.36 N
LynI-087 09 05 43.32 +41 22 31.0 L2   59995.4292   6.7  104.1  1.95 Y
LynI-088 09 05 43.33 +41 18 48.7 L2   59995.4292   8.8   17.2  1.71 N
LynI-089 09 05 43.33 +41 21 03.7 L1   59994.4125   9.5  -13.5  1.68 N
LynI-090 09 05 43.42 +41 20 12.7 L1   59994.4125   9.8   27.2  1.83 N
LynI-090 09 05 43.42 +41 20 12.7 L2   59995.4292   8.7   22.3  1.87 N
LynI-090 09 05 43.42 +41 20 12.7 L3   60321.5083   6.9   17.1  2.28 N
LynI-091 09 05 43.44 +41 23 06.4 L1   59994.4125  32.5  115.9  0.90 Y
LynI-091 09 05 43.44 +41 23 06.4 L3   60321.5083  22.4  118.7  1.11 Y
LynI-092 09 05 43.51 +41 24 25.5 L2   59995.4292   7.9  109.9  1.97 Y
LynI-092 09 05 43.51 +41 24 25.5 L3   60321.5083   7.5  104.5  2.32 Y
LynI-093 09 05 43.54 +41 28 13.1 L2   59995.4292   6.0    2.3  2.51 N
LynI-093 09 05 43.54 +41 28 13.1 L3   60321.5083   5.1    1.1  2.85 N
LynI-094 09 05 43.55 +41 19 49.7 L2   59995.4292   5.5   11.9  2.32 N
LynI-094 09 05 43.55 +41 19 49.7 L3   60321.5083   5.0   -5.7  2.82 N
LynI-095 09 05 43.64 +41 17 43.1 L2   59995.4292   7.3   -5.3  2.34 N
LynI-095 09 05 43.64 +41 17 43.1 L3   60321.5083   5.6   -8.4  2.68 N
LynI-096 09 05 43.68 +41 16 35.5 L2   59995.4292  31.0   71.8  0.86 N
LynI-096 09 05 43.68 +41 16 35.5 L3   60321.5083  26.3   65.0  0.96 N
LynI-097 09 05 43.88 +41 26 14.5 L3   60321.5083   4.1   14.6  3.32 N
LynI-097 09 05 43.88 +41 26 14.5 L4   60378.3708   5.3   22.3  2.87 N
LynI-098 09 05 43.94 +41 25 46.5 L3   60321.5083   7.1  -42.8  1.99 N
LynI-099 09 05 44.05 +41 19 03.4 L3   60321.5083   5.8   14.0  2.53 N
LynI-100 09 05 44.10 +41 21 13.5 L4   60378.3708  35.9  101.2  8.40 H
LynI-101 09 05 44.25 +41 21 12.1 L1   59994.4125   6.3   25.3  2.45 N
LynI-102 09 05 44.38 +41 16 46.1 L3   60321.5083  24.5   70.7  1.00 N
LynI-103 09 05 44.42 +41 26 47.5 L3   60321.5083   7.8  105.6  2.12 Y
LynI-104 09 05 44.75 +41 21 28.3 L4   60378.3708   6.1  -10.0  2.42 N
LynI-105 09 05 44.76 +41 24 41.0 L3   60321.5083  12.9   32.0  1.38 N
LynI-106 09 05 44.76 +41 20 40.7 L3   60321.5083  21.9    2.5  1.14 N
LynI-106 09 05 44.76 +41 20 40.7 L4   60378.3708  25.9    5.2  0.91 N
LynI-107 09 05 45.03 +41 23 28.8 L3   60321.5083   4.0   10.3  3.39 N
LynI-107 09 05 45.03 +41 23 28.8 L4   60378.3708   4.9   17.7  3.02 N
LynI-108 09 05 45.33 +41 21 30.4 L4   60378.3708   9.9    6.0  1.95 N
LynI-109 09 05 45.35 +41 17 46.3 L3   60321.5083  40.1   39.7  0.78 N
LynI-110 09 05 45.77 +41 22 31.6 L3   60321.5083   4.9  196.0  2.99 N
LynI-110 09 05 45.77 +41 22 31.6 L4   60378.3708   6.6  201.1  2.57 N
LynI-111 09 05 46.11 +41 19 03.8 L4   60378.3708   6.8    2.5  2.42 N
LynI-112 09 05 46.11 +41 23 14.3 L1   59994.4125   5.3   17.9  3.03 N
LynI-112 09 05 46.11 +41 23 14.3 L3   60321.5083   4.0    8.7  3.64 N
LynI-113 09 05 46.33 +41 20 54.8 L3   60321.5083   9.5  107.3  1.73 Y
LynI-113 09 05 46.33 +41 20 54.8 L4   60378.3708  11.9  107.0  1.64 Y
LynI-114 09 05 46.35 +41 23 36.2 L3   60321.5083  17.4  105.2  1.18 V
LynI-114 09 05 46.35 +41 23 36.2 L4   60378.3708  23.2  111.4  1.04 V
LynI-115 09 05 46.56 +41 24 28.4 L3   60321.5083  55.5  102.9  0.70 Y
LynI-116 09 05 46.70 +41 22 38.5 L1   59994.4125   8.0  111.4  2.02 Y
LynI-116 09 05 46.70 +41 22 38.5 L3   60321.5083   6.0  106.8  2.63 Y
LynI-117 09 05 46.93 +41 26 55.1 L3   60321.5083   4.8  171.7  3.18 N
LynI-118 09 05 47.07 +41 19 58.5 L3   60321.5083  11.6   25.8  1.61 N
LynI-118 09 05 47.07 +41 19 58.5 L4   60378.3708  14.2   29.4  1.26 N
LynI-119 09 05 47.09 +41 20 05.9 L3   60321.5083  26.7  -50.6  0.97 N
LynI-120 09 05 47.58 +41 17 16.8 L3   60321.5083  15.8  116.1  1.38 N
LynI-121 09 05 48.37 +41 23 51.8 L1   59994.4125  10.9   15.2  1.69 N
LynI-121 09 05 48.37 +41 23 51.8 L4   60378.3708  10.3   14.5  1.77 N
LynI-122 09 05 48.71 +41 19 52.3 L4   60378.3708   7.3   66.2  2.13 N
LynI-123 09 05 49.21 +41 25 28.3 L4   60378.3708  44.8  -49.1  0.73 N
LynI-124 09 05 49.37 +41 23 31.2 L3   60321.5083   6.4  107.4  2.32 Y
LynI-125 09 05 49.63 +41 20 15.7 L3   60321.5083   7.0   18.4  2.22 N
LynI-125 09 05 49.63 +41 20 15.7 L4   60378.3708  10.0   18.9  1.85 N
LynI-126 09 05 49.81 +41 21 58.6 L3   60321.5083  22.9  253.8  1.01 N
LynI-126 09 05 49.81 +41 21 58.6 L4   60378.3708  29.4  258.1  0.83 N
LynI-127 09 05 50.05 +41 22 39.5 L4   60378.3708  12.2   13.8  1.81 N
LynI-128 09 05 51.35 +41 25 44.8 L3   60321.5083  12.8  105.7  1.43 Y
LynI-129 09 05 51.43 +41 20 54.2 L3   60321.5083  14.4   54.9  1.37 N
LynI-129 09 05 51.43 +41 20 54.2 L4   60378.3708  17.2   61.0  1.26 N
LynI-130 09 05 51.75 +41 22 34.2 L1   59994.4125  13.1  -24.4  1.51 N
LynI-130 09 05 51.75 +41 22 34.2 L3   60321.5083  10.1  -23.3  1.66 N
LynI-130 09 05 51.75 +41 22 34.2 L4   60378.3708  12.2  -21.3  1.59 N
LynI-131 09 05 52.30 +41 22 45.7 L3   60321.5083  43.2   34.1  0.87 N
LynI-131 09 05 52.30 +41 22 45.7 L4   60378.3708  54.6   42.3  0.72 N
LynI-132 09 05 52.32 +41 23 04.5 L3   60321.5083  31.0   14.5  0.89 N
LynI-132 09 05 52.32 +41 23 04.5 L4   60378.3708  40.6   14.0  0.85 N
LynI-133 09 05 52.44 +41 24 35.3 L3   60321.5083   4.8  111.3  2.93 Y
LynI-133 09 05 52.44 +41 24 35.3 L4   60378.3708   6.3  108.2  2.32 Y
LynI-134 09 05 53.11 +41 21 28.1 L4   60378.3708   5.9   22.6  2.48 N
LynI-135 09 05 53.57 +41 21 29.5 L1   59994.4125   6.3   38.1  2.22 N
LynI-135 09 05 53.57 +41 21 29.5 L3   60321.5083   4.8   34.1  3.00 N
LynI-136 09 05 53.72 +41 20 12.9 L1   59994.4125  19.6   42.3  1.06 N
LynI-136 09 05 53.72 +41 20 12.9 L4   60378.3708  19.8   38.8  1.25 N
LynI-137 09 05 54.27 +41 23 42.5 L3   60321.5083   9.6   21.1  1.64 N
LynI-138 09 05 54.66 +41 26 16.8 L4   60378.3708  20.2    8.8  1.13 N
LynI-139 09 05 54.68 +41 20 40.9 L3   60321.5083   9.5  104.9  1.75 Y
LynI-140 09 05 55.41 +41 20 04.4 L3   60321.5083   4.2  107.3  3.18 Y
LynI-141 09 05 55.83 +41 20 56.0 L1   59994.4125  20.0   40.7  1.15 N
LynI-142 09 05 55.94 +41 19 55.1 L1   59994.4125  18.8   34.1  1.26 N
LynI-143 09 05 56.13 +41 27 20.6 L3   60321.5083  19.2   16.2  1.06 N
LynI-144 09 05 56.33 +41 23 31.9 L1   59994.4125  20.0   38.5  1.16 N
LynI-144 09 05 56.33 +41 23 31.9 L3   60321.5083  16.2   33.5  1.21 N
LynI-145 09 05 56.48 +41 23 07.3 L3   60321.5083   6.5   53.9  2.40 N
LynI-145 09 05 56.48 +41 23 07.3 L4   60378.3708   8.0   60.5  2.11 N
LynI-146 09 05 56.94 +41 21 41.5 L3   60321.5083  28.7   41.7  0.96 N
LynI-147 09 05 57.00 +41 22 27.1 L3   60321.5083   5.5   96.0  2.41 Y
LynI-148 09 05 57.22 +41 22 25.1 L3   60321.5083  15.7  103.0  1.17 Y
LynI-149 09 05 58.07 +41 22 25.1 L3   60321.5083   5.0  146.3  2.76 N
LynI-150 09 05 58.08 +41 25 51.5 L4   60378.3708  20.0   53.6  1.14 N
LynI-151 09 05 58.17 +41 23 09.3 L3   60321.5083  29.8    2.3  0.94 N
LynI-152 09 05 58.58 +41 23 50.4 L1   59994.4125   8.4   -0.7  1.96 N
LynI-152 09 05 58.58 +41 23 50.4 L3   60321.5083   6.3   -1.5  2.32 N
LynI-153 09 05 59.65 +41 23 20.2 L1   59994.4125  11.1  -22.0  1.76 N
LynI-154 09 06 00.22 +41 21 48.8 L1   59994.4125  10.2   32.9  1.68 N
LynI-154 09 06 00.22 +41 21 48.8 L3   60321.5083   7.8   32.5  2.11 N
LynI-155 09 06 01.55 +41 21 42.3 L3   60321.5083  19.6  -50.2  1.09 N
LynI-156 09 06 02.04 +41 16 53.2 L3   60321.5083   8.3   -3.2  2.15 N
LynI-157 09 06 02.92 +41 21 00.8 L3   60321.5083   5.1   28.5  2.94 N
LynI-158 09 06 05.43 +41 18 40.0 L3   60321.5083  14.6  -25.4  1.31 N
LynI-159 09 06 06.87 +41 27 22.2 L3   60321.5083  15.5    3.8  1.43 N
```

## table3\_stars.txt

[Open the file](inputs/table3_stars.txt) · text, 25 KB

```
Title: Lynx I: A Dark-Matter-Dominated Ultra-Faint Dwarf Galaxy in the Process
    of Tidal Disruption
Authors: Perez M., Goldberg T., Garza I., Espinoza D., Hollis A.
Table: Photometry, Astrometry, Velocities and Metallicities
================================================================================
Byte-by-byte Description of file: table3_stars.txt
--------------------------------------------------------------------------------
   Bytes Format Units      Label      Explanations
--------------------------------------------------------------------------------
   1-  8 A8     ---        ID         Star identifier
  10- 20 A11    h:m:s      RA         Right ascension (J2000)
  22- 32 A11    d:m:s      Dec        Declination (J2000)
  34- 38 F5.2   mag        g0         Extinction-corrected g
  40- 44 F5.2   mag        r0         Extinction-corrected r
  46- 49 I4     ---        Nobs       Number of masks
  51- 57 F7.2   km/s       HRV        Combined heliocentric velocity
  59- 63 F5.2   km/s       e_HRV      Uncertainty in HRV as used in Section 4
  65- 69 F5.1   ---        S/N        Combined S/N per Angstrom
  71- 76 F6.2   dex        [Fe/H]     Metallicity
  78- 85 F8.2   dex        e_[Fe/H]   Uncertainty in [Fe/H]
  87- 91 F5.2   mas        Plx        Gaia DR3 parallax
  93- 97 F5.2   mas        e_Plx      Uncertainty in Plx
  99-104 F6.2   mas/yr     pmRA       Gaia DR3 proper motion in RA*cos(Dec)
 106-111 F6.2   mas/yr     e_pmRA     Uncertainty in pmRA
 113-118 F6.2   mas/yr     pmDE       Gaia DR3 proper motion in Dec
 120-125 F6.2   mas/yr     e_pmDE     Uncertainty in pmDE
 127-130 F4.2   ---        RUWE       Gaia DR3 RUWE
 132-136 F5.2   Angstrom   EWCaT      Equivalent width, Ca II 8542 + 8662
 138-142 F5.2   Angstrom   EWMgI      Equivalent width, Mg I 8807
 144-146 A3     ---        Mem        Membership flag (1)
--------------------------------------------------------------------------------
Note (1): As in Table 2.
--------------------------------------------------------------------------------
LynI-001 09 04 59.86 +41 19 56.2 20.88 20.34    1 -179.40  2.02   8.7                  0.18  0.31  -7.52   0.25  -0.28   0.22 1.09             N
LynI-002 09 05 00.29 +41 20 54.4 18.80 18.16    1  -44.20  0.72  44.2                  0.14  0.11  -0.75   0.09   0.60   0.08 1.05             N
LynI-003 09 05 02.80 +41 22 13.2 20.38 19.74    1   44.70  1.33  12.5                  0.25  0.23  -5.94   0.19  -3.93   0.17 1.05             N
LynI-004 09 05 02.84 +41 22 52.0 19.21 18.62    1   18.50  0.89  29.0                  0.28  0.12   5.41   0.11  -5.23   0.10 1.03             N
LynI-005 09 05 03.19 +41 20 13.5 20.00 19.52    1   44.20  1.29  15.3                  0.57  0.21  -8.26   0.17   0.84   0.15 1.03             N
LynI-006 09 05 03.40 +41 23 03.1 18.62 17.89    1   69.20  0.59  55.0                  0.27  0.09  -5.76   0.07  -0.28   0.07 1.05             N
LynI-007 09 05 05.88 +41 21 44.7 19.35 18.96    1   28.40  0.90  24.8                  0.39  0.15  -4.93   0.13  -2.38   0.11 1.02             N
LynI-008 09 05 07.22 +41 21 27.9 19.47 18.79    1   65.30  0.83  26.6                  0.63  0.13  -3.05   0.12   2.15   0.10 1.03             N
LynI-009 09 05 08.29 +41 20 43.1 20.21 19.72    1   48.90  1.32  14.1                  0.27  0.23  -2.36   0.18  -2.02   0.16 1.02             N
LynI-010 09 05 08.98 +41 22 16.5 20.73 20.28    1   41.30  1.91   8.8                  0.92  0.29   0.16   0.24  -5.04   0.22 1.06             N
LynI-011 09 05 10.71 +41 22 47.2 18.89 18.22    1 -120.20  0.69  38.6                  0.40  0.11   1.70   0.09 -13.00   0.08 1.07             N
LynI-012 09 05 11.18 +41 20 09.7 18.41 17.72    1  -41.10  0.67  61.3                  0.63  0.08   3.61   0.07   7.73   0.06 1.08             N
LynI-013 09 05 11.77 +41 22 08.9 19.39 18.71    1   94.50  0.82  29.1                  0.10  0.13   0.14   0.11  -9.29   0.10 1.04             N
LynI-014 09 05 11.87 +41 20 33.4 20.02 19.65    1   74.00  1.31  14.4                  0.73  0.22  -1.23   0.18  -2.14   0.16 1.03             N
LynI-015 09 05 15.35 +41 22 42.4 20.10 19.59    1  107.80  1.25  15.5  -2.51     0.18 -0.00  0.22  -0.44   0.17  -1.30   0.15 1.02  1.96  0.07 Y
LynI-016 09 05 16.17 +41 18 28.0 21.03 20.63    1   33.50  2.52   6.6                  0.59  0.33  -7.23   0.29  -3.62   0.26 1.04             N
LynI-017 09 05 17.40 +41 19 31.5 19.83 19.45    2   38.60  0.99  22.9                  0.89  0.17  -7.82   0.16  -1.40   0.14 1.02             N
LynI-018 09 05 18.17 +41 23 53.1 19.83 19.35    2   24.19  0.93  24.9                  0.01  0.19  -2.01   0.15  -4.02   0.14 1.08             N
LynI-019 09 05 19.46 +41 20 56.8 20.69 20.34    2   66.36  1.42  11.4                 -0.18  0.32   3.74   0.25   1.77   0.22 1.02             N
LynI-020 09 05 19.83 +41 19 25.3 19.81 19.18    1   -4.20  1.25  20.6                  0.14  0.16  -5.30   0.14 -12.88   0.13 1.10             N
LynI-021 09 05 19.98 +41 20 54.0 19.46 18.98    2  -10.77  0.70  31.9                  0.11  0.14   1.34   0.13   1.65   0.11 1.03             N
LynI-022 09 05 20.06 +41 21 40.1 19.72 19.09    1 -208.50  1.18  21.8                  0.62  0.17  -7.38   0.14  -6.89   0.12 1.05             N
LynI-023 09 05 20.23 +41 22 44.7 18.42 18.66    1   95.90  7.09  30.2                 -0.07  0.13  -0.30   0.11  -0.92   0.10 1.05             H
LynI-024 09 05 20.97 +41 17 42.0 20.90 20.59    1   70.40  2.51   6.4                  0.12  0.32   2.66   0.28  -3.95   0.25 1.03             N
LynI-025 09 05 21.42 +41 24 47.9 20.96 20.41    1   41.80  2.32   8.3                  0.40  0.32   0.73   0.26  -3.30   0.23 1.05             N
LynI-026 09 05 21.47 +41 28 45.1 20.01 19.51    1   -6.90  1.23  13.0                  0.02  0.20  -0.15   0.17  -8.07   0.15 1.10             N
LynI-027 09 05 21.48 +41 17 21.0 19.96 19.59    1   28.00  1.37  12.5                  0.63  0.20   0.40   0.17  -4.09   0.15 1.02             N
LynI-028 09 05 21.62 +41 22 38.3 20.96 20.65    1   38.40  2.39   6.2                  0.60  0.34  -8.14   0.29  -5.74   0.26 1.04             N
LynI-029 09 05 21.89 +41 23 13.5 18.78 18.26    2   60.84  0.51  51.4                  0.40  0.10  -0.68   0.09  -1.89   0.08 1.05             N
LynI-030 09 05 21.99 +41 21 48.1 20.41 20.06    1  -23.20  1.57   9.5                  0.11  0.24  -3.86   0.22  -3.23   0.19 1.11             N
LynI-031 09 05 22.06 +41 26 17.0 21.24 20.67    1 -104.70  2.67   6.8                  0.45  0.34  -0.14   0.30  -3.37   0.26 1.06             N
LynI-032 09 05 22.66 +41 23 19.3 19.50 19.14    1   12.20  1.18  19.1                  0.79  0.18  -5.68   0.14  -5.16   0.12 1.04             N
LynI-033 09 05 22.67 +41 21 28.9 21.28 20.83    1  110.70  2.60   5.6                                                                          Y
LynI-034 09 05 22.71 +41 27 18.9 20.28 19.80    1   63.80  1.50  12.1                  0.91  0.21  -2.52   0.19 -13.07   0.17 1.02             N
LynI-035 09 05 24.61 +41 21 07.6 20.42 20.01    2  -44.74  1.30  14.9                  0.31  0.27   3.17   0.21  -7.79   0.19 1.04             N
LynI-036 09 05 24.84 +41 22 47.2 19.83 19.43    1  -24.10  1.36  14.2                 -0.04  0.19  -5.83   0.16   7.27   0.14 1.04             N
LynI-037 09 05 24.86 +41 19 16.0 19.03 18.33    1  -26.60  0.76  40.9                  0.32  0.11  -7.19   0.09  -5.14   0.08 1.05             N
LynI-038 09 05 24.87 +41 20 35.2 20.21 19.70    2  -20.33  1.00  19.1                  1.36  0.21  -0.95   0.18  -0.54   0.16 1.06             N
LynI-039 09 05 25.49 +41 16 52.2 20.37 19.77    1  -36.10  1.60  11.7                 -0.08  0.23   1.82   0.19  -8.30   0.17 1.06             N
LynI-040 09 05 26.29 +41 17 13.6 21.28 20.71    1  -35.30  2.51   5.8                                                                          N
LynI-041 09 05 26.93 +41 23 19.9 18.83 18.26    2  109.74  0.56  55.1  -2.58     0.12 -0.14  0.10  -0.37   0.09  -1.00   0.08 1.05  1.67  0.11 Y
LynI-042 09 05 27.42 +41 20 52.2 20.56 20.00    1 -136.90  1.54   9.6                  0.65  0.26  -0.50   0.21   1.97   0.19 1.04             N
LynI-043 09 05 27.63 +41 23 32.8 20.38 19.75    2  -16.19  1.10  17.7                  1.30  0.21  -1.33   0.19  -1.04   0.17 1.11             N
LynI-044 09 05 28.00 +41 26 30.8 19.62 19.03    1  -42.10  1.09  21.4                  0.23  0.15  -5.29   0.13  -6.10   0.12 1.09             N
LynI-045 09 05 28.21 +41 16 04.5 19.84 19.19    1   42.30  1.13  16.5                 -0.10  0.18   0.25   0.14 -10.90   0.13 1.06             N
LynI-046 09 05 28.93 +41 23 39.2 20.19 19.71    1  113.00  1.56  14.0  -2.86     0.19  0.29  0.23  -0.43   0.18  -0.77   0.16 1.09  1.91  0.05 Y
LynI-047 09 05 29.48 +41 20 47.1 21.13 20.57    2  -61.63  1.57   9.8                  0.48  0.33   0.30   0.28  -5.99   0.25 1.08             N
LynI-048 09 05 30.26 +41 22 45.8 19.92 19.25    1   -9.10  1.16  17.6                  0.89  0.16   4.68   0.15   6.96   0.13 1.06             N
LynI-049 09 05 30.78 +41 21 55.0 19.35 18.83    2  109.86  0.66  36.4  -2.48     0.13 -0.07  0.14  -0.43   0.12  -1.24   0.11 1.05  2.33  0.08 Y
LynI-050 09 05 30.87 +41 22 15.8 19.26 18.63    1  -31.20  0.83  26.2                  0.86  0.12  -1.18   0.11   0.61   0.10 1.05             N
LynI-051 09 05 31.13 +41 22 58.6 20.74 20.15    2   24.76  1.25  12.7                  0.82  0.28   2.36   0.23 -14.08   0.20 1.02             N
LynI-052 09 05 31.73 +41 18 44.2 21.35 21.00    1   41.90  2.98   4.9                                                                          N
LynI-053 09 05 32.57 +41 23 49.3 20.41 20.06    1   33.00  1.80  10.2                  1.10  0.28  -1.99   0.22  -6.22   0.19 1.05             N
LynI-054 09 05 32.78 +41 22 42.2 21.45 21.00    1  109.10  3.08   5.1                                                                          Y
LynI-055 09 05 32.79 +41 25 06.3 18.39 17.94    1   45.60  0.63  46.2                  1.04  0.09  -3.08   0.08  -3.31   0.07 1.08             N
LynI-056 09 05 33.31 +41 26 39.4 19.51 19.04    1   61.30  1.09  19.7                  1.31  0.15  -5.79   0.13 -10.90   0.12 1.08             N
LynI-057 09 05 33.39 +41 23 13.7 18.96 18.52    1   24.80  0.88  35.1                  0.62  0.13  -3.85   0.10  -2.29   0.09 1.03             N
LynI-058 09 05 33.43 +41 16 47.9 19.32 18.90    1   65.30  0.92  21.3                  0.10  0.15  -0.86   0.12  -5.38   0.11 1.13             N
LynI-059 09 05 33.53 +41 24 01.6 20.96 20.37    2   15.63  1.53  10.5                  0.14  0.30   2.20   0.25  -4.83   0.23 1.03             N
LynI-060 09 05 34.44 +41 22 48.4 17.52 16.86    1  110.90  0.53 113.1  -3.10     0.11  0.07  0.05  -0.27   0.04  -1.05   0.04 1.06  2.19  0.06 Y
LynI-061 09 05 35.42 +41 22 30.5 19.29 18.72    1  282.60  0.94  25.3                  0.44  0.13   1.43   0.11 -16.82   0.10 1.02             N
LynI-062 09 05 35.59 +41 22 57.0 21.50 21.07    1  109.80  2.86   4.3                                                                          Y
LynI-063 09 05 35.68 +41 21 50.8 20.37 19.75    1   23.70  1.56  12.1                  0.45  0.21   0.27   0.19   4.08   0.17 1.08             N
LynI-064 09 05 37.01 +41 21 38.5 18.24 17.50    2  224.35  0.45  97.6                  0.89  0.07   3.14   0.06 -10.49   0.05 1.06             N
LynI-065 09 05 37.02 +41 16 20.5 21.51 20.94    1 -119.70  2.65   4.5                                                                          N
LynI-066 09 05 37.22 +41 24 13.6 21.13 20.53    1   30.20  2.38   7.6                  0.08  0.35   2.98   0.28  -6.06   0.24 1.03             N
LynI-067 09 05 37.80 +41 16 36.3 19.57 18.98    1  -68.30  1.04  21.0                  0.38  0.15  -5.72   0.13  -7.99   0.11 1.04             N
LynI-068 09 05 38.15 +41 20 49.3 19.77 19.22    2  -56.73  0.84  27.6                  0.10  0.16   3.87   0.14   0.88   0.13 1.05             N
LynI-069 09 05 38.47 +41 22 45.9 20.49 20.02    2  107.54  1.19  15.0  -1.79     0.18  0.02  0.24  -0.29   0.21  -1.00   0.19 1.02  2.47  0.10 Y
LynI-070 09 05 39.09 +41 24 28.5 20.85 20.37    1  -63.20  2.05   7.7                  0.92  0.28  -1.79   0.25  -4.87   0.23 1.04             N
LynI-071 09 05 39.28 +41 20 01.9 20.94 20.33    1   35.10  2.19   8.3                  0.31  0.28   1.89   0.25   2.53   0.22 1.03             N
LynI-072 09 05 39.30 +41 21 36.1 18.55 17.97    1   18.00  0.73  46.8                  0.49  0.09  -6.15   0.08  -4.83   0.07 1.03             N
LynI-073 09 05 40.15 +41 16 30.9 21.33 20.82    1   38.90  2.52   5.4                                                                          N
LynI-074 09 05 40.19 +41 18 48.6 19.82 19.15    1  -33.00  1.13  20.5                  0.88  0.16  -2.90   0.14  -6.32   0.12 1.04             N
LynI-075 09 05 40.20 +41 21 19.4 18.98 18.29    1   49.40  0.74  39.2                  0.53  0.11  -8.24   0.09  -1.98   0.08 1.09             N
LynI-076 09 05 40.25 +41 20 58.3 19.18 18.61    1  -13.70  0.95  30.4                  1.02  0.13   6.63   0.11  -7.77   0.09 1.07             N
LynI-077 09 05 40.53 +41 21 53.9 18.55 17.92    2   99.84  0.46  69.0  -1.14     0.12  0.58  0.11  -0.21   0.08  -1.16   0.07 1.02  4.87  0.74 Y
LynI-078 09 05 41.93 +41 21 21.6 19.86 19.21    1   35.10  1.26  18.9                  0.48  0.16   1.44   0.14  -3.24   0.13 1.02             N
LynI-079 09 05 42.02 +41 21 59.9 19.10 18.54    1  -21.80  0.76  32.5                  0.22  0.12   4.97   0.10   0.33   0.09 1.02             N
LynI-080 09 05 42.82 +41 17 45.4 19.55 19.11    2   44.68  0.80  25.5                  0.93  0.15  -3.57   0.14  -0.13   0.12 1.05             N
LynI-081 09 05 42.86 +41 21 31.9 20.78 20.22    1   32.30  1.91   8.6                  0.01  0.28   6.50   0.24  -0.88   0.21 1.05             N
LynI-082 09 05 42.87 +41 20 16.3 18.26 18.42    1  113.60  7.08  30.2                 -0.17  0.11  -0.41   0.10  -1.03   0.09 1.04             H
LynI-083 09 05 42.97 +41 21 37.9 19.82 19.34    2  107.65  0.83  23.4  -2.39     0.14  0.08  0.18  -0.37   0.15  -1.01   0.14 1.04  2.11  0.09 Y
LynI-084 09 05 43.08 +41 23 14.3 19.69 19.09    2   30.48  0.80  26.5                  0.26  0.15  -6.23   0.14   0.66   0.12 1.03             N
LynI-085 09 05 43.10 +41 23 06.0 19.57 19.04    1   25.90  1.09  21.3                  0.64  0.15  -4.72   0.13  -6.64   0.12 1.09             N
LynI-086 09 05 43.28 +41 26 15.2 19.82 19.21    1   41.50  1.36  14.2                  0.53  0.16   0.01   0.14  -1.64   0.13 1.10             N
LynI-087 09 05 43.32 +41 22 31.0 20.89 20.43    1  104.10  1.95   6.7                  0.03  0.33  -0.37   0.26  -1.22   0.23 1.08             Y
LynI-088 09 05 43.33 +41 18 48.7 20.59 20.11    1   17.20  1.71   8.8                  0.83  0.27   0.71   0.22 -16.71   0.20 1.06             N
LynI-089 09 05 43.33 +41 21 03.7 20.52 20.17    1  -13.50  1.68   9.5                  0.40  0.28  -7.68   0.23   3.27   0.20 1.07             N
LynI-090 09 05 43.42 +41 20 12.7 20.74 20.16    3   22.90  1.13  14.8                  0.42  0.27   5.66   0.23   0.01   0.20 1.05             N
LynI-091 09 05 43.44 +41 23 06.4 19.17 18.65    2  117.01  0.70  39.5  -2.29     0.12 -0.04  0.12  -0.44   0.11  -0.98   0.10 1.04  2.23  0.10 Y
LynI-092 09 05 43.51 +41 24 25.5 20.66 20.21    2  107.64  1.50  10.9  -1.47     0.23 -0.17  0.29  -0.39   0.24  -1.10   0.21 1.03  2.94  0.13 Y
LynI-093 09 05 43.54 +41 28 13.1 21.06 20.66    2    1.78  1.88   7.9                 -0.06  0.35  -4.21   0.29 -12.82   0.26 1.07             N
LynI-094 09 05 43.55 +41 19 49.7 20.98 20.65    2    4.80  1.79   7.4                  0.89  0.35  -1.79   0.29  -3.25   0.26 1.11             N
LynI-095 09 05 43.64 +41 17 43.1 20.85 20.45    2   -6.64  1.76   9.2                  0.23  0.31   3.09   0.26  -3.90   0.24 1.13             N
LynI-096 09 05 43.68 +41 16 35.5 18.95 18.48    2   68.77  0.64  40.7                  1.03  0.12  -4.89   0.10  -8.28   0.09 1.05             N
LynI-097 09 05 43.88 +41 26 14.5 21.39 20.93    2   19.01  2.17   6.7                                                                          N
LynI-098 09 05 43.94 +41 25 46.5 20.64 20.15    1  -42.80  1.99   7.1                  0.38  0.26  -3.69   0.23  -6.28   0.20 1.09             N
LynI-099 09 05 44.05 +41 19 03.4 21.00 20.57    1   14.00  2.53   5.8                  0.50  0.34  -4.09   0.28  -9.56   0.25 1.10             N
LynI-100 09 05 44.10 +41 21 13.5 18.40 18.60    1  101.20  8.40  35.9                 -0.04  0.12  -0.42   0.11  -1.03   0.09 1.03             H
LynI-101 09 05 44.25 +41 21 12.1 21.08 20.76    1   25.30  2.45   6.3                                                                          N
LynI-102 09 05 44.38 +41 16 46.1 19.05 18.57    1   70.70  1.00  24.5                  0.29  0.12  -2.70   0.10  -4.29   0.09 1.02             N
LynI-103 09 05 44.42 +41 26 47.5 20.56 20.07    1  105.60  2.12   7.8                 -0.09  0.27  -0.36   0.22  -1.19   0.19 1.03             Y
LynI-104 09 05 44.75 +41 21 28.3 21.07 20.72    1  -10.00  2.42   6.1                                                                          N
LynI-105 09 05 44.76 +41 24 41.0 19.89 19.47    1   32.00  1.38  12.9                  0.25  0.20   2.61   0.16   2.48   0.14 1.03             N
LynI-106 09 05 44.76 +41 20 40.7 19.37 18.75    2    4.15  0.71  33.9                  0.23  0.14  -3.31   0.11  -6.69   0.10 1.05             N
LynI-107 09 05 45.03 +41 23 28.8 21.55 20.98    2   14.43  2.25   6.3                                                                          N
LynI-108 09 05 45.33 +41 21 30.4 20.60 20.11    1    6.00  1.95   9.9                  1.74  0.24  -0.68   0.22  -4.06   0.20 1.06             N
LynI-109 09 05 45.35 +41 17 46.3 18.59 17.88    1   39.70  0.78  40.1                  0.60  0.09  -3.69   0.07   1.92   0.07 1.04             N
LynI-110 09 05 45.77 +41 22 31.6 21.09 20.70    2  198.93  1.95   8.2                                                                          N
LynI-111 09 05 46.11 +41 19 03.8 21.16 20.70    1    2.50  2.42   6.8                                                                          N
LynI-112 09 05 46.11 +41 23 14.3 21.43 21.00    2   14.13  2.33   6.6                                                                          N
LynI-113 09 05 46.33 +41 20 54.8 20.36 19.90    2  107.14  1.19  15.2  -2.95     0.18  0.11  0.23  -0.23   0.20  -1.21   0.18 1.02  1.98  0.13 Y
LynI-114 09 05 46.35 +41 23 36.2 19.54 19.03    2  108.69  0.78  29.0  -2.01     0.13 -0.06  0.16  -0.31   0.13  -1.02   0.12 1.03  2.86  0.12 V
LynI-115 09 05 46.56 +41 24 28.4 18.18 17.56    1  102.90  0.70  55.5  -2.40     0.12  0.03  0.08  -0.41   0.06  -1.05   0.06 1.04  2.51  0.14 Y
LynI-116 09 05 46.70 +41 22 38.5 20.95 20.48    2  109.69  1.60  10.0  -2.48     0.25 -0.05  0.31  -0.01   0.27  -0.96   0.24 1.05  2.38  0.20 Y
LynI-117 09 05 46.93 +41 26 55.1 21.01 20.70    1  171.70  3.18   4.8                                                                          N
LynI-118 09 05 47.07 +41 19 58.5 20.18 19.53    2   28.03  0.99  18.3                 -0.21  0.21  -3.98   0.17  -5.32   0.15 1.06             N
LynI-119 09 05 47.09 +41 20 05.9 19.04 18.47    1  -50.60  0.97  26.7                  0.31  0.11   1.05   0.10  -1.71   0.09 1.04             N
LynI-120 09 05 47.58 +41 17 16.8 19.90 19.25    1  116.10  1.38  15.8                  0.85  0.18  -5.77   0.15  -7.18   0.13 1.07             N
LynI-121 09 05 48.37 +41 23 51.8 20.55 20.07    2   14.87  1.22  15.0                  0.17  0.24  -0.71   0.22  -4.07   0.19 1.04             N
LynI-122 09 05 48.71 +41 19 52.3 20.87 20.50    1   66.20  2.13   7.3                  0.38  0.30  -1.67   0.27   2.60   0.24 1.08             N
LynI-123 09 05 49.21 +41 25 28.3 18.81 18.09    1  -49.10  0.73  44.8                  0.94  0.09  -1.57   0.08  -2.48   0.07 1.04             N

… (the rest is in the original file)
```
