PECAN BRANCH SWIM SCHOOLS - front desk system export
Pulled by: Clyde Vega, 1/5/2026        Data through: close of business 12/31/2025

students.csv           one row per student (children and adults)
enrollment_lines.csv   one row per line on the student's account

Lines
- A line is one student in one class: school, program, level, day, time.
- When a student moves level or changes day or time, the desk closes the line
  and opens a new one under the same student_id. The new line usually starts
  within a few days. end_reason on the closed line says "Level up" or
  "Day/time change".
- Any other end_reason means the student left. Some come back later, same
  student_id.
- end_date blank = enrolled as of 12/31/2025.
- monthly_rate is what the family pays after sibling discount (10% off second
  and later children), at the last rate billed on the line.
- We moved to this system on 1/1/2022. Students who were enrolled that day came
  across with the start date of the line they were on. Anyone who had left
  before then was not brought over.

Program codes
  CORE  regular lessons, parent-and-baby through Level 5
  TSAT  Tadpole Saturdays (2023 launch; after its first year new sign-ups are CORE)
  SCLB  Stroke Club (2024 launch; same)
  ADLT  adult lessons pilot, Frisco and Richardson, from Jan 2024
  HMSC  homeschool midday pilot, Plano, from Sep 2024
  ADPT  adaptive one-to-one pilot, Richardson, from Jan 2025

Levels
  PM1-PM3 parent-and-baby, 6-35 months     TT1-TT2 ages 3-5
  LV1-LV5 ages 6 and up and 3-5s who have moved up (LV1-LV2 = beginner)
  HS1-HS3 homeschool    AD1-AD2 adult    AP adaptive    SC Stroke Club

waitlist_2026-01-05.csv is the raw list. One row per request, per school and
block. Nothing is taken off the list when a child gets a place. family_id and
date of birth match students.csv when the family is already in the system;
families new to us get an id starting with 9.
