# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## crs-setup.conf

[Open the file](output/crs-setup.conf) · CONF file, 6 KB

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
# 2026-12-14  wmendez     blocking PL to 2, PUT and DELETE allowed, EDI X12
#                         content type allowed, register references added,
#                         WEB-3127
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
# EXC-DL-017  WEB-3127  2026-12-14  wmendez
# Blocking level 2. SEC-STD-031 section 2, tier 2. CRS default is 1.
SecAction \
    "id:900000,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    tag:'OWASP_CRS',\
    ver:'OWASP_CRS/4.10.0',\
    setvar:tx.blocking_paranoia_level=2"

# EXC-DL-018  WEB-3127  2026-12-14  wmendez
# Detection level 2, unchanged since 2026-11-24. SEC-STD-031 section 2,
# tier 2. CRS default is 1.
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
# EXC-DL-019  WEB-3127  2026-12-14  wmendez
# Reporting level 0, unchanged since 2026-11-12. CRS default is 4. It only
# controls the CRS summary line in the error log, not scoring or blocking.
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
#
# EXC-DL-014  WEB-3127  2026-12-14  wmendez
# PUT added. The driver app and the carrier TMS change a booking with
# PUT /api/v2/appointments/{id}.
#
# EXC-DL-015  WEB-3127  2026-12-14  wmendez
# DELETE added. The carrier TMS cancels a booking with
# DELETE /api/v2/appointments/{id} and removes a callback with
# DELETE /api/v2/webhooks/{id}.
#
# No endpoint uses PATCH, so it stays blocked.
SecAction \
    "id:900200,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    tag:'OWASP_CRS',\
    ver:'OWASP_CRS/4.10.0',\
    setvar:'tx.allowed_methods=GET HEAD POST OPTIONS PUT DELETE'"

# Content-Types that a client is allowed to send in a request.
# Default: |application/x-www-form-urlencoded| |multipart/form-data|
# |text/xml| |application/xml| |application/soap+xml| |application/json|
# Each value is lower case, wrapped in pipes and separated by a space.
#
# EXC-DL-016  WEB-3127  2026-12-14  wmendez
# application/edi-x12 added. The EDI partners post X12 204, 214 and 301 to
# /api/edi/inbound with Content-Type application/EDI-X12.
SecAction \
    "id:900220,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    tag:'OWASP_CRS',\
    ver:'OWASP_CRS/4.10.0',\
    setvar:'tx.allowed_request_content_type=|application/x-www-form-urlencoded| |multipart/form-data| |text/xml| |application/xml| |application/soap+xml| |application/json| |application/edi-x12|'"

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

[Open the file](output/draylink.conf) · CONF file, 3 KB

```
# /etc/httpd/conf.d/draylink.conf
# DrayLink carrier portal, carweb-prx01 / carweb-prx02
#
# 2026-11-12  jhenderson   first build
# 2026-11-24  smontgomery  WAF to detection for the pilot, log format, WEB-3127
# 2026-12-14  wmendez      WAF to blocking, WEB-3127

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
        SecRuleEngine On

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

## DrayLink\_WAF\_exclusion\_register.xlsx

[Open the file](output/DrayLink_WAF_exclusion_register.xlsx) · Excel workbook, 13 KB

**Sheet: Exclusions**

| DrayLink WAF exclusion register |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Detection period: November 30 to December 13, 2026, blocking score at paranoia level 2, inbound threshold 5. |   |   |   |   |   |   |   |   |   |   |
| Ref | CRS rule ID or setting | File and local ID | Method and path | Field or source | Why it is a false positive | Legitimate requests | Example | What protects the field | Ticket, added, review by | InfoSec decision |
| EXC-DL-001 | 942440 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14200 | /track/search. Seen on GET. | refs | Dispatchers paste PO and seal numbers with a # in front. 942440 reads # followed by a space later on as a SQL comment. The entry was already in the file during the pilot, so no legitimate hit is in the log. The six searches there with this pattern show no 942440 hit, and the example is one of them. … | carried forward | qjWgW7udgN4gEoZwjhhMkJtAAAE | The value is split on ; and each item is matched to a pattern. Queries use bound values. | WEB-2981<br>Added 2026-09-22<br>Review by 2027-09-22 |   |
| EXC-DL-002 | 920320 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14202 | /healthz. Seen on GET. | 10.44.8.4 and 10.44.8.5 only (path and source must both match) | The F5 health monitor sends no User-Agent by design. 920320 (2 points) and 920350 (3 points) together make 5, so every check would be blocked. Removing 920320 alone leaves 3. The count is from the thinned log, one check every six hours per unit. The real rate is one every 5 seconds per unit. | 112 | zyu0Q0fOk48SaOySQEUUzugAAAA | No input is read. The page only returns OK. The two addresses are our own F5 units. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-003 | 931130 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14203 | /auth/callback. Seen on GET. | iss | The issuer URL our identity provider returns with every sign-in. It is always https://id.cabrillogateway.com/oauth2/default. 931130 reads a URL on another host as remote file inclusion, so every sign-in would be blocked. | 246 | X0QWiPw7WPShURmIv9q3oF9AAAE | Compared as a string with the configured issuer. Never fetched. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-004 | 942440 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14204 | /auth/callback. Seen on GET. | code | A random one-time code whose alphabet includes the hyphen. When two hyphens fall together, with a third later on, 942440 reads a SQL comment. | 4 | SxlXh6rwhxOsmk0RI3dNlT9AAAB | Swapped once for a token. Not stored or shown. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-005 | 942440 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14205 | /auth/callback. Seen on GET. | state | Our own random anti-forgery value, in the same alphabet as code and with the same double hyphen. | 3 | SYYKfVVssGbk6CIUtujodRgAAAA | Must equal the value held in the session. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-006 | 942120, 942131 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14206 | /reports/run. Seen on GET. | filter | Our own filter syntax, such as hold!=NONE \|\| exam=YES. 942120 reads the operators as SQL operators and 942131 reads a comparison as a boolean SQL attack. Each rule alone reaches 5. By rule: 942120 on 39, 942131 on 39. | 39 | HOj38byHeUv4PPRUKhoVNV2AAAB | Read by our own parser. Field names come from a fixed list and values are bound. Anything else returns 400. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-007 | 942120, 942131 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14207 | /reports/saved. Seen on POST. | filter | The same filter syntax, sent when a user saves a report. The field is on two paths, short of the three that section 4.4 asks for, so each path has its own entry. By rule: 942120 on 9, 942131 on 9. | 9 | hVMK38ClbCIa5JWaDoPW3AGAAAA | Read by our own parser. Field names come from a fixed list and values are bound. Anything else returns 400. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-008 | 942440, 942131 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14208 | /dispatch/messages. Seen on POST. | message | Chat text. 942440 reads "#23 at pier" and " -- " as SQL comments. 942131 reads an arrow such as "row C &gt; lot 4" as a boolean SQL attack. Each rule alone reaches 5. By rule: 942440 on 35, 942131 on 12. | 47 | BuiQdP2TRihY6SJpLWvySEcAAAE | Queries use bound values. The text is HTML-encoded when shown. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-009 | 942131 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14209 | /claims/new. Seen on POST. | notes | A reefer reading such as "temp &gt; 39F" is read as a boolean SQL attack. Seen on this path only, so it is not extended to the other notes fields. | 5 | BPjWRnqmusMXzz9A6YqF9reAAAB | Queries use bound values. The text is HTML-encoded when shown. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-010 | 920120, 920121 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14210 | /documents/upload. Seen on POST. | document | File names with an apostrophe, such as "Carrier's COI.pdf". Both rules read it as an attempt to break the multipart header. Each rule alone reaches 5. By rule: 920120 on 23, 920121 on 23. | 23 | X3krNfwmIpKWK2GYCWcNMhzAAAE | Stored under a generated UUID. The original name is only a label, bound in queries and HTML-encoded when shown. Content type is checked by signature, then the file is virus scanned. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-011 | 941100, 941150, 941160, 941320, 942131, 942440 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14211 | /admin/advisories/{id}, number only. Seen on POST. | body\_html | HTML from the rich text editor. The 941 rules fire on ordinary tags, links and style attributes, 942131 on the &gt; that closes a tag, and 942440 on a color code such as #c0392b. Each rule alone reaches 5, so all six have to go. 942430 stays. By rule: 941100 on 11, 941150 on 11, 941160 on 11, … | 17 | FXsyn8fsQPdC392qCsexyBdAAAA | Cleaned on save by OWASP Java HTML Sanitizer with an allow list: no script, no event attributes, https and mailto links only. The path needs a session with the advisory-editor role. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-012 | 931130 | REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf, 14212 | /api/v2/webhooks. Seen on POST. | callback\_url | The address on the carrier TMS that we post status to. It is always on another host, which 931130 reads as remote file inclusion. | 7 | 1TmrziY2qaSaYvrWFRbwvfBAAAE | https only. The host must be on the list approved by the integration desk. Calls leave through the egress proxy, which refuses internal addresses. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-013 | 942410, 942440 | RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf, SecRuleUpdateTargetById (carries no local ID) | All paths (section 4.4). The field is on POST /appointments/new, POST /claims/new, POST /api/v2/appointments and PUT /api/v2/appointments/{id}. | notes | Plain-text notes. 942440 reads "PO #4437450" and " -- " as SQL comments. 942410 reads "date (12/20)" and "max (44,348 lb)" as SQL functions. Both misread it on all four paths. By rule: 942440 on 103 (28, 26, 18, 31 in the order of the paths listed), 942410 on 57 (21, 10, 15, 11). | 152 | 7iD4UZjot2eQ4ttw7dbv3t6AAAA | Same column type and same component everywhere. Queries use bound values. The text is HTML-encoded when shown. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-014 | tx.allowed\_methods: PUT added (rule 911100) | crs-setup.conf, 900200 | PUT /api/v2/appointments/{id}. The setting itself is site-wide. | Request method | The API uses PUT to change a booking. The CRS default allows GET, HEAD, POST and OPTIONS only, so 911100 scores 5 on every such call. | 96 | o5gsIUchDrQmEZS9umdGR5cAAAE | OAuth bearer token. The application accepts the method only on the endpoints listed. PATCH is not used and stays blocked. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-015 | tx.allowed\_methods: DELETE added (rule 911100) | crs-setup.conf, 900200 | DELETE /api/v2/appointments/{id} and DELETE /api/v2/webhooks/{id}. The setting itself is site-wide. | Request method | The API uses DELETE to cancel a booking (31 requests) and to remove a callback (2). Not in the CRS default, so 911100 scores 5 on every such call. | 33 | AT2zWkKXMUKFXgwlgElfOYhAAAB | OAuth bearer token. The application accepts the method only on the endpoints listed. PATCH is not used and stays blocked. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-016 | tx.allowed\_request\_content\_type: application/edi-x12 added (rule 920420) | crs-setup.conf, 900220 | POST /api/edi/inbound. The setting itself is site-wide. | Content-Type header | The EDI partners send X12 204, 214 and 301 as application/EDI-X12. It is not in the CRS default list, so 920420 scores 5 on every file. All four partners: edi-harborline 27, edi-inlandexpress 28, edi-sanpedrodray 29, edi-vernoncold 23. | 107 | 5a51kCvhQ7adRzem1vnOKMXAAAE | Basic authentication with a service account for each partner. No other endpoint takes this type. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-017 | tx.blocking\_paranoia\_level: 1 to 2 | crs-setup.conf, 900000 | All | Whole site | Not a false positive. CRS default is 1. Section 2 requires 2 for tier 2. | Not applicable | Not applicable | Not applicable. This makes the rule set stricter. | WEB-3127<br>Added 2026-12-14<br>Review by 2027-12-17 |   |
| EXC-DL-018 | tx.detection\_paranoia\_level: 2 | crs-setup.conf, 900001 | All | Whole site | Not a false positive. CRS default is 1. Section 2 requires 2 for tier 2. In place since 2026-11-24. | Not applicable | Not applicable | Not applicable. This makes the rule set stricter. | WEB-3127<br>Added 2026-11-24<br>Review by 2027-11-24 |   |
| EXC-DL-019 | tx.reporting\_level: 0 | crs-setup.conf, 900115 | All | Whole site | Not a false positive. CRS default is 4. At 0 CRS does not write its summary line to the error log, because the vhost writes the scores to the access log. Scoring and blocking are not affected. In place since 2026-11-12. | Not applicable | Not applicable | Not applicable. Every rule hit is still logged. | WEB-3127<br>Added 2026-11-12<br>Review by 2027-11-12 |   |

**Sheet: Left in place**

| DrayLink WAF, left in place |   |   |   |   |   |
|---|---|---|---|---|---|
| Detection period: November 30 to December 13, 2026, blocking score at paranoia level 2, inbound threshold 5. |   |   |   |   |   |
| Source or field | Rule IDs | Requests | Highest score in the log | Highest score after tuning | Why no exclusion is needed |
| F5 health monitor, 10.44.8.4 and 10.44.8.5, GET /healthz | 920350 | 112 | 5 | 3 | Host is the proxy address, as the monitor is set up. With 920320 gone (EXC-DL-002) the request stays at 3. Count is from the thinned log. |
| refs on GET /track/search | 942430 | 6 | 3 | 3 | Pasted lists with many # ( ) and ; characters. Scores 3 and nothing else fires on these requests. |
| filter on GET /reports/run and POST /reports/saved | 942430 | 10 | 13 | 3 | Longer filters have many operators (/reports/run 9, /reports/saved 1). With 942120 and 942131 gone (EXC-DL-006, 007) the request stays at 3. |
| notes on POST /appointments/new and POST /api/v2/appointments | 942430 | 10 | 3 | 3 | Dual-move notes with many punctuation marks (/api/v2/appointments 1, /appointments/new 9). Scores 3 and nothing else fires on these requests. |
| body\_html on POST /admin/advisories/{id} | 942430 | 17 | 33 | 3 | HTML has many special characters. With the six rules in EXC-DL-011 gone the request stays at 3. |
| Hostile, 192.0.2.201 | 920440, 930130 | 8 | 10 | 10 | Probe for secret and backup files, user agent zgrab, November 30. All requests are still blocked. Lowest score after tuning is 5. |
| Hostile, 192.0.2.118 | 913100, 942100, 942130, 942190, 942410, 942430, 942440 | 12 | 28 | 28 | SQL injection with sqlmap on filter and refs, December 2. All requests are still blocked. Lowest score after tuning is 10. |
| Hostile, 192.0.2.77 | 920440, 930130 | 8 | 10 | 10 | Probe for secret and backup files, December 4. All requests are still blocked. Lowest score after tuning is 5. |
| Hostile, 192.0.2.164 | 930110, 930120, 931130, 932160, 941100, 941110, 941320, 942131, 944150 | 7 | 20 | 20 | Path traversal, script injection, Log4j and open redirect attempts, December 5. All requests are still blocked. Lowest score after tuning is 5. |
| Hostile, 198.51.100.7 | 942100, 942130, 942190, 942410, 942430, 942440 | 8 | 23 | 23 | SQL injection by hand on filter and claim notes, with an ordinary browser user agent, December 8. No login. All requests are still blocked. Lowest score after tuning is 10. |
| Hostile, 203.0.113.6 | 920440, 930130 | 8 | 10 | 10 | Probe for secret and backup files, December 9. All requests are still blocked. Lowest score after tuning is 5. |
| Hostile, 203.0.113.9 | 930110, 930120, 931130, 932160, 941100, 941110, 941320, 942131, 944150 | 7 | 20 | 20 | Path traversal, script injection, Log4j and open redirect attempts, December 11. All requests are still blocked. Lowest score after tuning is 5. |
| Hostile, 192.0.2.143 | 920440, 930130 | 8 | 10 | 10 | Probe for secret and backup files, December 12. All requests are still blocked. Lowest score after tuning is 5. |
| Information Security scanner, 10.60.14.21 | 913100, 920440, 930110, 930120, 930130, 931130, 932160, 941100, 941110, 941320, 942100, 942130, 942131, 942190, 942410, 942430, 942440, 944150 | 33 | 28 | 28 | Information Security scanner, user agent Nessus, December 13. Section 4.6 does not allow an exemption, so its attack requests will get 403 from now on. Lowest score after tuning is 10. |
| Scoring rule, all sources | 949110 | 367 | 33 | 28 | Not a detection. CRS logs it when the blocking score reaches the threshold. In the pilot the blocking level was 1, so it counted level 1 rules only: 97 hostile or scanner requests and 270 legitimate ones. After tuning none of the legitimate ones reach 5. |

## REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf

[Open the file](output/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf) · CONF file, 6 KB

```
# ------------------------------------------------------------------------
# /etc/httpd/modsecurity.d/crs/rules/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf
#
# Run-time exclusions. Read before the CRS rules, so this is where ctl:
# actions go.
#
# carweb-prx01 / carweb-prx02   DrayLink
# Carried over from carweb-stg01 on 2026-11-12.
# 2026-12-14  wmendez  tuned from the pilot logs, 2026-11-30 to 2026-12-13,
#                      WEB-3127
#
# Local rule IDs: 14200-14299. Next free: 14213.
# Retired, do not use again:
#   14201  /tms-legacy/ engine off. Removed 2026-12-14, WEB-3127. The pages
#          left the application in build 3.9.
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

# EXC-DL-002  WEB-3127  2026-12-14  wmendez
# F5 health monitor. It sends a Host header with the proxy address and no
# User-Agent. 920350 (3) and 920320 (2) together reach the threshold of 5.
# Only 920320 is removed. 920350 stays and leaves the monitor at 3.
SecRule REQUEST_FILENAME "@streq /healthz" \
    "id:14202,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    chain"
    SecRule REMOTE_ADDR "@ipMatch 10.44.8.4,10.44.8.5" \
        "t:none,\
        ctl:ruleRemoveById=920320"

# EXC-DL-003  WEB-3127  2026-12-14  wmendez
# iss holds the issuer URL that our identity provider returns with every
# sign-in. 931130 reads any URL on a host other than our own as remote file
# inclusion. The application compares it as a string and never fetches it.
SecRule REQUEST_FILENAME "@streq /auth/callback" \
    "id:14203,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=931130;ARGS:iss"

# EXC-DL-004  WEB-3127  2026-12-14  wmendez
# code holds the one-time sign-in code, 43 random base64url characters. The
# alphabet includes the hyphen, so now and then a code has two in a row, which
# 942440 reads as a SQL comment.
SecRule REQUEST_FILENAME "@streq /auth/callback" \
    "id:14204,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=942440;ARGS:code"

# EXC-DL-005  WEB-3127  2026-12-14  wmendez
# state holds our own anti-forgery value, 32 random base64url characters. Same
# double hyphen as in code, same wrong reading by 942440.
SecRule REQUEST_FILENAME "@streq /auth/callback" \
    "id:14205,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=942440;ARGS:state"

# EXC-DL-006  WEB-3127  2026-12-14  wmendez
# filter holds a report filter in our own syntax, such as
# lfd<=2026-12-15 && hold!=NONE. 942120 reads != && || >= as SQL operators and
# 942131 reads the comparisons as a boolean SQL attack.
SecRule REQUEST_FILENAME "@streq /reports/run" \
    "id:14206,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=942120;ARGS:filter,\
    ctl:ruleRemoveTargetById=942131;ARGS:filter"

# EXC-DL-007  WEB-3127  2026-12-14  wmendez
# The same filter syntax, posted when a user saves a report. Same two rules,
# same reason. Two paths only, so each path has its own entry.
SecRule REQUEST_FILENAME "@streq /reports/saved" \
    "id:14207,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=942120;ARGS:filter,\
    ctl:ruleRemoveTargetById=942131;ARGS:filter"

# EXC-DL-008  WEB-3127  2026-12-14  wmendez
# message holds a chat line between dispatch and the gate desk. 942440 reads
# "#23 at pier" and " -- " as SQL comments. 942131 reads an arrow such as
# "row C > lot 4" as a boolean SQL attack.
SecRule REQUEST_FILENAME "@streq /dispatch/messages" \
    "id:14208,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=942440;ARGS:message,\
    ctl:ruleRemoveTargetById=942131;ARGS:message"

# EXC-DL-009  WEB-3127  2026-12-14  wmendez
# notes on a claim holds the dispatcher's description. 942131 reads a reefer
# reading such as "temp > 39F" as a boolean SQL attack. Seen on claims only.
# The rules that misread notes on every path are in EXC-DL-013, in
# RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf.
SecRule REQUEST_FILENAME "@streq /claims/new" \
    "id:14209,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=942131;ARGS:notes"

# EXC-DL-010  WEB-3127  2026-12-14  wmendez
# document holds the uploaded file and its original name. 920120 and 920121
# read the apostrophe in a name such as "Carrier's COI.pdf" as an attempt to
# break the multipart header.
SecRule REQUEST_FILENAME "@streq /documents/upload" \
    "id:14210,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=920120;FILES:document,\
    ctl:ruleRemoveTargetById=920121;FILES:document"

# EXC-DL-011  WEB-3127  2026-12-14  wmendez
# body_html holds the advisory text from the rich text editor. It is HTML by
# design, so the HTML and script rules fire on ordinary tags, links and style
# attributes, 942131 on the > that closes a tag, and 942440 on a color code.
# 942430 also fires but adds only 3, so it stays.
SecRule REQUEST_FILENAME "@rx ^/admin/advisories/[0-9]+$" \
    "id:14211,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=941100;ARGS:body_html,\
    ctl:ruleRemoveTargetById=941150;ARGS:body_html,\
    ctl:ruleRemoveTargetById=941160;ARGS:body_html,\
    ctl:ruleRemoveTargetById=941320;ARGS:body_html,\
    ctl:ruleRemoveTargetById=942131;ARGS:body_html,\
    ctl:ruleRemoveTargetById=942440;ARGS:body_html"

# EXC-DL-012  WEB-3127  2026-12-14  wmendez
# callback_url holds the address on the carrier TMS that we post status to. It
# is always on another host, which 931130 reads as remote file inclusion.
SecRule REQUEST_FILENAME "@streq /api/v2/webhooks" \
    "id:14212,\
    phase:1,\
    pass,\
    t:none,\
    nolog,\
    ctl:ruleRemoveTargetById=931130;ARGS:callback_url"
```

## RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf

[Open the file](output/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf) · CONF file, 1 KB

```
# ------------------------------------------------------------------------
# /etc/httpd/modsecurity.d/crs/rules/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf
#
# Start-up exclusions. Read after the CRS rules, so this is where
# SecRuleUpdateTargetById goes.
#
# carweb-prx01 / carweb-prx02   DrayLink
# Carried over from carweb-stg01 on 2026-11-12.
# 2026-12-14  wmendez  comment_html entry removed, the old TMS bridge pages
#                      left the application in build 3.9. notes added.
#                      WEB-3127
# ------------------------------------------------------------------------

# EXC-DL-013  WEB-3127  2026-12-14  wmendez
# notes holds a plain-text note from a dispatcher, driver or carrier TMS. It is
# the same field on /appointments/new, /claims/new, /api/v2/appointments and
# /api/v2/appointments/{id}, and both rules misread it on all four. 942440
# reads "PO #4437450" and " -- " as SQL comments. 942410 reads "date (12/20)"
# and "max (44,348 lb)" as SQL functions.
SecRuleUpdateTargetById 942410 "!ARGS:notes"
SecRuleUpdateTargetById 942440 "!ARGS:notes"
```
