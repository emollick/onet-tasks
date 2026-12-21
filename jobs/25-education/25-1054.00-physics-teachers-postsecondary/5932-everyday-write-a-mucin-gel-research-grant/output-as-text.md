# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Whitcomb\_URAPS\_2027\_Application.docx

[Open the file](output/Whitcomb_URAPS_2027_Application.docx) · Word document, 269 KB

#### Part A. Cover page

Application to the Ellery Whitcomb Foundation, Undergraduate Research Awards in the Physical Sciences, 2027 competition

How Gastric Mucin Becomes a Gel: Passive Microrheology of an Acid-Driven Sol-Gel Transition

[TABLE]

#### Part B. Abstract

The stomach makes acid strong enough to digest meat, yet does not digest itself. Part of its protection is mucus, built from a large protein called mucin. In neutral water purified mucin pours like thin syrup. Add acid, and it sets into a soft gel. We want to know how. Does the liquid become a solid at one sharply defined point, as setting rubber does? And does the gel look the same to a very small object as to one ten times larger?

We will find out by watching plastic beads smaller than a red blood cell. Molecules jostle the beads constantly. The stiffer the gel, the less they move. A microscope and a sensitive camera can follow movements of a few billionths of a meter. Two undergraduates tested the method last summer, and their results agreed with a conventional instrument.

The answers will help explain how mucus protects us. Just over 60 percent of Riverway’s students receive Pell Grants or are the first in their families to attend college. Two undergraduates at a time will be paid to do this work, present it and publish it.

#### Part C. Response to prior review

We thank the panel. Its six concerns, in its order, shaped this application. Sections, tables and figures cited are in Part D.

| **Concern**         | **What has changed**                                                                                                                                                                                                                                                                                                                                       | **Where**                                      |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| **1. Resolution**   | We measured the localization error with immobilized beads: 19.2 nm per axis with our present camera, 6.4 nm with the camera requested. For 1 µm beads these set modulus ceilings of 1.2 Pa and 10.5 Pa. The pH 2 gel is 5.6 Pa. The panel was right to doubt last year’s setup: our present camera cannot measure such gels reliably, and the new one can. | Section 2, Table 1, Fig. 1a                    |
| **2. Validation**   | Tracking returned the viscosities of water and of 50 percent glycerol to within 1 percent. Microrheology and bulk rheology on the same mucin batch agree within 10 percent at pH 7, 4 and 2. Bulk tests now cover every condition of Aim 1.                                                                                                                | Section 2, Table 2, Fig. 1b; Sections 3.1, 3.2 |
| **3. Material**     | Commercial mucin is gone. We use native mucin purified by size-exclusion chromatography in the laboratory of our collaborator, Dr. Sanjay Cunningham. It gels at low pH, as the pilot runs show.                                                                                                                                                           | Sections 2 and 3.1                             |
| **4. Scope**        | The former Aim 3, on clinical samples, is removed as the panel advised. Two aims remain, one for each year, on one purified material.                                                                                                                                                                                                                      | Sections 1, 3.2, 3.3 and 5                     |
| **5. Student role** | Each student now has named responsibilities, which the two exchange halfway through each summer. Selection, training, supervision and academic-year work are described. Students took all the pilot microrheology data.                                                                                                                                    | Section 4                                      |
| **6. Equipment**    | The motorized frame is removed. The pilot data show that the camera, not the stage, limits the measurement. We request only the camera and its coupler, at \$15,402 delivered, 17 percent of the request. Last year’s frame was \$31,500.                                                                                                                  | Section 2, Table 1; Part F, line 5             |

#### Part D. Project narrative

##### 1. Significance and objectives

Mucins are the large, heavily glycosylated proteins that give mucus its body. A solution of native gastric mucin flows at neutral pH and becomes a soft solid in acid \[1, 2, 3\], a change thought to help the stomach lining resist its own secretions. The same family of proteins controls the passage of particles and drugs through the airways \[4, 5\]. Beneath the biology is a question in physics: how does a solution of flexible, associating chains become a solid?

For one class of material the answer is known. Winter and Chambon showed that when a polymer is chemically crosslinked, the elastic modulus *G′* and the viscous modulus *G″* follow the same power law in frequency at the gel point, *G′* \~ *G″* \~ *ω^(n)* \[6\]. Their ratio, tan *δ* = *G″*/*G′* = tan(*n*π/2), is then the same at every frequency. This is a sharp test. It picks out the one composition at which a connected network first spans the sample. Mucin is different: acid switches on many weak, reversible bonds, and nothing guarantees a critical point. Bead tracking has located gel points in synthetic gels \[7\] and has been applied to purified mucins \[8\]. To our knowledge, no one has put native mucin to the Winter-Chambon test with beads and a bulk rheometer on the same samples, or asked whether the answer depends on the size of the probe.

**Aim 1 (year 1). Locate and characterize the gel point.** Is the change from liquid to solid, at fixed mucin concentration, a true critical gel point? If so, at what pH does it fall, with what exponent *n*, and does added salt move the pH, the exponent or both?

**Aim 2 (year 2). Measure the dependence on probe size.** Does the gel look the same to a 0.2 µm bead as to a 2 µm bead? If not, at what length does it stop behaving as a continuum?

Either answer to Aim 1 is useful. A critical point would let a biological gel be described by two numbers, a pH and an exponent, and compared directly with synthetic ones. Its absence would show that a reversible network can solidify by another route. Aim 2 matters to anyone who uses bulk stiffness to predict how drug particles or bacteria move through mucus.

##### 2. Preliminary results

In July and August 2026 two undergraduates, Ingrid Fernandez and Tunde Zhou, recorded eleven tracking runs of 138 to 212 beads each. They used our present 8-bit camera and, for two weeks, a loaned scientific CMOS (sCMOS) camera of the model requested here. All beads were 1.00 µm in diameter, at 23 °C. Dr. Sanjay Cunningham of Merrimack Polytechnic University ran bulk rheology on the mucin batch used in the sCMOS series.

**Known liquids.** Three runs in water, by both students and on both cameras, gave viscosities of 0.930 to 0.940 mPa·s; the accepted value is 0.935. A 50 percent glycerol solution gave 5.36 mPa·s against 5.37 expected \[9\].

**Resolution.** A bead fixed to the glass appears to move because its position is never found exactly. An error *σ* on each axis adds 4*σ*² to the two-dimensional mean-squared displacement (MSD). This noise floor sets a ceiling on the stiffness we can measure. We define the ceiling as the modulus at which true motion just equals the floor: *G*_(max) = *k*_(B)*T*/(6π*aσ*²) for beads of radius *a*. Ten fixed beads on each camera gave Table 1.

**Table 1.** Localization error and modulus ceiling, 1.00 µm beads (± standard error over ten beads).

| **Camera**        | **Error *σ*, per axis** | **Noise floor 4*σ*²** | **Modulus ceiling** | **Noise in pH 2 MSD, 1 s** | **Frame rate** |
|-------------------|-------------------------|-----------------------|---------------------|----------------------------|----------------|
| Present (CMOS)    | 19.2 ± 0.3 nm           | 1.47 × 10⁻³ µm²       | **1.2 Pa**          | 81%                        | 30 per s       |
| Requested (sCMOS) | 6.4 ± 0.1 nm            | 1.66 × 10⁻⁴ µm²       | **10.5 Pa**         | 34%                        | 100 per s      |

The pH 2 gel lies between the two ceilings. On the present camera its MSD is nearly flat and sits just above the floor (Fig. 1a, open circles). A 10 percent mistake in the floor would change the modulus by about 40 percent; on the sCMOS camera the change is 5 percent. Below the ceiling the two cameras agree: at pH 4 they give 0.44 Pa each, on different mucin batches.

(picture: Two log-log plots. Left: measured mean-squared displacement against lag time at pH 7, 4 and 2, with the noise floors of both cameras. Right: elastic and viscous moduli against frequency from beads and bulk rheometer, which agree at all three pH values.)

**Figure 1.** Native mucin, 15 mg/mL, no added salt. (a) MSD before noise is subtracted. Filled symbols: sCMOS camera; open circles: present camera. Lines are fits. (b) Moduli from the sCMOS runs after subtraction (lines) and from bulk shear on the same batch (symbols). At pH 4 *G′* and *G″* coincide. At pH 7 *G′* is too small for the rheometer.

**Beads against bulk.** After subtracting the floor we convert MSD to modulus by the method in Section 3.1. The bead values lie 5 to 9 percent below bulk (Table 2). The offset is small but has the same sign each time, and Aim 1 will show whether it persists. A second, independent pH 2 preparation gave 5.8 Pa.

**Table 2.** Moduli in Pa at 1 rad/s, sCMOS runs and bulk shear on mucin batch NM-0801. \|*G*\*\| is the magnitude of the complex modulus. At pH 7 the offset is in *G″*.

[TABLE]

**Signs of a gel point near pH 4.** At pH 4 the MSD grows as the square root of time. In bulk, *G′* and *G″* both rise as *ω*^(0.50) and tan *δ* stays between 0.90 and 1.04 over two decades of frequency. A critical gel with *n* = 0.5 should have tan *δ* = 1. The tracks are also more varied: in the sCMOS runs the non-Gaussian parameter is 0.23 to 0.37, against 0.07 or less at pH 2 and 7. Three pH values and one preparation in bulk do not prove a critical point. They show that one can be looked for, and roughly where.

##### 3. Research plan

###### 3.1 Methods and analysis common to both aims

**Samples.** Dr. Cunningham’s laboratory will supply native porcine gastric mucin for both years. Commercial mucin is degraded in processing and generally does not gel in acid \[10\]. Samples contain 15 mg/mL mucin in 10 mM phosphate/succinate buffer. Each stands for 2 h before imaging, and its pH is read again afterwards. Beads are fluorescent polystyrene with a polyethylene glycol (PEG) coating, because surface chemistry decides whether beads report the gel or stick to it \[11\].

**Imaging.** We record three fields per sample at 100 frames per second and track at least 150 beads by established methods \[12\]. Lag times of 0.01 to 3 s correspond to about 0.3 to 100 rad/s.

**Analysis.** We remove stage drift, subtract the floor measured with fixed beads, and take the local slope *α* of log MSD against log time. The generalized Stokes-Einstein relation \[13, 14, 15\], in Mason’s local form \[16\] for two-dimensional tracks, then gives

\|*G*\*(*ω*)\| = 2*k*_(B)*T* / \[3π*a* ⟨Δ*r*²(1/*ω*)⟩ Γ(1 + *α*)\], *G′* = \|*G*\*\| cos(π*α*/2), *G″* = \|*G*\*\| sin(π*α*/2).

Here *T* is temperature, *a* the bead radius, ⟨Δ*r*²⟩ the corrected MSD and Γ the gamma function.

Motion during the exposure also biases the shortest lags \[17\]. We see the expected shift in water, and will check gels by halving the exposure on the pH 2 reference sample. The fixed-bead test is repeated for every bead size. Uncertainties come from resampling tracks and, more importantly, from the spread among three independent preparations.

**Bulk rheology.** Small-amplitude oscillatory shear is run at the Soft Materials Facility in Lowell with the geometry used in the pilot: a 60 mm, 1° cone, 0.1 to 10 rad/s, 1 percent strain. The two methods overlap over more than a decade of frequency.

**Facilities.** The investigator’s 320-square-foot laboratory has a Nikon inverted fluorescence microscope with a 60×/1.20 water-immersion objective, a vibration-isolated table and two analysis workstations. A pH meter, refrigerated centrifuge and −80 °C freezer are in the adjoining preparation room. The existing stage is adequate. Only the camera must change.

###### 3.2 Aim 1: locate and characterize the gel point (year 1)

**Design.** Eight pH values (7.0, 6.0, 5.0, 4.5, 4.0, 3.5, 3.0, 2.0), three levels of added NaCl (0, 50, 150 mM) and three independent preparations make 72 samples, all with 1.00 µm beads. At about four samples a day this is 18 days of imaging. One preparation of each of the 24 conditions also goes to the bulk rheometer. Steps of half a pH unit are fine enough: in the pilot, tan *δ* at 1 rad/s fell from about 9 at pH 7 to 1 at pH 4 and 0.2 at pH 2, so a crossing can be found by interpolation.

**Test.** At each salt level we plot tan *δ* against pH at several frequencies. A critical gel requires three things: the curves cross at a single pH; there, *G′* and *G″* have the same exponent *n*; and tan *δ* equals tan(*n*π/2). Beads and bulk must agree on all three.

**Expected outcomes and alternatives.** We expect a crossing near pH 4 without salt. Salt screens charge, so we expect it to move the gel-point pH. If *n* stays the same while the pH moves, the transition is of one kind; if *n* changes, the structure at the gel point does too. If the curves do not meet, or the exponents differ by more than their uncertainty, the critical-gel picture fails for mucin. We would then report the moduli as a gradual solidification, which is also publishable.

###### 3.3 Aim 2: dependence on probe size (year 2)

**Design.** Beads of 0.20, 0.50, 1.00 and 2.00 µm diameter are tracked at pH 7.0, 4.0 and 2.0 without added salt. Three preparations at each pH give 36 samples. If Aim 1 places the gel point away from 4.0, the measured value replaces it. Bulk runs cover all nine preparations and repeats near the gel point.

**Test.** In a continuum, MSD multiplied by bead radius is the same for every size. Where the data leave that single curve, small beads are moving through spaces that large ones cannot, and the bead size at which this begins estimates the length scale of the structure. The non-Gaussian parameter, corrected for noise, shows whether beads sit in different surroundings. In the pilot, each sample gave the MSD at 1 s to 3 to 5 percent, and two independent pH 2 preparations differed by 4 percent in modulus. With three preparations we therefore expect to detect a departure of about 15 percent between two bead sizes.

**Expected outcomes and alternatives.** We expect collapse at pH 7, and the clearest departure at the gel point, where a critical network should have structure on all scales. The varied tracks at pH 4 may instead mean that samples are patchy on a larger scale; differences among the three fields would show that. If all sizes collapse at every pH, the gel is uniform down to 0.2 µm, and bulk stiffness can be used safely at that scale.

###### 3.4 What could go wrong

| **Risk**                                                                                               | **Response**                                                                                                                                                                        |
|--------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Beads stick to mucin, as uncoated beads did in one pilot run at pH 2.                                  | PEG-coated beads solved this in every later run. Each new lot is checked in pH 7 mucin before use.                                                                                  |
| A gel is stiffer than the ceiling at some pH and salt.                                                 | Smaller beads move more in the same gel, so we change to them. Bulk rheology covers the rest.                                                                                       |
| The ceiling falls as beads grow. At equal *σ* it is 5.2 Pa for 2.00 µm beads, just below the pH 2 gel. | Larger beads are brighter, so *σ* should be smaller; we measure it first. If it is not, we report the 2.00 µm result at pH 2 as a limit and rest the test on the other three sizes. |
| Mucin varies from batch to batch.                                                                      | Every preparation is logged by batch, and a pH 2 reference sample is run from each new batch.                                                                                       |
| Gels set slowly, or the pH drifts.                                                                     | The 2 h wait is fixed, and samples whose pH has moved are repeated.                                                                                                                 |

##### 4. Undergraduate participation

Riverway has about 1,450 students. Some 1,100 are undergraduates in nursing, pharmacy, radiologic science, medical laboratory science and pre-medical programs, and just over 60 percent receive Pell Grants or are the first in their families to attend college. There is no graduate program in physics, so undergraduates do the research.

**What they will do.** Two students work 40 h a week for 10 weeks each summer and 6 h a week for 26 weeks in the academic year, 1,112 paid hours a year in all. *Student A* owns the samples: preparation, pH and rheometer runs. *Student B* owns the images: microscopy, tracking and analysis code. They exchange roles halfway through each summer, so that both can do the whole experiment. In term, the same division holds: Student A prepares the remaining samples and repeats, Student B images and analyzes them, and both help draft the papers. A 6 h week allows one session at the bench and one of analysis.

**How they are chosen.** Places are advertised each February by open application to students in Physics 201/202 and in the medical physics concentration. Interest and reliability count; prior research does not. The work is paid at the College rate, so that students who need to earn can take part. For 2027, offers will be conditional on the award. Ms. Fernandez (medical laboratory science, class of 2028) wishes to continue and will train the new student. She and Tunde Zhou, who graduates before the award begins, have shown that students at this level can do the work. The student who joins in 2027 may apply to stay for year 2 and train a successor in turn. Written protocols and shared code carry the methods from one pair to the next.

**How they are supervised.** In week 1 each student learns optics safety, tracks beads in water and must recover the known viscosity before touching mucin. The investigator works with the students daily in summer and leads a weekly group meeting all year. Dr. Cunningham’s laboratory trains them on the rheometer. Each writes a two-page report in August.

**What they gain.** They learn to measure, to state an uncertainty and to defend a result in public. Both attend the American Physical Society (APS) New England Section meeting in fall 2027, and both year 2 students present at the APS Global Physics Summit in March 2029. Students who contribute to a paper are co-authors. Ms. Fernandez has already presented the pilot work at the College research day, on October 9, 2026.

##### 5. Timeline

| **Period**        | **Work**                                                                                                                                        | **Milestone**                                          |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|
| Jun–Aug 2027      | Install and calibrate camera (first 3 weeks) while students practice samples on the present camera. Aim 1 at 0 and 50 mM NaCl. First bulk runs. | Camera ceiling confirmed in June; 48 samples by August |
| Sep 2027–May 2028 | Aim 1 at 150 mM NaCl, repeats, remaining bulk runs. APS New England Section meeting.                                                            | 72 samples done; paper 1 drafted by May                |
| Jun–Aug 2028      | Aim 2 with all four bead sizes. Bulk runs.                                                                                                      | 36 samples done; paper 1 submitted                     |
| Sep 2028–May 2029 | Aim 2 analysis and repeats near the gel point. APS Global Physics Summit, March.                                                                | Paper 2 submitted; data and code public                |

##### 6. Dissemination and data sharing

We plan two papers in peer-reviewed journals: the gel point and its dependence on salt, and the dependence on probe size. Bead tracks, MSDs, fixed-bead tests, rheology tables and analysis code will be deposited in the public repository Zenodo by the end of the award. Raw video, too large to post, will be kept in duplicate and shared on request.

#### Part E. References

\[1\] R. Bansil and B. S. Turner, “Mucin structure, aggregation, physiological functions and biomedical applications,” *Curr. Opin. Colloid Interface Sci.* **11**, 164–170 (2006).

\[2\] J. Celli, B. Gregor, B. Turner, N. H. Afdhal, R. Bansil and S. Erramilli, “Viscoelastic properties and dynamics of porcine gastric mucin,” *Biomacromolecules* **6**, 1329–1333 (2005).

\[3\] J. P. Celli, B. S. Turner, N. H. Afdhal, R. H. Ewoldt, G. H. McKinley, R. Bansil and S. Erramilli, “Rheology of gastric mucin exhibits a pH-dependent sol-gel transition,” *Biomacromolecules* **8**, 1580–1586 (2007).

\[4\] S. K. Lai, D. E. O’Hanlon, S. Harrold, S. T. Man, Y.-Y. Wang, R. Cone and J. Hanes, “Rapid transport of large polymeric nanoparticles in fresh undiluted human mucus,” *Proc. Natl. Acad. Sci. USA* **104**, 1482–1487 (2007).

\[5\] R. A. Cone, “Barrier properties of mucus,” *Adv. Drug Deliv. Rev.* **61**, 75–85 (2009).

\[6\] H. H. Winter and F. Chambon, “Analysis of linear viscoelasticity of a crosslinking polymer at the gel point,” *J. Rheol.* **30**, 367–382 (1986).

\[7\] T. H. Larsen and E. M. Furst, “Microrheology of the liquid-solid transition during gelation,” *Phys. Rev. Lett.* **100**, 146001 (2008).

\[8\] P. Georgiades, P. D. A. Pudney, D. J. Thornton and T. A. Waigh, “Particle tracking microrheology of purified gastrointestinal mucins,” *Biopolymers* **101**, 366–377 (2014).

\[9\] N.-S. Cheng, “Formula for the viscosity of a glycerol-water mixture,” *Ind. Eng. Chem. Res.* **47**, 3285–3288 (2008).

\[10\] J. Kocevar-Nared, J. Kristl and J. Smid-Korbar, “Comparative rheological investigation of crude gastric mucin and natural gastric mucus,” *Biomaterials* **18**, 677–681 (1997).

\[11\] M. T. Valentine, Z. E. Perlman, M. L. Gardel, J. H. Shin, P. Matsudaira, T. J. Mitchison and D. A. Weitz, “Colloid surface chemistry critically affects multiple particle tracking measurements of biomaterials,” *Biophys. J.* **86**, 4004–4014 (2004).

\[12\] J. C. Crocker and D. G. Grier, “Methods of digital video microscopy for colloidal studies,” *J. Colloid Interface Sci.* **179**, 298–310 (1996).

\[13\] T. G. Mason and D. A. Weitz, “Optical measurements of frequency-dependent linear viscoelastic moduli of complex fluids,” *Phys. Rev. Lett.* **74**, 1250–1253 (1995).

\[14\] T. M. Squires and T. G. Mason, “Fluid mechanics of microrheology,” *Annu. Rev. Fluid Mech.* **42**, 413–438 (2010).

\[15\] T. A. Waigh, “Advances in the microrheology of complex fluids,” *Rep. Prog. Phys.* **79**, 074601 (2016).

\[16\] T. G. Mason, “Estimating the viscoelastic moduli of complex fluids using the generalized Stokes-Einstein equation,” *Rheol. Acta* **39**, 371–378 (2000).

\[17\] T. Savin and P. S. Doyle, “Static and dynamic errors in particle tracking microrheology,” *Biophys. J.* **88**, 623–638 (2005).

#### Part F. Budget justification

The request is **\$90,304**: \$51,202 in year 1 (June 1, 2027 to May 31, 2028) and \$39,102 in year 2. Line numbers are those of the Foundation’s budget form. Rates are from the College’s 2026-27 proposal rate sheet. Each line is rounded to the nearest dollar.

| **Line**                         | **Year 1**   | **Year 2**   | **Total**    | **Basis**                                                                                                                                                                                                                         |
|----------------------------------|--------------|--------------|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Investigator summer salary   | \$4,900      | \$5,047      | \$9,947      | Half a month each summer to direct students and analysis. One month is 1/9 of the academic-year base. Year 1: \$88,200 (the base in effect June 1, 2027) ÷ 9 ÷ 2. Year 2: \$90,846 (3.0% increase on September 1, 2027) ÷ 9 ÷ 2.  |
| 2\. Investigator fringe benefits | \$441        | \$454        | \$895        | College summer rate, 9.0% of line 1.                                                                                                                                                                                              |
| 3\. Undergraduate wages          | \$20,572     | \$21,128     | \$41,700     | Two students. Summer: 2 × 10 weeks × 40 h = 800 h. Academic year: 2 × 26 weeks × 6 h = 312 h. Year 1 at \$18.50/h: \$14,800 + \$5,772. Year 2 at \$19.00/h: \$15,200 + \$5,928.                                                   |
| 4\. Undergraduate payroll taxes  | \$1,132      | \$1,163      | \$2,295      | FICA at 7.65% of summer wages only (\$14,800 and \$15,200). Academic-year wages are exempt for students enrolled at least half time.                                                                                              |
| 5\. Equipment                    | \$15,402     | –            | \$15,402     | One HX-42B sCMOS camera: list \$16,900 less 12% academic discount, \$14,872; coupler to our microscope, \$385; insured delivery, \$145. See below.                                                                                |
| 6\. Supplies                     | \$2,640      | \$1,945      | \$4,585      | Itemized below.                                                                                                                                                                                                                   |
| 7\. Travel                       | \$540        | \$4,650      | \$5,190      | Year 1: APS New England Section meeting, one night, investigator and two students at \$180 each. Year 2: APS Global Physics Summit, four nights, investigator \$1,750 and two students at \$1,450 each. Registration is included. |
| 8\. Other direct costs           | \$2,320      | \$1,160      | \$3,480      | Rheometer time at the Soft Materials Facility, academic rate \$58/h. Year 1: 40 h (24 conditions × 1.5 h, plus 4 h training and calibration). Year 2: 20 h (9 preparations × 1.5 h, plus 6.5 h for repeats near the gel point).   |
| **9. Total direct costs**        | **\$47,947** | **\$35,547** | **\$83,494** | **Sum of lines 1 to 8.**                                                                                                                                                                                                          |
| 10\. Indirect costs              | \$3,255      | \$3,555      | \$6,810      | The Foundation’s limit, 10% of line 9 less line 5: 10% of \$32,545 and of \$35,547.                                                                                                                                               |
| **11. Total requested**          | **\$51,202** | **\$39,102** | **\$90,304** | **Sum of lines 9 and 10.**                                                                                                                                                                                                        |

**Students (lines 3 and 4).** Wages and payroll taxes come to \$43,995, or 52.7 percent of direct costs; the Foundation’s minimum is 40 percent.

**Why the camera is needed (line 5).** The gels at the center of this project have moduli up to about 6 Pa at 1 rad/s. Our present camera cannot measure reliably above about 1.2 Pa with 1 µm beads; the one requested reaches 10.5 Pa and is over three times as fast (Part D, Table 1). We tested this model on our own microscope for two weeks in August 2026. The price is from Bay Colony Scientific Imaging quotation BC-26-1187 of December 2, 2026, held through August 31, 2027. The College is exempt from Massachusetts sales tax. No extended warranty is requested. Equipment is 17.1 percent of the total request; the limit is 25 percent.

**Supplies (line 6).**

| **Item**                                  | **Year 1**  | **Year 2**  | **Total**   | **Basis**                                                                                                                 |
|-------------------------------------------|-------------|-------------|-------------|---------------------------------------------------------------------------------------------------------------------------|
| Native mucin                              | \$850       | \$425       | \$1,275     | Share of preparation cost: 1.0 g for the 24 conditions of Aim 1 and 0.5 g for Aim 2. A bulk run takes up to 2 mL (30 mg). |
| PEG-coated fluorescent beads              | \$580       | \$1,160     | \$1,740     | \$290 a vial. Year 1: two vials, 1.00 µm. Year 2: four vials, one of each size.                                           |
| Sample chambers and coverslips            | \$340       | \$220       | \$560       | 72 samples in year 1, 36 in year 2, with repeats and calibrations.                                                        |
| Buffers, pH standards, micro pH electrode | \$610       | \$140       | \$750       | One electrode, bought in year 1, reads pH in small samples before and after imaging.                                      |
| Two 4 TB backup drives                    | \$260       | –           | \$260       | Two copies of about 2.5 TB of video: 108 samples × 3 fields × 7.5 GB.                                                     |
| **Total supplies**                        | **\$2,640** | **\$1,945** | **\$4,585** |                                                                                                                           |

**Travel (line 7).** Four of the six trips are for students. Local travel to Lowell is not requested.

#### Part G. Current and pending support

Principal investigator: Folake Bailey, Department of Physics, Riverway College of Health Sciences. All sources are listed, internal awards included.

|                              | **Current**                                                                                                                     | **Pending**                                                                            |
|------------------------------|---------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| **Source**                   | Riverway Faculty Development Fund (internal award)                                                                              | The Ellery Whitcomb Foundation, Undergraduate Research Awards in the Physical Sciences |
| **Title**                    | Pilot study of mucin microrheology                                                                                              | This application                                                                       |
| **Amount**                   | \$4,000                                                                                                                         | \$90,304                                                                               |
| **Period**                   | July 1, 2026 to June 30, 2027                                                                                                   | June 1, 2027 to May 31, 2029                                                           |
| **Investigator salary**      | None                                                                                                                            | Half a month each summer                                                               |
| **Relation to this project** | Paid for the pilot study reported in Part D, Section 2. The two periods share one month, June 2027. No cost is charged to both. | This request.                                                                          |

There is no other current or pending support.

## Whitcomb\_URAPS\_2027\_Budget\_Form.xlsx

[Open the file](output/Whitcomb_URAPS_2027_Budget_Form.xlsx) · Excel workbook, 7 KB

**Sheet: Budget form**

| The Ellery Whitcomb Foundation |   |   |   |   |   |
|---|---|---|---|---|---|
| Undergraduate Research Awards in the Physical Sciences. Budget form, 2027 competition |   |   |   |   |   |
| Project title |   | How Gastric Mucin Becomes a Gel: Passive Microrheology of an Acid-Driven Sol-Gel Transition |   |   |   |
| Principal investigator |   | Folake Bailey, Ph.D. |   |   |   |
| Institution |   | Riverway College of Health Sciences, 75 Pilgrim Parkway, Boston, MA 02215 |   |   |   |
| Award period |   | June 1, 2027 to May 31, 2029 (24 months) |   |   |   |
| Enter whole dollars in the shaded cells. Totals, indirect costs and the checks below fill in themselves. |   |   |   |   |   |
| Line | Category | Year 1 | Year 2 | Total | Basis of calculation (brief) |
| 1 | Principal investigator summer salary | 4900 | 5047 | 9947 | Half a month each summer at 1/9 of base: \$88,200 for Yr 1, \$90,846 for Yr 2 (3.0% rise). |
| 2 | Principal investigator fringe benefits | 441 | 454 | 895 | 9.0% of summer salary. |
| 3 | Undergraduate wages, summer and academic year | 20572 | 21128 | 41700 | 2 students. Summer 2 x 400 h; academic year 2 x 156 h. \$18.50/h in Yr 1, \$19.00/h in Yr 2. |
| 4 | Undergraduate payroll taxes | 1132 | 1163 | 2295 | 7.65% FICA on summer wages (\$14,800; \$15,200). Academic-year wages exempt. |
| 5 | Equipment | 15402 | 0 | 15402 | sCMOS camera \$14,872, coupler \$385, delivery \$145. Bay Colony quotation BC-26-1187. |
| 6 | Supplies | 2640 | 1945 | 4585 | Native mucin, PEG-coated beads, chambers, buffers and pH electrode, two backup drives. |
| 7 | Travel | 540 | 4650 | 5190 | Yr 1 regional meeting: 3 at \$180. Yr 2 national meeting: faculty \$1,750, 2 students at \$1,450. |
| 8 | Other direct costs | 2320 | 1160 | 3480 | Rheometer time, Soft Materials Facility, \$58/h: 40 h in Yr 1, 20 h in Yr 2. |
| 9 | Total direct costs | 47947 | 35547 | 83494 |   |
| 10 | Indirect costs (10% of line 9 less line 5) | 3255 | 3555 | 6810 |   |
| 11 | Total requested | 51202 | 39102 | 90304 |   |
| Checks |   |   |   |   |   |
|   | Total requested is \$95,000 or less | 90304 | Yes |   |   |
|   | Equipment as share of total requested (limit 25%) | 0.1706 | Yes |   |   |
|   | Undergraduate wages and taxes as share of direct costs (at least 40%) | 0.5269 | Yes |   |   |
| Form URAPS-B, rev. 09/2026 |   |   |   |   |   |
