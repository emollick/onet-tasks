# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Client\_and\_Suite\_Connections.xlsx

[Open the file](inputs/Client_and_Suite_Connections.xlsx) · Excel workbook, 9 KB

**Sheet: Client offices**

| Client | Office address (egress) | Portal accounts | How they sign in | Last confirmed | Client contact | Notes |
|---|---|---|---|---|---|---|
| Hollis, Crane &amp; Webb LLP | 198.51.100.20 | 212 | Password | 2026-10-06 | helpdesk@hollis-crane.com | Dallas floors 31-34. Single sign-on scheduled, see next tab |
| Hollis, Crane &amp; Webb LLP | 198.51.100.21 | 143 | Password | 2026-10-06 | helpdesk@hollis-crane.com | Fort Worth and their server room |
| Brazos Mutual Casualty Company | 192.0.2.68 | 96 | Password | 2026-09-18 | Christina Perez | Claims Litigation, all offices come out of one gateway. No single sign-on planned |
| Pruitt Sandoval PLLC | 198.51.100.140 | 61 | Password | 2026-07-30 | Office manager, Dee Ayala | Web traffic goes through a filtering appliance |
| Whitlock &amp; Dunn LLP | 198.51.100.51 | 88 | Single sign-on | 2026-10-14 | it@whitlockdunn.com |   |
| Marrow Keene PC | 198.51.100.62 | 34 | Single sign-on | 2026-08-11 | R. Keene |   |
| Tillery Oakes &amp; Baird LLP | 198.51.100.88 | 70 | Single sign-on | 2026-08-11 | network@tilleryoakes.com | Document system pulls transcripts, see API tab |
| Gulf Prairie Energy, Legal | 192.0.2.30 | 41 | Single sign-on | 2026-09-02 | legalops@gulfprairie.com |   |
| Nance Ybarra LLP | 198.51.100.119 | 9 | Single sign-on | 2026-06-23 | M. Ybarra | Quiet most weeks |
| Stroud Kessler LLP |   | 0 | None | 2026-09-30 |   | Left us September. Accounts closed |

**Sheet: Single sign-on**

| Client | Identity provider address | How the portal hands over | Status | Date |
|---|---|---|---|---|
| Whitlock &amp; Dunn LLP | https://whitlockdunn.okta.com/app/cedarspringsportal/exk7q2m1p8/sso/saml | POST page | Live | 2025-03-04 |
| Marrow Keene PC | https://login.microsoftonline.com/6b1e0c52-90d7-4f0e-a3b5-2f7d1c88e914/saml2 | 302 redirect | Live | 2025-06-17 |
| Tillery Oakes &amp; Baird LLP | https://adfs.tilleryoakes.com/adfs/ls/ | POST page | Live | 2024-11-12 |
| Gulf Prairie Energy, Legal | https://gpe-sso.gulfprairie.com/idp/SSO.saml2 | 302 redirect | Live | 2026-02-09 |
| Nance Ybarra LLP | https://login.nanceybarra.com/simplesaml/saml2/idp/SSOService.php | POST page | Live | 2026-06-23 |
| Stroud Kessler LLP | https://sso.stroudkessler.com/saml/login | POST page | Removed | 2026-09-30 |
| Hollis, Crane &amp; Webb LLP | https://hollis-crane.okta.com/app/cedarspringsportal/exk9f4t0r3/sso/saml | POST page | Tested, goes live | 2027-01-11 |

**Sheet: API**

| Client | Software | Calls from | What it does | Contact |
|---|---|---|---|---|
| Hollis, Crane &amp; Webb LLP | MatterSync 2.4 | 198.51.100.21 | Pulls new transcripts and exhibits into their matter files, every 15 minutes | helpdesk@hollis-crane.com |
| Tillery Oakes &amp; Baird LLP | LexDock Agent 7.1 | 198.51.100.88 | Pulls transcripts, every 20 minutes | network@tilleryoakes.com |
| Gulf Prairie Energy, Legal | CaseBridge 5 | 192.0.2.31 | Calendar and invoice sync, search | legalops@gulfprairie.com |

**Sheet: Our suites**

| Suite | Street address | Internet address | Recorders (DR-400 serials) | Last confirmed |
|---|---|---|---|---|
| Dallas, main office and suites 4A-4D | Cedar Springs Rd, 4th floor | 198.51.100.10 | 0311, 0312, 0313, 0314 | 2026-08-14 |
| Fort Worth | Throckmorton St, suite 210 | 198.51.100.77 | 0317, 0318 | 2026-08-14 |
| Houston | Louisiana St, 11th floor | 198.51.100.161 | 0321, 0322 | 2026-08-14 |
| Austin | Congress Ave, suite 300 | 192.0.2.97 | 0325, 0326 | 2026-08-14 |
| San Antonio | Navarro St, suite 150 | 192.0.2.110 | 0329 | 2026-08-14 |

## Exhibit\_C\_Web\_Security\_rev3.pdf

[Open the file](inputs/Exhibit_C_Web_Security_rev3.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Brazos Mutual Casualty Company  |  MSA BMC-LV-2026-0417  |  Exhibit C (rev. 3, Nov. 2026)
C-1
EXHIBIT C
WEB SECURITY REQUIREMENTS FOR LITIGATION VENDORS
to Master Services Agreement BMC-LV-2026-0417 between Brazos Mutual Casualty Company
(“Carrier”) and Cedar Springs Reporting & Trial Services, LLC (“Vendor”)
C.1 Definitions
Carrier Information means any transcript, exhibit, audio or video recording of testimony, claim number,
matter name, invoice or scheduling detail that relates to a matter on which Carrier or its retained counsel
has engaged Vendor, in any form and at any stage of preparation.
Service means every internet-facing system, host name, address and listener operated by or for Vendor
through which Carrier Information is stored, processed or transmitted.
C.2 Encryption in transit
(a)  No address and port on which the Service is offered shall complete a TLS handshake below version
1.2. Carrier verifies this by scanning the address from outside.
(b)  For TLS 1.2, only cipher suites that combine ephemeral elliptic-curve key exchange (ECDHE) with
authenticated encryption (AES-GCM or ChaCha20-Poly1305) shall be accepted. All TLS 1.3 suites
are acceptable.
(c)  Unencrypted HTTP shall be used only to redirect to HTTPS.
(d)  The host name on which Carrier personnel and counsel use the Service shall send HTTP Strict
Transport Security with a max-age of not less than 31536000 seconds and with includeSubDomains.
Inclusion in browser preload lists is not required.
C.3 Network exposure
(a)  Inbound traffic from the internet to hosts providing the Service shall be denied by default. Only the
ports needed to deliver the Service shall be open.
(b)  Databases, caches, queues, scanning engines, metrics endpoints and other supporting components
shall not be reachable from the internet.
(c)  Administrative access shall be possible only through a VPN or from Vendor’s internal network.
C.4 Browser protections
(a)  Every HTML page of the Service shall be delivered with an enforced Content-Security-Policy. The
sources allowed for script shall not include ‘unsafe-inline’, ‘unsafe-eval’, a bare scheme, or a
wildcard.
(b)  The policy shall restrict plug-in content, the document base, the origins that may frame the Service
and the destinations to which forms may be submitted.
(c)  Third-party script on pages of the Service shall be limited to what is needed to deliver the Service to
its users.

--- page 2 of 2 ---
Brazos Mutual Casualty Company  |  MSA BMC-LV-2026-0417  |  Exhibit C (rev. 3, Nov. 2026)
C-2
(d)  Responses shall carry X-Content-Type-Options: nosniff and a Referrer-Policy that does not disclose
matter identifiers in page addresses to other sites.
C.5 Web application firewall
(a)  Requests to the Service host name described in C.2(d) shall be inspected by a web application
firewall running the OWASP Core Rule Set, or equivalent, in blocking mode at paranoia level 1 or
higher, with an inbound anomaly threshold no higher than 5 and an outbound threshold no higher
than 4.
(b)  No rule shall be disabled for the whole site. Each exclusion shall be confined to the path that needs it
and, where the rule inspects a request parameter, to that parameter. Vendor shall give Carrier a list of
exclusions with the reason for each.
C.6 Sign-in abuse
(a)  No single source address shall be able to make more than ten (10) credential submissions in any
period of sixty (60) seconds, counted across every sign-in and token endpoint of the Service.
Submissions over the limit shall be refused with status 429.
C.7 Deviations
Where Vendor cannot meet a requirement, Vendor shall ask for a deviation in writing before the Effective
Date. A request shall identify (i) the clause; (ii) the systems, addresses or users it covers; (iii) the reason;
(iv) the compensating controls; (v) the date on which it ends, being not more than 180 days after the
Effective Date; and (vi) the Vendor employee responsible for closing it. A request that covers more than is
necessary will be returned. A deviation is in force only when accepted by Carrier’s Vendor Security Office.
C.8 Effective Date and attestation
The requirements of this Exhibit apply from January 4, 2027 (the “Effective Date”). On or before that date
an officer of Vendor shall attest in writing that each requirement is met or is the subject of a deviation
request. Carrier’s scan of the Service takes place in the week of the Effective Date. A requirement found
not to be met, and not disclosed, is a material breach under Section 14 of the Agreement.
Carrier contact for this Exhibit
Christina Perez, Vendor Security Office
christina.perez@brazosmutual.com
Vendor contact
Lars Alexander, Vice President, Client Services
lars.alexander@cedarspringsdepo.com
Issued
Revision 3, November 24, 2026. Replaces revision 2 (March 2026).
```

## access-20261207-20261211.log.gz

[Open the file](inputs/access-20261207-20261211.log.gz) · GZ file, 859 KB

GZ file (859 KB).

## cedarspringsdepo.com.zone

[Open the file](inputs/cedarspringsdepo.com.zone) · ZONE file, 2 KB

```
$ORIGIN cedarspringsdepo.com.
$TTL 3600
; exported from ns1 2026-12-11 16:31 TH
@               IN SOA  ns1.cedarspringsdepo.com. hostmaster.cedarspringsdepo.com. (
                        2026112001 ; serial
                        7200       ; refresh
                        900        ; retry
                        1209600    ; expire
                        600 )      ; negative ttl
@               IN NS   ns1.cedarspringsdepo.com.
@               IN NS   ns2.cedarspringsdepo.com.
ns1             IN A    203.0.113.44
ns2             IN A    192.0.2.214
@               IN A    203.0.113.41
@               IN AAAA 2001:db8:41:7::41
@               IN CAA  0 issue "letsencrypt.org"
@               IN CAA  0 iodef "mailto:hostmaster@cedarspringsdepo.com"
www             IN A    203.0.113.41
www             IN AAAA 2001:db8:41:7::41
; ---- portal
portal          IN A    203.0.113.41
portal          IN AAAA 2001:db8:41:7::41
help.portal     86400 IN CNAME custom.helpshelf.io.
; ---- recording
ingest          86400 IN A 203.0.113.41
; ---- other
vpn             IN A    203.0.113.41
conference      IN CNAME sites.bookaroomnow.com.    ; suite booking page, vendor has no https on custom names
parking         IN A    203.0.113.45                 ; garage validation kiosk, http only
survey          IN CNAME cedarsprings.formcounter.com.
autodiscover    IN CNAME autodiscover.outlook.com.
; ---- mail
@               IN MX 0 cedarspringsdepo-com.mail.protection.outlook.com.
@               IN TXT  "v=spf1 ip4:203.0.113.32/28 include:spf.protection.outlook.com -all"
selector1._domainkey IN CNAME selector1-cedarspringsdepo-com._domainkey.cedarspringsdepo.onmicrosoft.com.
selector2._domainkey IN CNAME selector2-cedarspringsdepo-com._domainkey.cedarspringsdepo.onmicrosoft.com.
_dmarc          IN TXT  "v=DMARC1; p=quarantine; rua=mailto:dmarc@cedarspringsdepo.com"
; ---- removed 2026-08-21: ftp IN A 203.0.113.42 (FTP retired)
```

## csp-reports-20261207-20261211.jsonl

[Open the file](inputs/csp-reports-20261207-20261211.jsonl) · JSON data, 1.3 MB

```
{"ts": "2026-12-07T06:32:01-06:00", "client": "71.232.160.178", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/invoices", "referrer": "", "violated-directive": "img-src", "effective-directive": "img-src", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "data", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:20:32-06:00", "client": "198.51.100.20", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/viewer?doc=20990f3f&embed=1", "referrer": "", "violated-directive": "script-src-elem", "effective-directive": "script-src-elem", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "inline", "status-code": 200, "script-sample": "", "source-file": "https://portal.cedarspringsdepo.com/viewer?doc=20990f3f&embed=1", "line-number": 10}}
{"ts": "2026-12-07T07:28:02-06:00", "client": "198.51.100.20", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/case/CS-26-04056", "referrer": "", "violated-directive": "media-src", "effective-directive": "media-src", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "https://cs-depo-media.s3.us-east-2.amazonaws.com/audio/CS-26-04056/ch1.m4a", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:37:56-06:00", "client": "198.51.100.20", "ua": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/dashboard", "referrer": "", "violated-directive": "script-src-elem", "effective-directive": "script-src-elem", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "https://cdn.sessionlens.io/v2/record.js", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:38:21-06:00", "client": "198.51.100.21", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/dashboard", "referrer": "", "violated-directive": "img-src", "effective-directive": "img-src", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "data", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:38:21-06:00", "client": "198.51.100.21", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/dashboard", "referrer": "", "violated-directive": "style-src-attr", "effective-directive": "style-src-attr", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "inline", "status-code": 200, "script-sample": "", "source-file": "https://portal.cedarspringsdepo.com/dashboard", "line-number": 41}}
{"ts": "2026-12-07T07:38:30-06:00", "client": "198.51.100.21", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:145.0) Gecko/20100101 Firefox/145.0", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/viewer", "referrer": "", "violated-directive": "font-src", "effective-directive": "font-src", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "https://fonts.gstatic.com/s/sourcesans3/v15/nwpStKy2OAdR1K-IwhWudF-R3w8aZejf5Hc.woff2", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:39:40-06:00", "client": "198.51.100.21", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/viewer?doc=9afec14e&embed=1", "referrer": "", "violated-directive": "connect-src", "effective-directive": "connect-src", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "https://cs-depo-media.s3.us-east-2.amazonaws.com/pdf/CS-26-04840/2d7c96b953f7ad54.pdf", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:40:53-06:00", "client": "198.51.100.21", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/viewer?doc=ca9e3c27&embed=1", "referrer": "", "violated-directive": "worker-src", "effective-directive": "worker-src", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "blob", "status-code": 200, "script-sample": "", "source-file": "https://portal.cedarspringsdepo.com/viewer?doc=ca9e3c27&embed=1", "line-number": 25}}
{"ts": "2026-12-07T07:43:04-06:00", "client": "198.51.100.20", "ua": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/viewer?doc=2d52469a&embed=1", "referrer": "", "violated-directive": "font-src", "effective-directive": "font-src", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "https://fonts.gstatic.com/s/sourcesans3/v15/nwpStKy2OAdR1K-IwhWudF-R3w8aZejf5Hc.woff2", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:43:26-06:00", "client": "198.51.100.88", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/dashboard", "referrer": "", "violated-directive": "style-src-elem", "effective-directive": "style-src-elem", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600&display=swap", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:43:58-06:00", "client": "198.51.100.20", "ua": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/case/CS-26-04742", "referrer": "", "violated-directive": "img-src", "effective-directive": "img-src", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "https://cs-depo-media.s3.us-east-2.amazonaws.com/thumbs/bcbe729f346c76fa.jpg", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:45:16-06:00", "client": "198.51.100.20", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/dashboard", "referrer": "", "violated-directive": "script-src-elem", "effective-directive": "script-src-elem", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "inline", "status-code": 200, "script-sample": "", "source-file": "https://portal.cedarspringsdepo.com/dashboard", "line-number": 38}}
{"ts": "2026-12-07T07:45:58-06:00", "client": "198.51.100.20", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/invoices", "referrer": "", "violated-directive": "style-src-elem", "effective-directive": "style-src-elem", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600&display=swap", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:46:57-06:00", "client": "68.24.89.2", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/viewer?doc=71e6a1f2&embed=1", "referrer": "", "violated-directive": "connect-src", "effective-directive": "connect-src", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "https://cs-depo-media.s3.us-east-2.amazonaws.com/pdf/CS-26-04512/7e8a915f6ccc42b8.pdf", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:50:29-06:00", "client": "198.51.100.62", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/dashboard", "referrer": "", "violated-directive": "script-src-elem", "effective-directive": "script-src-elem", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "inline", "status-code": 200, "script-sample": "", "source-file": "https://portal.cedarspringsdepo.com/dashboard", "line-number": 16}}
{"ts": "2026-12-07T07:50:50-06:00", "client": "68.24.89.2", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/dashboard", "referrer": "", "violated-directive": "style-src-elem", "effective-directive": "style-src-elem", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600&display=swap", "status-code": 200, "script-sample": ""}}
{"ts": "2026-12-07T07:50:50-06:00", "client": "68.24.89.2", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/dashboard", "referrer": "", "violated-directive": "script-src-elem", "effective-directive": "script-src-elem", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "inline", "status-code": 200, "script-sample": "", "source-file": "https://portal.cedarspringsdepo.com/dashboard", "line-number": 38}}
{"ts": "2026-12-07T07:54:56-06:00", "client": "192.0.2.68", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/login", "referrer": "", "violated-directive": "script-src-elem", "effective-directive": "script-src-elem", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "inline", "status-code": 200, "script-sample": "", "source-file": "https://portal.cedarspringsdepo.com/login", "line-number": 10}}
{"ts": "2026-12-07T07:56:25-06:00", "client": "198.51.100.10", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0", "csp-report": {"document-uri": "https://portal.cedarspringsdepo.com/dashboard", "referrer": "", "violated-directive": "script-src-elem", "effective-directive": "script-src-elem", "original-policy": "default-src 'self'; report-uri /csp-report", "disposition": "report", "blocked-uri": "inline", "status-code": 200, "script-sample": "", "source-file": "https://portal.cedarspringsdepo.com/dashboard", "line-number": 10}}

… (the rest is in the original file)
```

## docker-compose.yml

[Open the file](inputs/docker-compose.yml) · YAML, 1 KB

```
# /opt/edge/docker-compose.yml
# up/down with: cd /opt/edge && docker compose up -d
name: edge

services:
  redis:
    image: redis:7.2-alpine
    command: ["redis-server", "--save", "", "--appendonly", "no", "--protected-mode", "no"]
    restart: unless-stopped
    ports:
      - "6379:6379"

  relay:
    # realtime transcript feed, one websocket per viewer
    image: registry.int.cedarspringsdepo.com/relay:1.14.2
    restart: unless-stopped
    environment:
      REDIS_URL: redis://redis:6379/0
      ALLOWED_ORIGIN: https://portal.cedarspringsdepo.com
    depends_on: [redis]
    ports:
      - "9001:9001"

  clamav-rest:
    # every upload is scanned before it is filed
    image: registry.int.cedarspringsdepo.com/clamav-rest:0.9.7
    restart: unless-stopped
    environment:
      MAX_FILE_SIZE: 4000M
      FRESHCLAM_CHECKS: 12
    volumes:
      - clamdb:/var/lib/clamav
    ports:
      - "9310:9000"

volumes:
  clamdb:
```

## edge01-host-facts.txt

[Open the file](inputs/edge01-host-facts.txt) · text, 10 KB

```
terrence@edge01:~$ date; hostname; lsb_release -ds; uname -r
Fri Dec 11 04:12:07 PM CST 2026
edge01
Ubuntu 24.04.3 LTS
6.8.0-88-generic

terrence@edge01:~$ nginx -V 2>&1 | fold -w 160 -s
nginx version: nginx/1.24.0 (Ubuntu)
built with OpenSSL 3.0.13 30 Jan 2024
TLS SNI support enabled
configure arguments: --prefix=/usr/share/nginx --conf-path=/etc/nginx/nginx.conf --http-log-path=/var/log/nginx/access.log 
--error-log-path=stderr --lock-path=/var/lock/nginx.lock --pid-path=/run/nginx.pid --modules-path=/usr/lib/nginx/modules --with-compat --with-debug --with-pcre-jit 
--with-http_ssl_module --with-http_stub_status_module --with-http_realip_module --with-http_auth_request_module --with-http_v2_module --with-http_dav_module 
--with-http_slice_module --with-threads --with-http_addition_module --with-http_flv_module --with-http_gunzip_module --with-http_gzip_static_module 
--with-http_mp4_module --with-http_random_index_module --with-http_secure_link_module --with-http_sub_module --with-mail_ssl_module --with-stream_ssl_module 
--with-stream_ssl_preread_module --with-stream_realip_module --with-http_geoip_module=dynamic --with-http_image_filter_module=dynamic --with-http_perl_module=dynamic 
--with-http_xslt_module=dynamic --with-mail=dynamic --with-stream=dynamic --with-stream_geoip_module=dynamic

terrence@edge01:~$ dpkg -l | egrep 'modsec|nginx |docker|nftables|certbot' | awk '{print $2, $3}'
certbot 2.9.0-1
docker-compose-v2 2.37.1+ds1-0ubuntu2~24.04.1
docker.io 27.5.1-0ubuntu3~24.04.2
libmodsecurity3t64:amd64 3.0.12-1.1build2
libnginx-mod-http-modsecurity 1.0.3-1build3
modsecurity-crs 3.3.5-2
nftables 1.0.9-1build1
nginx 1.24.0-2ubuntu7.5
python3-certbot-dns-rfc2136 2.9.0-1

terrence@edge01:~$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0             UP             203.0.113.41/28 203.0.113.42/28 2001:db8:41:7::41/64 fe80::5054:ff:fe3a:9c11/64
eth1             UP             10.20.0.11/24
wg0              UNKNOWN        10.8.0.1/24
docker0          DOWN           172.17.0.1/16
br-5f1c0be2a97d  UP             172.19.0.1/16 fe80::42:9bff:fe0e:41d2/64
veth2c81e0a@if14 UP
veth71b2d5c@if16 UP
vethe09a4f7@if18 UP

terrence@edge01:~$ ip route; ip -6 route | grep default
default via 203.0.113.33 dev eth0 proto static
10.8.0.0/24 dev wg0 proto kernel scope link src 10.8.0.1
10.20.0.0/24 dev eth1 proto kernel scope link src 10.20.0.11
172.17.0.0/16 dev docker0 proto kernel scope link src 172.17.0.1 linkdown
172.19.0.0/16 dev br-5f1c0be2a97d proto kernel scope link src 172.19.0.1
203.0.113.32/28 dev eth0 proto kernel scope link src 203.0.113.41
default via 2001:db8:41:7::1 dev eth0 proto static metric 1024 pref medium

terrence@edge01:~$ sudo ss -tulnp | sort -k5
Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
udp   UNCONN 0      0            0.0.0.0:51820      0.0.0.0:*
udp   UNCONN 0      0               [::]:51820         [::]:*
udp   UNCONN 0      0         127.0.0.54:53         0.0.0.0:*    users:(("systemd-resolve",pid=702,fd=16))
udp   UNCONN 0      0      127.0.0.53%lo:53         0.0.0.0:*    users:(("systemd-resolve",pid=702,fd=14))
udp   UNCONN 0      0          127.0.0.1:323        0.0.0.0:*    users:(("chronyd",pid=1011,fd=5))
tcp   LISTEN 0      4096         0.0.0.0:22         0.0.0.0:*    users:(("sshd",pid=1184,fd=3))
tcp   LISTEN 0      4096            [::]:22            [::]:*    users:(("sshd",pid=1184,fd=4))
tcp   LISTEN 0      511          0.0.0.0:80         0.0.0.0:*    users:(("nginx",pid=31207,fd=6),("nginx",pid=1402,fd=6))
tcp   LISTEN 0      511             [::]:80            [::]:*    users:(("nginx",pid=31207,fd=8),("nginx",pid=1402,fd=8))
tcp   LISTEN 0      511          0.0.0.0:443        0.0.0.0:*    users:(("nginx",pid=31207,fd=7),("nginx",pid=1402,fd=7))
tcp   LISTEN 0      511             [::]:443           [::]:*    users:(("nginx",pid=31207,fd=9),("nginx",pid=1402,fd=9))
tcp   LISTEN 0      4096         0.0.0.0:6379       0.0.0.0:*    users:(("docker-proxy",pid=2231,fd=4))
tcp   LISTEN 0      4096            [::]:6379          [::]:*    users:(("docker-proxy",pid=2238,fd=4))
tcp   LISTEN 0      4096         0.0.0.0:9001       0.0.0.0:*    users:(("docker-proxy",pid=2402,fd=4))
tcp   LISTEN 0      4096            [::]:9001          [::]:*    users:(("docker-proxy",pid=2409,fd=4))
tcp   LISTEN 0      4096               *:9100             *:*    users:(("node_exporter",pid=988,fd=3))
tcp   LISTEN 0      4096         0.0.0.0:9310       0.0.0.0:*    users:(("docker-proxy",pid=2317,fd=4))
tcp   LISTEN 0      4096            [::]:9310          [::]:*    users:(("docker-proxy",pid=2324,fd=4))

terrence@edge01:~$ sudo ss -tn state established | grep -v ':443 ' | sort -k4
Recv-Q Send-Q  Local Address:Port    Peer Address:Port
0      0           10.8.0.1:22          10.8.0.14:52466
0      0          10.20.0.11:22         10.20.0.30:40118
0      0          10.20.0.11:36412      10.20.0.21:8000
0      0          10.20.0.11:36588      10.20.0.21:8000
0      0          10.20.0.11:41206      10.20.0.21:8020
0      0          10.20.0.11:9100       10.20.0.40:58812
0      0           127.0.0.1:47318       127.0.0.1:9001
0      0           127.0.0.1:47392       127.0.0.1:9001
0      0           127.0.0.1:47566       127.0.0.1:9001

terrence@edge01:~$ sudo conntrack -L -p tcp 2>/dev/null | grep ESTABLISHED | egrep 'dport=(6379|9310)'
tcp      6 431988 ESTABLISHED src=10.20.0.21 dst=10.20.0.11 sport=49822 dport=6379 src=172.19.0.2 dst=10.20.0.21 sport=6379 dport=49822 [ASSURED] mark=0 use=1
tcp      6 431991 ESTABLISHED src=10.20.0.21 dst=10.20.0.11 sport=49830 dport=6379 src=172.19.0.2 dst=10.20.0.21 sport=6379 dport=49830 [ASSURED] mark=0 use=1
tcp      6 297 ESTABLISHED src=10.20.0.21 dst=10.20.0.11 sport=55104 dport=9310 src=172.19.0.4 dst=10.20.0.21 sport=9000 dport=55104 [ASSURED] mark=0 use=1

terrence@edge01:~$ docker ps --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
NAMES                STATUS       PORTS
edge-clamav-rest-1   Up 5 weeks   0.0.0.0:9310->9000/tcp, [::]:9310->9000/tcp
edge-relay-1         Up 5 weeks   0.0.0.0:9001->9001/tcp, [::]:9001->9001/tcp
edge-redis-1         Up 5 weeks   0.0.0.0:6379->6379/tcp, [::]:6379->6379/tcp

terrence@edge01:~$ systemctl is-enabled nftables ufw docker nginx; systemctl is-active nftables ufw
disabled
disabled
enabled
enabled
inactive
inactive

terrence@edge01:~$ cat /etc/nftables.conf
#!/usr/sbin/nft -f

flush ruleset

table inet filter {
	chain input {
		type filter hook input priority filter;
	}
	chain forward {
		type filter hook forward priority filter;
	}
	chain output {
		type filter hook output priority filter;
	}
}

terrence@edge01:~$ sudo nft list ruleset
# Warning: table ip nat is managed by iptables-nft, do not touch!
table ip nat {
	chain DOCKER {
		iifname "docker0" counter packets 0 bytes 0 return
		iifname "br-5f1c0be2a97d" counter packets 0 bytes 0 return
		iifname != "br-5f1c0be2a97d" tcp dport 6379 counter packets 412 bytes 24720 dnat to 172.19.0.2:6379
		iifname != "br-5f1c0be2a97d" tcp dport 9001 counter packets 38 bytes 2012 dnat to 172.19.0.3:9001
		iifname != "br-5f1c0be2a97d" tcp dport 9310 counter packets 6127 bytes 367620 dnat to 172.19.0.4:9000
	}

	chain PREROUTING {
		type nat hook prerouting priority dstnat; policy accept;
		xt match "addrtype" counter packets 2291840 bytes 131002276 jump DOCKER
	}

	chain OUTPUT {
		type nat hook output priority dstnat; policy accept;
		ip daddr != 127.0.0.0/8 xt match "addrtype" counter packets 11 bytes 660 jump DOCKER
	}

	chain POSTROUTING {
		type nat hook postrouting priority srcnat; policy accept;
		oifname != "docker0" ip saddr 172.17.0.0/16 counter packets 0 bytes 0 masquerade
		oifname != "br-5f1c0be2a97d" ip saddr 172.19.0.0/16 counter packets 5120 bytes 307988 masquerade
	}
}
# Warning: table ip filter is managed by iptables-nft, do not touch!
table ip filter {
	chain DOCKER {
		iifname != "br-5f1c0be2a97d" oifname "br-5f1c0be2a97d" ip daddr 172.19.0.2 tcp dport 6379 counter packets 412 bytes 24720 accept
		iifname != "br-5f1c0be2a97d" oifname "br-5f1c0be2a97d" ip daddr 172.19.0.3 tcp dport 9001 counter packets 38 bytes 2012 accept
		iifname != "br-5f1c0be2a97d" oifname "br-5f1c0be2a97d" ip daddr 172.19.0.4 tcp dport 9000 counter packets 6127 bytes 367620 accept
	}

	chain DOCKER-ISOLATION-STAGE-1 {
		iifname "br-5f1c0be2a97d" oifname != "br-5f1c0be2a97d" counter packets 901172 bytes 60238114 jump DOCKER-ISOLATION-STAGE-2
		counter packets 2184420 bytes 3180288451 return
	}

	chain DOCKER-ISOLATION-STAGE-2 {
		oifname "br-5f1c0be2a97d" counter packets 0 bytes 0 drop
		counter packets 901172 bytes 60238114 return
	}

	chain DOCKER-USER {
		counter packets 2184420 bytes 3180288451 return
	}

	chain FORWARD {
		type filter hook forward priority filter; policy drop;
		counter packets 2184420 bytes 3180288451 jump DOCKER-USER
		counter packets 2184420 bytes 3180288451 jump DOCKER-ISOLATION-STAGE-1
		oifname "br-5f1c0be2a97d" xt match "conntrack" counter packets 1276709 bytes 3119654001 accept
		oifname "br-5f1c0be2a97d" counter packets 6577 bytes 394352 jump DOCKER
		iifname "br-5f1c0be2a97d" oifname != "br-5f1c0be2a97d" counter packets 901172 bytes 60238114 accept
		iifname "br-5f1c0be2a97d" oifname "br-5f1c0be2a97d" counter packets 0 bytes 0 accept
	}
}

terrence@edge01:~$ sudo certbot certificates 2>/dev/null
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
Found the following certs:
  Certificate Name: cedarspringsdepo.com
    Serial Number: 5c1f0aa7be93e2d40b7714c0d9e8e31a6f2
    Key Type: RSA
    Domains: cedarspringsdepo.com *.cedarspringsdepo.com
    Expiry Date: 2027-02-19 08:41:16+00:00 (VALID: 69 days)
    Certificate Path: /etc/letsencrypt/live/cedarspringsdepo.com/fullchain.pem
    Private Key Path: /etc/letsencrypt/live/cedarspringsdepo.com/privkey.pem
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

terrence@edge01:~$ sudo cat /etc/letsencrypt/renewal/cedarspringsdepo.com.conf | sed -n '/renewalparams/,$p'
[renewalparams]
account = 3fd2c0b1a94e7788b0de6a51c7f2e09d
authenticator = dns-rfc2136
dns_rfc2136_credentials = /etc/letsencrypt/rfc2136.ini
key_type = rsa
renew_hook = systemctl reload nginx
server = https://acme-v02.api.letsencrypt.org/directory
```

## edge01-modsecurity.txt

[Open the file](inputs/edge01-modsecurity.txt) · text, 3 KB

```
# cat of everything under /etc/nginx/modsec and the CRS setup file, edge01, 2026-12-11 16:20 (TH)
# comments and the long example blocks stripped with sed

# configuration file /etc/nginx/modsec/main.conf:
Include /etc/nginx/modsec/modsecurity.conf
Include /etc/modsecurity/crs/crs-setup.conf
Include /usr/share/modsecurity-crs/rules/*.conf

# configuration file /etc/nginx/modsec/modsecurity.conf:
SecRuleEngine DetectionOnly

SecRequestBodyAccess On
SecRule REQUEST_HEADERS:Content-Type "^(?:application(?:/soap\+|/)|text/)xml" \
     "id:'200000',phase:1,t:none,t:lowercase,pass,nolog,ctl:requestBodyProcessor=XML"
SecRule REQUEST_HEADERS:Content-Type "^application/json" \
     "id:'200001',phase:1,t:none,t:lowercase,pass,nolog,ctl:requestBodyProcessor=JSON"
SecRequestBodyLimit 13107200
SecRequestBodyNoFilesLimit 131072
SecRequestBodyLimitAction Reject
SecRule REQBODY_ERROR "!@eq 0" \
"id:'200002', phase:2,t:none,log,deny,status:400,msg:'Failed to parse request body.',logdata:'%{reqbody_error_msg}',severity:2"
SecRule MULTIPART_STRICT_ERROR "!@eq 0" \
"id:'200003',phase:2,t:none,log,deny,status:400, \
msg:'Multipart request body failed strict validation'"
SecPcreMatchLimit 100000
SecPcreMatchLimitRecursion 100000
SecRule TX:/^MSC_/ "!@streq 0" \
        "id:'200005',phase:2,t:none,deny,msg:'ModSecurity internal error flagged: %{MATCHED_VAR_NAME}'"

SecResponseBodyAccess Off
SecTmpDir /tmp/
SecDataDir /tmp/

SecAuditEngine RelevantOnly
SecAuditLogRelevantStatus "^(?:5|4(?!04))"
SecAuditLogParts ABIJDEFHZ
SecAuditLogType Serial
SecAuditLogFormat JSON
SecAuditLog /var/log/nginx/modsec_audit.log
SecArgumentSeparator &
SecCookieFormat 0
SecUnicodeMapFile unicode.mapping 20127
SecStatusEngine Off

# configuration file /etc/modsecurity/crs/crs-setup.conf:
SecDefaultAction "phase:1,log,auditlog,pass"
SecDefaultAction "phase:2,log,auditlog,pass"

SecAction \
 "id:900000,\
  phase:1,\
  nolog,\
  pass,\
  t:none,\
  setvar:tx.paranoia_level=1"

SecAction \
 "id:900110,\
  phase:1,\
  nolog,\
  pass,\
  t:none,\
  setvar:tx.inbound_anomaly_score_threshold=50,\
  setvar:tx.outbound_anomaly_score_threshold=40"

SecCollectionTimeout 600

SecAction \
 "id:900990,\
  phase:1,\
  nolog,\
  pass,\
  t:none,\
  setvar:tx.crs_setup_version=335"

# ls /usr/share/modsecurity-crs/rules/ | grep conf$
REQUEST-901-INITIALIZATION.conf
REQUEST-905-COMMON-EXCEPTIONS.conf
REQUEST-910-IP-REPUTATION.conf
REQUEST-911-METHOD-ENFORCEMENT.conf
REQUEST-912-DOS-PROTECTION.conf
REQUEST-913-SCANNER-DETECTION.conf
REQUEST-920-PROTOCOL-ENFORCEMENT.conf
REQUEST-921-PROTOCOL-ATTACK.conf
REQUEST-930-APPLICATION-ATTACK-LFI.conf
REQUEST-931-APPLICATION-ATTACK-RFI.conf
REQUEST-932-APPLICATION-ATTACK-RCE.conf
REQUEST-933-APPLICATION-ATTACK-PHP.conf
REQUEST-934-APPLICATION-ATTACK-NODEJS.conf
REQUEST-941-APPLICATION-ATTACK-XSS.conf
REQUEST-942-APPLICATION-ATTACK-SQLI.conf
REQUEST-943-APPLICATION-ATTACK-SESSION-FIXATION.conf
REQUEST-944-APPLICATION-ATTACK-JAVA.conf
REQUEST-949-BLOCKING-EVALUATION.conf
RESPONSE-950-DATA-LEAKAGES.conf
RESPONSE-951-DATA-LEAKAGES-SQL.conf
RESPONSE-952-DATA-LEAKAGES-JAVA.conf
RESPONSE-953-DATA-LEAKAGES-PHP.conf
RESPONSE-954-DATA-LEAKAGES-IIS.conf
RESPONSE-959-BLOCKING-EVALUATION.conf
RESPONSE-980-CORRELATION.conf
```

## edge01-nginx-T.txt

[Open the file](inputs/edge01-nginx-T.txt) · text, 5 KB

```
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
# configuration file /etc/nginx/nginx.conf:
user www-data;
worker_processes auto;
pid /run/nginx.pid;
error_log /var/log/nginx/error.log warn;
include /etc/nginx/modules-enabled/*.conf;

events {
    worker_connections 4096;
}

http {
    sendfile on;
    tcp_nopush on;
    types_hash_max_size 2048;
    server_names_hash_bucket_size 128;
    include /etc/nginx/mime.types;
    default_type application/octet-stream;

    # TLS. DR-400s need the old protocols and the low security level, do not "tidy" (TH 2024-10-29)
    ssl_certificate     /etc/letsencrypt/live/cedarspringsdepo.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/cedarspringsdepo.com/privkey.pem;
    ssl_protocols TLSv1 TLSv1.1 TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5:@SECLEVEL=0;
    ssl_prefer_server_ciphers on;
    ssl_session_cache shared:SSL:20m;
    ssl_session_timeout 1h;

    log_format edge '$remote_addr - [$time_local] $host "$request" $status $body_bytes_sent $request_length '
                    '"$http_referer" "$http_user_agent" $ssl_protocol $ssl_cipher $request_time';
    access_log /var/log/nginx/access.log edge;

    gzip on;
    gzip_types text/css application/javascript application/json image/svg+xml;

    map $http_upgrade $connection_upgrade {
        default upgrade;
        ''      '';
    }

    include /etc/nginx/conf.d/*.conf;
    include /etc/nginx/sites-enabled/*.conf;
}

# configuration file /etc/nginx/modules-enabled/50-mod-http-modsecurity.conf:
load_module modules/ngx_http_modsecurity_module.so;

# configuration file /etc/nginx/mime.types:
#   (stock Ubuntu file, 100 lines, cut from this export - TH)

# configuration file /etc/nginx/conf.d/proxy.conf:
proxy_http_version 1.1;
proxy_set_header Host $host;
proxy_set_header X-Real-IP $remote_addr;
proxy_set_header X-Forwarded-For $remote_addr;
proxy_set_header X-Forwarded-Proto $scheme;
proxy_set_header X-Request-ID $request_id;
proxy_set_header Connection "";
proxy_connect_timeout 5s;
proxy_read_timeout 60s;

# configuration file /etc/nginx/sites-enabled/10-ingest.conf:
# Audio ingest. Has to sort first in this directory: the DR-400s do not send a server name.
server {
    listen 80;
    server_name ingest.cedarspringsdepo.com;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl http2;
    server_name ingest.cedarspringsdepo.com;

    client_max_body_size 2g;
    client_body_timeout 300s;

    location /v1/ {
        proxy_pass http://10.20.0.21:8020;
        proxy_request_buffering off;
        proxy_read_timeout 600s;
    }

    location / {
        return 404;
    }
}

# configuration file /etc/nginx/sites-enabled/20-portal.conf:
upstream portal_app {
    server 10.20.0.21:8000;
    keepalive 16;
}

server {
    listen 80;
    listen [::]:80;
    server_name portal.cedarspringsdepo.com;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name portal.cedarspringsdepo.com;

    # 2025-06 client audit: 1.2 and up only on the portal
    ssl_protocols TLSv1.2 TLSv1.3;

    client_max_body_size 20m;

    modsecurity on;
    modsecurity_rules_file /etc/nginx/modsec/main.conf;

    add_header X-Request-ID $request_id always;
    add_header Content-Security-Policy-Report-Only "default-src 'self'; report-uri /csp-report";

    location / {
        proxy_pass http://portal_app;
    }

    location /pay {
        # card page must never be cached (PayCreek onboarding, 2025-02)
        add_header Cache-Control "no-store";
        proxy_pass http://portal_app;
    }

    location /api/ {
        add_header Cache-Control "no-store";
        add_header Vary "Authorization";
        proxy_pass http://portal_app;
        proxy_read_timeout 120s;
    }

    location /files/ {
        # resumable uploads (tus)
        client_max_body_size 64m;
        client_body_timeout 300s;
        proxy_request_buffering off;
        add_header Cache-Control "no-store";
        proxy_pass http://portal_app;
        proxy_read_timeout 300s;
    }

    location /live/ {
        # realtime feed, relay container on this box
        proxy_pass http://127.0.0.1:9001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $connection_upgrade;
        proxy_read_timeout 4h;
    }

    location /hooks/paycreek {
        proxy_pass http://portal_app;
    }

    location = /csp-report {
        client_max_body_size 64k;
        proxy_pass http://10.20.0.40:8126;
    }

    location /static/ {
        alias /srv/portal-static/;
        expires 30d;
        add_header Cache-Control "public, immutable";
        access_log off;
    }
}

# configuration file /etc/nginx/sites-enabled/30-www.conf:
server {
    listen 80;
    listen [::]:80;
    server_name cedarspringsdepo.com www.cedarspringsdepo.com;
    return 301 https://www.cedarspringsdepo.com$request_uri;
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name cedarspringsdepo.com www.cedarspringsdepo.com;

    if ($host = cedarspringsdepo.com) {
        return 301 https://www.cedarspringsdepo.com$request_uri;
    }

    location / {
        proxy_pass http://10.20.0.25:80;
    }
}
```

## edge01\_handover\_notes.docx

[Open the file](inputs/edge01_handover_notes.docx) · Word document, 38 KB

#### edge01: notes to go with the exports

Terrence Huang, Friday 11 December 2026. I am out from Monday until the 28th with no signal. This is what I would tell you if I were there. Sharon has root on edge01 and can run what she is given on Saturday night; she does not write nginx.

##### What the box does

edge01 is the only machine with public addresses in the portal path. nginx in front, three containers beside it, everything else on 10.20.0.0/24.

| Address     | Machine                                    | Talks to edge01 how                                                                                                            |
|-------------|--------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| 10.20.0.21  | app01, portal and audio ingest back ends   | Receives from nginx. Publishes realtime lines to redis on edge01. Sends every upload to the virus scanner on edge01, port 9310 |
| 10.20.0.25  | www01, marketing site                      | Receives from nginx                                                                                                            |
| 10.20.0.30  | build01, deployments                       | SSH to edge01, port 22                                                                                                         |
| 10.20.0.40  | mon01, metrics                             | Collects from port 9100, receives the CSP reports                                                                              |
| 10.8.0.0/24 | Admin VPN (WireGuard, UDP 51820 on edge01) | SSH. People connect from home and hotels, so no fixed address                                                                  |

##### Addresses

203.0.113.41 takes everything today. 203.0.113.42 was the FTP address. FTP was retired in August. The address is still ours and still on the interface; I have pointed nothing at it since.

##### Deposition recorders

The DR-400 units in the suites push audio to ingest.cedarspringsdepo.com after each session, and some of them during it. Firmware 4.8 speaks TLS 1.0 and nothing newer, and sends no server name in the handshake. They check the certificate name against the host name they were given. The host name is a field on each unit; Guadalupe Lindqvist’s team can push a new one to all eleven from Dallas in about an hour. The port is fixed at 443.

The maker says firmware with TLS 1.2 is “first half of 2027”. Guadalupe is not waiting on that: she has budget to replace all eleven by 30 April 2027.

##### Portal application

Sharon Lopez owns it. Code, templates and application settings are frozen until the 1 February 2027 release, because of year-end trial calendars. Nothing inside the application changes before then, including anything it sends back in its headers. The box in front is ours to change.

The page captures were taken on two days with two accounts, straight from app01, so they are the pages before nginx handles them. The static files under /srv/portal-static are ours and contain no surprises; I left them out.

##### Uploads

Video and exhibits come up in resumable pieces (tus protocol) of 50 MB. Create with POST, send with PATCH, look up with HEAD, cancel with DELETE. Biggest single file so far, 31 GB.

##### Card payments

PayCreek. Their hosted card box sits on /pay and the browser talks to them directly. When a bank asks for extra verification it opens in a frame from https://stepup.paycreek.com. They post results back to /hooks/paycreek from 192.0.2.128/28.

##### Help site

help.portal.cedarspringsdepo.com is Samantha Montgomery’s help centre at HelpShelf. The plan we are on does not include HTTPS for custom names: over HTTPS you get HelpShelf’s own \*.helpshelf.io certificate. The same pages are at https://cedarsprings.helpshelf.io. The name is printed in the portal header, on every invoice email, and on the card in each suite.

##### Session recorder

Beverly Owens had SessionLens put on the calendar and case pages in October, to see how people use the calendar. It ships a replay of the page to their cloud.

##### The exports

access log: Monday 7 to Friday 11 December, all hosts, the log format is in the nginx dump. Requests for /static/ are not logged. CSP reports: the same days, as kept by mon01, which keeps one report in eighty, one JSON object a line. WAF: detection only since 16 November; the same five days; one line for each request that set off at least one rule, with the rules and the score. The CSP header you see in the config is the one that was running all week.

## portal-page-captures.zip

[Open the file](inputs/portal-page-captures.zip) · ZIP archive, 41 KB

```
2026-12-08_1012_ahall/case.headers.txt  (494 bytes)
2026-12-08_1012_ahall/case.html  (4,535 bytes)
2026-12-08_1012_ahall/dashboard.headers.txt  (498 bytes)
2026-12-08_1012_ahall/dashboard.html  (4,245 bytes)
2026-12-08_1012_ahall/errata.headers.txt  (496 bytes)
2026-12-08_1012_ahall/errata.html  (2,584 bytes)
2026-12-08_1012_ahall/invoices.headers.txt  (497 bytes)
2026-12-08_1012_ahall/invoices.html  (3,061 bytes)
2026-12-08_1012_ahall/login.headers.txt  (461 bytes)
2026-12-08_1012_ahall/login.html  (2,078 bytes)
2026-12-08_1012_ahall/pay.headers.txt  (492 bytes)
2026-12-08_1012_ahall/pay.html  (2,374 bytes)
2026-12-08_1012_ahall/search.headers.txt  (495 bytes)
2026-12-08_1012_ahall/search.html  (3,261 bytes)
2026-12-08_1012_ahall/sso-start.headers.txt  (464 bytes)
2026-12-08_1012_ahall/sso-start.html  (1,085 bytes)
2026-12-08_1012_ahall/sso-start_marrowkeene.headers.txt  (665 bytes)
2026-12-08_1012_ahall/upload.headers.txt  (495 bytes)
2026-12-08_1012_ahall/upload.html  (2,316 bytes)
2026-12-08_1012_ahall/viewer.headers.txt  (495 bytes)
2026-12-08_1012_ahall/viewer.html  (1,728 bytes)
2026-12-10_1547_slopez/case.headers.txt  (494 bytes)
2026-12-10_1547_slopez/case.html  (4,519 bytes)
2026-12-10_1547_slopez/dashboard.headers.txt  (498 bytes)
2026-12-10_1547_slopez/dashboard.html  (4,203 bytes)
2026-12-10_1547_slopez/errata.headers.txt  (496 bytes)
2026-12-10_1547_slopez/errata.html  (2,589 bytes)
2026-12-10_1547_slopez/invoices.headers.txt  (497 bytes)
2026-12-10_1547_slopez/invoices.html  (3,072 bytes)
2026-12-10_1547_slopez/login.headers.txt  (461 bytes)
2026-12-10_1547_slopez/login.html  (2,078 bytes)
2026-12-10_1547_slopez/pay.headers.txt  (492 bytes)
2026-12-10_1547_slopez/pay.html  (2,375 bytes)
2026-12-10_1547_slopez/search.headers.txt  (495 bytes)
2026-12-10_1547_slopez/search.html  (3,245 bytes)
2026-12-10_1547_slopez/sso-start.headers.txt  (464 bytes)
2026-12-10_1547_slopez/sso-start.html  (1,007 bytes)
2026-12-10_1547_slopez/upload.headers.txt  (495 bytes)
2026-12-10_1547_slopez/upload.html  (2,321 bytes)
2026-12-10_1547_slopez/viewer.headers.txt  (495 bytes)
2026-12-10_1547_slopez/viewer.html  (1,729 bytes)
```

## waf-detections-20261207-20261211.jsonl

[Open the file](inputs/waf-detections-20261207-20261211.jsonl) · JSON data, 1.7 MB

```
{"ts": "2026-12-07T00:07:05-06:00", "tx": "1796602025.737788", "client": "198.51.100.88", "host": "portal.cedarspringsdepo.com", "method": "POST", "uri": "/api/v1/token", "status": 200, "ua": "LexDock-Agent/7.1", "score": 2, "rules": [{"id": 920310, "msg": "Request Has an Empty Accept Header", "severity": "NOTICE", "var": "REQUEST_HEADERS:Accept", "data": ""}]}
{"ts": "2026-12-07T00:20:22-06:00", "tx": "1796602822.285881", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/search?q=../../../../etc/passwd", "status": 302, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 15, "rules": [{"id": 930100, "msg": "Path Traversal Attack (/../)", "severity": "CRITICAL", "var": "REQUEST_URI", "data": "Matched Data: ../../../../etc/passwd found within ARGS:q: ../../../../etc/passwd"}, {"id": 930110, "msg": "Path Traversal Attack (/../)", "severity": "CRITICAL", "var": "REQUEST_URI", "data": "Matched Data: ../../../../etc/passwd found within ARGS:q: ../../../../etc/passwd"}, {"id": 930120, "msg": "OS File Access Attempt", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: ../../../../etc/passwd found within ARGS:q: ../../../../etc/passwd"}]}
{"ts": "2026-12-07T00:20:23-06:00", "tx": "1796602823.221487", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/cgi-bin/status?cmd=/bin/sh", "status": 404, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 932160, "msg": "Remote Command Execution: Unix Shell Code Found", "severity": "CRITICAL", "var": "ARGS:cmd", "data": "Matched Data: bin/sh found within ARGS:cmd: /bin/sh"}]}
{"ts": "2026-12-07T00:20:23-06:00", "tx": "1796602823.932058", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/download?name=/etc/passwd", "status": 404, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 930120, "msg": "OS File Access Attempt", "severity": "CRITICAL", "var": "ARGS:name", "data": "Matched Data: etc/passwd found within ARGS:name: /etc/passwd"}]}
{"ts": "2026-12-07T00:20:23-06:00", "tx": "1796602823.267739", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/api/v1/export?file=/etc/passwd", "status": 404, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 930120, "msg": "OS File Access Attempt", "severity": "CRITICAL", "var": "ARGS:file", "data": "Matched Data: etc/passwd found within ARGS:file: /etc/passwd"}]}
{"ts": "2026-12-07T00:20:23-06:00", "tx": "1796602823.450617", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/api/v1/search?q=1%29%20having%201%3D1--", "status": 401, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 10, "rules": [{"id": 942100, "msg": "SQL Injection Attack Detected via libinjection", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: 1) having 1=1-- found within ARGS:q: 1) having 1=1--"}, {"id": 942230, "msg": "Detects conditional SQL injection attempts", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: 1) having 1=1-- found within ARGS:q: 1) having 1=1--"}]}
{"ts": "2026-12-07T00:20:24-06:00", "tx": "1796602824.606929", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/cgi-bin/status?cmd=/bin/sh", "status": 404, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 932160, "msg": "Remote Command Execution: Unix Shell Code Found", "severity": "CRITICAL", "var": "ARGS:cmd", "data": "Matched Data: bin/sh found within ARGS:cmd: /bin/sh"}]}
{"ts": "2026-12-07T00:20:24-06:00", "tx": "1796602824.320447", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/.git/config", "status": 404, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 930130, "msg": "Restricted File Access Attempt", "severity": "CRITICAL", "var": "REQUEST_FILENAME", "data": "Matched Data: .git/config found within REQUEST_FILENAME: /.git/config"}]}
{"ts": "2026-12-07T00:20:27-06:00", "tx": "1796602827.169451", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/.git/config", "status": 404, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 930130, "msg": "Restricted File Access Attempt", "severity": "CRITICAL", "var": "REQUEST_FILENAME", "data": "Matched Data: .git/config found within REQUEST_FILENAME: /.git/config"}]}
{"ts": "2026-12-07T00:20:30-06:00", "tx": "1796602830.369626", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/search?q=%3Cscript%3Ealert%28document.domain%29%3C/script%3E", "status": 302, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 15, "rules": [{"id": 941100, "msg": "XSS Attack Detected via libinjection", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: <script>alert(document.domain)</script> found within ARGS:q: <script>alert(document.domain)</script>"}, {"id": 941110, "msg": "XSS Filter - Category 1: Script Tag Vector", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: <script>alert(document.domain)</script> found within ARGS:q: <script>alert(document.domain)</script>"}, {"id": 941160, "msg": "NoScript XSS InjectionChecker: HTML Injection", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: <script>alert(document.domain)</script> found within ARGS:q: <script>alert(document.domain)</script>"}]}
{"ts": "2026-12-07T00:20:33-06:00", "tx": "1796602833.495578", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/wp-config.php.bak", "status": 404, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 930130, "msg": "Restricted File Access Attempt", "severity": "CRITICAL", "var": "REQUEST_FILENAME", "data": "Matched Data: wp-config.php.bak found within REQUEST_FILENAME: /wp-config.php.bak"}]}
{"ts": "2026-12-07T00:20:35-06:00", "tx": "1796602835.509786", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/search?q=../../../../etc/passwd", "status": 302, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 15, "rules": [{"id": 930100, "msg": "Path Traversal Attack (/../)", "severity": "CRITICAL", "var": "REQUEST_URI", "data": "Matched Data: ../../../../etc/passwd found within ARGS:q: ../../../../etc/passwd"}, {"id": 930110, "msg": "Path Traversal Attack (/../)", "severity": "CRITICAL", "var": "REQUEST_URI", "data": "Matched Data: ../../../../etc/passwd found within ARGS:q: ../../../../etc/passwd"}, {"id": 930120, "msg": "OS File Access Attempt", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: ../../../../etc/passwd found within ARGS:q: ../../../../etc/passwd"}]}
{"ts": "2026-12-07T00:20:37-06:00", "tx": "1796602837.832252", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/.env", "status": 404, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 930130, "msg": "Restricted File Access Attempt", "severity": "CRITICAL", "var": "REQUEST_FILENAME", "data": "Matched Data: .env found within REQUEST_FILENAME: /.env"}]}
{"ts": "2026-12-07T00:20:38-06:00", "tx": "1796602838.290325", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/search?q=%27%20or%201%3D1%23", "status": 302, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 942100, "msg": "SQL Injection Attack Detected via libinjection", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: ' or 1=1# found within ARGS:q: ' or 1=1#"}]}
{"ts": "2026-12-07T00:20:38-06:00", "tx": "1796602838.938586", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/search?q=../../../../etc/passwd", "status": 302, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 15, "rules": [{"id": 930100, "msg": "Path Traversal Attack (/../)", "severity": "CRITICAL", "var": "REQUEST_URI", "data": "Matched Data: ../../../../etc/passwd found within ARGS:q: ../../../../etc/passwd"}, {"id": 930110, "msg": "Path Traversal Attack (/../)", "severity": "CRITICAL", "var": "REQUEST_URI", "data": "Matched Data: ../../../../etc/passwd found within ARGS:q: ../../../../etc/passwd"}, {"id": 930120, "msg": "OS File Access Attempt", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: ../../../../etc/passwd found within ARGS:q: ../../../../etc/passwd"}]}
{"ts": "2026-12-07T00:20:41-06:00", "tx": "1796602841.935469", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/search?q=%27%20or%201%3D1%23", "status": 302, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 942100, "msg": "SQL Injection Attack Detected via libinjection", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: ' or 1=1# found within ARGS:q: ' or 1=1#"}]}
{"ts": "2026-12-07T00:20:43-06:00", "tx": "1796602843.340064", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/api/v1/search?q=x%27%20AND%20SLEEP%285%29--%20-", "status": 401, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 10, "rules": [{"id": 942100, "msg": "SQL Injection Attack Detected via libinjection", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: x' AND SLEEP(5)-- - found within ARGS:q: x' AND SLEEP(5)-- -"}, {"id": 942160, "msg": "Detects blind sqli tests using sleep() or benchmark()", "severity": "CRITICAL", "var": "ARGS:q", "data": "Matched Data: x' AND SLEEP(5)-- - found within ARGS:q: x' AND SLEEP(5)-- -"}]}
{"ts": "2026-12-07T00:20:44-06:00", "tx": "1796602844.982267", "client": "194.177.135.132", "host": "portal.cedarspringsdepo.com", "method": "GET", "uri": "/download?name=/etc/passwd", "status": 404, "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "score": 5, "rules": [{"id": 930120, "msg": "OS File Access Attempt", "severity": "CRITICAL", "var": "ARGS:name", "data": "Matched Data: etc/passwd found within ARGS:name: /etc/passwd"}]}
{"ts": "2026-12-07T00:27:02-06:00", "tx": "1796603222.831924", "client": "198.51.100.88", "host": "portal.cedarspringsdepo.com", "method": "POST", "uri": "/api/v1/token", "status": 200, "ua": "LexDock-Agent/7.1", "score": 2, "rules": [{"id": 920310, "msg": "Request Has an Empty Accept Header", "severity": "NOTICE", "var": "REQUEST_HEADERS:Accept", "data": ""}]}

… (the rest is in the original file)
```
