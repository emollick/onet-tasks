Evelyn,

I've finished the technical note (TN-2026-14, nine pages) and the workbook. I also added a PDF of the note. The equations in the Word file are native Word equations, but I could not open them in Word itself, so please page through it once before it goes round. If an equation doesn't show, the PDF has it.

**The result.** The bandwidth measures the layer of liquid that viscosity drags along with the tines, and that is the correction the frequency needs for density. Density and viscosity both come out in a single pass, with no viscosity typed in, using exactly Adam's eight coefficients. On the bench, density agrees with the reference values within 0.1 kg/m³ for thin liquids and 1.0 kg/m³ at 513 mPa·s. Viscosity agrees within 2.5 %.

**Please tell Kimberly before Thursday.** Only K-4 stands, once it says "Newtonian". Replacement wording for all seven is in Table 6.
- **K-1, accuracy:** ±1.0 kg/m³ holds to 50 mPa·s, or to 80 mPa·s for liquids up to 1000 kg/m³. At 500 mPa·s it is ±2.0 kg/m³, again for liquids up to 1000 kg/m³.
- **K-3, pressure:** Minh's frequency did hold still, but water gets denser under pressure, so the fork must be stiffening to hide it. Uncorrected, density reads 4.5 kg/m³ low at 100 bar. The line pressure has to be entered at commissioning.
- **K-7, suspensions:** the batch Minh tested read 23.7 kg/m³ low, and the transmitter cannot detect this. Suspension fertilizers should come off the sheet for now, and Enid Farmers should hear that too.

**Field readings (95 %)**

| Reading | Density, kg/m³ | Viscosity, mPa·s |
|---|---|---|
| FR-1 UAN-32 | 1329.4 ± 0.6 | 3.64 ± 0.12 |
| FR-2 Condensate | 737.2 ± 0.5 | 0.616 ± 0.024 |
| FR-3 Crude oil | 893.5 ± 0.7 | 38.6 ± 1.2 |
| FR-4 Heavy crude | 951.4 ± 1.6 | 321 ± 10 |
| FR-5 Suspension | 1392.4, **not valid** | 128, apparent only |
| FR-6 Produced water | 1081.4 ± 0.5 | 0.638 ± 0.023 |

**For Adam:** the status bit 4 test is equation (11). Bandwidth must go in as a positive number; his definition may give a negative one.

**For Scott:** Section 6 shows where each term of his FD-30 formula comes from.

**What I assumed**
- The entered line pressure is within 2 bar of the true value.
- The crude oils are Newtonian.
- The compressibility of water, the properties of air and the expansion of 316L are handbook values, because they were not in the folder.

**Limits**
- Everything rests on one fork. The note lists the runs still needed, starting with a second fork and pressure in a liquid other than water.
- The data sheet offers Class 150 and 300 flanges beside a 100 bar maximum. From memory, neither class is rated that high, and Class 600 in 316L may also fall short. Please have someone check ASME B16.5.

Files are in output/:
- TN-2026-14_FD-40_fork_equations.docx
- TN-2026-14_FD-40_fork_equations_reading_copy.pdf
- TN-2026-14_FD-40_workbook.xlsx
