CLEAN HUBS planning extract
Prepared by Omar Li, Data Warehouse, Guadalupe Kidney Care
Run 6 August 2026. Request DW-5531.

Period: 1 July 2024 to 30 June 2026 (24 months), all in-center clinics.

1. positive_cultures_linelist.csv
   Raw microbiology feed. One row per organism per positive blood culture.
   This is the feed, not the surveillance count. NHSN Dialysis Event rules
   have NOT been applied. Infection Prevention applies them downstream and
   I did not want to second-guess how.

   accession_no           lab accession
   clinic_id              clinic where the patient was dialyzing on the
                          collection date
   patient_id             scrambled, stable across the file
   collection_date        date drawn
   setting                OUTPT = drawn in our clinic
                          HOSP  = drawn in a hospital
   days_since_admission   HOSP rows only. 0 = day of admission,
                          1 = the next day, and so on
   access_at_culture      CVC, AVF or AVG, from the access record on the
                          collection date
   organism               as reported by the lab
   suspected_source       charge nurse entry on the culture follow-up form.
                          Free choice of VASC ACCESS / OTHER / UNCERTAIN.
                          Blank where no form was completed. There is no
                          written definition and clinics differ in how they
                          fill it in.

   The hospital results link went live for every clinic on 1 July 2025.
   Before that date we received clinic-drawn cultures only.

2. cvc_monthly.csv
   One row per clinic per month.

   cvc_patient_days       sum over the month of patients on the in-center
                          schedule with a CVC in use that day
   inctr_treatments_all   in-center treatments, all access types
   blood_cultures_drawn   sets drawn in the clinic, positive or negative,
                          all access types

   cvc_patient_days is blank for GKC-144 in March 2025 and GKC-242 in
   December 2025 (record system downtime). It cannot be recovered.
   New clinics appear from the month they opened. Home-only programs have
   no in-center CVC patients and are not in the file.

3. float_shifts_2026H1.csv
   From the scheduling system, sent on by Operations. January to June 2026.
   Shifts worked by nurses (RN) and patient care technicians (PCT) at a
   clinic other than their home clinic, by month. Home-clinic shifts are not
   included. A pair of clinics that is not listed had none.

4. clinic_roster_2026-07.xlsx
   Comes from Operations Planning, not from me. CVC patients are as of
   30 June 2026.
