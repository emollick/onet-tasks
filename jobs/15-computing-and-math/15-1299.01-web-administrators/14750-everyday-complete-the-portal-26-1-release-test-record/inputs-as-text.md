# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Release\_Test\_Record\_25.4.xlsx

[Open the file](inputs/Release_Test_Record_25.4.xlsx) · Excel workbook, 22 KB

**Sheet: Record**

| Release Test Record |   |
|---|---|
| Swan Creek Freight Lines, Inc.   Web Operations   Form WEB-F-014 rev 6, used with WEB-STD-014 |   |
| Release |   |
| Release | Customer portal 25.4 |
| Build tested | 25.4.0-rc2 |
| Environment | Preprod: stage-my.swancreekfreight.com, stage-api.swancreekfreight.com |
| Test date | 2025-10-18 |
| Planned production date | 2025-10-25 |
| Tests run by | David Austin |
| Record prepared by | Winona Hill |
| Baseline release | 25.3 |
| Integration |   |
| Cases planned | 66 |
| Cases run | 66 |
| Pass | 65 |
| Fail | 1 |
| Not run | 0 |
| Performance |   |
| Transactions tested | 11 |
| Pass | 11 |
| Fail | 0 |
| Passed with regression finding | 0 |
| Security configuration |   |
| Lines scored (N/A excluded) | 32 |
| Pass | 30 |
| Fail | 0 |
| Fail (waived) | 2 |
| Findings |   |
| Open, severity 1 | 0 |
| Open, severity 2 | 0 |
| Open, severity 3 | 2 |
| Waived | 2 |
| Closed this release | 1 |
| Gate |   |
| Gate result | Pass |
| Basis for gate result | No severity 1 or severity 2 finding is open, so release 25.4 passes under WEB-STD-014 section 9. Two severity 2 security findings are covered by waivers in force on the test date: CBC cipher suites on the API host (WVR-25-006, to 12/31/2025) and 'unsafe-inline' in the portal content security policy … |
| Sign-off | Name and date |
| Prepared by | Winona Hill, 10/20/2025 |
| Reviewed by, Manager Web Operations | Stephanie Hansen, 10/21/2025 |
| Accepted by, Release Manager | Ruben Crawford, 10/22/2025 |

**Sheet: Integration**

| Integration tests |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WEB-STD-014 section 4. One line per case. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Interface no. | Interface | Tier | Critical | Test | Expected | First run | Re-run | Final result | Severity | Finding no. | Notes and evidence |
| SSO-01 | IF-01 | Single sign-on (identity provider) | 1 | Y | Sign in with valid customer account | Session created, landing page for the right account | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| SSO-02 | IF-01 | Single sign-on (identity provider) | 1 | Y | Sign in with wrong password | Refused, generic message, no session | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| SSO-03 | IF-01 | Single sign-on (identity provider) | 1 | N | Multi-factor prompt on new device | Code requested before session is issued | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| SSO-04 | IF-01 | Single sign-on (identity provider) | 1 | N | Password reset link | Link issued, single use, expires in 30 min | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| SSO-05 | IF-01 | Single sign-on (identity provider) | 1 | Y | Role mapping: shipper / consignee / third party | Menu and data scope match the directory role | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| SSO-06 | IF-01 | Single sign-on (identity provider) | 1 | N | Sign out ends session at portal and identity provider | Back button and reused token both refused | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| TRK-01 | IF-02 | TMS shipment tracking | 1 | Y | Track by PRO number | Status, terminal and ETA match TMS record | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| TRK-02 | IF-02 | TMS shipment tracking | 1 | N | Track by customer PO number | All shipments on the PO returned | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| TRK-03 | IF-02 | TMS shipment tracking | 1 | N | Track 25 PROs in one request | 25 rows, order kept | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| TRK-04 | IF-02 | TMS shipment tracking | 1 | N | Unknown PRO number | Not-found message, HTTP 404 from service | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| TRK-05 | IF-02 | TMS shipment tracking | 1 | N | Delivered shipment shows receiver name and time | Matches TMS delivery event, local time | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| TRK-06 | IF-02 | TMS shipment tracking | 1 | N | Exception status (OS&amp;D) shown | Exception code and text match TMS | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| RTE-01 | IF-03 | Rating engine | 1 | Y | Standard LTL quote, customer tariff | Total equals rating engine total to the cent | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| RTE-02 | IF-03 | Rating engine | 1 | N | Quote with liftgate and residential accessorials | Accessorial lines present and priced | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| RTE-03 | IF-03 | Rating engine | 1 | N | Multi-class shipment | Each class rated, deficit weight applied | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| RTE-04 | IF-03 | Rating engine | 1 | N | Volume quote over 6 pallets | Routed to volume tariff | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| RTE-05 | IF-03 | Rating engine | 1 | N | Expired customer tariff | Falls back to general tariff with notice | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| RTE-06 | IF-03 | Rating engine | 1 | Y | Quote saved and recalled by quote number | Same total, same expiry date | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| RTE-07 | IF-03 | Rating engine | 1 | Y | Fuel surcharge for current week | Percent matches published table | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| BOL-01 | IF-04 | TMS bill of lading | 1 | Y | Create BOL from saved quote | BOL number returned, quote fields carried over | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| BOL-02 | IF-04 | TMS bill of lading | 1 | N | Create BOL without quote | BOL number returned | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| BOL-03 | IF-04 | TMS bill of lading | 1 | Y | Hazmat line with UN number | Hazmat fields stored, emergency phone required | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| BOL-04 | IF-04 | TMS bill of lading | 1 | N | Edit BOL before pickup | TMS record updated, version incremented | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| BOL-05 | IF-04 | TMS bill of lading | 1 | N | Create BOL with 20 commodity lines | All 20 lines stored in TMS within 15 s | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| BOL-06 | IF-04 | TMS bill of lading | 1 | N | Cancel BOL | Status VOID in TMS | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| BOL-07 | IF-04 | TMS bill of lading | 1 | N | Print BOL and labels | PDF opens, barcode equals PRO | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PKU-01 | IF-05 | Pickup dispatch | 1 | Y | Request same-day pickup before cutoff | Dispatch number returned, stop on terminal board | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PKU-02 | IF-05 | Pickup dispatch | 1 | N | Request after terminal cutoff | Next business day offered | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PKU-03 | IF-05 | Pickup dispatch | 1 | N | Change ready time | Dispatch stop updated | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PKU-04 | IF-05 | Pickup dispatch | 1 | N | Pickup in Central time zone | Ready time stored in terminal local time | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PKU-05 | IF-05 | Pickup dispatch | 1 | N | Cancel pickup | Stop removed from board | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| DOC-01 | IF-06 | Document imaging | 2 | N | Retrieve delivery receipt | Image matches PRO | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| DOC-02 | IF-06 | Document imaging | 2 | N | Retrieve bill of lading image | Image matches PRO | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| DOC-03 | IF-06 | Document imaging | 2 | N | Document not yet scanned | Pending message, no error page | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| DOC-04 | IF-06 | Document imaging | 2 | N | Multi-page TIFF converted to PDF | PDF page count equals source page count | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| DOC-05 | IF-06 | Document imaging | 2 | N | Email document to customer | Message queued with attachment | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| INV-01 | IF-07 | Billing and A/R | 1 | Y | Invoice list for account | Count and open balance match A/R | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| INV-02 | IF-07 | Billing and A/R | 1 | N | Invoice detail | Lines and total match A/R | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| INV-03 | IF-07 | Billing and A/R | 1 | N | Filter by date range | Only invoices in range returned | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| INV-04 | IF-07 | Billing and A/R | 1 | N | Export to CSV | Row count equals list count | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| INV-05 | IF-07 | Billing and A/R | 1 | N | Disputed invoice flagged | Dispute code shown, pay button disabled | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PAY-01 | IF-08 | Payment gateway | 1 | Y | Pay one invoice by ACH | Receipt number returned, A/R shows one posting | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PAY-02 | IF-08 | Payment gateway | 1 | Y | Pay one invoice by card | Receipt number returned, A/R shows one posting | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PAY-03 | IF-08 | Payment gateway | 1 | N | Pay several invoices in one payment | One receipt, one A/R posting per invoice | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PAY-04 | IF-08 | Payment gateway | 1 | Y | Declined card | Decline message, no A/R posting | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PAY-05 | IF-08 | Payment gateway | 1 | N | Partial payment | A/R balance reduced by amount paid | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PAY-06 | IF-08 | Payment gateway | 1 | Y | Same payment submitted twice (same idempotency key) | Original receipt returned, one A/R posting | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PAY-07 | IF-08 | Payment gateway | 1 | Y | Gateway timeout | Payment shown as pending, no A/R posting until confirmed | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| PAY-08 | IF-08 | Payment gateway | 1 | N | Daily settlement file | File total equals day's receipts | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| CLM-01 | IF-09 | Claims system | 2 | N | File a damage claim | Claim number returned | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| CLM-02 | IF-09 | Claims system | 2 | N | Claim status lookup | Status matches claims system | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| CLM-03 | IF-09 | Claims system | 2 | N | Attach photos to claim | Files stored with full original file names | Fail |   | Fail | 3 | 25.4-01 | portal\_25.4\_integration.xml. File names over 64 characters are cut off in the claims system. |
| CLM-04 | IF-09 | Claims system | 2 | N | Claim on unknown PRO | Refused with message | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| EDI-01 | IF-10 | EDI and customer API gateway | 1 | Y | API: tracking call with valid key | HTTP 200, schema valid | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| EDI-02 | IF-10 | EDI and customer API gateway | 1 | Y | API: revoked key | HTTP 401 | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| EDI-03 | IF-10 | EDI and customer API gateway | 1 | N | AS2: inbound 204 load tender | 997 returned, tender in TMS | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |
| EDI-04 | IF-10 | EDI and customer API gateway | 1 | N | AS2: inbound 211 bill of lading | 997 returned, BOL in TMS | Pass |   | Pass |   |   | portal\_25.4\_integration.xml |

… (9 more rows in the original file)

**Sheet: Performance**

| Load test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WEB-STD-014 section 5. Times in seconds. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Steady window start (ET) |   |   | 2025-10-18 20:40 |   |   |   |   |   |   |   |   |   |   |   |   |
| Steady window end (ET) |   |   | 2025-10-18 21:40 |   |   |   |   |   |   |   |   |   |   |   |   |
| Threads in window |   |   | 120 (60 on each of 2 injectors) |   |   |   |   |   |   |   |   |   |   |   |   |
| Samples in window |   |   | 12392 |   |   |   |   |   |   |   |   |   |   |   |   |
| Errors in window |   |   | 16 |   |   |   |   |   |   |   |   |   |   |   |   |
| p95, all transactions, first 15 min |   |   | 2.97 |   |   |   |   |   |   |   |   |   |   |   |   |
| p95, all transactions, last 15 min |   |   | 3.04 |   |   |   |   |   |   |   |   |   |   |   |   |
| Drift % |   |   | 2.4 |   |   |   |   |   |   |   |   |   |   |   |   |
| Drift result |   |   | Pass |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Transaction | Class | Target samples | Samples | % of target | Errors | Error % | Median | p95 | p95 limit | Baseline p95 | Change % | Result | Severity | Finding no. |
| T01 | Sign in | B | 1200 | 1194 | 99.5 | 2 | 0.17 | 0.97 | 1.9 | 4 | 1.86 | 2.2 | Pass |   |   |
| T02 | Dashboard | A | 1500 | 1488 | 99.2 | 1 | 0.07 | 0.78 | 1.52 | 2 | 1.49 | 2 | Pass |   |   |
| T03 | Track one PRO | A | 3200 | 3209 | 100.3 | 3 | 0.09 | 0.42 | 0.88 | 2 | 0.91 | -3.3 | Pass |   |   |
| T04 | Track 25 PROs | A | 900 | 893 | 99.2 | 0 | 0 | 0.74 | 1.41 | 2 | 1.38 | 2.2 | Pass |   |   |
| T05 | Rate quote | B | 1800 | 1811 | 100.6 | 4 | 0.22 | 1.46 | 2.95 | 4 | 2.88 | 2.4 | Pass |   |   |
| T06 | Create BOL | B | 1100 | 1096 | 99.6 | 2 | 0.18 | 1.37 | 2.61 | 4 | 2.66 | -1.9 | Pass |   |   |
| T07 | Pickup request | B | 650 | 655 | 100.8 | 1 | 0.15 | 1.92 | 3.58 | 4 | 3.41 | 5 | Pass |   |   |
| T08 | Document image | C | 1000 | 991 | 99.1 | 3 | 0.3 | 2.21 | 4.35 | 6 | 4.28 | 1.6 | Pass |   |   |
| T09 | Invoice list | A | 600 | 604 | 100.7 | 0 | 0 | 0.86 | 1.63 | 2 | 1.6 | 1.9 | Pass |   |   |
| T10 | Submit payment | B | 250 | 248 | 99.2 | 0 | 0 | 1.71 | 3.12 | 4 | 3.05 | 2.3 | Pass |   |   |
| T11 | Claim status | A | 200 | 203 | 101.5 | 0 | 0 | 0.63 | 1.2 | 2 | 1.22 | -1.6 | Pass |   |   |

… (more columns in the original file)

**Sheet: Security**

| Security configuration checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| WEB-STD-014 section 6. One line per control and host. |   |   |   |   |   |   |
| Control | Requirement | Host | Severity if failed | Result | Finding no. | Observed value and evidence |
| S-01 | SSLv2, SSLv3, TLS 1.0 and TLS 1.1 are not offered | stage-my.swancreekfreight.com | 1 | Pass |   | testssl: all four not offered. sec\_config\_25.4.txt |
| S-01 | SSLv2, SSLv3, TLS 1.0 and TLS 1.1 are not offered | stage-api.swancreekfreight.com | 1 | Pass |   | testssl: all four not offered. sec\_config\_25.4.txt |
| S-02 | TLS 1.2 and TLS 1.3 are both offered | stage-my.swancreekfreight.com | 3 | Pass |   | testssl: 1.2 and 1.3 offered. sec\_config\_25.4.txt |
| S-02 | TLS 1.2 and TLS 1.3 are both offered | stage-api.swancreekfreight.com | 3 | Pass |   | testssl: 1.2 and 1.3 offered. sec\_config\_25.4.txt |
| S-03 | No CBC, 3DES, RC4, NULL, export or anonymous cipher suites; forward secrecy on every suite | stage-my.swancreekfreight.com | 2 | Pass |   | AEAD suites only, forward secrecy on all. sec\_config\_25.4.txt |
| S-03 | No CBC, 3DES, RC4, NULL, export or anonymous cipher suites; forward secrecy on every suite | stage-api.swancreekfreight.com | 2 | Fail (waived) | 25.2-03 | Two ECDHE CBC suites offered on TLS 1.2. Waiver WVR-25-006. sec\_config\_25.4.txt |
| S-04 | Certificate: trusted chain, name matches host, RSA 2048 / EC 256 or better, 30 days or more left on the test date | stage-my.swancreekfreight.com | 2 | Pass |   | RSA 2048, name matches, chain trusted, expires 10/06/2026 (353 days). sec\_config\_25.4.txt |
| S-04 | Certificate: trusted chain, name matches host, RSA 2048 / EC 256 or better, 30 days or more left on the test date | stage-api.swancreekfreight.com | 2 | Pass |   | RSA 2048, name matches, chain trusted, expires 03/09/2026 (142 days). sec\_config\_25.4.txt |
| S-05 | No TLS vulnerability reported by testssl -U (LUCKY13 is the CBC condition and is scored under S-03) | stage-my.swancreekfreight.com | 1 | Pass |   | testssl -U: none reported. sec\_config\_25.4.txt |
| S-05 | No TLS vulnerability reported by testssl -U (LUCKY13 is the CBC condition and is scored under S-03) | stage-api.swancreekfreight.com | 1 | Pass |   | testssl -U: none reported. sec\_config\_25.4.txt |
| S-06 | http:// answers with 301 or 308 to https:// on the same host | stage-my.swancreekfreight.com | 2 | Pass |   | 301 to https, same host. sec\_config\_25.4.txt |
| S-06 | http:// answers with 301 or 308 to https:// on the same host | stage-api.swancreekfreight.com | 2 | Pass |   | 301 to https, same host. sec\_config\_25.4.txt |
| S-07 | Strict-Transport-Security, max-age 31536000 or more, includeSubDomains | stage-my.swancreekfreight.com | 2 | Pass |   | max-age=31536000; includeSubDomains. sec\_config\_25.4.txt |
| S-07 | Strict-Transport-Security, max-age 31536000 or more, includeSubDomains | stage-api.swancreekfreight.com | 2 | Pass |   | max-age=31536000; includeSubDomains. sec\_config\_25.4.txt |
| S-08 | Content-Security-Policy present with frame-ancestors; no 'unsafe-inline' or 'unsafe-eval' in script-src | stage-my.swancreekfreight.com | 2 | Fail (waived) | 25.3-02 | script-src contains 'unsafe-inline'; frame-ancestors present. Waiver WVR-25-011. sec\_config\_25.4.txt, zap\_25.4.json 10055 |
| S-08 | Content-Security-Policy present with frame-ancestors; no 'unsafe-inline' or 'unsafe-eval' in script-src | stage-api.swancreekfreight.com | 2 | N/A |   | Does not apply to this host |
| S-09 | X-Content-Type-Options: nosniff | stage-my.swancreekfreight.com | 3 | Pass |   | nosniff. sec\_config\_25.4.txt |
| S-09 | X-Content-Type-Options: nosniff | stage-api.swancreekfreight.com | 3 | Pass |   | nosniff. sec\_config\_25.4.txt |
| S-10 | Referrer-Policy strict-origin-when-cross-origin or stricter | stage-my.swancreekfreight.com | 3 | Pass |   | strict-origin-when-cross-origin. sec\_config\_25.4.txt |
| S-10 | Referrer-Policy strict-origin-when-cross-origin or stricter | stage-api.swancreekfreight.com | 3 | N/A |   | Does not apply to this host |
| S-11 | Every session or sign-in cookie has Secure, HttpOnly and SameSite=Lax or Strict (the anti-forgery cookie SCFL\_XSRF is exempt from HttpOnly) | stage-my.swancreekfreight.com | 2 | Pass |   | SCFL\_SESSION: Secure, HttpOnly, SameSite=Lax. SCFL\_XSRF: Secure, SameSite=Lax. sec\_config\_25.4.txt |
| S-11 | Every session or sign-in cookie has Secure, HttpOnly and SameSite=Lax or Strict (the anti-forgery cookie SCFL\_XSRF is exempt from HttpOnly) | stage-api.swancreekfreight.com | 2 | N/A |   | Does not apply to this host |
| S-12 | No product version in Server, X-Powered-By or similar headers | stage-my.swancreekfreight.com | 3 | Pass |   | Server: nginx. sec\_config\_25.4.txt |
| S-12 | No product version in Server, X-Powered-By or similar headers | stage-api.swancreekfreight.com | 3 | Pass |   | Server: nginx. sec\_config\_25.4.txt |
| S-13 | CORS: an untrusted Origin is not allowed back; no wildcard with credentials | stage-my.swancreekfreight.com | 1 | Pass |   | Untrusted origin not returned. sec\_config\_25.4.txt |
| S-13 | CORS: an untrusted Origin is not allowed back; no wildcard with credentials | stage-api.swancreekfreight.com | 1 | Pass |   | Untrusted origin not returned. sec\_config\_25.4.txt |
| S-14 | TRACE is refused | stage-my.swancreekfreight.com | 3 | Pass |   | 405. sec\_config\_25.4.txt |
| S-14 | TRACE is refused | stage-api.swancreekfreight.com | 3 | Pass |   | 405. sec\_config\_25.4.txt |
| S-15 | Account data without a session or token is refused (401, or 302 to sign-in) | stage-my.swancreekfreight.com | 1 | Pass |   | 302 to /signin. sec\_config\_25.4.txt |
| S-15 | Account data without a session or token is refused (401, or 302 to sign-in) | stage-api.swancreekfreight.com | 1 | Pass |   | 401. sec\_config\_25.4.txt |
| S-16 | Account data belonging to another customer is refused (403 or 404) | stage-my.swancreekfreight.com | 1 | Pass |   | 404. sec\_config\_25.4.txt |
| S-16 | Account data belonging to another customer is refused (403 or 404) | stage-api.swancreekfreight.com | 1 | Pass |   | 403. sec\_config\_25.4.txt |
| S-17 | Sign-in is throttled (429) by the sixth failed attempt | stage-my.swancreekfreight.com | 2 | Pass |   | 429 on sixth attempt. sec\_config\_25.4.txt |
| S-17 | Sign-in is throttled (429) by the sixth failed attempt | stage-api.swancreekfreight.com | 2 | N/A |   | Does not apply to this host |
| S-18 | ZAP scan: no alert of Medium or High risk that is not waived | stage-my.swancreekfreight.com | By alert | Pass | 25.4-02 | One Medium alert (10055, waived under 25.3-02). One Low alert logged. zap\_25.4.json |
| S-18 | ZAP scan: no alert of Medium or High risk that is not waived | stage-api.swancreekfreight.com | By alert | Pass |   | No Medium or High alerts, no Low alerts. zap\_25.4.json |

**Sheet: Findings**

| Findings log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| WEB-STD-014 sections 7 and 8. |   |   |   |   |   |   |   |   |   |   |
| Finding no. | Area | Test ref. | Host or interface | Condition | Severity | Status | Waiver no. | Waiver expires | First found in | Evidence |
| 25.2-03 | Security | S-03 | stage-api.swancreekfreight.com | CBC cipher suites offered on TLS 1.2 (ECDHE-RSA-AES256-SHA384, ECDHE-RSA-AES128-SHA256). Kept for two API customers on an old client library. | 2 | Waived | WVR-25-006 | 2025-12-31 | 25.2 | sec\_config\_25.4.txt |
| 25.3-02 | Security | S-08 | stage-my.swancreekfreight.com | Content-Security-Policy script-src allows 'unsafe-inline'. Needed by the tag manager snippet. | 2 | Waived | WVR-25-011 | 2026-03-31 | 25.3 | sec\_config\_25.4.txt; zap\_25.4.json alert 10055 |
| 25.3-04 | Integration | RTE-05 | IF-03 Rating engine | Expired customer tariff returned an error page instead of the general tariff. | 2 | Closed |   |   | 25.3 | RTE-05 passed in portal\_25.4\_integration.xml |
| 25.4-01 | Integration | CLM-03 | IF-09 Claims system | Photo file names over 64 characters are cut off when stored. | 3 | Open |   |   | 25.4 | portal\_25.4\_integration.xml |
| 25.4-02 | Security | S-18 | stage-my.swancreekfreight.com | Unix timestamp disclosed in script bundle. | 3 | Open |   |   | 25.4 | zap\_25.4.json alert 10096 |

## Release\_Test\_Record\_form.xlsx

[Open the file](inputs/Release_Test_Record_form.xlsx) · Excel workbook, 20 KB

**Sheet: Record**

| Release Test Record |   |
|---|---|
| Swan Creek Freight Lines, Inc.   Web Operations   Form WEB-F-014 rev 6, used with WEB-STD-014 |   |
| Release |   |
| Release |   |
| Build tested |   |
| Environment |   |
| Test date |   |
| Planned production date |   |
| Tests run by |   |
| Record prepared by |   |
| Baseline release |   |
| Integration |   |
| Cases planned |   |
| Cases run |   |
| Pass |   |
| Fail |   |
| Not run |   |
| Performance |   |
| Transactions tested |   |
| Pass |   |
| Fail |   |
| Passed with regression finding |   |
| Security configuration |   |
| Lines scored (N/A excluded) |   |
| Pass |   |
| Fail |   |
| Fail (waived) |   |
| Findings |   |
| Open, severity 1 |   |
| Open, severity 2 |   |
| Open, severity 3 |   |
| Waived |   |
| Closed this release |   |
| Gate |   |
| Gate result |   |
| Basis for gate result |   |
| Sign-off | Name and date |
| Prepared by |   |
| Reviewed by, Manager Web Operations |   |
| Accepted by, Release Manager |   |

**Sheet: Integration**

| Integration tests |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WEB-STD-014 section 4. One line per case. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Interface no. | Interface | Tier | Critical | Test | Expected | First run | Re-run | Final result | Severity | Finding no. | Notes and evidence |
| SSO-01 | IF-01 | Single sign-on (identity provider) | 1 | Y | Sign in with valid customer account | Session created, landing page for the right account |   |   |   |   |   |   |
| SSO-02 | IF-01 | Single sign-on (identity provider) | 1 | Y | Sign in with wrong password | Refused, generic message, no session |   |   |   |   |   |   |
| SSO-03 | IF-01 | Single sign-on (identity provider) | 1 | N | Multi-factor prompt on new device | Code requested before session is issued |   |   |   |   |   |   |
| SSO-04 | IF-01 | Single sign-on (identity provider) | 1 | N | Password reset link | Link issued, single use, expires in 30 min |   |   |   |   |   |   |
| SSO-05 | IF-01 | Single sign-on (identity provider) | 1 | Y | Role mapping: shipper / consignee / third party | Menu and data scope match the directory role |   |   |   |   |   |   |
| SSO-06 | IF-01 | Single sign-on (identity provider) | 1 | N | Sign out ends session at portal and identity provider | Back button and reused token both refused |   |   |   |   |   |   |
| TRK-01 | IF-02 | TMS shipment tracking | 1 | Y | Track by PRO number | Status, terminal and ETA match TMS record |   |   |   |   |   |   |
| TRK-02 | IF-02 | TMS shipment tracking | 1 | N | Track by customer PO number | All shipments on the PO returned |   |   |   |   |   |   |
| TRK-03 | IF-02 | TMS shipment tracking | 1 | N | Track 25 PROs in one request | 25 rows, order kept |   |   |   |   |   |   |
| TRK-04 | IF-02 | TMS shipment tracking | 1 | N | Unknown PRO number | Not-found message, HTTP 404 from service |   |   |   |   |   |   |
| TRK-05 | IF-02 | TMS shipment tracking | 1 | N | Delivered shipment shows receiver name and time | Matches TMS delivery event, local time |   |   |   |   |   |   |
| TRK-06 | IF-02 | TMS shipment tracking | 1 | N | Exception status (OS&amp;D) shown | Exception code and text match TMS |   |   |   |   |   |   |
| RTE-01 | IF-03 | Rating engine | 1 | Y | Standard LTL quote, customer tariff | Total equals rating engine total to the cent |   |   |   |   |   |   |
| RTE-02 | IF-03 | Rating engine | 1 | N | Quote with liftgate and residential accessorials | Accessorial lines present and priced |   |   |   |   |   |   |
| RTE-03 | IF-03 | Rating engine | 1 | N | Multi-class shipment | Each class rated, deficit weight applied |   |   |   |   |   |   |
| RTE-04 | IF-03 | Rating engine | 1 | N | Volume quote over 6 pallets | Routed to volume tariff |   |   |   |   |   |   |
| RTE-05 | IF-03 | Rating engine | 1 | N | Expired customer tariff | Falls back to general tariff with notice |   |   |   |   |   |   |
| RTE-06 | IF-03 | Rating engine | 1 | Y | Quote saved and recalled by quote number | Same total, same expiry date |   |   |   |   |   |   |
| RTE-07 | IF-03 | Rating engine | 1 | Y | Fuel surcharge for current week | Percent matches published table |   |   |   |   |   |   |
| BOL-01 | IF-04 | TMS bill of lading | 1 | Y | Create BOL from saved quote | BOL number returned, quote fields carried over |   |   |   |   |   |   |
| BOL-02 | IF-04 | TMS bill of lading | 1 | N | Create BOL without quote | BOL number returned |   |   |   |   |   |   |
| BOL-03 | IF-04 | TMS bill of lading | 1 | Y | Hazmat line with UN number | Hazmat fields stored, emergency phone required |   |   |   |   |   |   |
| BOL-04 | IF-04 | TMS bill of lading | 1 | N | Edit BOL before pickup | TMS record updated, version incremented |   |   |   |   |   |   |
| BOL-05 | IF-04 | TMS bill of lading | 1 | N | Create BOL with 20 commodity lines | All 20 lines stored in TMS within 15 s |   |   |   |   |   |   |
| BOL-06 | IF-04 | TMS bill of lading | 1 | N | Cancel BOL | Status VOID in TMS |   |   |   |   |   |   |
| BOL-07 | IF-04 | TMS bill of lading | 1 | N | Print BOL and labels | PDF opens, barcode equals PRO |   |   |   |   |   |   |
| PKU-01 | IF-05 | Pickup dispatch | 1 | Y | Request same-day pickup before cutoff | Dispatch number returned, stop on terminal board |   |   |   |   |   |   |
| PKU-02 | IF-05 | Pickup dispatch | 1 | N | Request after terminal cutoff | Next business day offered |   |   |   |   |   |   |
| PKU-03 | IF-05 | Pickup dispatch | 1 | N | Change ready time | Dispatch stop updated |   |   |   |   |   |   |
| PKU-04 | IF-05 | Pickup dispatch | 1 | N | Pickup in Central time zone | Ready time stored in terminal local time |   |   |   |   |   |   |
| PKU-05 | IF-05 | Pickup dispatch | 1 | N | Cancel pickup | Stop removed from board |   |   |   |   |   |   |
| DOC-01 | IF-06 | Document imaging | 2 | N | Retrieve delivery receipt | Image matches PRO |   |   |   |   |   |   |
| DOC-02 | IF-06 | Document imaging | 2 | N | Retrieve bill of lading image | Image matches PRO |   |   |   |   |   |   |
| DOC-03 | IF-06 | Document imaging | 2 | N | Document not yet scanned | Pending message, no error page |   |   |   |   |   |   |
| DOC-04 | IF-06 | Document imaging | 2 | N | Multi-page TIFF converted to PDF | PDF page count equals source page count |   |   |   |   |   |   |
| DOC-05 | IF-06 | Document imaging | 2 | N | Email document to customer | Message queued with attachment |   |   |   |   |   |   |
| INV-01 | IF-07 | Billing and A/R | 1 | Y | Invoice list for account | Count and open balance match A/R |   |   |   |   |   |   |
| INV-02 | IF-07 | Billing and A/R | 1 | N | Invoice detail | Lines and total match A/R |   |   |   |   |   |   |
| INV-03 | IF-07 | Billing and A/R | 1 | N | Filter by date range | Only invoices in range returned |   |   |   |   |   |   |
| INV-04 | IF-07 | Billing and A/R | 1 | N | Export to CSV | Row count equals list count |   |   |   |   |   |   |
| INV-05 | IF-07 | Billing and A/R | 1 | N | Disputed invoice flagged | Dispute code shown, pay button disabled |   |   |   |   |   |   |
| PAY-01 | IF-08 | Payment gateway | 1 | Y | Pay one invoice by ACH | Receipt number returned, A/R shows one posting |   |   |   |   |   |   |
| PAY-02 | IF-08 | Payment gateway | 1 | Y | Pay one invoice by card | Receipt number returned, A/R shows one posting |   |   |   |   |   |   |
| PAY-03 | IF-08 | Payment gateway | 1 | N | Pay several invoices in one payment | One receipt, one A/R posting per invoice |   |   |   |   |   |   |
| PAY-04 | IF-08 | Payment gateway | 1 | Y | Declined card | Decline message, no A/R posting |   |   |   |   |   |   |
| PAY-05 | IF-08 | Payment gateway | 1 | N | Partial payment | A/R balance reduced by amount paid |   |   |   |   |   |   |
| PAY-06 | IF-08 | Payment gateway | 1 | Y | Same payment submitted twice (same idempotency key) | Original receipt returned, one A/R posting |   |   |   |   |   |   |
| PAY-07 | IF-08 | Payment gateway | 1 | Y | Gateway timeout | Payment shown as pending, no A/R posting until confirmed |   |   |   |   |   |   |
| PAY-08 | IF-08 | Payment gateway | 1 | N | Daily settlement file | File total equals day's receipts |   |   |   |   |   |   |
| CLM-01 | IF-09 | Claims system | 2 | N | File a damage claim | Claim number returned |   |   |   |   |   |   |
| CLM-02 | IF-09 | Claims system | 2 | N | Claim status lookup | Status matches claims system |   |   |   |   |   |   |
| CLM-03 | IF-09 | Claims system | 2 | N | Attach photos to claim | Files stored with full original file names |   |   |   |   |   |   |
| CLM-04 | IF-09 | Claims system | 2 | N | Claim on unknown PRO | Refused with message |   |   |   |   |   |   |
| EDI-01 | IF-10 | EDI and customer API gateway | 1 | Y | API: tracking call with valid key | HTTP 200, schema valid |   |   |   |   |   |   |
| EDI-02 | IF-10 | EDI and customer API gateway | 1 | Y | API: revoked key | HTTP 401 |   |   |   |   |   |   |
| EDI-03 | IF-10 | EDI and customer API gateway | 1 | N | AS2: inbound 204 load tender | 997 returned, tender in TMS |   |   |   |   |   |   |
| EDI-04 | IF-10 | EDI and customer API gateway | 1 | N | AS2: inbound 211 bill of lading | 997 returned, BOL in TMS |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: Performance**

| Load test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WEB-STD-014 section 5. Times in seconds. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Steady window start (ET) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Steady window end (ET) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Threads in window |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Samples in window |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Errors in window |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| p95, all transactions, first 15 min |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| p95, all transactions, last 15 min |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drift % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drift result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Transaction | Class | Target samples | Samples | % of target | Errors | Error % | Median | p95 | p95 limit | Baseline p95 | Change % | Result | Severity | Finding no. |
| T01 | Sign in | B | 1200 |   |   |   |   |   |   | 4 |   |   |   |   |   |
| T02 | Dashboard | A | 1500 |   |   |   |   |   |   | 2 |   |   |   |   |   |
| T03 | Track one PRO | A | 3200 |   |   |   |   |   |   | 2 |   |   |   |   |   |
| T04 | Track 25 PROs | A | 900 |   |   |   |   |   |   | 2 |   |   |   |   |   |
| T05 | Rate quote | B | 1800 |   |   |   |   |   |   | 4 |   |   |   |   |   |
| T06 | Create BOL | B | 1100 |   |   |   |   |   |   | 4 |   |   |   |   |   |
| T07 | Pickup request | B | 650 |   |   |   |   |   |   | 4 |   |   |   |   |   |
| T08 | Document image | C | 1000 |   |   |   |   |   |   | 6 |   |   |   |   |   |
| T09 | Invoice list | A | 600 |   |   |   |   |   |   | 2 |   |   |   |   |   |
| T10 | Submit payment | B | 250 |   |   |   |   |   |   | 4 |   |   |   |   |   |
| T11 | Claim status | A | 200 |   |   |   |   |   |   | 2 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Security**

| Security configuration checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| WEB-STD-014 section 6. One line per control and host. |   |   |   |   |   |   |
| Control | Requirement | Host | Severity if failed | Result | Finding no. | Observed value and evidence |
| S-01 | SSLv2, SSLv3, TLS 1.0 and TLS 1.1 are not offered | stage-my.swancreekfreight.com | 1 |   |   |   |
| S-01 | SSLv2, SSLv3, TLS 1.0 and TLS 1.1 are not offered | stage-api.swancreekfreight.com | 1 |   |   |   |
| S-02 | TLS 1.2 and TLS 1.3 are both offered | stage-my.swancreekfreight.com | 3 |   |   |   |
| S-02 | TLS 1.2 and TLS 1.3 are both offered | stage-api.swancreekfreight.com | 3 |   |   |   |
| S-03 | No CBC, 3DES, RC4, NULL, export or anonymous cipher suites; forward secrecy on every suite | stage-my.swancreekfreight.com | 2 |   |   |   |
| S-03 | No CBC, 3DES, RC4, NULL, export or anonymous cipher suites; forward secrecy on every suite | stage-api.swancreekfreight.com | 2 |   |   |   |
| S-04 | Certificate: trusted chain, name matches host, RSA 2048 / EC 256 or better, 30 days or more left on the test date | stage-my.swancreekfreight.com | 2 |   |   |   |
| S-04 | Certificate: trusted chain, name matches host, RSA 2048 / EC 256 or better, 30 days or more left on the test date | stage-api.swancreekfreight.com | 2 |   |   |   |
| S-05 | No TLS vulnerability reported by testssl -U (LUCKY13 is the CBC condition and is scored under S-03) | stage-my.swancreekfreight.com | 1 |   |   |   |
| S-05 | No TLS vulnerability reported by testssl -U (LUCKY13 is the CBC condition and is scored under S-03) | stage-api.swancreekfreight.com | 1 |   |   |   |
| S-06 | http:// answers with 301 or 308 to https:// on the same host | stage-my.swancreekfreight.com | 2 |   |   |   |
| S-06 | http:// answers with 301 or 308 to https:// on the same host | stage-api.swancreekfreight.com | 2 |   |   |   |
| S-07 | Strict-Transport-Security, max-age 31536000 or more, includeSubDomains | stage-my.swancreekfreight.com | 2 |   |   |   |
| S-07 | Strict-Transport-Security, max-age 31536000 or more, includeSubDomains | stage-api.swancreekfreight.com | 2 |   |   |   |
| S-08 | Content-Security-Policy present with frame-ancestors; no 'unsafe-inline' or 'unsafe-eval' in script-src | stage-my.swancreekfreight.com | 2 |   |   |   |
| S-08 | Content-Security-Policy present with frame-ancestors; no 'unsafe-inline' or 'unsafe-eval' in script-src | stage-api.swancreekfreight.com | 2 | N/A |   | Does not apply to this host |
| S-09 | X-Content-Type-Options: nosniff | stage-my.swancreekfreight.com | 3 |   |   |   |
| S-09 | X-Content-Type-Options: nosniff | stage-api.swancreekfreight.com | 3 |   |   |   |
| S-10 | Referrer-Policy strict-origin-when-cross-origin or stricter | stage-my.swancreekfreight.com | 3 |   |   |   |
| S-10 | Referrer-Policy strict-origin-when-cross-origin or stricter | stage-api.swancreekfreight.com | 3 | N/A |   | Does not apply to this host |
| S-11 | Every session or sign-in cookie has Secure, HttpOnly and SameSite=Lax or Strict (the anti-forgery cookie SCFL\_XSRF is exempt from HttpOnly) | stage-my.swancreekfreight.com | 2 |   |   |   |
| S-11 | Every session or sign-in cookie has Secure, HttpOnly and SameSite=Lax or Strict (the anti-forgery cookie SCFL\_XSRF is exempt from HttpOnly) | stage-api.swancreekfreight.com | 2 | N/A |   | Does not apply to this host |
| S-12 | No product version in Server, X-Powered-By or similar headers | stage-my.swancreekfreight.com | 3 |   |   |   |
| S-12 | No product version in Server, X-Powered-By or similar headers | stage-api.swancreekfreight.com | 3 |   |   |   |
| S-13 | CORS: an untrusted Origin is not allowed back; no wildcard with credentials | stage-my.swancreekfreight.com | 1 |   |   |   |
| S-13 | CORS: an untrusted Origin is not allowed back; no wildcard with credentials | stage-api.swancreekfreight.com | 1 |   |   |   |
| S-14 | TRACE is refused | stage-my.swancreekfreight.com | 3 |   |   |   |
| S-14 | TRACE is refused | stage-api.swancreekfreight.com | 3 |   |   |   |
| S-15 | Account data without a session or token is refused (401, or 302 to sign-in) | stage-my.swancreekfreight.com | 1 |   |   |   |
| S-15 | Account data without a session or token is refused (401, or 302 to sign-in) | stage-api.swancreekfreight.com | 1 |   |   |   |
| S-16 | Account data belonging to another customer is refused (403 or 404) | stage-my.swancreekfreight.com | 1 |   |   |   |
| S-16 | Account data belonging to another customer is refused (403 or 404) | stage-api.swancreekfreight.com | 1 |   |   |   |
| S-17 | Sign-in is throttled (429) by the sixth failed attempt | stage-my.swancreekfreight.com | 2 |   |   |   |
| S-17 | Sign-in is throttled (429) by the sixth failed attempt | stage-api.swancreekfreight.com | 2 | N/A |   | Does not apply to this host |
| S-18 | ZAP scan: no alert of Medium or High risk that is not waived | stage-my.swancreekfreight.com | By alert |   |   |   |
| S-18 | ZAP scan: no alert of Medium or High risk that is not waived | stage-api.swancreekfreight.com | By alert |   |   |   |

**Sheet: Findings**

| Findings log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| WEB-STD-014 sections 7 and 8. |   |   |   |   |   |   |   |   |   |   |
| Finding no. | Area | Test ref. | Host or interface | Condition | Severity | Status | Waiver no. | Waiver expires | First found in | Evidence |

## WEB-STD-014\_rev6.docx

[Open the file](inputs/WEB-STD-014_rev6.docx) · Word document, 42 KB

| **Standard** | **Revision** | **Effective** | **Owner**                                 | **Approved by**                                                                   |
|--------------|--------------|---------------|-------------------------------------------|-----------------------------------------------------------------------------------|
| WEB-STD-014  | 6            | 07/01/2025    | Stephanie Hansen, Manager, Web Operations | Adam Richards, Director, Digital Platforms; Bonnie Lawrence, Information Security |

#### 1. Scope and timing

This standard covers the customer portal and the customer API. The full suite runs before every major release, and once in any quarter that has no major release. A major release is one that changes an interface, a hosting component or a payment function.

#### 2. Environment

Tests run in preprod on the release candidate build. The hosts are stage-my.swancreekfreight.com (portal) and stage-api.swancreekfreight.com (API). Preprod has half the capacity of production, so load is set at half of the production peak hour. Certificates issued by the company root are trusted in preprod.

#### 3. The record

Results go on form WEB-F-014, the Release Test Record. Every line on the form gets a result. Each result names the file it came from and, where it is not a plain pass, the value that was observed. Times are recorded in seconds to two decimals, error rates in percent to two decimals, and other percentages to one decimal. Limits are applied to the recorded figures.

#### 4. Integration tests

The suite has 66 cases over 12 interfaces. Tier 1 interfaces carry freight, money or customer access. Critical cases are marked on the form.

**Table 1. Interfaces**

| **No.** | **Interface**                      | **Tier** | **Cases**        |
|---------|------------------------------------|----------|------------------|
| IF-01   | Single sign-on (identity provider) | 1        | SSO-01 to SSO-06 |
| IF-02   | TMS shipment tracking              | 1        | TRK-01 to TRK-06 |
| IF-03   | Rating engine                      | 1        | RTE-01 to RTE-07 |
| IF-04   | TMS bill of lading                 | 1        | BOL-01 to BOL-07 |
| IF-05   | Pickup dispatch                    | 1        | PKU-01 to PKU-05 |
| IF-06   | Document imaging                   | 2        | DOC-01 to DOC-05 |
| IF-07   | Billing and A/R                    | 1        | INV-01 to INV-05 |
| IF-08   | Payment gateway                    | 1        | PAY-01 to PAY-08 |
| IF-09   | Claims system                      | 2        | CLM-01 to CLM-04 |
| IF-10   | EDI and customer API gateway       | 1        | EDI-01 to EDI-06 |
| IF-11   | Address validation service         | 2        | ADR-01 to ADR-03 |
| IF-12   | Email and SMS notices              | 2        | NTF-01 to NTF-04 |

Re-runs. A failed case may be re-run in the same test window. A pass on re-run replaces the first result only if the run log names an environment cause (test data, test tool, certificate, network) and shows it was corrected. Without one, the first result stands and the case is recorded as failed and intermittent. Both results are always entered.

A case that could not be run is recorded as Not run.

**Table 2. Severity of integration results**

| **Result**                                | **Severity**                   |
|-------------------------------------------|--------------------------------|
| Critical case on a Tier 1 interface fails | 1                              |
| Other case on a Tier 1 interface fails    | 2                              |
| Case on a Tier 2 interface fails          | 3                              |
| Case on a Tier 2 interface not run        | 3                              |
| Case on a Tier 1 interface not run        | Gate is Incomplete (section 9) |

#### 5. Load test

**Table 3. Workload**

| **No.** | **Transaction** | **Class** | **Production peak hour** | **Target samples in window** |
|---------|-----------------|-----------|--------------------------|------------------------------|
| T01     | Sign in         | B         | 2,400                    | 1,200                        |
| T02     | Dashboard       | A         | 3,000                    | 1,500                        |
| T03     | Track one PRO   | A         | 6,400                    | 3,200                        |
| T04     | Track 25 PROs   | A         | 1,800                    | 900                          |
| T05     | Rate quote      | B         | 3,600                    | 1,800                        |
| T06     | Create BOL      | B         | 2,200                    | 1,100                        |
| T07     | Pickup request  | B         | 1,300                    | 650                          |
| T08     | Document image  | C         | 2,000                    | 1,000                        |
| T09     | Invoice list    | A         | 1,200                    | 600                          |
| T10     | Submit payment  | B         | 500                      | 250                          |
| T11     | Claim status    | A         | 400                      | 200                          |
|         | Total           |           | 24,800                   | 12,400                       |

Window. Only the 60 minutes of steady load count. The window opens when all threads are running and closes when ramp-down begins; the run log gives both times. A sample is in the window if its start time (JMeter timeStamp) is at or after the opening and before the closing.

Error. A sample is an error if JMeter recorded success as false, whatever the HTTP status. Error rate is errors divided by all samples of that transaction in the window.

Response time. Use the elapsed field of successful samples. Percentiles are nearest-rank: with n values sorted in rising order, p95 is the value at position 0.95 × n, rounded up.

Change from baseline. Compare p95 with the recorded p95 of the last release that was accepted.

Drift. Compare p95 of all successful samples, all transactions together, in the last 15 minutes of the window with the same figure for the first 15 minutes.

**Table 4. Limits**

| **Measure**                  | **Limit**                 | **Severity if missed**                     |
|------------------------------|---------------------------|--------------------------------------------|
| p95, class A (lookup)        | 2.00 s                    | 2; 1 if more than 50% over the limit       |
| p95, class B (transaction)   | 4.00 s                    | 2; 1 if more than 50% over the limit       |
| p95, class C (document)      | 6.00 s                    | 2; 1 if more than 50% over the limit       |
| Error rate, each transaction | 0.50%                     | 2; 1 if above 5.00%                        |
| Samples, each transaction    | 95.0% of target or more   | Transaction is Not run; gate is Incomplete |
| Drift                        | No more than 10.0% slower | 2                                          |
| p95 change from baseline     | No more than 15.0% slower | 3 (regression)                             |

A transaction fails if it misses its p95 or error limit. A transaction that meets both but is more than 15.0% slower than baseline passes with a regression finding.

#### 6. Security configuration

Run testssl, the HTTP probes and the ZAP scan against both hosts after the load test.

**Table 5. Controls**

| **No.** | **Requirement**                                                                                                                             | **Severity** | **Hosts** |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------|--------------|-----------|
| S-01    | SSLv2, SSLv3, TLS 1.0 and TLS 1.1 are not offered                                                                                           | 1            | Both      |
| S-02    | TLS 1.2 and TLS 1.3 are both offered                                                                                                        | 3            | Both      |
| S-03    | No CBC, 3DES, RC4, NULL, export or anonymous cipher suites; forward secrecy on every suite                                                  | 2            | Both      |
| S-04    | Certificate: trusted chain, name matches host, RSA 2048 / EC 256 or better, 30 days or more left on the test date                           | 2            | Both      |
| S-05    | No TLS vulnerability reported by testssl -U (LUCKY13 is the CBC condition and is scored under S-03)                                         | 1            | Both      |
| S-06    | http:// answers with 301 or 308 to https:// on the same host                                                                                | 2            | Both      |
| S-07    | Strict-Transport-Security, max-age 31536000 or more, includeSubDomains                                                                      | 2            | Both      |
| S-08    | Content-Security-Policy present with frame-ancestors; no 'unsafe-inline' or 'unsafe-eval' in script-src                                     | 2            | Portal    |
| S-09    | X-Content-Type-Options: nosniff                                                                                                             | 3            | Both      |
| S-10    | Referrer-Policy strict-origin-when-cross-origin or stricter                                                                                 | 3            | Portal    |
| S-11    | Every session or sign-in cookie has Secure, HttpOnly and SameSite=Lax or Strict (the anti-forgery cookie SCFL_XSRF is exempt from HttpOnly) | 2            | Portal    |
| S-12    | No product version in Server, X-Powered-By or similar headers                                                                               | 3            | Both      |
| S-13    | CORS: an untrusted Origin is not allowed back; no wildcard with credentials                                                                 | 1            | Both      |
| S-14    | TRACE is refused                                                                                                                            | 3            | Both      |
| S-15    | Account data without a session or token is refused (401, or 302 to sign-in)                                                                 | 1            | Both      |
| S-16    | Account data belonging to another customer is refused (403 or 404)                                                                          | 1            | Both      |
| S-17    | Sign-in is throttled (429) by the sixth failed attempt                                                                                      | 2            | Portal    |
| S-18    | ZAP scan: no alert of Medium or High risk that is not waived                                                                                | By alert     | Both      |

ZAP alerts are findings by risk: High is severity 1, Medium is severity 2, Low is severity 3. Informational alerts are not logged. Low alerts are logged but do not fail S-18.

#### 7. Findings

- One condition is one finding, however many tests or tools report it. Cite each source. If two sources give different severities, the more severe one applies. A failed transaction is one finding even if it misses more than one limit.

- An alert already scored under S-01 to S-17 is logged under that control.

- New findings are numbered by release, 26.1-01 for example, in the order they appear on the form.

- Every finding that was Open or Waived on the last accepted record is brought forward under its old number. If the condition is still there it stays Open or Waived. If it is gone, it is marked Closed and the passing result is cited. Closed findings drop off the next record.

#### 8. Waivers

Information Security may waive a finding for a fixed time. A waiver counts if the test date is on or before its expiry date. A finding with a waiver in force is recorded as Waived, and its line on the form as Fail (waived). Once the waiver has expired the finding is Open at its full severity. Waivers are shown on the findings log.

#### 9. Gate

**Table 6. Gate results**

| **Gate result** | **Condition**                                                                          |
|-----------------|----------------------------------------------------------------------------------------|
| Incomplete      | Any Tier 1 case, transaction or control was not run, and no severity 1 finding is open |
| Fail            | One or more severity 1 findings are open                                               |
| Conditional     | No severity 1 finding is open; one or more severity 2 findings are open                |
| Pass            | No severity 1 or severity 2 finding is open                                            |

Severity 3 findings do not affect the gate. The basis for the gate result states which findings decide it, then the rest of the position in brief. It is read out at the Change Advisory Board, so it is written in full sentences that stand without the other sheets.

## portal\_26.1\_integration.xml

[Open the file](inputs/portal_26.1_integration.xml) · XML, 12 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<testsuites name="portal-integration 26.1.0-rc4 preprod" tests="70" failures="6" errors="0" skipped="1" time="212.895">
  <testsuite name="IF-01 Single sign-on (identity provider)" timestamp="2026-01-17T18:21:04-05:00" tests="6" failures="0" errors="0" skipped="0" time="20.506">
    <testcase name="SSO-01 Sign in with valid customer account" classname="IF-01 Single sign-on (identity provider)" time="2.767"/>
    <testcase name="SSO-02 Sign in with wrong password" classname="IF-01 Single sign-on (identity provider)" time="3.219"/>
    <testcase name="SSO-03 Multi-factor prompt on new device" classname="IF-01 Single sign-on (identity provider)" time="3.422"/>
    <testcase name="SSO-04 Password reset link" classname="IF-01 Single sign-on (identity provider)" time="3.981"/>
    <testcase name="SSO-05 Role mapping: shipper / consignee / third party" classname="IF-01 Single sign-on (identity provider)" time="3.212"/>
    <testcase name="SSO-06 Sign out ends session at portal and identity provider" classname="IF-01 Single sign-on (identity provider)" time="3.905"/>
  </testsuite>
  <testsuite name="IF-02 TMS shipment tracking" timestamp="2026-01-17T18:22:25-05:00" tests="6" failures="0" errors="0" skipped="0" time="11.694">
    <testcase name="TRK-01 Track by PRO number" classname="IF-02 TMS shipment tracking" time="3.593"/>
    <testcase name="TRK-02 Track by customer PO number" classname="IF-02 TMS shipment tracking" time="3.349"/>
    <testcase name="TRK-03 Track 25 PROs in one request" classname="IF-02 TMS shipment tracking" time="1.346"/>
    <testcase name="TRK-04 Unknown PRO number" classname="IF-02 TMS shipment tracking" time="0.597"/>
    <testcase name="TRK-05 Delivered shipment shows receiver name and time" classname="IF-02 TMS shipment tracking" time="0.996"/>
    <testcase name="TRK-06 Exception status (OS&amp;D) shown" classname="IF-02 TMS shipment tracking" time="1.813"/>
  </testsuite>
  <testsuite name="IF-03 Rating engine" timestamp="2026-01-17T18:23:51-05:00" tests="7" failures="0" errors="0" skipped="0" time="13.899">
    <testcase name="RTE-01 Standard LTL quote, customer tariff" classname="IF-03 Rating engine" time="1.847"/>
    <testcase name="RTE-02 Quote with liftgate and residential accessorials" classname="IF-03 Rating engine" time="0.788"/>
    <testcase name="RTE-03 Multi-class shipment" classname="IF-03 Rating engine" time="1.347"/>
    <testcase name="RTE-04 Volume quote over 6 pallets" classname="IF-03 Rating engine" time="3.178"/>
    <testcase name="RTE-05 Expired customer tariff" classname="IF-03 Rating engine" time="1.951"/>
    <testcase name="RTE-06 Quote saved and recalled by quote number" classname="IF-03 Rating engine" time="1.092"/>
    <testcase name="RTE-07 Fuel surcharge for current week" classname="IF-03 Rating engine" time="3.696"/>
  </testsuite>
  <testsuite name="IF-04 TMS bill of lading" timestamp="2026-01-17T18:25:28-05:00" tests="7" failures="1" errors="0" skipped="0" time="42.238">
    <testcase name="BOL-01 Create BOL from saved quote" classname="IF-04 TMS bill of lading" time="1.006"/>
    <testcase name="BOL-02 Create BOL without quote" classname="IF-04 TMS bill of lading" time="3.429"/>
    <testcase name="BOL-03 Hazmat line with UN number" classname="IF-04 TMS bill of lading" time="0.927"/>
    <testcase name="BOL-04 Edit BOL before pickup" classname="IF-04 TMS bill of lading" time="2.746"/>
    <testcase name="BOL-05 Create BOL with 20 commodity lines" classname="IF-04 TMS bill of lading" time="30.012">
      <failure type="AssertionError" message="expected POST /v3/bol to answer within 15000 ms but no response was received in 30000 ms"><![CDATA[AssertionError: request timed out (ESOCKETTIMEDOUT)
  at POST https://stage-api.swancreekfreight.com/v3/bol
  payload lines: 20   correlation-id: 7f3c02e1-bol05
  TMS lookup after 60 s: no BOL found for reference QA261-BOL05]]></failure>
    </testcase>
    <testcase name="BOL-06 Cancel BOL" classname="IF-04 TMS bill of lading" time="0.407"/>
    <testcase name="BOL-07 Print BOL and labels" classname="IF-04 TMS bill of lading" time="3.711"/>
  </testsuite>
  <testsuite name="IF-05 Pickup dispatch" timestamp="2026-01-17T18:27:23-05:00" tests="5" failures="0" errors="0" skipped="0" time="11.043">
    <testcase name="PKU-01 Request same-day pickup before cutoff" classname="IF-05 Pickup dispatch" time="3.340"/>
    <testcase name="PKU-02 Request after terminal cutoff" classname="IF-05 Pickup dispatch" time="4.048"/>
    <testcase name="PKU-03 Change ready time" classname="IF-05 Pickup dispatch" time="1.030"/>
    <testcase name="PKU-04 Pickup in Central time zone" classname="IF-05 Pickup dispatch" time="1.033"/>
    <testcase name="PKU-05 Cancel pickup" classname="IF-05 Pickup dispatch" time="1.592"/>
  </testsuite>
  <testsuite name="IF-06 Document imaging" timestamp="2026-01-17T18:28:46-05:00" tests="5" failures="1" errors="0" skipped="0" time="13.603">
    <testcase name="DOC-01 Retrieve delivery receipt" classname="IF-06 Document imaging" time="2.449"/>
    <testcase name="DOC-02 Retrieve bill of lading image" classname="IF-06 Document imaging" time="2.976"/>
    <testcase name="DOC-03 Document not yet scanned" classname="IF-06 Document imaging" time="1.178"/>
    <testcase name="DOC-04 Multi-page TIFF converted to PDF" classname="IF-06 Document imaging" time="3.976">
      <failure type="AssertionError" message="expected PDF page count 3 to equal source page count 4"><![CDATA[AssertionError: expected 3 to equal 4
  source: QA-POD-0417.tif (4 pages)
  returned: application/pdf, 3 pages, last page missing
  at GET https://stage-api.swancreekfreight.com/v3/documents/QA-POD-0417]]></failure>
    </testcase>
    <testcase name="DOC-05 Email document to customer" classname="IF-06 Document imaging" time="3.024"/>
  </testsuite>
  <testsuite name="IF-07 Billing and A/R" timestamp="2026-01-17T18:30:23-05:00" tests="5" failures="0" errors="0" skipped="0" time="5.941">
    <testcase name="INV-01 Invoice list for account" classname="IF-07 Billing and A/R" time="1.535"/>
    <testcase name="INV-02 Invoice detail" classname="IF-07 Billing and A/R" time="1.773"/>
    <testcase name="INV-03 Filter by date range" classname="IF-07 Billing and A/R" time="1.031"/>
    <testcase name="INV-04 Export to CSV" classname="IF-07 Billing and A/R" time="0.954"/>
    <testcase name="INV-05 Disputed invoice flagged" classname="IF-07 Billing and A/R" time="0.648"/>
  </testsuite>
  <testsuite name="IF-08 Payment gateway" timestamp="2026-01-17T18:31:47-05:00" tests="8" failures="1" errors="0" skipped="0" time="48.538">
    <testcase name="PAY-01 Pay one invoice by ACH" classname="IF-08 Payment gateway" time="3.506"/>
    <testcase name="PAY-02 Pay one invoice by card" classname="IF-08 Payment gateway" time="2.627"/>
    <testcase name="PAY-03 Pay several invoices in one payment" classname="IF-08 Payment gateway" time="2.665"/>
    <testcase name="PAY-04 Declined card" classname="IF-08 Payment gateway" time="3.089"/>
    <testcase name="PAY-05 Partial payment" classname="IF-08 Payment gateway" time="0.651"/>
    <testcase name="PAY-06 Same payment submitted twice (same idempotency key)" classname="IF-08 Payment gateway" time="1.750">
      <failure type="AssertionError" message="expected second receiptId 'RCP-88204117' to equal first receiptId 'RCP-88204116'"><![CDATA[AssertionError: duplicate payment accepted
  request 1: POST /v3/payments  Idempotency-Key: qa261-pay06-a  201  RCP-88204116
  request 2: POST /v3/payments  Idempotency-Key: qa261-pay06-a  201  RCP-88204117
  A/R postings for invoice 70311942: expected 1, found 2 (USD 418.60 each)]]></failure>
    </testcase>
    <testcase name="PAY-07 Gateway timeout" classname="IF-08 Payment gateway" time="31.204"/>
    <testcase name="PAY-08 Daily settlement file" classname="IF-08 Payment gateway" time="3.046"/>
  </testsuite>
  <testsuite name="IF-09 Claims system" timestamp="2026-01-17T18:33:46-05:00" tests="4" failures="0" errors="0" skipped="0" time="10.029">
    <testcase name="CLM-01 File a damage claim" classname="IF-09 Claims system" time="2.229"/>
    <testcase name="CLM-02 Claim status lookup" classname="IF-09 Claims system" time="3.078"/>
    <testcase name="CLM-03 Attach photos to claim" classname="IF-09 Claims system" time="0.617"/>
    <testcase name="CLM-04 Claim on unknown PRO" classname="IF-09 Claims system" time="4.105"/>
  </testsuite>
  <testsuite name="IF-10 EDI and customer API gateway" timestamp="2026-01-17T18:34:57-05:00" tests="6" failures="2" errors="0" skipped="0" time="14.010">
    <testcase name="EDI-01 API: tracking call with valid key" classname="IF-10 EDI and customer API gateway" time="4.007"/>
    <testcase name="EDI-02 API: revoked key" classname="IF-10 EDI and customer API gateway" time="1.759"/>
    <testcase name="EDI-03 AS2: inbound 204 load tender" classname="IF-10 EDI and customer API gateway" time="1.936">
      <failure type="AssertionError" message="AS2 send failed: partner certificate expired"><![CDATA[AS2 MDN: processed/Error: authentication-failed
  partner: QAPARTNER01   certificate notAfter: 2026-01-15T23:59:59Z]]></failure>
    </testcase>
    <testcase name="EDI-04 AS2: inbound 211 bill of lading" classname="IF-10 EDI and customer API gateway" time="2.486">
      <failure type="AssertionError" message="AS2 send failed: partner certificate expired"><![CDATA[AS2 MDN: processed/Error: authentication-failed
  partner: QAPARTNER01   certificate notAfter: 2026-01-15T23:59:59Z]]></failure>
    </testcase>
    <testcase name="EDI-05 Outbound 214 status message" classname="IF-10 EDI and customer API gateway" time="1.992"/>
    <testcase name="EDI-06 Outbound 210 invoice" classname="IF-10 EDI and customer API gateway" time="1.830"/>
  </testsuite>
  <testsuite name="IF-11 Address validation service" timestamp="2026-01-17T18:36:11-05:00" tests="3" failures="0" errors="0" skipped="0" time="7.980">
    <testcase name="ADR-01 Valid street address" classname="IF-11 Address validation service" time="2.121"/>
    <testcase name="ADR-02 ZIP and city do not match" classname="IF-11 Address validation service" time="3.089"/>
    <testcase name="ADR-03 Service unavailable" classname="IF-11 Address validation service" time="2.770"/>
  </testsuite>
  <testsuite name="IF-12 Email and SMS notices" timestamp="2026-01-17T18:37:30-05:00" tests="4" failures="0" errors="0" skipped="1" time="4.343">
    <testcase name="NTF-01 Delivery notice by email" classname="IF-12 Email and SMS notices" time="0.852"/>
    <testcase name="NTF-02 Exception notice by email" classname="IF-12 Email and SMS notices" time="1.335"/>
    <testcase name="NTF-03 Delivery notice by SMS" classname="IF-12 Email and SMS notices" time="0.000">
      <skipped message="SMS sandbox number not provisioned"/>
    </testcase>
    <testcase name="NTF-04 Unsubscribe" classname="IF-12 Email and SMS notices" time="2.156"/>
  </testsuite>
  <testsuite name="IF-10 EDI and customer API gateway (re-run)" timestamp="2026-01-17T19:22:10-05:00" tests="2" failures="0" errors="0" skipped="0" time="4.142">
    <testcase name="EDI-03 AS2: inbound 204 load tender" classname="IF-10 EDI and customer API gateway" time="1.748"/>
    <testcase name="EDI-04 AS2: inbound 211 bill of lading" classname="IF-10 EDI and customer API gateway" time="2.394"/>
  </testsuite>
  <testsuite name="IF-04 TMS bill of lading (re-run)" timestamp="2026-01-17T19:38:42-05:00" tests="1" failures="0" errors="0" skipped="0" time="4.118">
    <testcase name="BOL-05 Create BOL with 20 commodity lines" classname="IF-04 TMS bill of lading" time="4.118"/>
  </testsuite>
  <testsuite name="IF-08 Payment gateway (re-run)" timestamp="2026-01-17T19:44:03-05:00" tests="1" failures="1" errors="0" skipped="0" time="0.811">
    <testcase name="PAY-06 Same payment submitted twice (same idempotency key)" classname="IF-08 Payment gateway" time="0.811">

… (the rest is in the original file)
```

## portal\_26.1\_load.jtl

[Open the file](inputs/portal_26.1_load.jtl) · JTL file, 1.4 MB

```
timeStamp,elapsed,label,responseCode,responseMessage,threadName,success,failureMessage,bytes,sentBytes,grpThreads,allThreads,Latency,Connect
1768698001200,212,SETUP load test accounts,200,OK,10.44.18.21-setUp Thread Group 1-1,true,,2210,388,1,1,205,11
1768698001290,243,SETUP load test accounts,200,OK,10.44.18.22-setUp Thread Group 1-1,true,,2210,388,1,1,205,11
1768698047577,838,T01 Sign in,200,OK,10.44.18.22-Session 1-1,true,,15323,1460,1,3,675,0
1768698048170,1583,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-1,true,,5652,1839,1,3,1511,0
1768698050172,406,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-1,true,,7531,715,1,3,366,13
1768698050842,884,T01 Sign in,200,OK,10.44.18.21-Session 1-1,true,,20379,1494,1,3,846,0
1768698056894,432,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-1,true,,7601,736,1,4,391,13
1768698060730,383,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-1,true,,6263,717,1,4,352,19
1768698068290,391,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-1,true,,6189,716,1,5,284,6
1768698076010,2976,T08 Document image,200,OK,10.44.18.21-Documents 1-1,true,,288948,661,1,6,2767,0
1768698081737,697,T02 Dashboard,200,OK,10.44.18.21-Session 1-1,true,,87257,921,1,6,605,0
1768698082667,3148,T08 Document image,200,OK,10.44.18.22-Documents 1-1,true,,334021,721,1,6,2557,0
1768698088546,576,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-1,true,,6938,704,2,7,492,0
1768698099810,924,T01 Sign in,200,OK,10.44.18.22-Session 1-1,true,,13051,1450,2,8,678,0
1768698102633,414,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-2,true,,5651,695,2,8,329,0
1768698103896,730,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-1,true,,6602,681,2,9,690,0
1768698117629,1402,T06 Create BOL,200,OK,10.44.18.22-Shipping 1-1,true,,8087,4268,3,10,1213,0
1768698117969,3370,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-3,true,,6006,1797,3,10,2508,0
1768698121270,1335,T06 Create BOL,200,OK,10.44.18.22-Shipping 1-2,true,,8533,4289,3,10,1190,0
1768698123830,2772,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-3,true,,4272,1802,3,11,2247,0
1768698127333,2134,T07 Pickup request,200,OK,10.44.18.21-Shipping 1-1,true,,3486,1537,3,11,1703,0
1768698131552,2797,T08 Document image,200,OK,10.44.18.21-Documents 1-2,true,,357310,713,2,11,2102,0
1768698136342,318,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-3,true,,6510,718,3,12,253,0
1768698140503,672,T01 Sign in,200,OK,10.44.18.21-Session 1-2,true,,22459,1457,2,12,555,17
1768698140327,857,T09 Invoice list,200,OK,10.44.18.21-Billing 1-1,true,,42180,782,1,12,712,0
1768698143384,693,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-1,true,,7400,710,3,13,642,0
1768698144814,813,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-3,true,,45949,1223,3,13,649,0
1768698145188,2144,T08 Document image,200,OK,10.44.18.21-Documents 1-1,true,,297889,663,2,13,1914,0
1768698148598,413,T02 Dashboard,200,OK,10.44.18.22-Session 1-1,true,,121105,907,3,13,378,0
1768698147824,2934,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-1,true,,5333,1818,3,13,2513,0
1768698157241,634,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-2,true,,7138,732,4,14,527,0
1768698157716,401,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-2,true,,5016,693,4,14,347,0
1768698160243,475,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-3,true,,6381,722,4,14,353,0
1768698163185,426,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-2,true,,7366,709,4,15,306,0
1768698163578,674,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-3,true,,8214,665,4,15,615,0
1768698164514,913,T09 Invoice list,200,OK,10.44.18.21-Billing 1-1,true,,46304,755,1,15,871,0
1768698163345,2332,T08 Document image,200,OK,10.44.18.22-Documents 1-2,true,,309966,676,2,15,1805,0
1768698162567,3207,T08 Document image,200,OK,10.44.18.22-Documents 1-1,true,,262154,660,2,15,2680,6
1768698165022,1222,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-4,true,,53898,1216,4,15,1048,0
1768698170408,375,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-4,true,,6058,741,4,15,315,0
1768698170030,892,T01 Sign in,200,OK,10.44.18.22-Session 1-3,true,,26309,1463,3,15,837,0
1768698170003,932,T02 Dashboard,200,OK,10.44.18.22-Session 1-2,true,,118844,873,3,15,748,5
1768698170431,954,T01 Sign in,200,OK,10.44.18.21-Session 1-3,true,,23463,1448,3,15,789,0
1768698172893,337,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-3,true,,5319,739,4,16,274,16
1768698174989,756,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-3,true,,8801,741,4,16,723,0
1768698179834,227,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-1,true,,7214,683,4,16,173,0
1768698182483,3000,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-1,true,,6096,1829,4,17,2282,0
1768698184881,3419,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-1,true,,7365,1852,5,17,2996,7
1768698188141,540,T04 Track 25 PROs,200,OK,10.44.18.22-Tracking 1-1,true,,72745,1216,5,17,492,0
1768698188628,884,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-4,true,,63030,1213,5,17,842,0
1768698190515,1875,T06 Create BOL,200,OK,10.44.18.22-Shipping 1-3,true,,7757,4284,5,17,1619,0
1768698193174,527,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-5,true,,6650,730,5,18,507,9
1768698192565,2382,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-2,true,,5162,1785,5,18,1957,0
1768698197119,529,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-5,true,,7359,732,5,18,480,0
1768698196877,1471,T08 Document image,200,OK,10.44.18.22-Documents 1-2,true,,315786,663,2,18,1233,0
1768698199594,649,T02 Dashboard,200,OK,10.44.18.22-Session 1-1,true,,101353,908,4,18,545,0
1768698199623,657,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-3,true,,8984,677,5,18,631,0
1768698200217,1056,T02 Dashboard,200,OK,10.44.18.21-Session 1-1,true,,99118,914,4,18,911,0
1768698200943,1172,T01 Sign in,200,OK,10.44.18.21-Session 1-1,true,,16408,1491,4,19,1117,0
1768698202745,381,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-3,true,,5588,717,5,19,310,14
1768698203471,857,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-3,true,,7140,732,5,19,744,0
1768698203565,816,T02 Dashboard,200,OK,10.44.18.22-Session 1-3,true,,107478,885,4,19,736,0
1768698203418,1304,T06 Create BOL,200,OK,10.44.18.21-Shipping 1-2,true,,7246,4299,5,19,1238,5
1768698205357,2608,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-1,true,,3373,1851,5,19,2037,0
1768698207527,640,T02 Dashboard,200,OK,10.44.18.21-Session 1-2,true,,87448,949,4,19,609,0
1768698205320,3244,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-5,true,,7784,1821,5,19,2599,0
1768698207936,944,T04 Track 25 PROs,200,OK,10.44.18.22-Tracking 1-2,true,,65063,1225,5,19,821,16
1768698210807,836,T09 Invoice list,200,OK,10.44.18.22-Billing 1-2,true,,36306,711,2,20,782,0
1768698210690,1530,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-3,true,,6069,1834,5,20,1133,0
1768698211795,663,T02 Dashboard,200,OK,10.44.18.22-Session 1-1,true,,102469,875,4,20,511,0
1768698212154,571,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-5,true,,8108,714,5,20,495,0
1768698212919,509,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-2,true,,6147,730,5,20,468,0
1768698214182,465,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-2,true,,6500,722,5,20,434,0
1768698215564,1072,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-5,true,,78522,1210,5,20,900,0
1768698218127,447,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-4,true,,5480,674,5,20,368,0
1768698219079,627,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-1,true,,7067,723,5,20,580,0
1768698224943,1210,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-6,true,,45880,1151,6,21,1162,0
1768698226962,629,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-6,true,,5600,691,6,21,542,0
1768698227610,442,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-6,true,,7481,739,6,21,396,0
1768698228227,360,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-5,true,,7837,675,6,21,309,19
1768698228614,328,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-6,true,,8150,674,6,21,308,0
1768698230699,3887,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-4,true,,4841,1823,6,22,2824,15
1768698234778,2470,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-4,true,,6272,1786,6,22,2022,14
1768698238930,819,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-3,true,,69549,1195,6,22,728,0
1768698239972,456,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-3,true,,7348,666,6,23,374,0
1768698243394,631,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-6,true,,6809,686,6,23,558,0
1768698243038,2930,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-3,true,,4922,1801,6,23,2295,0
1768698246559,439,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-5,true,,5327,664,6,23,347,0
1768698246584,1414,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-3,true,,5066,1857,6,23,1313,0
1768698248032,438,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-2,true,,6228,696,6,23,396,0
1768698248153,876,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-4,true,,8060,708,6,23,642,0
1768698248650,768,T09 Invoice list,200,OK,10.44.18.22-Billing 1-1,true,,40250,772,2,23,555,0
1768698246549,3002,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-5,true,,5389,1833,6,23,2879,0
1768698248316,1885,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-5,true,,4632,1802,6,23,1757,0
1768698251037,1556,T06 Create BOL,200,OK,10.44.18.21-Shipping 1-1,true,,12407,4291,6,24,1320,0
1768698251902,761,T02 Dashboard,200,OK,10.44.18.21-Session 1-1,true,,98260,914,5,24,593,0
1768698252415,347,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-3,true,,5399,676,6,24,288,0
1768698254112,782,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-1,true,,53649,1151,6,24,727,19
1768698254121,1837,T07 Pickup request,200,OK,10.44.18.22-Shipping 1-3,true,,4559,1482,6,24,1679,19
1768698255681,375,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-6,true,,7239,694,6,24,332,0
1768698255804,828,T01 Sign in,200,OK,10.44.18.22-Session 1-1,true,,21828,1516,5,24,646,0
1768698256941,606,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-1,true,,7517,677,6,24,581,17
1768698256674,2032,T06 Create BOL,200,OK,10.44.18.21-Shipping 1-2,true,,10333,4253,6,24,1936,0
1768698257108,2123,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-1,true,,4967,1810,6,24,1766,0
1768698258879,647,T02 Dashboard,200,OK,10.44.18.22-Session 1-2,true,,118528,904,5,24,522,0
1768698259845,906,T06 Create BOL,200,OK,10.44.18.22-Shipping 1-2,true,,8100,4297,7,25,813,0
1768698260327,1048,T02 Dashboard,200,OK,10.44.18.21-Session 1-1,true,,92050,887,5,25,795,0
1768698260596,2970,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-2,true,,6220,1799,7,25,2786,0
1768698263832,261,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-5,true,,5651,726,7,25,235,7
1768698264796,314,T11 Claim status,200,OK,10.44.18.22-Claims 1-1,true,,7672,680,1,25,277,0
1768698266971,1285,T06 Create BOL,200,OK,10.44.18.22-Shipping 1-7,true,,7048,4253,7,25,1224,4
1768698267836,764,T04 Track 25 PROs,200,OK,10.44.18.22-Tracking 1-5,true,,68094,1199,7,25,733,8
1768698268255,558,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-7,true,,6345,688,7,25,524,0
1768698270925,971,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-1,true,,60540,1169,7,26,817,0
1768698272911,647,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-3,true,,5321,726,7,26,531,0
1768698273318,810,T02 Dashboard,200,OK,10.44.18.21-Session 1-4,true,,103727,935,5,26,646,0
1768698276006,1162,T06 Create BOL,200,OK,10.44.18.22-Shipping 1-1,true,,11019,4277,7,26,957,0
1768698273158,4800,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-6,true,,4341,1851,7,26,4153,0
1768698278101,2651,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-2,true,,6471,1804,7,26,2561,0
1768698278630,2749,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-3,true,,6365,1851,7,26,2300,17
1768698281178,1332,T06 Create BOL,200,OK,10.44.18.21-Shipping 1-5,true,,9770,4281,7,27,1234,9
1768698283923,927,T02 Dashboard,200,OK,10.44.18.22-Session 1-3,true,,74237,896,5,27,677,6
1768698282396,2850,T08 Document image,200,OK,10.44.18.21-Documents 1-4,true,,313527,718,4,27,2548,0
1768698287164,398,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-3,true,,10718,683,7,27,305,17
1768698288121,568,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-1,true,,5692,712,7,27,513,0
1768698287694,1408,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-2,true,,65295,1219,7,27,1220,0
1768698287031,2833,T07 Pickup request,200,OK,10.44.18.22-Shipping 1-3,true,,3228,1529,7,27,2263,0
1768698290018,485,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-5,true,,8599,688,7,28,458,0
1768698289897,1487,T06 Create BOL,200,OK,10.44.18.21-Shipping 1-7,true,,7718,4222,7,28,1309,15
1768698292570,885,T09 Invoice list,200,OK,10.44.18.22-Billing 1-2,true,,42998,719,2,28,642,15
1768698293079,399,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-3,true,,6760,741,7,28,352,0
1768698295370,507,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-1,true,,6595,738,8,28,436,13
1768698295509,579,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-8,true,,60596,1159,8,28,421,0
1768698296420,285,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-6,true,,8403,691,8,28,222,14
1768698298150,1410,T06 Create BOL,200,OK,10.44.18.22-Shipping 1-6,true,,9222,4240,8,28,1189,3
1768698300653,2206,T08 Document image,200,OK,10.44.18.22-Documents 1-3,true,,319775,654,4,29,1682,0
1768698304105,474,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-5,true,,6151,691,8,29,436,0
1768698303806,868,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-4,true,,63844,1164,8,29,816,7
1768698305485,415,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-8,true,,6921,712,8,29,392,0
1768698306011,418,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-3,true,,8682,692,8,29,308,0
1768698306871,410,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-1,true,,7090,739,8,29,328,0
1768698308002,292,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-6,true,,6946,711,8,30,244,0
1768698307506,1568,T01 Sign in,200,OK,10.44.18.21-Session 1-2,true,,15945,1518,6,29,1407,0
1768698310937,676,T09 Invoice list,200,OK,10.44.18.22-Billing 1-2,true,,30220,747,2,30,553,16
1768698310866,911,T04 Track 25 PROs,200,OK,10.44.18.22-Tracking 1-6,true,,64157,1150,8,30,682,19
1768698312861,641,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-7,true,,52964,1168,8,30,469,14
1768698312866,686,T06 Create BOL,200,OK,10.44.18.21-Shipping 1-7,true,,11109,4224,8,30,558,0
1768698312350,1466,T01 Sign in,200,OK,10.44.18.22-Session 1-5,true,,19888,1454,6,30,1317,0
1768698313883,251,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-1,true,,6112,668,8,30,215,16
1768698312563,1727,T08 Document image,200,OK,10.44.18.21-Documents 1-4,true,,395303,663,4,30,1528,0
1768698313407,2251,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-3,true,,6178,1825,8,30,2011,0
1768698314665,1142,T06 Create BOL,200,OK,10.44.18.22-Shipping 1-3,true,,13064,4247,8,30,943,0
1768698317203,2279,T08 Document image,200,OK,10.44.18.22-Documents 1-3,true,,268984,709,4,30,1839,0
1768698318783,1016,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-5,true,,49157,1228,8,31,911,0
1768698320053,402,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-4,true,,6702,674,8,31,321,0
1768698318131,2829,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-8,true,,7102,1810,8,31,2061,0
1768698317909,3257,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-8,true,,5840,1823,8,31,2757,0
1768698321594,942,T04 Track 25 PROs,200,OK,10.44.18.22-Tracking 1-3,true,,56342,1228,8,31,909,0
1768698321803,1057,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-3,true,,7699,1848,8,31,884,0
1768698322696,584,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-4,true,,6480,712,8,31,498,12
1768698323127,905,T02 Dashboard,200,OK,10.44.18.21-Session 1-1,true,,88384,903,6,31,703,0
1768698323317,825,T04 Track 25 PROs,200,OK,10.44.18.22-Tracking 1-7,true,,54118,1218,8,31,595,0
1768698326159,974,T09 Invoice list,200,OK,10.44.18.21-Billing 1-3,true,,46248,782,3,31,785,0
1768698326846,289,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-3,true,,7241,708,8,31,237,0
1768698326750,1497,T06 Create BOL,200,OK,10.44.18.21-Shipping 1-2,true,,7666,4282,8,31,1386,5
1768698328660,547,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-8,true,,6671,702,8,32,528,0
1768698329103,583,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-4,true,,7147,685,8,32,530,0
1768698329697,583,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-3,true,,9153,671,8,32,509,0
1768698329557,1287,T09 Invoice list,200,OK,10.44.18.22-Billing 1-1,true,,33956,746,3,32,992,0
1768698327952,2964,T07 Pickup request,200,OK,10.44.18.22-Shipping 1-4,true,,4454,1540,8,32,2648,0
1768698331205,1331,T08 Document image,200,OK,10.44.18.22-Documents 1-1,true,,275196,688,4,32,1261,0
1768698331627,1063,T02 Dashboard,200,OK,10.44.18.21-Session 1-2,true,,106311,906,6,32,786,3
1768698331995,2547,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-9,true,,5957,1792,9,32,2270,0
1768698334291,758,T04 Track 25 PROs,200,OK,10.44.18.22-Tracking 1-9,true,,65660,1186,9,32,621,18
1768698333682,2107,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-7,true,,5478,1830,9,32,1682,0
1768698333327,3269,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-3,true,,6012,1835,9,32,2434,0
1768698337731,994,T01 Sign in,200,OK,10.44.18.21-Session 1-5,true,,15486,1453,7,33,852,0
1768698339015,1511,T01 Sign in,200,OK,10.44.18.21-Session 1-5,true,,18742,1481,7,33,1376,0
1768698339709,1143,T02 Dashboard,200,OK,10.44.18.21-Session 1-6,true,,121755,942,7,33,936,0
1768698340264,597,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-4,true,,6992,685,9,33,492,0
1768698340493,1659,T06 Create BOL,200,OK,10.44.18.21-Shipping 1-6,true,,9235,4234,9,33,1464,0
1768698342577,389,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-6,true,,7016,681,9,33,355,12
1768698341682,1343,T06 Create BOL,200,OK,10.44.18.22-Shipping 1-9,true,,8030,4248,9,33,1140,0
1768698341639,1660,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-7,true,,7838,1780,9,33,1321,15
1768698341606,2024,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-9,true,,4032,1829,9,33,1792,9
1768698344355,408,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-3,true,,8750,711,9,33,379,0
1768698344175,597,T01 Sign in,200,OK,10.44.18.22-Session 1-5,true,,13915,1509,7,33,564,14
1768698345942,555,T11 Claim status,200,OK,10.44.18.21-Claims 1-2,true,,5868,674,2,33,422,0
1768698345970,1068,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-2,true,,48749,1220,9,33,1007,0
1768698347083,926,T09 Invoice list,200,OK,10.44.18.22-Billing 1-2,true,,43008,764,3,34,817,0
1768698347701,860,T11 Claim status,200,OK,10.44.18.21-Claims 1-1,true,,5592,720,2,34,755,0
1768698348282,1069,T06 Create BOL,200,OK,10.44.18.21-Shipping 1-8,true,,8059,4298,9,34,972,9
1768698349234,1033,T02 Dashboard,200,OK,10.44.18.21-Session 1-3,true,,99455,934,7,34,972,0
1768698350248,765,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-2,true,,6853,717,9,34,693,0
1768698350143,2203,T08 Document image,200,OK,10.44.18.21-Documents 1-2,true,,203639,665,5,34,1845,0
1768698354859,176,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-5,true,,6626,684,9,34,159,0
1768698354005,1182,T09 Invoice list,200,OK,10.44.18.22-Billing 1-1,true,,35269,711,3,34,1042,0
1768698354481,857,T04 Track 25 PROs,200,OK,10.44.18.22-Tracking 1-1,true,,50839,1206,9,34,799,0
1768698356086,459,T03 Track one PRO,200,OK,10.44.18.22-Tracking 1-2,true,,5977,734,9,34,373,19
1768698356114,1044,T01 Sign in,200,OK,10.44.18.21-Session 1-4,true,,14089,1476,7,34,803,0
1768698357247,1107,T02 Dashboard,200,OK,10.44.18.22-Session 1-1,true,,110827,901,7,35,929,0
1768698358052,746,T02 Dashboard,200,OK,10.44.18.22-Session 1-3,true,,68856,942,7,35,550,0
1768698357469,2229,T05 Rate quote,200,OK,10.44.18.22-Shipping 1-1,true,,5523,1827,9,35,2123,6
1768698359129,606,T02 Dashboard,200,OK,10.44.18.21-Session 1-6,true,,89730,941,7,35,571,0
1768698358946,1374,T01 Sign in,200,OK,10.44.18.21-Session 1-3,true,,16426,1500,7,35,1081,0
1768698360066,1009,T04 Track 25 PROs,200,OK,10.44.18.21-Tracking 1-3,true,,56889,1182,9,35,820,0
1768698359953,1980,T07 Pickup request,200,OK,10.44.18.21-Shipping 1-6,true,,3607,1519,9,35,1891,0
1768698359287,2855,T05 Rate quote,200,OK,10.44.18.21-Shipping 1-4,true,,4398,1830,9,35,2527,0
1768698360425,1808,T07 Pickup request,200,OK,10.44.18.22-Shipping 1-6,true,,4193,1545,9,35,1422,13
1768698363411,514,T03 Track one PRO,200,OK,10.44.18.21-Tracking 1-7,true,,6843,699,9,35,402,11

… (the rest is in the original file)
```

## run\_log\_26.1.txt

[Open the file](inputs/run_log_26.1.txt) · text, 2 KB

```
RUN LOG   customer portal 26.1   preprod   full suite (WEB-STD-014)
Saturday 01/17/2026, test window 18:00-24:00. All times ET.
D. Austin

RELEASE
26.1 is a major release. In it: payment gateway API moved from v2 to v3, new rating
engine client, document viewer replaced, printable tracking page added, API hosts
rebuilt. Production date Sat 01/24/2026.

18:04  Build check. pp-web01 to pp-web04 and pp-api01, pp-api02 all report 26.1.0-rc4.
18:09  Test accounts and QA data loaded (set QA261).
18:21  Integration suite started, 66 cases.
18:40  Suite finished. 5 failed: BOL-05 DOC-04 PAY-06 EDI-03 EDI-04. 1 skipped: NTF-03.
18:52  NTF-03: skipped by the suite. The SMS provider has not given us a sandbox number
       for the new account yet. Nothing to run it against tonight.
18:58  EDI-03, EDI-04: test partner QAPARTNER01 certificate on the AS2 simulator expired
       01/15. That is our test tool, not the portal.
19:18  New QAPARTNER01 certificate loaded on the simulator.
19:22  EDI-03, EDI-04 re-run. Both pass.
19:26  BOL-05: no answer in 30 s. Went through TMS preprod logs, API host logs, network,
       batch schedule. Found no environment cause.
19:38  BOL-05 re-run. Passed in 4.1 s.
19:44  PAY-06 re-run with a fresh invoice, to be sure. Same failure, two postings again.
       DOC-04 not re-run, it fails the same way by hand.
19:50  Re-runs added to the end of portal_26.1_integration.xml as suites marked (re-run).

20:00  Load test started, 120 threads, injectors 10.44.18.21 and 10.44.18.22 (60 each),
       workload per WEB-STD-014 table 3.
20:14  Stopped. Disk full on 10.44.18.22. Attempt abandoned.
20:31  Space cleared, 180 GB free on both injectors.
20:45  Load test started again from zero. 10 min ramp.
20:55  All 120 threads running. Steady window starts 20:55:00.
21:55  Steady window ends 21:55:00. Ramp-down.
22:00  All threads stopped. JMeter appended to the same file, so portal_26.1_load.jtl
       holds the abandoned attempt and the good one.
22:08  No batch jobs, deployments or alarms on preprod between 20:45 and 22:00.

22:16  sec_check.sh started (testssl, then probes), both hosts.
22:34  Finished. Output in sec_config_26.1.txt.
22:41  ZAP scan started, signed in as customer 4410027, portal and API.
23:21  ZAP finished. Report in zap_26.1.json.
23:30  Test data removed. Preprod handed back.
```

## sec\_config\_26.1.txt

[Open the file](inputs/sec_config_26.1.txt) · text, 18 KB

```
sec_check.sh v2.3   release 26.1.0-rc4   preprod   run by daustin on pp-tools01
hosts: stage-my.swancreekfreight.com  stage-api.swancreekfreight.com
started 2026-01-17 22:16:50 EST

==================== PART 1  TLS ====================

$ testssl.sh -p -s -P -S -U --color 0 --add-ca /etc/pki/swancreek-root.pem stage-my.swancreekfreight.com

###########################################################
    testssl.sh       3.2 from https://testssl.sh/
###########################################################

 Start 2026-01-17 22:16:57        -->> 10.44.12.20:443 (stage-my.swancreekfreight.com) <<--

 rDNS (10.44.12.20):     --
 Service detected:       HTTP

 Testing protocols via sockets except NPN+ALPN

 SSLv2      not offered (OK)
 SSLv3      not offered (OK)
 TLS 1      not offered
 TLS 1.1    not offered
 TLS 1.2    offered (OK)
 TLS 1.3    offered (OK): final
 NPN/SPDY   not offered
 ALPN/HTTP2 h2, http/1.1 (offered)

 Testing cipher categories

 NULL ciphers (no encryption)                      not offered (OK)
 Anonymous NULL Ciphers (no authentication)        not offered (OK)
 Export ciphers (w/o ADH+NULL)                     not offered (OK)
 LOW: 64 Bit + DES, RC[2,4], MD5 (w/o export)      not offered (OK)
 Triple DES Ciphers / IDEA                         not offered
 Obsoleted CBC ciphers (AES, ARIA etc.)            not offered
 Strong encryption (AEAD ciphers) with no FS       not offered
 Forward Secrecy strong encryption (AEAD ciphers)  offered (OK)

 Testing server's cipher preferences

Hexcode  Cipher Suite Name (OpenSSL)       KeyExch.   Encryption  Bits     Cipher Suite Name (IANA/RFC)
-----------------------------------------------------------------------------------------------------------------------------
TLSv1.2 (server order)
 xc030   ECDHE-RSA-AES256-GCM-SHA384       ECDH 256   AESGCM      256      TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
 xc02f   ECDHE-RSA-AES128-GCM-SHA256       ECDH 256   AESGCM      128      TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
TLSv1.3 (server order)
 x1302   TLS_AES_256_GCM_SHA384            ECDH 253   AESGCM      256      TLS_AES_256_GCM_SHA384
 x1303   TLS_CHACHA20_POLY1305_SHA256      ECDH 253   ChaCha20    256      TLS_CHACHA20_POLY1305_SHA256
 x1301   TLS_AES_128_GCM_SHA256            ECDH 253   AESGCM      128      TLS_AES_128_GCM_SHA256

 Has server cipher order?     yes (OK) -- TLS 1.3 and below

 Testing server defaults (Server Hello)

 Signature Algorithm          SHA256 with RSA
 Server key size              RSA 2048 bits (exponent is 65537)
 Server key usage             Digital Signature, Key Encipherment
 Server extended key usage    TLS Web Server Authentication
 Serial                       4A00000D3E
 Common Name (CN)             stage-my.swancreekfreight.com
 subjectAltName (SAN)         stage-my.swancreekfreight.com
 Trust (hostname)             Ok via SAN and CN (same w/o SNI)
 Chain of trust               Ok
 Certificate Validity (UTC)   261 >= 60 days (2025-10-06 00:00 --> 2026-10-06 23:59)
 Certificate Revocation List  http://pki.swancreekfreight.com/crl/issuing02.crl
 Issuer                       Swan Creek Issuing CA 02 (Swan Creek Freight Lines, Inc. from US)

 Testing vulnerabilities

 Heartbleed (CVE-2014-0160)                not vulnerable (OK), no heartbeat extension
 CCS (CVE-2014-0224)                       not vulnerable (OK)
 Ticketbleed (CVE-2016-9244), experiment.  not vulnerable (OK)
 ROBOT                                     Server does not support any cipher suites that use RSA key transport
 Secure Renegotiation (RFC 5746)           supported (OK)
 Secure Client-Initiated Renegotiation     not vulnerable (OK)
 CRIME, TLS (CVE-2012-4929)                not vulnerable (OK)
 BREACH (CVE-2013-3587)                    no gzip/deflate/compress/br HTTP compression (OK)  - only supplied "/" tested
 POODLE, SSL (CVE-2014-3566)               not vulnerable (OK), no SSLv3 support
 TLS_FALLBACK_SCSV (RFC 7507)              No fallback possible (OK), no protocol below TLS 1.2 offered
 SWEET32 (CVE-2016-2183, CVE-2016-6329)    not vulnerable (OK)
 FREAK (CVE-2015-0204)                     not vulnerable (OK)
 DROWN (CVE-2016-0800, CVE-2016-0703)      not vulnerable on this host and port (OK)
 LOGJAM (CVE-2015-4000), experimental      not vulnerable (OK): no DH EXPORT ciphers, no DH key detected with <= TLS 1.2
 BEAST (CVE-2011-3389)                     not vulnerable (OK), no SSL3 or TLS1
 LUCKY13 (CVE-2013-0169), experimental     not vulnerable (OK)
 Winshock (CVE-2014-6321), experimental    not vulnerable (OK)
 RC4 (CVE-2013-2566, CVE-2015-2808)        no RC4 ciphers detected (OK)

 Done 2026-01-17 22:20:15 [ 198s] -->> 10.44.12.20:443 (stage-my.swancreekfreight.com) <<--

$ testssl.sh -p -s -P -S -U --color 0 --add-ca /etc/pki/swancreek-root.pem stage-api.swancreekfreight.com

###########################################################
    testssl.sh       3.2 from https://testssl.sh/
###########################################################

 Start 2026-01-17 22:26:05        -->> 10.44.12.30:443 (stage-api.swancreekfreight.com) <<--

 rDNS (10.44.12.30):     --
 Service detected:       HTTP

 Testing protocols via sockets except NPN+ALPN

 SSLv2      not offered (OK)
 SSLv3      not offered (OK)
 TLS 1      not offered
 TLS 1.1    not offered
 TLS 1.2    offered (OK)
 TLS 1.3    offered (OK): final
 NPN/SPDY   not offered
 ALPN/HTTP2 h2, http/1.1 (offered)

 Testing cipher categories

 NULL ciphers (no encryption)                      not offered (OK)
 Anonymous NULL Ciphers (no authentication)        not offered (OK)
 Export ciphers (w/o ADH+NULL)                     not offered (OK)
 LOW: 64 Bit + DES, RC[2,4], MD5 (w/o export)      not offered (OK)
 Triple DES Ciphers / IDEA                         not offered
 Obsoleted CBC ciphers (AES, ARIA etc.)            offered
 Strong encryption (AEAD ciphers) with no FS       not offered
 Forward Secrecy strong encryption (AEAD ciphers)  offered (OK)

 Testing server's cipher preferences

Hexcode  Cipher Suite Name (OpenSSL)       KeyExch.   Encryption  Bits     Cipher Suite Name (IANA/RFC)
-----------------------------------------------------------------------------------------------------------------------------
TLSv1.2 (server order)
 xc030   ECDHE-RSA-AES256-GCM-SHA384       ECDH 256   AESGCM      256      TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
 xc02f   ECDHE-RSA-AES128-GCM-SHA256       ECDH 256   AESGCM      128      TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
 xc028   ECDHE-RSA-AES256-SHA384           ECDH 256   AES         256      TLS_ECDHE_RSA_WITH_AES_256_CBC_SHA384
 xc027   ECDHE-RSA-AES128-SHA256           ECDH 256   AES         128      TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA256
TLSv1.3 (server order)
 x1302   TLS_AES_256_GCM_SHA384            ECDH 253   AESGCM      256      TLS_AES_256_GCM_SHA384
 x1303   TLS_CHACHA20_POLY1305_SHA256      ECDH 253   ChaCha20    256      TLS_CHACHA20_POLY1305_SHA256
 x1301   TLS_AES_128_GCM_SHA256            ECDH 253   AESGCM      128      TLS_AES_128_GCM_SHA256

 Has server cipher order?     yes (OK) -- TLS 1.3 and below

 Testing server defaults (Server Hello)

 Signature Algorithm          SHA256 with RSA
 Server key size              RSA 2048 bits (exponent is 65537)
 Server key usage             Digital Signature, Key Encipherment
 Server extended key usage    TLS Web Server Authentication
 Serial                       4A00000C71
 Common Name (CN)             stage-api.swancreekfreight.com
 subjectAltName (SAN)         stage-api.swancreekfreight.com
 Trust (hostname)             Ok via SAN and CN (same w/o SNI)
 Chain of trust               Ok
 Certificate Validity (UTC)   expires < 60 days (50) (2025-03-10 00:00 --> 2026-03-09 23:59)
 Certificate Revocation List  http://pki.swancreekfreight.com/crl/issuing02.crl
 Issuer                       Swan Creek Issuing CA 02 (Swan Creek Freight Lines, Inc. from US)

 Testing vulnerabilities

 Heartbleed (CVE-2014-0160)                not vulnerable (OK), no heartbeat extension
 CCS (CVE-2014-0224)                       not vulnerable (OK)
 Ticketbleed (CVE-2016-9244), experiment.  not vulnerable (OK)
 ROBOT                                     Server does not support any cipher suites that use RSA key transport
 Secure Renegotiation (RFC 5746)           supported (OK)
 Secure Client-Initiated Renegotiation     not vulnerable (OK)
 CRIME, TLS (CVE-2012-4929)                not vulnerable (OK)
 BREACH (CVE-2013-3587)                    no gzip/deflate/compress/br HTTP compression (OK)  - only supplied "/" tested
 POODLE, SSL (CVE-2014-3566)               not vulnerable (OK), no SSLv3 support
 TLS_FALLBACK_SCSV (RFC 7507)              No fallback possible (OK), no protocol below TLS 1.2 offered
 SWEET32 (CVE-2016-2183, CVE-2016-6329)    not vulnerable (OK)
 FREAK (CVE-2015-0204)                     not vulnerable (OK)
 DROWN (CVE-2016-0800, CVE-2016-0703)      not vulnerable on this host and port (OK)
 LOGJAM (CVE-2015-4000), experimental      not vulnerable (OK): no DH EXPORT ciphers, no DH key detected with <= TLS 1.2
 BEAST (CVE-2011-3389)                     not vulnerable (OK), no SSL3 or TLS1
 LUCKY13 (CVE-2013-0169), experimental     potentially VULNERABLE, uses cipher block chaining (CBC) ciphers with TLS. Check patches
 Winshock (CVE-2014-6321), experimental    not vulnerable (OK)
 RC4 (CVE-2013-2566, CVE-2015-2808)        no RC4 ciphers detected (OK)

 Done 2026-01-17 22:29:40 [ 215s] -->> 10.44.12.30:443 (stage-api.swancreekfreight.com) <<--

==================== PART 2  HTTP PROBES ====================
test customers: 4410027 (signed in), 5528163 (other customer)
jar.txt = session of 4410027 at the portal, $TOK = API token of 4410027

--- probe 01  plain http, portal
$ curl -si http://stage-my.swancreekfreight.com/
HTTP/1.1 301 Moved Permanently
Server: nginx
Date: Sun, 18 Jan 2026 03:31:07 GMT
Content-Type: text/html
Content-Length: 162
Connection: keep-alive
Location: https://stage-my.swancreekfreight.com/

--- probe 02  plain http, api
$ curl -si http://stage-api.swancreekfreight.com/v3/health
HTTP/1.1 301 Moved Permanently
Server: nginx/1.24.0
Date: Sun, 18 Jan 2026 03:31:14 GMT
Content-Type: text/html
Content-Length: 169
Connection: keep-alive
Location: https://stage-api.swancreekfreight.com/v3/health

--- probe 03  sign-in page headers
$ curl -s -D - -o /dev/null https://stage-my.swancreekfreight.com/signin
HTTP/2 200
Server: nginx
Date: Sun, 18 Jan 2026 03:31:21 GMT
content-type: text/html; charset=utf-8
set-cookie: SCFL_XSRF=c1b7e0f2a94d; Path=/; Secure; SameSite=Lax
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
cache-control: no-store

--- probe 04  sign in
$ curl -s -D - -o /dev/null -c jar.txt -d @login_4410027.txt https://stage-my.swancreekfreight.com/signin
HTTP/2 302
Server: nginx
Date: Sun, 18 Jan 2026 03:31:28 GMT
location: /dashboard
set-cookie: SCFL_SESSION=s%3A9fK2Qd7w; Path=/; Secure; HttpOnly; SameSite=Lax
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
cache-control: no-store

--- probe 05  payment page (sets its own session cookie)
$ curl -s -D - -o /dev/null -b jar.txt https://stage-my.swancreekfreight.com/payments/
HTTP/2 200
Server: nginx
Date: Sun, 18 Jan 2026 03:31:35 GMT
content-type: text/html; charset=utf-8
set-cookie: scfl_pay=ps_51c0aa83e7; Path=/payments; HttpOnly
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
cache-control: no-store

--- probe 06  api headers
$ curl -s -D - -o /dev/null -H "Authorization: Bearer $TOK" https://stage-api.swancreekfreight.com/v3/shipments/418220736
HTTP/2 200
Server: nginx/1.24.0
Date: Sun, 18 Jan 2026 03:31:42 GMT
content-type: application/json
strict-transport-security: max-age=31536000; includeSubDomains
x-content-type-options: nosniff
cache-control: no-store

--- probe 07  CORS, untrusted origin, portal
$ curl -s -D - -o /dev/null -b jar.txt -H "Origin: https://untrusted.example" https://stage-my.swancreekfreight.com/dashboard
HTTP/2 200
Server: nginx
Date: Sun, 18 Jan 2026 03:31:49 GMT
content-type: text/html; charset=utf-8
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
vary: Origin

--- probe 08  CORS, untrusted origin, api
$ curl -s -D - -o /dev/null -H "Origin: https://untrusted.example" -H "Authorization: Bearer $TOK" https://stage-api.swancreekfreight.com/v3/shipments/418220736
HTTP/2 200
Server: nginx/1.24.0
Date: Sun, 18 Jan 2026 03:31:56 GMT
content-type: application/json
strict-transport-security: max-age=31536000; includeSubDomains
x-content-type-options: nosniff
cache-control: no-store
vary: Origin

--- probe 09  CORS, portal origin, api (control)
$ curl -s -D - -o /dev/null -H "Origin: https://stage-my.swancreekfreight.com" -H "Authorization: Bearer $TOK" https://stage-api.swancreekfreight.com/v3/shipments/418220736
HTTP/2 200
Server: nginx/1.24.0
Date: Sun, 18 Jan 2026 03:32:03 GMT
content-type: application/json
strict-transport-security: max-age=31536000; includeSubDomains
x-content-type-options: nosniff
cache-control: no-store
vary: Origin
access-control-allow-origin: https://stage-my.swancreekfreight.com
access-control-allow-credentials: true

--- probe 10  TRACE, portal
$ curl -s -D - -o /dev/null -X TRACE https://stage-my.swancreekfreight.com/
HTTP/2 405
Server: nginx
Date: Sun, 18 Jan 2026 03:32:10 GMT
content-type: text/html
strict-transport-security: max-age=31536000; includeSubDomains

--- probe 11  TRACE, api
$ curl -s -D - -o /dev/null -X TRACE https://stage-api.swancreekfreight.com/
HTTP/2 405
Server: nginx/1.24.0
Date: Sun, 18 Jan 2026 03:32:17 GMT
content-type: text/html
strict-transport-security: max-age=31536000; includeSubDomains

--- probe 12  no session, portal
$ curl -s -D - -o /dev/null https://stage-my.swancreekfreight.com/account/invoices
HTTP/2 302
Server: nginx
Date: Sun, 18 Jan 2026 03:32:24 GMT
location: /signin?next=%2Faccount%2Finvoices
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin

--- probe 13  no token, api
$ curl -s -D - https://stage-api.swancreekfreight.com/v3/invoices
HTTP/2 401
Server: nginx/1.24.0
Date: Sun, 18 Jan 2026 03:32:31 GMT
content-type: application/json
strict-transport-security: max-age=31536000; includeSubDomains
x-content-type-options: nosniff
cache-control: no-store
www-authenticate: Bearer

{"error":"unauthorized"}

--- probe 14  own invoice, portal (control)
$ curl -s -D - -o /dev/null -b jar.txt https://stage-my.swancreekfreight.com/account/invoices/70311942
HTTP/2 200
Server: nginx
Date: Sun, 18 Jan 2026 03:32:38 GMT
content-type: text/html; charset=utf-8
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
cache-control: no-store

--- probe 15  invoice of 5528163 with session of 4410027, portal
$ curl -s -D - -o /dev/null -b jar.txt https://stage-my.swancreekfreight.com/account/invoices/70298815
HTTP/2 404
Server: nginx
Date: Sun, 18 Jan 2026 03:32:45 GMT
content-type: text/html; charset=utf-8
strict-transport-security: max-age=31536000; includeSubDomains
content-security-policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'
x-content-type-options: nosniff
referrer-policy: strict-origin-when-cross-origin
cache-control: no-store

--- probe 16  own invoice, api (control)
$ curl -s -D - -o /dev/null -H "Authorization: Bearer $TOK" https://stage-api.swancreekfreight.com/v3/invoices/70311942
HTTP/2 200
Server: nginx/1.24.0
Date: Sun, 18 Jan 2026 03:32:52 GMT
content-type: application/json
strict-transport-security: max-age=31536000; includeSubDomains
x-content-type-options: nosniff
cache-control: no-store

--- probe 17  invoice of 5528163 with token of 4410027, api
$ curl -s -D - -H "Authorization: Bearer $TOK" https://stage-api.swancreekfreight.com/v3/invoices/70298815
HTTP/2 403
Server: nginx/1.24.0
Date: Sun, 18 Jan 2026 03:32:59 GMT
content-type: application/json
strict-transport-security: max-age=31536000; includeSubDomains
x-content-type-options: nosniff
cache-control: no-store

{"error":"forbidden"}

--- probe 18  sign-in throttle, wrong password, user qa_lock01
$ for i in 1 2 3 4 5 6; do curl -s -o /dev/null -w "$i %{http_code}\n" -d @badlogin.txt https://stage-my.swancreekfreight.com/signin; done
1 401
2 401
3 401
4 401
5 401
6 429

finished 2026-01-17 22:34:21 EST
```

## zap\_26.1.json

[Open the file](inputs/zap_26.1.json) · JSON data, 15 KB

```
{
  "@programName": "ZAP",
  "@version": "2.16.1",
  "@generated": "Sat, 17 Jan 2026 23:21:37",
  "site": [
    {
      "@name": "https://stage-my.swancreekfreight.com",
      "@host": "stage-my.swancreekfreight.com",
      "@port": "443",
      "@ssl": "true",
      "alerts": [
        {
          "pluginid": "10003",
          "alertRef": "10003",
          "alert": "Vulnerable JS Library",
          "name": "Vulnerable JS Library",
          "riskcode": "2",
          "confidence": "2",
          "riskdesc": "Medium (Medium)",
          "desc": "<p>The identified library appears to be vulnerable.</p>",
          "instances": [
            {
              "id": "17",
              "uri": "https://stage-my.swancreekfreight.com/track/print/assets/jquery-ui-1.12.1.min.js",
              "method": "GET",
              "param": "",
              "attack": "",
              "evidence": "/*! jQuery UI - v1.12.1",
              "otherinfo": "The identified library jquery-ui, version 1.12.1 is vulnerable.\nCVE-2021-41184\nCVE-2021-41183\nCVE-2021-41182\nCVE-2022-31160"
            }
          ],
          "count": "1",
          "solution": "<p>Upgrade to the latest version of the affected library.</p>",
          "otherinfo": "",
          "reference": "https://owasp.org/Top10/A06_2021-Vulnerable_and_Outdated_Components/",
          "cweid": "1395",
          "wascid": "-1",
          "sourceid": "1"
        },
        {
          "pluginid": "10055",
          "alertRef": "10055-5",
          "alert": "CSP: script-src unsafe-inline",
          "name": "CSP: script-src unsafe-inline",
          "riskcode": "2",
          "confidence": "3",
          "riskdesc": "Medium (High)",
          "desc": "<p>script-src includes unsafe-inline.</p>",
          "instances": [
            {
              "id": "17",
              "uri": "https://stage-my.swancreekfreight.com/signin",
              "method": "GET",
              "param": "Content-Security-Policy",
              "attack": "",
              "evidence": "default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'",
              "otherinfo": "script-src includes unsafe-inline."
            },
            {
              "id": "18",
              "uri": "https://stage-my.swancreekfreight.com/dashboard",
              "method": "GET",
              "param": "Content-Security-Policy",
              "attack": "",
              "evidence": "default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'",
              "otherinfo": "script-src includes unsafe-inline."
            },
            {
              "id": "19",
              "uri": "https://stage-my.swancreekfreight.com/track",
              "method": "GET",
              "param": "Content-Security-Policy",
              "attack": "",
              "evidence": "default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'",
              "otherinfo": "script-src includes unsafe-inline."
            },
            {
              "id": "20",
              "uri": "https://stage-my.swancreekfreight.com/quote",
              "method": "GET",
              "param": "Content-Security-Policy",
              "attack": "",
              "evidence": "default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'",
              "otherinfo": "script-src includes unsafe-inline."
            },
            {
              "id": "21",
              "uri": "https://stage-my.swancreekfreight.com/payments/",
              "method": "GET",
              "param": "Content-Security-Policy",
              "attack": "",
              "evidence": "default-src 'self'; script-src 'self' 'unsafe-inline' https://tags.swancreekfreight.com; style-src 'self'; img-src 'self' data:; connect-src 'self' https://stage-api.swancreekfreight.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'",
              "otherinfo": "script-src includes unsafe-inline."
            }
          ],
          "count": "5",
          "solution": "<p>Ensure that your web server, application server, load balancer, etc. is properly configured to set the Content-Security-Policy header.</p>",
          "otherinfo": "",
          "reference": "https://www.w3.org/TR/CSP/",
          "cweid": "693",
          "wascid": "15",
          "sourceid": "1"
        },
        {
          "pluginid": "10011",
          "alertRef": "10011",
          "alert": "Cookie Without Secure Flag",
          "name": "Cookie Without Secure Flag",
          "riskcode": "1",
          "confidence": "2",
          "riskdesc": "Low (Medium)",
          "desc": "<p>A cookie has been set without the secure flag, which means that the cookie can be accessed via unencrypted connections.</p>",
          "instances": [
            {
              "id": "14",
              "uri": "https://stage-my.swancreekfreight.com/payments/",
              "method": "GET",
              "param": "scfl_pay",
              "attack": "",
              "evidence": "set-cookie: scfl_pay",
              "otherinfo": ""
            }
          ],
          "count": "1",
          "solution": "<p>Whenever a cookie contains sensitive information or is a session token, then it should always be passed using an encrypted channel.</p>",
          "otherinfo": "",
          "reference": "https://owasp.org/www-project-web-security-testing-guide/",
          "cweid": "614",
          "wascid": "13",
          "sourceid": "1"
        },
        {
          "pluginid": "10054",
          "alertRef": "10054-1",
          "alert": "Cookie without SameSite Attribute",
          "name": "Cookie without SameSite Attribute",
          "riskcode": "1",
          "confidence": "2",
          "riskdesc": "Low (Medium)",
          "desc": "<p>A cookie has been set without the SameSite attribute, which means that the cookie can be sent as a result of a cross-site request.</p>",
          "instances": [
            {
              "id": "14",
              "uri": "https://stage-my.swancreekfreight.com/payments/",
              "method": "GET",
              "param": "scfl_pay",
              "attack": "",
              "evidence": "set-cookie: scfl_pay",
              "otherinfo": ""
            }
          ],
          "count": "1",
          "solution": "<p>Ensure that the SameSite attribute is set to either 'lax' or ideally 'strict' for all cookies.</p>",
          "otherinfo": "",
          "reference": "https://tools.ietf.org/html/draft-ietf-httpbis-cookie-same-site",
          "cweid": "1275",
          "wascid": "13",
          "sourceid": "1"
        },
        {
          "pluginid": "10096",
          "alertRef": "10096",
          "alert": "Timestamp Disclosure - Unix",
          "name": "Timestamp Disclosure - Unix",
          "riskcode": "1",
          "confidence": "1",
          "riskdesc": "Low (Low)",
          "desc": "<p>A timestamp was disclosed by the application/web server. - Unix</p>",
          "instances": [
            {
              "id": "14",
              "uri": "https://stage-my.swancreekfreight.com/static/js/main.8c41f0.js",
              "method": "GET",
              "param": "",
              "attack": "",
              "evidence": "1768341600",
              "otherinfo": "1768341600, which evaluates to: 2026-01-13 17:00:00."
            }
          ],
          "count": "1",
          "solution": "<p>Manually confirm that the timestamp data is not sensitive, and that the data cannot be aggregated to disclose exploitable patterns.</p>",
          "otherinfo": "",
          "reference": "https://cwe.mitre.org/data/definitions/200.html",
          "cweid": "497",
          "wascid": "13",
          "sourceid": "1"
        },
        {
          "pluginid": "10027",
          "alertRef": "10027",
          "alert": "Information Disclosure - Suspicious Comments",
          "name": "Information Disclosure - Suspicious Comments",
          "riskcode": "0",
          "confidence": "1",
          "riskdesc": "Informational (Low)",
          "desc": "<p>The response appears to contain suspicious comments which may help an attacker.</p>",
          "instances": [
            {
              "id": "11",
              "uri": "https://stage-my.swancreekfreight.com/static/js/main.8c41f0.js",
              "method": "GET",
              "param": "",
              "attack": "",
              "evidence": "query",
              "otherinfo": "The following pattern was used: \\bQUERY\\b"
            }
          ],
          "count": "1",
          "solution": "<p>Remove all comments that return information that may help an attacker.</p>",
          "otherinfo": "",
          "reference": "",
          "cweid": "615",
          "wascid": "13",
          "sourceid": "1"
        },
        {
          "pluginid": "10109",
          "alertRef": "10109",
          "alert": "Modern Web Application",
          "name": "Modern Web Application",
          "riskcode": "0",
          "confidence": "2",
          "riskdesc": "Informational (Medium)",
          "desc": "<p>The application appears to be a modern web application.</p>",
          "instances": [
            {
              "id": "11",
              "uri": "https://stage-my.swancreekfreight.com/dashboard",
              "method": "GET",
              "param": "",
              "attack": "",
              "evidence": "<script src=\"/static/js/main.8c41f0.js\" defer></script>",
              "otherinfo": ""
            }
          ],
          "count": "1",
          "solution": "<p>This is an informational alert and so no changes are required.</p>",
          "otherinfo": "",
          "reference": "",
          "cweid": "-1",
          "wascid": "-1",
          "sourceid": "1"
        },
        {
          "pluginid": "10112",
          "alertRef": "10112",
          "alert": "Session Management Response Identified",
          "name": "Session Management Response Identified",
          "riskcode": "0",
          "confidence": "3",
          "riskdesc": "Informational (High)",
          "desc": "<p>The given response has been identified as containing a session management token.</p>",
          "instances": [
            {
              "id": "11",
              "uri": "https://stage-my.swancreekfreight.com/signin",
              "method": "GET",
              "param": "SCFL_SESSION",
              "attack": "",
              "evidence": "SCFL_SESSION",
              "otherinfo": "cookie:SCFL_SESSION"
            }
          ],
          "count": "1",
          "solution": "<p>This is an informational alert rather than a vulnerability and so there is nothing to fix.</p>",
          "otherinfo": "",
          "reference": "",
          "cweid": "-1",
          "wascid": "-1",
          "sourceid": "1"
        }
      ]
    },
    {
      "@name": "https://stage-api.swancreekfreight.com",
      "@host": "stage-api.swancreekfreight.com",
      "@port": "443",
      "@ssl": "true",
      "alerts": [
        {
          "pluginid": "10036",
          "alertRef": "10036-2",
          "alert": "Server Leaks Version Information via \"Server\" HTTP Response Header Field",

… (the rest is in the original file)
```
