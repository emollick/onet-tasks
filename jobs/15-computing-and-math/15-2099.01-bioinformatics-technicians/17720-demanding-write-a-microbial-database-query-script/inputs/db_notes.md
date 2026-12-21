# sbm_lab.sqlite: what's in it

Started by Tyler Lucas, Feb 2025, older jobs loaded from spreadsheets. Last touched by S. Medina, 2026-03-06.
SQLite 3. This copy was pulled 2026-03-13. ASV sequences are on the NAS, not in here.

## How it hangs together

    client -> sample_point -> sample -> extraction -> qpcr_result -> qpcr_run -> assay
                                                   -> library -> asv_count -> asv -> asv_taxonomy
                                        sample -> atp_result

## Tables

| table | one row per | notes |
|---|---|---|
| client | client | `client_code` is the three-letter code on the job folders |
| sample_point | tap / tank / vessel | `tag` is the client's own tag as it read on the chain of custody. `nominal_temp_c` is what the client told us |
| sampling_round | trip | `kind` is quarterly or special. `seq` is date order |
| sample | bottle, swab or bag | `sample_type`: REG regular, FD field duplicate, EB extraction blank (no tap). `temp_on_receipt_c` is the IR gun reading at the bench |
| extraction | DNA extract | `input_amount` is what was filtered, swabbed or weighed, in `input_unit`. `fraction_extracted` is how much of that filter or swab went into the tube (the rest goes in the -80). One EB per `batch_id` |
| assay | qPCR assay | see SOP-07 |
| qpcr_run | plate | `status`: complete or void. `ntc_ipc_cq` is the mean IPC Cq in the no-template wells |
| qpcr_result | well | `copies_rxn` is copies in the well, already off the plate's standard curve, NOT multiplied by dilution. `dilution` 10 means the extract was diluted 1:10 before loading. Null Cq means no amplification |
| primer_set | 16S library prep | |
| library | sequencing library | `qc_status`: pass or fail. A fail gets re-prepped from the same extract. `reads_final` is after denoising and chimera removal |
| asv | unique sequence | IDs are md5 of the sequence, so the same bug has different IDs under different primer sets |
| asv_taxonomy | ASV x reference release | see below |
| asv_count | library x ASV | zeros aren't stored |
| atp_result | sample | filtered cellular ATP, ASTM D7687, pg/mL. Water only, when the client asks |

## Taxonomy releases

- `SILVA_132`: straight SILVA 132.
- `SBM_2025b`: SILVA 138.1 with genus names brought up to date. Current one. In use from Nov 2025.

Ranks are domain, phylum, class, order_, family, genus. (`order` is a reserved word, hence the underscore.) A rank is left null when the classifier bootstrap is under 80. `bootstrap` is for the lowest rank that got a name.

## Log

- 2025-03-02 TL. Schema v1.
- 2025-10-14 TL. `srb_report_v3.sql` works off this schema.
- 2025-10-31 SM. Vendor dropped the 27F/519R kit. 515F-Y/926R from here on.
- 2025-11-03 SM. Added TARC and mcrA assays.
- 2025-11-06 SM. Ran dsrA and mcrA on the September PBM Line 22 extracts still in the freezer. 22-MP12.3 was used up.
- 2025-11-12 SM. Loaded SBM_2025b. Re-classified most of the ASVs we had from this year's 27F/519R runs, not all of them.
- 2025-12-04 SM. Latoya sent the December chain of custody ahead. Two tags we didn't have (14-MP19.6, 31-MP13.7), added as new points.
- 2025-12-14 SM. Q614 void, bad standards. Re-ran next day.
- 2026-03-06 SM. Q1-26 all loaded, including the two late tubes.
