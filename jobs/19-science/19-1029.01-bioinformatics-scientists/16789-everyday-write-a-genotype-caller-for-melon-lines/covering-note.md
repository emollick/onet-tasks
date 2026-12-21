Dear Dr. Edwards,

The three files for order GB-26-4471 are ready. Of the 91 recombinant inbred lines, 87 have genotype calls at 1,341 markers, and 3.5% of those calls are dashes. The F1 control reads H throughout, apart from dashes at 10 markers.

**Lines that need attention**

| Line | Status | Detail |
|---|---|---|
| DVR-012, DVR-050, DVR-083 | FAILED | Depth is 0.05–0.11 reads per marker. The DNA was 1.9–2.6 ng/µL, and your sheet says DVR-050 has no tissue left. |
| DVR-061 | OFF-TYPE | 41.9% H at good depth, in long blocks. This looks like a recent outcross rather than leftover heterozygosity. |
| DVR-037 and DVR-038 | DUPLICATE | They agree at all 1,215 markers called in both. They sat in neighboring wells (B05 and C05), and the data cannot show which entry is correct. Please re-test both from seed before using either; for mapping, keep only one. |

**Choosing lines for February**
- No line is homozygous favorable at all six loci. DVR-045 has five and lacks only powdery mildew resistance (QPm-5.1).
- Twenty-one lines have four. Among them, DVR-030, DVR-056 and DVR-063 carry all three disease and aphid resistances.
- DVR-062, DVR-066 and DVR-073 also have four, each with a dash at one locus, so any of them could prove to have five.

**Misplaced contigs**
- I removed 12 markers in six places. Their reads contradict their neighbors and fit another chromosome. The Markers sheet shows where each one links.
- Three thinly read markers on chromosome 2 were kept. Their support is weak, but nothing contradicts their position.

**Accuracy**
- I tested the program on three simulated populations with your map, generations and read depths. About 0.14% of calls were wrong.
- It reported about 10% fewer breakpoints than were really there, mainly because closely spaced crossovers are missed at this depth. Please treat the breakpoint counts as slightly low.

**Choices I made where MB-014 is silent**
- The F1 is decoded with F2 settings. With F1 settings the model could only return H, and the control would test nothing.
- Duplicates are sought only among lines that are neither FAILED nor OFF-TYPE.
- The Markers sheet has four extra columns of linkage evidence.

**For Ms. Johnston**
- I had no copy of R here, so the genotype file has not been loaded in `read.cross`.
- R/qtl treats A/H/B data as an F2 intercross unless told otherwise, so the cross type must be set for selfed lines.
- Seven pairs of markers share a position at two decimals; `jittermap` separates them.

**For next year's population**
The usage and model settings are in the header of `call_parents.py`. It also ran correctly on a simulated two-plate set of 180 lines from mixed generations. Add `--prefix` to change "DVR" in the file names.

Files are in output/:
- call_parents.py
- DVR_genotypes.csv
- DVR_RIL_report.xlsx
