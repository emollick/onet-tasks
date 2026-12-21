# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DrayLink\_endpoints\_and\_fields\_b3.11.xlsx

[Open the file](inputs/DrayLink_endpoints_and_fields_b3.11.xlsx) · Excel workbook, 11 KB

**Sheet: Endpoints**

| DrayLink endpoints, build 3.11 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Method | Path | What it does | Login | Request content type | Fields | Status |
| GET | / | Landing page | None | - | - | Live |
| GET | /auth/login | Sends the user to the identity provider | None | - | - | Live |
| GET | /auth/callback | Return from id.cabrillogateway.com after sign-in | None (sets session) | - | code, state, iss | Live |
| POST | /auth/logout | Sign out | Session | application/x-www-form-urlencoded | - | Live |
| GET | /dashboard | Carrier home | Session | - | - | Live |
| GET | /track/search | Look up containers, POs, seals | Session | - | refs | Live |
| GET | /appointments | Appointment list | Session | - | terminal, from, to | Live |
| POST | /appointments/new | Book a gate appointment | Session | application/x-www-form-urlencoded | container, terminal, slot, notes | Live |
| GET | /appointments/{id} | Appointment detail | Session | - | - | Live |
| POST | /appointments/{id}/cancel | Cancel | Session | application/x-www-form-urlencoded | reason\_code | Live |
| GET, POST | /dispatch/messages | Chat between carrier dispatch and gate desk | Session | application/x-www-form-urlencoded | thread\_id, message | Live |
| GET | /claims | Claims list | Session | - | - | Live |
| POST | /claims/new | File a damage or shortage claim | Session | application/x-www-form-urlencoded | claim\_type, container, notes | Live |
| GET | /claims/{id} | Claim detail | Session | - | - | Live |
| GET | /documents | Document list | Session | - | - | Live |
| POST | /documents/upload | Licenses, PODs, EIR photos, insurance | Session | multipart/form-data | doc\_type, document (file) | Live |
| GET | /documents/{id} | Download | Session | - | - | Live |
| GET | /reports | Report home | Session | - | - | Live |
| GET | /reports/run | Run a container report | Session | - | filter, cols | Live |
| POST | /reports/saved | Save a report filter | Session | application/x-www-form-urlencoded | name, filter | Live |
| GET, POST | /account/profile | Carrier contact details | Session | application/x-www-form-urlencoded | phone, email, scac | Live |
| GET | /advisories | Terminal advisories, public | None | - | page | Live |
| GET | /admin/advisories | Advisory list for editors | Session, role advisory-editor | - | - | Live |
| POST | /admin/advisories/{id} | Save an advisory from the rich text editor | Session, role advisory-editor | application/x-www-form-urlencoded | title, body\_html | Live |
| GET, POST | /api/v2/appointments | List and book, for carrier TMS and the driver app | OAuth bearer | application/json | container, terminal, slot, notes | Live |
| GET, PUT, DELETE | /api/v2/appointments/{id} | Read, change, cancel | OAuth bearer | application/json | slot, driver\_ref, notes | Live |
| GET | /api/v2/containers/{number} | Container status | OAuth bearer | - | - | Live |
| GET, POST | /api/v2/webhooks | Carrier TMS registers a status callback | OAuth bearer | application/json | event, callback\_url | Live |
| DELETE | /api/v2/webhooks/{id} | Remove a callback | OAuth bearer | - | - | Live |
| POST | /api/edi/inbound | X12 204, 214 and 301 from EDI partners | Basic auth, partner service account | application/EDI-X12 | (body) | Live |
| GET | /healthz | Returns OK | None | - | - | Live |
| GET | /static/\* | CSS, JS, images | None | - | - | Live |
| any | /tms-legacy/\* | Old TMS bridge pages | - | - | comment\_html | Retired 2026-10-30, removed from the app in build 3.9 |

**Sheet: Fields**

| Fields that take free or unusual input |   |   |   |   |
|---|---|---|---|---|
| Field | Path | What it holds | Format | What the app does with it |
| code | /auth/callback | One-time code from the identity provider | Random, base64url alphabet (A-Z a-z 0-9 - \_), 43 characters | Swapped once for a token. Not stored or shown. |
| state | /auth/callback | Our own anti-forgery value | Random, base64url alphabet, 32 characters | Must equal the value held in the session. |
| iss | /auth/callback | Issuer URL from the identity provider | Always https://id.cabrillogateway.com/oauth2/default | Compared as a string with the configured issuer. Never fetched. |
| refs | /track/search | Pasted list of container, PO and seal numbers | Free paste, up to 2,000 characters | Split on ; and each item matched to a pattern. Queries use bound values. |
| notes | /appointments/new, /claims/new, /api/v2/appointments, /api/v2/appointments/{id} | Plain-text note typed by a dispatcher or driver, or sent by the carrier TMS | Free text, up to 1,000 characters. Same column type and same component everywhere. | Queries use bound values. HTML-encoded when shown. |
| message | /dispatch/messages | Chat line | Free text, up to 500 characters | Queries use bound values. HTML-encoded when shown. |
| filter | /reports/run, /reports/saved | Report filter in our own syntax, for example lfd&lt;=2026-12-15 &amp;&amp; hold!=NONE | Operators = != &lt; &lt;= &gt; &gt;= &amp;&amp; \|\|. Up to 400 characters. | Read by our own parser. Field names from a fixed list, values bound. Anything else returns 400. |
| cols | /reports/run | Column list | Comma-separated names from a fixed list | Checked against the list. |
| document | /documents/upload | File and its original name | JPG, PNG or PDF, up to 15 MB. Names come from phones and scanners. | Stored under a generated UUID. The original name is only a label, bound in queries and HTML-encoded when shown. Content type checked by signature, then virus scanned. |
| title | /admin/advisories/{id} | Advisory headline | Plain text, up to 120 characters | HTML-encoded when shown. |
| body\_html | /admin/advisories/{id} | Advisory body from the rich text editor | HTML, up to 64 KB | Cleaned on save by OWASP Java HTML Sanitizer with an allow list (no script, no event attributes, https and mailto links only). |
| callback\_url | /api/v2/webhooks | Address on the carrier TMS that we post status to | https URL on the carrier or TMS vendor domain | https only. Host must be on the list approved by the integration desk. Calls leave through the egress proxy, which refuses internal addresses. |

**Sheet: Who calls it**

| Known callers during the pilot |   |   |   |
|---|---|---|---|
| Caller | Source address | Details | Contact |
| F5 health monitor | 10.44.8.4, 10.44.8.5 | GET /healthz every 5 seconds from each unit. HTTP/1.1, Host set to the proxy address, no other headers. | Network Services |
| Identity provider | via user browser | OpenID Connect, code flow. Returns iss with every response. | Identity team |
| EDI: Harborline | 198.51.100.231 | service account edi-harborline | Integration desk |
| EDI: San Pedro Dray | 203.0.113.232 | service account edi-sanpedrodray | Integration desk |
| EDI: Inland Express | 198.51.100.233 | service account edi-inlandexpress | Integration desk |
| EDI: Vernon Cold | 203.0.113.234 | service account edi-vernoncold | Integration desk |
| Carrier TMS: HaulPath | 203.0.113.208 | c0118.api | Integration desk |
| Carrier TMS: FreightLoom | 198.51.100.211 | c0188.api | Integration desk |
| Carrier TMS: in-house (Seaside Drayage) | 203.0.113.214 | c0241.api | Integration desk |
| Driver app | mobile networks | cNNNN.drvNN, user agent DrayLinkDriver | Driver app team |
| Carrier dispatch users | carrier offices | cNNNN.dispN, 14 pilot carriers | DrayLink team |
| Advisory editors | 10.20.31.0/24 | jclark, cstewart | Terminal Communications |

## REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf

[Open the file](inputs/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf) · CONF file, 1 KB

```
# ------------------------------------------------------------------------
# /etc/httpd/modsecurity.d/crs/rules/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf
#
# Run-time exclusions. Read before the CRS rules, so this is where ctl:
# actions go.
#
# carweb-prx01 / carweb-prx02   DrayLink
# Carried over from carweb-stg01 on 2026-11-12.
# ------------------------------------------------------------------------

# EXC-DL-001  WEB-2981  2026-09-22  jhenderson
# Track search takes a pasted list of references. Dispatchers paste PO and
# seal numbers with a # in front, which 942440 reads as a SQL comment.
# Found in staging UAT. Values are split on ; and matched to a pattern.
SecRule REQUEST_FILENAME "@streq /track/search" \
    "id:14200,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=942440;ARGS:refs"

# old TMS bridge pages choke on everything, turn it off for now
# jh 4/2025
SecRule REQUEST_URI "@beginsWith /tms-legacy/" \
    "id:14201,\
    phase:1,\
    pass,\
    nolog,\
    ctl:ruleEngine=Off"
```

## RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf

[Open the file](inputs/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf) · CONF file, 1 KB

```
# ------------------------------------------------------------------------
# /etc/httpd/modsecurity.d/crs/rules/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf
#
# Start-up exclusions. Read after the CRS rules, so this is where
# SecRuleUpdateTargetById goes.
#
# carweb-prx01 / carweb-prx02   DrayLink
# Carried over from carweb-stg01 on 2026-11-12.
# ------------------------------------------------------------------------

# comment box on the old TMS bridge pages    jh 4/2025
SecRuleUpdateTargetById 941100 "!ARGS:comment_html"
```

## SEC-STD-031\_WAF\_Standard\_v2.3.docx

[Open the file](inputs/SEC-STD-031_WAF_Standard_v2.3.docx) · Word document, 40 KB

| **Number**  | **Version** | **Effective**  | **Owner**                                  | **Next review** |
|-------------|-------------|----------------|--------------------------------------------|-----------------|
| SEC-STD-031 | 2.3         | August 3, 2026 | Jacqueline Fernandez, Information Security | August 2027     |

#### 1. Scope

This standard covers every web application that Cabrillo Gateway Logistics publishes to the internet. Each one sits behind a reverse proxy running ModSecurity with the OWASP Core Rule Set (CRS) in anomaly scoring mode.

#### 2. Required settings by tier

| **Tier** | **Applications**                                                                   | **Blocking PL** | **Detection PL** | **Inbound threshold** | **Outbound threshold** |
|----------|------------------------------------------------------------------------------------|-----------------|------------------|-----------------------|------------------------|
| 1        | Public information only, no login                                                  | 1               | 1 or 2           | 5                     | 4                      |
| 2        | Login required, or holds partner or personal data (DrayLink, Careers, Vendor Desk) | 2               | 2                | 5                     | 4                      |
| 3        | Payment or bank details                                                            | 2               | 3                | 5                     | 4                      |

#### 3. Going to blocking

3.1 Run the rule set in DetectionOnly for at least 14 days on real traffic, at the detection level for the tier.

3.2 Tune until no legitimate request in that period would reach the inbound threshold at the blocking level for the tier.

3.3 Then set the engine to On. Thresholds are not raised to get around false positives.

#### 4. Exclusions

4.1 Exclude no more than is needed to bring legitimate traffic below the threshold. A rule that fires on legitimate requests without taking any of them to the threshold stays as it is.

4.2 Where CRS has a setting for the matter in crs-setup.conf, such as allowed methods or request content types, change the setting. Add only the values the application uses.

4.3 Otherwise remove one rule ID from one named field on one path. A path may be a pattern where the path holds a record number, and one entry may cover several rule IDs for the same field and path.

4.4 Removing a rule ID from a field on all paths is allowed where that field carries the same kind of content, with the same false positive, on three or more paths.

4.5 Where a request has no field to name, such as a health monitor, limit the exclusion to the path and the source addresses together.

4.6 Not allowed: turning the engine off for a path, removing a rule from the whole site, removing rules by tag or by ID range, and exempting a user, a partner or the Information Security scanner (10.60.14.21).

4.7 Remove exclusions for pages or fields that no longer exist.

#### 5. Files and comments

5.1 Run-time exclusions (ctl) go in REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf. Start-up exclusions (SecRuleUpdateTargetById) go in RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf. CRS rule files are never edited.

5.2 Local rule IDs come from the block given to the application. DrayLink has 14200 to 14299. A retired ID is not used again.

5.3 Above each exclusion put its register reference, ticket, date and author, then a line or two on what the field holds and why the rule is wrong about it.

#### 6. Exclusion register

Each application keeps a register as an Excel workbook. Information Security approves from it, line by line. It has two sheets.

**Exclusions.** One row for each exclusion in the two files and each value changed from the CRS default in crs-setup.conf, with these columns:

| **Column**                 | **Content**                                                                                                                    |
|----------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Ref                        | EXC-DL-nnn for DrayLink, running on from the last one used                                                                     |
| CRS rule ID or setting     | All rule IDs the entry covers                                                                                                  |
| File and local ID          | Where the entry is                                                                                                             |
| Method and path            |                                                                                                                                |
| Field or source            | Field name, or source addresses                                                                                                |
| Why it is a false positive |                                                                                                                                |
| Legitimate requests        | Number in the detection period that hit the rule or rules at this place. For an entry carried forward, write "carried forward" |
| Example                    | unique_id of one such request                                                                                                  |
| What protects the field    | What the application does with the value                                                                                       |
| Ticket, added, review by   | Review no later than 12 months after the entry goes live                                                                       |
| InfoSec decision           | Left blank for Information Security                                                                                            |

**Left in place.** Everything else that fired in the period, grouped by source or by field: rule IDs, number of requests, highest score, and why no exclusion is needed.

#### 7. Approval

The register and the configuration files go to Information Security at least one full business day before the change window.

## crs-setup.conf

[Open the file](inputs/crs-setup.conf) · CONF file, 5 KB

```
# ------------------------------------------------------------------------
# OWASP CRS ver.4.10.0
# Copyright (c) 2006-2020 Trustwave and contributors. All rights reserved.
# Copyright (c) 2021-2025 CRS project. All rights reserved.
#
# The OWASP CRS is distributed under
# Apache Software License (ASL) version 2
# Please see the enclosed LICENSE file for full details.
# ------------------------------------------------------------------------
#
# /etc/httpd/modsecurity.d/crs/crs-setup.conf
# carweb-prx01 / carweb-prx02   DrayLink reverse proxies (RHEL 9, httpd 2.4,
# mod_security 2.9)
#
# 2026-11-12  jhenderson  initial copy from package, unused sections cut
# 2026-11-24  smontgomery detection PL to 2 for the pilot log run, WEB-3127
#

# -- [[ Mode of Operation: Anomaly Scoring ]] ----------------------------
SecDefaultAction "phase:1,log,auditlog,pass"
SecDefaultAction "phase:2,log,auditlog,pass"

# -- [[ Paranoia Level Initialization ]] ---------------------------------
#
# Rules at or below the blocking paranoia level count toward the blocking
# score. Rules above it, up to the detection paranoia level, are logged and
# scored but do not count toward blocking.
#
SecAction \
    "id:900000,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    tag:'OWASP_CRS',\
    ver:'OWASP_CRS/4.10.0',\
    setvar:tx.blocking_paranoia_level=1"

SecAction \
    "id:900001,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    tag:'OWASP_CRS',\
    ver:'OWASP_CRS/4.10.0',\
    setvar:tx.detection_paranoia_level=2"

# -- [[ Enforce Body Processor URLENCODED ]] -----------------------------
#
#SecAction \
#    "id:900010,\
#    phase:1,\
#    pass,\
#    t:none,\
#    nolog,\
#    tag:'OWASP_CRS',\
#    ver:'OWASP_CRS/4.10.0',\
#    setvar:tx.enforce_bodyproc_urlencoded=1"

# -- [[ Anomaly Scoring Mode Severity Levels ]] --------------------------
#
# Defaults: CRITICAL 5, ERROR 4, WARNING 3, NOTICE 2. Not changed here.
#
#SecAction \
#    "id:900100,\
#    phase:1,\
#    pass,\
#    t:none,\
#    nolog,\
#    tag:'OWASP_CRS',\
#    ver:'OWASP_CRS/4.10.0',\
#    setvar:tx.critical_anomaly_score=5,\
#    setvar:tx.error_anomaly_score=4,\
#    setvar:tx.warning_anomaly_score=3,\
#    setvar:tx.notice_anomaly_score=2"

# -- [[ Anomaly Scoring Mode Blocking Threshold Levels ]] ----------------
#
SecAction \
    "id:900110,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    tag:'OWASP_CRS',\
    ver:'OWASP_CRS/4.10.0',\
    setvar:tx.inbound_anomaly_score_threshold=5,\
    setvar:tx.outbound_anomaly_score_threshold=4"

# -- [[ Application Specific Rule Exclusions ]] --------------------------
# CRS 4 ships these as plugins. None installed.

# -- [[ Anomaly Score Reporting Level ]] ---------------------------------
# Scores are written to the access log from the vhost instead (id 90101).
#
SecAction \
    "id:900115,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    tag:'OWASP_CRS',\
    ver:'OWASP_CRS/4.10.0',\
    setvar:tx.reporting_level=0"

# -- [[ Early Anomaly Scoring Mode Blocking ]] ---------------------------
#
#SecAction \
#    "id:900120,\
#    phase:1,\
#    pass,\
#    t:none,\
#    nolog,\
#    tag:'OWASP_CRS',\
#    ver:'OWASP_CRS/4.10.0',\
#    setvar:tx.early_blocking=1"

# -- [[ HTTP Policy Settings ]] ------------------------------------------
#
# HTTP methods that a client is allowed to use.
# Default: GET HEAD POST OPTIONS
# Example: for RESTful APIs, add the following methods: PUT PATCH DELETE
# Uncomment this rule to change the default.
#
#SecAction \
#    "id:900200,\
#    phase:1,\
#    pass,\
#    t:none,\
#    nolog,\
#    tag:'OWASP_CRS',\
#    ver:'OWASP_CRS/4.10.0',\
#    setvar:'tx.allowed_methods=GET HEAD POST OPTIONS'"

# Content-Types that a client is allowed to send in a request.
# Default: |application/x-www-form-urlencoded| |multipart/form-data|
# |text/xml| |application/xml| |application/soap+xml| |application/json|
# Each value is lower case, wrapped in pipes and separated by a space.
# Uncomment this rule to change the default.
#
#SecAction \
#    "id:900220,\
#    phase:1,\
#    pass,\
#    t:none,\
#    nolog,\
#    tag:'OWASP_CRS',\
#    ver:'OWASP_CRS/4.10.0',\
#    setvar:'tx.allowed_request_content_type=|application/x-www-form-urlencoded| |multipart/form-data| |text/xml| |application/xml| |application/soap+xml| |application/json|'"

# Allowed HTTP versions.
# Default: HTTP/1.0 HTTP/1.1 HTTP/2 HTTP/2.0 HTTP/3 HTTP/3.0
# Uncomment this rule to change the default.
#
#SecAction \
#    "id:900230,\
#    phase:1,\
#    pass,\
#    t:none,\
#    nolog,\
#    tag:'OWASP_CRS',\
#    ver:'OWASP_CRS/4.10.0',\
#    setvar:'tx.allowed_http_versions=HTTP/1.0 HTTP/1.1 HTTP/2 HTTP/2.0 HTTP/3 HTTP/3.0'"

# -- [[ Easing In / Sampling Percentage ]] -------------------------------
#
#SecAction \
#    "id:900400,\
#    phase:1,\
#    pass,\
#    t:none,\
#    nolog,\
#    tag:'OWASP_CRS',\
#    ver:'OWASP_CRS/4.10.0',\
#    setvar:tx.sampling_percentage=100"

# -- [[ End of setup ]] --------------------------------------------------
SecAction \
    "id:900990,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    tag:'OWASP_CRS',\
    ver:'OWASP_CRS/4.10.0',\
    setvar:tx.crs_setup_version=4100"
```

## draylink.conf

[Open the file](inputs/draylink.conf) · CONF file, 3 KB

```
# /etc/httpd/conf.d/draylink.conf
# DrayLink carrier portal, carweb-prx01 / carweb-prx02
#
# 2026-11-12  jhenderson   first build
# 2026-11-24  smontgomery  WAF to detection for the pilot, log format, WEB-3127

# The F5 pair passes the client source address through. Health checks come from
# the F5 units themselves, 10.44.8.4 and 10.44.8.5.
LogFormat "%h %u [%{%Y-%m-%d %H:%M:%S}t.%{usec_frac}t] \"%r\" %>s %b \"%{Referer}i\" \"%{User-Agent}i\" \"%{Content-Type}i\" %{UNIQUE_ID}e %{ModSecAnomalyScoreInPLs}e" dlwaf

<VirtualHost 10.44.8.21:80>
    ServerName draylink.cabrillogateway.com
    Redirect permanent / https://draylink.cabrillogateway.com/
</VirtualHost>

<Proxy "balancer://draylink_app">
    BalancerMember "https://dl-app01.int.cabrillogateway.com:8443" route=app1
    BalancerMember "https://dl-app02.int.cabrillogateway.com:8443" route=app2
    BalancerMember "https://dl-app03.int.cabrillogateway.com:8443" route=app3
    ProxySet stickysession=DLROUTE
</Proxy>

<VirtualHost 10.44.8.21:443>
    ServerName draylink.cabrillogateway.com
    Protocols h2 http/1.1

    SSLEngine on
    SSLProtocol -all +TLSv1.2 +TLSv1.3
    SSLCertificateFile    /etc/pki/tls/certs/draylink.cabrillogateway.com.crt
    SSLCertificateKeyFile /etc/pki/tls/private/draylink.cabrillogateway.com.key
    Header always set Strict-Transport-Security "max-age=31536000"

    ErrorLog  /var/log/httpd/draylink_error.log
    CustomLog /var/log/httpd/draylink_access.log dlwaf

    # ---- WAF -----------------------------------------------------------
    # Body limits, audit log and the XML/JSON body processors are set in
    # /etc/httpd/conf.d/mod_security.conf, the same on every proxy.
    <IfModule security2_module>
        SecRuleEngine DetectionOnly

        Include /etc/httpd/modsecurity.d/crs/crs-setup.conf
        Include /etc/httpd/modsecurity.d/crs/rules/*.conf

        # inbound score per paranoia level, PL1-PL2-PL3-PL4, to access log
        SecAction \
            "id:90101,\
            phase:5,\
            pass,\
            t:none,\
            nolog,\
            setenv:ModSecAnomalyScoreInPLs=%{tx.inbound_anomaly_score_pl1}-%{tx.inbound_anomaly_score_pl2}-%{tx.inbound_anomaly_score_pl3}-%{tx.inbound_anomaly_score_pl4}"
    </IfModule>
    # ---------------------------------------------------------------------

    SSLProxyEngine on
    SSLProxyCACertificateFile /etc/pki/tls/certs/cgl-internal-ca.crt

    ProxyPreserveHost On
    ProxyPass        "/" "balancer://draylink_app/"
    ProxyPassReverse "/" "balancer://draylink_app/"
    RequestHeader set X-Forwarded-Proto "https"
</VirtualHost>
```

## draylink\_access\_flagged\_20261130-20261213.log

[Open the file](inputs/draylink_access_flagged_20261130-20261213.log) · log, 259 KB

```
10.44.8.4 - [2026-11-30 00:00:02.852888] "GET /healthz HTTP/1.1" 200 2 "-" "-" "-" zyu0Q0fOk48SaOySQEUUzugAAAA 3-2-0-0
10.44.8.5 - [2026-11-30 00:00:03.765095] "GET /healthz HTTP/1.1" 200 2 "-" "-" "-" g2qz6AjjKxTvmfoENUua7r3AAAA 3-2-0-0
192.0.2.201 - [2026-11-30 03:11:06.749972] "GET /.env HTTP/2.0" 404 4782 "-" "Mozilla/5.0 zgrab/0.x" "-" 8IHYXTfWeXlDVAUQgXbgxWSAAAB 5-0-0-0
192.0.2.201 - [2026-11-30 03:11:12.331001] "GET /.git/config HTTP/2.0" 404 8340 "-" "Mozilla/5.0 zgrab/0.x" "-" 9Nz415mEcmZRpU3HB6qKo9lAAAB 5-0-0-0
192.0.2.201 - [2026-11-30 03:11:20.018728] "GET /.aws/credentials HTTP/2.0" 404 2475 "-" "Mozilla/5.0 zgrab/0.x" "-" CE2SaEINk8t4EbYsA6YUOvRAAAA 5-0-0-0
192.0.2.201 - [2026-11-30 03:11:21.202523] "GET /backend/.env HTTP/2.0" 404 4250 "-" "Mozilla/5.0 zgrab/0.x" "-" v72vOk8DcSxuaavg1ADoioKAAAA 5-0-0-0
192.0.2.201 - [2026-11-30 03:11:24.293463] "GET /.htpasswd HTTP/2.0" 404 4456 "-" "Mozilla/5.0 zgrab/0.x" "-" 2G0pPmgJPfTlcLNmY74pigCAAAA 5-0-0-0
192.0.2.201 - [2026-11-30 03:11:25.835415] "GET /wp-config.php.bak HTTP/2.0" 404 7598 "-" "Mozilla/5.0 zgrab/0.x" "-" yOQkiUTQgmn9giCYMMkcH06AAAA 10-0-0-0
192.0.2.201 - [2026-11-30 03:11:34.580368] "GET /.ssh/id_rsa HTTP/2.0" 404 770 "-" "Mozilla/5.0 zgrab/0.x" "-" qUuSIGbqGcGubz4IVs1aJe4AAAE 5-0-0-0
192.0.2.201 - [2026-11-30 03:11:39.701281] "GET /api/.env HTTP/2.0" 404 1902 "-" "Mozilla/5.0 zgrab/0.x" "-" 9tJfBo8Qqou5lh5bk0inHVSAAAE 5-0-0-0
10.44.8.4 - [2026-11-30 06:00:02.103215] "GET /healthz HTTP/1.1" 200 2 "-" "-" "-" 6hfnMFPZKLjBQ0NT7ggPPLfAAAB 3-2-0-0
10.44.8.5 - [2026-11-30 06:00:03.755514] "GET /healthz HTTP/1.1" 200 2 "-" "-" "-" w1voz7IqbbTg01cMGbITwf9AAAB 3-2-0-0
198.51.100.231 edi-harborline [2026-11-30 06:08:53.273013] "POST /api/edi/inbound HTTP/1.1" 202 8178 "-" "BizTalk/10.0" "application/EDI-X12" 5a51kCvhQ7adRzem1vnOKMXAAAE 5-0-0-0
203.0.113.234 edi-vernoncold [2026-11-30 06:10:39.787512] "POST /api/edi/inbound HTTP/1.1" 202 2453 "-" "AS2Gateway/4.1" "application/EDI-X12" igpEKs1kIZKHAsUxpmHQBKhAAAA 5-0-0-0
198.51.100.233 edi-inlandexpress [2026-11-30 06:13:52.261892] "POST /api/edi/inbound HTTP/1.1" 202 632 "-" "Cleo-Harmony/5.8" "application/EDI-X12" XToIqUYMnKlJkN4T7tEjMSeAAAA 5-0-0-0
203.0.113.232 edi-sanpedrodray [2026-11-30 06:13:53.263675] "POST /api/edi/inbound HTTP/1.1" 202 4843 "-" "Cleo-Harmony/5.8" "application/EDI-X12" 6ZMnPY3CqSQfppavwAtj16dAAAA 5-0-0-0
198.51.100.161 c0283.disp2 [2026-11-30 06:16:36.733583] "POST /appointments/new HTTP/2.0" 302 715 "https://draylink.cabrillogateway.com/appointments/new" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0" "application/x-www-form-urlencoded" 7OggHYbb1W18zJohuEnLzm4AAAA 0-3-0-0
198.51.100.93 c0270.disp3 [2026-11-30 06:28:14.680215] "GET /reports/run?filter=hold%21%3DNONE+%7C%7C+exam%3DYES&cols=container%2Cstatus%2Clfd HTTP/2.0" 200 7344 "https://draylink.cabrillogateway.com/reports" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36" "-" HOj38byHeUv4PPRUKhoVNV2AAAB 0-10-0-0
198.51.100.160 c0131.disp1 [2026-11-30 06:54:27.519708] "POST /appointments/new HTTP/2.0" 302 8407 "https://draylink.cabrillogateway.com/appointments/new" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36" "application/x-www-form-urlencoded" C9NYJI4C9bhGPqukUPrV4bGAAAA 0-5-0-0
192.0.2.152 - [2026-11-30 07:03:19.151412] "GET /auth/callback?code=4IYm9qjivoH9Ma_t5yWJ1z7ltD99khMTFpuTomWnoR6&state=T_aJNU_JktNjzIlJ0LLUqOvCFeBJ_MHS&iss=https%3A%2F%2Fid.cabrillogateway.com%2Foauth2%2Fdefault HTTP/2.0" 302 2126 "https://id.cabrillogateway.com/" "DrayLinkDriver/3.4.1 (Android 14; okhttp/4.12.0)" "-" X0QWiPw7WPShURmIv9q3oF9AAAE 0-5-0-0
198.51.100.27 - [2026-11-30 07:09:22.862732] "GET /auth/callback?code=G3_6gCGPNNO4mMeQ6-XlwamyAFug19YoFXfLo3sYx4m&state=4pKZKBMhbRCUCi2BymM_caLEAhoTD-_G&iss=https%3A%2F%2Fid.cabrillogateway.com%2Foauth2%2Fdefault HTTP/2.0" 302 9019 "https://id.cabrillogateway.com/" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" "-" QBIXmqKO0C6HGnyMu2efUjJAAAE 0-5-0-0
192.0.2.38 - [2026-11-30 07:23:34.747137] "GET /auth/callback?code=NnggLnLCsZucuULJYiZNPopU1H7_Tu5snXsmOA3eD-k&state=RtklTRyBu9Mye9fWcEJMtynUgyPNNPfJ&iss=https%3A%2F%2Fid.cabrillogateway.com%2Foauth2%2Fdefault HTTP/2.0" 302 2160 "https://id.cabrillogateway.com/" "DrayLinkDriver/3.4.1 (Android 14; okhttp/4.12.0)" "-" t3C3RMZtGr9rPWWXpcpTsvqAAAE 0-5-0-0
192.0.2.37 c0102.drv56 [2026-11-30 07:26:36.613200] "PUT /api/v2/appointments/4478710 HTTP/2.0" 200 3786 "-" "DrayLinkDriver/3.4.1 (Android 14; okhttp/4.12.0)" "application/json" o5gsIUchDrQmEZS9umdGR5cAAAE 5-5-0-0
198.51.100.137 c0204.disp3 [2026-11-30 07:34:10.343177] "POST /dispatch/messages HTTP/2.0" 200 1826 "https://draylink.cabrillogateway.com/dispatch/messages" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" "application/x-www-form-urlencoded" BuiQdP2TRihY6SJpLWvySEcAAAE 0-5-0-0
198.51.100.140 c0160.disp2 [2026-11-30 07:47:57.103925] "POST /documents/upload HTTP/2.0" 201 4628 "https://draylink.cabrillogateway.com/documents" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" "multipart/form-data; boundary=----WebKitFormBoundaryXhxgmxh5yUxQqnQY" X3krNfwmIpKWK2GYCWcNMhzAAAE 5-5-0-0
198.51.100.137 c0204.disp2 [2026-11-30 07:50:29.768713] "POST /claims/new HTTP/2.0" 302 6176 "https://draylink.cabrillogateway.com/claims/new" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" "application/x-www-form-urlencoded" utFi7vDtYNAbntJZct5gVV0AAAE 0-5-0-0
198.51.100.211 c0188.api [2026-11-30 07:56:43.418104] "POST /api/v2/webhooks HTTP/2.0" 201 658 "-" "FreightLoom/2.8 (.NET 8.0)" "application/json" 1TmrziY2qaSaYvrWFRbwvfBAAAE 0-5-0-0
203.0.113.183 - [2026-11-30 08:01:54.174013] "GET /auth/callback?code=3cXRsmZZlctyhhVJZAcSA9qrGyBfH8O1kjQkLfudThM&state=N7Tivzn1GtWt7KNEy092aaMv3L7NP8jB&iss=https%3A%2F%2Fid.cabrillogateway.com%2Foauth2%2Fdefault HTTP/2.0" 302 389 "https://id.cabrillogateway.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36" "-" Sx7T16JBKvP9hd5TyGyBoLRAAAA 0-5-0-0
198.51.100.93 - [2026-11-30 08:41:49.656178] "GET /auth/callback?code=oK3VlW0lo6OOvWOdnZ_W3zARFCttu6JWVdDLdpTJ90i&state=s5t8lj1MJWyM14rTGJ9pSogefoRXCnb2&iss=https%3A%2F%2Fid.cabrillogateway.com%2Foauth2%2Fdefault HTTP/2.0" 302 3949 "https://id.cabrillogateway.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:145.0) Gecko/20100101 Firefox/145.0" "-" xONTttG8XRWj9k0oZBnVDoLAAAB 0-5-0-0
203.0.113.67 c0118.disp3 [2026-11-30 08:43:26.485927] "GET /reports/run?filter=weight%3E%3D44000+%26%26+size%3D40&cols=container%2Cstatus%2Clfd HTTP/2.0" 200 608 "https://draylink.cabrillogateway.com/reports" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" "-" LqvSOLecpuM3JrCOCp0EG9kAAAA 0-10-0-0
198.51.100.160 c0131.disp3 [2026-11-30 08:43:45.696172] "POST /claims/new HTTP/2.0" 302 7175 "https://draylink.cabrillogateway.com/claims/new" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" "application/x-www-form-urlencoded" 1XzRZ5XD2KSkgoGHiFDJCsZAAAA 0-5-0-0
203.0.113.79 - [2026-11-30 09:21:20.110269] "GET /auth/callback?code=Bc-RkYRLx_vsg0zkBXysfJMKj_Kqv-V5gmQp3LwORcW&state=tooiLjJlT4fdyf95_9yUPU0PYFaS3NfF&iss=https%3A%2F%2Fid.cabrillogateway.com%2Foauth2%2Fdefault HTTP/2.0" 302 5135 "https://id.cabrillogateway.com/" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" "-" eLPepSDTqmoFfo0sceUvgBNAAAA 0-5-0-0
203.0.113.182 c0102.disp1 [2026-11-30 09:54:37.819679] "POST /dispatch/messages HTTP/2.0" 200 4102 "https://draylink.cabrillogateway.com/dispatch/messages" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0" "application/x-www-form-urlencoded" a3TnR1BlqzLJ27YolFo9UD8AAAA 0-5-0-0
203.0.113.208 c0118.api [2026-11-30 10:06:41.217952] "POST /api/v2/appointments HTTP/2.0" 201 661 "-" "HaulPathSync/6.2" "application/json" mg878daz2R8VPnMLkHyahM8AAAB 0-5-0-0
198.51.100.36 c0219.disp1 [2026-11-30 10:09:34.675410] "GET /track/search?refs=BMOU2486613+%28PO+%234470760%29%3B+HLXU8593687+%28PO+%234400140%29%3B+MSKU5522364+%28PO+%234476942%29%3B+TGHU8854410+%28PO+%234441907%29%3B+YMLU6477587+%28PO+%234450379%29 HTTP/2.0" 200 2613 "https://draylink.cabrillogateway.com/dashboard" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0" "-" qjWgW7udgN4gEoZwjhhMkJtAAAE 0-3-0-0
203.0.113.208 c0118.api [2026-11-30 10:12:23.594937] "DELETE /api/v2/appointments/4477345 HTTP/2.0" 204 1281 "-" "HaulPathSync/6.2" "-" AT2zWkKXMUKFXgwlgElfOYhAAAB 5-0-0-0
10.20.31.44 jclark [2026-11-30 10:16:50.569351] "POST /admin/advisories/321 HTTP/2.0" 302 5036 "https://draylink.cabrillogateway.com/admin/advisories" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0" "application/x-www-form-urlencoded" GmhcprFMLkoRZE9CVPyn1fjAAAE 0-13-0-0
192.0.2.162 - [2026-11-30 10:34:01.246735] "GET /auth/callback?code=cGyMa9XNgrRKJwcAw8dBqMx1e5lR01rt57auRGXqZFQ&state=u8UVr5Y761KTwg_g4oQ3ik16HPIc-7Po&iss=https%3A%2F%2Fid.cabrillogateway.com%2Foauth2%2Fdefault HTTP/2.0" 302 4380 "https://id.cabrillogateway.com/" "DrayLinkDriver/3.4.1 (Android 14; okhttp/4.12.0)" "-" EMKcIb6ucNKFNX9urfR7OpLAAAA 0-5-0-0
192.0.2.182 - [2026-11-30 10:34:51.775867] "GET /auth/callback?code=gCfVu91o2JvUzjNTVVFrZxojnSvz6vsTWs-WBDa-kCx&state=pdnIsEi3BUuLUPmp3nHvcnT1_TZiT0tF&iss=https%3A%2F%2Fid.cabrillogateway.com%2Foauth2%2Fdefault HTTP/2.0" 302 3601 "https://id.cabrillogateway.com/" "DrayLinkDriver/3.4.1 (Android 14; okhttp/4.12.0)" "-" 6LULKvoKf3MUfS6YY4xtYN2AAAA 0-5-0-0
203.0.113.214 c0241.api [2026-11-30 10:38:08.159357] "POST /api/v2/appointments HTTP/2.0" 201 2218 "-" "python-httpx/0.27.2" "application/json" 8xKUsmHekol27l5BAzo5eLtAAAE 0-5-0-0
198.51.100.36 c0219.disp1 [2026-11-30 10:44:57.588826] "POST /appointments/new HTTP/2.0" 302 2477 "https://draylink.cabrillogateway.com/appointments/new" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0" "application/x-www-form-urlencoded" b5qXV691cpxLHACF5gSAY18AAAE 0-5-0-0
203.0.113.114 c0255.disp2 [2026-11-30 11:25:31.093020] "POST /appointments/new HTTP/2.0" 302 3269 "https://draylink.cabrillogateway.com/appointments/new" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" "application/x-www-form-urlencoded" hhqEQ7eEwy1bKRZxFfYP1THAAAA 0-3-0-0
203.0.113.182 - [2026-11-30 11:30:25.346810] "GET /auth/callback?code=I6yR-8tVg6NELFRde9AWtHmemccvo8AqCHLnUrwduX6&state=lSdwrDqbAdbavX0B18O-_MvMLmjBLp43&iss=https%3A%2F%2Fid.cabrillogateway.com%2Foauth2%2Fdefault HTTP/2.0" 302 8166 "https://id.cabrillogateway.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0" "-" QDDEpRg5ph3AC2im7ZwPpIrAAAB 0-5-0-0
10.44.8.4 - [2026-11-30 12:00:02.746170] "GET /healthz HTTP/1.1" 200 2 "-" "-" "-" GKsjmVK5QIhYy0Sh8v0ZmTdAAAE 3-2-0-0
10.44.8.5 - [2026-11-30 12:00:03.379793] "GET /healthz HTTP/1.1" 200 2 "-" "-" "-" TGqcT6k6VTboC0NWUqeAjLrAAAB 3-2-0-0

… (the rest is in the original file)
```

## draylink\_error\_waf\_20261130-20261213.log

[Open the file](inputs/draylink_error_waf_20261130-20261213.log) · log, 1.4 MB

```
[Mon Nov 30 00:00:02.852888 2026] [security2:error] [pid 3061:tid 2177] [client 10.44.8.4:55594] [client 10.44.8.4] ModSecurity: Warning. Pattern match "(?:^([\\d.]+|\\[[\\da-f:]+\\]|[\\da-f:]+)(:[\\d]+)?$)" at REQUEST_HEADERS:Host. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-920-PROTOCOL-ENFORCEMENT.conf"] [line "713"] [id "920350"] [msg "Host header is a numeric IP address"] [data "10.44.8.21"] [severity "WARNING"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-protocol"] [tag "paranoia-level/1"] [tag "OWASP_CRS"] [tag "capec/1000/210/272"] [tag "PCI/6.5.10"] [hostname "10.44.8.21"] [uri "/healthz"] [unique_id "zyu0Q0fOk48SaOySQEUUzugAAAA"]
[Mon Nov 30 00:00:02.853199 2026] [security2:error] [pid 3061:tid 2177] [client 10.44.8.4:55594] [client 10.44.8.4] ModSecurity: Warning. Operator EQ matched 0 at REQUEST_HEADERS. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-920-PROTOCOL-ENFORCEMENT.conf"] [line "1172"] [id "920320"] [msg "Missing User Agent Header"] [severity "NOTICE"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-protocol"] [tag "paranoia-level/2"] [tag "OWASP_CRS"] [tag "capec/1000/210/272"] [tag "PCI/6.5.10"] [hostname "10.44.8.21"] [uri "/healthz"] [unique_id "zyu0Q0fOk48SaOySQEUUzugAAAA"]
[Mon Nov 30 00:00:03.765095 2026] [security2:error] [pid 3055:tid 2201] [client 10.44.8.5:56694] [client 10.44.8.5] ModSecurity: Warning. Pattern match "(?:^([\\d.]+|\\[[\\da-f:]+\\]|[\\da-f:]+)(:[\\d]+)?$)" at REQUEST_HEADERS:Host. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-920-PROTOCOL-ENFORCEMENT.conf"] [line "713"] [id "920350"] [msg "Host header is a numeric IP address"] [data "10.44.8.21"] [severity "WARNING"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-protocol"] [tag "paranoia-level/1"] [tag "OWASP_CRS"] [tag "capec/1000/210/272"] [tag "PCI/6.5.10"] [hostname "10.44.8.21"] [uri "/healthz"] [unique_id "g2qz6AjjKxTvmfoENUua7r3AAAA"]
[Mon Nov 30 00:00:03.765234 2026] [security2:error] [pid 3055:tid 2201] [client 10.44.8.5:56694] [client 10.44.8.5] ModSecurity: Warning. Operator EQ matched 0 at REQUEST_HEADERS. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-920-PROTOCOL-ENFORCEMENT.conf"] [line "1172"] [id "920320"] [msg "Missing User Agent Header"] [severity "NOTICE"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-protocol"] [tag "paranoia-level/2"] [tag "OWASP_CRS"] [tag "capec/1000/210/272"] [tag "PCI/6.5.10"] [hostname "10.44.8.21"] [uri "/healthz"] [unique_id "g2qz6AjjKxTvmfoENUua7r3AAAA"]
[Mon Nov 30 03:11:06.749972 2026] [security2:error] [pid 2388:tid 2200] [client 192.0.2.201:42159] [client 192.0.2.201] ModSecurity: Warning. Matched phrase "/.env" at REQUEST_FILENAME. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-930-APPLICATION-ATTACK-LFI.conf"] [line "145"] [id "930130"] [msg "Restricted File Access Attempt"] [data "Matched Data: /.env found within REQUEST_FILENAME: /.env"] [severity "CRITICAL"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-lfi"] [tag "paranoia-level/1"] [tag "OWASP_CRS"] [tag "capec/1000/255/153/126"] [tag "PCI/6.5.4"] [hostname "draylink.cabrillogateway.com"] [uri "/.env"] [unique_id "8IHYXTfWeXlDVAUQgXbgxWSAAAB"]
[Mon Nov 30 03:11:06.750341 2026] [security2:error] [pid 2388:tid 2200] [client 192.0.2.201:42159] [client 192.0.2.201] ModSecurity: Warning. Operator GE matched 5 at TX:blocking_inbound_anomaly_score. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-949-BLOCKING-EVALUATION.conf"] [line "222"] [id "949110"] [msg "Inbound Anomaly Score Exceeded (Total Score: 5)"] [ver "OWASP_CRS/4.10.0"] [tag "modsecurity"] [tag "anomaly-evaluation"] [tag "OWASP_CRS"] [hostname "draylink.cabrillogateway.com"] [uri "/.env"] [unique_id "8IHYXTfWeXlDVAUQgXbgxWSAAAB"]
[Mon Nov 30 03:11:12.331001 2026] [security2:error] [pid 2388:tid 2129] [client 192.0.2.201:2081] [client 192.0.2.201] ModSecurity: Warning. Matched phrase "/.git/" at REQUEST_FILENAME. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-930-APPLICATION-ATTACK-LFI.conf"] [line "145"] [id "930130"] [msg "Restricted File Access Attempt"] [data "Matched Data: /.git/ found within REQUEST_FILENAME: /.git/config"] [severity "CRITICAL"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-lfi"] [tag "paranoia-level/1"] [tag "OWASP_CRS"] [tag "capec/1000/255/153/126"] [tag "PCI/6.5.4"] [hostname "draylink.cabrillogateway.com"] [uri "/.git/config"] [unique_id "9Nz415mEcmZRpU3HB6qKo9lAAAB"]
[Mon Nov 30 03:11:12.331297 2026] [security2:error] [pid 2388:tid 2129] [client 192.0.2.201:2081] [client 192.0.2.201] ModSecurity: Warning. Operator GE matched 5 at TX:blocking_inbound_anomaly_score. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-949-BLOCKING-EVALUATION.conf"] [line "222"] [id "949110"] [msg "Inbound Anomaly Score Exceeded (Total Score: 5)"] [ver "OWASP_CRS/4.10.0"] [tag "modsecurity"] [tag "anomaly-evaluation"] [tag "OWASP_CRS"] [hostname "draylink.cabrillogateway.com"] [uri "/.git/config"] [unique_id "9Nz415mEcmZRpU3HB6qKo9lAAAB"]
[Mon Nov 30 03:11:20.018728 2026] [security2:error] [pid 2114:tid 2233] [client 192.0.2.201:39130] [client 192.0.2.201] ModSecurity: Warning. Matched phrase "/.aws/" at REQUEST_FILENAME. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-930-APPLICATION-ATTACK-LFI.conf"] [line "145"] [id "930130"] [msg "Restricted File Access Attempt"] [data "Matched Data: /.aws/ found within REQUEST_FILENAME: /.aws/credentials"] [severity "CRITICAL"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-lfi"] [tag "paranoia-level/1"] [tag "OWASP_CRS"] [tag "capec/1000/255/153/126"] [tag "PCI/6.5.4"] [hostname "draylink.cabrillogateway.com"] [uri "/.aws/credentials"] [unique_id "CE2SaEINk8t4EbYsA6YUOvRAAAA"]
[Mon Nov 30 03:11:20.019201 2026] [security2:error] [pid 2114:tid 2233] [client 192.0.2.201:39130] [client 192.0.2.201] ModSecurity: Warning. Operator GE matched 5 at TX:blocking_inbound_anomaly_score. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-949-BLOCKING-EVALUATION.conf"] [line "222"] [id "949110"] [msg "Inbound Anomaly Score Exceeded (Total Score: 5)"] [ver "OWASP_CRS/4.10.0"] [tag "modsecurity"] [tag "anomaly-evaluation"] [tag "OWASP_CRS"] [hostname "draylink.cabrillogateway.com"] [uri "/.aws/credentials"] [unique_id "CE2SaEINk8t4EbYsA6YUOvRAAAA"]
[Mon Nov 30 03:11:21.202523 2026] [security2:error] [pid 2388:tid 2180] [client 192.0.2.201:31088] [client 192.0.2.201] ModSecurity: Warning. Matched phrase "/.env" at REQUEST_FILENAME. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-930-APPLICATION-ATTACK-LFI.conf"] [line "145"] [id "930130"] [msg "Restricted File Access Attempt"] [data "Matched Data: /.env found within REQUEST_FILENAME: /backend/.env"] [severity "CRITICAL"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-lfi"] [tag "paranoia-level/1"] [tag "OWASP_CRS"] [tag "capec/1000/255/153/126"] [tag "PCI/6.5.4"] [hostname "draylink.cabrillogateway.com"] [uri "/backend/.env"] [unique_id "v72vOk8DcSxuaavg1ADoioKAAAA"]
[Mon Nov 30 03:11:21.202940 2026] [security2:error] [pid 2388:tid 2180] [client 192.0.2.201:31088] [client 192.0.2.201] ModSecurity: Warning. Operator GE matched 5 at TX:blocking_inbound_anomaly_score. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-949-BLOCKING-EVALUATION.conf"] [line "222"] [id "949110"] [msg "Inbound Anomaly Score Exceeded (Total Score: 5)"] [ver "OWASP_CRS/4.10.0"] [tag "modsecurity"] [tag "anomaly-evaluation"] [tag "OWASP_CRS"] [hostname "draylink.cabrillogateway.com"] [uri "/backend/.env"] [unique_id "v72vOk8DcSxuaavg1ADoioKAAAA"]
[Mon Nov 30 03:11:24.293463 2026] [security2:error] [pid 2119:tid 2126] [client 192.0.2.201:11371] [client 192.0.2.201] ModSecurity: Warning. Matched phrase "/.htpasswd" at REQUEST_FILENAME. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-930-APPLICATION-ATTACK-LFI.conf"] [line "145"] [id "930130"] [msg "Restricted File Access Attempt"] [data "Matched Data: /.htpasswd found within REQUEST_FILENAME: /.htpasswd"] [severity "CRITICAL"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-lfi"] [tag "paranoia-level/1"] [tag "OWASP_CRS"] [tag "capec/1000/255/153/126"] [tag "PCI/6.5.4"] [hostname "draylink.cabrillogateway.com"] [uri "/.htpasswd"] [unique_id "2G0pPmgJPfTlcLNmY74pigCAAAA"]
[Mon Nov 30 03:11:24.294074 2026] [security2:error] [pid 2119:tid 2126] [client 192.0.2.201:11371] [client 192.0.2.201] ModSecurity: Warning. Operator GE matched 5 at TX:blocking_inbound_anomaly_score. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-949-BLOCKING-EVALUATION.conf"] [line "222"] [id "949110"] [msg "Inbound Anomaly Score Exceeded (Total Score: 5)"] [ver "OWASP_CRS/4.10.0"] [tag "modsecurity"] [tag "anomaly-evaluation"] [tag "OWASP_CRS"] [hostname "draylink.cabrillogateway.com"] [uri "/.htpasswd"] [unique_id "2G0pPmgJPfTlcLNmY74pigCAAAA"]
[Mon Nov 30 03:11:25.835415 2026] [security2:error] [pid 3055:tid 2154] [client 192.0.2.201:54819] [client 192.0.2.201] ModSecurity: Warning. String match within ".asa/ .asax/ .ascx/ .backup/ .bak/ .bat/ .cdx/ .cer/ .cfg/ .cmd/ .com/ .config/ .conf/ .cs/ .csproj/ .csr/ .dat/ .db/ .dbf/ .dll/ .dos/ .htr/ .htw/ .ida/ .idc/ .idq/ .inc/ .ini/ .key/ .licx/ .lnk/ .log/ .mdb/ .old/ .pass/ .pdb/ .pol/ .printer/ .pwd/ .rdb/ .resources/ .resx/ .sql/ .swp/ ..." at TX:extension. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-920-PROTOCOL-ENFORCEMENT.conf"] [line "1050"] [id "920440"] [msg "URL file extension is restricted by policy"] [data ".bak"] [severity "CRITICAL"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-protocol"] [tag "paranoia-level/1"] [tag "OWASP_CRS"] [tag "capec/1000/210/272"] [tag "PCI/6.5.10"] [hostname "draylink.cabrillogateway.com"] [uri "/wp-config.php.bak"] [unique_id "yOQkiUTQgmn9giCYMMkcH06AAAA"]
[Mon Nov 30 03:11:25.835656 2026] [security2:error] [pid 3055:tid 2154] [client 192.0.2.201:54819] [client 192.0.2.201] ModSecurity: Warning. Matched phrase "wp-config." at REQUEST_FILENAME. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-930-APPLICATION-ATTACK-LFI.conf"] [line "145"] [id "930130"] [msg "Restricted File Access Attempt"] [data "Matched Data: wp-config. found within REQUEST_FILENAME: /wp-config.php.bak"] [severity "CRITICAL"] [ver "OWASP_CRS/4.10.0"] [tag "application-multi"] [tag "language-multi"] [tag "platform-multi"] [tag "attack-lfi"] [tag "paranoia-level/1"] [tag "OWASP_CRS"] [tag "capec/1000/255/153/126"] [tag "PCI/6.5.4"] [hostname "draylink.cabrillogateway.com"] [uri "/wp-config.php.bak"] [unique_id "yOQkiUTQgmn9giCYMMkcH06AAAA"]
[Mon Nov 30 03:11:25.836169 2026] [security2:error] [pid 3055:tid 2154] [client 192.0.2.201:54819] [client 192.0.2.201] ModSecurity: Warning. Operator GE matched 5 at TX:blocking_inbound_anomaly_score. [file "/etc/httpd/modsecurity.d/crs/rules/REQUEST-949-BLOCKING-EVALUATION.conf"] [line "222"] [id "949110"] [msg "Inbound Anomaly Score Exceeded (Total Score: 10)"] [ver "OWASP_CRS/4.10.0"] [tag "modsecurity"] [tag "anomaly-evaluation"] [tag "OWASP_CRS"] [hostname "draylink.cabrillogateway.com"] [uri "/wp-config.php.bak"] [unique_id "yOQkiUTQgmn9giCYMMkcH06AAAA"]

… (the rest is in the original file)
```
