**From:** Dr. Aisha Edwards, Dome Valley Seed Company, Yuma, AZ
**To:** Emeka Padilla, Bioinformatics, Gila Basin Agricultural Laboratories, Phoenix, AZ <e.padilla@gilabasinaglabs.com>
**Cc:** Joyce Sorensen, Client Services <j.sorensen@gilabasinaglabs.com>
**Date:** Monday, November 9, 2026
**Subject:** Order GB-26-4471: parental genotype calls for the DVR melon population

Dear Mr. Padilla,

Thank you for the ddRAD data on our DV-1187 x MR-44 recombinant inbred lines, which your laboratory released to us on November 2. We would now like to commission the second stage of the order: parental genotype calls for every line.

The read depth is too low to call each marker by itself, and the sliding-window calls we made here produced many false double crossovers. We therefore ask that you write a hidden Markov model caller and run it on this population. Our specification, MB-014, sets out the marker rules, the calling method, the line checks and the file layouts.

Please deliver three files:

1. `call_parents.py`, the calling program. We will run it ourselves on next year's population, which will arrive in the same file formats.
2. `DVR_genotypes.csv`, the genotype calls in R/qtl format.
3. `DVR_RIL_report.xlsx`, the workbook of line results, breakpoints, trait loci and markers.

Kimberly Johnston will load the genotypes for QTL mapping. I will use the trait loci sheet to choose lines for the February trial at Yuma, and our seed room begins pulling packets on November 23. I would be grateful to have the files by Friday, November 20.

I have attached:

- `GB-26-4471_melon_RIL_ddRAD.vcf.gz`: your variant calls for the plate
- `DVR_sample_sheet.xlsx`: wells, entries, generations and parents
- `CmDV_2.1_recombination_map.csv`: genetic map anchors on our assembly
- `trait_loci.csv`: the six loci we are selecting on
- `MB-014_genotype_delivery_spec_r3.docx`: the specification

Yours sincerely,

Aisha Edwards, Ph.D.
Director of Molecular Breeding
Dome Valley Seed Company
