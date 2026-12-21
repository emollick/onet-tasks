# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MET-SOP-014\_rev6.docx

[Open the file](inputs/MET-SOP-014_rev6.docx) · Word document, 38 KB

#### 1. Scope

This procedure covers comparison calibration of temperature instruments from −80 °C to 250 °C with kit A (RP-204 with RO-31 on the bench or RO-36 in the field) and kit B (RP-198 with RO-33).

#### 2. Standards

Each probe goes to an accredited laboratory every 12 months. The customer tolerance on the probe is ±0.05 °C against the previous certificate.

When a probe returns, the certificate coefficients are keyed into the probe profile on every readout used with it. The readout measures resistance and shows temperature from the stored profile. The technician initials the work order when the profile is loaded.

#### 3. Taking readings

Use at least 250 mm immersion where the unit allows. Let the bath, block or chamber settle.

Record ten readings of reference and unit at 30 second spacing at each test point. The reference readings at a point must not spread more than 0.05 °C, highest to lowest. If they do, the point is not valid and is repeated.

The result at a point is the mean of the unit readings minus the mean of the reference readings.

#### 4. Acceptance

The expanded uncertainty (k=2) of the process, with the standard inside its own tolerance, is 0.06 °C on the bench and 0.12 °C in the field.

| Tolerance ÷ uncertainty | Acceptance limit            | Examples                |
|-------------------------|-----------------------------|-------------------------|
| 4 or more               | Tolerance                   | ±0.25 bench: limit 0.25 |
| Less than 4             | Tolerance minus uncertainty | ±0.30 field: limit 0.18 |

A unit is in tolerance when the error at every test point is within the acceptance limit. A point exactly on the limit passes.

Record as-found results before any adjustment. A unit that fails as found is adjusted, and as-left readings are taken at every point. A deviation is raised. A unit that passes may be adjusted at the technician's discretion. If nothing is adjusted the as-found result is also the as-left result.

#### 5. Ice-point checks

Check each probe in a crushed ice and water bath at the start of each working week, with its usual readout. Check RP-204 on RO-36 once a quarter. Log the resistance and the displayed temperature.

If the display is within ±0.15 °C of zero the kit may be used. Otherwise stop and tell the supervisor.

The R0 value in a readout profile may be re-zeroed to the ice-point resistance between certificates. Note it in the log.

#### 6. Register

Enter the worst as-found and as-left error for each job with the test point where it occurred. Readings stay in the readout memory and are exported on request.

#### 7. Standard found out of tolerance

Metrology reviews every calibration done with the standard since it was last known to be good, and gives Quality Assurance the result for each. Quality Assurance decides on product. The reviewer is someone who did not do the calibration review. For this procedure that is Walter Morris.

A certificate result that no longer stands is amended, not overwritten.

#### 8. Revision history

Rev 6, 2024-09-03: ice-point limit widened from ±0.05 to ±0.15 °C after repeated stops for poor baths. Quarterly check of RO-36 added.

Rev 5, 2022-02-14: acceptance limits for low uncertainty ratios.

## RO-31\_readings\_export.csv

[Open the file](inputs/RO-31_readings_export.csv) · CSV table, 112 KB

| # RO-31 stored readings | channel 1 = RP-204 (profile RP-204) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # exported 2026-12-09 14:12 by EHart |   |   |   |   |   |   |   |
| # unit under test readings keyed or logged by technician |   |   |   |   |   |   |   |
| job | phase | nominal\_C | n | timestamp | ch1\_ohm | ch1\_degC | unit\_degC |
| TC-25-0313 | AF | 100.0 | 1 | 2025-12-16 09:01:00 | 139.2810 | 99.987 | 100.03 |
| TC-25-0313 | AF | 100.0 | 2 | 2025-12-16 09:01:30 | 139.2814 | 99.988 | 100.02 |
| TC-25-0313 | AF | 100.0 | 3 | 2025-12-16 09:02:00 | 139.2796 | 99.984 | 100.02 |
| TC-25-0313 | AF | 100.0 | 4 | 2025-12-16 09:02:30 | 139.2804 | 99.986 | 100.02 |
| TC-25-0313 | AF | 100.0 | 5 | 2025-12-16 09:03:00 | 139.2818 | 99.989 | 100.02 |
| TC-25-0313 | AF | 100.0 | 6 | 2025-12-16 09:03:30 | 139.2824 | 99.991 | 100.01 |
| TC-25-0313 | AF | 100.0 | 7 | 2025-12-16 09:04:00 | 139.2782 | 99.980 | 100.01 |
| TC-25-0313 | AF | 100.0 | 8 | 2025-12-16 09:04:30 | 139.2808 | 99.987 | 100.02 |
| TC-25-0313 | AF | 100.0 | 9 | 2025-12-16 09:05:00 | 139.2828 | 99.992 | 100.02 |
| TC-25-0313 | AF | 100.0 | 10 | 2025-12-16 09:05:30 | 139.2839 | 99.995 | 100.03 |
| TC-25-0313 | AF | 121.1 | 1 | 2025-12-16 09:47:00 | 147.4209 | 121.100 | 121.14 |
| TC-25-0313 | AF | 121.1 | 2 | 2025-12-16 09:47:30 | 147.4210 | 121.100 | 121.14 |
| TC-25-0313 | AF | 121.1 | 3 | 2025-12-16 09:48:00 | 147.4213 | 121.101 | 121.14 |
| TC-25-0313 | AF | 121.1 | 4 | 2025-12-16 09:48:30 | 147.4207 | 121.099 | 121.14 |
| TC-25-0313 | AF | 121.1 | 5 | 2025-12-16 09:49:00 | 147.4209 | 121.100 | 121.14 |
| TC-25-0313 | AF | 121.1 | 6 | 2025-12-16 09:49:30 | 147.4197 | 121.096 | 121.14 |
| TC-25-0313 | AF | 121.1 | 7 | 2025-12-16 09:50:00 | 147.4207 | 121.099 | 121.13 |
| TC-25-0313 | AF | 121.1 | 8 | 2025-12-16 09:50:30 | 147.4218 | 121.102 | 121.14 |
| TC-25-0313 | AF | 121.1 | 9 | 2025-12-16 09:51:00 | 147.4217 | 121.102 | 121.15 |
| TC-25-0313 | AF | 121.1 | 10 | 2025-12-16 09:51:30 | 147.4203 | 121.098 | 121.14 |
| TC-25-0313 | AF | 134.0 | 1 | 2025-12-16 10:36:00 | 152.3513 | 133.954 | 134.01 |
| TC-25-0313 | AF | 134.0 | 2 | 2025-12-16 10:36:30 | 152.3524 | 133.957 | 133.99 |
| TC-25-0313 | AF | 134.0 | 3 | 2025-12-16 10:37:00 | 152.3518 | 133.955 | 134.00 |
| TC-25-0313 | AF | 134.0 | 4 | 2025-12-16 10:37:30 | 152.3532 | 133.959 | 134.00 |
| TC-25-0313 | AF | 134.0 | 5 | 2025-12-16 10:38:00 | 152.3525 | 133.957 | 133.99 |
| TC-25-0313 | AF | 134.0 | 6 | 2025-12-16 10:38:30 | 152.3522 | 133.956 | 133.99 |
| TC-25-0313 | AF | 134.0 | 7 | 2025-12-16 10:39:00 | 152.3506 | 133.952 | 133.99 |
| TC-25-0313 | AF | 134.0 | 8 | 2025-12-16 10:39:30 | 152.3523 | 133.956 | 133.99 |
| TC-25-0313 | AF | 134.0 | 9 | 2025-12-16 10:40:00 | 152.3521 | 133.956 | 133.98 |
| TC-25-0313 | AF | 134.0 | 10 | 2025-12-16 10:40:30 | 152.3543 | 133.961 | 133.99 |
| TC-25-0314 | AF | 2.0 | 1 | 2025-12-17 09:05:00 | 100.8232 | 2.012 | 2.08 |
| TC-25-0314 | AF | 2.0 | 2 | 2025-12-17 09:05:30 | 100.8197 | 2.004 | 2.07 |
| TC-25-0314 | AF | 2.0 | 3 | 2025-12-17 09:06:00 | 100.8246 | 2.016 | 2.09 |
| TC-25-0314 | AF | 2.0 | 4 | 2025-12-17 09:06:30 | 100.8248 | 2.016 | 2.09 |
| TC-25-0314 | AF | 2.0 | 5 | 2025-12-17 09:07:00 | 100.8259 | 2.019 | 2.10 |
| TC-25-0314 | AF | 2.0 | 6 | 2025-12-17 09:07:30 | 100.8222 | 2.010 | 2.08 |
| TC-25-0314 | AF | 2.0 | 7 | 2025-12-17 09:08:00 | 100.8232 | 2.012 | 2.09 |
| TC-25-0314 | AF | 2.0 | 8 | 2025-12-17 09:08:30 | 100.8247 | 2.016 | 2.10 |
| TC-25-0314 | AF | 2.0 | 9 | 2025-12-17 09:09:00 | 100.8245 | 2.016 | 2.09 |
| TC-25-0314 | AF | 2.0 | 10 | 2025-12-17 09:09:30 | 100.8247 | 2.016 | 2.08 |
| TC-25-0314 | AF | 5.0 | 1 | 2025-12-17 09:48:00 | 102.0124 | 5.000 | 5.08 |
| TC-25-0314 | AF | 5.0 | 2 | 2025-12-17 09:48:30 | 102.0134 | 5.002 | 5.08 |
| TC-25-0314 | AF | 5.0 | 3 | 2025-12-17 09:49:00 | 102.0137 | 5.003 | 5.09 |
| TC-25-0314 | AF | 5.0 | 4 | 2025-12-17 09:49:30 | 102.0123 | 4.999 | 5.07 |
| TC-25-0314 | AF | 5.0 | 5 | 2025-12-17 09:50:00 | 102.0101 | 4.994 | 5.07 |
| TC-25-0314 | AF | 5.0 | 6 | 2025-12-17 09:50:30 | 102.0123 | 4.999 | 5.08 |
| TC-25-0314 | AF | 5.0 | 7 | 2025-12-17 09:51:00 | 102.0122 | 4.999 | 5.08 |
| TC-25-0314 | AF | 5.0 | 8 | 2025-12-17 09:51:30 | 102.0124 | 5.000 | 5.08 |
| TC-25-0314 | AF | 5.0 | 9 | 2025-12-17 09:52:00 | 102.0116 | 4.998 | 5.08 |
| TC-25-0314 | AF | 5.0 | 10 | 2025-12-17 09:52:30 | 102.0081 | 4.989 | 5.07 |
| TC-25-0314 | AF | 8.0 | 1 | 2025-12-17 10:31:00 | 103.2174 | 8.029 | 8.08 |
| TC-25-0314 | AF | 8.0 | 2 | 2025-12-17 10:31:30 | 103.2182 | 8.031 | 8.10 |
| TC-25-0314 | AF | 8.0 | 3 | 2025-12-17 10:32:00 | 103.2152 | 8.024 | 8.08 |
| TC-25-0314 | AF | 8.0 | 4 | 2025-12-17 10:32:30 | 103.2148 | 8.023 | 8.09 |
| TC-25-0314 | AF | 8.0 | 5 | 2025-12-17 10:33:00 | 103.2170 | 8.028 | 8.10 |
| TC-25-0314 | AF | 8.0 | 6 | 2025-12-17 10:33:30 | 103.2173 | 8.029 | 8.09 |

… (1,714 more rows in the original file)

## RO-36\_readings\_export.csv

[Open the file](inputs/RO-36_readings_export.csv) · CSV table, 52 KB

| # RO-36 stored readings | channel 1 = RP-204 (profile RP-204) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # exported 2026-12-09 14:31 by EHart |   |   |   |   |   |   |   |
| # unit under test readings keyed or logged by technician |   |   |   |   |   |   |   |
| job | phase | nominal\_C | n | timestamp | ch1\_ohm | ch1\_degC | unit\_degC |
| TC-25-0312 | AF | -80.0 | 1 | 2025-12-10 08:00:00 | 67.7855 | -79.905 | -80.27 |
| TC-25-0312 | AF | -80.0 | 2 | 2025-12-10 08:00:30 | 67.7865 | -79.902 | -80.25 |
| TC-25-0312 | AF | -80.0 | 3 | 2025-12-10 08:01:00 | 67.7837 | -79.909 | -80.26 |
| TC-25-0312 | AF | -80.0 | 4 | 2025-12-10 08:01:30 | 67.7881 | -79.898 | -80.25 |
| TC-25-0312 | AF | -80.0 | 5 | 2025-12-10 08:02:00 | 67.7873 | -79.900 | -80.25 |
| TC-25-0312 | AF | -80.0 | 6 | 2025-12-10 08:02:30 | 67.7855 | -79.905 | -80.25 |
| TC-25-0312 | AF | -80.0 | 7 | 2025-12-10 08:03:00 | 67.7855 | -79.905 | -80.25 |
| TC-25-0312 | AF | -80.0 | 8 | 2025-12-10 08:03:30 | 67.7835 | -79.910 | -80.27 |
| TC-25-0312 | AF | -80.0 | 9 | 2025-12-10 08:04:00 | 67.7827 | -79.912 | -80.26 |
| TC-25-0312 | AF | -80.0 | 10 | 2025-12-10 08:04:30 | 67.7838 | -79.909 | -80.25 |
| TC-26-0002 | AF | 5.0 | 1 | 2026-01-07 08:25:00 | 101.9829 | 4.925 | 5.05 |
| TC-26-0002 | AF | 5.0 | 2 | 2026-01-07 08:25:30 | 101.9799 | 4.918 | 5.05 |
| TC-26-0002 | AF | 5.0 | 3 | 2026-01-07 08:26:00 | 101.9799 | 4.918 | 5.04 |
| TC-26-0002 | AF | 5.0 | 4 | 2026-01-07 08:26:30 | 101.9820 | 4.923 | 5.04 |
| TC-26-0002 | AF | 5.0 | 5 | 2026-01-07 08:27:00 | 101.9786 | 4.915 | 5.03 |
| TC-26-0002 | AF | 5.0 | 6 | 2026-01-07 08:27:30 | 101.9812 | 4.921 | 5.04 |
| TC-26-0002 | AF | 5.0 | 7 | 2026-01-07 08:28:00 | 101.9801 | 4.918 | 5.04 |
| TC-26-0002 | AF | 5.0 | 8 | 2026-01-07 08:28:30 | 101.9826 | 4.925 | 5.05 |
| TC-26-0002 | AF | 5.0 | 9 | 2026-01-07 08:29:00 | 101.9821 | 4.923 | 5.04 |
| TC-26-0002 | AF | 5.0 | 10 | 2026-01-07 08:29:30 | 101.9847 | 4.930 | 5.04 |
| TC-26-0005 | AF | 121.1 | 1 | 2026-01-14 08:30:00 | 147.4120 | 120.974 | 120.76 |
| TC-26-0005 | AF | 121.1 | 2 | 2026-01-14 08:30:30 | 147.4093 | 120.967 | 120.76 |
| TC-26-0005 | AF | 121.1 | 3 | 2026-01-14 08:31:00 | 147.4096 | 120.967 | 120.75 |
| TC-26-0005 | AF | 121.1 | 4 | 2026-01-14 08:31:30 | 147.4115 | 120.972 | 120.74 |
| TC-26-0005 | AF | 121.1 | 5 | 2026-01-14 08:32:00 | 147.4073 | 120.961 | 120.74 |
| TC-26-0005 | AF | 121.1 | 6 | 2026-01-14 08:32:30 | 147.4085 | 120.964 | 120.74 |
| TC-26-0005 | AF | 121.1 | 7 | 2026-01-14 08:33:00 | 147.4076 | 120.962 | 120.73 |
| TC-26-0005 | AF | 121.1 | 8 | 2026-01-14 08:33:30 | 147.4104 | 120.969 | 120.75 |
| TC-26-0005 | AF | 121.1 | 9 | 2026-01-14 08:34:00 | 147.4081 | 120.963 | 120.75 |
| TC-26-0005 | AF | 121.1 | 10 | 2026-01-14 08:34:30 | 147.4065 | 120.959 | 120.74 |
| TC-26-0005 | AF | 134.0 | 1 | 2026-01-14 09:10:00 | 152.3598 | 133.849 | 133.65 |
| TC-26-0005 | AF | 134.0 | 2 | 2026-01-14 09:10:30 | 152.3584 | 133.846 | 133.65 |
| TC-26-0005 | AF | 134.0 | 3 | 2026-01-14 09:11:00 | 152.3595 | 133.849 | 133.65 |
| TC-26-0005 | AF | 134.0 | 4 | 2026-01-14 09:11:30 | 152.3608 | 133.852 | 133.64 |
| TC-26-0005 | AF | 134.0 | 5 | 2026-01-14 09:12:00 | 152.3588 | 133.847 | 133.65 |
| TC-26-0005 | AF | 134.0 | 6 | 2026-01-14 09:12:30 | 152.3570 | 133.842 | 133.64 |
| TC-26-0005 | AF | 134.0 | 7 | 2026-01-14 09:13:00 | 152.3588 | 133.847 | 133.65 |
| TC-26-0005 | AF | 134.0 | 8 | 2026-01-14 09:13:30 | 152.3583 | 133.846 | 133.64 |
| TC-26-0005 | AF | 134.0 | 9 | 2026-01-14 09:14:00 | 152.3596 | 133.849 | 133.64 |
| TC-26-0005 | AF | 134.0 | 10 | 2026-01-14 09:14:30 | 152.3574 | 133.843 | 133.64 |
| TC-26-0010 | AF | 170.0 | 1 | 2026-01-27 08:37:00 | 166.1157 | 169.903 | 170.60 |
| TC-26-0010 | AF | 170.0 | 2 | 2026-01-27 08:37:30 | 166.1171 | 169.907 | 170.60 |
| TC-26-0010 | AF | 170.0 | 3 | 2026-01-27 08:38:00 | 166.1145 | 169.900 | 170.58 |
| TC-26-0010 | AF | 170.0 | 4 | 2026-01-27 08:38:30 | 166.1151 | 169.902 | 170.59 |
| TC-26-0010 | AF | 170.0 | 5 | 2026-01-27 08:39:00 | 166.1131 | 169.897 | 170.59 |
| TC-26-0010 | AF | 170.0 | 6 | 2026-01-27 08:39:30 | 166.1156 | 169.903 | 170.59 |
| TC-26-0010 | AF | 170.0 | 7 | 2026-01-27 08:40:00 | 166.1122 | 169.894 | 170.58 |
| TC-26-0010 | AF | 170.0 | 8 | 2026-01-27 08:40:30 | 166.1132 | 169.897 | 170.59 |
| TC-26-0010 | AF | 170.0 | 9 | 2026-01-27 08:41:00 | 166.1155 | 169.903 | 170.60 |
| TC-26-0010 | AF | 170.0 | 10 | 2026-01-27 08:41:30 | 166.1144 | 169.900 | 170.59 |
| TC-26-0010 | AF | 250.0 | 1 | 2026-01-27 09:15:00 | 196.0319 | 249.665 | 250.83 |
| TC-26-0010 | AF | 250.0 | 2 | 2026-01-27 09:15:30 | 196.0349 | 249.673 | 250.83 |
| TC-26-0010 | AF | 250.0 | 3 | 2026-01-27 09:16:00 | 196.0324 | 249.667 | 250.82 |
| TC-26-0010 | AF | 250.0 | 4 | 2026-01-27 09:16:30 | 196.0335 | 249.670 | 250.82 |
| TC-26-0010 | AF | 250.0 | 5 | 2026-01-27 09:17:00 | 196.0331 | 249.668 | 250.82 |
| TC-26-0010 | AF | 250.0 | 6 | 2026-01-27 09:17:30 | 196.0320 | 249.665 | 250.81 |

… (754 more rows in the original file)

## RP-204\_certificate\_2025.pdf

[Open the file](inputs/RP-204_certificate_2025.pdf) · PDF, 36 KB

```
Patapsco Metrology Services, Elkridge, Maryland   Certificate PMS-25-11874
Page 1
Patapsco Metrology Services
Certificate of Calibration
Certificate
PMS-25-11874
Customer
Langdon Institute for Vaccines and Biologics, Metrology, Washington, DC
Item
Platinum resistance thermometer, 100 ohm, secondary reference
Customer ID
RP-204
Serial
5628-1147
Received
2025-11-24
Calibrated
2025-12-02
Issued
2025-12-03
Method
Comparison in stirred baths and dry block to SPRT, 1 mA, four-wire. 300 mm immersion
As found and as left (no adjustment)
Tolerance ±0.05 °C against prior certificate, as requested by customer.
Nominal (°C)
Actual (°C)
Measured (ohm)
Error, prior coefficients (°C)
U, k=2 (°C)
Status
-80
-79.991
67.7327
+0.003
0.015
In
-40
-40.040
83.9690
+0.005
0.012
In
0
0.000
100.0211
+0.002
0.008
In
37
37.020
114.6937
+0.004
0.010
In
100
99.989
139.2814
+0.002
0.012
In
121
120.956
147.3657
+0.003
0.014
In
200
200.028
177.3895
+0.000
0.020
In
250
250.004
195.9883
+0.000
0.025
In
Coefficients
R(t) = R0 [1 + A t + B t² + C (t − 100) t³]. The C term applies below 0 °C only.
R0 (ohm)
A (1/C)
B (1/C²)
C (1/C⁴), below 0 C only
100.0215
3.98412E-03
-5.8527E-07
-4.10E-12
Fit check
Nominal (°C)
Actual (°C)
Measured (ohm)
Residual (°C)
U, k=2 (°C)
-80
-79.991
67.7327
-0.000
0.015
-40
-40.040
83.9690
+0.002
0.012
0
0.000
100.0211
-0.001
0.008
37
37.020
114.6937
+0.001
0.010
100
99.989
139.2814
-0.001
0.012
121
120.956
147.3657
+0.000
0.014
200
200.028
177.3895
-0.001
0.020
250
250.004
195.9883
-0.001
0.025
Remarks
Sheath straight, no visible damage. R at 0 °C before the run 100.0213 ohm, after the run 100.0215 ohm.
Approved: Nicole McCoy, Technical Manager
```

## RP-204\_certificate\_2026.pdf

[Open the file](inputs/RP-204_certificate_2026.pdf) · PDF, 38 KB

```
--- page 1 of 2 ---
Patapsco Metrology Services, Elkridge, Maryland   Certificate PMS-26-12093
Page 1
Patapsco Metrology Services
Certificate of Calibration
Certificate
PMS-26-12093
Customer
Langdon Institute for Vaccines and Biologics, Metrology, Washington, DC
Item
Platinum resistance thermometer, 100 ohm, secondary reference
Customer ID
RP-204
Serial
5628-1147
Received
2026-11-25
Calibrated
2026-11-30 (as found), 2026-12-04 (as left)
Issued
2026-12-08
Method
Comparison in stirred baths and dry block to SPRT, 1 mA, four-wire. 300 mm immersion
As found
Tolerance ±0.05 °C against certificate PMS-25-11874, as requested by customer. Error = temperature computed from
measured resistance with the PMS-25-11874 coefficients, minus actual temperature.
Nominal (°C)
Actual (°C)
Measured (ohm)
Error, prior coefficients (°C)
U, k=2 (°C)
Status
-80
-79.995
67.7685
+0.090
0.015
OUT
-40
-40.022
84.0195
+0.109
0.012
OUT
0
0.000
100.0729
+0.129
0.008
OUT
37
37.019
114.7518
+0.149
0.010
OUT
100
100.015
139.3617
+0.181
0.012
OUT
121
121.018
147.4648
+0.195
0.014
OUT
200
200.017
177.4731
+0.233
0.020
OUT
250
249.993
196.0809
+0.260
0.025
OUT
Work done
Annealed 4 h at 250 °C (probe maximum) and slow cooled, at customer request.
Resistance at 0 °C through the visit
Date
Stage
R at 0 °C (ohm)
2026-11-30
As received
100.0733
2026-12-02
After anneal
100.0561
2026-12-03
Mid run, after 121 °C
100.0579
2026-12-04
End of run, after 250 °C
100.0598
As left
Nominal (°C)
Actual (°C)
Measured (ohm)
Residual (°C)
U, k=2 (°C)
-80
-80.002
67.7554
-0.000
0.015
-40
-40.018
84.0106
+0.002
0.012
0
0.000
100.0600
+0.000
0.008
37
36.974
114.7187
-0.001
0.010
100
99.969
139.3247
-0.002
0.012
121
121.010
147.4409
-0.001
0.014
200
199.978
177.4361
-0.001
0.020
250
249.987
196.0540
+0.001
0.025

--- page 2 of 2 ---
Patapsco Metrology Services, Elkridge, Maryland   Certificate PMS-26-12093
Page 2
Coefficients, as left
R(t) = R0 [1 + A t + B t² + C (t − 100) t³]. The C term applies below 0 °C only.
R0 (ohm)
A (1/C)
B (1/C²)
C (1/C⁴), below 0 C only
100.0598
3.98397E-03
-5.8527E-07
-4.10E-12
Remarks
Shallow flat on sheath about 60 mm from tip. Insulation resistance at 250 °C over 100 Mohm. As-left coefficients are
computed from the end-of-run resistance at 0 °C. Uncertainties do not include stability after the calibration. No opinion is
given on fitness for use.
Approved: Nicole McCoy, Technical Manager
```

## field\_kit\_signout\_2026.pdf

[Open the file](inputs/field_kit_signout_2026.pdf) · PDF, 53 KB

```
--- page 1 of 2 ---
Field kit sign-out: RP-204 with RO-36
Metrology, Building 1 room B12. Bench work with RO-31 does not need signing out.
Out
Time
Taken by
Going to
Back
Remarks
2025-12-10
07:54
EH
Freezer hall FZ-01
14:47
2026-01-07
07:43
EH
Cold rooms CR-01
11:33
2026-01-14
07:45
EH
Autoclaves AC-01
13:07
2026-01-27
07:46
JN
Ovens DH-01
15:41
2026-01-29
07:39
BW
Freezer hall FZ-02
16:38
2026-02-04
07:54
EH
Ovens DH-02
13:39
2026-02-11
07:57
EH
Autoclaves AC-02
14:26
2026-02-12
07:43
EH
Incubators IN-01
13:14
2026-02-18
07:51
RW
Ovens DH-03
13:55
2026-02-19
07:45
BW
Lyo LY-01
14:50
2026-02-25
07:40
JN
Ovens DH-05
11:05
Battery low on readout
2026-03-04
07:37
BW
Cold rooms CR-04
13:18
2026-03-11
07:37
JN
Autoclaves AC-03
11:28
2026-03-18
07:52
RW
Ovens DH-06
11:16
2026-03-19
07:41
RW
Incubators IN-03
13:23
2026-03-25
07:55
RW
Autoclaves AC-04
11:46
2026-03-26
07:49
JN
Freezer hall FZ-04
13:23
2026-04-08
07:58
EH
Autoclaves AC-05
14:44
2026-04-14
07:47
JN
Freezer hall FZ-03
15:43
Case went off the cart on the G dock ramp. Probe
looks fine, lid latch bent
2026-04-16
07:54
RW
Incubators IN-07
12:50
2026-04-23
07:44
EH
Cold rooms CR-03
11:08
2026-05-14
07:41
RW
Freezer hall FZ-06
17:40
Freezer hall then helped BW with a block at 250
2026-05-15
07:36
RW
Autoclaves AC-06
15:42
2026-06-04
07:54
EH
Ovens DH-04
14:21
Probe pulled hot, left in rack to cool
2026-06-09
07:58
BW
Freezer hall FZ-05
15:58
2026-06-11
07:35
RW
Autoclaves AC-08
12:11
2026-06-18
07:37
BW
Cold rooms CR-06
15:34
2026-06-25
07:41
EH
Incubators IN-04
11:56
2026-07-09
07:49
BW
Cold rooms CR-07
14:32
2026-07-16
07:53
EH
Incubators IN-08
15:28
2026-07-22
07:52
RW
Autoclaves AC-07
14:18
2026-07-28
07:43
EH
Lyo LY-03
15:06
2026-07-30
07:55
JN
Ovens DH-07
13:38
2026-08-05
07:36
JN
Cold rooms CR-05
11:54
2026-08-13
07:48
EH
Freezer hall FZ-07
11:43
2026-08-26
07:55
RW
Autoclaves AC-09
11:43
Readout strap missing
2026-09-03
07:49
RW
Freezer hall FZ-08
11:01
2026-09-09
07:45
JN
Cold rooms CR-02
14:58
2026-09-10
07:45
RW
Incubators IN-02
12:28
2026-09-23
07:52
BW
Lyo LY-02
11:57
Lyo 2 slow, came back for lunch
2026-10-07
07:41
BW
Autoclaves AC-10
15:51

--- page 2 of 2 ---
Out
Time
Taken by
Going to
Back
Remarks
2026-10-08
07:52
JN
Incubators IN-05
16:03
2026-10-15
07:56
BW
Ovens DH-08
13:04
New case
2026-10-21
07:50
BW
Cold rooms CR-08
15:31
2026-10-22
07:36
EH
Freezer hall FZ-09
14:29
2026-11-05
07:36
RW
Incubators IN-06
12:25
2026-11-12
07:46
RW
Cold rooms CR-09
12:03
2026-11-19
07:47
BW
Freezer hall FZ-10
16:41
```

## ice\_point\_log.xlsx

[Open the file](inputs/ice_point_log.xlsx) · Excel workbook, 10 KB

**Sheet: Ice point**

| Ice-point checks - working temperature standards |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Per MET-SOP-014 s.5. Limit +/-0.15 deg C displayed. |   |   |   |   |   |   |   |   |
| Date | Time | Probe | Readout | Resistance (ohm) | Displayed (deg C) | Result | Tech | Notes |
| 2025-12-08 | 07:45 | RP-204 | RO-31 | 100.024 | 0.007 | OK | BW |   |
| 2025-12-08 | 08:11 | RP-198 | RO-33 | 100.012 | 0.004 | OK | BW |   |
| 2025-12-15 | 07:42 | RP-204 | RO-31 | 100.019 | -0.005 | OK | RW |   |
| 2025-12-15 | 08:06 | RP-198 | RO-33 | 100.007 | -0.008 | OK | RW |   |
| 2025-12-22 | 07:52 | RP-204 | RO-31 | 100.019 | -0.006 | OK | BW |   |
| 2025-12-22 | 08:01 | RP-198 | RO-33 | 100.008 | -0.005 | OK | BW |   |
| 2026-01-05 | 07:50 | RP-204 | RO-31 | 100.024 | 0.007 | OK | RW |   |
| 2026-01-05 | 08:13 | RP-198 | RO-33 | 100.01 | -0.001 | OK | RW |   |
| 2026-01-05 | 08:52 | RP-204 | RO-36 | 100.021 | -0.001 | OK | RW | quarterly portable check |
| 2026-01-12 | 07:43 | RP-204 | RO-31 | 100.021 | -0.001 | OK | JN |   |
| 2026-01-12 | 08:18 | RP-198 | RO-33 | 100.01 | -0.002 | OK | JN |   |
| 2026-01-20 | 07:54 | RP-204 | RO-31 | 100.024 | 0.006 | OK | JN |   |
| 2026-01-20 | 08:13 | RP-198 | RO-33 | 100.013 | 0.006 | OK | JN |   |
| 2026-01-26 | 07:58 | RP-204 | RO-31 | 100.02 | -0.004 | OK | BW |   |
| 2026-01-26 | 08:13 | RP-198 | RO-33 | 100.008 | -0.005 | OK | BW |   |
| 2026-02-02 | 07:58 | RP-204 | RO-31 | 100.021 | -0.002 | OK | EH |   |
| 2026-02-02 | 08:13 | RP-198 | RO-33 | 100.011 | 0.002 | OK | EH |   |
| 2026-02-09 | 07:46 | RP-204 | RO-31 | 100.021 | -0.001 | OK | EH |   |
| 2026-02-09 | 08:15 | RP-198 | RO-33 | 100.009 | -0.004 | OK | EH |   |
| 2026-02-17 | 07:48 | RP-204 | RO-31 | 100.022 | 0.002 | OK | RW |   |
| 2026-02-17 | 08:10 | RP-198 | RO-33 | 100.007 | -0.008 | OK | RW |   |
| 2026-02-23 | 07:37 | RP-204 | RO-31 | 100.026 | 0.012 | OK | BW |   |
| 2026-02-23 | 08:06 | RP-198 | RO-33 | 100.01 | -0.001 | OK | BW |   |
| 2026-03-02 | 07:36 | RP-204 | RO-31 | 100.025 | 0.009 | OK | BW |   |
| 2026-03-02 | 08:17 | RP-198 | RO-33 | 100.01 | -0.001 | OK | BW |   |
| 2026-03-09 | 07:54 | RP-204 | RO-31 | 100.02 | -0.003 | OK | BW |   |
| 2026-03-09 | 08:08 | RP-198 | RO-33 | 100.01 | 0 | OK | BW |   |
| 2026-03-16 | 07:30 | RP-204 | RO-31 | 100.022 | 0.002 | OK | EH |   |
| 2026-03-16 | 08:15 | RP-198 | RO-33 | 100.01 | -0.001 | OK | EH |   |
| 2026-03-23 | 07:47 | RP-204 | RO-31 | 100.021 | -0.001 | OK | JN |   |
| 2026-03-23 | 08:15 | RP-198 | RO-33 | 100.012 | 0.004 | OK | JN |   |
| 2026-03-30 | 07:57 | RP-204 | RO-31 | 100.025 | 0.009 | OK | RW |   |
| 2026-03-30 | 08:08 | RP-198 | RO-33 | 100.011 | 0.003 | OK | RW |   |
| 2026-04-06 | 07:49 | RP-204 | RO-31 | 100.02 | -0.003 | OK | EH |   |
| 2026-04-06 | 08:14 | RP-198 | RO-33 | 100.012 | 0.004 | OK | EH |   |
| 2026-04-06 | 08:36 | RP-204 | RO-36 | 100.021 | -0.001 | OK | EH | quarterly portable check |
| 2026-04-13 | 07:51 | RP-204 | RO-31 | 100.024 | 0.005 | OK | JN |   |
| 2026-04-13 | 08:17 | RP-198 | RO-33 | 100.013 | 0.006 | OK | JN |   |
| 2026-04-20 | 07:54 | RP-204 | RO-31 | 100.05 | 0.072 | OK | RW | ice machine down, thin bath |
| 2026-04-20 | 08:09 | RP-198 | RO-33 | 100.04 | 0.074 | OK | RW | ice machine down, thin bath |
| 2026-04-27 | 07:54 | RP-204 | RO-31 | 100.047 | 0.065 | OK | JN | still bagged ice, not much of it |
| 2026-04-27 | 08:09 | RP-198 | RO-33 | 100.035 | 0.063 | OK | JN | still bagged ice, not much of it |
| 2026-05-04 | 07:50 | RP-204 | RO-31 | 100.021 | -0.002 | OK | RW | ice machine back |
| 2026-05-04 | 08:22 | RP-198 | RO-33 | 100.011 | 0.003 | OK | RW | ice machine back |
| 2026-05-11 | 07:40 | RP-204 | RO-31 | 100.024 | 0.006 | OK | BW |   |
| 2026-05-11 | 08:02 | RP-198 | RO-33 | 100.014 | 0.009 | OK | BW |   |
| 2026-05-18 | 07:50 | RP-204 | RO-31 | 100.06 | 0.096 | OK | EH |   |
| 2026-05-18 | 08:21 | RP-198 | RO-33 | 100.009 | -0.003 | OK | EH |   |
| 2026-05-26 | 07:47 | RP-204 | RO-31 | 100.059 | 0.094 | OK | RW |   |
| 2026-05-26 | 08:22 | RP-198 | RO-33 | 100.01 | 0 | OK | RW |   |
| 2026-06-01 | 07:53 | RP-204 | RO-31 | 100.062 | 0.102 | OK | RW |   |
| 2026-06-01 | 08:02 | RP-198 | RO-33 | 100.011 | 0.002 | OK | RW |   |
| 2026-06-08 | 07:39 | RP-204 | RO-31 | 100.063 | 0.103 | OK | JN |   |
| 2026-06-08 | 08:10 | RP-198 | RO-33 | 100.012 | 0.004 | OK | JN |   |
| 2026-06-15 | 07:31 | RP-204 | RO-31 | 100.063 | 0.105 | OK | JN |   |
| 2026-06-15 | 08:20 | RP-198 | RO-33 | 100.01 | 0.001 | OK | JN |   |
| 2026-06-22 | 07:44 | RP-204 | RO-31 | 100.06 | 0.096 | OK | RW |   |

… (49 more rows in the original file)

## temperature\_assets\_and\_standards.xlsx

[Open the file](inputs/temperature_assets_and_standards.xlsx) · Excel workbook, 15 KB

**Sheet: Assets**

| Temperature asset list |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Extract 9 Dec 2026. Tolerance in deg C either side. "Prior cal" is the calibration before the first entry in the current register; all prior cals were in tolerance. |   |   |   |   |   |   |   |   |   |   |
| Asset | Description | Location | Used for | Owner | Test points (deg C) | Tolerance +/- | Cal done | Interval (months) | Prior cal | Status |
| AC-01 | Steam autoclave, chamber drain sensor and display | Bldg 2 | Media fill vessels, 121.1 C and 134 C cycles | Manufacturing | 121.1, 134 | 0.5 | Field | 12 | 2025-01-10 | In service |
| AC-02 | Steam autoclave, chamber drain sensor and display | Bldg 1 | Lab glassware, 121.1 C and 134 C cycles | Quality Control | 121.1, 134 | 0.5 | Field | 12 | 2025-02-19 | In service |
| AC-03 | Steam autoclave, chamber drain sensor and display | Bldg 2 | Filter housings, porous loads, 121.1 C and 134 C cycles | Manufacturing | 121.1, 134 | 0.5 | Field | 12 | 2025-03-06 | In service |
| AC-04 | Steam autoclave, chamber drain sensor and display | Bldg 2 | Equipment and change parts, hard goods, 121.1 C and 134 C cycles | Manufacturing | 121.1, 134 | 0.5 | Field | 12 | 2025-04-01 | In service |
| AC-05 | Steam autoclave, chamber drain sensor and display | Bldg 2 | Stoppers, 121.1 C and 134 C cycles | Manufacturing | 121.1, 134 | 0.5 | Field | 12 | 2025-04-21 | In service |
| AC-06 | Steam autoclave, chamber drain sensor and display | Bldg 2 | Buffer bottles, liquid loads, 121.1 C and 134 C cycles | Manufacturing | 121.1, 134 | 0.5 | Field | 12 | 2025-05-12 | In service |
| AC-07 | Steam autoclave, chamber drain sensor and display | Bldg 2 | Filling machine parts, 121.1 C and 134 C cycles | Manufacturing | 121.1, 134 | 0.5 | Field | 12 | 2025-07-18 | In service |
| AC-08 | Steam autoclave, chamber drain sensor and display | Bldg 1 | Lab glassware, 121.1 C and 134 C cycles | Quality Control | 121.1, 134 | 0.5 | Field | 12 | 2025-06-16 | In service |
| AC-09 | Steam autoclave, chamber drain sensor and display | Bldg 1 | Waste decontamination, 121.1 C and 134 C cycles | Quality Control | 121.1, 134 | 0.5 | Field | 12 | 2025-09-09 | In service |
| AC-10 | Steam autoclave, chamber drain sensor and display | Bldg 2 | Gowns and textiles, 121.1 C and 134 C cycles | Manufacturing | 121.1, 134 | 0.5 | Field | 12 | 2025-10-22 | In service |
| CR-01 | Walk-in cold room, control and monitoring sensor | Bldg 3 | Raw materials | Warehouse | 5 | 0.5 | Field | 12 | 2025-01-17 | In service |
| CR-02 | Walk-in cold room, control and monitoring sensor | Bldg 3 | LV-12 filled vials (aluminum hydroxide adjuvant), finished goods | Warehouse | 5 | 0.5 | Field | 12 | 2025-09-10 | In service |
| CR-03 | Walk-in cold room, control and monitoring sensor | Bldg 4 | Buffers and media | Warehouse | 5 | 0.5 | Field | 12 | 2025-05-02 | In service |
| CR-04 | Walk-in cold room, control and monitoring sensor | Bldg 4 | Labels and empty kit components | Warehouse | 5 | 0.5 | Field | 12 | 2025-03-13 | In service |
| CR-05 | Walk-in cold room, control and monitoring sensor | Bldg 3 | QC retains | Warehouse | 5 | 0.5 | Field | 12 | 2025-08-20 | In service |
| CR-06 | Walk-in cold room, control and monitoring sensor | Bldg 4 | Buffers and media | Warehouse | 5 | 0.5 | Field | 12 | 2025-06-20 | In service |
| CR-07 | Walk-in cold room, control and monitoring sensor | Bldg 4 | Returned goods quarantine | Warehouse | 5 | 0.5 | Field | 12 | 2025-07-15 | In service |
| CR-08 | Walk-in cold room, control and monitoring sensor | Bldg 4 | Reagents | Warehouse | 5 | 0.5 | Field | 12 | 2025-10-17 | In service |
| CR-09 | Walk-in cold room, control and monitoring sensor | Bldg 3 | Raw materials | Warehouse | 5 | 0.5 | Field | 12 | 2025-11-19 | In service |
| CR-10 | Walk-in cold room, control and monitoring sensor | Bldg 3 | Stability chamber, 5 C | Warehouse | 5 | 0.5 | Field | 12 | 2025-02-21 | In service |
| CR-11 | Walk-in cold room, control and monitoring sensor | Bldg 4 | Reagents | Warehouse | 5 | 0.5 | Field | 12 | 2025-07-10 | In service |
| CR-12 | Walk-in cold room, control and monitoring sensor | Bldg 4 | Cell culture media | Warehouse | 5 | 0.5 | Field | 12 | 2025-10-24 | In service |
| DH-01 | Dry heat oven, control sensor and display | Bldg 2 | Vial depyrogenation, 250 C | Manufacturing | 170, 250 | 1 | Field | 12 | 2025-01-28 | In service |
| DH-02 | Dry heat oven, control sensor and display | Bldg 2 | Glassware depyrogenation, 250 C | Manufacturing | 170, 250 | 1 | Field | 12 | 2025-02-12 | In service |
| DH-03 | Dry heat oven, control sensor and display | Bldg 2 | Glassware depyrogenation, stainless change parts, 250 C | Manufacturing | 170, 250 | 1 | Field | 12 | 2025-02-14 | In service |
| DH-04 | Dry heat oven, control sensor and display | Bldg 2 | Vial depyrogenation, 250 C | Manufacturing | 170, 250 | 1 | Field | 12 | 2025-06-06 | In service |
| DH-05 | Dry heat oven, control sensor and display | Bldg 2 | Glassware depyrogenation, 250 C | Manufacturing | 170, 250 | 1 | Field | 12 | 2025-02-25 | In service |
| DH-06 | Dry heat oven, control sensor and display | Bldg 2 | Vial depyrogenation, development lots, 250 C | Manufacturing | 170, 250 | 1 | Field | 12 | 2025-03-28 | In service |
| DH-07 | Dry heat oven, control sensor and display | Bldg 2 | Glassware depyrogenation, 250 C | Manufacturing | 170, 250 | 1 | Field | 12 | 2025-08-07 | In service |
| DH-08 | Dry heat oven, control sensor and display | Bldg 1 | Drying and depyrogenation, QC endotoxin lab, 250 C | Quality Control | 170, 250 | 1 | Field | 12 | 2025-10-17 | In service |
| DL-201 | Cold chain data logger | Bldg 4 Cold chain | Warehouse receiving, 2-8 C, reagents | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2024-12-13 | In service |
| DL-202 | Cold chain data logger | Bldg 4 Cold chain | Cold room mapping | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-01-24 | In service |
| DL-203 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, cell culture media | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-02-18 | In service |
| DL-204 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, clinical vials to trial sites | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-02-28 | In service |
| DL-205 | Cold chain data logger | Bldg 4 Cold chain | Warehouse receiving, 2-8 C, reagents | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-04-04 | In service |
| DL-206 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, LV-12 clinical vials (aluminum hydroxide adjuvant) to trial sites | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-07-18 | Withdrawn 2026-10-02 |
| DL-207 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, cell culture media | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-06-23 | In service |
| DL-208 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, clinical vials to trial sites | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-05-02 | In service |
| DL-209 | Cold chain data logger | Bldg 4 Cold chain | Warehouse receiving, 2-8 C, LV-12 bulk adjuvanted product | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-08-01 | In service |
| DL-210 | Cold chain data logger | Bldg 4 Cold chain | Cold room mapping | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-08-15 | In service |
| DL-211 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, cell culture media | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-05-16 | In service |
| DL-212 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, clinical vials to trial sites | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-10-03 | In service |
| DL-213 | Cold chain data logger | Bldg 4 Cold chain | Warehouse receiving, 2-8 C, reagents | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-10-13 | In service |
| DL-214 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, LV-12 clinical vials (aluminum hydroxide adjuvant) to trial sites | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-06-27 | In service |
| DL-215 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, cell culture media | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-10-23 | In service |
| DL-216 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, clinical vials to trial sites | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-11-14 | In service |
| DL-217 | Cold chain data logger | Bldg 4 Cold chain | Warehouse receiving, 2-8 C, reagents | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-01-30 | In service |
| DL-218 | Cold chain data logger | Bldg 4 Cold chain | Cold room mapping | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-02-14 | In service |
| DL-219 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, cell culture media | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-03-07 | In service |
| DL-220 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, clinical vials to trial sites | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-04-30 | In service |
| DL-221 | Cold chain data logger | Bldg 4 Cold chain | Warehouse receiving, 2-8 C, reagents | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-05-22 | In service |
| DL-222 | Cold chain data logger | Bldg 4 Cold chain | Cold room mapping | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-07-10 | In service |
| DL-223 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, cell culture media | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-08-29 | In service |
| DL-224 | Cold chain data logger | Bldg 4 Cold chain | Shippers, 2-8 C, clinical vials to trial sites | Supply Chain | 2, 5, 8 | 0.3 | Bench | 12 | 2025-12-09 | In service |
| FZ-01 | Freezer, monitoring sensor | Bldg 3 Freezer hall | -80 C, serum samples | Warehouse | -80 | 1 | Field | 12 | 2024-12-13 | In service |
| FZ-02 | Freezer, monitoring sensor | Bldg 3 Freezer hall | -30 C, cell bank backup | Warehouse | -30 | 1 | Field | 12 | 2025-02-06 | In service |
| FZ-03 | Freezer, monitoring sensor | Bldg 3 Freezer hall | -80 C, retains | Warehouse | -80 | 1 | Field | 12 | 2025-04-16 | In service |

… (77 more rows in the original file)

**Sheet: Standards**

| Working temperature standards |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Extract 9 Dec 2026 |   |   |   |   |   |   |   |   |
| ID | Description | Kit | Cert no. | Cal date | Due | Spec | R0 on cert (ohm) | Status |
| RP-204 | Secondary reference PRT, 100 ohm, 6 mm x 450 mm, -80 to 250 C | A | PMS-25-11874 | 2025-12-02 | 2026-12-02 | +/-0.05 C change between certificates | 100.022 | Back from Patapsco 9 Dec. Hold |
| RP-198 | Secondary reference PRT, 100 ohm, 6 mm x 450 mm, -80 to 250 C | B | PMS-26-07711 | 2026-08-12 | 2027-08-12 | +/-0.05 C change between certificates | 100.01 | In service |
| RO-31 | Bench thermometry readout, 2 channel | A, bench | PMS-26-06127 | 2026-07-02 | 2027-07-02 | +/-20 ppm of reading, ohms |   | In service. As found in tolerance |
| RO-33 | Thermometry readout | B | PMS-26-07712 | 2026-08-12 | 2027-08-12 | +/-20 ppm of reading, ohms |   | In service. As found in tolerance |
| RO-36 | Portable thermometry readout | A, field | PMS-26-06129 | 2026-07-02 | 2027-07-02 | +/-40 ppm of reading, ohms |   | In service. As found in tolerance |

## temperature\_cal\_register.xlsx

[Open the file](inputs/temperature_cal_register.xlsx) · Excel workbook, 16 KB

**Sheet: Temperature**

| Langdon Institute for Vaccines and Biologics - Metrology |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Temperature calibration register, 10 Dec 2025 to 7 Dec 2026. Error = unit reading minus reference reading, deg C. Worst point shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Date | Asset | Kit | Reference probe | Readout | Tech | AF error | AF at | As found | Adjusted | AL error | AL at | As left | Deviation | Remarks |
| TC-25-0312 | 2025-12-10 | FZ-01 | A | RP-204 | RO-36 | Emily Hart | -0.35 | -80 | PASS | N | -0.35 | -80 | PASS |   |   |
| TC-25-0313 | 2025-12-16 | LP-101 | A | RP-204 | RO-31 | Jordan Nunez | 0.04 | 121.1 | PASS | N | 0.04 | 121.1 | PASS |   |   |
| TC-25-0314 | 2025-12-17 | DL-201 | A | RP-204 | RO-31 | Jordan Nunez | 0.08 | 5 | PASS | N | 0.08 | 5 | PASS |   |   |
| TC-26-0001 | 2026-01-06 | RF-401 | B | RP-198 | RO-33 | Emily Hart | 0.21 | 5 | PASS | N | 0.21 | 5 | PASS |   |   |
| TC-26-0002 | 2026-01-07 | CR-01 | A | RP-204 | RO-36 | Emily Hart | 0.12 | 5 | PASS | N | 0.12 | 5 | PASS |   |   |
| TC-26-0003 | 2026-01-08 | RF-402 | B | RP-198 | RO-33 | Billy Wheeler | -0.1 | 5 | PASS | N | -0.1 | 5 | PASS |   |   |
| TC-26-0004 | 2026-01-13 | LP-102 | A | RP-204 | RO-31 | Jordan Nunez | -0.08 | 121.1 | PASS | N | -0.08 | 121.1 | PASS |   |   |
| TC-26-0005 | 2026-01-14 | AC-01 | A | RP-204 | RO-36 | Emily Hart | -0.22 | 121.1 | PASS | N | -0.22 | 121.1 | PASS |   |   |
| TC-26-0006 | 2026-01-15 | DL-217 | B | RP-198 | RO-33 | Jordan Nunez | 0.07 | 5 | PASS | N | 0.07 | 5 | PASS |   |   |
| TC-26-0007 | 2026-01-20 | TH-301 | A | RP-204 | RO-31 | Ryan White | 0.03 | 37 | PASS | N | 0.03 | 37 | PASS |   |   |
| TC-26-0008 | 2026-01-21 | DL-202 | A | RP-204 | RO-31 | Jordan Nunez | -0.11 | 5 | PASS | N | -0.11 | 5 | PASS |   |   |
| TC-26-0009 | 2026-01-22 | RF-403 | B | RP-198 | RO-33 | Jordan Nunez | 0.05 | 5 | PASS | N | 0.05 | 5 | PASS |   |   |
| TC-26-0010 | 2026-01-27 | DH-01 | A | RP-204 | RO-36 | Jordan Nunez | 1.15 | 250 | FAIL | Y | 0.1 | 250 | PASS | DEV-26-020 | Adjusted, dev raised |
| TC-26-0011 | 2026-01-29 | FZ-02 | A | RP-204 | RO-36 | Billy Wheeler | 0.28 | -30 | PASS | N | 0.28 | -30 | PASS |   |   |
| TC-26-0012 | 2026-02-03 | LP-104 | A | RP-204 | RO-31 | Jordan Nunez | 0.19 | 121.1 | PASS | N | 0.19 | 121.1 | PASS |   |   |
| TC-26-0013 | 2026-02-04 | DH-02 | A | RP-204 | RO-36 | Emily Hart | 0.35 | 250 | PASS | N | 0.35 | 250 | PASS |   |   |
| TC-26-0014 | 2026-02-05 | RF-404 | B | RP-198 | RO-33 | Jordan Nunez | -0.31 | 5 | PASS | N | -0.31 | 5 | PASS |   |   |
| TC-26-0015 | 2026-02-10 | DL-203 | A | RP-204 | RO-31 | Emily Hart | 0.38 | 5 | FAIL | Y | 0.02 | 5 | PASS | DEV-26-024 |   |
| TC-26-0016 | 2026-02-11 | AC-02 | A | RP-204 | RO-36 | Emily Hart | 0.72 | 121.1 | FAIL | Y | 0.05 | 121.1 | PASS | DEV-26-029 | Adjusted, dev raised |
| TC-26-0017 | 2026-02-12 | IN-01 | A | RP-204 | RO-36 | Emily Hart | 0.05 | 37 | PASS | N | 0.05 | 37 | PASS |   |   |
| TC-26-0018 | 2026-02-12 | DL-218 | B | RP-198 | RO-33 | Billy Wheeler | -0.13 | 5 | PASS | N | -0.13 | 5 | PASS |   |   |
| TC-26-0019 | 2026-02-17 | TH-303 | A | RP-204 | RO-31 | Emily Hart | -0.07 | 37 | PASS | N | -0.07 | 37 | PASS |   |   |
| TC-26-0020 | 2026-02-18 | DH-03 | A | RP-204 | RO-36 | Ryan White | -0.66 | 250 | PASS | N | -0.66 | 250 | PASS |   |   |
| TC-26-0021 | 2026-02-19 | LY-01 | A | RP-204 | RO-36 | Billy Wheeler | 0.14 | 0 | PASS | N | 0.14 | 0 | PASS |   |   |
| TC-26-0022 | 2026-02-24 | RF-405 | B | RP-198 | RO-33 | Emily Hart | 0.17 | 5 | PASS | N | 0.17 | 5 | PASS |   |   |
| TC-26-0023 | 2026-02-25 | DH-05 | A | RP-204 | RO-36 | Jordan Nunez | -0.06 | 250 | PASS | N | -0.06 | 250 | PASS |   |   |
| TC-26-0024 | 2026-02-26 | CR-10 | B | RP-198 | RO-33 | Ryan White | 0.15 | 5 | PASS | N | 0.15 | 5 | PASS |   |   |
| TC-26-0025 | 2026-03-03 | DL-204 | A | RP-204 | RO-31 | Emily Hart | 0.14 | 5 | PASS | N | 0.14 | 5 | PASS |   |   |
| TC-26-0026 | 2026-03-04 | CR-04 | A | RP-204 | RO-36 | Billy Wheeler | -0.18 | 5 | PASS | N | -0.18 | 5 | PASS |   |   |
| TC-26-0027 | 2026-03-05 | RF-406 | B | RP-198 | RO-33 | Emily Hart | 0.62 | 5 | FAIL | Y | 0.04 | 5 | PASS | DEV-26-030 |   |
| TC-26-0028 | 2026-03-10 | LP-103 | A | RP-204 | RO-31 | Ryan White | 0.05 | 121.1 | PASS | N | 0.05 | 121.1 | PASS |   |   |
| TC-26-0029 | 2026-03-11 | AC-03 | A | RP-204 | RO-36 | Jordan Nunez | 0.1 | 121.1 | PASS | N | 0.1 | 121.1 | PASS |   |   |
| TC-26-0030 | 2026-03-12 | DL-219 | B | RP-198 | RO-33 | Emily Hart | 0.1 | 5 | PASS | N | 0.1 | 5 | PASS |   |   |
| TC-26-0031 | 2026-03-17 | TH-305 | A | RP-204 | RO-31 | Billy Wheeler | 0.1 | 37 | PASS | N | 0.1 | 37 | PASS |   |   |
| TC-26-0032 | 2026-03-18 | DH-06 | A | RP-204 | RO-36 | Ryan White | -0.63 | 250 | PASS | N | -0.63 | 250 | PASS |   |   |
| TC-26-0033 | 2026-03-19 | IN-03 | A | RP-204 | RO-36 | Ryan White | -0.11 | 37 | PASS | N | -0.11 | 37 | PASS |   |   |
| TC-26-0034 | 2026-03-24 | LP-106 | A | RP-204 | RO-31 | Jordan Nunez | -0.12 | 121.1 | PASS | N | -0.12 | 121.1 | PASS |   |   |
| TC-26-0035 | 2026-03-25 | AC-04 | A | RP-204 | RO-36 | Ryan White | -0.44 | 121.1 | PASS | N | -0.44 | 121.1 | PASS |   |   |
| TC-26-0036 | 2026-03-25 | TH-315 | B | RP-198 | RO-33 | Ryan White | 0.04 | 37 | PASS | N | 0.04 | 37 | PASS |   |   |
| TC-26-0037 | 2026-03-26 | FZ-04 | A | RP-204 | RO-36 | Jordan Nunez | 0.61 | -80 | PASS | N | 0.61 | -80 | PASS |   |   |
| TC-26-0038 | 2026-03-31 | DL-205 | A | RP-204 | RO-31 | Emily Hart | -0.06 | 5 | PASS | N | -0.06 | 5 | PASS |   |   |
| TC-26-0039 | 2026-03-31 | RF-407 | B | RP-198 | RO-33 | Billy Wheeler | -0.08 | 5 | PASS | N | -0.08 | 5 | PASS |   |   |
| TC-26-0040 | 2026-04-01 | IN-09 | B | RP-198 | RO-33 | Jordan Nunez | 0.09 | 37 | PASS | N | 0.09 | 37 | PASS |   |   |
| TC-26-0041 | 2026-04-08 | AC-05 | A | RP-204 | RO-36 | Emily Hart | -0.15 | 121.1 | PASS | N | -0.15 | 121.1 | PASS |   |   |
| TC-26-0042 | 2026-04-09 | RF-408 | B | RP-198 | RO-33 | Billy Wheeler | 0.26 | 5 | PASS | N | 0.26 | 5 | PASS |   |   |
| TC-26-0043 | 2026-04-14 | FZ-03 | A | RP-204 | RO-36 | Jordan Nunez | -0.42 | -80 | PASS | N | -0.42 | -80 | PASS |   |   |
| TC-26-0044 | 2026-04-15 | DL-220 | B | RP-198 | RO-33 | Jordan Nunez | 0.16 | 5 | PASS | N | 0.16 | 5 | PASS |   |   |
| TC-26-0045 | 2026-04-16 | IN-07 | A | RP-204 | RO-36 | Ryan White | 0.12 | 37 | PASS | N | 0.12 | 37 | PASS |   |   |
| TC-26-0046 | 2026-04-22 | LP-105 | A | RP-204 | RO-31 | Jordan Nunez | 0.14 | 121.1 | PASS | N | 0.14 | 121.1 | PASS |   |   |
| TC-26-0047 | 2026-04-23 | CR-03 | A | RP-204 | RO-36 | Emily Hart | 0.42 | 5 | PASS | N | 0.42 | 5 | PASS |   |   |
| TC-26-0048 | 2026-04-28 | RF-409 | B | RP-198 | RO-33 | Billy Wheeler | -0.14 | 5 | PASS | N | -0.14 | 5 | PASS |   |   |
| TC-26-0049 | 2026-04-29 | TH-306 | A | RP-204 | RO-31 | Billy Wheeler | 0.07 | 37 | PASS | N | 0.07 | 37 | PASS |   |   |
| TC-26-0050 | 2026-05-05 | DL-208 | A | RP-204 | RO-31 | Emily Hart | 0.21 | 5 | PASS | N | 0.21 | 5 | PASS |   |   |
| TC-26-0051 | 2026-05-07 | FZ-11 | B | RP-198 | RO-33 | Billy Wheeler | 0.38 | -80 | PASS | N | 0.38 | -80 | PASS |   |   |
| TC-26-0052 | 2026-05-12 | DL-211 | A | RP-204 | RO-31 | Ryan White | 0.04 | 5 | PASS | N | 0.04 | 5 | PASS |   |   |
| TC-26-0053 | 2026-05-13 | LP-115 | A | RP-204 | RO-31 | Ryan White | 0.13 | 121.1 | PASS | N | 0.13 | 121.1 | PASS |   |   |
| TC-26-0054 | 2026-05-14 | FZ-06 | A | RP-204 | RO-36 | Ryan White | 0.33 | -80 | PASS | N | 0.33 | -80 | PASS |   |   |

… (83 more rows in the original file)
