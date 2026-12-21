I've completed the verification report on form FRM-BI-031 and built the supporting workbook. **Outcome C applies: AmpSeer 3.4.0 at the supplier's default settings is not accepted, and 3.2.4 stays in production.**

**Why 3.4.0 is not accepted**
- **AC-4 is not met, and this decides the outcome.** HRT-10, the Sw-5b trait marker for tomato spotted wilt virus resistance, was called in 2 of 75 wells, against 75 of 75 with 3.2.4. Background marker HRB-019 was called in 18 of 75. Outcome B is ruled out because HRT-10 is Class T.
- **The probable cause is the new primer-clipping default.** On our panel, a primer from a second amplicon lies over each of these two markers.
- **AC-9 is not met.** Five indel markers, including Ty-1 and I-3, are written at new positions with the same alleles, so the LIMS would reject them. The report gives the corrected manifest entries. They must take effect together with the software change, not before.
- **The other seven criteria are met.**

**What needs your attention**
1. **3.2.4 has a weakness of its own.** It misses AC-3 and AC-4: at four background markers it missed or misread 54 of 116 known heterozygotes. This may affect hybrid purity results already reported under TM-GEN-012, so I proposed you as owner of that assessment.
2. **The proposed way forward is untested.** It is to repeat the plan with `--primer-clip amplicon`, which needs a revised plan. Supplier support for 3.2.x ends on 31 December 2026.

**Please check before issue**
- **Report date:** I left this blank as well as section 9. My computer's clock reads 11 December 2026, which does not fit the work order.
- **Excluded well:** A09 is left out as a laboratory failure, with a 47.92% call rate under 3.2.4.
- **Deviation:** both versions ran with 16 threads instead of the default of 1. I expect no effect on the genotypes.
- **Assumptions:** I did not have the FASTQ files, run logs or panel file. I assumed that the panel file matches manifest issue 4, and I relied on the VCF headers and your work order that both runs used the same FASTQ files.
- **Owners and severity:** the action owners are my proposals. The severity definitions are mine too, because the form gives none.

Files are in output/:
- SVR-2026-014.docx
- SVR-2026-014_data.xlsx
