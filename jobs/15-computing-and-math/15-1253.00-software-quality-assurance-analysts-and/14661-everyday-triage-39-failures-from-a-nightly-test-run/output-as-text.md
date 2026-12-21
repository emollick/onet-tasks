# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## triage\_2026-05-12\_rc2.xlsx

[Open the file](output/triage_2026-05-12_rc2.xlsx) · Excel workbook, 15 KB

**Sheet: Run**

| Nightly run | 2026-05-12 |
|---|---|
| Build | 4.18.0-rc2 |
| QA config | rev 41 |
| Started | 01:30:02 |
| Finished | 02:16:36 |
| Tests run | 190 |
| Passed | 151 |
| Failed | 36 |
| Errors in setup | 3 |
| Separate sources | 9 |
| Triaged by |   |
| Sent to triage call | 2026-05-12 14:00 |

**Sheet: Failures**

| TC | Test | Result | What the run shows | Source | Also | Evidence | New or known |
|---|---|---|---|---|---|---|---|
| APT-008 | test\_book\_single\_time | FAIL | HTTP 500 on POST /v1/appointments instead of 201 | S1 |   | app log 184-196, request 77c964b4: column "appt\_window\_end" does not exist. Deploy log 30: 0187 skipped | New |
| APT-009 | test\_book\_window | FAIL | HTTP 500 on POST /v1/appointments instead of 201 | S1 |   | app log 203-215, request 538af8b4: column "appt\_window\_end" does not exist. Deploy log 30: 0187 skipped | New |
| APT-010 | test\_fetch\_appointment | ERROR | Setup: HTTP 500 on POST /v1/appointments instead of 201 | S1 |   | app log 223-235, request b25c0cd2: column "appt\_window\_end" does not exist. Deploy log 30: 0187 skipped | New |
| APT-011 | test\_reschedule | ERROR | Setup: HTTP 500 on POST /v1/appointments instead of 201 | S1 |   | app log 242-254, request 58999045: column "appt\_window\_end" does not exist. Deploy log 30: 0187 skipped | New |
| APT-012 | test\_cancel | ERROR | Setup: HTTP 500 on POST /v1/appointments instead of 201 | S1 |   | app log 261-273, request 08ddfb4f: column "appt\_window\_end" does not exist. Deploy log 30: 0187 skipped | New |
| BIL-007 | test\_invoice\_total | FAIL | Invoice total 518.95, should be 507.89. Fuel taken at 31.4%; the expected total works back to 28.6% | S2 |   | app log 356, request 1b959079: fsc\_table=DOE\_US fsc\_pct=31.4. Key not found: app log 288 | New |
| BIL-008 | test\_invoice\_total | FAIL | Invoice total 715.06, should be 704.19. Fuel taken at 31.4%; the expected total works back to 28.6% | S2 |   | app log 367, request 3db5e22d: fsc\_table=DOE\_US fsc\_pct=31.4. Key not found: app log 288 | New |
| BIL-009 | test\_invoice\_total | FAIL | Invoice total 426.88, should be 417.78. Fuel taken at 31.4%; the expected total works back to 28.6% | S2 |   | app log 378, request d2c72366: fsc\_table=DOE\_US fsc\_pct=31.4. Key not found: app log 288 | New |
| BIL-010 | test\_invoice\_total | FAIL | Invoice total 968.18, should be 708.10. 5,000 lb rated at M2M, should be M5M, and fuel at 31.4% instead of 28.6% | S3 | S2 | app log 391, request 2b84670a: weight=5000 break=M2M fsc\_table=DOE\_US. With S3 alone corrected the total is 723.51, with S2 alone 947.55 | New |
| BIL-013 | test\_appointment\_charge\_is\_added | FAIL | HTTP 500 on POST /v1/appointments instead of 201 | S1 |   | app log 416-428, request 5f2a2bbb: column "appt\_window\_end" does not exist. Deploy log 30: 0187 skipped. The run stops at test\_billing.py:49. Not known: if the lines after it check an invoice total, the test will also meet S2. Read the rest of the test to settle it. | New |
| DOC-006 | test\_bol\_prints\_full\_consignee\_name | FAIL | Consignee printed as "Chattahoochee Industrial Suppl", cut at 30 characters | S8 |   | dockline/documents/bol.py:9 NAME\_WIDTH = 30. app log 558, request 8779993a | Known, DKL-2240 |
| EDI-012 | test\_status\_214\_is\_acknowledged | FAIL | 214 picked up ends PARKED, should be ACKNOWLEDGED | S5 |   | app log 606, 610, 614, msg 70447: certificate has expired, 3 of 3 attempts. Expiry date: app log 149 | New |
| EDI-013 | test\_status\_214\_is\_acknowledged | FAIL | 214 in transit ends PARKED, should be ACKNOWLEDGED | S5 |   | app log 628, 632, 636, msg 70448: certificate has expired, 3 of 3 attempts. Expiry date: app log 149 | New |
| EDI-014 | test\_status\_214\_is\_acknowledged | FAIL | 214 out for delivery ends PARKED, should be ACKNOWLEDGED | S5 |   | app log 649, 653, 658, msg 70449: certificate has expired, 3 of 3 attempts. Expiry date: app log 149 | New |
| EDI-015 | test\_status\_214\_is\_acknowledged | FAIL | 214 delivered ends PARKED, should be ACKNOWLEDGED | S5 |   | app log 671, 675, 679, msg 70450: certificate has expired, 3 of 3 attempts. Expiry date: app log 149 | New |
| EDI-020 | test\_invoice\_210\_is\_acknowledged | FAIL | 210 invoice ends PARKED, should be ACKNOWLEDGED | S5 |   | app log 731, 738, 743, msg 70457: certificate has expired, 3 of 3 attempts. Expiry date: app log 149 | New |
| EDI-022 | test\_accepted\_990\_is\_acknowledged | FAIL | 990 accept ends PARKED, should be ACKNOWLEDGED | S5 |   | app log 773, 777, 781, msg 70461: certificate has expired, 3 of 3 attempts. Expiry date: app log 149 | New |
| EDI-023 | test\_declined\_990\_is\_acknowledged | FAIL | 990 decline ends PARKED, should be ACKNOWLEDGED | S5 |   | app log 793, 797, 801, msg 70462: certificate has expired, 3 of 3 attempts. Expiry date: app log 149 | New |
| PKP-004 | test\_dock\_high\_pickup | FAIL | HTTP 422 on POST /v1/pickups instead of 201: ready\_date 2026-05-11 is before business date 2026-05-12 | S6 |   | app log 821, request d19d0343. Test posts pickup\_dock\_high.json as stored | New |
| PKP-005 | test\_liftgate\_pickup | FAIL | HTTP 422 on POST /v1/pickups instead of 201: ready\_date 2026-05-11 is before business date 2026-05-12 | S6 |   | app log 823, request d603b726. Test posts pickup\_liftgate.json as stored | New |
| PKP-010 | test\_assign\_driver | FAIL | HTTP 422 on POST /v1/pickups instead of 201: ready\_date 2026-05-11 is before business date 2026-05-12 | S6 |   | app log 832, request e670e377. Test posts pickup\_dock\_high.json as stored | New |
| PKP-013 | test\_board\_is\_in\_ready\_order | FAIL | HTTP 422 on POST /v1/pickups instead of 201: ready\_date 2026-05-11 is before business date 2026-05-12 | S6 |   | app log 840, request 6d842498. Test posts pickup\_dock\_high.json as stored | New |
| RAT-021 | test\_linehaul\_at\_break | FAIL | Linehaul 482.60, should be 360.62. 5,000 lb rated at M2M, should be M5M | S3 |   | app log 890, request 047d3bdf: weight=5000 break=M2M. dockline/rating/breaks.py:12 | New |
| RAT-022 | test\_linehaul\_at\_break | FAIL | Linehaul 163.73, should be 128.30. 1,000 lb rated at M5C, should be M1M | S3 |   | app log 892, request 8d851616: weight=1000 break=M5C. dockline/rating/breaks.py:12 | New |
| RAT-024 | test\_linehaul\_at\_break | FAIL | Linehaul 874.40, should be 662.40. 10,000 lb rated at M5M, should be M10M | S3 |   | app log 897, request 512eb852: weight=10000 break=M5M. dockline/rating/breaks.py:12 | New |
| RAT-026 | test\_linehaul\_at\_break | FAIL | Linehaul 118.43, should be 92.51. 500 lb rated at L5C, should be M5C | S3 |   | app log 901, request 9cdc42a4: weight=500 break=L5C. dockline/rating/breaks.py:12 | New |
| RAT-028 | test\_total\_with\_fuel | FAIL | Quote total 398.29, should be 389.48. Fuel taken at 31.0%; the expected total works back to 28.1% | S2 |   | app log 905, request 7af4ba5a: fsc\_table=DOE\_US fsc\_pct=31.0. Key not found: app log 288 | New |
| RAT-029 | test\_total\_with\_fuel | FAIL | Quote total 369.20, should be 361.26. Fuel taken at 30.2%; the expected total works back to 27.4% | S2 |   | app log 907, request aab55a47: fsc\_table=DOE\_US fsc\_pct=30.2. Key not found: app log 288 | New |
| RAT-030 | test\_total\_with\_fuel | FAIL | Quote total 529.41, should be 415.38. 2,000 lb rated at M1M, should be M2M, and fuel at 31.0% instead of 28.1% | S3 | S2 | app log 909, request 933a8595: weight=2000 break=M1M fsc\_table=DOE\_US. With S3 alone corrected the total is 424.78, with S2 alone 517.69 | New |
| RAT-031 | test\_total\_with\_fuel | FAIL | Quote total 477.32, should be 467.15. Fuel taken at 31.4%; the expected total works back to 28.6% | S2 |   | app log 911, request 251f1f0a: fsc\_table=DOE\_US fsc\_pct=31.4. Key not found: app log 288 | New |
| RAT-032 | test\_total\_with\_fuel | FAIL | Quote total 1,052.09, should be 1,028.80. Fuel taken at 31.0%; the expected total works back to 28.1% | S2 |   | app log 914, request d5fc7093: fsc\_table=DOE\_US fsc\_pct=31.0. Key not found: app log 288 | New |
| RAT-033 | test\_total\_with\_fuel | FAIL | Quote total 1,099.88, should be 1,076.45. Fuel taken at 31.4%; the expected total works back to 28.6% | S2 |   | app log 916, request 5118d21b: fsc\_table=DOE\_US fsc\_pct=31.4. Key not found: app log 288 | New |
| SHP-007 | test\_eta\_evening\_pickup | FAIL | ETA 2026-06-04, should be 2026-06-03, for a pickup on Tue 2 June 19:40 Central | S4 |   | app log 962, request 2c57758d: tz=UTC ship\_date=2026-06-03, one day late | New |
| SHP-008 | test\_eta\_evening\_pickup | FAIL | ETA 2026-06-08, should be 2026-06-05, for a pickup on Wed 3 June 20:25 Central | S4 |   | app log 965, request 9c9f35d8: tz=UTC ship\_date=2026-06-04, one day late | New |
| SHP-010 | test\_eta\_evening\_pickup | FAIL | ETA 2026-06-04, should be 2026-06-03, for a pickup on Mon 1 June 21:10 Central | S4 |   | app log 971, request abd0a9fc: tz=UTC ship\_date=2026-06-02, one day late | New |
| TRM-002 | test\_terminal\_for\_zip | FAIL | 35124 (Pelham) returns HSV, should be BHM | S9 |   | results\_2026-05-12.xml:722, app log 1004, request 18e3ed8c. zip\_terminal row for 351, as on Monday | Known, DKL-2256 |
| TRK-007 | test\_delivered\_date | FAIL | Delivered date 2026-06-05, should be 2026-06-04, for a delivery at 19:20 Central | S4 |   | app log 1075, request 646006da: at=2026-06-04T19:20:00-05:00 delivered\_date=2026-06-05. dockline-qa\_rev41.yaml:33 | New |
| TRK-009 | test\_tracking\_shows\_appointment | FAIL | HTTP 500 on POST /v1/appointments instead of 201 | S1 |   | app log 1091-1103, request 35a49ade: column "appt\_window\_end" does not exist. Deploy log 30: 0187 skipped | New |
| RPT-004 | test\_terminal\_manifest | FAIL | No answer within the 10 s client limit on GET /v1/reports/terminal-manifest/ATL. The server finished it after 11.2 s | S7 |   | app log 1142-1143, request 9fd02561: slow query 11249 ms on manifest\_history. app log 1141: pg\_dump reading the same table from 02:15:06. Points to S7, does not prove it. To settle: call the ATL manifest with no backup running, then during a pg\_dump, and compare times | New |

**Sheet: Sources**

| Ref | Layer | What broke | Where | First seen | Why this and not something else | Tests | Route to | Correct before rerun |
|---|---|---|---|---|---|---|---|---|
| S1 | Database | Migration 0187 was never applied, so delivery\_appointment has no appt\_window\_end column. rc2 writes that column on every booking, so every appointment booking fails. | migrations/0187\_appointment\_window.sql; table delivery\_appointment on pg-qa-01 | 2026-05-11 21:40:19, deploy log line 30 | The migrator skips any number below the current version. The 4.17.3 hotfix had already put 0188 in on 6 May; 0187 was written on 7 May. The skip counts as success (exit 0) and the smoke test does not book an appointment. Requests refused before the insert still answer correctly (APT-004 to 007). On … | 7 | Lisa Stone, copy Wanda Snyder | Rename migrations/0187\_appointment\_window.sql to 0190\_appointment\_window.sql (0189 is the highest in use), SQL unchanged, and correct the number in CHANGELOG.md. Needs a new build. After the deploy, check that the column exists.<br>Setting allow\_out\_of\_order: true would get 0187 into QA tonight, … |
| S2 | Configuration | rc2 reads the fuel table from a new key, rating.fuel\_surcharge.table. rev 41 still has the old key, rating.fsc\_table. The code falls back to the US average (DOE\_US) instead of Gulf Coast (DOE\_PADD3) and charges too much fuel.<br>BIL-010 and RAT-030 (under S3) need this too. | dockline-qa\_rev41.yaml:38; read by dockline/rating/engine.py:20 | 01:33:12, app log line 288 | The log names the missing key and then shows DOE\_US on all 63 ratings. Linehaul is right in all eight tests. Every expected total fits a fuel rate 2.8 or 2.9 points lower, whatever the tariff or weight. Key renamed in DKL-2281 (patch line 124); the new name is only in the example file (patch lines … | 8 | Wei Thomas, copy Wanda Snyder | In dockline-qa.yaml replace line 38, rating.fsc\_table: DOE\_PADD3, with rating.fuel\_surcharge.table: DOE\_PADD3 (table: nested under fuel\_surcharge:, as in dockline.example.yaml). Restart. Same change in the production file before 4.18 goes out. |
| S3 | Code | A shipment weighing exactly 500, 1,000, 2,000, 5,000 or 10,000 lb is rated one break too low, at the dearer rate. | dockline/rating/breaks.py:12 (import on line 2) | 01:35:12, app log line 391 | DKL-2277 replaced "weight &gt;= break\_min" with bisect\_left, which puts an equal weight below the break (patch lines 189-205). Only weights exactly on a break fail; RAT-001 to 020 are off the breaks and pass. RAT-023, 025 and 027 are on a break and pass only because SVML500 and C2188 then rate up … | 6 | Daniel Griffin, copy Wanda Snyder | dockline/rating/breaks.py: change bisect\_left to bisect\_right on lines 2 and 12. Needs a new build. |
| S4 | Configuration | The business time zone was changed from America/Chicago to UTC. Anything after 19:00 Central now counts as the next day, so ship date, ETA and delivered date move on. | dockline-qa\_rev41.yaml:33, calendar.timezone | 02:05:53, app log line 962 | Only evening times fail; daytime cases in the same files pass (SHP-001 to 006, TRK-006). rev 40 had America/Chicago, and the patch does not touch the date code. The example file calls this key the zone for every customer-facing date (patch line 108). SHP-009 also gets the wrong ship date (app log … | 4 | Wei Thomas | dockline-qa.yaml line 33: calendar.timezone back to America/Chicago. Restart. |
| S5 | Environment | The certificate on the AS2 partner stub expired on 2026-05-11 at 23:59:59 UTC (18:59:59 Central). DockLine refuses the connection, so nothing sent is acknowledged. | as2-stub.qa.shadesvalleymotor.com:8443 | 01:00:00, app log line 149 | Every send fails with "certificate has expired". Two changes look suspect but are not the cause. max\_attempts went from 5 to 3, but each attempt meets the same certificate. The new AS2-From header (DKL-2290) is never sent, because the connection fails first; the stub has therefore not seen it yet, … | 7 | Wei Thomas | Renew the certificate for CN=as2-stub.qa.shadesvalleymotor.com from the same internal CA and reload the stub. Leave edi.as2.max\_attempts at 3. Nothing to change in DockLine. |
| S6 | Test data | Two pickup payloads carry a fixed ready\_date of 2026-05-11. That was the run date on Monday; from Tuesday on it is in the past and DockLine is right to refuse it. | pickup\_dock\_high.json and pickup\_liftgate.json, ready\_date | 01:52:58, app log line 821 | Pickups that post a current date pass (PKP-001, 002, 008, 011, 014). Not S4: at 01:52 Central it is 12 May in UTC as well. No pickup code in the patch. The two files are not in the folder; the date is read from the refusal. Open them to confirm it is typed in.<br>Test files only; does not follow … | 4 | Billy Turner | In both files, stop storing ready\_date and have the test set it to run date + 1 (PKP-001 posts 2026-05-13 and passes). A new fixed date would fail again later. Check that PKP-013 still has its expected order. |
| S7 | Environment | POINTS TO, NOT PROVEN. The nightly backup starts at 02:15 and was reading manifest\_history while the Atlanta manifest report queried it. | dockline-qa\_rev41.yaml:64, maintenance.backup\_cron "15 2 \* \* \*" | 02:15:22, app log line 1142 | The query ran 02:15:11 to 02:15:22, inside the dump of that table (app log 1141-1144). BHM, MGM and NSH took 0.8 to 1.1 s outside it. Monday's run ended at 02:10:34, before the backup. Last night ran longer, about 7 minutes of it spent waiting on S5. Not excluded: Atlanta is simply a bigger … | 1 | Wei Thomas | Run the timing check first. If it confirms, dockline-qa.yaml line 64: backup\_cron from "15 2 \* \* \*" to "0 3 \* \* \*" (takes 48 s, clear of the 03:30 purge). With S5 corrected the run should finish before 02:15 again, so a pass on the rerun does not prove this. |
| S8 | Open defect | BOL layout cuts the consignee name at 30 characters. The BOL form allows 45. | dockline/documents/bol.py:9 | Carried from 2026-04-20 | Same result as Monday. DKL-2279 changed this file in rc2 but not the name width (patch line 283).<br>In the code, so 4.18 ships with it. Already planned for 4.19. | 1 | Anita Sims, copy Wanda Snyder | Nothing. Scheduled for 4.19 under DKL-2240. Will fail again on the rerun. |
| S9 | Open defect | ZIP prefix 351 is loaded against Huntsville in the terminal table. | table zip\_terminal, zip3 = 351 | Carried from 2026-04-27 | Same result as Monday. The other six ZIPs in the same test pass through the same query. Nothing in the patch touches the table.<br>Table data, not part of the build. | 1 | Lisa Stone | Nothing. Waiting on the corrected terminal file under DKL-2256. Will fail again on the rerun. |

**Sheet: Routing**

| Layer | Covers | Route to |
|---|---|---|
| Code | Rating, billing | Daniel Griffin |
| Code | Shipments, appointments, pickups, documents, tracking | Anita Sims |
| Code | EDI | Guadalupe Larson |
| Configuration | QA environment file | Wei Thomas |
| Environment | Servers, certificates, scheduled jobs, network, partner stubs | Wei Thomas |
| Database | Schema, migrations, reference tables | Lisa Stone |
| Test data | Test code, payload files, expected values | Billy Turner |
| Open defect | Already in the tracker. Give the DKL number. | Owner of the DKL item |
| Release | Anything that would also affect the production release | Copy Wanda Snyder |
