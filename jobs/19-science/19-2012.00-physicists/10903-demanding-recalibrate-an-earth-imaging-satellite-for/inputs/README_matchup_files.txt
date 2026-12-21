SR-2 CALIBRATION FILE SET - COLUMN NOTES
Extractor: roi_pull 3.4      Pulled 2026-09-11 by D. Silva
Times are UTC. Angles are in degrees.

matchups_L9.csv    SR-2 against Landsat 9 OLI-2, Collection 2 Level-1
matchups_S2B.csv   SR-2 against Sentinel-2B MSI, Level-1C
  match_id             one row per SR-2 / reference pair, within one day of each other.
                       An SR-2 collect can appear in both files.
  tdi, t_line_ms       stages and line time of the SR-2 scene
  sr2_sza, sr2_saa     solar zenith and azimuth at the ROI, SR-2 time
  sr2_vza, sr2_vaa     view zenith and azimuth at the ROI, SR-2
  ref_vza, ref_vaa     view zenith and azimuth at the ROI, reference sensor
                       All azimuths are clockwise from north, looking from the ROI
                       toward the Sun or toward the satellite.
  pwv_cm               column water vapour on the day, reanalysis
  q_<band>             SR-2 ROI mean, raw counts (dark not removed)
  qsd_<band>           SR-2 ROI standard deviation, counts
  dn_<band>            reference ROI mean of the pixel values as distributed
  ref_roi_cv_pct       reference ROI standard deviation / mean, red band, percent
  ref_product          product name, shortened
  Remaining columns are copied from the reference product metadata.

dark_collects.csv      night-side open-ocean collects, South Pacific boxes A-C
  sun_zenith_deg       at the target
  q_mean, q_sd         array mean and pixel SD, raw counts

archive_deliveries.csv every SR-2 order shipped to date, all processed with CPF v1.2
  q_med_<band>         scene median, raw counts (dark not removed); blank = not delivered

pics_site_data.xlsx
  toa_profiles         modelled top-of-atmosphere reflectance, 1 nm, each site at four
                       water vapour columns (two-way air mass 2.3)
  brdf_weights         RossThick / LiSparse-Reciprocal kernel weights, h/b = 2, b/r = 1

spectral_response.xlsx relative spectral response, peak = 1, and the solar curve behind
                       the ESUN values in SEI-ICD-0042

sr2_ops_log.xlsx       flight operations event log and focal plane temperature
