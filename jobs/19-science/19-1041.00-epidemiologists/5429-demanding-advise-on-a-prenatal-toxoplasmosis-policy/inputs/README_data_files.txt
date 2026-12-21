TOXO EXTRACT - FIELD NOTES
Pulled 02/09/2026 by Chidi Hernandez, Data & Reporting. Request PHR-2207.
Member keys are study keys, not plan IDs.

prenatal_members_2022-2025.csv
  One row per pregnancy with a first prenatal visit 01/01/2022 to 12/31/2025.
  member_key       same key across files. A member can have more than one pregnancy
  pregnancy_no     1, 2 in date order within this window
  age_at_lmp       years
  birth_country    from enrollment, as typed. Blank = not recorded
  us_arrival_year  from enrollment. For Puerto Rico, year moved to the mainland.
                   Blank = born on the mainland, or not recorded
  clinic_site      DOR Doral, HMS Homestead, HIA Hialeah. Also where the blood goes
  lmp_date         last menstrual period, or back-calculated from the dating ultrasound
  dating_basis     US ultrasound, LMP, IVF
  preg_end_date    blank if the member left the plan before the end
  outcome          Live birth, Loss, Disenrolled

toxo_serology_2022-2025.csv
  One row per result message from Tequesta Reference Laboratories.
  accession        lab number, one per specimen
  collect_date     date drawn
  lab_site         processing site
  method_code      TG1 or TG2, the IgG method. The Homestead feed did not send it for
                   March to May 2024
  igg_value        IU/mL
  igg_flag         NEG, EQV, POS, as reported by the lab
  igm_index        1.00 and over is reactive
  igm_flag         R, NR
  result_status    F final, C corrected. A corrected result replaces the final with
                   the same accession
  There is no pregnancy number in the lab feed. Match on member_key and date.
  Some draws fall outside any pregnancy in the window.

Anything from 2026 is not in here.
