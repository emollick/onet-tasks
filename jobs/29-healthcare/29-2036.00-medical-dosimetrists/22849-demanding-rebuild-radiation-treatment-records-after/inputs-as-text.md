# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FSR\_LA1\_2026-05-13.pdf

[Open the file](inputs/FSR_LA1_2026-05-13.pdf) · PDF, 2 KB

```
Inland Linac Service, Inc.
FIELD SERVICE REPORT  FSR-26-0388
Customer
Sycamore Canyon Radiation Oncology, Riverside, CA
Unit
LA1
Engineer
Donald Wheeler
Call opened
05/13/2026 13:07
On site
05/13/2026 14:25
Unit released
05/13/2026 17:40
Lost clinical time
13:05 to close of day
Complaint
MLC interlock at first beam after lunch. Will not clear. No patient on the table.
Findings
Leaf B34 secondary feedback out of tolerance. Motor drawing high current.
Action
Replaced leaf motor and T-nut B34. Initialized both banks. Ran leaf position test and picket fence, pass.
Output check with K. Luna
6X +0.8%, 10X +0.6%, 6X-FFF +0.9%, 9E +0.3% from baseline. All within tolerance, no adjustment made.
Follow-up 05/14/2026
Phone call 08:20. One MLC interlock during a patient treatment at about 08:05. Leaf B34 re-initialized by physics 08:12,
interlock cleared. No repeat through end of day 05/15.
Signed: D. Wheeler      Accepted: K. Luna
```

## LA1\_console\_beam\_log\_0512-0515.csv

[Open the file](inputs/LA1_console_beam_log_0512-0515.csv) · CSV table, 27 KB

| # LA1 console beam log export |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Range 05/12/2026 00:00:00 to 05/15/2026 14:55:00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Exported 05/15/2026 14:55:07 by KLUNA |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SEQ | DATE | TIME\_ON | TIME\_OFF | MODE | PATIENT\_ID | PLAN\_LABEL | PLAN\_UID | BEAM\_NO | BEAM\_NAME | ENERGY | MU\_PLAN | MU\_DELIV | GANTRY\_START | GANTRY\_STOP | TERM\_STATUS |
| 118204 | 05/12/2026 | 06:41:31 | 06:41:44 | QA | QA\_DAILY | DQA3 |   | 1 | OUTPUT | 6X | 100.0 | 100.0 | 0.0 | 0.0 | COMPLETE |
| 118205 | 05/12/2026 | 06:42:29 | 06:42:42 | QA | QA\_DAILY | DQA3 |   | 1 | OUTPUT | 10X | 100.0 | 100.0 | 0.0 | 0.0 | COMPLETE |
| 118206 | 05/12/2026 | 06:43:27 | 06:43:34 | QA | QA\_DAILY | DQA3 |   | 1 | OUTPUT | 6X-FFF | 100.0 | 100.0 | 0.0 | 0.0 | COMPLETE |
| 118207 | 05/12/2026 | 06:44:19 | 06:44:32 | QA | QA\_DAILY | DQA3 |   | 1 | OUTPUT | 9E | 100.0 | 100.0 | 0.0 | 0.0 | COMPLETE |
| 118208 | 05/12/2026 | 07:33:12 | 07:34:17 | TREAT | 40212 | RHILUM\_45 | 1.2.246.352.71.5.40212.3308.1 | 1 | ARC1 | 6X | 188.4 | 188.4 | 181.0 | 179.0 | COMPLETE |
| 118209 | 05/12/2026 | 07:34:39 | 07:35:44 | TREAT | 40212 | RHILUM\_45 | 1.2.246.352.71.5.40212.3308.1 | 2 | ARC2 | 6X | 176.2 | 176.2 | 179.0 | 181.0 | COMPLETE |
| 118210 | 05/12/2026 | 07:47:40 | 07:48:45 | TREAT | 40718 | PROS\_70 | 1.2.246.352.71.5.40718.3251.1 | 1 | ARC1 | 10X | 361.5 | 361.5 | 181.0 | 179.0 | COMPLETE |
| 118211 | 05/12/2026 | 07:49:02 | 07:50:07 | TREAT | 40718 | PROS\_70 | 1.2.246.352.71.5.40718.3251.1 | 2 | ARC2 | 10X | 340.9 | 340.9 | 179.0 | 181.0 | COMPLETE |
| 118212 | 05/12/2026 | 08:02:09 | 08:03:14 | TREAT | 40688 | LLUNG\_60 | 1.2.246.352.71.5.40688.3287.1 | 1 | ARC1 | 6X | 259.0 | 259.0 | 181.0 | 179.0 | COMPLETE |
| 118213 | 05/12/2026 | 08:03:35 | 08:04:40 | TREAT | 40688 | LLUNG\_60 | 1.2.246.352.71.5.40688.3287.1 | 2 | ARC2 | 6X | 241.0 | 241.0 | 179.0 | 181.0 | COMPLETE |
| 118214 | 05/12/2026 | 08:21:55 | 08:22:59 | TREAT | 40781 | PBED\_66 | 1.2.246.352.71.5.40781.3219.1 | 1 | ARC1 | 10X | 312.7 | 312.7 | 181.0 | 179.0 | COMPLETE |
| 118215 | 05/12/2026 | 08:23:28 | 08:24:33 | TREAT | 40781 | PBED\_66 | 1.2.246.352.71.5.40781.3219.1 | 2 | ARC2 | 10X | 299.1 | 299.1 | 179.0 | 181.0 | COMPLETE |
| 118216 | 05/12/2026 | 08:36:30 | 08:37:35 | TREAT | 40799 | BRAIN\_54 | 1.2.246.352.71.5.40799.3290.1 | 1 | ARC1 | 6X | 164.8 | 164.8 | 181.0 | 179.0 | COMPLETE |
| 118217 | 05/12/2026 | 08:37:53 | 08:38:58 | TREAT | 40799 | BRAIN\_54 | 1.2.246.352.71.5.40799.3290.1 | 2 | ARC2 | 6X | 157.8 | 157.8 | 179.0 | 181.0 | COMPLETE |
| 118218 | 05/12/2026 | 08:52:04 | 08:52:24 | TREAT | 40811 | RHIP\_30 | 1.2.246.352.71.5.40811.3312.1 | 1 | AP | 10X | 171.3 | 171.3 | 0.0 | 0.0 | COMPLETE |
| 118219 | 05/12/2026 | 08:53:09 | 08:53:29 | TREAT | 40811 | RHIP\_30 | 1.2.246.352.71.5.40811.3312.1 | 2 | PA | 10X | 178.6 | 178.6 | 180.0 | 180.0 | COMPLETE |
| 118220 | 05/12/2026 | 09:11:18 | 09:11:26 | TREAT | 40621 | ESO\_50 | 1.2.246.352.71.5.40621.3270.1 | 1 | AP | 10X | 58.2 | 58.2 | 0.0 | 0.0 | COMPLETE |
| 118221 | 05/12/2026 | 09:12:32 | 09:12:41 | TREAT | 40621 | ESO\_50 | 1.2.246.352.71.5.40621.3270.1 | 2 | PA | 10X | 61.7 | 61.7 | 180.0 | 180.0 | COMPLETE |
| 118222 | 05/12/2026 | 09:13:44 | 09:13:58 | TREAT | 40621 | ESO\_50 | 1.2.246.352.71.5.40621.3270.1 | 3 | LAO | 10X | 119.0 | 119.0 | 60.0 | 60.0 | COMPLETE |
| 118223 | 05/12/2026 | 09:15:08 | 09:15:21 | TREAT | 40621 | ESO\_50 | 1.2.246.352.71.5.40621.3270.1 | 4 | RPO | 10X | 104.4 | 104.4 | 240.0 | 240.0 | COMPLETE |
| 118224 | 05/12/2026 | 09:31:26 | 09:32:31 | TREAT | 40590 | PELV\_45 | 1.2.246.352.71.5.40590.3288.1 | 1 | ARC1 | 10X | 271.4 | 271.4 | 181.0 | 179.0 | COMPLETE |
| 118225 | 05/12/2026 | 09:32:58 | 09:34:03 | TREAT | 40590 | PELV\_45 | 1.2.246.352.71.5.40590.3288.1 | 2 | ARC2 | 10X | 255.0 | 255.0 | 179.0 | 181.0 | COMPLETE |
| 118226 | 05/12/2026 | 09:48:02 | 09:48:45 | TREAT | 40655 | RLL\_SBRT | 1.2.246.352.71.5.40655.3305.1 | 1 | ARC1 | 6X-FFF | 942.6 | 942.6 | 181.0 | 30.0 | COMPLETE |
| 118227 | 05/12/2026 | 09:49:07 | 09:49:48 | TREAT | 40655 | RLL\_SBRT | 1.2.246.352.71.5.40655.3305.1 | 2 | ARC2 | 6X-FFF | 887.3 | 887.3 | 30.0 | 181.0 | COMPLETE |
| 118228 | 05/12/2026 | 09:50:15 | 09:50:54 | TREAT | 40655 | RLL\_SBRT | 1.2.246.352.71.5.40655.3305.1 | 3 | ARC3 | 6X-FFF | 850.5 | 850.5 | 181.0 | 30.0 | COMPLETE |
| 118229 | 05/12/2026 | 10:16:37 | 10:16:53 | TREAT | 40533 | LBRST\_42 | 1.2.246.352.71.5.40533.3266.1 | 1 | MED\_TAN | 6X | 138.2 | 138.2 | 307.0 | 307.0 | COMPLETE |
| 118230 | 05/12/2026 | 10:17:35 | 10:17:39 | TREAT | 40533 | LBRST\_42 | 1.2.246.352.71.5.40533.3266.1 | 2 | MED\_FIF | 6X | 14.6 | 14.6 | 307.0 | 307.0 | COMPLETE |
| 118231 | 05/12/2026 | 10:18:03 | 10:18:20 | TREAT | 40533 | LBRST\_42 | 1.2.246.352.71.5.40533.3266.1 | 3 | LAT\_TAN | 6X | 141.9 | 141.9 | 131.0 | 131.0 | COMPLETE |
| 118232 | 05/12/2026 | 10:19:08 | 10:19:12 | TREAT | 40533 | LBRST\_42 | 1.2.246.352.71.5.40533.3266.1 | 4 | LAT\_FIF | 6X | 15.3 | 15.3 | 131.0 | 131.0 | COMPLETE |
| 118233 | 05/12/2026 | 10:31:50 | 10:32:04 | TREAT | 40569 | RCW\_50 | 1.2.246.352.71.5.40569.3267.1 | 1 | MED\_TAN | 6X | 112.4 | 112.4 | 53.0 | 53.0 | COMPLETE |
| 118234 | 05/12/2026 | 10:33:19 | 10:33:33 | TREAT | 40569 | RCW\_50 | 1.2.246.352.71.5.40569.3267.1 | 2 | LAT\_TAN | 6X | 114.8 | 114.8 | 229.0 | 229.0 | COMPLETE |
| 118235 | 05/12/2026 | 10:34:55 | 10:35:16 | TREAT | 40569 | RSCV\_50 | 1.2.246.352.71.5.40569.3267.2 | 3 | SCV\_AP | 6X | 187.6 | 187.6 | 350.0 | 350.0 | COMPLETE |
| 118236 | 05/12/2026 | 10:36:05 | 10:36:12 | TREAT | 40569 | RSCV\_50 | 1.2.246.352.71.5.40569.3267.2 | 4 | SCV\_PAB | 10X | 46.3 | 46.3 | 180.0 | 180.0 | COMPLETE |
| 118237 | 05/12/2026 | 13:05:48 | 13:06:53 | TREAT | 40602 | HN\_70 | 1.2.246.352.71.5.40602.3244.2 | 1 | ARC1 | 6X | 248.6 | 248.6 | 181.0 | 179.0 | COMPLETE |
| 118238 | 05/12/2026 | 13:07:10 | 13:08:15 | TREAT | 40602 | HN\_70 | 1.2.246.352.71.5.40602.3244.2 | 2 | ARC2 | 6X | 236.1 | 236.1 | 179.0 | 181.0 | COMPLETE |
| 118239 | 05/12/2026 | 13:22:53 | 13:23:58 | TREAT | 40759 | ORAL\_60 | 1.2.246.352.71.5.40759.3252.1 | 1 | ARC1 | 6X | 239.4 | 239.4 | 181.0 | 179.0 | COMPLETE |
| 118240 | 05/12/2026 | 13:24:13 | 13:25:18 | TREAT | 40759 | ORAL\_60 | 1.2.246.352.71.5.40759.3252.1 | 2 | ARC2 | 6X | 228.8 | 228.8 | 179.0 | 181.0 | COMPLETE |
| 118241 | 05/12/2026 | 13:38:05 | 13:39:10 | TREAT | 40698 | PROSN\_70 | 1.2.246.352.71.5.40698.3275.1 | 1 | ARC1 | 10X | 402.3 | 402.3 | 181.0 | 179.0 | COMPLETE |
| 118242 | 05/12/2026 | 13:39:26 | 13:40:30 | TREAT | 40698 | PROSN\_70 | 1.2.246.352.71.5.40698.3275.1 | 2 | ARC2 | 10X | 388.7 | 388.7 | 179.0 | 181.0 | COMPLETE |
| 118243 | 05/12/2026 | 13:52:47 | 13:53:04 | TREAT | 40835 | RBRST\_42 | 1.2.246.352.71.5.40835.3299.1 | 1 | MED\_TAN | 6X | 140.3 | 140.3 | 54.0 | 54.0 | COMPLETE |
| 118244 | 05/12/2026 | 13:54:06 | 13:54:10 | TREAT | 40835 | RBRST\_42 | 1.2.246.352.71.5.40835.3299.1 | 2 | MED\_FIF | 6X | 13.1 | 13.1 | 54.0 | 54.0 | COMPLETE |
| 118245 | 05/12/2026 | 13:54:44 | 13:55:01 | TREAT | 40835 | RBRST\_42 | 1.2.246.352.71.5.40835.3299.1 | 3 | LAT\_TAN | 6X | 143.6 | 143.6 | 230.0 | 230.0 | COMPLETE |
| 118246 | 05/12/2026 | 13:56:00 | 13:56:04 | TREAT | 40835 | RBRST\_42 | 1.2.246.352.71.5.40835.3299.1 | 4 | LAT\_FIF | 6X | 14.0 | 14.0 | 230.0 | 230.0 | COMPLETE |
| 118247 | 05/12/2026 | 14:10:21 | 14:11:26 | TREAT | 40212 | RHILUM\_45 | 1.2.246.352.71.5.40212.3308.1 | 1 | ARC1 | 6X | 188.4 | 188.4 | 181.0 | 179.0 | COMPLETE |
| 118248 | 05/12/2026 | 14:11:58 | 14:13:03 | TREAT | 40212 | RHILUM\_45 | 1.2.246.352.71.5.40212.3308.1 | 2 | ARC2 | 6X | 176.2 | 176.2 | 179.0 | 181.0 | COMPLETE |
| 118249 | 05/12/2026 | 14:31:24 | 14:32:29 | TREAT | 40477 | CERV\_45 | 1.2.246.352.71.5.40477.3217.1 | 1 | ARC1 | 6X | 288.9 | 288.9 | 181.0 | 179.0 | COMPLETE |
| 118250 | 05/12/2026 | 14:32:51 | 14:33:56 | TREAT | 40477 | CERV\_45 | 1.2.246.352.71.5.40477.3217.1 | 2 | ARC2 | 6X | 274.5 | 274.5 | 179.0 | 181.0 | COMPLETE |
| 118251 | 05/12/2026 | 15:02:26 | 15:03:30 | TREAT | 40826 | PELV\_45 | 1.2.246.352.71.5.40826.3233.1 | 1 | ARC1 | 6X | 276.2 | 276.2 | 181.0 | 179.0 | COMPLETE |
| 118252 | 05/12/2026 | 15:03:58 | 15:05:03 | TREAT | 40826 | PELV\_45 | 1.2.246.352.71.5.40826.3233.1 | 2 | ARC2 | 6X | 262.6 | 262.6 | 179.0 | 181.0 | COMPLETE |
| 118253 | 05/12/2026 | 15:21:43 | 15:22:48 | TREAT | 40873 | MEDIA\_30 | 1.2.246.352.71.5.40873.3303.1 | 1 | ARC1 | 6X | 172.9 | 172.9 | 181.0 | 179.0 | COMPLETE |
| 118254 | 05/12/2026 | 15:23:21 | 15:24:26 | TREAT | 40873 | MEDIA\_30 | 1.2.246.352.71.5.40873.3303.1 | 2 | ARC2 | 6X | 165.3 | 165.3 | 179.0 | 181.0 | COMPLETE |
| 118255 | 05/12/2026 | 17:18:40 | 17:19:45 | QA | 40602 | HN\_70 | 1.2.246.352.71.5.40602.3244.3 | 1 | ARC1 | 6X | 261.3 | 261.3 | 181.0 | 179.0 | COMPLETE |
| 118256 | 05/12/2026 | 17:20:35 | 17:21:40 | QA | 40602 | HN\_70 | 1.2.246.352.71.5.40602.3244.3 | 2 | ARC2 | 6X | 243.9 | 243.9 | 179.0 | 181.0 | COMPLETE |
| 118257 | 05/13/2026 | 06:41:16 | 06:41:29 | QA | QA\_DAILY | DQA3 |   | 1 | OUTPUT | 6X | 100.0 | 100.0 | 0.0 | 0.0 | COMPLETE |
| 118258 | 05/13/2026 | 06:42:14 | 06:42:27 | QA | QA\_DAILY | DQA3 |   | 1 | OUTPUT | 10X | 100.0 | 100.0 | 0.0 | 0.0 | COMPLETE |
| 118259 | 05/13/2026 | 06:43:12 | 06:43:19 | QA | QA\_DAILY | DQA3 |   | 1 | OUTPUT | 6X-FFF | 100.0 | 100.0 | 0.0 | 0.0 | COMPLETE |

… (149 more rows and more columns in the original file)

## LA1\_schedule\_0511-0526.csv

[Open the file](inputs/LA1_schedule_0511-0526.csv) · CSV table, 11 KB

| Date | Appt | Arrived | MRN | Initials | Plan | Status | Note |
|---|---|---|---|---|---|---|---|
| 05/11/2026 | 07:30 | 07:19 | 40212 | D.K. | RHILUM\_45 | Completed |   |
| 05/11/2026 | 07:45 | 07:31 | 40718 | R.M. | PROS\_70 | Completed |   |
| 05/11/2026 | 08:00 | 07:50 | 40688 | A.G. | LLUNG\_60 | Completed |   |
| 05/11/2026 | 08:20 | 08:13 | 40781 | R.M. | PBED\_66 | Completed |   |
| 05/11/2026 | 08:35 | 08:29 | 40799 | N.P. | BRAIN\_54 | Completed |   |
| 05/11/2026 | 08:50 | 08:36 | 40811 | G.F. | RHIP\_30 | Completed |   |
| 05/11/2026 | 09:05 | 08:49 | 40621 | T.W. | ESO\_50 | Completed |   |
| 05/11/2026 | 09:30 | 09:19 | 40590 | V.Q. | PELV\_45 | Completed |   |
| 05/11/2026 | 10:15 | 10:09 | 40533 | J.B. | LBRST\_42 | Completed |   |
| 05/11/2026 | 10:30 | 10:15 | 40569 | M.C. | RCW\_50+RSCV\_50 | Completed |   |
| 05/11/2026 | 11:15 | 11:12 | 40602 | P.S. | HN\_70 | Completed |   |
| 05/11/2026 | 13:15 | 13:03 | 40759 | S.O. | ORAL\_60 | Completed |   |
| 05/11/2026 | 13:30 | 13:15 | 40698 | F.R. | PROSN\_70 | Completed |   |
| 05/11/2026 | 13:45 | 13:36 | 40835 | B.N. | RBRST\_42 | Completed |   |
| 05/11/2026 | 14:00 | 13:48 | 40212 | D.K. | RHILUM\_45 | Completed |   |
| 05/11/2026 | 14:20 | 14:13 | 40477 | E.V. | CERV\_45 | Completed |   |
| 05/11/2026 | 15:00 | 14:51 | 40826 | C.D. | PELV\_45 | Completed |   |
| 05/11/2026 | 15:20 | 15:02 | 40873 | Y.Z. | MEDIA\_30 | Completed |   |
| 05/12/2026 | 07:30 | 07:14 | 40212 | D.K. | RHILUM\_45 | Completed |   |
| 05/12/2026 | 07:45 | 07:31 | 40718 | R.M. | PROS\_70 | Completed |   |
| 05/12/2026 | 08:00 | 07:43 | 40688 | A.G. | LLUNG\_60 | Completed |   |
| 05/12/2026 | 08:20 | 08:11 | 40781 | R.M. | PBED\_66 | Completed |   |
| 05/12/2026 | 08:35 | 08:24 | 40799 | N.P. | BRAIN\_54 | Completed |   |
| 05/12/2026 | 08:50 | 08:44 | 40811 | G.F. | RHIP\_30 | Completed |   |
| 05/12/2026 | 09:05 | 08:54 | 40621 | T.W. | ESO\_50 | Completed |   |
| 05/12/2026 | 09:30 | 09:14 | 40590 | V.Q. | PELV\_45 | Completed |   |
| 05/12/2026 | 09:45 | 09:30 | 40655 | L.T. | RLL\_SBRT | Completed |   |
| 05/12/2026 | 10:15 | 10:01 | 40533 | J.B. | LBRST\_42 | Completed |   |
| 05/12/2026 | 10:30 | 10:13 | 40569 | M.C. | RCW\_50+RSCV\_50 | Completed |   |
| 05/12/2026 | 11:15 | 12:53 | 40602 | P.S. | HN\_70 | Completed | Delayed, R&amp;V down |
| 05/12/2026 | 13:15 | 13:06 | 40759 | S.O. | ORAL\_60 | Completed | Delayed, R&amp;V down |
| 05/12/2026 | 13:30 | 13:23 | 40698 | F.R. | PROSN\_70 | Completed | Delayed, R&amp;V down |
| 05/12/2026 | 13:45 | 13:35 | 40835 | B.N. | RBRST\_42 | Completed | Delayed, R&amp;V down |
| 05/12/2026 | 14:00 | 13:52 | 40212 | D.K. | RHILUM\_45 | Completed | Delayed, R&amp;V down |
| 05/12/2026 | 14:20 | 14:19 | 40477 | E.V. | CERV\_45 | Completed | Delayed, R&amp;V down |
| 05/12/2026 | 15:00 | 14:48 | 40826 | C.D. | PELV\_45 | Completed | Delayed, R&amp;V down |
| 05/12/2026 | 15:20 | 15:12 | 40873 | Y.Z. | MEDIA\_30 | Completed | Delayed, R&amp;V down |
| 05/13/2026 | 07:30 | 07:23 | 40212 | D.K. | RHILUM\_45 | Completed |   |
| 05/13/2026 | 07:45 | 07:41 | 40718 | R.M. | PROS\_70 | Completed |   |
| 05/13/2026 | 08:00 | 07:51 | 40688 | A.G. | LLUNG\_60 | Completed |   |
| 05/13/2026 | 08:20 | 08:11 | 40781 | R.M. | PBED\_66 | Completed |   |
| 05/13/2026 | 08:35 | 08:23 | 40799 | N.P. | BRAIN\_54 | Completed |   |
| 05/13/2026 | 08:50 | 08:42 | 40811 | G.F. | RHIP\_30 | Completed |   |
| 05/13/2026 | 09:05 | 08:48 | 40621 | T.W. | ESO\_50 | Completed |   |
| 05/13/2026 | 09:30 | 09:22 | 40590 | V.Q. | PELV\_45 | Completed |   |
| 05/13/2026 | 10:15 | 09:59 | 40533 | J.B. | LBRST\_42 | Completed |   |
| 05/13/2026 | 10:30 | 10:18 | 40569 | M.C. | RCW\_50+RSCV\_50 | Completed |   |
| 05/13/2026 | 11:00 | 10:52 | 40850 | H.L. | LBRST\_40 | Completed |   |
| 05/13/2026 | 11:15 | 11:03 | 40602 | P.S. | HN\_70 | Completed |   |
| 05/13/2026 | 13:15 |   | 40759 | S.O. | ORAL\_60 | Not treated | Machine down |
| 05/13/2026 | 13:30 |   | 40698 | F.R. | PROSN\_70 | Not treated | Machine down |
| 05/13/2026 | 13:45 |   | 40835 | B.N. | RBRST\_42 | Not treated | Machine down |
| 05/13/2026 | 14:00 |   | 40212 | D.K. | RHILUM\_45 | Not treated | Machine down |
| 05/13/2026 | 14:20 |   | 40477 | E.V. | CERV\_45 | Not treated | Machine down |
| 05/13/2026 | 15:00 |   | 40826 | C.D. | PELV\_45 | Not treated | Machine down |
| 05/13/2026 | 15:20 |   | 40873 | Y.Z. | MEDIA\_30 | Not treated | Machine down |
| 05/14/2026 | 07:30 | 10:25 | 40212 | D.K. | RHILUM\_45 | Completed | Late, transport |
| 05/14/2026 | 07:45 | 07:35 | 40718 | R.M. | PROS\_70 | Completed |   |
| 05/14/2026 | 08:00 | 07:47 | 40688 | A.G. | LLUNG\_60 | Completed |   |

… (144 more rows in the original file)

## RE\_RV\_restore\_status.eml

[Open the file](inputs/RE_RV_restore_status.eml) · email, 2 KB

```
From: Christian Mendoza <cmendoza@sycamorecanyonro.com>
To: Keith Luna <kluna@sycamorecanyonro.com>
Cc: Joshua Washington <jwashington@sycamorecanyonro.com>
Date: Sat, 16 May 2026 08:31:00 -0700
Subject: RE: R&V restore status

Keith,

R&V is back up and read-only. Timeline for your file:

Tue 5/12 10:47   database server lost its storage array, R&V offline
Tue 5/12 12:40   JW confirmed file mode working on LA1
Fri 5/15 22:40   restore finished on the new array
Sat 5/16 08:12   export run, attached

What we restored: the Monday 23:00 full backup plus the transaction logs we could read off the old array. Last good transaction is Tue 5/12 09:26:41. Patient photos and setup notes are all there. Prescriptions and plans match Monday night.

File mode wrote nothing to R&V, so nothing from the downtime will show up by itself. New plans approved during the week still have to be imported. The old closed courses are in the archive tab. They kept their old MRNs, the renumbering in January only touched active charts.

I can switch it to read-write any time after 6 on Monday. Just text me.

Christian


On Fri, May 15, 2026 at 5:12 PM Keith Luna wrote:
> Any ETA? I have a full schedule Monday starting 7:30 and I'd like
> to spend the weekend on the records and not on the server.
>
> Pulled the console log this afternoon before the last couple of
> patients, I'll get the tail end Monday when I can log back in
> as admin.
>
> Keith
```

## RO-017\_downtime\_policy\_rev4.docx

[Open the file](inputs/RO-017_downtime_policy_rev4.docx) · Word document, 37 KB

#### RO-017 Record and verify downtime: treatment records and back-entry

Sycamore Canyon Radiation Oncology, Riverside, CA  
Revision 4, effective 02/03/2026. Owner: K. Luna, physics. Approved: C. Morrison MD, C. Williamson MD

##### 1. When this applies

Any period when patients are treated on LA1 and the record and verify (R&V) system cannot save the treatment. Treatments run in file mode at the console from the exported plan. Therapists keep one downtime treatment sheet (RO-017A) per patient. Physicians write orders on RO-017B. Manual calculations go on RO-017C.

##### 2. What counts as the record

2.1 The downtime treatment sheet is the signed record of treatment during downtime and is the starting point for back-entry. Two therapists initial each treatment.

2.2 The console beam log is used to check every session: patient, plan, beams and MU.

2.3 The appointment schedule is kept by the front desk. It is not a treatment record.

2.4 Sheets are not altered afterward. A correction is a separate dated note by the person who made the entry.

##### 3. Back-entry

3.1 Use the back-entry template. One line for each treatment beam delivered that is not already in R&V. Imaging, QA and service beams are not entered.

3.2 "Fx no. in Rx" is the number the fraction will carry in R&V once all entries are in. "Fx no. on sheet" is what the therapist wrote.

3.3 Enter planned MU and MU actually delivered. If a beam was stopped and resumed in the same session, enter one line with the combined MU and say so in the comment.

3.4 Enter the session dose once per prescription per session, on the last beam line. Leave it blank on the other lines.

3.5 Date and time are those of the treatment, not of the entry. RTT initials are those of the therapists who treated.

3.6 Patients started during downtime have no prescription or plan in R&V. Enter "MANUAL" as the plan and list them so the prescription can be built first.

##### 4. Status codes

| Code | Meaning                                                                                                               |
|------|-----------------------------------------------------------------------------------------------------------------------|
| V    | Signed sheet and console log agree, delivered as ordered. Ready to enter.                                             |
| C    | In the console log, no sheet entry. The treating therapist writes a dated note before the entry is finalized.         |
| S    | Signed sheet only, console log not available for that time. Enter, and check against the log when it is available.    |
| H    | Sheet and log disagree, or the session was not delivered as ordered. Physicist reviews before the entry is finalized. |

##### 5. Dose to date

5.1 Dose to date is reported for each prescription, in cGy, as of the last treatment before restart.

5.2 Dose to date includes every treatment delivered, whatever its status code. Say where a figure is not final.

##### 6. Variances

6.1 A variance report (RO-022) is opened for any treatment not delivered as ordered and for any record error that could have changed a treatment. K. Luna opens the form.

6.2 The treating physician is told and decides what changes, if anything. Only a physician changes a prescription.

6.3 K. Luna decides whether an event has to be reported outside the clinic.

##### 7. Restart

R&V stays read-only until the back-entry is loaded. The physicist then releases patients one at a time. No patient is treated from R&V until released.

## RV\_export\_LA1\_2026-05-16.xlsx

[Open the file](inputs/RV_export_LA1_2026-05-16.xlsx) · Excel workbook, 55 KB

**Sheet: Export info**

| Record &amp; verify export |   |
|---|---|
| Site | Sycamore Canyon Radiation Oncology |
| Machine | LA1 |
| Export run | 05/16/2026 08:12 |
| Run by | cmendoza |
| Database state | As restored 05/15/2026 22:40 |
| Last transaction in database | 05/12/2026 09:26:41 |
| Contents | Active courses on LA1; treatment history from course start; archive of closed courses |
| Dose units | cGy |

**Sheet: Prescriptions**

| MRN | Initials | DOB | Sex | Physician | Diagnosis | Rx | Site | Dose/fx | Fractions | Total dose | Start | Technique | Plan | Rx note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40212 | D.K. | 11/02/1958 | M | Dr. Morrison | Small cell lung ca, limited stage | Rx1 | R hilum/mediastinum | 150 | 30 | 4500 | 05/04/2026 | VMAT | RHILUM\_45 | Twice daily, concurrent cis/etop |
| 40718 | R.M. | 06/19/1951 | M | Dr. Morrison | Prostate adenoca, intermediate risk | Rx1 | Prostate/prox SV | 250 | 28 | 7000 | 04/20/2026 | VMAT | PROS\_70 | Full bladder, empty rectum |
| 40688 | A.G. | 01/27/1955 | F | Dr. Williamson | NSCLC stage IIIB, LUL/mediastinum | Rx1 | LUL/mediastinum | 200 | 30 | 6000 | 04/27/2026 | VMAT | LLUNG\_60 | Concurrent carbo/taxol weekly |
| 40781 | R.M. | 09/08/1953 | M | Dr. Morrison | Prostate ca, post-prostatectomy, rising PSA | Rx1 | Prostate bed | 180 | 37 | 6660 | 04/13/2026 | VMAT | PBED\_66 | Full bladder |
| 40799 | N.P. | 04/30/1967 | F | Dr. Williamson | Meningioma WHO gr 2, L sphenoid wing, subtotal resection | Rx1 | L sphenoid wing | 180 | 30 | 5400 | 04/28/2026 | VMAT | BRAIN\_54 |   |
| 40811 | G.F. | 12/14/1946 | M | Dr. Williamson | Prostate ca, bone mets | Rx1 | R hip/prox femur | 300 | 10 | 3000 | 05/05/2026 | 3D AP/PA | RHIP\_30 | Palliative |
| 40621 | T.W. | 08/21/1949 | M | Dr. Morrison | Esophageal SCC, distal third | Rx1 | Distal esophagus | 180 | 28 | 5040 | 04/22/2026 | 3D 4-field | ESO\_50 | Concurrent chemo |
| 40590 | V.Q. | 02/11/1962 | M | Dr. Williamson | Rectal adenoca cT3N1, pre-op | Rx1 | Pelvis | 180 | 25 | 4500 | 04/27/2026 | VMAT | PELV\_45 | Concurrent capecitabine. Prone/belly board |
| 40590 | V.Q. | 02/11/1962 | M | Dr. Williamson | Rectal adenoca cT3N1, pre-op | Rx2 | Presacral boost | 180 | 3 | 540 |   | VMAT | PELV\_BST | Follows Rx1 |
| 40655 | L.T. | 07/03/1944 | F | Dr. Morrison | NSCLC T1c N0, RLL, medically inoperable | Rx1 | RLL nodule (SBRT) | 1000 | 5 | 5000 | 05/05/2026 | VMAT SBRT | RLL\_SBRT | SBRT, Tue/Thu. Physicist at console each fx |
| 40533 | J.B. | 10/10/1960 | F | Dr. Williamson | L breast IDC pT1c N0, lumpectomy | Rx1 | L whole breast | 266 | 16 | 4256 | 04/22/2026 | 3D FiF tangents | LBRST\_42 | DIBH |
| 40533 | J.B. | 10/10/1960 | F | Dr. Williamson | L breast IDC pT1c N0, lumpectomy | Rx2 | L lumpectomy bed boost | 200 | 5 | 1000 |   | Electron en face | LBST\_E9 | 9 MeV en face, prescribed to 90% isodose. Follows Rx1 |
| 40569 | M.C. | 05/05/1971 | F | Dr. Williamson | R breast ca pT3 N2, mastectomy | Rx1 | R chest wall | 200 | 25 | 5000 | 04/22/2026 | 3D tangents | RCW\_50 | 5 mm bolus to chest wall every other fraction, starting fx 1 |
| 40569 | M.C. | 05/05/1971 | F | Dr. Williamson | R breast ca pT3 N2, mastectomy | Rx2 | R SCV/axilla | 200 | 25 | 5000 | 04/22/2026 | 3D half-beam | RSCV\_50 | With Rx1, daily. No bolus |
| 40850 | H.L. | 03/17/1964 | F | Dr. Williamson | L breast DCIS, lumpectomy | Rx1 | L whole breast | 267 | 15 | 4005 | 05/13/2026 | 3D FiF tangents | LBRST\_40 | DIBH. No boost |
| 40602 | P.S. | 09/29/1963 | M | Dr. Williamson | Oropharynx SCC, p16+, cT3 N2 | Rx1 | Oropharynx/bilat neck | 200 | 35 | 7000 | 04/17/2026 | VMAT | HN\_70 | SIB 70/63/56. Concurrent cisplatin |
| 40759 | S.O. | 08/08/1957 | M | Dr. Williamson | Oral tongue SCC, post-op, close margin | Rx1 | Oral cavity/bilat neck | 200 | 30 | 6000 | 04/20/2026 | VMAT | ORAL\_60 | SIB 60/54 |
| 40698 | F.R. | 04/04/1950 | M | Dr. Morrison | Prostate adenoca, high risk, on ADT | Rx1 | Prostate/SV + nodes | 250 | 28 | 7000 | 04/23/2026 | VMAT | PROSN\_70 | SIB 70/50.4 |
| 40835 | B.N. | 12/01/1966 | F | Dr. Williamson | R breast IDC pT1b N0, lumpectomy | Rx1 | R whole breast | 266 | 16 | 4256 | 04/30/2026 | 3D FiF tangents | RBRST\_42 | No boost |
| 40477 | E.V. | 01/15/1979 | F | Dr. Morrison | Cervix SCC, IIB | Rx1 | Pelvis + nodes | 180 | 25 | 4500 | 04/13/2026 | VMAT | CERV\_45 | Weekly cisplatin. HDR T&amp;O 5.5 Gy x 5 to follow in procedure suite, Tue/Fri, first insertion on first Tue or Fri after last EBRT |
| 40826 | C.D. | 06/06/1956 | F | Dr. Morrison | Endometrial ca, post-op, pelvic RT | Rx1 | Pelvis/vault | 180 | 25 | 4500 | 04/15/2026 | VMAT | PELV\_45 |   |
| 40873 | Y.Z. | 02/23/1988 | F | Dr. Williamson | Hodgkin lymphoma, mediastinum, post-ABVD | Rx1 | Mediastinum ISRT | 200 | 15 | 3000 | 05/01/2026 | VMAT | MEDIA\_30 | DIBH |

**Sheet: Dose levels**

| MRN | Initials | Rx | Volume | Dose/fx | Fractions | Total dose |
|---|---|---|---|---|---|---|
| 40212 | D.K. | Rx1 | PTV 45 | 150 | 30 | 4500 |
| 40718 | R.M. | Rx1 | PTV 70 | 250 | 28 | 7000 |
| 40688 | A.G. | Rx1 | PTV 60 | 200 | 30 | 6000 |
| 40781 | R.M. | Rx1 | PTV 66.6 | 180 | 37 | 6660 |
| 40799 | N.P. | Rx1 | PTV 54 | 180 | 30 | 5400 |
| 40811 | G.F. | Rx1 | R hip | 300 | 10 | 3000 |
| 40621 | T.W. | Rx1 | PTV 50.4 | 180 | 28 | 5040 |
| 40590 | V.Q. | Rx1 | PTV pelvis | 180 | 25 | 4500 |
| 40590 | V.Q. | Rx2 | PTV boost | 180 | 3 | 540 |
| 40655 | L.T. | Rx1 | PTV 50 | 1000 | 5 | 5000 |
| 40533 | J.B. | Rx1 | L breast | 266 | 16 | 4256 |
| 40533 | J.B. | Rx2 | Lumpectomy bed | 200 | 5 | 1000 |
| 40569 | M.C. | Rx1 | R chest wall | 200 | 25 | 5000 |
| 40569 | M.C. | Rx2 | R SCV/ax | 200 | 25 | 5000 |
| 40850 | H.L. | Rx1 | L breast | 267 | 15 | 4005 |
| 40602 | P.S. | Rx1 | PTV 70 | 200 | 35 | 7000 |
| 40602 | P.S. | Rx1 | PTV 63 | 180 | 35 | 6300 |
| 40602 | P.S. | Rx1 | PTV 56 | 160 | 35 | 5600 |
| 40759 | S.O. | Rx1 | PTV 60 | 200 | 30 | 6000 |
| 40759 | S.O. | Rx1 | PTV 54 | 180 | 30 | 5400 |
| 40698 | F.R. | Rx1 | PTV 70 | 250 | 28 | 7000 |
| 40698 | F.R. | Rx1 | PTV nodes | 180 | 28 | 5040 |
| 40835 | B.N. | Rx1 | R breast | 266 | 16 | 4256 |
| 40477 | E.V. | Rx1 | PTV 45 | 180 | 25 | 4500 |
| 40477 | E.V. | Rx1 | PTVn 55 (R ext iliac) | 220 | 25 | 5500 |
| 40826 | C.D. | Rx1 | PTV 45 | 180 | 25 | 4500 |
| 40873 | Y.Z. | Rx1 | PTV 30 | 200 | 15 | 3000 |

**Sheet: Plans and beams**

| MRN | Initials | Rx | Plan | Plan UID | Beam no. | Beam | Energy | MU | Gantry start | Gantry stop | Dose at Rx point per fx | Plan status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40212 | D.K. | Rx1 | RHILUM\_45 | 1.2.246.352.71.5.40212.3308.1 | 1 | ARC1 | 6X | 188.4 | 181 | 179 | 80.6 | Approved |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 1.2.246.352.71.5.40212.3308.1 | 2 | ARC2 | 6X | 176.2 | 179 | 181 | 69.4 | Approved |
| 40718 | R.M. | Rx1 | PROS\_70 | 1.2.246.352.71.5.40718.3251.1 | 1 | ARC1 | 10X | 361.5 | 181 | 179 | 128 | Approved |
| 40718 | R.M. | Rx1 | PROS\_70 | 1.2.246.352.71.5.40718.3251.1 | 2 | ARC2 | 10X | 340.9 | 179 | 181 | 122 | Approved |
| 40688 | A.G. | Rx1 | LLUNG\_60 | 1.2.246.352.71.5.40688.3287.1 | 1 | ARC1 | 6X | 259 | 181 | 179 | 112 | Approved |
| 40688 | A.G. | Rx1 | LLUNG\_60 | 1.2.246.352.71.5.40688.3287.1 | 2 | ARC2 | 6X | 241 | 179 | 181 | 88 | Approved |
| 40781 | R.M. | Rx1 | PBED\_66 | 1.2.246.352.71.5.40781.3219.1 | 1 | ARC1 | 10X | 312.7 | 181 | 179 | 92.5 | Approved |
| 40781 | R.M. | Rx1 | PBED\_66 | 1.2.246.352.71.5.40781.3219.1 | 2 | ARC2 | 10X | 299.1 | 179 | 181 | 87.5 | Approved |
| 40799 | N.P. | Rx1 | BRAIN\_54 | 1.2.246.352.71.5.40799.3290.1 | 1 | ARC1 | 6X | 164.8 | 181 | 179 | 93 | Approved |
| 40799 | N.P. | Rx1 | BRAIN\_54 | 1.2.246.352.71.5.40799.3290.1 | 2 | ARC2 | 6X | 157.8 | 179 | 181 | 87 | Approved |
| 40811 | G.F. | Rx1 | RHIP\_30 | 1.2.246.352.71.5.40811.3312.1 | 1 | AP | 10X | 171.3 | 0 | 0 | 150 | Approved |
| 40811 | G.F. | Rx1 | RHIP\_30 | 1.2.246.352.71.5.40811.3312.1 | 2 | PA | 10X | 178.6 | 180 | 180 | 150 | Approved |
| 40621 | T.W. | Rx1 | ESO\_50 | 1.2.246.352.71.5.40621.3270.1 | 1 | AP | 10X | 58.2 | 0 | 0 | 52 | Approved |
| 40621 | T.W. | Rx1 | ESO\_50 | 1.2.246.352.71.5.40621.3270.1 | 2 | PA | 10X | 61.7 | 180 | 180 | 48 | Approved |
| 40621 | T.W. | Rx1 | ESO\_50 | 1.2.246.352.71.5.40621.3270.1 | 3 | LAO | 10X | 119 | 60 | 60 | 42 | Approved |
| 40621 | T.W. | Rx1 | ESO\_50 | 1.2.246.352.71.5.40621.3270.1 | 4 | RPO | 10X | 104.4 | 240 | 240 | 38 | Approved |
| 40590 | V.Q. | Rx1 | PELV\_45 | 1.2.246.352.71.5.40590.3288.1 | 1 | ARC1 | 10X | 271.4 | 181 | 179 | 94 | Approved |
| 40590 | V.Q. | Rx1 | PELV\_45 | 1.2.246.352.71.5.40590.3288.1 | 2 | ARC2 | 10X | 255 | 179 | 181 | 86 | Approved |
| 40590 | V.Q. | Rx2 | PELV\_BST | 1.2.246.352.71.5.40590.3288.2 | 1 | ARC1 | 10X | 231.8 | 181 | 179 | 92 | Approved |
| 40590 | V.Q. | Rx2 | PELV\_BST | 1.2.246.352.71.5.40590.3288.2 | 2 | ARC2 | 10X | 222.3 | 179 | 181 | 88 | Approved |
| 40655 | L.T. | Rx1 | RLL\_SBRT | 1.2.246.352.71.5.40655.3305.1 | 1 | ARC1 | 6X-FFF | 942.6 | 181 | 30 | 352 | Approved |
| 40655 | L.T. | Rx1 | RLL\_SBRT | 1.2.246.352.71.5.40655.3305.1 | 2 | ARC2 | 6X-FFF | 887.3 | 30 | 181 | 331 | Approved |
| 40655 | L.T. | Rx1 | RLL\_SBRT | 1.2.246.352.71.5.40655.3305.1 | 3 | ARC3 | 6X-FFF | 850.5 | 181 | 30 | 317 | Approved |
| 40533 | J.B. | Rx1 | LBRST\_42 | 1.2.246.352.71.5.40533.3266.1 | 1 | MED\_TAN | 6X | 138.2 | 307 | 307 | 122 | Approved |
| 40533 | J.B. | Rx1 | LBRST\_42 | 1.2.246.352.71.5.40533.3266.1 | 2 | MED\_FIF | 6X | 14.6 | 307 | 307 | 11 | Approved |
| 40533 | J.B. | Rx1 | LBRST\_42 | 1.2.246.352.71.5.40533.3266.1 | 3 | LAT\_TAN | 6X | 141.9 | 131 | 131 | 121 | Approved |
| 40533 | J.B. | Rx1 | LBRST\_42 | 1.2.246.352.71.5.40533.3266.1 | 4 | LAT\_FIF | 6X | 15.3 | 131 | 131 | 12 | Approved |
| 40533 | J.B. | Rx2 | LBST\_E9 | 1.2.246.352.71.5.40533.3266.2 | 1 | EN\_FACE | 9E | 228 | 15 | 15 | 200 | Approved |
| 40569 | M.C. | Rx1 | RCW\_50 | 1.2.246.352.71.5.40569.3267.1 | 1 | MED\_TAN | 6X | 112.4 | 53 | 53 | 101 | Approved |
| 40569 | M.C. | Rx1 | RCW\_50 | 1.2.246.352.71.5.40569.3267.1 | 2 | LAT\_TAN | 6X | 114.8 | 229 | 229 | 99 | Approved |
| 40569 | M.C. | Rx2 | RSCV\_50 | 1.2.246.352.71.5.40569.3267.2 | 3 | SCV\_AP | 6X | 187.6 | 350 | 350 | 160 | Approved |
| 40569 | M.C. | Rx2 | RSCV\_50 | 1.2.246.352.71.5.40569.3267.2 | 4 | SCV\_PAB | 10X | 46.3 | 180 | 180 | 40 | Approved |
| 40850 | H.L. | Rx1 | LBRST\_40 | 1.2.246.352.71.5.40850.3321.1 | 1 | MED\_TAN | 6X | 136.5 | 305 | 305 | 124 | Approved |
| 40850 | H.L. | Rx1 | LBRST\_40 | 1.2.246.352.71.5.40850.3321.1 | 2 | MED\_FIF | 6X | 12.9 | 305 | 305 | 10 | Approved |
| 40850 | H.L. | Rx1 | LBRST\_40 | 1.2.246.352.71.5.40850.3321.1 | 3 | LAT\_TAN | 6X | 139.7 | 129 | 129 | 123 | Approved |
| 40850 | H.L. | Rx1 | LBRST\_40 | 1.2.246.352.71.5.40850.3321.1 | 4 | LAT\_FIF | 6X | 13.4 | 129 | 129 | 10 | Approved |
| 40602 | P.S. | Rx1 | HN\_70 | 1.2.246.352.71.5.40602.3244.2 | 1 | ARC1 | 6X | 248.6 | 181 | 179 | 103 | Approved |
| 40602 | P.S. | Rx1 | HN\_70 | 1.2.246.352.71.5.40602.3244.2 | 2 | ARC2 | 6X | 236.1 | 179 | 181 | 97 | Approved |
| 40759 | S.O. | Rx1 | ORAL\_60 | 1.2.246.352.71.5.40759.3252.1 | 1 | ARC1 | 6X | 239.4 | 181 | 179 | 104 | Approved |
| 40759 | S.O. | Rx1 | ORAL\_60 | 1.2.246.352.71.5.40759.3252.1 | 2 | ARC2 | 6X | 228.8 | 179 | 181 | 96 | Approved |
| 40698 | F.R. | Rx1 | PROSN\_70 | 1.2.246.352.71.5.40698.3275.1 | 1 | ARC1 | 10X | 402.3 | 181 | 179 | 129 | Approved |
| 40698 | F.R. | Rx1 | PROSN\_70 | 1.2.246.352.71.5.40698.3275.1 | 2 | ARC2 | 10X | 388.7 | 179 | 181 | 121 | Approved |
| 40835 | B.N. | Rx1 | RBRST\_42 | 1.2.246.352.71.5.40835.3299.1 | 1 | MED\_TAN | 6X | 140.3 | 54 | 54 | 123 | Approved |
| 40835 | B.N. | Rx1 | RBRST\_42 | 1.2.246.352.71.5.40835.3299.1 | 2 | MED\_FIF | 6X | 13.1 | 54 | 54 | 10 | Approved |
| 40835 | B.N. | Rx1 | RBRST\_42 | 1.2.246.352.71.5.40835.3299.1 | 3 | LAT\_TAN | 6X | 143.6 | 230 | 230 | 122 | Approved |
| 40835 | B.N. | Rx1 | RBRST\_42 | 1.2.246.352.71.5.40835.3299.1 | 4 | LAT\_FIF | 6X | 14 | 230 | 230 | 11 | Approved |
| 40477 | E.V. | Rx1 | CERV\_45 | 1.2.246.352.71.5.40477.3217.1 | 1 | ARC1 | 6X | 288.9 | 181 | 179 | 93 | Approved |
| 40477 | E.V. | Rx1 | CERV\_45 | 1.2.246.352.71.5.40477.3217.1 | 2 | ARC2 | 6X | 274.5 | 179 | 181 | 87 | Approved |
| 40826 | C.D. | Rx1 | PELV\_45 | 1.2.246.352.71.5.40826.3233.1 | 1 | ARC1 | 6X | 276.2 | 181 | 179 | 92 | Approved |
| 40826 | C.D. | Rx1 | PELV\_45 | 1.2.246.352.71.5.40826.3233.1 | 2 | ARC2 | 6X | 262.6 | 179 | 181 | 88 | Approved |
| 40873 | Y.Z. | Rx1 | MEDIA\_30 | 1.2.246.352.71.5.40873.3303.1 | 1 | ARC1 | 6X | 172.9 | 181 | 179 | 104 | Approved |
| 40873 | Y.Z. | Rx1 | MEDIA\_30 | 1.2.246.352.71.5.40873.3303.1 | 2 | ARC2 | 6X | 165.3 | 179 | 181 | 96 | Approved |

**Sheet: Treatment history**

| MRN | Initials | Rx | Plan | UID (end) | Fx | Date | Time | Beam no. | Beam | MU | Bolus | Status | RTT 1 | RTT 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 1 | 05/04/2026 | 07:33 | 1 | ARC1 | 188.4 |   | Complete | JW | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 1 | 05/04/2026 | 07:34 | 2 | ARC2 | 176.2 |   | Complete | JW | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 2 | 05/04/2026 | 14:05 | 1 | ARC1 | 188.4 |   | Complete | JM | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 2 | 05/04/2026 | 14:06 | 2 | ARC2 | 176.2 |   | Complete | JM | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 3 | 05/05/2026 | 07:32 | 1 | ARC1 | 188.4 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 3 | 05/05/2026 | 07:33 | 2 | ARC2 | 176.2 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 4 | 05/05/2026 | 14:03 | 1 | ARC1 | 188.4 |   | Complete | JM | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 4 | 05/05/2026 | 14:04 | 2 | ARC2 | 176.2 |   | Complete | JM | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 5 | 05/06/2026 | 07:33 | 1 | ARC1 | 188.4 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 5 | 05/06/2026 | 07:34 | 2 | ARC2 | 176.2 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 6 | 05/06/2026 | 14:05 | 1 | ARC1 | 188.4 |   | Complete | JM | JW |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 6 | 05/06/2026 | 14:06 | 2 | ARC2 | 176.2 |   | Complete | JM | JW |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 7 | 05/07/2026 | 07:33 | 1 | ARC1 | 188.4 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 7 | 05/07/2026 | 07:34 | 2 | ARC2 | 176.2 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 8 | 05/07/2026 | 14:02 | 1 | ARC1 | 188.4 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 8 | 05/07/2026 | 14:03 | 2 | ARC2 | 176.2 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 9 | 05/08/2026 | 07:32 | 1 | ARC1 | 188.4 |   | Complete | JW | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 9 | 05/08/2026 | 07:33 | 2 | ARC2 | 176.2 |   | Complete | JW | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 10 | 05/08/2026 | 14:05 | 1 | ARC1 | 188.4 |   | Complete | JM | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 10 | 05/08/2026 | 14:06 | 2 | ARC2 | 176.2 |   | Complete | JM | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 11 | 05/11/2026 | 07:33 | 1 | ARC1 | 188.4 |   | Complete | JM | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 11 | 05/11/2026 | 07:34 | 2 | ARC2 | 176.2 |   | Complete | JM | MP |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 12 | 05/11/2026 | 14:03 | 1 | ARC1 | 188.4 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 12 | 05/11/2026 | 14:04 | 2 | ARC2 | 176.2 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 13 | 05/12/2026 | 07:33 | 1 | ARC1 | 188.4 |   | Complete | MP | JM |
| 40212 | D.K. | Rx1 | RHILUM\_45 | 3308.1 | 13 | 05/12/2026 | 07:34 | 2 | ARC2 | 176.2 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 1 | 04/13/2026 | 14:21 | 1 | ARC1 | 288.9 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 1 | 04/13/2026 | 14:22 | 2 | ARC2 | 274.5 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 2 | 04/14/2026 | 14:22 | 1 | ARC1 | 288.9 |   | Complete | JM | JW |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 2 | 04/14/2026 | 14:23 | 2 | ARC2 | 274.5 |   | Complete | JM | JW |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 3 | 04/15/2026 | 14:23 | 1 | ARC1 | 288.9 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 3 | 04/15/2026 | 14:24 | 2 | ARC2 | 274.5 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 4 | 04/16/2026 | 14:24 | 1 | ARC1 | 288.9 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 4 | 04/16/2026 | 14:25 | 2 | ARC2 | 274.5 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 5 | 04/17/2026 | 14:22 | 1 | ARC1 | 288.9 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 5 | 04/17/2026 | 14:23 | 2 | ARC2 | 274.5 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 6 | 04/20/2026 | 14:20 | 1 | ARC1 | 288.9 |   | Complete | JW | MP |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 6 | 04/20/2026 | 14:21 | 2 | ARC2 | 274.5 |   | Complete | JW | MP |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 7 | 04/21/2026 | 14:24 | 1 | ARC1 | 288.9 |   | Complete | JM | MP |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 7 | 04/21/2026 | 14:25 | 2 | ARC2 | 274.5 |   | Complete | JM | MP |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 8 | 04/22/2026 | 14:23 | 1 | ARC1 | 288.9 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 8 | 04/22/2026 | 14:24 | 2 | ARC2 | 274.5 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 9 | 04/23/2026 | 14:20 | 1 | ARC1 | 288.9 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 9 | 04/23/2026 | 14:21 | 2 | ARC2 | 274.5 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 10 | 04/24/2026 | 14:20 | 1 | ARC1 | 288.9 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 10 | 04/24/2026 | 14:21 | 2 | ARC2 | 274.5 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 11 | 05/01/2026 | 14:20 | 1 | ARC1 | 288.9 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 11 | 05/01/2026 | 14:21 | 2 | ARC2 | 274.5 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 12 | 05/04/2026 | 14:20 | 1 | ARC1 | 288.9 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 12 | 05/04/2026 | 14:21 | 2 | ARC2 | 274.5 |   | Complete | MP | JM |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 13 | 05/05/2026 | 14:25 | 1 | ARC1 | 288.9 |   | Complete | JM | JW |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 13 | 05/05/2026 | 14:26 | 2 | ARC2 | 274.5 |   | Complete | JM | JW |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 14 | 05/06/2026 | 14:21 | 1 | ARC1 | 288.9 |   | Complete | JW | MP |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 14 | 05/06/2026 | 14:22 | 2 | ARC2 | 274.5 |   | Complete | JW | MP |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 15 | 05/07/2026 | 14:21 | 1 | ARC1 | 288.9 |   | Complete | JM | JW |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 15 | 05/07/2026 | 14:22 | 2 | ARC2 | 274.5 |   | Complete | JM | JW |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 16 | 05/08/2026 | 14:20 | 1 | ARC1 | 288.9 |   | Complete | JM | JW |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 16 | 05/08/2026 | 14:21 | 2 | ARC2 | 274.5 |   | Complete | JM | JW |
| 40477 | E.V. | Rx1 | CERV\_45 | 3217.1 | 17 | 05/11/2026 | 14:24 | 1 | ARC1 | 288.9 |   | Complete | MP | JM |

… (513 more rows in the original file)

**Sheet: Tally**

| MRN | Initials | Rx | Site | Fx prescribed | Fx delivered | Dose delivered | Dose prescribed | Last treatment |
|---|---|---|---|---|---|---|---|---|
| 40212 | D.K. | Rx1 | R hilum/mediastinum | 30 | 13 | 1950 | 4500 | 05/12/2026 |
| 40718 | R.M. | Rx1 | Prostate/prox SV | 28 | 17 | 4250 | 7000 | 05/12/2026 |
| 40688 | A.G. | Rx1 | LUL/mediastinum | 30 | 12 | 2400 | 6000 | 05/12/2026 |
| 40781 | R.M. | Rx1 | Prostate bed | 37 | 22 | 3960 | 6660 | 05/12/2026 |
| 40799 | N.P. | Rx1 | L sphenoid wing | 30 | 11 | 1980 | 5400 | 05/12/2026 |
| 40811 | G.F. | Rx1 | R hip/prox femur | 10 | 6 | 1800 | 3000 | 05/12/2026 |
| 40621 | T.W. | Rx1 | Distal esophagus | 28 | 15 | 2700 | 5040 | 05/12/2026 |
| 40590 | V.Q. | Rx1 | Pelvis | 25 | 11 | 1980 | 4500 | 05/11/2026 |
| 40590 | V.Q. | Rx2 | Presacral boost | 3 | 0 | 0 | 540 |   |
| 40655 | L.T. | Rx1 | RLL nodule (SBRT) | 5 | 2 | 2000 | 5000 | 05/07/2026 |
| 40533 | J.B. | Rx1 | L whole breast | 16 | 14 | 3724 | 4256 | 05/11/2026 |
| 40533 | J.B. | Rx2 | L lumpectomy bed boost | 5 | 0 | 0 | 1000 |   |
| 40569 | M.C. | Rx1 | R chest wall | 25 | 14 | 2800 | 5000 | 05/11/2026 |
| 40569 | M.C. | Rx2 | R SCV/axilla | 25 | 14 | 2800 | 5000 | 05/11/2026 |
| 40850 | H.L. | Rx1 | L whole breast | 15 | 0 | 0 | 4005 |   |
| 40602 | P.S. | Rx1 | Oropharynx/bilat neck | 35 | 17 | 3400 | 7000 | 05/11/2026 |
| 40759 | S.O. | Rx1 | Oral cavity/bilat neck | 30 | 16 | 3200 | 6000 | 05/11/2026 |
| 40698 | F.R. | Rx1 | Prostate/SV + nodes | 28 | 13 | 3250 | 7000 | 05/11/2026 |
| 40835 | B.N. | Rx1 | R whole breast | 16 | 8 | 2128 | 4256 | 05/11/2026 |
| 40477 | E.V. | Rx1 | Pelvis + nodes | 25 | 17 | 3060 | 4500 | 05/11/2026 |
| 40826 | C.D. | Rx1 | Pelvis/vault | 25 | 19 | 3420 | 4500 | 05/11/2026 |
| 40873 | Y.Z. | Rx1 | Mediastinum ISRT | 15 | 7 | 1400 | 3000 | 05/11/2026 |

**Sheet: Journal**

| MRN | Date | By | Entry |
|---|---|---|---|
| 40212 | 05/04/2026 | JM | BID start. AM 07:30 / PM 14:00 |
| 40477 | 04/27/2026 | MP | RT held per Dr. Morrison, ANC 0.4 |
| 40477 | 04/28/2026 | JM | RT held, ANC 0.5 |
| 40477 | 04/29/2026 | JM | RT held, admitted overnight, febrile |
| 40477 | 04/30/2026 | MP | RT held. Dr. Morrison OK to resume tomorrow if ANC &gt;1.0 |
| 40477 | 05/01/2026 | MP | ANC 1.3, resumed |
| 40533 | 04/22/2026 | JW | DIBH coached, tolerating well |
| 40533 | 05/07/2026 | JM | Boost sim and cutout done. Boost plan LBST\_E9 approved |
| 40569 | 04/22/2026 | JM | Bolus fitted, 5 mm superflab, day 1 bolus ON |
| 40569 | 05/08/2026 | JW | Gr 2 erythema, MD aware, continue bolus as ordered |
| 40602 | 05/05/2026 | MP | Mask loose at chin, 9 lb weight loss. Dr. Williamson requests re-CT |
| 40602 | 05/07/2026 | JW | Re-CT done. Continue current plan until new plan ready |
| 40621 | 04/29/2026 | JW | J-tube in. Wt stable |
| 40655 | 05/05/2026 | MP | SBRT fx 1, K. Luna at console, CBCT ok |
| 40655 | 05/07/2026 | MP | SBRT fx 2, K. Luna at console |
| 40688 | 05/06/2026 | JM | Cough worse lying flat, O2 sat 94% |
| 40759 | 05/01/2026 | MP | PEG placed |
| 40781 | 04/20/2026 | JM | Bladder filling low, repeat CBCT |
| 40799 | 05/11/2026 | JW | Headaches, Dr. Williamson aware |
| 40811 | 05/05/2026 | JM | Pain 8/10, premedicated |

**Sheet: Archive (closed)**

| MRN (before 2026 renumbering) | Initials | DOB | Sex | Course | Site | Dose/fx | Fx delivered | Dose delivered | Start | End | Technique | Status | Extent / notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 32476 | B.C. | 02/11/1938 | F | C1 | Pancreas | 180 | 28 | 5040 | 02/27/2023 | 04/05/2023 | VMAT | Completed |   |
| 31546 | B.D. | 06/20/1953 | F | C1 | R whole breast | 267 | 15 | 4005 | 08/04/2022 | 08/24/2022 | 3D tangents | Completed |   |
| 30285 | B.K. | 02/01/1942 | F | C1 | LLL nodule (SBRT) | 1000 | 5 | 5000 | 01/11/2021 | 01/15/2021 | VMAT SBRT | Completed |   |
| 32739 | B.M. | 04/26/1944 | F | C1 | Pancreas | 180 | 28 | 5040 | 07/25/2024 | 09/03/2024 | VMAT | Completed |   |
| 34435 | B.W. | 04/28/1961 | M | C1 | Sacrum | 300 | 10 | 3000 | 04/14/2025 | 04/25/2025 | 3D PA/lats | Completed |   |
| 33454 | F.C. | 10/05/1940 | M | C1 | L-spine L2-L4 | 400 | 5 | 2000 | 07/24/2024 | 07/30/2024 | 3D AP/PA | Completed |   |
| 33520 | G.F. | 12/14/1946 | M | C1 | T11-L2 spine | 300 | 10 | 3000 | 02/10/2025 | 02/24/2025 | 3D AP/PA | Completed | Inf border L3 |
| 33128 | G.T. | 01/13/1975 | F | C1 | Bladder | 275 | 20 | 5500 | 05/23/2024 | 06/24/2024 | VMAT | Completed |   |
| 30182 | G.W. | 02/08/1966 | M | C1 | Larynx | 225 | 28 | 6300 | 10/04/2021 | 11/10/2021 | VMAT | Completed |   |
| 32845 | H.A. | 12/24/1957 | M | C1 | Whole brain | 300 | 10 | 3000 | 10/23/2024 | 11/05/2024 | 3D laterals | Completed |   |
| 33858 | H.A. | 06/10/1938 | F | C1 | L whole breast | 266 | 16 | 4256 | 10/17/2025 | 11/07/2025 | 3D tangents | Completed |   |
| 30188 | H.L. | 03/17/1964 | F | C1 | R whole breast | 200 | 25 | 5000 | 10/04/2021 | 11/08/2021 | 3D tangents | Completed | Medial border midline |
| 32384 | H.W. | 05/28/1961 | F | C1 | L-spine L2-L4 | 400 | 5 | 2000 | 02/22/2023 | 02/28/2023 | 3D AP/PA | Completed |   |
| 32727 | J.D. | 10/14/1966 | F | C1 | LLL nodule (SBRT) | 1000 | 5 | 5000 | 10/23/2024 | 10/29/2024 | VMAT SBRT | Completed |   |
| 31161 | J.T. | 10/24/1940 | M | C1 | L-spine L2-L4 | 400 | 5 | 2000 | 03/28/2022 | 04/01/2022 | 3D AP/PA | Completed |   |
| 33186 | K.R. | 06/27/1973 | M | C1 | Sacrum | 300 | 10 | 3000 | 02/19/2024 | 03/01/2024 | 3D PA/lats | Completed |   |
| 34074 | L.D. | 05/26/1964 | M | C1 | L scapula | 800 | 1 | 800 | 07/14/2025 | 07/14/2025 | 3D | Completed |   |
| 30110 | L.S. | 01/25/1970 | F | C1 | L whole breast | 266 | 16 | 4256 | 04/26/2021 | 05/17/2021 | 3D tangents | Completed |   |
| 31506 | L.S. | 06/11/1949 | F | C1 | LLL nodule (SBRT) | 1000 | 5 | 5000 | 03/11/2022 | 03/17/2022 | VMAT SBRT | Completed |   |
| 33174 | L.W. | 09/17/1954 | F | C1 | Bladder | 275 | 20 | 5500 | 08/14/2024 | 09/13/2024 | VMAT | Completed |   |
| 33525 | M.K. | 09/15/1965 | M | C1 | Larynx | 225 | 28 | 6300 | 05/21/2024 | 07/02/2024 | VMAT | Completed |   |
| 31350 | M.N. | 07/13/1945 | M | C1 | Whole brain | 300 | 10 | 3000 | 05/13/2022 | 05/31/2022 | 3D laterals | Completed |   |
| 31504 | M.T. | 05/26/1950 | M | C1 | Prostate bed | 180 | 37 | 6660 | 03/08/2022 | 04/27/2022 | VMAT | Completed |   |
| 33228 | M.T. | 12/05/1963 | F | C1 | Scalp | 250 | 20 | 5000 | 06/17/2024 | 07/15/2024 | Electron | Completed |   |
| 32470 | N.M. | 01/25/1967 | F | C1 | Bladder | 275 | 20 | 5500 | 03/23/2023 | 04/19/2023 | VMAT | Completed |   |
| 33968 | N.S. | 01/26/1941 | F | C1 | Pancreas | 180 | 28 | 5040 | 07/14/2025 | 08/20/2025 | VMAT | Completed |   |
| 30736 | P.B. | 01/28/1959 | F | C1 | Bladder | 275 | 20 | 5500 | 02/05/2021 | 03/04/2021 | VMAT | Completed |   |
| 33457 | P.C. | 03/23/1945 | F | C1 | Pancreas | 180 | 28 | 5040 | 07/29/2024 | 09/09/2024 | VMAT | Completed |   |
| 32307 | P.F. | 03/15/1973 | M | C1 | LLL nodule (SBRT) | 1000 | 5 | 5000 | 06/06/2023 | 06/12/2023 | VMAT SBRT | Completed |   |
| 31294 | P.P. | 03/09/1949 | M | C1 | Scalp | 250 | 20 | 5000 | 06/16/2022 | 07/14/2022 | Electron | Completed |   |
| 34156 | P.T. | 09/09/1956 | F | C1 | L whole breast | 266 | 16 | 4256 | 05/13/2025 | 06/09/2025 | 3D tangents | Completed |   |
| 32864 | R.C. | 11/12/1960 | M | C1 | Bladder | 275 | 20 | 5500 | 08/20/2024 | 09/19/2024 | VMAT | Completed |   |
| 34085 | R.C. | 08/16/1960 | M | C1 | Scalp | 250 | 20 | 5000 | 01/10/2025 | 02/06/2025 | Electron | Completed |   |
| 31724 | S.A. | 08/23/1966 | M | C1 | Prostate | 250 | 28 | 7000 | 05/12/2022 | 06/23/2022 | VMAT | Completed |   |
| 31399 | S.D. | 06/09/1959 | M | C1 | Whole brain | 300 | 10 | 3000 | 08/19/2022 | 09/06/2022 | 3D laterals | Completed |   |
| 34102 | S.O. | 11/30/1970 | F | C1 | L breast | 266 | 16 | 4256 | 05/05/2025 | 05/27/2025 | 3D tangents | Completed |   |
| 30741 | T.B. | 04/22/1958 | F | C1 | R whole breast | 267 | 15 | 4005 | 01/20/2021 | 02/09/2021 | 3D tangents | Completed |   |
| 34191 | T.B. | 05/12/1975 | F | C1 | L whole breast | 266 | 16 | 4256 | 05/26/2025 | 06/19/2025 | 3D tangents | Completed |   |
| 30523 | T.H. | 06/27/1974 | M | C1 | LLL nodule (SBRT) | 1000 | 5 | 5000 | 08/17/2021 | 08/23/2021 | VMAT SBRT | Completed |   |
| 33283 | V.F. | 12/24/1943 | F | C1 | L-spine L2-L4 | 400 | 5 | 2000 | 06/18/2024 | 06/24/2024 | 3D AP/PA | Completed |   |
| 30481 | W.A. | 07/19/1973 | F | C1 | Pelvis (rectum) | 180 | 28 | 5040 | 02/08/2021 | 03/17/2021 | VMAT | Completed |   |
| 34033 | W.F. | 04/11/1974 | M | C1 | Prostate bed | 180 | 37 | 6660 | 04/08/2025 | 06/03/2025 | VMAT | Completed |   |
| 30447 | W.H. | 07/14/1942 | M | C1 | Prostate | 250 | 28 | 7000 | 03/06/2023 | 04/13/2023 | VMAT | Completed |   |
| 31906 | W.H. | 03/22/1958 | M | C1 | RUL lung/mediastinum | 200 | 30 | 6000 | 08/05/2024 | 09/16/2024 | VMAT | Completed | PTV sup-inf T3-T8. Cord Dmax 41.6 Gy at T7 |

## backentry\_template.xlsx

[Open the file](inputs/backentry_template.xlsx) · Excel workbook, 6 KB

**Sheet: BackEntry**

| Line | MRN | Initials | Rx | Plan | Plan UID (end) | Date delivered | Time on | Fx no. in Rx | Fx no. on sheet | Beam | MU planned | MU delivered | Session dose (cGy) | RTT 1 | RTT 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: DoseToDate**

| MRN | Initials | Rx | Site | Dose/fx (cGy) | Fx prescribed | Fx in R&amp;V at restore | Fx added | Fx delivered to date | Dose to date (cGy) | Fx remaining | Next session (date) | Next session (plan, fx no.) | Projected last treatment | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## downtime\_orders\_and\_plans.pdf

[Open the file](inputs/downtime_orders_and_plans.pdf) · PDF, 26 KB

```
--- page 1 of 6 ---
Sycamore Canyon Radiation Oncology
PAPER ORDER (R&V DOWNTIME)
Form RO-017B
Patient:
P.S. MRN 40602 DOB 09/29/1963
Date/time:
05/12/2026 15:40
Physician:
Dr. Carmen Williamson
Site:
Oropharynx/bilat neck
Order:
Adaptive replan approved. Weight loss, mask loose, see re-CT 5/7.
Start new plan HN_70 (UID ending 3244.3) at fraction 19, Wed 5/13. Do not use the old plan (UID
ending 3244.2) after fraction 18.
Total stays 70 Gy in 35 fx. New plan written for 17 fractions, fx 19 to 35. Same dose per fraction, same
three dose levels.
Physics QA tonight, please.
Signed:
Carmen Williamson MD

--- page 2 of 6 ---
Sycamore Canyon Radiation Oncology
TREATMENT PLAN REPORT
Printed 05/12/2026 15:22   Page 1 of 1
Patient
P.S.   MRN 40602   DOB 09/29/1963
Plan
HN_70
Plan UID
1.2.246.352.71.5.40602.3244.3
Image set
CT 05/07/2026 (re-CT)
Technique
VMAT, 2 arcs, 6X, LA1
Prescription
200 cGy x 17 fx = 3400 cGy to PTV 70 (fx 19 to 35)
Dose levels per fx
PTV 70 200 cGy   PTV 63 180 cGy   PTV 56 160 cGy
Approved
C. Williamson MD 05/12/2026 15:31
Physics check
K. Luna 05/12/2026 18:05
Beam
Energy
Gantry start
Gantry stop
MU
Dose at Rx point per fx
ARC1
6X
181.0
179.0
261.3
102 cGy
ARC2
6X
179.0
181.0
243.9
98 cGy
Plan comparison, all values scaled to 35 fractions (Gy)
Structure
3244.2 on planning CT
3244.2 recalculated on re-CT
3244.3 on re-CT
PTV 70 D95
70.1
66.8
70.0
PTV 56 D95
56.3
53.9
56.1
Spinal cord Dmax
41.8
48.9
40.6
R parotid mean
25.1
33.4
26.0
L parotid mean
24.4
28.7
24.9
Larynx mean
38.2
39.5
37.9

--- page 3 of 6 ---
Sycamore Canyon Radiation Oncology
PAPER ORDER (R&V DOWNTIME)
Form RO-017B
Patient:
G.F. MRN 40811 DOB 12/14/1946
Date/time:
05/13/2026 09:40
Physician:
Dr. Carmen Williamson
Site:
R hip/prox femur
Order:
Pt enrolling in hospice this week. Pain already better.
Finish at 8 fractions (24 Gy). Last treatment Thu 5/14. Cancel the rest.
Signed:
Carmen Williamson MD

--- page 4 of 6 ---
Sycamore Canyon Radiation Oncology
PAPER ORDER (R&V DOWNTIME)
Form RO-017B
Patient:
N.P. MRN 40799 DOB 04/30/1967
Date/time:
05/14/2026 16:10
Physician:
Dr. Carmen Williamson
Site:
L sphenoid wing
Order:
Seen in ED this morning, home now. Dexamethasone up to 4 mg BID.
OK to resume RT Fri 5/15. No change to Rx.
Signed:
Carmen Williamson MD

--- page 5 of 6 ---
Sycamore Canyon Radiation Oncology
PAPER ORDER (R&V DOWNTIME)
Form RO-017B
Patient:
W.H. MRN 40744 DOB 03/22/1958
Date/time:
05/14/2026 10:20
Physician:
Dr. Charles Morrison
Diagnosis:
Cord compression T8, progressing NSCLC. MRI 5/13, epidural disease T7-T9. Not a
surgical candidate per neurosurgery.
Prior RT:
none known (pt poor historian, R&V down)
Order:
Emergency start today. AP/PA, T6 to T10, 10X, hand calc.
20 Gy in 5 fractions, 4 Gy per fraction to mid vertebral body T8. Thu, Fri, then Mon to Wed.
Dex 10 mg then 4 mg q6h.
Signed:
Charles Morrison MD

--- page 6 of 6 ---
Sycamore Canyon Radiation Oncology
MANUAL MU CALCULATION
Form RO-017C
Patient
W.H.   MRN 40744   DOB 03/22/1958
Site
T-spine, field T6 to T10, 10 x 16 cm
Setup
Isocentric AP/PA, 10X, 100 cm SAD, separation 22 cm, calc point 8 cm from posterior skin
Prescription
400 cGy x 5 = 2000 cGy at calc point, equal dose per beam
Beam
Depth (cm)
Eq. sq. (cm)
Scp
TMR
(102.5/100)^2
Dose (cGy)
MU
AP
14.0
12.3
1.030
0.755
1.0506
200
244.8
PA
8.0
12.3
1.030
0.885
1.0506
200
208.8
Dose at cord
396 cGy per fx (6 cm from posterior skin)
Calculated
K. Luna 05/14/2026 10:55
Second check
J. Washington 05/14/2026 11:10
```

## downtime\_treatment\_sheets\_0512-0515.pdf

[Open the file](inputs/downtime_treatment_sheets_0512-0515.pdf) · PDF, 82 KB

```
--- page 1 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 1 of 20
MRN: 40212
Initials: D.K.
DOB: 11/02/1958
Physician: Dr. Morrison
Site: R hilum/mediastinum
Rx: 45 Gy / 30 fx
Fx delivered through 05/11 (weekly chart check printout): 12
Rx note: Twice daily, concurrent cis/etop
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
~07:30 13
RHILUM_45
364.6
150
1950
MP
JM
before crash, filled in after
05/12
14:10
14
RHILUM_45
364.6
150
2100
JM
JW
05/13
07:32
15
RHILUM_45
364.6
150
2250
JM
MP
skin ok
05/13
JM
machine down, not treated (pm)
05/14
10:42
16
RHILUM_45
364.6
150
2400
JW
MP
late, transport
05/14
14:05
17
RHILUM_45
364.6
150
2550
JW
MP
pt in at usual pm time
05/15
07:32
18
RHILUM_45
364.6
150
2700
MP
JM
vac-lok ok
05/15
14:03
19
RHILUM_45
364.6
150
2850
JW
MP
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 2 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 2 of 20
MRN: 40718
Initials: R.M.
DOB: 06/19/1951
Physician: Dr. Morrison
Site: Prostate/prox SV
Rx: 70 Gy / 28 fx
Fx delivered through 05/11 (weekly chart check printout): 16
Rx note: Full bladder, empty rectum
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
~07:45 17
PROS_70
702.4
250
4250
MP
JM
before crash, filled in after
05/13
07:50
18
PROS_70
702.4
250
4500
JM
JW
05/13
08:21
19
PROS_70
611.8
250
4750
MP
JM
CBCT x2, bladder low
05/14
07:47
20
PROS_70
702.4
250
5000
MP
JM
05/15
07:48
21
PROS_70
702.4
250
5250
JW
MP
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 3 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 3 of 20
MRN: 40688
Initials: A.G.
DOB: 01/27/1955
Physician: Dr. Williamson
Site: LUL/mediastinum
Rx: 60 Gy / 30 fx
Fx delivered through 05/11 (weekly chart check printout): 11
Rx note: Concurrent carbo/taxol weekly
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
~08:00 12
LLUNG_60
500.0
200
2400
MP
JM
before crash, filled in after
05/13
08:05
13
LLUNG_60
500.0
200
2600
JW
MP
sm shift L 0.3
05/14
08:00
14
LLUNG_60
355.4
200
2800
MP
JM
arc 2 dropped, MLC intlk. pt coughing/SOB, off table. Finish tmrw
05/15
08:03
15
LLUNG_60
500.0
200
3000
MP
JM
tx ok, O2 on
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 4 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 4 of 20
MRN: 40781
Initials: R.M.
DOB: 09/08/1953
Physician: Dr. Morrison
Site: Prostate bed
Rx: 66.6 Gy / 37 fx
Fx delivered through 05/11 (weekly chart check printout): 21
Rx note: Full bladder
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
~08:20 22
PBED_66
611.8
180
3960
MP
JM
before crash, filled in after
05/14
08:20
23
PBED_66
611.8
180
4140
MP
JM
pt ok
05/15
08:24
24
PBED_66
611.8
180
4320
JW
MP
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 5 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 5 of 20
MRN: 40799
Initials: N.P.
DOB: 04/30/1967
Physician: Dr. Williamson
Site: L sphenoid wing
Rx: 54 Gy / 30 fx
Fx delivered through 05/11 (weekly chart check printout): 10
Rx note: -
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
~08:35 11
BRAIN_54
322.6
180
1980
MP
JM
before crash, filled in after
05/13
08:39
12
BRAIN_54
322.6
180
2160
MP
JM
05/14
13
BRAIN_54
322.6
180
2340
JM
05/15
08:37
14
BRAIN_54
322.6
180
2520
MP
JM
vac-lok ok
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 6 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 6 of 20
MRN: 40811
Initials: G.F.
DOB: 12/14/1946
Physician: Dr. Williamson
Site: R hip/prox femur
Rx: 30 Gy / 10 fx
Fx delivered through 05/11 (weekly chart check printout): 5
Rx note: Palliative
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
~08:50 6
RHIP_30
349.9
300
1800
MP
JM
before crash, filled in after
05/13
08:51
7
RHIP_30
349.9
300
2100
JM
JW
05/14
08:53
8
RHIP_30
349.9
300
2400
MP
JM
last tx per Dr. W, pt to f/u w/ hospice
05/15
no tx, see order
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 7 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 7 of 20
MRN: 40621
Initials: T.W.
DOB: 08/21/1949
Physician: Dr. Morrison
Site: Distal esophagus
Rx: 50.4 Gy / 28 fx
Fx delivered through 05/11 (weekly chart check printout): 14
Rx note: Concurrent chemo
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
~09:05 15
ESO_50
343.3
180
2700
MP
JM
before crash, filled in after
05/13
09:06
16
ESO_50
343.3
180
2880
JW
MP
05/14
09:10
17
ESO_50
343.3
180
3060
MP
JM
cough, beam off on LAO, resumed
05/15
09:09
18
ESO_50
343.3
180
3240
JM
JW
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 8 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 8 of 20
MRN: 40590
Initials: V.Q.
DOB: 02/11/1962
Physician: Dr. Williamson
Site: Pelvis / Presacral boost
Rx: 45 Gy / 25 fx; 5.4 Gy / 3 fx
Fx delivered through 05/11 (weekly chart check printout): 11
Rx note: Concurrent capecitabine. Prone/belly board
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/13
09:31
12
PELV_45
526.4
180
2160
JM
MP
skin ok
05/14
09:34
13
PELV_45
526.4
180
2340
JM
MP
skin ok
05/15
09:31
14
PELV_45
526.4
180
2520
JW
MP
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 9 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 9 of 20
MRN: 40655
Initials: L.T.
DOB: 07/03/1944
Physician: Dr. Morrison
Site: RLL nodule (SBRT)
Rx: 50 Gy / 5 fx
Fx delivered through 05/11 (weekly chart check printout): 2
Rx note: SBRT, Tue/Thu. Physicist at console each fx
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/14
09:50
3
RLL_SBRT
2680.4
1000
3000
JM
JW
K. Luna at console, CBCT ok
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 10 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 10 of 20
MRN: 40533
Initials: J.B.
DOB: 10/10/1960
Physician: Dr. Williamson
Site: L whole breast / L lumpectomy bed boost
Rx: 42.56 Gy / 16 fx; 10 Gy / 5 fx
Fx delivered through 05/11 (weekly chart check printout): 14
Rx note: DIBH
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/13
10:16
15
LBRST_42
310.0
266
3990
MP
JM
05/14
10:19
16
LBRST_42
310.0
266
4256
JM
JW
LAST tangents
05/15
10:15
1 (boost) LBST_E9
228.0
222
222
JW
MP
cutout 2 checked, e- cone 10x10
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 11 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 11 of 20
MRN: 40569
Initials: M.C.
DOB: 05/05/1971
Physician: Dr. Williamson
Site: R chest wall / R SCV/axilla
Rx: 50 Gy / 25 fx; 50 Gy / 25 fx
Fx delivered through 05/11 (weekly chart check printout): 14
Rx note: 5 mm bolus to chest wall every other fraction, starting fx 1
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/13
10:33
15
CW + SCV
461.1
200
3000
Y
MP
JM
skin gr 2
05/14
10:30
16
CW + SCV
461.1
200
3200
N
MP
JM
05/15
10:34
17
CW + SCV
461.1
200
3400
Y
MP
JM
aquaphor given
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 12 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 12 of 20
MRN: 40850
Initials: H.L.
DOB: 03/17/1964
Physician: Dr. Williamson
Site: L whole breast
Rx: 40.05 Gy / 15 fx
Fx delivered through 05/11 (weekly chart check printout): new start
Rx note: DIBH. No boost
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/13
11:00
1
LBRST_40
302.5
267
267
MP
JM
new start, ports ok, DIBH coached
05/14
11:01
2
LBRST_40
302.5
267
534
JM
MP
05/15
11:00
3
LBRST_40
302.5
267
801
MP
JM
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 13 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 13 of 20
MRN: 40602
Initials: P.S.
DOB: 09/29/1963
Physician: Dr. Williamson
Site: Oropharynx/bilat neck
Rx: 70 Gy / 35 fx
Fx delivered through 05/11 (weekly chart check printout): 17
Rx note: SIB 70/63/56. Concurrent cisplatin
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
13:05
18
HN_70
484.7
200
3600
MP
JM
late start, R&V down
05/13
11:18
19
HN_70 new
484.7
200
3800
JW
MP
1st day new plan, CBCT ok
05/14
11:18
20
HN_70 new
484.7
200
4000
MP
JM
CBCT ok, mask ok
05/15
11:19
21
HN_70 new
505.2
200
4200
MP
JM
plan re-imported this am
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 14 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 14 of 20
MRN: 40744
Initials: W.H.
DOB: 03/22/1958
Physician: Dr. Morrison
Site: T-spine T7-T9
Rx: 20 Gy / 5 fx
Fx delivered through 05/11 (weekly chart check printout): new start
Rx note: Emergency start
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/14
11:38
1
TSPINE_20
453.6
400
400
JM
MP
light field + MV port ok, Dr. M at machine
05/15
11:39
2
TSPINE_20
453.6
400
800
MP
JM
pain better, legs same
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 15 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 15 of 20
MRN: 40759
Initials: S.O.
DOB: 08/08/1957
Physician: Dr. Williamson
Site: Oral cavity/bilat neck
Rx: 60 Gy / 30 fx
Fx delivered through 05/11 (weekly chart check printout): 16
Rx note: SIB 60/54
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
13:22
17
ORAL_60
468.2
200
3400
MP
JM
sm shift L 0.3
05/13
JM
machine down, not treated
05/14
13:18
18
ORAL_60
468.2
200
3600
MP
JM
CBCT, shift 0.2 cm ant
05/15
13:19
19
ORAL_60
468.2
200
3800
MP
JM
CBCT, shift 0.2 cm ant
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 16 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 16 of 20
MRN: 40698
Initials: F.R.
DOB: 04/04/1950
Physician: Dr. Morrison
Site: Prostate/SV + nodes
Rx: 70 Gy / 28 fx
Fx delivered through 05/11 (weekly chart check printout): 13
Rx note: SIB 70/50.4
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
13:38
14
PROSN_70
791.0
250
3500
JM
JW
pt ok
05/13
JM
machine down, not treated
05/14
13:34
15
PROSN_70
791.0
250
3750
JM
JW
pt ok
05/15
13:32
16
PROSN_70
791.0
250
4000
JM
MP
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 17 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 17 of 20
MRN: 40835
Initials: B.N.
DOB: 12/01/1966
Physician: Dr. Williamson
Site: R whole breast
Rx: 42.56 Gy / 16 fx
Fx delivered through 05/11 (weekly chart check printout): 8
Rx note: No boost
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
13:52
9
RBRST_42
311.0
266
2394
JW
MP
05/13
JM
machine down, not treated
05/14
13:48
10
RBRST_42
311.0
266
2660
JM
JW
skin ok
05/15
13:46
11
RBRST_42
311.0
266
2926
MP
JM
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 18 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 18 of 20
MRN: 40477
Initials: E.V.
DOB: 01/15/1979
Physician: Dr. Morrison
Site: Pelvis + nodes
Rx: 45 Gy / 25 fx
Fx delivered through 05/11 (weekly chart check printout): 17
Rx note: Weekly cisplatin
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
14:31
18
CERV_45
563.4
180
3240
MP
JM
05/13
JM
machine down, not treated
05/14
14:21
19
CERV_45
563.4
180
3420
MP
JM
05/15
14:24
20
CERV_45
563.4
180
3600
MP
JM
CBCT, shift 0.2 cm ant
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 19 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 19 of 20
MRN: 40826
Initials: C.D.
DOB: 06/06/1956
Physician: Dr. Morrison
Site: Pelvis/vault
Rx: 45 Gy / 25 fx
Fx delivered through 05/11 (weekly chart check printout): 19
Rx note: -
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
15:02
20
PELV_45
538.8
180
3600
JM
JW
05/13
JM
machine down, not treated
05/14
15:01
21
PELV_45
538.8
180
3780
MP
JM
pt ok
05/15
15:03
22
PELV_45
538.8
180
3960
JW
MP
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.

--- page 20 of 20 ---
Sycamore Canyon Radiation Oncology
DOWNTIME TREATMENT SHEET   LA1
Form RO-017A  rev 02/2026
Sheet 20 of 20
MRN: 40873
Initials: Y.Z.
DOB: 02/23/1988
Physician: Dr. Williamson
Site: Mediastinum ISRT
Rx: 30 Gy / 15 fx
Fx delivered through 05/11 (weekly chart check printout): 7
Rx note: DIBH
Date
Time
Fx #
Plan
MU total
Dose (cGy)
Cum. dose (cGy) Bolus
RTT 1
RTT 2
Comments
05/12
15:21
8
MEDIA_30
338.2
200
1600
JW
MP
05/13
JM
machine down, not treated
05/14
15:24
9
MEDIA_30
338.2
200
1800
JM
MP
pt ok
05/15
15:23
10
MEDIA_30
338.2
200
2000
MP
JM
CBCT, shift 0.2 cm ant
Two therapists initial each treatment. Therapists: JM J. Miller   MP M. Payne   JW J. Washington
MU total = sum of treatment beams read from console. File in chart after back-entry.
```
