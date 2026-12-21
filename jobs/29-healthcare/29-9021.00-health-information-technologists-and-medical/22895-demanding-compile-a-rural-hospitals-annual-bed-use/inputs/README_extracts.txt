CLINCH FORK COMMUNITY HOSPITAL - EXTRACT NOTES
M. Torres, Registration / IT          run 08/03/2026 05:40

1) adt_events_fy26.csv
   Every ADT event for any bedded account (inpatient, swing, observation)
   in house on or after 07/01/2025. Runs through the date of the extract.
   Sorted by entered_dt.
     event_type   A01 admit            A03 discharge
                  A04 register outpt   A06 change outpt to inpt
                  A07 change inpt to outpt
                  A11 cancel admit     A13 cancel discharge
                  A21 leave out        A22 leave return
     class_after  IP, SWB, OBS - class on the account after the event
     effective_dt when it happened, as keyed
     entered_dt   when it was keyed
   Acute to swing is a discharge on the acute account and an admit on a
   new swing account. Outpatient surgery and ED-only accounts are not here.

2) him_abstract_fy26.csv
   One row per discharged account, same population, after coding.
     pt_class     last class on the account
     reg_dt       first event on the account
     hosp_svc     MED medicine   SUR surgery   PED pediatrics
                  SWB swing bed  GIP general inpatient
     plan1/plan2  primary / secondary as registered at discharge
     disch_dispo  UB-04 patient status code
     bill_type    type of bill sent

3) tenncare_retro_elig.csv
   From Patient Accounts (S. Morales). Uninsured accounts with a TennCare
   application. Plan codes were not changed in registration.
   Status as of 07/31/2026.

Dates are MM/DD/YYYY, 24 hr clock. No patient names by design.
