Pruett Fork (CB-2417) - sequencing hand-off for the paper
Hassan Rodriguez, 2026-11-20

WHAT'S HERE
  read_tracking.csv            read pairs left after each step, one row per library (46)
  asv_table_final.csv          final ASV table, field samples only, all filters already applied
  config.yaml                  the settings. Same file for both runs.
  pipeline_run_2026-02-03.log  the run the paper is based on

Run 1 was first processed in Nov 2024 with an older version of the workflow. I
re-ran it from the raw FASTQs on 3 Feb 2026 next to run 2, so both campaigns have
identical versions and settings. Ignore any older tables on the server.

SAMPLE NAMES
  PF24-U3-A = Pruett Fork, 2024 campaign, site U3, field replicate A
  2024 = before removal, 2025 = after
  FB field blank, EB extraction blank, NTC PCR negative, POS mock community
  (8 tropical aquarium species, none of them in Tennessee)

read_tracking.csv
  raw_pairs               demultiplexed read pairs off the MiSeq
  primer_trimmed          both primers found and removed
  quality_filtered        passed DADA2 filterAndTrim
  merged                  denoised and merged
  nonchimeric_length_ok   after chimera removal and the length window
  assigned_fish           assigned to a fish at species or genus level
  blank_subtracted_min10  after blank subtraction and the 10-read minimum
  final                   what is in asv_table_final.csv (0 = sample excluded)
  The last two are empty for controls because those filters only run on field samples.

asv_table_final.csv
  one row per ASV, most abundant first; sample columns are read pairs
  taxon is the final call, after LCA. lca_members lists the species behind a
  genus-level call. ASV numbers skip because the non-fish ones are gone.

REFERENCE DATABASE
  CBFish12S_v4, built in house and frozen 14 Jan 2026. 1,186 12S sequences for 214
  fish species known from the Tennessee and Cumberland drainages (the 8 mock species
  are kept in a separate file). Sources: GenBank and MitoFish (both downloaded
  12 Jan 2026) plus 38 sequences we made from vouchered specimens. Names follow the
  AFS list, 8th ed. (Page et al. 2023).

OTHER THINGS PEOPLE ASK
  - PF24-U2-B: the filter tore in the field and very little DNA came off it. It got
    only 9,336 raw pairs and ended under the 10,000 minimum, so it's out. U2 in 2024
    therefore has two usable replicates (A and C). The detection rule is still two
    positive replicates, so there a taxon has to be in both.
  - 12S can't split the two stonerollers or Black/Golden Redhorse. They stay as
    Campostoma sp. and Moxostoma sp., and each counts as one taxon.
  - Rainbow Trout turned up in one replicate each year. TWRA stocks trout nearby.
  - File S1 for the paper is config.yaml. I've already packaged it.
