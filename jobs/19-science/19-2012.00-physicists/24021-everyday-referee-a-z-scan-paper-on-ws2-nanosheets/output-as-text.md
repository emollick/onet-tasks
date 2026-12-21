# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JAPM-2026-0147\_Reviewer\_Report.docx

[Open the file](output/JAPM-2026-0147_Reviewer_Report.docx) · Word document, 150 KB

#### 1. Manuscript and reviewer

| **Manuscript no.**                                 | JAPM-2026-0147                                                                                           |
|----------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| **Title**                                          | Giant Electronic Kerr Nonlinearity of Few-Layer WS2 Nanosheet Dispersions Measured by Femtosecond Z-Scan |
| **Corresponding author**                           | P. Maldonado, Kestrel Bay University                                                                     |
| **Article type**                                   | Research Article                                                                                         |
| **Review round**                                   | First                                                                                                    |
| **Handling editor**                                | Stephanie Chapman                                                                                        |
| **Report due**                                     | 20 February 2026                                                                                         |
| **Reviewer name and affiliation**                  | Kai Ortega, Wateree Optical Technologies, Columbia, SC                                                   |
| **Date of report**                                 | 13 February 2026                                                                                         |
| **Competing interests (write "None" or describe)** | None                                                                                                     |

*Only Section 4 is sent to the authors. The other sections are seen by the editors only.*

#### 2. Ratings

Mark one box in each row. 1 = poor, 3 = acceptable, 5 = excellent.

| **Criterion**               | **1** | **2** | **3** | **4** | **5** |
|-----------------------------|-------|-------|-------|-------|-------|
| Originality                 | ☐     | ☐     | ☒     | ☐     | ☐     |
| Technical soundness         | ☐     | ☒     | ☐     | ☐     | ☐     |
| Support for the conclusions | ☒     | ☐     | ☐     | ☐     | ☐     |
| Significance to the field   | ☐     | ☒     | ☐     | ☐     | ☐     |
| Clarity and presentation    | ☐     | ☐     | ☐     | ☒     | ☐     |
| Coverage of previous work   | ☐     | ☒     | ☐     | ☐     | ☐     |

#### 3. Recommendation

Mark one. See the Guide for Reviewers for definitions.

☐ Accept

☐ Minor revision

☐ Major revision

☒ Reject, new submission invited

☐ Reject

#### 4. Comments for the authors

##### 4a. Summary and overall assessment

The paper reports closed-aperture (CA) and open-aperture (OA) Z-scans at 800 nm on aqueous dispersions of few-layer WS₂, made with femtosecond pulses at 80 MHz. The authors find a clear self-defocusing signal that grows linearly with power and with concentration. They derive from it a large negative *n*₂, assign this to an electronic Kerr effect enhanced by the A exciton, and propose the dispersions for all-optical switching and optical limiting.

There is much to like here. The question is worthwhile, the text is clear and the two series are systematic. The authors also supply a blank, all their traces and a scan at reduced repetition rate, and that openness made it possible to test the interpretation directly. The saturable absorption looks robust: the OA peak of about 1.5% is the same at 1 MHz and 80 MHz for the same pulse energy, as it should be for a response to the individual pulse.

My main concern is the origin of the CA signal. At 80 MHz, heat builds up from pulse to pulse, and a simple estimate of the resulting thermal lens accounts for the size, sign and shape of the signal (points 1 and 3). The authors’ own 1 MHz scan, in which an electronic signal should have survived and did not, leads to the same conclusion (point 2). The data therefore do not support an electronic *n*₂ of the size reported, or the intrinsic value, mechanism and applications that rest on it. They could still support a useful paper on the saturable absorption, the thermo-optic response and an upper limit on the electronic *n*₂, with a clear lesson for others who use high-repetition-rate sources.

##### 4b. Major points (numbered)

**1.** **Heat accumulates between pulses (lines 105–109 and 115–124).** The text compares the heat-diffusion time with the pulse duration. The comparison that matters is with the time between pulses. For water (*D* ≈ 1.4 × 10⁻⁷ m²/s) and *w*₀ = 20 µm, the diffusion time is *t*_(c) = *w*₀²/4*D* ≈ 0.7 ms. Pulses arrive every 12.5 ns, so the heat of some 56,000 pulses overlaps, and the 1.5 s dwell time (line 70) lets the thermal lens reach its steady state. Its phase is

> *θ* ≈ *P*(1 − *T*_(lin))\|d*n*/d*T*\|/(*κλ*) = (30 mW × 0.060 × 0.9 × 10⁻⁴ K⁻¹)/(0.6 W m⁻¹ K⁻¹ × 800 nm) ≈ 0.34,
>
> taking all the extinction as absorption, so this is an upper estimate. It corresponds to a peak-to-valley change of about 0.35. The measured value is 0.29. The sign is also right, because d*n*/d*T* of water is negative.
>
> The checks in the paper do not separate the two effects. At a fixed repetition rate *I*₀ is proportional to average power, so a thermal phase is also linear in *I*₀ \[Fig. 3(a)\]. Absorbed power is proportional to concentration, so it is also linear in *c* \[Fig. 3(b)\]. The water/SC blank lacks the nanosheets that absorb the light, so it cannot exclude heating of the water by them.
>
> *Essential:* show how the signal depends on repetition rate at constant pulse energy, down to about 1 kHz or below (pulse spacing longer than *t*_(c)), or time-resolve it with a chopper and extrapolate to the moment of opening \[A, B\]. A quick first test is to repeat the 30 mW scan with the laser running continuous-wave. A Kerr signal would vanish and a thermal one would remain.

**2.** **The 1 MHz scan contradicts the Kerr assignment (Section S3, Fig. S3).** The pulse energy and focusing were unchanged, so *I*₀ was unchanged and a Kerr signal should have been just as large, about 0.3 peak to valley. None is seen. Fitting Eq. (1) to the supplied trace (*z*₀ = 1.57 mm, focus at *z* = 0) gives ΔΦ₀ = −0.006 ± 0.006 rad. That puts \|ΔΦ₀\| below about 0.02 rad (95%), some 40 times smaller than at 80 MHz. A thermal lens scales with average power, so it would fall 80-fold to about 0.004 peak to valley, which is below the noise.

> Section S3 attributes the loss to less light on the CA detector. Normalized transmittance does not depend on average power, however, and the scatter of this trace (0.4%) is no worse than that of the 80 MHz blank (0.6%). The OA peak in the same scan also confirms that the peak intensity was delivered.
>
> *Essential:* bring this scan into the main text and account for it. With the corrections in point 4 it already gives a useful limit for the 0.10 mg/mL dispersion, \|*n*₂\| ≲ 1 × 10⁻¹⁴ cm²/W.

**3.** **The trace shape does not match the measured beam (lines 82–84 and 100–101, Table S1).** For *w*₀ = 20 µm the Rayleigh length is π*w*₀²/*λ* = 1.57 mm. The CA/OA fits give 3.9 mm, which would need *w*₀ = 31.5 µm. A non-ideal beam does not explain this, because *M*² \> 1 makes *z*₀ shorter for a given waist. The OA fits give 1.3–2.4 mm, consistent with the knife-edge result. So the beam is as measured, and it is the refraction that extends beyond it, as expected when heat diffuses.

> I refitted the supplied traces with the standard steady-state thermal-lens expression \[C\], *T* = \[1 − (*θ*/2) arctan(2*v*/(3 + *v*²))\]² with *v* = *z*/*z*₀, holding *z*₀ at 1.57 mm. For 0.10 mg/mL at 30 mW this gives *θ* = 0.28 and *R*² = 0.997. Eq. (1) gives 0.987 with *z*₀ free and 0.66 with *z*₀ held at 1.57 mm. The thermal expression fits better than Eq. (1) for all ten traces, with one parameter fewer. It also reproduces the slow tails: the data are still near 1.07 and 0.93 at the ends of the scan, where Eq. (1) with the measured waist predicts 1.006 and 0.994.
>
> *Essential:* fix *z*₀ from an independent beam measurement in all fits, and compare the local (Kerr) and thermal models.

(picture)

Reviewer figure. Supplied CA/OA traces for 0.10 mg/mL. (a) Fits at 80 MHz; a small focus offset is free in each. (b) The 1 MHz scan at the same pulse energy, with the curve expected from the authors’ own 80 MHz fit (*z*₀ = 3.9 mm).

**4.** **Peak intensity, nonlinear index and uncertainty (Eqs. 2–4, lines 79–85).** These corrections apply even to a true Kerr signal. Eq. (3) is not the on-axis peak intensity. For a pulse that is Gaussian in space and time, *I*₀ = 2(4 ln 2/π)^(1/2) *E*_(p)/(π*w*₀²*τ*_(p)) = 1.88 *E*_(p)/(π*w*₀²*τ*_(p)), which is 0.40 rather than 0.213 GW/cm². This lowers \|*n*₂\| and \|*β*\| by a factor of 1.88. In the other direction, slow detectors measure a pulse-averaged phase, so for a fast response Eq. (2) needs a factor √2, which Eq. (4) already includes. Together, −4.8 × 10⁻¹³ would become −3.6 × 10⁻¹³ cm²/W.

> The quoted ±2% is only the fit error. The stated uncertainties in *w*₀ (5%, so 10% in *w*₀²), *τ*_(p) (7%) and power (3%) combine to about 13%. *Essential:* correct the intensities and all derived values, and give a full uncertainty budget.

**5.** **Intrinsic value and mechanism (lines 125–128 and 136–145).** At the stated *I*₀, an intrinsic *n*₂ of −3.6 × 10⁻⁸ cm²/W means an index change of −7.7 inside the nanosheets, larger than the refractive index of WS₂ itself (about 4). This cannot be physical. It suggests that the index change is in the water, so dividing by the WS₂ volume fraction has no meaning.

> The mechanism also does not fit the sample. An apparent thickness of 4.1 nm is six or seven layers at 0.62 nm each, or somewhat fewer after allowing for surfactant, so arguments from the monolayer’s direct gap do not carry over. The laser is 0.42 eV below the A exciton, several times the width of that peak in Fig. 1(a), so strong near-resonant enhancement needs to be calculated and not assumed. The negative sign does not help to decide, since heated water gives it too. *Essential:* withdraw the intrinsic value, the comparison with graphene and the exciton assignment unless an electronic *n*₂ is demonstrated. *Desirable:* if one is, include local-field effects in Eq. (5).

**6.** **Switching and limiting (lines 18–20, 146–153 and 159–161).** *W* is calculated from an index change that takes about a millisecond to build up and decay, so terahertz switching does not follow. With the 1 MHz limit, *W* is below 0.1, against the required \> 1. The *T* criterion concerns two-photon absorption and does not apply when *β* is negative. For limiting, the OA data show transmission *rising* with intensity, which is the opposite of what a limiter needs, and a single wavelength cannot support “broadband”. *Essential:* remove these claims, or support them with a low-repetition-rate *n*₂ and with direct input–output measurements.

##### 4c. Minor points (numbered)

**7.** **Pulse duration.** The abstract gives 120 fs (line 11) and the text 140 ± 10 fs (lines 64, 107 and 150). Please correct this, and state the duration at the sample as well as at the laser output.

**8.** **Linear absorption (lines 58–60 and 91–93, Fig. 1).** Standard transmission geometry measures extinction, so *α*₀ includes scattering. An integrating sphere would give the absorbed part, which sets the heating. Linearity with concentration does not by itself show that the nanosheets are not aggregated.

**9.** **Blank (line 105, Fig. 2).** The blank is not quite flat. Eq. (1) with *z*₀ = 3.9 mm gives −0.026 ± 0.005 rad, the same sign as the samples. Weak absorption by the water itself would give a signal of about this size, and may explain the non-zero intercept in Fig. 3(b), (0.11 ± 0.03) × 10⁻¹³ cm²/W. “No detectable signal” and “proportional” should be qualified.

**10.** **OA fits (Tables 1 and S1).** Table 1 gives *β* at 0.02 and 0.04 mg/mL, where Table S1 lists the OA *z*₀ as not determined. Please say how *β* was obtained. Fixing *z*₀ at the measured value would help. Please also plot the 1 MHz OA trace, which is among the strongest results.

**11.** **Scan range.** The traces have not returned to 1 at ±12 mm, yet the outermost points set the normalization. A longer scan is needed.

**12.** **Repeatability (line 74).** Each trace is three passes on one filling. Please add repeats on fresh fillings, and say whether the power series was taken with rising or falling power.

**13.** **Earlier work (lines 9, 37–41 and 137–138).** The scattered values for nonlinear refraction are mentioned but not cited. Please discuss and cite earlier measurements on TMDs, for example \[D, E\], and the literature on thermal effects in high-repetition-rate Z-scans, for example \[A, B\].

**14.** **Table 2.** Please add wavelength, pulse duration and repetition rate, since *n*₂ of CS₂ depends on pulse duration. A reference material measured on the same set-up is desirable, but would need more pulse energy: 1 mm of CS₂ gives only about 0.01 rad here.

**Sources**

\[A\] M. Falconieri, J. Opt. A: Pure Appl. Opt. 1, 662–667 (1999).

\[B\] A. Gnoli, L. Razzari, M. Righini, Opt. Express 13, 7976–7981 (2005).

\[C\] S. J. Sheldon, L. V. Knight, J. M. Thorne, Appl. Opt. 21, 1663–1669 (1982).

\[D\] K. Wang et al., Nanoscale 6, 10530–10535 (2014), Mo dichalcogenide dispersions.

\[E\] X. Zheng et al., Opt. Express 23, 15616–15623 (2015), monolayer WS₂.

#### 5. Confidential comments to the editor

I recommend rejection with a new submission invited. The central claim, a giant electronic Kerr effect, is not supported. The signal is almost certainly a thermal lens built up by the 80 MHz pulse train. What weighs most with me is the authors’ own 1 MHz scan in the Supplement: at the same pulse energy the refractive signal disappears while the saturable absorption remains. The size of the expected thermal lens and the shape of the traces point the same way independently. The intensity error (point 4) matters, but could be corrected in revision and did not decide my recommendation.

I considered major revision. Your guide reserves that for papers whose main conclusions are probably sound, and here the title, abstract, mechanism and applications would all have to change, with new low-repetition-rate measurements. I would not reject outright, because the topic suits the journal, the saturable absorption data look good and the faults can be remedied. This is a well-known trap with oscillator sources. The authors disclosed the 1 MHz scan and supplied their traces, so I read it as an honest misinterpretation and have no concern about integrity. I hope the decision letter can encourage them to come back.

Limits of this review: my thermal estimate uses textbook values for water and treats extinction as absorption, so it is good to some tens of percent. The 1 MHz argument does not depend on it. I have not assessed the exfoliation, the concentration measurement or the AFM. The other reviewer’s view of the layer number bears on point 5. I rated originality and coverage of earlier work from general knowledge of the field, not from a systematic literature search.

Willing to review a revised or new version? ☒ Yes ☐ No
