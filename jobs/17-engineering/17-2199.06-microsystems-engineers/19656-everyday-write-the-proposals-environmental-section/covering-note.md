Hi Monique,

Section 5 is ready for Rev C (seven pages), with the calculation workbook behind it.

**We recommend concept B, the AlScN PMUT.** It needs six of the section 4 alternates:
- the woven PET vent (V2)
- the 280 µm wafer (D1)
- the DMSO-based remover (S1)
- the LCP connector (J2)
- the gasketed housing (H2), with a material mark added to both halves
- the adaptive measurement schedule (F2)

| Recommended configuration | Result | Requirement |
|---|---|---|
| Unit cost | $2.60 | $2.75 or less |
| Signal margin | 4.1 dB | 3.0 dB or more |
| Process gas per unit | 56.2 g CO2e | 60 g or less |
| Average power | 53.6 µW | 150 µW or less |
| Ten-year carbon figure per unit | 331.5 g CO2e | no limit (565.4 g as first drawn) |

**Concepts A and C do not suit you**, and nothing in section 4 changes that.
- **Concept A:** its active film is 64 % lead by weight, and your standard accepts no exemption in a custom part. It also needs two solvents your standard bars from new processes. With its usable changes its ten-year figure would be lower than B's (264.6 g), but clause 3.3 only compares configurations that meet every requirement.
- **Concept C:** its bias supply alone draws 190 µW, over the limit for the whole module.

**Please settle these before the housing tool is ordered:**
1. The gasketed housing and the new vent have each been shown to reach IPX5, but never together. The plan puts ingress tests after the tool order, so this one should move forward.
2. The material marks need to go on the housing drawing, where they are still free.

**The process gas result is the one to watch.** It relies on Catoctin's gas abatement running 97 % of the time, and below about 96.2 % concept B would go over your limit. We propose asking Catoctin for an interlock on the etcher, which would bring the figure to about 41 g. Section 5.9 lists this and the other open points.

**For Gabriel, when Rev C is assembled:**
- The new tables are numbered 5 to 14, so the stages table in section 6 becomes Table 15.
- The workbook should be added to the references in section 7.

Section 5.4 explains where the wafer process figures come from, for readers outside MEMS. The workbook also has a "Trial" column where the committee can try other combinations.

With warm wishes to you and the team

Files are in /work/output:
- TU-CMS-P26-118_RevC_Section5_Environmental.docx
- TU-CMS-P26-118_RevC_Section5_calculations.xlsx
