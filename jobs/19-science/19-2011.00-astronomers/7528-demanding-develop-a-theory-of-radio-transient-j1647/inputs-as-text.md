# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Adams\_note\_white\_dwarf\_pulsar.pdf

[Open the file](inputs/Adams_note_white_dwarf_pulsar.pdf) · PDF, 45 KB

```
R. Adams, 15 December 2025   ·   1
A white dwarf pulsar in CRT J1647−1912
Rosemary Adams
Circulated to the Consortium, 15 December 2025
Summary. The source is the white dwarf in the optical binary. It turns once in 1564.98 s and shines by
the same process as a radio pulsar, with a surface field near 109 G. The M dwarf is a passive companion
in a 9.56 h orbit whose wind from time to time smothers the radio beam.
1. Identification
The blue component of the counterpart is a white dwarf of 11 500 K. The chance of finding a white dwarf
with an M dwarf companion at the position of a radio transient is far smaller than the figure for field stars in
general. The optical report finds the radio period in the i-band light, at 1565.1 ± 1.9 s. The radio clock is
therefore in this system, and since the M dwarf cannot turn in 26 minutes without flying apart, it is the white
dwarf. I take the parallax distance, 215 pc.
A 1564.98 s orbit is also excluded. A main-sequence star of 0.19 M☉ would overflow its Roche lobe at any
period below about two hours.
2. Emission
The radio properties are those of a rotation-powered pulsar scaled up. For a dipole of polar field Bp on a star
of radius R and angular frequency Ω, the potential across the polar cap is
ΔV ≈ BpR3Ω2 / 2c2.
Pair creation in neutron-star pulsars fails below about 1012 V. With R = 7.2 × 108 cm and Ω = 4.0 × 10−3 s−1
the same threshold requires Bp ≈ 109 G. This is the top of the range known for white dwarfs, but it is inside
it. The braking is then magnetic dipole radiation, as in a pulsar,
IΩ|dΩ/dt| = Bp2R6Ω4 / 6c3,
and a secular lengthening of the period should be measurable once the Consortium has a timing solution. The
moment of inertia of a white dwarf is some 105 times that of a neutron star, so energy is not a difficulty. I
have not attempted a detailed budget.
3. Active intervals
The wind of an active M dwarf can absorb or scatter a beam at 1.4 GHz. I expect the beam to be clear for part
of each orbit and to be blocked for the rest. With the orbital period of 9.56 h the active intervals should recur
once or twice per orbit, at 9.56 or 4.78 h. They do not: the observed separations within a session are near 3.4
h. I attribute this to clumps in the wind, and expect the separations to scatter more widely as the sample
grows.
The sawtooth I regard as subpulse drift, well known in slow pulsars, in which the emitting regions circulate
about the magnetic axis. The drift seems always to have the same sense and the same rate, which is also seen
in some pulsars. The sign of circular polarisation is not understood in pulsars generally and I make nothing of
it here.
4. What would distinguish the two proposals
Dr Kelly's star should have no optical modulation at the radio period. It has one. His precession should have
no connection with the binary. If the active intervals can be shown to follow the orbit, his proposal fails. I
note that the star has been silent for long stretches of observation. A quarter of all sessions were empty,
which is natural for a clumpy wind and has no explanation under precession.
```

## CRTC\_memo\_R-31\_radio\_summary.docx

[Open the file](inputs/CRTC_memo_R-31_radio_summary.docx) · Word document, 83 KB

#### CRT J1647−1912: summary of the radio observations

D. Begay, for the radio group. Consortium memo R-31, 14 November 2025. Accompanies J1647_pulse_list_v3.csv and J1647_session_log.xlsx.

##### Data

The pulse list holds 279 pulses from 108 sessions: eight archive sessions of 2014 and 2015, recovered from the Hay Plain survey data, and 100 sessions between March 2023 and September 2025. Peak times come from a Gaussian fit to each pulse, are corrected to the Solar System barycentre at infinite frequency, and are in TDB. Their scatter is dominated by the source, not by noise; we estimate 8 s for a typical pulse. Widths are full width at half maximum. 26 sessions produced no pulse, which we put down to the intermittency of the source.

##### Period

A search of the 2023–2025 arrival times gives one outstanding period, 1564.98 s, with every pulse in the list within about an eighth of a turn of the predicted time. Residuals from this period are not random. Within an active interval the pulses come steadily earlier, by 210 to 320 s in total, and the next interval begins late again (Figure 1). We call this the sawtooth. It is present in every interval with more than three pulses, in all seasons, and its slope does not depend on flux density. We have not published a period derivative because the sawtooth prevents a conventional timing solution.

(picture)

*Figure 1. Residuals from a constant period of 1564.98 s in four long sessions.*

##### Pulses

Pulses are single-peaked Gaussians to a good approximation, with a typical width of 70 s. The width shows no dependence on flux density or on position within an active interval. Pulses near the middle of an interval are brighter on average than those at its edges, with a scatter of about a factor of 1.7 from pulse to pulse. Linear polarisation is near 70 per cent. Circular polarisation is weak but well measured; its sign does not change within an interval and is not the same in all intervals.

Twelve pulses were recorded simultaneously at 0.35 and 1.4 GHz from Hay Plain. Together with the slope across the 1.4 GHz band they give a spectral index of −1.6 ± 0.2, and the two nights with the 3 GHz receiver are consistent with the same index. We see no turnover between 0.3 and 3 GHz. Peak flux densities in the list refer to 1.4 GHz.

The dispersion measure is 17.8 ± 0.4 pc cm⁻³ in every season. The two Galactic electron-density models in common use give distances of 0.48 and 1.0 kpc for this line of sight. The rotation measure is −14 ± 3 rad m⁻².

##### Position

| Data                  | Mean epoch | RA (ICRS)     | Dec (ICRS)    | Error, each axis |
|-----------------------|------------|---------------|---------------|------------------|
| 2014-15 (HPA archive) | 2014.9     | 16:47:28.7090 | -19:12:10.988 | 0.16″            |
| 2023 (CVA)            | 2023.5     | 16:47:28.6749 | -19:12:11.616 | 0.09″            |
| 2025 (CVA)            | 2025.4     | 16:47:28.6619 | -19:12:11.722 | 0.07″            |

The three positions agree to within an arcsecond and we recommend their mean, 16:47:28.6819, -19:12:11.442.

##### Rates

The source has been active in every year observed. We have no reliable statistics on how often it fails to appear, because sessions were scheduled around other programmes and vary from one hour to more than seven.

## CRTC\_optical\_report\_25-04.pdf

[Open the file](inputs/CRTC_optical_report_25-04.pdf) · PDF, 301 KB

```
--- page 1 of 4 ---
CRTC Optical Report 25-04   ·   1
Optical observations of the counterpart to CRT J1647−1912
F. Flores and C. Dubois
Coastal Range Transient Consortium, Optical Report 25-04, 20 October 2025
1. Counterpart and astrometry
One star lies within 2″ of the radio position. The astrometric catalogue gives, at epoch 2016.0 (ICRS), RA
16h47m28s.7040, Dec −19°12′11″.160, parallax 4.65 ± 0.13 mas, proper motion μα* = −62.4 ± 0.2 and μδ =
−57.8 ± 0.2 mas yr−1, RUWE 1.09. The star is single in our 0″.6 imaging. It is redder than the field in i − K
and bluer than the field in NUV − g.
Band
NUV
u
g
r
i
z
J
H
Ks
AB mag
19.58
18.89
18.60
18.03
17.46
16.90
16.19
16.16
16.46
error
0.06
0.04
0.02
0.02
0.02
0.02
0.03
0.04
0.05
Table 1. Photometry, corrected for E(B−V) = 0.03.
2. Spectrum
The mean spectrum (Figure 1; 16 × 900 s, resolution 3.5 Å, instrumental response removed with two
standards each night) is the sum of a blue continuum and an M dwarf. TiO band indices give M4.5 V ± 0.5.
Using the parallax and the Ks magnitude we adopt a mass of 0.19 ± 0.02 M☉ and a radius of 0.22 ± 0.01 R☉
for it. Narrow Balmer emission is present, moves with the M dwarf, and is of a strength common in active
M4–M5 dwarfs. There is no He II 4686 Å emission.
Fitting the photometry with two components at the parallax distance, the blue component is a 11 500 ± 600
K source of radius 0.0104 ± 0.0006 R☉, contributing about 83 per cent of the light in g and 21 per cent in i.
We call it the white dwarf.

--- page 2 of 4 ---
CRTC Optical Report 25-04   ·   2
Figure 1. Upper: mean spectrum, May–June 2025. Lower: the same after subtraction of an M4.5 V template and division by
a smooth continuum, in 10 Å bins.
The narrow features are all accounted for. Six broad, shallow depressions are not (Table 2). They are present
with either night's flux standards and in both arms of the spectrograph, do not move with the M dwarf, and
correspond to no telluric or molecular band. None is at the rest wavelength of a Balmer line, where a white
dwarf of this temperature would show deep absorption. We list them without identification.
Centroid (Å, air)
FWHM (Å)
Depth of blue component
Remark
4734 ± 6
80
0.08
4842 ± 5
65
0.14
Hβ emission on red wing
4911 ± 6
70
0.08
6380 ± 8
85
0.08
6552 ± 7
70
0.13
partly filled by Hα emission
6701 ± 7
80
0.08
Table 2. Unidentified broad depressions. Blueward of 4500 Å there are others, too blended to measure.
3. Radial velocities
Velocities were measured from the Na I 8183, 8195 Å doublet of the M dwarf. The programme ran in queue
mode, normally one exposure a night. Table 3 lists the sixteen velocities; Table 4 gives circular-orbit fits at
each acceptable period.
MJD (BJD TDB)
v (km/s)
err
MJD
v (km/s)
err
60817.38815
112.2
17.3
60836.31721
-197.2
13.6
60817.41777
189.8
16.2
60836.35210
-277.7
16.1
60824.36054
-187.5
12.7
60837.33015
175.3
12.8

--- page 3 of 4 ---
CRTC Optical Report 25-04   ·   3
MJD (BJD TDB)
v (km/s)
err
MJD
v (km/s)
err
60828.34408
-183.3
12.2
60840.29829
-184.8
12.8
60829.31599
17.1
13.4
60844.31215
-234.4
15.4
60829.34905
143.8
11.8
60845.27504
101.3
14.1
60834.34378
-247.5
16.7
60845.30679
236.8
17.7
60835.30342
72.1
11.8
60849.26258
141.7
12.8
Table 3. Na I velocities, barycentric.
Period (h)
K (km/s)
γ (km/s)
Blue-to-red crossing (MJD, TDB)
χ² (12 d.o.f.)
15.9348 ± 0.0014
355 ± 6
-31 ± 5
60792.1147 ± 0.003
15.0
9.5612 ± 0.0013
260 ± 6
-30 ± 5
60792.2522 ± 0.003
11.8
6.8296 ± 0.0008
230 ± 6
-30 ± 5
60792.3145 ± 0.003
12.7
5.3124 ± 0.0005
221 ± 6
-28 ± 5
60792.3473 ± 0.003
24.6
Table 4. Circular-orbit solutions.
We adopt 9.56 h, which has the lowest χ² (Figure 2). The photometry shows no eclipse of either star.
Figure 2. Velocities folded on the adopted period.
4. High-speed photometry
Simultaneous g and i photometry was obtained on 21 and 24 June 2025 with the Cuyama 0.9 m (30 s
cadence; file J1647_fast_photometry_2025Jun.csv). Times are mid-exposure BJD in TDB, less 2 400 000.5.
The periodograms are in Figure 3.

--- page 4 of 4 ---
CRTC Optical Report 25-04   ·   4
Figure 3. Amplitude spectra of both nights together, after removing a quadratic from each night.
In i the strongest short-period signal is at 1565.1 ± 1.9 s, semi-amplitude 1.5 per cent. This equals the radio
period and we take it as confirmation that the radio period is the rotation period of the white dwarf. In g the
strongest signal is at 1471.4 ± 1.6 s, semi-amplitude 2.1 per cent. It differs from the radio period by 6 per
cent and has no counterpart of comparable strength in i. Flickering can produce spurious peaks in runs this
short, and we attach no weight to it.
```

## J1647\_fast\_photometry\_2025Jun.csv

[Open the file](inputs/J1647_fast_photometry_2025Jun.csv) · CSV table, 51 KB

| mid\_exposure\_bjd\_tdb\_mjd | g\_rel\_flux | g\_err | i\_rel\_flux | i\_err |
|---|---|---|---|---|
| 60847.198231 | 1.0061 | 0.0110 | 0.9762 | 0.0070 |
| 60847.198579 | 0.9909 | 0.0110 | 0.9767 | 0.0070 |
| 60847.198926 | 0.9556 | 0.0110 | 0.9826 | 0.0070 |
| 60847.199273 | 0.9909 | 0.0110 | 0.9869 | 0.0070 |
| 60847.199620 | 0.9613 | 0.0110 | 0.9783 | 0.0070 |
| 60847.199968 | 0.9917 | 0.0110 | 0.9793 | 0.0070 |
| 60847.200315 | 0.9804 | 0.0110 | 0.9937 | 0.0070 |
| 60847.200662 | 0.9645 | 0.0110 | 0.9696 | 0.0070 |
| 60847.201009 | 0.9772 | 0.0110 | 0.9790 | 0.0070 |
| 60847.201356 | 0.9698 | 0.0110 | 0.9875 | 0.0070 |
| 60847.201704 | 0.9572 | 0.0110 | 0.9943 | 0.0070 |
| 60847.202051 | 0.9635 | 0.0110 | 0.9814 | 0.0070 |
| 60847.202398 | 0.9607 | 0.0110 | 0.9849 | 0.0070 |
| 60847.202745 | 0.9893 | 0.0110 | 0.9898 | 0.0070 |
| 60847.203093 | 0.9789 | 0.0110 | 0.9963 | 0.0070 |
| 60847.203440 | 0.9829 | 0.0110 | 0.9810 | 0.0070 |
| 60847.203787 | 1.0011 | 0.0110 | 1.0035 | 0.0070 |
| 60847.204134 | 0.9998 | 0.0110 | 1.0008 | 0.0070 |
| 60847.204481 | 0.9876 | 0.0110 | 1.0053 | 0.0070 |
| 60847.204829 | 0.9788 | 0.0110 | 1.0005 | 0.0070 |
| 60847.205176 | 0.9927 | 0.0110 | 1.0019 | 0.0070 |
| 60847.205523 | 1.0116 | 0.0110 | 1.0033 | 0.0070 |
| 60847.205870 | 1.0143 | 0.0110 | 1.0142 | 0.0070 |
| 60847.206218 | 1.0048 | 0.0110 | 1.0069 | 0.0070 |
| 60847.206565 | 0.9945 | 0.0110 | 1.0112 | 0.0070 |
| 60847.206912 | 0.9951 | 0.0110 | 1.0075 | 0.0070 |
| 60847.207259 | 1.0313 | 0.0110 | 1.0020 | 0.0070 |
| 60847.207606 | 1.0104 | 0.0110 | 0.9966 | 0.0070 |
| 60847.208301 | 1.0253 | 0.0110 | 0.9941 | 0.0070 |
| 60847.208648 | 1.0318 | 0.0110 | 1.0060 | 0.0070 |
| 60847.208995 | 1.0270 | 0.0110 | 1.0022 | 0.0070 |
| 60847.209343 | 1.0291 | 0.0110 | 1.0060 | 0.0070 |
| 60847.209690 | 1.0320 | 0.0110 | 0.9920 | 0.0070 |
| 60847.210037 | 1.0271 | 0.0110 | 0.9936 | 0.0070 |
| 60847.210384 | 1.0089 | 0.0110 | 0.9935 | 0.0070 |
| 60847.210731 | 1.0299 | 0.0110 | 0.9908 | 0.0070 |
| 60847.211079 | 1.0215 | 0.0110 | 0.9996 | 0.0070 |
| 60847.211426 | 1.0212 | 0.0110 | 0.9852 | 0.0070 |
| 60847.211773 | 1.0154 | 0.0110 | 0.9912 | 0.0070 |
| 60847.212120 | 0.9859 | 0.0110 | 0.9797 | 0.0070 |
| 60847.212468 | 1.0149 | 0.0110 | 0.9861 | 0.0070 |
| 60847.212815 | 1.0213 | 0.0110 | 0.9825 | 0.0070 |
| 60847.213162 | 1.0437 | 0.0110 | 0.9758 | 0.0070 |
| 60847.213509 | 0.9810 | 0.0110 | 0.9763 | 0.0070 |
| 60847.213856 | 1.0104 | 0.0110 | 0.9863 | 0.0070 |
| 60847.214204 | 1.0112 | 0.0110 | 0.9861 | 0.0070 |
| 60847.214551 | 0.9834 | 0.0110 | 0.9847 | 0.0070 |
| 60847.214898 | 0.9961 | 0.0110 | 0.9753 | 0.0070 |
| 60847.215245 | 0.9867 | 0.0110 | 0.9782 | 0.0070 |
| 60847.215593 | 0.9808 | 0.0110 | 0.9783 | 0.0070 |
| 60847.215940 | 0.9901 | 0.0110 | 0.9721 | 0.0070 |
| 60847.216287 | 0.9882 | 0.0110 | 0.9649 | 0.0070 |
| 60847.216634 | 0.9713 | 0.0110 | 0.9751 | 0.0070 |
| 60847.216981 | 0.9767 | 0.0110 | 1.0029 | 0.0070 |
| 60847.217329 | 0.9823 | 0.0110 | 0.9628 | 0.0070 |
| 60847.217676 | 0.9854 | 0.0110 | 0.9664 | 0.0070 |
| 60847.218023 | 0.9866 | 0.0110 | 0.9707 | 0.0070 |
| 60847.218370 | 0.9961 | 0.0110 | 0.9794 | 0.0070 |
| 60847.218718 | 0.9747 | 0.0110 | 0.9869 | 0.0070 |

… (1,220 more rows in the original file)

## J1647\_pulse\_list\_v3.csv

[Open the file](inputs/J1647_pulse_list_v3.csv) · CSV table, 18 KB

| pulse\_id | session\_id | array | t\_peak\_mjd\_bary\_tdb | s\_peak\_jy | s\_peak\_err\_jy | fwhm\_s | lin\_frac | circ\_frac\_v | note |
|---|---|---|---|---|---|---|---|---|---|
| J1647-0001 | HPA-001 | HPA | 56820.405676 | 1.072 | 0.045 | 84 | 0.72 | -0.20 |   |
| J1647-0002 | HPA-001 | HPA | 56820.422918 | 0.544 | 0.043 | 69 | 0.69 | -0.14 |   |
| J1647-0003 | HPA-001 | HPA | 56820.516074 | 1.235 | 0.044 | 84 | 0.70 | +0.18 |   |
| J1647-0004 | HPA-001 | HPA | 56820.533227 | 3.216 | 0.045 | 74 | 0.71 | +0.03 |   |
| J1647-0005 | HPA-001 | HPA | 56820.550406 | 2.190 | 0.045 | 72 | 0.81 | +0.11 |   |
| J1647-0006 | HPA-002 | HPA | 56821.511973 | 0.862 | 0.054 | 70 | 0.81 | -0.13 |   |
| J1647-0007 | HPA-002 | HPA | 56821.529408 | 3.034 | 0.054 | 74 | 0.78 | -0.15 |   |
| J1647-0008 | HPA-002 | HPA | 56821.546669 | 0.854 | 0.045 | 72 | 0.78 | -0.13 |   |
| J1647-0009 | HPA-002 | HPA | 56821.656810 | 2.474 | 0.049 | 57 | 0.49 | +0.13 |   |
| J1647-0010 | HPA-002 | HPA | 56821.674068 | 5.653 | 0.056 | 54 | 0.60 | +0.12 |   |
| J1647-0011 | HPA-002 | HPA | 56821.691369 | 3.585 | 0.052 | 64 | 0.72 | +0.20 |   |
| J1647-0012 | HPA-003 | HPA | 56847.413542 | 1.553 | 0.040 | 69 | 0.71 | -0.21 |   |
| J1647-0013 | HPA-003 | HPA | 56847.430893 | 1.103 | 0.046 | 70 | 0.76 | -0.13 |   |
| J1647-0014 | HPA-003 | HPA | 56847.448101 | 0.620 | 0.042 | 58 | 0.73 | -0.16 |   |
| J1647-0015 | HPA-003 | HPA | 56847.541325 | 0.562 | 0.047 | 76 | 0.63 | +0.14 |   |
| J1647-0016 | HPA-003 | HPA | 56847.558307 | 3.076 | 0.043 | 74 | 0.90 | +0.15 |   |
| J1647-0017 | HPA-003 | HPA | 56847.575591 | 3.184 | 0.040 | 78 | 0.74 | +0.15 |   |
| J1647-0018 | HPA-003 | HPA | 56847.592916 | 0.693 | 0.038 | 73 | 0.66 | +0.21 |   |
| J1647-0019 | HPA-004 | HPA | 56871.322547 | 2.777 | 0.043 | 62 | 0.80 | -0.09 |   |
| J1647-0020 | HPA-004 | HPA | 56871.340064 | 0.904 | 0.043 | 74 | 0.63 | -0.19 |   |
| J1647-0021 | HPA-004 | HPA | 56871.450294 | 1.149 | 0.041 | 62 | 0.74 | +0.11 |   |
| J1647-0022 | HPA-004 | HPA | 56871.467355 | 7.670 | 0.050 | 68 | 0.61 | +0.09 | bright; sub-structure on 1-3 s |
| J1647-0023 | HPA-004 | HPA | 56871.484566 | 1.692 | 0.040 | 69 | 0.83 | +0.15 |   |
| J1647-0024 | HPA-004 | HPA | 56871.501986 | 0.349 | 0.040 | 69 | 0.81 | +0.11 |   |
| J1647-0025 | HPA-005 | HPA | 57151.570993 | 0.882 | 0.039 | 65 | 0.68 | -0.17 |   |
| J1647-0026 | HPA-005 | HPA | 57151.588141 | 1.019 | 0.041 | 67 | 0.84 | -0.11 |   |
| J1647-0027 | HPA-005 | HPA | 57151.605433 | 1.318 | 0.039 | 72 | 0.68 | -0.19 |   |
| J1647-0028 | HPA-005 | HPA | 57151.715790 | 1.551 | 0.038 | 58 | 0.73 | +0.10 |   |
| J1647-0029 | HPA-005 | HPA | 57151.732845 | 0.655 | 0.041 | 69 | 0.53 | +0.14 |   |
| J1647-0030 | HPA-005 | HPA | 57151.750075 | 0.706 | 0.034 | 75 | 0.63 | +0.24 |   |
| J1647-0031 | HPA-006 | HPA | 57152.567129 | 0.656 | 0.053 | 77 | 0.77 | +0.16 |   |
| J1647-0032 | HPA-006 | HPA | 57152.584333 | 3.550 | 0.053 | 73 | 0.70 | +0.13 |   |
| J1647-0033 | HPA-006 | HPA | 57152.601554 | 4.043 | 0.051 | 78 | 0.84 | +0.21 |   |
| J1647-0034 | HPA-006 | HPA | 57152.711851 | 1.635 | 0.050 | 60 | 0.79 | -0.13 |   |
| J1647-0035 | HPA-006 | HPA | 57152.729207 | 2.124 | 0.057 | 66 | 0.54 | -0.17 |   |
| J1647-0036 | HPA-006 | HPA | 57152.746372 | 1.249 | 0.052 | 66 | 0.74 | -0.09 |   |
| J1647-0037 | HPA-007 | HPA | 57189.409534 | 0.390 | 0.043 | 77 | 0.75 | -0.13 |   |
| J1647-0038 | HPA-007 | HPA | 57189.426691 | 0.955 | 0.051 | 71 | 0.82 | -0.10 |   |
| J1647-0039 | HPA-007 | HPA | 57189.444023 | 1.171 | 0.047 | 82 | 0.74 | -0.17 |   |
| J1647-0040 | HPA-007 | HPA | 57189.571663 | 2.886 | 0.050 | 77 | 0.56 | +0.18 |   |
| J1647-0041 | HPA-007 | HPA | 57189.588870 | 2.145 | 0.042 | 66 | 0.59 | +0.18 |   |
| J1647-0042 | HPA-007 | HPA | 57189.606014 | 0.454 | 0.044 | 74 | 0.65 | +0.09 |   |
| J1647-0043 | HPA-007 | HPA | 57189.699092 | 0.845 | 0.051 | 64 | 0.66 | -0.18 |   |
| J1647-0044 | HPA-008 | HPA | 57224.421677 | 0.828 | 0.042 | 66 | 0.77 | -0.05 |   |
| J1647-0045 | HPA-008 | HPA | 57224.439001 | 1.592 | 0.048 | 86 | 0.59 | -0.17 |   |
| J1647-0046 | HPA-008 | HPA | 57224.456164 | 1.130 | 0.044 | 55 | 0.86 | -0.08 |   |
| J1647-0047 | HPA-008 | HPA | 57224.566382 | 2.159 | 0.049 | 67 | 0.78 | +0.18 |   |
| J1647-0048 | HPA-008 | HPA | 57224.583603 | 1.156 | 0.046 | 86 | 0.65 | +0.04 |   |
| J1647-0049 | CVA-009 | CVA | 60024.506269 | 1.143 | 0.038 | 66 | 0.72 | -0.19 |   |
| J1647-0050 | CVA-009 | CVA | 60024.523684 | 2.474 | 0.043 | 68 | 0.48 | -0.20 |   |
| J1647-0051 | CVA-010 | CVA | 60032.476252 | 2.483 | 0.031 | 53 | 0.61 | -0.21 |   |
| J1647-0052 | CVA-010 | CVA | 60032.493310 | 0.346 | 0.035 | 60 | 0.65 | -0.19 |   |
| J1647-0053 | CVA-010 | CVA | 60032.510260 | 0.555 | 0.030 | 64 | 0.83 | -0.17 |   |
| J1647-0054 | CVA-011 | CVA | 60033.489418 | 1.761 | 0.039 | 88 | 0.75 | +0.12 |   |
| J1647-0055 | CVA-011 | CVA | 60033.506633 | 0.817 | 0.034 | 88 | 0.71 | +0.11 |   |
| J1647-0056 | CVA-013 | CVA | 60062.344950 | 1.434 | 0.045 | 72 | 0.69 | -0.22 |   |
| J1647-0057 | CVA-013 | CVA | 60062.362239 | 2.175 | 0.042 | 82 | 0.57 | -0.07 |   |
| J1647-0058 | CVA-014 | CVA | 60077.270951 | 0.492 | 0.043 | 64 | 0.61 | +0.09 |   |
| J1647-0059 | CVA-014 | CVA | 60077.288304 | 1.438 | 0.036 | 65 | 0.65 | +0.16 |   |

… (220 more rows in the original file)

## J1647\_session\_log.xlsx

[Open the file](inputs/J1647_session_log.xlsx) · Excel workbook, 11 KB

**Sheet: Sessions**

| Coastal Range Transient Consortium: CRT J1647-1912 radio sessions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Session start/stop in UTC at the array. Limit is the 7-sigma single-pulse peak flux density for a 60 s wide pulse. Compiled D. Begay, 2025-11-07 |   |   |   |   |   |   |   |   |
| session\_id | array | start\_utc | stop\_utc | duration\_h | limit\_jy | pulses | observer | remarks |
| HPA-001 | HPA | 2014-06-12 09:23 | 2014-06-12 15:02 | 5.65 | 0.29 | 5 | archive | archive reprocessing |
| HPA-002 | HPA | 2014-06-13 10:37 | 2014-06-13 18:16 | 7.65 | 0.34 | 6 | archive | archive reprocessing |
| HPA-003 | HPA | 2014-07-09 08:37 | 2014-07-09 15:16 | 6.65 | 0.29 | 7 | archive | archive reprocessing |
| HPA-004 | HPA | 2014-08-02 06:41 | 2014-08-02 12:18 | 5.62 | 0.3 | 6 | archive | archive reprocessing |
| HPA-005 | HPA | 2015-05-09 12:20 | 2015-05-09 18:44 | 6.4 | 0.26 | 6 | archive | archive reprocessing |
| HPA-006 | HPA | 2015-05-10 11:58 | 2015-05-10 18:58 | 7 | 0.36 | 6 | archive | archive reprocessing |
| HPA-007 | HPA | 2015-06-16 09:40 | 2015-06-16 16:51 | 7.18 | 0.31 | 7 | archive | archive reprocessing |
| HPA-008 | HPA | 2015-07-21 07:54 | 2015-07-21 13:56 | 6.03 | 0.32 | 5 | archive | archive reprocessing |
| CVA-009 | CVA | 2023-03-21 11:46 | 2023-03-21 12:46 | 1 | 0.27 | 2 | DB |   |
| CVA-010 | CVA | 2023-03-29 10:50 | 2023-03-29 13:50 | 3 | 0.21 | 3 | DB |   |
| CVA-011 | CVA | 2023-03-30 11:26 | 2023-03-30 12:41 | 1.25 | 0.25 | 2 | FF |   |
| HPA-012 | HPA | 2023-04-11 14:41 | 2023-04-11 16:11 | 1.5 | 0.17 | 0 | DB | no pulse |
| CVA-013 | CVA | 2023-04-28 07:46 | 2023-04-28 08:46 | 1 | 0.29 | 2 | FF |   |
| CVA-014 | CVA | 2023-05-13 06:00 | 2023-05-13 08:30 | 2.5 | 0.26 | 4 | BR |   |
| CVA-015 | CVA | 2023-05-30 06:20 | 2023-05-30 07:50 | 1.5 | 0.23 | 0 | DB | wind stow at end; no pulse |
| CVA-016 | CVA | 2023-06-02 06:57 | 2023-06-02 09:27 | 2.5 | 0.29 | 3 | BR |   |
| CVA-017 | CVA | 2023-06-03 06:11 | 2023-06-03 07:41 | 1.5 | 0.22 | 0 | DB | no pulse |
| HPA-018 | HPA | 2023-06-07 11:02 | 2023-06-07 12:02 | 1 | 0.22 | 2 | DB |   |
| HPA-019 | HPA | 2023-06-12 10:29 | 2023-06-12 15:59 | 5.5 | 0.19 | 7 | AP |   |
| CVA-020 | CVA | 2023-06-28 05:28 | 2023-06-28 08:28 | 3 | 0.24 | 3 | FF |   |
| HPA-021 | HPA | 2023-07-02 09:15 | 2023-07-02 10:45 | 1.5 | 0.16 | 1 | DB |   |
| CVA-022 | CVA | 2023-07-05 03:54 | 2023-07-05 07:54 | 4 | 0.24 | 4 | FF | mild ionospheric scintillation |
| HPA-023 | HPA | 2023-07-25 09:38 | 2023-07-25 13:38 | 4 | 0.16 | 5 | RA |   |
| CVA-024 | CVA | 2023-08-06 02:00 | 2023-08-06 06:00 | 4 | 0.27 | 4 | DB |   |
| HPA-025 | HPA | 2023-08-07 09:18 | 2023-08-07 11:48 | 2.5 | 0.2 | 1 | RA |   |
| HPA-026 | HPA | 2023-08-16 07:19 | 2023-08-16 08:34 | 1.25 | 0.21 | 3 | RA |   |
| CVA-027 | CVA | 2023-08-23 23:32 | 2023-08-24 01:02 | 1.5 | 0.21 | 4 | DB |   |
| CVA-028 | CVA | 2023-08-28 00:04 | 2023-08-28 01:04 | 1 | 0.23 | 1 | BR |   |
| HPA-029 | HPA | 2023-09-04 07:11 | 2023-09-04 12:41 | 5.5 | 0.17 | 6 | DB |   |
| CVA-030 | CVA | 2023-09-11 00:17 | 2023-09-11 01:47 | 1.5 | 0.27 | 1 | DB |   |
| CVA-031 | CVA | 2023-09-11 23:30 | 2023-09-12 01:30 | 2 | 0.24 | 1 | BR |   |
| CVA-032 | CVA | 2023-09-13 00:07 | 2023-09-13 03:07 | 3 | 0.24 | 3 | FF |   |
| HPA-033 | HPA | 2024-03-11 18:28 | 2024-03-11 20:28 | 2 | 0.16 | 1 | AP |   |
| CVA-034 | CVA | 2024-03-14 11:12 | 2024-03-14 15:12 | 4 | 0.24 | 3 | BR |   |
| HPA-035 | HPA | 2024-03-15 15:48 | 2024-03-15 18:18 | 2.5 | 0.17 | 4 | RA | wind stow at end |
| HPA-036 | HPA | 2024-03-20 17:47 | 2024-03-20 18:47 | 1 | 0.16 | 0 | AP | no pulse |
| HPA-037 | HPA | 2024-03-26 17:48 | 2024-03-26 23:18 | 5.5 | 0.22 | 5 | DB |   |
| CVA-038 | CVA | 2024-03-27 10:41 | 2024-03-27 13:41 | 3 | 0.28 | 4 | BR |   |
| HPA-039 | HPA | 2024-04-01 14:08 | 2024-04-01 17:08 | 3 | 0.19 | 4 | DB | solar sidelobes first 10 min |
| HPA-040 | HPA | 2024-04-03 16:00 | 2024-04-03 17:00 | 1 | 0.17 | 1 | DB | RFI below 1.1 GHz |
| HPA-041 | HPA | 2024-04-04 16:09 | 2024-04-04 21:39 | 5.5 | 0.19 | 4 | DB |   |
| CVA-042 | CVA | 2024-04-09 10:39 | 2024-04-09 11:54 | 1.25 | 0.26 | 2 | CD |   |
| CVA-043 | CVA | 2024-04-20 08:55 | 2024-04-20 14:15 | 5.33 | 0.22 | 5 | FF |   |
| CVA-044 | CVA | 2024-05-05 08:50 | 2024-05-05 10:05 | 1.25 | 0.27 | 1 | DB |   |
| CVA-045 | CVA | 2024-05-09 08:10 | 2024-05-09 10:40 | 2.5 | 0.23 | 3 | BR |   |
| CVA-046 | CVA | 2024-05-12 06:59 | 2024-05-12 10:59 | 4 | 0.28 | 4 | DB |   |
| CVA-047 | CVA | 2024-05-16 07:25 | 2024-05-16 10:25 | 3 | 0.21 | 3 | FF |   |
| CVA-048 | CVA | 2024-05-18 07:36 | 2024-05-18 11:36 | 4 | 0.28 | 5 | DB |   |
| HPA-049 | HPA | 2024-05-20 10:57 | 2024-05-20 11:57 | 1 | 0.17 | 2 | AP |   |
| CVA-050 | CVA | 2024-06-09 05:18 | 2024-06-09 07:48 | 2.5 | 0.22 | 2 | FF |   |
| HPA-051 | HPA | 2024-06-10 12:24 | 2024-06-10 17:54 | 5.5 | 0.17 | 5 | DB |   |
| CVA-052 | CVA | 2024-06-14 04:18 | 2024-06-14 06:18 | 2 | 0.27 | 2 | CD | solar sidelobes first 10 min |
| CVA-053 | CVA | 2024-06-20 05:05 | 2024-06-20 06:35 | 1.5 | 0.21 | 0 | BR | no pulse |
| HPA-054 | HPA | 2024-06-30 10:16 | 2024-06-30 15:46 | 5.5 | 0.15 | 7 | RA |   |
| HPA-055 | HPA | 2024-07-04 09:58 | 2024-07-04 12:58 | 3 | 0.16 | 2 | DB |   |
| CVA-056 | CVA | 2024-07-06 04:13 | 2024-07-06 07:13 | 3 | 0.28 | 0 | DB | no pulse |
| HPA-057 | HPA | 2024-07-11 09:14 | 2024-07-11 10:14 | 1 | 0.21 | 0 | DB | no pulse |

… (51 more rows in the original file)

**Sheet: Arrays**

| array | location | centre\_ghz | band\_ghz | note |
|---|---|---|---|---|
| CVA | Cuyama Valley, California | 1.40 | 1.15-1.65 | 28 x 10 m, interferometric positions |
| HPA | Hay Plain, New South Wales | 1.40 | 1.10-1.80 | single-pulse backend; 0.35 GHz receiver available from 2024 |
| Archive | HPA survey data of 2014-15 reprocessed in 2025 with the current single-pulse pipeline; clocks traceable to UTC throughout. |   |   |   |

## June2026\_candidate\_blocks.xlsx

[Open the file](inputs/June2026_candidate_blocks.xlsx) · Excel workbook, 6 KB

**Sheet: Candidate blocks**

| CRT J1647-1912: candidate blocks, June 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| B. Russell, scheduling. Rev 2, 2026-01-12 |   |   |   |   |   |   |   |
| block | array | start\_utc | stop\_utc | hours | limit\_jy\_7sigma | fast g/i photometry | notes |
| B01 | CVA | 2026-06-09 04:15 | 2026-06-09 09:00 | 4.75 | 0.24 | no | 0.9 m committed elsewhere |
| B02 | HPA | 2026-06-10 09:20 | 2026-06-10 12:20 | 3 | 0.18 | yes | photometry from Hay Plain 1.0 m |
| B03 | CVA | 2026-06-12 04:20 | 2026-06-12 08:05 | 3.75 | 0.24 | yes | photometry from Cuyama 0.9 m |
| B04 | HPA | 2026-06-12 10:25 | 2026-06-12 15:25 | 5 | 0.18 | yes |   |
| B05 | CVA | 2026-06-13 05:10 | 2026-06-13 07:25 | 2.25 | 0.24 | yes |   |
| B06 | HPA | 2026-06-14 11:55 | 2026-06-14 15:25 | 3.5 | 0.18 | no | 1.0 m committed elsewhere |
| B07 | HPA | 2026-06-15 09:00 | 2026-06-15 11:30 | 2.5 | 0.18 | yes |   |
| B08 | CVA | 2026-06-17 04:40 | 2026-06-17 09:40 | 5 | 0.24 | yes | photometry from Cuyama 0.9 m |
| B09 | HPA | 2026-06-17 10:00 | 2026-06-17 15:00 | 5 | 0.18 | yes |   |
| B10 | CVA | 2026-06-18 04:45 | 2026-06-18 06:30 | 1.75 | 0.24 | yes |   |
| B11 | HPA | 2026-06-20 09:35 | 2026-06-20 14:35 | 5 | 0.18 | no | 1.0 m closed for mirror work 19-20 June |
| B12 | HPA | 2026-06-21 09:35 | 2026-06-21 12:35 | 3 | 0.18 | yes |   |
| Limits: the Committee can accept no more than four blocks, and no more than 16.0 hours in total. |   |   |   |   |   |   |   |
| Blocks are taken whole. Start and stop cannot be moved and a block cannot be split. |   |   |   |   |   |   |   |
| Photometry, where offered, runs for the full block: g and i together, 30 s cadence, same instrument as June 2025. |   |   |   |   |   |   |   |
| Radio settings as in 2025 (1.4 GHz centre, full polarisation). Source is above 15 degrees throughout every block. |   |   |   |   |   |   |   |

## Kelly\_note\_precessing\_magnetar.pdf

[Open the file](inputs/Kelly_note_precessing_magnetar.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
C. Kelly, 17 December 2025   ·   1
CRT J1647−1912 as a freely precessing magnetar
Carlos Kelly
Circulated to the Consortium, revised 17 December 2025
Summary. I propose that CRT J1647−1912 is an isolated, strongly magnetised neutron star rotating once
every 1564.98 s, at about 1 kpc, whose radio beam is carried on and off our line of sight by free
precession. The M dwarf at the same position is in the foreground and has nothing to do with it.
1. Why a neutron star
Coherent radio pulses with 70 per cent linear polarisation are what neutron stars make. The duty cycle, about
4.5 per cent, is ordinary for a radio pulsar. The flux density reaches several janskys, and only a neutron star is
known to produce brightness temperatures of this order as a matter of course.
At 1564.98 s the star lies far beyond the death line for any ordinary field, and rotation cannot pay for the
radio emission. This is no objection. Magnetars are not powered by rotation. An internal field of 1015 G in a
star of 10 km radius holds
EB ≈ (B2/8π)(4πR3/3) ≈ 2 × 1047 erg,
enough to supply 1032 erg s−1 for tens of millions of years. Any argument against this picture that starts from
the spin-down rate misses its target. Spin-down to so long a period is possible if the star had a fallback disc
or lost angular momentum in giant flares early in its life.
2. Distance and the M dwarf
The dispersion measure, 17.8 pc cm−3, corresponds to 0.48 kpc in one electron-density model and 1.0 kpc in
the other. I prefer the second, which fits pulsars with parallaxes in this quadrant better. The M dwarf has a
parallax distance of 215 pc. Both cannot be right if they are one system.
The mean radio position in memo R-31 is 0″.42 from the catalogue position of the star. The error of the mean
is about 0″.07 on each axis. The two positions therefore disagree by some 4σ. Stars this bright or brighter
have a surface density of about 8000 per square degree here, so the chance of one lying within 2″ of any
given position is 1 in 130. That is uncomfortable but not decisive, and a survey that looks at many transients
will meet such a case.
3. The active intervals
In sessions long enough to contain two active intervals, their centres are 3.4 h apart. I identify this with free
precession. If the star is deformed along an axis inclined to its spin, the beam moves in latitude with the
precession period Pp, and is seen only when its latitude matches ours. The required period is
Pp = 3.41 h.
Precession also modulates the rotational phase. For a wobble angle θ the arrival time departs from uniform
rotation by up to about (θ cot χ)/2π turns, where χ is the angle between beam and symmetry axis. The
sawtooth of about ±120 s, or 0.08 of a turn, needs θ cot χ ≈ 0.5, which is acceptable. The changes of sign in
circular polarisation follow from our crossing the beam on alternate sides of its axis.
4. Predictions
(a) The interval between active intervals will be stable to a few per cent over years, lengthening slowly as the
star is braked. (b) The source will show an X-ray outburst, with 0.2–1 keV thermal emission, within a
decade. The present limit of 1.1 × 10−14 erg s−1 cm−2 is already below most quiescent magnetars at 1 kpc, so
the star must be old and cold. (c) No property of the radio emission will follow the orbit of the M dwarf, if

--- page 2 of 2 ---
C. Kelly, 17 December 2025   ·   2
that star has one.
5. Remarks on the white dwarf proposal
Dr Adams asks a white dwarf to do what no isolated white dwarf has been seen to do. Her orbital period,
9.56 h, has no simple relation to 3.41 h. I do not see how her account can survive that.
```

## XUV\_limits\_2025.txt

[Open the file](inputs/XUV_limits_2025.txt) · text, 1 KB

```
CRT J1647-1912: X-RAY AND ULTRAVIOLET RESULTS
A. Peterson, high-energy group                          2 September 2025
------------------------------------------------------------------------

X-RAY
  Observation          2025-06-11 02:14 to 2025-06-11 09:35 UTC
  Live time            21.4 ks, imaging detector, 0.3-10 keV
  Counts at position   3 in a 15" circle; background expected 2.7
  Limit (3 sigma)      1.1E-14 erg/s/cm2, 0.3-10 keV, unabsorbed
                       (kT = 5 keV thermal plasma, NH = 2E20 cm-2)
  Limit (3 sigma)      0.9E-14 erg/s/cm2 for a 0.2 keV blackbody
  Bursts               none; no 10 s bin with more than 1 count
  Radio                pulses were recorded by CVA the day before
                       and by HPA within the hour after this
                       observation ended; none simultaneous

HARD X-RAY
  All-sky monitors, 2015-2025: no burst catalogued within 1 degree.

ULTRAVIOLET
  Archive NUV image 2012: one source, coincident with the optical
  star within 0.5". AB magnitude in optical report 25-04, Table 1.
  No supernova remnant, nebula or extended emission in any band.

Limits are final. Event files available on request.
```
