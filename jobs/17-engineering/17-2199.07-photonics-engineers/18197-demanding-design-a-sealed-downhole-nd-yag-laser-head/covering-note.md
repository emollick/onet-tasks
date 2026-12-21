Kathleen,

The optical design is finished, but don't let Sanjay bond to the rail on Thursday until Walter answers one question. The workbook, the drawing (.dxf and .pdf) and the note to Nathan are ready for you to check.

**The hold:** our Invar rail is Ø27.8 mm and has to cross Z 128 to 142. SB-118-04 shows that sleeve closed to Ø12.0 mm, with no passage for the four rods. Sanjay can bond optics into their cells, but nothing goes on the rail until CDI confirms it can pass. A cavity that fits ahead of the sleeve gives only 1.13 mJ, 0.27 mJ under the shall line. The hold is marked on the drawing.

**Design:** rod NY-1010, Q-switch CR-02, output coupler OC-40-300, lenses LN-010 and LN-025, with a 144 mm cavity. The pump setting is **270 A, 180 µs, coolant 25 °C**.

| Worst case, 10 to 85 °C, 1 to 10 Hz | Value | Limit |
|---|---|---|
| Energy | 1.46 mJ | at least 1.4 |
| Pulse duration | 2.97 ns | at most 3.4 |
| Pulses per shot | 1 | exactly 1 |
| Margin to first / second pulse threshold | 16.3 % / 17.0 % | at least 15 % |
| Beam at CDI lens | 1.00 to 1.04 mm | 0.9 to 1.2 |

The same model matches Raul's log to 1.2 % on energy.

**Lines not met or not proven**
- **3.2 objective (3 mJ):** missed by 1.54 mJ. Scaled up from this design, it would need about 530 W from a 300 W diode.
- **3.5 objective (20 Hz):** energy at 10 °C would be 1.37 mJ, 2 % under 1.4.
- **3.10 shock:** there is no shock data in the folder.
- **3.1 wavelength and 3.6 beam quality:** to be measured on the first article.

Where I had to choose, I protected one pulse per shot first and 1.4 mJ second.

**Before you sign**
- **April 9 slides:** BB-7's 4 mJ was two pulses of about 2.05 mJ, 106 µs apart. Raul's trace shows both. The note tells Nathan this and apologizes over your name.
- **Walter's preset has to change.** On this laser it sits only 4 % below a second pulse at 10 °C.
- **Damage rule 4.4:** I added both passes through the Q-switch and scaled the damage threshold to our pulse length. That puts CR-02 at 95 % of the allowed level and rules out CR-01, which would give about 0.2 mJ more.
- **Mirror axis (4.5):** drift can use 0.09 of the 0.10 mm allowed, so Sanjay has 0.01 mm for setting.
- **CR-02 has no spare.** It ran on BB-7, so inspect it at 20x before bonding.
- **Tether loss:** I calculated 1.98 dB at the diode's wavelength, because the 1.74 dB report was taken at 850 nm. The note asks CDI to check for 167 W at the ferrule before the oven test.
- **Nose ring:** nothing in the cage joins our rail to it, so we need an adapter. The note asks Walter for the screw positions.

I dated the drawing August 19 and the note August 20. "Drawn by" and "Checked" are blank for you to fill in.

Files are in /work/output:
- NMR-1131_RevA_design_workbook.xlsx
- NMR-1131_RevA_optical_layout.dxf
- NMR-1131_RevA_optical_layout.pdf
- NMR-1131_RevA_design_note_to_CDI.docx
