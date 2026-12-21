Jerry,

The May import workbook, `HBBase_import_2026-06.xlsx`, is filled in and ready for Richard to load Thursday. All 47 reports are accounted for: 44 are entered and 3 are left out because they found no variant (M26-03390, M26-03591, PD26-119073).

| Sheet | Rows | What they are |
|---|---|---|
| Variants | 12 | HBBV-0049 to HBBV-0060 |
| Individuals | 41 | 40 new people (HBR-00432 to HBR-00471) and 1 update |
| Observations | 53 | 34 from our lab, 19 from Palmer Divide |

I checked every new variant, and every Palmer Divide GRCh37 position, against the GRCh38 sequence file. They all agree. Pick-list values and IDs also check out, but I have not run the file through the loader itself.

**For Frances**
- **Española teenager (HBR-00418):** she moves from UNRESOLVED to Hb S/beta-plus thal (Hb S with IVS-I-110 G>A). Phase is entered as UNKNOWN because the lab inferred it from HPLC and had no family samples. Her new note replaces the old "Sequencing advised" one.
- **New variants:** there are 12, more than the few she expected.
  - Hemoglobin variants: Hb G-Coushatta, Hb Korle-Bu, Hb Hope, Hb New York and Hb Köln.
  - Thalassemia alleles: -88 C>T, CD 5 -CT, CD 44 -C, CD 71/72 +A, IVS-I-2 T>C, IVS-II-844 C>G and Poly A (AATAAA>AACAAA).
- **Hb C-Harlem carrier (HBR-00441, Amarillo):** this patient has the Hb S and Hb Korle-Bu changes on one chromosome, so the guide makes it one variant allele, coded TRAIT_OTHER. He will still come up in a search for Hb S, but he is not a sickle trait or sickle disease patient.

**Matching to what's on file**
- **CD 41/42 -TTCT:** all three reports go to HBBV-0017. Palmer Divide's c.124_127del matches the name on the retired HBBV-0007, which is the same deletion.
- **People already on file:** HBR-00287 and HBR-00196 had repeat reports with nothing changed, so they appear only on Observations.
- **Tested by both labs:** MRN 00455019 is one new person (HBR-00446) with both reports entered.
- **Phase not established:** HBR-00464 (Hb C/beta-plus thal) and HBR-00469 (Hb S/D) are also UNKNOWN. Their diagnosis codes follow the lab's interpretation.

Nothing needs a decision from you before the load.

Rachel
