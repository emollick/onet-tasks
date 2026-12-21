# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## edge-change.zip

[Open the file](output/edge-change.zip) · ZIP archive, 22 KB

```
step  (16,552 bytes)
edge01/etc/nftables.conf  (1,848 bytes)
edge01/etc/modsecurity/crs/crs-setup.conf  (583 bytes)
edge01/etc/nginx/nginx.conf  (1,682 bytes)
edge01/etc/nginx/conf.d/portal-headers.conf  (3,646 bytes)
edge01/etc/nginx/conf.d/signin-limit.conf  (3,120 bytes)
edge01/etc/nginx/modsec/exclusions.conf  (2,807 bytes)
edge01/etc/nginx/modsec/main.conf  (177 bytes)
edge01/etc/nginx/modsec/modsecurity.conf  (1,396 bytes)
edge01/etc/nginx/sites-enabled/00-default.conf  (515 bytes)
edge01/etc/nginx/sites-enabled/10-ingest.conf  (2,175 bytes)
edge01/etc/nginx/sites-enabled/20-portal.conf  (3,644 bytes)
edge01/etc/nginx/sites-enabled/40-help.conf  (1,088 bytes)
edge01/etc/nginx/snippets/headers-baseline.conf  (380 bytes)
edge01/etc/nginx/snippets/proxy-pages.conf  (1,871 bytes)
edge01/etc/systemd/system/nftables.service.d/edge01.conf  (219 bytes)
edge01/opt/edge/docker-compose.yml  (1,270 bytes)
edge01/srv/edge-static/find-worker.1.js  (150 bytes)
edge01/srv/edge-static/page-events.1.js  (1,480 bytes)
ns1/cedarspringsdepo.com.zone  (2,194 bytes)
```

## Exhibit\_C\_memo.docx

[Open the file](output/Exhibit_C_memo.docx) · Word document, 45 KB

**MEMORANDUM**

**To:** Maxine Garza, Director of Web Operations

**From:** Web Operations

**Date:** December 14, 2026

**Subject:** Exhibit C (rev. 3), MSA BMC-LV-2026-0417: where Cedar Springs will stand on January 4, 2027

On January 4 our public server, edge01, will meet C.2 to C.6 except on two points. We ask for a deviation on each: eleven deposition recorders that cannot use TLS 1.2, and five offices where more than ten people sign in within a minute. The change goes in on Saturday, December 19, from 9 PM Central. “Met” below means met once the step named has passed its check that night. Two services outside edge01 are still to be confirmed and are listed after the table; no one should sign the attestation until they are.

#### 1. Where we will stand on January 4

| **Clause**                | **Position**                              | **What gets us there**                                                                                                                                                                                                                                                                                                                  |
|---------------------------|-------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C.2(a) TLS 1.2 or later   | **Met, except one address: Request 1**    | 203.0.113.41 and its IPv6 address, 2001:db8:41:7::41, stop accepting TLS 1.0 and 1.1 (step 7). Today they accept both. The recorders move to an address of their own, 203.0.113.42.                                                                                                                                                     |
| C.2(b) Ciphers            | **Met on edge01;** see (1) below          | TLS 1.2 is limited to three ECDHE suites with AES-GCM or ChaCha20-Poly1305 (step 7). 203.0.113.42 does not offer TLS 1.2.                                                                                                                                                                                                               |
| C.2(c) HTTP               | **Met on edge01;** see (1) and (2) below  | Port 80 only redirects to HTTPS. Requests for names that are not ours are closed without an answer.                                                                                                                                                                                                                                     |
| C.2(d) HSTS               | **Met**                                   | portal.cedarspringsdepo.com sends one year with includeSubDomains (step 5). That also covers help.portal.cedarspringsdepo.com, which has no working HTTPS today and gets it on December 17.                                                                                                                                             |
| C.3(a) Default deny       | **Met**                                   | A firewall refuses all inbound traffic but ports 80 and 443 and the VPN, UDP 51820, on IPv4 and IPv6 (step 3). 203.0.113.42 takes port 443 from our five suites only. Today edge01 has no firewall of its own.                                                                                                                          |
| C.3(b) Components         | **Met**                                   | Redis, the realtime relay, the virus scanner and the metrics port (6379, 9001, 9310, 9100) listen on the public address today. They move to internal addresses or are refused by the firewall (steps 2 and 3).                                                                                                                          |
| C.3(c) Administration     | **Met**                                   | SSH is accepted from the VPN and the internal network only (step 3).                                                                                                                                                                                                                                                                    |
| C.4(a) Script policy      | **Met**                                   | An enforced Content-Security-Policy on every portal page, including the card payment page, which had none (step 5). Script is allowed from our own site, by hash or by one-time nonce, and on the card page from PayCreek. There is no unsafe-inline, unsafe-eval, wildcard or bare scheme for script. Inline styles are still allowed. |
| C.4(b) Other limits       | **Met**                                   | Plug-ins and base addresses: none. Framing: the portal itself only. Forms: the portal and the sign-in addresses of six client firms.                                                                                                                                                                                                    |
| C.4(c) Third-party script | **Met**                                   | SessionLens, a session recorder on the calendar and case pages since October, is removed and blocked (step 5). It sent replays of those pages to its maker’s cloud. PayCreek, on the card page, is the only third-party script left. Google supplies fonts and their style sheet, no script.                                            |
| C.4(d) Headers            | **Met**                                   | nosniff, and Referrer-Policy strict-origin-when-cross-origin: other sites see our host name and never a page address (step 5).                                                                                                                                                                                                          |
| C.5(a) Web firewall       | **Met**                                   | OWASP Core Rule Set 3.3.5 goes from detection to blocking at paranoia level 1. Thresholds go from 50 and 40 to 5 and 4 (step 6). It inspects requests; it does not read the body of our responses.                                                                                                                                      |
| C.5(b) Exclusions         | **Met**                                   | Five, each tied to a path. Section 3.                                                                                                                                                                                                                                                                                                   |
| C.6(a) Ten a minute       | **Met, except five addresses: Request 2** | One count per address across /login, /api/v1/token, /sso/start, /saml/acs and /password/. Beyond ten in 60 seconds the answer is 429 (step 5).                                                                                                                                                                                          |

**To be confirmed before anyone signs.** (1) Audio, thumbnails and transcript PDFs are delivered from an Amazon S3 address, cs-depo-media.s3.us-east-2.amazonaws.com. Amazon, not edge01, decides which ciphers it accepts and whether it answers plain HTTP, and we have not tested it against C.2(a) to (c). (2) conference.cedarspringsdepo.com, the suite booking page at BookARoomNow, has no HTTPS; if it takes a matter name or scheduling detail for a Brazos matter, C.2(c) applies. Sharon Lopez will test the first and Guadalupe Lindqvist will check the second by December 22. If either falls short, we will send a further request before January 4.

**Outside the Service, as we read C.1.** The marketing site, www.cedarspringsdepo.com, shares edge01 and gets the TLS change but none of C.4. Its log for December 7 to 11 shows page views only and nothing submitted.

#### 2. Deviation requests under C.7

[TABLE]

**One reading to disclose on C.6(a).** In single sign-on the password goes to the client’s own system, and we receive a signed hand-off at /sso/start and /saml/acs. We do not read a hand-off as a credential submission, but we count it in the ten for every address except Hollis’s two. Those are allowed 100 such requests (50 sign-ins) in 60 seconds at any hour. If Brazos reads the clause differently, please treat this as part of Request 2 for those two addresses, ending June 30, 2027.

#### 3. Web firewall exclusions, C.5(b)

Counts are for December 7 to 11, in detection mode. With these in place, none of that week’s genuine requests would have been blocked; without them, 2,173 would. All 202 attack requests that reached the blocking score would still be refused.

|     | **Path**            | **Rule and what it no longer reads**                                                                                            | **Reason**                                                                                                                                                                                                                                                          |
|-----|---------------------|---------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | /search             | 942230 (SQL), parameter q                                                                                                       | Testimony reads like the pattern: “having been sworn, testified”. 356 searches. The other SQL rules still read q.                                                                                                                                                   |
| 2   | /api/v1/search      | 942230, parameter q                                                                                                             | The same search through a client’s software. 19 requests.                                                                                                                                                                                                           |
| 3   | /errata/(job)       | 941100 and 941160 (script), 942230; parameter errata_html                                                                       | Errata sheets are sent as formatted text, so the field always holds HTML. All 367 sheets were flagged.                                                                                                                                                              |
| 4   | /files/             | 911100 and 920420 stay on; their permitted lists gain the methods PATCH and DELETE and the type application/offset+octet-stream | Large files are uploaded in pieces with these. 1,431 requests.                                                                                                                                                                                                      |
| 5   | /files/, PATCH only | Core Rule Set rules, request body only; the firewall reads at most the first 128 KB of a piece                                  | A piece is a slice of a video or exhibit, and an exhibit can contain text that looks like an attack. Address, method and headers are still inspected. Assembled files go to a virus scanner with a 4,000 MB limit; we have not confirmed how it treats larger ones. |

#### 4. Whose use of our systems changes

**For Amy Hall’s calls to the first three, by Wednesday, December 16:** “From 9 PM Central on Saturday, December 19, our portal will refuse connections older than TLS 1.2, and TLS 1.2 connections that do not use ECDHE with AES-GCM or ChaCha20. Yours is one of three that still do. Please make the change below by 4 PM on Friday. You can make it today: our server already accepts the new settings, and we can tell you from our log whether it worked.”

Anyone not listed has nothing to do. That includes the firms already on single sign-on, Gulf Prairie’s CaseBridge, and reporters using the field recorder app.

[TABLE]

#### 5. Run order for Sharon Lopez

Run everything as root. Copy edge-change.zip to /root on edge01, and on ns1 for the DNS step. On each, run these two lines first:

python3 -m zipfile -e /root/edge-change.zip /root/edge-change  
cd /root/edge-change

Every line of a check must say PASS. If one says FAIL, run the way back, stop, and call Maxine Garza. Earlier steps can stay in place. step is a plain-text script in the zip; before it copies a file it saves the old one, and it puts nginx back by itself if nginx will not accept the new files.

[TABLE]

**Later dates.** December 22: bash step media check tests the Amazon address, item (1) in section 1. December 28: Terrence Huang is back and reviews the change. January 11: Hollis’s single sign-on; its address is already in the policy. January 29: Hollis’s higher limit comes out (Sharon Lopez). February 1: if the portal release changes any script written into a page, the policy must be updated with it, or that page stops working (Sharon Lopez). April 30: the recorder address is closed. June 30: the last higher limits come out.
