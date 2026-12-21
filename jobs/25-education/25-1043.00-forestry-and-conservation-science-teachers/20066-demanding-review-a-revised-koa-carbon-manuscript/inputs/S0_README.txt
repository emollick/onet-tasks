JIF-2025-041 revision 1: supplementary files
J. Stone, 2 March 2026

S1_harvest_trees.csv    44 koa harvested June to August 2023
S2_stands_plots.xlsx    stands, plots, increment cores (own README sheet)
S3_tree_inventory.csv   all koa stems recorded in 40 plots, May to August 2024
S4_analysis.R           R script for Tables 1 to 5 and the figures

S1 columns
  site, origin          harvest site (A, B, C); planted or natural stand
  dbh_cm, ht_m          diameter at 1.3 m over bark; felled length
  fresh_*_kg            fresh mass of component, weighed in the field
  dm_*                  dry mass / fresh mass of the subsample
  agb_dry_kg            sum of fresh mass x dry ratio over the three components
  used_in_fit           1 = in Equation 1, 0 = removed at revision

S3 columns
  plot_id               stand and plot, e.g. N1-2
  tree_no, stem         tree number in plot; B = second stem forked below 1.3 m
  azimuth_deg, dist_m   bearing and taped distance from plot center
  dbh_cm, ht_m          as above; height on a subsample only
  status                L live, D standing dead
  notes                 crew remarks

Missing values are blank.
