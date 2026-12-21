IBWRA LIMS / billing export for SRP review
Pulled 20 Nov 2026 by C. Pena (Pretreatment)

flow_monthly_2021-2026.csv
  permit_no    industrial user permit
  month        YYYY-MM, Jan 2021 to Oct 2026
  flow_kgal    metered discharge for the month, thousand gallons

bod_samples_2021-2026.csv
  lab_id       lab number
  permit_no
  sample_date
  sample_type  G    grab, taken by our crew on the morning round
               C24  24-hour flow-proportional composite, from a sampler on site
  bod5_mg_l    5-day BOD
  qualifier    blank  reportable
               FD     field duplicate of the result just logged for that site and day
               R      rejected by the lab (seed control or holding time)

Every permitted industrial user on the sewer is in both files (92 sites), in the
Partnership or not. Site details are in SRP_site_register.xlsx.
A month with no flow has no samples. No gaps in the flow meters worth flagging.
BOD5 surcharges are billed on flow times the plain average of the month's
reportable results.

Trucked loads are not in these files. Receiving keeps its own log.
