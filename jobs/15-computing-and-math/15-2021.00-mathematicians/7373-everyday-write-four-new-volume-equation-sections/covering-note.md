Maria, sections S-05 through S-08 are ready as one 12-page PDF, in the Rev 6 layout with Betty's figures. I checked every table value against a separate numerical integration of the tank geometry, and they all agree.

**Pedro**
- **Zero tilt in S-08:** the tilted formulas divide by tan θ, so they fail at 0.00°. Test the setting first. Below 0.025° use (08.1) for volume, (08.8) for rate, and the S-02 inverse. At 0.05° and above use the tilted formulas.
- **Extra test to run:** Betty's two S-08 models are both tilted, so the check tables never touch the zero-tilt branch. Her tank has the same shell as the S-02 check model. Set it to 0.00° and it must reproduce the S-02 table.
- **Three cases in S-08:** (08.4) gives each case with its level range. (08.6) and (08.10) are one-line versions using min and max, if you would rather not branch.
- **S-08 inverse:** check the stated volume against V(0) and V(D) before calling the root finder. Outside that range there is no root to find.
- **S-07:** the outlet offsets e_x and e_y don't affect the volume. Don't use the usual frustum formula here; it is wrong unless the outlet and bin have the same proportions.

**Betty**
- **S-08 end readings:** the tilted tank doesn't read zero at the bottom or full at the top, as your note 5 says. At 4.00° your model shows 1.0 gal with the probe at 0, and 1,953.1 gal of 2,005.4 with the probe at D. The section says so.

**Nancy**
- **Page numbers:** I put "Rev 7" in the header and numbered the pages from 13, to follow S-04. If the front matter grows, they will need to shift.

| Section | Starts on page | Product |
|---|---|---|
| S-05 | 13 | Liquid |
| S-06 | 15 | Liquid |
| S-07 | 17 | Dry product |
| S-08 | 20 | Liquid |

The PDF is `output/ENG-MAN-014_Rev7_Sections_S-05_to_S-08.pdf`.
