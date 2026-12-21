# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Release\_Test\_Record\_26.1.xlsx

[Open the file](output/Release_Test_Record_26.1.xlsx) · Excel workbook, 25 KB

**Sheet: Record**

| Release Test Record |   |
|---|---|
| Swan Creek Freight Lines, Inc.   Web Operations   Form WEB-F-014 rev 6, used with WEB-STD-014 |   |
| Release |   |
| Release | Customer portal 26.1 |
| Build tested | 26.1.0-rc4 |
| Environment | Preprod: stage-my.swancreekfreight.com, stage-api.swancreekfreight.com |
| Test date | 2026-01-17 |
| Planned production date | 2026-01-24 |
| Tests run by | David Austin |
| Record prepared by | Madison Henry |
| Baseline release | 25.4 |
| Integration |   |
| Cases planned | 66 |
| Cases run | 65 |
| Pass | 62 |
| Fail | 3 |
| Not run | 1 |
| Performance |   |
| Transactions tested | 11 |
| Pass | 9 |
| Fail | 2 |
| Passed with regression finding | 1 |
| Security configuration |   |
| Lines scored (N/A excluded) | 32 |
| Pass | 27 |
| Fail | 4 |
| Fail (waived) | 1 |
| Findings |   |
| Open, severity 1 | 1 |
| Open, severity 2 | 6 |
| Open, severity 3 | 5 |
| Waived | 1 |
| Closed this release | 1 |
| Gate |   |
| Gate result | Fail |
| Basis for gate result | Release 26.1 fails. One severity 1 finding is open, which fails a release under WEB-STD-014. When the same payment was submitted twice, it was accepted and posted to the customer's invoice twice. This happened on both attempts.<br>Six severity 2 findings are also open. Under load, one rate quote in … |
| Sign-off | Name and date |
| Prepared by | Madison Henry, 01/20/2026 |
| Reviewed by, Manager Web Operations |   |
| Accepted by, Release Manager |   |

**Sheet: Integration**

| Integration tests |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WEB-STD-014 section 4. One line per case. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Interface no. | Interface | Tier | Critical | Test | Expected | First run | Re-run | Final result | Severity | Finding no. | Notes and evidence |
| SSO-01 | IF-01 | Single sign-on (identity provider) | 1 | Y | Sign in with valid customer account | Session created, landing page for the right account | Pass |   | Pass |   |   | Passed in 2.77 s. portal\_26.1\_integration.xml |
| SSO-02 | IF-01 | Single sign-on (identity provider) | 1 | Y | Sign in with wrong password | Refused, generic message, no session | Pass |   | Pass |   |   | Passed in 3.22 s. portal\_26.1\_integration.xml |
| SSO-03 | IF-01 | Single sign-on (identity provider) | 1 | N | Multi-factor prompt on new device | Code requested before session is issued | Pass |   | Pass |   |   | Passed in 3.42 s. portal\_26.1\_integration.xml |
| SSO-04 | IF-01 | Single sign-on (identity provider) | 1 | N | Password reset link | Link issued, single use, expires in 30 min | Pass |   | Pass |   |   | Passed in 3.98 s. portal\_26.1\_integration.xml |
| SSO-05 | IF-01 | Single sign-on (identity provider) | 1 | Y | Role mapping: shipper / consignee / third party | Menu and data scope match the directory role | Pass |   | Pass |   |   | Passed in 3.21 s. portal\_26.1\_integration.xml |
| SSO-06 | IF-01 | Single sign-on (identity provider) | 1 | N | Sign out ends session at portal and identity provider | Back button and reused token both refused | Pass |   | Pass |   |   | Passed in 3.91 s. portal\_26.1\_integration.xml |
| TRK-01 | IF-02 | TMS shipment tracking | 1 | Y | Track by PRO number | Status, terminal and ETA match TMS record | Pass |   | Pass |   |   | Passed in 3.59 s. portal\_26.1\_integration.xml |
| TRK-02 | IF-02 | TMS shipment tracking | 1 | N | Track by customer PO number | All shipments on the PO returned | Pass |   | Pass |   |   | Passed in 3.35 s. portal\_26.1\_integration.xml |
| TRK-03 | IF-02 | TMS shipment tracking | 1 | N | Track 25 PROs in one request | 25 rows, order kept | Pass |   | Pass |   |   | Passed in 1.35 s. portal\_26.1\_integration.xml |
| TRK-04 | IF-02 | TMS shipment tracking | 1 | N | Unknown PRO number | Not-found message, HTTP 404 from service | Pass |   | Pass |   |   | Passed in 0.60 s. portal\_26.1\_integration.xml |
| TRK-05 | IF-02 | TMS shipment tracking | 1 | N | Delivered shipment shows receiver name and time | Matches TMS delivery event, local time | Pass |   | Pass |   |   | Passed in 1.00 s. portal\_26.1\_integration.xml |
| TRK-06 | IF-02 | TMS shipment tracking | 1 | N | Exception status (OS&amp;D) shown | Exception code and text match TMS | Pass |   | Pass |   |   | Passed in 1.81 s. portal\_26.1\_integration.xml |
| RTE-01 | IF-03 | Rating engine | 1 | Y | Standard LTL quote, customer tariff | Total equals rating engine total to the cent | Pass |   | Pass |   |   | Passed in 1.85 s. portal\_26.1\_integration.xml |
| RTE-02 | IF-03 | Rating engine | 1 | N | Quote with liftgate and residential accessorials | Accessorial lines present and priced | Pass |   | Pass |   |   | Passed in 0.79 s. portal\_26.1\_integration.xml |
| RTE-03 | IF-03 | Rating engine | 1 | N | Multi-class shipment | Each class rated, deficit weight applied | Pass |   | Pass |   |   | Passed in 1.35 s. portal\_26.1\_integration.xml |
| RTE-04 | IF-03 | Rating engine | 1 | N | Volume quote over 6 pallets | Routed to volume tariff | Pass |   | Pass |   |   | Passed in 3.18 s. portal\_26.1\_integration.xml |
| RTE-05 | IF-03 | Rating engine | 1 | N | Expired customer tariff | Falls back to general tariff with notice | Pass |   | Pass |   |   | Passed in 1.95 s. portal\_26.1\_integration.xml |
| RTE-06 | IF-03 | Rating engine | 1 | Y | Quote saved and recalled by quote number | Same total, same expiry date | Pass |   | Pass |   |   | Passed in 1.09 s. portal\_26.1\_integration.xml |
| RTE-07 | IF-03 | Rating engine | 1 | Y | Fuel surcharge for current week | Percent matches published table | Pass |   | Pass |   |   | Passed in 3.70 s. portal\_26.1\_integration.xml |
| BOL-01 | IF-04 | TMS bill of lading | 1 | Y | Create BOL from saved quote | BOL number returned, quote fields carried over | Pass |   | Pass |   |   | Passed in 1.01 s. portal\_26.1\_integration.xml |
| BOL-02 | IF-04 | TMS bill of lading | 1 | N | Create BOL without quote | BOL number returned | Pass |   | Pass |   |   | Passed in 3.43 s. portal\_26.1\_integration.xml |
| BOL-03 | IF-04 | TMS bill of lading | 1 | Y | Hazmat line with UN number | Hazmat fields stored, emergency phone required | Pass |   | Pass |   |   | Passed in 0.93 s. portal\_26.1\_integration.xml |
| BOL-04 | IF-04 | TMS bill of lading | 1 | N | Edit BOL before pickup | TMS record updated, version incremented | Pass |   | Pass |   |   | Passed in 2.75 s. portal\_26.1\_integration.xml |
| BOL-05 | IF-04 | TMS bill of lading | 1 | N | Create BOL with 20 commodity lines | All 20 lines stored in TMS within 15 s | Fail | Pass | Fail | 2 | 26.1-01 | First run: no answer in 30.01 s against the 15 s expected, and no BOL in TMS 60 s later. Re-run 19:38: passed in 4.12 s. Run log 19:26 found no environment cause, so the first result stands. Recorded as failed and intermittent. portal\_26.1\_integration.xml; run\_log\_26.1.txt |
| BOL-06 | IF-04 | TMS bill of lading | 1 | N | Cancel BOL | Status VOID in TMS | Pass |   | Pass |   |   | Passed in 0.41 s. portal\_26.1\_integration.xml |
| BOL-07 | IF-04 | TMS bill of lading | 1 | N | Print BOL and labels | PDF opens, barcode equals PRO | Pass |   | Pass |   |   | Passed in 3.71 s. portal\_26.1\_integration.xml |
| PKU-01 | IF-05 | Pickup dispatch | 1 | Y | Request same-day pickup before cutoff | Dispatch number returned, stop on terminal board | Pass |   | Pass |   |   | Passed in 3.34 s. portal\_26.1\_integration.xml |
| PKU-02 | IF-05 | Pickup dispatch | 1 | N | Request after terminal cutoff | Next business day offered | Pass |   | Pass |   |   | Passed in 4.05 s. portal\_26.1\_integration.xml |
| PKU-03 | IF-05 | Pickup dispatch | 1 | N | Change ready time | Dispatch stop updated | Pass |   | Pass |   |   | Passed in 1.03 s. portal\_26.1\_integration.xml |
| PKU-04 | IF-05 | Pickup dispatch | 1 | N | Pickup in Central time zone | Ready time stored in terminal local time | Pass |   | Pass |   |   | Passed in 1.03 s. portal\_26.1\_integration.xml |
| PKU-05 | IF-05 | Pickup dispatch | 1 | N | Cancel pickup | Stop removed from board | Pass |   | Pass |   |   | Passed in 1.59 s. portal\_26.1\_integration.xml |
| DOC-01 | IF-06 | Document imaging | 2 | N | Retrieve delivery receipt | Image matches PRO | Pass |   | Pass |   |   | Passed in 2.45 s. portal\_26.1\_integration.xml |
| DOC-02 | IF-06 | Document imaging | 2 | N | Retrieve bill of lading image | Image matches PRO | Pass |   | Pass |   |   | Passed in 2.98 s. portal\_26.1\_integration.xml |
| DOC-03 | IF-06 | Document imaging | 2 | N | Document not yet scanned | Pending message, no error page | Pass |   | Pass |   |   | Passed in 1.18 s. portal\_26.1\_integration.xml |
| DOC-04 | IF-06 | Document imaging | 2 | N | Multi-page TIFF converted to PDF | PDF page count equals source page count | Fail |   | Fail | 3 | 26.1-02 | PDF returned with 3 pages for a 4-page source (QA-POD-0417.tif), last page missing. Suite not re-run. Run log 19:44: fails the same way by hand. portal\_26.1\_integration.xml; run\_log\_26.1.txt |
| DOC-05 | IF-06 | Document imaging | 2 | N | Email document to customer | Message queued with attachment | Pass |   | Pass |   |   | Passed in 3.02 s. portal\_26.1\_integration.xml |
| INV-01 | IF-07 | Billing and A/R | 1 | Y | Invoice list for account | Count and open balance match A/R | Pass |   | Pass |   |   | Passed in 1.54 s. portal\_26.1\_integration.xml |
| INV-02 | IF-07 | Billing and A/R | 1 | N | Invoice detail | Lines and total match A/R | Pass |   | Pass |   |   | Passed in 1.77 s. portal\_26.1\_integration.xml |
| INV-03 | IF-07 | Billing and A/R | 1 | N | Filter by date range | Only invoices in range returned | Pass |   | Pass |   |   | Passed in 1.03 s. portal\_26.1\_integration.xml |
| INV-04 | IF-07 | Billing and A/R | 1 | N | Export to CSV | Row count equals list count | Pass |   | Pass |   |   | Passed in 0.95 s. portal\_26.1\_integration.xml |
| INV-05 | IF-07 | Billing and A/R | 1 | N | Disputed invoice flagged | Dispute code shown, pay button disabled | Pass |   | Pass |   |   | Passed in 0.65 s. portal\_26.1\_integration.xml |
| PAY-01 | IF-08 | Payment gateway | 1 | Y | Pay one invoice by ACH | Receipt number returned, A/R shows one posting | Pass |   | Pass |   |   | Passed in 3.51 s. portal\_26.1\_integration.xml |
| PAY-02 | IF-08 | Payment gateway | 1 | Y | Pay one invoice by card | Receipt number returned, A/R shows one posting | Pass |   | Pass |   |   | Passed in 2.63 s. portal\_26.1\_integration.xml |
| PAY-03 | IF-08 | Payment gateway | 1 | N | Pay several invoices in one payment | One receipt, one A/R posting per invoice | Pass |   | Pass |   |   | Passed in 2.67 s. portal\_26.1\_integration.xml |
| PAY-04 | IF-08 | Payment gateway | 1 | Y | Declined card | Decline message, no A/R posting | Pass |   | Pass |   |   | Passed in 3.09 s. portal\_26.1\_integration.xml |
| PAY-05 | IF-08 | Payment gateway | 1 | N | Partial payment | A/R balance reduced by amount paid | Pass |   | Pass |   |   | Passed in 0.65 s. portal\_26.1\_integration.xml |
| PAY-06 | IF-08 | Payment gateway | 1 | Y | Same payment submitted twice (same idempotency key) | Original receipt returned, one A/R posting | Fail | Fail | Fail | 1 | 26.1-03 | Second request with the same key was accepted. Two receipts (RCP-88204116 and RCP-88204117) and two A/R postings of USD 418.60 on invoice 70311942. Re-run 19:44 with a fresh invoice: same failure, two postings on invoice 70311957. portal\_26.1\_integration.xml; run\_log\_26.1.txt |
| PAY-07 | IF-08 | Payment gateway | 1 | Y | Gateway timeout | Payment shown as pending, no A/R posting until confirmed | Pass |   | Pass |   |   | Passed in 31.20 s. portal\_26.1\_integration.xml |
| PAY-08 | IF-08 | Payment gateway | 1 | N | Daily settlement file | File total equals day's receipts | Pass |   | Pass |   |   | Passed in 3.05 s. portal\_26.1\_integration.xml |
| CLM-01 | IF-09 | Claims system | 2 | N | File a damage claim | Claim number returned | Pass |   | Pass |   |   | Passed in 2.23 s. portal\_26.1\_integration.xml |
| CLM-02 | IF-09 | Claims system | 2 | N | Claim status lookup | Status matches claims system | Pass |   | Pass |   |   | Passed in 3.08 s. portal\_26.1\_integration.xml |
| CLM-03 | IF-09 | Claims system | 2 | N | Attach photos to claim | Files stored with full original file names | Pass |   | Pass |   |   | Passed in 0.62 s. Finding 25.4-01 closed. portal\_26.1\_integration.xml |
| CLM-04 | IF-09 | Claims system | 2 | N | Claim on unknown PRO | Refused with message | Pass |   | Pass |   |   | Passed in 4.11 s. portal\_26.1\_integration.xml |
| EDI-01 | IF-10 | EDI and customer API gateway | 1 | Y | API: tracking call with valid key | HTTP 200, schema valid | Pass |   | Pass |   |   | Passed in 4.01 s. portal\_26.1\_integration.xml |
| EDI-02 | IF-10 | EDI and customer API gateway | 1 | Y | API: revoked key | HTTP 401 | Pass |   | Pass |   |   | Passed in 1.76 s. portal\_26.1\_integration.xml |
| EDI-03 | IF-10 | EDI and customer API gateway | 1 | N | AS2: inbound 204 load tender | 997 returned, tender in TMS | Fail | Pass | Pass |   |   | First run: AS2 send failed, partner certificate expired 01/15. Environment cause: QAPARTNER01 certificate on the AS2 simulator (run log 18:58), replaced 19:18. Re-run 19:22: passed in 1.75 s. portal\_26.1\_integration.xml; run\_log\_26.1.txt |
| EDI-04 | IF-10 | EDI and customer API gateway | 1 | N | AS2: inbound 211 bill of lading | 997 returned, BOL in TMS | Fail | Pass | Pass |   |   | First run: AS2 send failed, partner certificate expired 01/15. Environment cause: QAPARTNER01 certificate on the AS2 simulator (run log 18:58), replaced 19:18. Re-run 19:22: passed in 2.39 s. portal\_26.1\_integration.xml; run\_log\_26.1.txt |

… (9 more rows in the original file)

**Sheet: Performance**

| Load test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WEB-STD-014 section 5. Times in seconds. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Steady window start (ET) |   |   | 2026-01-17 20:55 |   |   |   |   |   |   |   |   |   |   |   |   |
| Steady window end (ET) |   |   | 2026-01-17 21:55 |   |   |   |   |   |   |   |   |   |   |   |   |
| Threads in window |   |   | 120 (60 on each of 2 injectors) |   |   |   |   |   |   |   |   |   |   |   |   |
| Samples in window |   |   | 12355 |   |   |   |   |   |   |   |   |   |   |   |   |
| Errors in window |   |   | 32 |   |   |   |   |   |   |   |   |   |   |   |   |
| p95, all transactions, first 15 min |   |   | 3.38 |   |   |   |   |   |   |   |   |   |   |   |   |
| p95, all transactions, last 15 min |   |   | 3.36 |   |   |   |   |   |   |   |   |   |   |   |   |
| Drift % |   |   | -0.6 |   |   |   |   |   |   |   |   |   |   |   |   |
| Drift result |   |   | Pass |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Transaction | Class | Target samples | Samples | % of target | Errors | Error % | Median | p95 | p95 limit | Baseline p95 | Change % | Result | Severity | Finding no. |
| T01 | Sign in | B | 1200 | 1187 | 98.9 | 2 | 0.17 | 0.98 | 1.94 | 4 | 1.9 | 2.1 | Pass |   |   |
| T02 | Dashboard | A | 1500 | 1509 | 100.6 | 1 | 0.07 | 0.77 | 1.47 | 2 | 1.52 | -3.3 | Pass |   |   |
| T03 | Track one PRO | A | 3200 | 3184 | 99.5 | 4 | 0.13 | 0.43 | 0.91 | 2 | 0.88 | 3.4 | Pass |   |   |
| T04 | Track 25 PROs | A | 900 | 897 | 99.7 | 1 | 0.11 | 0.93 | 1.76 | 2 | 1.41 | 24.8 | Pass | 3 | 26.1-05 |
| T05 | Rate quote | B | 1800 | 1792 | 99.6 | 5 | 0.28 | 2.23 | 4.62 | 4 | 2.95 | 56.6 | Fail | 2 | 26.1-06 |
| T06 | Create BOL | B | 1100 | 1104 | 100.4 | 3 | 0.27 | 1.45 | 2.74 | 4 | 2.61 | 5 | Pass |   |   |
| T07 | Pickup request | B | 650 | 643 | 98.9 | 1 | 0.16 | 2.1 | 3.86 | 4 | 3.58 | 7.8 | Pass |   |   |
| T08 | Document image | C | 1000 | 993 | 99.3 | 14 | 1.41 | 2.33 | 4.71 | 6 | 4.35 | 8.3 | Fail | 2 | 26.1-07 |
| T09 | Invoice list | A | 600 | 597 | 99.5 | 0 | 0 | 0.85 | 1.58 | 2 | 1.63 | -3.1 | Pass |   |   |
| T10 | Submit payment | B | 250 | 251 | 100.4 | 1 | 0.4 | 1.45 | 2.71 | 4 | 3.12 | -13.1 | Pass |   |   |
| T11 | Claim status | A | 200 | 198 | 99 | 0 | 0 | 0.67 | 1.24 | 2 | 1.2 | 3.3 | Pass |   |   |

… (more columns in the original file)

**Sheet: Security**

| Security configuration checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| WEB-STD-014 section 6. One line per control and host. |   |   |   |   |   |   |
| Control | Requirement | Host | Severity if failed | Result | Finding no. | Observed value and evidence |
| S-01 | SSLv2, SSLv3, TLS 1.0 and TLS 1.1 are not offered | stage-my.swancreekfreight.com | 1 | Pass |   | testssl: all four not offered. sec\_config\_26.1.txt |
| S-01 | SSLv2, SSLv3, TLS 1.0 and TLS 1.1 are not offered | stage-api.swancreekfreight.com | 1 | Pass |   | testssl: all four not offered. sec\_config\_26.1.txt |
| S-02 | TLS 1.2 and TLS 1.3 are both offered | stage-my.swancreekfreight.com | 3 | Pass |   | testssl: 1.2 and 1.3 offered. sec\_config\_26.1.txt |
| S-02 | TLS 1.2 and TLS 1.3 are both offered | stage-api.swancreekfreight.com | 3 | Pass |   | testssl: 1.2 and 1.3 offered. sec\_config\_26.1.txt |
| S-03 | No CBC, 3DES, RC4, NULL, export or anonymous cipher suites; forward secrecy on every suite | stage-my.swancreekfreight.com | 2 | Pass |   | AEAD suites only, forward secrecy on all. sec\_config\_26.1.txt |
| S-03 | No CBC, 3DES, RC4, NULL, export or anonymous cipher suites; forward secrecy on every suite | stage-api.swancreekfreight.com | 2 | Fail | 25.2-03 | Two CBC suites offered on TLS 1.2: ECDHE-RSA-AES256-SHA384 and ECDHE-RSA-AES128-SHA256. testssl -U also reports LUCKY13. Waiver WVR-25-006 expired 12/31/2025, before the test date. sec\_config\_26.1.txt |
| S-04 | Certificate: trusted chain, name matches host, RSA 2048 / EC 256 or better, 30 days or more left on the test date | stage-my.swancreekfreight.com | 2 | Pass |   | RSA 2048, name matches, chain trusted, expires 10/06/2026 (262 days). sec\_config\_26.1.txt |
| S-04 | Certificate: trusted chain, name matches host, RSA 2048 / EC 256 or better, 30 days or more left on the test date | stage-api.swancreekfreight.com | 2 | Pass |   | RSA 2048, name matches, chain trusted, expires 03/09/2026 (51 days; testssl prints 50 full days). sec\_config\_26.1.txt |
| S-05 | No TLS vulnerability reported by testssl -U (LUCKY13 is the CBC condition and is scored under S-03) | stage-my.swancreekfreight.com | 1 | Pass |   | testssl -U: none reported. sec\_config\_26.1.txt |
| S-05 | No TLS vulnerability reported by testssl -U (LUCKY13 is the CBC condition and is scored under S-03) | stage-api.swancreekfreight.com | 1 | Pass |   | testssl -U: only LUCKY13 reported, scored under S-03 (25.2-03). sec\_config\_26.1.txt |
| S-06 | http:// answers with 301 or 308 to https:// on the same host | stage-my.swancreekfreight.com | 2 | Pass |   | 301 to https, same host. sec\_config\_26.1.txt probe 01 |
| S-06 | http:// answers with 301 or 308 to https:// on the same host | stage-api.swancreekfreight.com | 2 | Pass |   | 301 to https, same host. sec\_config\_26.1.txt probe 02 |
| S-07 | Strict-Transport-Security, max-age 31536000 or more, includeSubDomains | stage-my.swancreekfreight.com | 2 | Pass |   | max-age=31536000; includeSubDomains. sec\_config\_26.1.txt probe 03 |
| S-07 | Strict-Transport-Security, max-age 31536000 or more, includeSubDomains | stage-api.swancreekfreight.com | 2 | Pass |   | max-age=31536000; includeSubDomains. sec\_config\_26.1.txt probe 06 |
| S-08 | Content-Security-Policy present with frame-ancestors; no 'unsafe-inline' or 'unsafe-eval' in script-src | stage-my.swancreekfreight.com | 2 | Fail (waived) | 25.3-02 | script-src contains 'unsafe-inline'; frame-ancestors present. Waiver WVR-25-011, in force to 03/31/2026. sec\_config\_26.1.txt probe 03; zap\_26.1.json alert 10055 |
| S-08 | Content-Security-Policy present with frame-ancestors; no 'unsafe-inline' or 'unsafe-eval' in script-src | stage-api.swancreekfreight.com | 2 | N/A |   | Does not apply to this host |
| S-09 | X-Content-Type-Options: nosniff | stage-my.swancreekfreight.com | 3 | Pass |   | nosniff. sec\_config\_26.1.txt probe 03 |
| S-09 | X-Content-Type-Options: nosniff | stage-api.swancreekfreight.com | 3 | Pass |   | nosniff. sec\_config\_26.1.txt probe 06 |
| S-10 | Referrer-Policy strict-origin-when-cross-origin or stricter | stage-my.swancreekfreight.com | 3 | Pass |   | strict-origin-when-cross-origin. sec\_config\_26.1.txt probe 03 |
| S-10 | Referrer-Policy strict-origin-when-cross-origin or stricter | stage-api.swancreekfreight.com | 3 | N/A |   | Does not apply to this host |
| S-11 | Every session or sign-in cookie has Secure, HttpOnly and SameSite=Lax or Strict (the anti-forgery cookie SCFL\_XSRF is exempt from HttpOnly) | stage-my.swancreekfreight.com | 2 | Fail | 26.1-08 | scfl\_pay (session cookie set by /payments/): HttpOnly only, no Secure, no SameSite. SCFL\_SESSION: Secure, HttpOnly, SameSite=Lax. SCFL\_XSRF: Secure, SameSite=Lax. sec\_config\_26.1.txt probes 03 to 05; zap\_26.1.json alerts 10011 and 10054 |
| S-11 | Every session or sign-in cookie has Secure, HttpOnly and SameSite=Lax or Strict (the anti-forgery cookie SCFL\_XSRF is exempt from HttpOnly) | stage-api.swancreekfreight.com | 2 | N/A |   | Does not apply to this host |
| S-12 | No product version in Server, X-Powered-By or similar headers | stage-my.swancreekfreight.com | 3 | Pass |   | Server: nginx. sec\_config\_26.1.txt probe 03 |
| S-12 | No product version in Server, X-Powered-By or similar headers | stage-api.swancreekfreight.com | 3 | Fail | 26.1-09 | Server: nginx/1.24.0. sec\_config\_26.1.txt probe 06; zap\_26.1.json alert 10036 |
| S-13 | CORS: an untrusted Origin is not allowed back; no wildcard with credentials | stage-my.swancreekfreight.com | 1 | Pass |   | Untrusted origin not returned. sec\_config\_26.1.txt probe 07 |
| S-13 | CORS: an untrusted Origin is not allowed back; no wildcard with credentials | stage-api.swancreekfreight.com | 1 | Pass |   | Untrusted origin not returned. sec\_config\_26.1.txt probe 08 |
| S-14 | TRACE is refused | stage-my.swancreekfreight.com | 3 | Pass |   | 405. sec\_config\_26.1.txt probe 10 |
| S-14 | TRACE is refused | stage-api.swancreekfreight.com | 3 | Pass |   | 405. sec\_config\_26.1.txt probe 11 |
| S-15 | Account data without a session or token is refused (401, or 302 to sign-in) | stage-my.swancreekfreight.com | 1 | Pass |   | 302 to /signin. sec\_config\_26.1.txt probe 12 |
| S-15 | Account data without a session or token is refused (401, or 302 to sign-in) | stage-api.swancreekfreight.com | 1 | Pass |   | 401. sec\_config\_26.1.txt probe 13 |
| S-16 | Account data belonging to another customer is refused (403 or 404) | stage-my.swancreekfreight.com | 1 | Pass |   | 404. sec\_config\_26.1.txt probe 15 |
| S-16 | Account data belonging to another customer is refused (403 or 404) | stage-api.swancreekfreight.com | 1 | Pass |   | 403. sec\_config\_26.1.txt probe 17 |
| S-17 | Sign-in is throttled (429) by the sixth failed attempt | stage-my.swancreekfreight.com | 2 | Pass |   | 429 on sixth attempt. sec\_config\_26.1.txt probe 18 |
| S-17 | Sign-in is throttled (429) by the sixth failed attempt | stage-api.swancreekfreight.com | 2 | N/A |   | Does not apply to this host |
| S-18 | ZAP scan: no alert of Medium or High risk that is not waived | stage-my.swancreekfreight.com | By alert | Fail | 26.1-10, 25.4-02 | Two Medium alerts: 10003, vulnerable script library jQuery UI 1.12.1, not waived (26.1-10); 10055, waived under 25.3-02. Three Low alerts: 10096 logged as 25.4-02; 10011 and 10054 scored under S-11. zap\_26.1.json |
| S-18 | ZAP scan: no alert of Medium or High risk that is not waived | stage-api.swancreekfreight.com | By alert | Pass |   | No Medium or High alerts. One Low alert, 10036, scored under S-12. zap\_26.1.json |

**Sheet: Findings**

| Findings log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| WEB-STD-014 sections 7 and 8. |   |   |   |   |   |   |   |   |   |   |
| Finding no. | Area | Test ref. | Host or interface | Condition | Severity | Status | Waiver no. | Waiver expires | First found in | Evidence |
| 25.2-03 | Security | S-03 | stage-api.swancreekfreight.com | CBC cipher suites offered on TLS 1.2 (ECDHE-RSA-AES256-SHA384, ECDHE-RSA-AES128-SHA256). Kept for two API customers on an old client library. | 2 | Open | WVR-25-006 | 2025-12-31 | 25.2 | sec\_config\_26.1.txt: both suites still offered, LUCKY13 reported. Waiver expired before the test date, 01/17/2026. |
| 25.3-02 | Security | S-08 | stage-my.swancreekfreight.com | Content-Security-Policy script-src allows 'unsafe-inline'. Needed by the tag manager snippet. | 2 | Waived | WVR-25-011 | 2026-03-31 | 25.3 | sec\_config\_26.1.txt probe 03; zap\_26.1.json alert 10055 (5 pages) |
| 25.4-01 | Integration | CLM-03 | IF-09 Claims system | Photo file names over 64 characters are cut off when stored. | 3 | Closed |   |   | 25.4 | CLM-03 passed in portal\_26.1\_integration.xml |
| 25.4-02 | Security | S-18 | stage-my.swancreekfreight.com | Unix timestamp disclosed in script bundle. | 3 | Open |   |   | 25.4 | zap\_26.1.json alert 10096: 1768341600 in /static/js/main.8c41f0.js |
| 26.1-01 | Integration | BOL-05 | IF-04 TMS bill of lading | Failed and intermittent. Creating a BOL with 20 commodity lines got no answer in 30.01 s (15 s expected) and no BOL was stored in TMS. The same case passed on re-run in 4.12 s. No environment cause found. | 2 | Open |   |   | 26.1 | portal\_26.1\_integration.xml: first run (correlation-id 7f3c02e1-bol05) and re-run; run\_log\_26.1.txt 19:26 and 19:38 |
| 26.1-02 | Integration | DOC-04 | IF-06 Document imaging | Multi-page TIFF converted to PDF loses its last page: 4 pages in the source, 3 in the PDF. | 3 | Open |   |   | 26.1 | portal\_26.1\_integration.xml: QA-POD-0417; run\_log\_26.1.txt 19:44, same result by hand |
| 26.1-03 | Integration | PAY-06 | IF-08 Payment gateway | Duplicate payment accepted. The same payment sent twice with the same idempotency key returned two receipts and made two A/R postings of USD 418.60. Expected: the original receipt and one posting. Same result on both runs. | 1 | Open |   |   | 26.1 | portal\_26.1\_integration.xml: first run, invoice 70311942, RCP-88204116 and RCP-88204117; re-run, invoice 70311957, RCP-88204130 and RCP-88204131 |
| 26.1-04 | Integration | NTF-03 | IF-12 Email and SMS notices | Delivery notice by SMS was not run. The SMS provider has not supplied a sandbox number for the new account. | 3 | Open |   |   | 26.1 | portal\_26.1\_integration.xml: skipped; run\_log\_26.1.txt 18:52 |
| 26.1-05 | Performance | T04 | Track 25 PROs | Regression. p95 is 1.76 s against 1.41 s in 25.4, 24.8% slower (15.0% allowed). The 2.00 s limit is met. | 3 | Open |   |   | 26.1 | portal\_26.1\_load.jtl, window 20:55:00 to 21:55:00, 897 samples |
| 26.1-06 | Performance | T05 | Rate quote | p95 is 4.62 s against a limit of 4.00 s (15.5% over). It was 2.95 s in 25.4 (56.6% slower). Error rate 0.28% is inside the limit. | 2 | Open |   |   | 26.1 | portal\_26.1\_load.jtl, window 20:55:00 to 21:55:00, 1,792 samples |
| 26.1-07 | Performance | T08 | Document image | Error rate is 1.41% against a limit of 0.50%. 14 of 993 requests ended in HTTP 504 after 30 s. p95 4.71 s is inside the limit. | 2 | Open |   |   | 26.1 | portal\_26.1\_load.jtl, window 20:55:00 to 21:55:00, 993 samples |
| 26.1-08 | Security | S-11 | stage-my.swancreekfreight.com | Payment session cookie scfl\_pay, set by /payments/, has no Secure attribute and no SameSite attribute. | 2 | Open |   |   | 26.1 | sec\_config\_26.1.txt probe 05; zap\_26.1.json alerts 10011 and 10054 |
| 26.1-09 | Security | S-12 | stage-api.swancreekfreight.com | Product version disclosed in the Server header: nginx/1.24.0. | 3 | Open |   |   | 26.1 | sec\_config\_26.1.txt probes 02, 06, 08, 09, 11, 13, 16 and 17; zap\_26.1.json alert 10036 |
| 26.1-10 | Security | S-18 | stage-my.swancreekfreight.com | Vulnerable script library jQuery UI 1.12.1 served under the printable tracking page (CVE-2021-41182, CVE-2021-41183, CVE-2021-41184, CVE-2022-31160). ZAP risk Medium, no waiver. | 2 | Open |   |   | 26.1 | zap\_26.1.json alert 10003: /track/print/assets/jquery-ui-1.12.1.min.js |
