# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JSS-26-0388\_adjudicator\_report\_to\_authors.docx

[Open the file](output/JSS-26-0388_adjudicator_report_to_authors.docx) · Word document, 42 KB

**JSS-26-0388.R1**, Perez et al., “Lynx I: A Dark-Matter-Dominated Ultra-Faint Dwarf Galaxy in the Process of Tidal Disruption”. September 2026. Line numbers refer to R1.

#### Summary

This is a good data set, and the authors’ complete tables made it possible to check every step. The metallicity result holds. The main kinematic results do not. Mask L3 has the wrong heliocentric correction, the systematic floor was never applied, one member is a foreground dwarf, and the wrong star was removed as a binary. Once these are put right, the velocity dispersion is unresolved (*σ*_(v) \< 2.0 km s⁻¹ at 95%) and the gradient disappears. The claims of dark matter dominance, tidal disruption and a high J-factor must therefore be withdrawn. Items 1–9 are required; S1–S3 are suggestions.

#### Required changes

**1. Correct the velocities of mask L3 (Table 1; lines 53–55, 89–96).** For the date, time and position in Table 1, I calculate a heliocentric correction of +7.23 km s⁻¹. Table 1 lists +2.86. The same calculation reproduces your values for L1, L2 and L4 to 0.02 km s⁻¹. All L3 velocities are therefore too low by 4.4 km s⁻¹. A date of 21 January instead of 12 January would give +2.9, so transposed digits are a likely cause. Please check the observing log.

> The repeat stars show the same error independently. Thirty stars have L3 and other-mask velocities, giving 32 pairs, and L3 is the lower in 27. The weighted mean offset is 4.3 ± 0.4 km s⁻¹ (random errors; variables LynI-091 and LynI-094 excluded). By mask, L3 minus L1 is −3.6 ± 0.9, L3 minus L2 is −5.8 ± 0.8, and L3 minus L4 is −4.0 ± 0.5. LynI-131, for example, has 34.1 on L3 and 42.3 on L4. Pairs without L3 agree to −0.5 ± 0.4 km s⁻¹ (LynI-018 and LynI-059 excluded).
>
> Neither argument in Section 4.2 could reveal this. The A-band fixes the wavelength scale at the telescope, but the heliocentric correction is applied afterwards. In the “later minus earlier” mean of 52 consecutive pairs, L3 is the later mask in 16 and the earlier in 15, so its offset cancels. Please correct Tables 1–3 and replace Section 4.2 with the offset for each pair of masks.

**2. Apply the systematic floor (lines 59–64).** The text says 1.5 km s⁻¹ was added to every measurement. It was not: the uncertainties in Table 3 are the combined *random* errors of Table 2, unchanged from the original version. LynI-060, observed once, has 0.53 km s⁻¹ in both tables. Add the floor to each measurement before combining masks, and use it in the variability test. After item 1, your repeats imply a floor of 1.4^(+0.4)_(−0.3) km s⁻¹, so 1.5 is reasonable. Please show this, because the result depends on it (item 5).

**3. Remove LynI-077 (lines 74–77).** Its parallax is 0.58 ± 0.11 mas, 5σ from the 0.026 mas expected, which puts it near 1.7 kpc. Parallax cannot measure the distance of a member, but it can expose a foreground star. The Mg I λ8807 equivalent width agrees: 0.74 Å, against at most 0.20 Å in any other member, and above the dwarf–giant boundary of Battaglia & Starkenburg (2012, A&A, 539, A123), about 0.6 Å at its Ca II strength. Its \[Fe/H\] of −1.14 assumed the distance of Lynx I and has no meaning. Add parallax and Mg I criteria to Section 3 and apply them to all candidates. No other member with these data fails.

**4. Repeat the binary test (lines 97–104).** The 6.2 km s⁻¹ change in LynI-114 is mostly the L3 error. With items 1 and 2 it is constant (*p* = 0.49) and should be restored. LynI-091 becomes variable: 115.9 on L1 and 123.1 on corrected L3 (*p* = 0.005), so your own criterion (*p* \< 0.01) removes it. The statement that binaries do not matter (lines 103–104) must go. This one star decides whether the dispersion is resolved, so please give the result both ways.

**5. Recompute Section 4 and everything that depends on it.** Table A shows my results from your Tables 2 and 3, using Equation (1) and your priors. The first row reproduces your values.

**Table A.** Cumulative effect of the corrections. Values are posterior medians with 68% intervals, except where marked. Mass-to-light ratios use Equation (2) with *R*_(h) = 36.5 pc (item 6).

| **Step**                     | ***N*** | ***v*₀ (km s⁻¹)** | ***σ*_(v) (km s⁻¹)**  | **Gradient (km s⁻¹ arcmin⁻¹)** | ***M*_(1/2)/*L*_(1/2) (M_(⊙)/L_(⊙))** |
|------------------------------|---------|-------------------|-----------------------|--------------------------------|---------------------------------------|
| As submitted                 | 25      | 107.4 ± 0.9       | 4.15 ^(+0.78)_(−0.62) | −0.92 ± 0.43                   | 340                                   |
| 1.5 km s⁻¹ floor applied     | 25      | 107.4 ± 0.9       | 3.96 ^(+0.81)_(−0.65) | −0.91 ± 0.44                   | 310                                   |
| L3 corrected by +4.37        | 25      | 109.1 ± 0.9       | 3.67 ^(+0.75)_(−0.60) | −0.15 ± 0.45                   | 270                                   |
| LynI-077 removed             | 24      | 109.6 ± 0.8       | 2.95 ^(+0.70)_(−0.56) | −0.18 ± 0.38                   | 170                                   |
| LynI-114 restored            | 25      | 109.7 ± 0.7       | 2.84 ^(+0.67)_(−0.54) | −0.17 ± 0.37                   | 160                                   |
| **LynI-091 removed (final)** | **24**  | **109.2 ± 0.5**   | **\< 2.0 (95%)**      | **−0.19 ± 0.23**               | **\< 80 (95%)**                       |

> The final posterior peaks at zero. The 95% limit is 2.0 km s⁻¹ if the measured L3 offset of 4.0 km s⁻¹ (with the floor) is used, 2.2 if every L3 measurement is discarded, and 2.3 for a 1.0 km s⁻¹ floor. With no floor at all the result is 1.6^(+0.5)_(−0.4) km s⁻¹; if LynI-091 is kept it is 2.8. None of these supports 4.15.

**6. Return Equation (2) to its original form (lines 126–132, Figure 6).** The coefficient 930 already includes the deprojection: 3*σ*_(v)²*r*_(1/2)/*G* = 4*σ*_(v)²*R*_(h)/*G*, with *r*_(1/2) = (4/3)*R*_(h). Using 48.6 pc applies the factor of 4/3 twice. Your first version was right. The corrected dispersion gives *M*_(1/2) \< 1.3 × 10⁵ M_(⊙) and a mass-to-light ratio below about 80, both at 95%. Stars alone (about 0.3 km s⁻¹) satisfy this, and so does a substantial dark halo.

**7. Withdraw the gradient and tidal disruption (title; lines 7–8, 105–111, 139–144, 158–159; Figure 4).** L3 lies to the east, so its low velocities imitate a gradient along the major axis. Correcting L3 alone reduces it to −0.15 ± 0.45. The ellipticity by itself does not show disruption.

**8. Withdraw the J-factor (lines 10–12, 145–152, 160).** It scales as *σ*_(v)⁴. Your relation with *σ*_(v) \< 2.0 km s⁻¹ gives log₁₀ *J*(0.5°) \< 17.5, at least 20 times below the 18.8 in the paper. Delete the ranking and the call for gamma-ray observations. Please do not rely on 18.8 elsewhere, including in the proposal mentioned in your response.

**9. Recompute the metallicities and rest the classification on them (lines 8–10, 112–123, 133–138; Figures 5 and 6).** Without LynI-077, and with LynI-114 restored, 15 stars give a mean \[Fe/H\] of −2.39 ± 0.12 and a spread of 0.41^(+0.11)_(−0.08) dex, from −3.10 to −1.47. The spread stays resolved (0.34 dex) if the next most metal-rich star, LynI-092, and LynI-114 are also left out. This meets the Willman & Strader (2012) chemical test. The dynamical test is not met.

#### What the paper can say once this is done

- Lynx I has 25 red giant and subgiant members and three horizontal branch members.

- Its systemic velocity is 109.2 ± 0.5 km s⁻¹.

- Its velocity dispersion is unresolved: *σ*_(v) \< 2.0 km s⁻¹ at 95%, with LynI-091 excluded as a binary.

- Its mass-to-light ratio is below about 80. The velocities neither require nor exclude dark matter.

- It shows no significant velocity gradient.

- Its mean metallicity lies on the luminosity–metallicity relation, and its iron spread supports calling it a galaxy.

It cannot say that Lynx I is dark-matter-dominated, is being disrupted, or is a priority gamma-ray target. The title, abstract and conclusions must match. “Keck/DEIMOS Spectroscopy of the Ultra-Faint Dwarf Galaxy Lynx I” would be accurate.

#### The referees’ points

**A1 Systematic floor: still to be dealt with.** Described but not applied (item 2).

**A2 Three-dimensional radius: reverse the change.** The sphere is three-dimensional, as the referee says, but the coefficient already allows for that (item 6).

**A3 Binaries: still to be dealt with.** The right request, but the test must be repeated on corrected velocities (item 4).

**A4 J-factor and gradient: still to be dealt with, by withdrawal.** Neither survives (items 7 and 8).

**A5 Gradient in the title; orbit comparison: let go.** There is no gradient to compare, and the title must change (item 7).

**B1 Mask zero points: still to be dealt with.** The referee was right, and this is the most important point in either report. The overall average did not answer it (item 1).

**B2 Jeans or orbit-based models: let go.** Wolf et al. (2010) is designed to be insensitive to anisotropy at this radius, and 24 velocities with no resolved dispersion cannot constrain a fuller model.

**B3 Perspective rotation: let go.** From your proper motion and distance I find 0.03 km s⁻¹ arcmin⁻¹ along the major axis and at most 0.06 in any direction, or 0.6 km s⁻¹ across 10 arcmin. Please state this in one sentence.

**B4 At least 100 members: let go.** Samples of this size are normal for such faint systems. The likelihood carries the small number into the uncertainty.

**B5 High-resolution abundances: let go.** They would be welcome, but medium-resolution \[Fe/H\] can establish a spread, and here it does (item 9).

**B6 Kestrel Survey citations: let go.** Nothing in the analysis depends on these papers. No citation is required.

**B7 Equilibrium against disruption: let go once item 7 is done.** The logic is correct: the paper could not claim both. Without the gradient the conflict disappears.

#### Suggestions

**S1** A third epoch of LynI-091 would settle its status. LynI-147 (S/N 5.5, one epoch, 3σ low after correction) also deserves a repeat.

**S2** State whether *R*_(h) is the major-axis or the circularized radius. With ellipticity 0.3 the latter is 30.5 pc, which lowers the mass limit by 16%.

**S3** Check the \[Fe/H\] spread against a Ca II triplet calibration, using the equivalent widths you already have.

## JSS-26-0388\_confidential\_letter\_to\_editor.docx

[Open the file](output/JSS-26-0388_confidential_letter_to_editor.docx) · Word document, 38 KB

**CONFIDENTIAL: for the editor only**

To: Scott Le, Scientific Editor  
Re: JSS-26-0388.R1, Perez et al., Lynx I  
September 2026

Dear Scott,

**I recommend: Decline, resubmission invited.** Neither referee has it right. The paper cannot be accepted, but the data and the metallicity result deserve publication.

**Why.** One of the four masks (L3) was given the wrong heliocentric correction, probably because 12 January was entered as 21 January. Its velocities are 4.4 km s⁻¹ too low, and the authors’ own repeat stars confirm it. The error floor they say they added was not applied, one “member” is a foreground star, and the wrong star was removed as a binary. With these corrected, the dispersion falls from 4.15 km s⁻¹ to an upper limit of 2.0. The evidence for dark matter, the tidal disruption and the J-factor all go. The evidence that Lynx I is a galaxy survives, on its iron spread. “Accept with specified changes” is not open to us, because principal conclusions change and the new analysis must be judged. An outright decline would be wrong, because the faults can be repaired from data in hand. The least certain step is the removal of one star, LynI-091; keeping it gives 2.8 km s⁻¹, still well below the 4.15 claimed.

**Referee B has a competing interest that needs your decision.** In confidence, B told you that B’s group has its own unpublished velocities for this object, plans to submit in November, and would prefer that this paper not appear first. B is also on the Kestrel team and asked for five Kestrel citations. None of this was declared in round 1. I have not used B’s result: my findings come only from the authors’ tables, and the report does not hint at any of it. On the science, B was right about the mask zero points (B1) and equilibrium (B7). I suggest that you:

- ask B for a full declaration, and do not use B on the resubmission;

- decide, before the report goes out, whether B should receive it as usual. It would give a competitor our corrected analysis before November;

- weigh the effect on priority. A resubmission takes a new date, so the authors could lose precedence to a referee. I would keep the original receipt date (16 March) on record and promise a quick turnaround, without telling the authors why.

**Referee A was too quick.** A’s request for a 3D radius (A2) introduced an error into a formula that had been correct, inflating the mass by a third. In round 2 A confirmed that the floor had been included, which Table 3 contradicts, and welcomed a gradient that comes from the mask error. I see no bad faith, but I would choose a new referee, with experience in stellar velocities, for the resubmission.

**Timing.** The authors have a gamma-ray proposal due at the end of October that relies on the J-factor. Please send them the report soon. I have asked them not to use that number.

**For Pam** (you can paste this; please make sure the authors have your decision before it reaches Halvorsen State):

> “Please don’t hold 6 October: we can’t schedule publicity before a final decision, and there is no date to offer yet. The top of the release isn’t right, because ‘dying’, ‘99.8 percent dark matter’, ‘one of the darkest objects’ and ‘ten best places’ are not established. They could safely say: ‘Lynx I is a very faint, compact group of old, metal-poor stars about 124,000 light-years away, shining with the light of about 3,400 Suns. Astronomers are studying whether it is one of the faintest galaxies known.’”

With best wishes,  
The adjudicator, JSS-26-0388
