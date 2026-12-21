Dr. Riley, Ms. Martinez,

The annotation of record for PBC-S114 is complete under SOP-BI-014 Rev. 5, as a feature table and an annotation workbook. It has 57 features: 56 CDS and one tRNA, PBCS114_0001 to PBCS114_0057. The FASTA is unchanged, and no feature is marked for later review.

I checked the table against the FASTA. Every CDS translates from a valid start to a single terminal stop, and the table and workbook agree on coordinates and product names. I did not have NCBI's table2asn validator here, so Ms. Martinez's submission run will be the first validation by NCBI's own software.

**Decisions reviewers are most likely to ask about**
- **Tail assembly chaperone (0015 and 0016):** The frameshift is at GGGAAAG, positions 9943 to 9949. The fusion is join(9551..9949,9949..10287), 245 aa, the same length as the full-length homologs. No search was run on the fusion itself, so its row cites the hit for the downstream half.
- **Tailspike protein (0023):** The highest-scoring hit says "tail fiber protein". Two other qualifying hits say tailspike, and the Pfam P22 tailspike domain supports them, so section 6.2 a gives tailspike. The workbook cites the best hit that states tailspike.
- **Start sites:** Prodigal and Glimmer disagreed on seven genes.

| Deciding evidence | Genes |
|---|---|
| Virion peptide | 0009 |
| Homologs | 0004, 0011, 0031, 0047 |
| Ribosome binding site | 0039, 0044 |

- **Phosphoesterase (0051):** This function is not in Appendix A, so the name comes from the hit title, as section 6.3 directs.

**Excluded calls:** There are ten rows. Seven are single-program gene calls without qualifying evidence, and one is a tRNA pseudogene. The other two are the Prodigal and Glimmer calls for the downstream half of the chaperone.

**How I read the SOP**
- A start that was not chosen appears under "Basis for start", not as an excluded call, because section 3.1 treats both versions as one ORF.
- Start and End follow the feature table, so Start is the larger number on the minus strand.
- I added two columns beyond section 8.1, the query ID used in the source files and a notes column, plus a short "Notes" sheet explaining the conventions.

Files are in output/:
- PBC-S114.tbl
- PBC-S114_annotation.xlsx
