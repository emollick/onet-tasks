Subject: RE: WYN-204-201: lab toxicity grading program

Hi Helen,

The program (Python), the March 6 workbook and the README are ready. To check it, I graded both months again with separately written code. Every grade and every count matched, for February and March.

In March, 38 subjects are dosed and 36 have on-treatment results, so the percentages use 36. Subjects 105-005 and 201-007 only have pre-dose draws so far.

**For Alan before the 19th**
- **105-001, ALT:** it was 494 U/L on Feb 25, or 9.88 × ULN, with bilirubin at 2.00 × ULN. SUBJECT shows only grade 2, because the abnormal baseline (105 U/L) makes the grade a multiple of baseline. This draw is new on LIVER this month, and the subject is still on treatment.
- **101-006, liver values after treatment:** the Feb 10 follow-up draw had AST 4.60 × ULN and bilirubin 2.25 × ULN. It was 34 days after last dose, so the rules keep it off LIVER. The January 7 draw is listed.
- **Two isolated values driving severe grades:** both are final in our file with no comment code, but they look out of line with the draws around them.
  - 201-006: platelets were 22 on Feb 6 (grade 4) and 213 three days later.
  - 101-007: hemoglobin was 7.6 on Feb 10 (grade 3), between 11.2 and 12.0.

**If Alice compares with February**
- **103-004:** the grade 3 hyperkalemia is gone. The potassium of 6.8 was corrected to 3.9.
- **105-004:** the whole Feb 2 draw was withdrawn for a sample identification discrepancy, which removes a grade 1 lymphocyte finding.
- Her February grades are a good test of the program. Calcium may differ if she used rules v1.0.

**Please check with the site**
- **104-001:** the C1D1 draw is timed 13:40, after the 10:15 first dose. It therefore counts as on treatment, and baseline falls back to screening. There is no potassium baseline because the screening sample was hemolyzed. If the time is wrong, some baselines and first-reached dates change, but the worst grades do not.

The few places where the rules left me a choice are listed in the README. Alice should confirm she agrees with them.

I ran it on Python 3.13 with pandas 3.0 and openpyxl 3.1. Please try the March pair on your own setup first; the README gives the row counts to expect.

Best,
Sean

Files are in output/:
- wyn204201_labtox.py
- WYN204201_LABTOX_20260306.xlsx
- README.txt
