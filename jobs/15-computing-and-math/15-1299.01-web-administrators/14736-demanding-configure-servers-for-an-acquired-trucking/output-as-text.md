# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1a-zone-stcroixexpress.com-INTERIM-load-Mon-Mar-16.txt

[Open the file](output/1a-zone-stcroixexpress.com-INTERIM-load-Mon-Mar-16.txt) · text, 4 KB

```
; =====================================================================
; stcroixexpress.com          FILE 1 OF 2: INTERIM ZONE
; ns1.norumbegafreight.com (BIND 9.18)
; Load Monday, March 16, 2026, 09:00. G. Young
; =====================================================================
;
; Same addresses as today. Only four things differ from the Downeast copy:
; the name servers, short TTLs, the serial, and a working SPF record.
;
; Why it has to go in first: Downeast gives MX and mail a 48 hour TTL and takes
; changes on weekdays only. The .com servers also hand out the old name servers
; for up to 48 hours. 48 + 48 = 96 hours before Saturday 06:00 is TUESDAY,
; MARCH 17, 06:00. If the name servers have not been changed at the registrar
; by then, some customers will still be sending to the old servers on Saturday.
;
; Serial: Downeast's is 2062021901, most likely a typo for 2026021901. ns2 only
; takes a higher number, so it would ignore a normal 2026 serial and go on
; serving the old zone. Count up from here. Never go back to 2026xxxxxx.
;
; ns1, named.conf, in place of the secondary entry:
;     zone "stcroixexpress.com" {
;         type master;
;         file "stcroixexpress.com.zone";        // where your other master zones are
;         allow-transfer { 203.0.113.13; };
;         also-notify    { 203.0.113.13; };
;     };
; ns2, named.conf:
;     zone "stcroixexpress.com" {
;         type slave;
;         masters { 203.0.113.12; };            // was Downeast
;         file "<as it is now>";
;     };
;
; Load:
;   named-checkzone stcroixexpress.com stcroixexpress.com.zone
;   named-checkconf && rndc reconfig && rndc reload stcroixexpress.com     (both)
; Check, then tell Dwight to change the name servers at the registrar to
; ns1.norumbegafreight.com and ns2.norumbegafreight.com:
;   dig +short SOA stcroixexpress.com @203.0.113.12        2062021910
;   dig +short SOA stcroixexpress.com @203.0.113.13        2062021910
;   dig +noall +authority NS stcroixexpress.com @a.gtld-servers.net     an hour later: ours, not Downeast
; =====================================================================

$ORIGIN stcroixexpress.com.
$TTL 3600
@                    IN SOA   ns1.norumbegafreight.com. hostmaster.norumbegafreight.com. (
                              2062021910 ; serial
                              10800      ; refresh
                              3600       ; retry
                              604800     ; expire
                              300 )      ; negative answers
@                    IN NS    ns1.norumbegafreight.com.
@                    IN NS    ns2.norumbegafreight.com.

@             300    IN MX    10 mail.stcroixexpress.com.
@             300    IN MX    30 mxbackup.downeastcolo.net.
@             300    IN A     198.51.100.20

; The record in use now needs 11 lookups and the limit is 10, so receivers
; treat it as an error and quarantine St. Croix mail. This one needs 7.
; It allows SCX-MAIL1 for this week and our gateways from now on.
@             300    IN TXT   "v=spf1 ip4:198.51.100.25 ip4:203.0.113.27 ip4:203.0.113.28 include:spf.shipnotify.net include:_spf.paybridge.net ~all"
@             300    IN TXT   "google-site-verification=Zk3vQe0mT1cX9b7rWn5uL2yHs8dPfA6gJ4oRtE_iKqM"
@             300    IN TXT   "MS=ms38412077"
@                    IN CAA   0 issue "digicert.com"
_dmarc               IN TXT   "v=DMARC1; p=quarantine; adkim=s; aspf=s; rua=mailto:dmarc@stcroixexpress.com"

www           300    IN CNAME stcroixexpress.com.
track         300    IN CNAME www
edi           300    IN A     198.51.100.20
mail          300    IN A     198.51.100.25
smtp          300    IN CNAME mail
webmail       300    IN CNAME mail
imap          300    IN CNAME mail
autodiscover  300    IN CNAME mail

pay                  IN CNAME stcroix.hosted.paybridge.net.
careers       300    IN CNAME stcroixexpress.applyhub.com.
notify               IN MX    10 feedback.shipnotify.net.
notify               IN TXT   "v=spf1 include:spf.shipnotify.net -all"
sn1._domainkey       IN CNAME sn1.dkim.shipnotify.net.
sn2._domainkey       IN CNAME sn2.dkim.shipnotify.net.
pb2025._domainkey    IN CNAME pb2025.dkim.paybridge.net.
lbp._domainkey       IN CNAME lbp.dkim.loadboardpro.com.

ftp           300    IN A     198.51.100.22
vpn           300    IN A     198.51.100.28
dev           300    IN A     198.51.100.29
oldwww        300    IN A     192.0.2.250
intranet      300    IN A     10.44.10.12
lync          300    IN CNAME webdir.online.lync-hosting.net.
```

## 1b-zone-stcroixexpress.com-CUTOVER-load-Sat-Mar-21.txt

[Open the file](output/1b-zone-stcroixexpress.com-CUTOVER-load-Sat-Mar-21.txt) · text, 5 KB

```
; =====================================================================
; stcroixexpress.com          FILE 2 OF 2: CUTOVER ZONE
; ns1.norumbegafreight.com (BIND 9.18)
; Load Saturday, March 21, 2026, 06:00. G. Young
; =====================================================================
;
; Load this after Postfix on mx1 and mx2 (file 3) and edge01 (file 2) are up.
; File 1a must have been live, and the name servers changed, since Tuesday,
; March 17, 06:00 at the latest.
;
;   dig +short SOA stcroixexpress.com @203.0.113.13     must be below 2062021920,
;                                                       or raise the serial here
;   named-checkzone stcroixexpress.com stcroixexpress.com.zone
;   rndc reload stcroixexpress.com                      on ns1, ns2 follows
;   dig +short SOA stcroixexpress.com @203.0.113.12     2062021920
;   dig +short SOA stcroixexpress.com @203.0.113.13     2062021920
;   dig +short MX  stcroixexpress.com @203.0.113.13     mx1 and mx2
;   dig +short A   mail.stcroixexpress.com @203.0.113.13     203.0.113.25
;
; To go back: load file 1a again with serial 2062021930. Only possible while
; the Downeast rack is still running.
; Monday, March 30, if all is quiet: change the 300s to 3600, add 1 to the serial.
; =====================================================================

$ORIGIN stcroixexpress.com.
$TTL 3600
@                    IN SOA   ns1.norumbegafreight.com. hostmaster.norumbegafreight.com. (
                              2062021920 ; serial. Count up from here, see file 1a
                              10800      ; refresh
                              3600       ; retry
                              604800     ; expire
                              300 )      ; negative answers
@                    IN NS    ns1.norumbegafreight.com.
@                    IN NS    ns2.norumbegafreight.com.

; --- mail in: our gateways ---
@             300    IN MX    10 mx1.norumbegafreight.com.
@             300    IN MX    20 mx2.norumbegafreight.com.

; --- mail out: mx1 and mx2 outbound addresses (SCX-APP1), ShipNotify, PayBridge ---
; 7 lookups, limit 10. Do not include norumbegafreight.com's SPF: it would go over
; again, and our staff do not send from this domain.
@             300    IN TXT   "v=spf1 ip4:203.0.113.27 ip4:203.0.113.28 include:spf.shipnotify.net include:_spf.paybridge.net ~all"
_dmarc               IN TXT   "v=DMARC1; p=quarantine; adkim=s; aspf=s; rua=mailto:dmarc@stcroixexpress.com"

; --- copiers, the Calais scale PC and SCX-APP1 send to these two names ---
; Keep until Dwight's copier round is finished and SCX-APP1 is off (9/30).
mail          300    IN A     203.0.113.25
smtp          300    IN CNAME mail

; --- web: edge01, 203.0.113.14 ---
@             300    IN A     203.0.113.14
www           300    IN A     203.0.113.14
edi           300    IN A     203.0.113.14
track         300    IN A     203.0.113.14
careers       300    IN A     203.0.113.14

; --- PayBridge: invoices and pay. until 12/31/2026 ---
pay                  IN CNAME stcroix.hosted.paybridge.net.
pb2025._domainkey    IN CNAME pb2025.dkim.paybridge.net.

; --- ShipNotify: tracking notices until 9/30/2026 ---
notify               IN MX    10 feedback.shipnotify.net.
notify               IN TXT   "v=spf1 include:spf.shipnotify.net -all"
sn1._domainkey       IN CNAME sn1.dkim.shipnotify.net.
sn2._domainkey       IN CNAME sn2.dkim.shipnotify.net.

; --- ownership and certificates ---
@             300    IN TXT   "google-site-verification=Zk3vQe0mT1cX9b7rWn5uL2yHs8dPfA6gJ4oRtE_iKqM"
@             300    IN TXT   "MS=ms38412077"
; DigiCert issued the wildcard in use now. Let's Encrypt is what certbot on edge01
; uses; without its line certbot cannot get a certificate for this domain.
@                    IN CAA   0 issue "digicert.com"
@                    IN CAA   0 issue "letsencrypt.org"

; --- left out on purpose ---
; MX mxbackup.downeastcolo.net    Downeast contract is ending
; webmail, imap, autodiscover     pointed at SCX-MAIL1. Staff use MBX01 from Monday
; lbp._domainkey                  LoadBoard Pro, cancelled in January
; careers -> ApplyHub             ended 2/28. The name stays, as a redirect on edge01
; ftp, vpn, dev                   Downeast addresses
; oldwww, lync                    point at other people's servers; nobody here owns them
; intranet                        10.44.10.12 is a private address and does not belong in
;                                 public DNS. It is in the Calais office network, so Dwight
;                                 is to say by Wednesday, March 18, if anyone opens it by
;                                 this name. If so, take the semicolon off until it moves:
;intranet     300    IN A     10.44.10.12
```

## 2-edge01-30-stcroix.conf

[Open the file](output/2-edge01-30-stcroix.conf) · CONF file, 16 KB

```
# /etc/nginx/conf.d/30-stcroix.conf          edge01, nginx 1.26
# stcroixexpress.com: www, (bare name), edi, track, careers.   203.0.113.14, ports 80 and 443
#
# INSTALL. Put this in on Wednesday, March 18. Nothing points at 203.0.113.14 until the
# DNS change on Saturday, so it can be checked in place first.
#   1. Certificate, from Dwight's .pfx (DigiCert wildcard plus bare name, good to June 14, 2026):
#        mkdir -p /etc/nginx/ssl/stcroixexpress.com && cd /etc/nginx/ssl/stcroixexpress.com
#        openssl pkcs12 -in scx.pfx -clcerts -nokeys -out leaf.pem          (add -legacy if it refuses)
#        openssl pkcs12 -in scx.pfx -cacerts -nokeys -out chain.pem
#        openssl pkcs12 -in scx.pfx -nocerts -nodes  -out privkey.pem
#        cat leaf.pem chain.pem > fullchain.pem ; chmod 600 privkey.pem
#        openssl x509 -in fullchain.pem -noout -subject -ext subjectAltName -enddate
#   2. This file to /etc/nginx/conf.d/30-stcroix.conf, then  nginx -t && systemctl reload nginx
#      It has not been through nginx -t yet. If nginx -t complains, do not reload; edge01 keeps
#      running on the old config.
#   3. SCX-APP1 gets the new web.config (file 2a) on Saturday, or /edi answers 403 to everyone.
#      TLS: edge01 takes TLS 1.2 and 1.3 only. The IIS log does not say what the partners use, and
#      Harbor Cold Storage's software is old. Dwight can add CRYPT_PROTOCOL as a custom field to
#      the IIS log on SCX-WEB1 and read it after two days. Anyone below 1.2 has to be dealt with
#      before Saturday.
#   4. gw-dmz must let the internet reach 203.0.113.14 on 80 and 443.
#   5. Checks, from outside, before the DNS change:
#        curl -sI --resolve www.stcroixexpress.com:443:203.0.113.14 "https://www.stcroixexpress.com/Track.asp?PRO=SC-8812345"
#            301 to https://www.norumbegafreight.com/track?pro=X8812345
#        curl -sI --resolve www.stcroixexpress.com:80:203.0.113.14 http://www.stcroixexpress.com/Services/LTL.asp
#            301 to https://www.norumbegafreight.com/shipping/ltl
#        curl -s -o /dev/null -w '%{http_code}\n' --resolve edi.stcroixexpress.com:443:203.0.113.14 https://edi.stcroixexpress.com/edi/status.asp
#            403. Right, because you are not one of the ten partners
#        printf 'GET /edi/status.asp HTTP/1.0\r\n\r\n' | openssl s_client -quiet -noservername -connect 203.0.113.14:443
#            403 too, not a redirect. This is how Harbor Cold Storage connects: no host name
#
# REMOVE LATER
#   July 1, 2026      the two port 80 exceptions (scx_edi_port80), if Janice approves them to June 30
#   October 1, 2026   /edi, /pod, the three viewer files and the scx_edi maps, with SCX-APP1
#   Decals            /hmd.asp stays until the last St. Croix trailer is repainted, about 2028


# ----- who may use /edi -----
# The list in SCX-WEB1's web.config. It has to be done here now: behind edge01 SCX-APP1 sees
# every request coming from 10.10.60.10.
geo $scx_edi_partner {
    default          0;
    192.0.2.14       1;   # Maritime Tissue
    192.0.2.37       1;   # Border Lumber
    192.0.2.41       1;   # Downriver Feeds         posts to www., not edi.
    192.0.2.52       1;   # Fundy Paper             posts on port 80
    192.0.2.64/26    1;   # Pine Tree Loads
    192.0.2.133      1;   # Quoddy Seafoods         posts on port 80, HTTP/1.0, sends no host name
    192.0.2.140      1;   # Harbor Cold Storage     HTTP/1.0, sends no host name
    192.0.2.201      1;   # Northern Farm Stores
    192.0.2.209      1;   # Millbrook Dairy         nothing in the log 2/24 to 3/9
    192.0.2.218      1;   # Hearthstone Furniture   nothing in the log 2/24 to 3/9
}

# ----- EXCEPTION to HTTPS only -----
# These two post plain HTTP and cannot follow a redirect. Their contracts let them stay as they
# are to June 30. NEEDS JANICE'S APPROVAL. End date June 30, 2026. Not approved: take both lines
# out, and their EDI stops.
geo $scx_edi_port80 {
    default          0;
    192.0.2.52       1;   # Fundy Paper
    192.0.2.133      1;   # Quoddy Seafoods
}


# ----- tracking: turn what people send into X + seven digits -----
# Seen in the log: pro=8812345, PRO=8812345, pro=SC-8812345, sc-8812345, SC8812345, &lang=fr,
# and ShipNotify's pronum=8812345&src=sn. $arg_ names ignore case.
map $arg_pronum $scx_pro_in {
    default  $arg_pronum;
    ""       $arg_pro;
}
map $scx_pro_in $scx_pro_query {
    default                                                  "";
    "~*^(?:\+|%20)*(?:SC|X)?(?:-|%2D|\+|%20)*(?<scxn>[0-9]{7})(?:\+|%20)*$"   "?pro=X$scxn";
}
map $arg_lang $scx_track_page {
    default  "/track";
    "~*^fr"  "/fr/suivi";
}

# ----- "How's my driving" decals: keep the unit number -----
map $arg_unit $scx_hmd_query {
    default                     "";
    "~^[0-9A-Za-z-]{1,12}$"     "?unit=$arg_unit";
}

# ----- /page.asp?id=N      G. Clark's list, 34 to 43 -----
map $arg_id $scx_page_id {
    default  "/";
    3        "/contact";
    7        "/news/2026-02-weight-postings";
    9        "/resources/forms";
    11       "/shipping/temperature-controlled";
    14       "/terminals/ellsworth";
    18       "/shipping/cross-border";
    22       "/resources/edi";
    26       "/pay";
    27       "/about/leadership";
    30       "/contact/media";
}

# ----- every old page -> page on www.norumbegafreight.com -----
# Plain strings in a map ignore case, so /Default.asp and /QUOTE.ASP match too.
# G. Clark's v3 list of 2/27. Where her address is one our own site redirects again, this has
# the page it ends on, so nobody is sent through two or three hops. Numbers are her row numbers.
# FIXED: her address is not a page on our site (404), nearest real page used.
map $uri $scx_to {
    default                       "/";                                        # 45 anything else

    "/"                           "/st-croix";                                # 1
    "/default.asp"                "/st-croix";                                # 1
    "/about.asp"                  "/st-croix";                                # 2  FIXED, was /about/st-croix
    "/history.asp"                "/about/history";                           # 3
    "/contact.asp"                "/contact";                                 # 4
    "/services.asp"               "/shipping";                                # 5
    "/services/ltl.asp"           "/shipping/ltl";                            # 6
    "/services/truckload.asp"     "/shipping/truckload";                      # 7
    "/services/expedited.asp"     "/shipping/expedited";                      # 8
    "/services/reefer.asp"        "/shipping/temperature-controlled";         # 9
    "/services/crossborder.asp"   "/shipping/cross-border";                   # 10
    "/services/hazmat.asp"        "/shipping/hazmat";                         # 11
    "/services/residential.asp"   "/shipping/residential";                    # 12 FIXED, was /shipping/residential-delivery
    "/terminals/calais.asp"       "/terminals/calais";                        # 13
    "/terminals/houlton.asp"      "/terminals/houlton";                       # 14
    "/terminals/machias.asp"      "/terminals/machias";                       # 15
    "/terminals/ellsworth.asp"    "/terminals/ellsworth";                     # 16
    "/terminals/presqueisle.asp"  "/terminals/presque-isle";                  # 17 FIXED, was /terminals/presqueisle
    "/quote.asp"                  "/quote";                                   # 18
    "/customs.asp"                "/shipping/cross-border";                   # 19
    "/careers.asp"                "/careers";                                 # 20
    "/careers/drivers.asp"        "/careers/drivers";                         # 21
    "/careers/dock.asp"           "/careers/dock";                            # 22
    "/osd.asp"                    "/resources/claims";                        # 23
    "/forms.asp"                  "/resources/forms";                         # 24
    "/forms/claimform.asp"        "/resources/forms/claim-form.pdf";          # 25 FIXED, was /resources/claim-form
    "/insurance.asp"              "/resources/insurance-certificate";         # 26
    "/news.asp"                   "/news";                                    # 27
    "/news/merger.asp"            "/news/2026-01-st-croix-joins-norumbega";   # 28
    "/transit.asp"                "/resources/transit-times";                 # 29
    "/holiday.asp"                "/resources/holiday-schedule";              # 30
    "/privacy.asp"                "/privacy";                                 # 31
    "/safety.asp"                 "/about/safety-record";                     # 32
    "/community.asp"              "/about/community";                         # 33
    "/page.asp"                   $scx_page_id;                               # 34 to 43

    # Not on her list, but in use 2/24 to 3/9 (hits). Each has a page of its own on our site.
    "/track.asp"                  "$scx_track_page$scx_pro_query";            # 2,557
    "/fuel.asp"                   "/resources/fuel-surcharge";                # 412
    "/pickup.asp"                 "/pickup";                                  # 147
    "/docs/bol-blank.pdf"         "/resources/forms/bol.pdf";                 # 131
    "/fr/default.asp"             "/fr";                                      # 83
    "/docs/scve-100.pdf"          "/resources/tariffs/scve-100.pdf";          # 74
    "/terminals.asp"              "/terminals";                               # 57
    "/hmd.asp"                    "/contact/driving-feedback$scx_hmd_query";  # 38, trailer decals
    "/fr/ramassage.asp"           "/fr/ramassage";                            # 36
    "/docs/w9.pdf"                "/resources/forms/w9.pdf";                  # 28
    "/fr/contact.asp"             "/fr/contact";                              # 19
}


# =====================================================================
# EDI.  Default for 203.0.113.14 on both ports, so that Quoddy Seafoods and
# Harbor Cold Storage, who send no host name, land here and get this certificate.
# =====================================================================
server {
    listen 203.0.113.14:443 ssl default_server;
    server_name edi.stcroixexpress.com;
    ssl_certificate     /etc/nginx/ssl/stcroixexpress.com/fullchain.pem;
    ssl_certificate_key /etc/nginx/ssl/stcroixexpress.com/privkey.pem;
    access_log /var/log/nginx/stcroix.log main;

    # The house snippets/proxy.conf is not included in this file. It passes on the host name the
    # client sent, which is empty for two partners, and SCX-APP1 has no blank binding. It also
    # gives up after 30 seconds; Maritime Tissue's nightly batch has taken 214.
    # 35m is the size limit SCX-WEB1 has now.
    client_max_body_size  35m;
    client_body_timeout   300s;
    proxy_http_version    1.1;
    proxy_set_header      Host              edi.stcroixexpress.com;
    proxy_set_header      X-Real-IP         $remote_addr;
    proxy_set_header      X-Forwarded-For   $proxy_add_x_forwarded_for;
    proxy_set_header      X-Forwarded-Proto $scheme;
    proxy_connect_timeout 5s;
    proxy_send_timeout    300s;
    proxy_read_timeout    300s;

    location ~* ^/edi(/|$) {
        if ($scx_edi_partner = 0) { return 403; }
        proxy_pass http://10.10.60.21;
    }
    location / { return 301 https://www.norumbegafreight.com/; }
}

server {
    listen 203.0.113.14:80 default_server;
    server_name edi.stcroixexpress.com;
    access_log /var/log/nginx/stcroix.log main;

    client_max_body_size  35m;
    client_body_timeout   300s;
    proxy_http_version    1.1;
    proxy_set_header      Host              edi.stcroixexpress.com;
    proxy_set_header      X-Real-IP         $remote_addr;
    proxy_set_header      X-Forwarded-For   $proxy_add_x_forwarded_for;
    proxy_set_header      X-Forwarded-Proto $scheme;
    proxy_connect_timeout 5s;
    proxy_send_timeout    300s;
    proxy_read_timeout    300s;

    location ^~ /.well-known/acme-challenge/ { root /var/www/acme; }

    # The port 80 exception. Everyone else is redirected.
    location ~* ^/edi(/|$) {
        if ($scx_edi_port80 = 0) { return 301 https://edi.stcroixexpress.com$request_uri; }
        proxy_pass http://10.10.60.21;
    }
    location / { return 301 https://www.norumbegafreight.com/; }
}


# =====================================================================
# www and the bare name.  /pod and /edi go to SCX-APP1 until 9/30, the rest is redirected.
# =====================================================================
server {
    listen 203.0.113.14:443 ssl;
    server_name www.stcroixexpress.com stcroixexpress.com;
    ssl_certificate     /etc/nginx/ssl/stcroixexpress.com/fullchain.pem;
    ssl_certificate_key /etc/nginx/ssl/stcroixexpress.com/privkey.pem;
    access_log /var/log/nginx/stcroix.log main;

    # As above. POD uploads run to 28 MB.
    client_max_body_size  35m;
    client_body_timeout   300s;
    proxy_http_version    1.1;
    proxy_set_header      Host              $host;
    proxy_set_header      X-Real-IP         $remote_addr;
    proxy_set_header      X-Forwarded-For   $proxy_add_x_forwarded_for;
    proxy_set_header      X-Forwarded-Proto $scheme;
    proxy_connect_timeout 5s;
    proxy_send_timeout    300s;
    proxy_read_timeout    300s;

    # Downriver Feeds posts here, not to edi.
    location ~* ^/edi(/|$) {
        if ($scx_edi_partner = 0) { return 403; }
        proxy_pass http://10.10.60.21;
    }
    location ~* ^/pod(/|$) {
        proxy_pass http://10.10.60.21;
    }
    # The POD viewer loads these three from outside /pod.
    location ~* ^/(images/pod/print\.gif|includes/(viewer\.js|pod\.css))$ {
        proxy_pass http://10.10.60.21;
    }
    location = /robots.txt {
        default_type text/plain;
        return 200 "User-agent: *\nDisallow: /edi/\nDisallow: /pod/\n";
    }
    location / { return 301 https://www.norumbegafreight.com$scx_to; }
}

server {
    listen 203.0.113.14:80;
    server_name www.stcroixexpress.com stcroixexpress.com;
    access_log /var/log/nginx/stcroix.log main;

    location ^~ /.well-known/acme-challenge/ { root /var/www/acme; }
    location ~* ^/(edi|pod)(/|$) { return 301 https://$host$request_uri; }
    location = /robots.txt { return 301 https://$host/robots.txt; }
    location ~* ^/(images/pod/print\.gif|includes/(viewer\.js|pod\.css))$ { return 301 https://$host$request_uri; }
    location / { return 301 https://www.norumbegafreight.com$scx_to; }
}


# =====================================================================
# track.   track.stcroixexpress.com/8812345
# =====================================================================
server {
    listen 203.0.113.14:80;
    listen 203.0.113.14:443 ssl;
    server_name track.stcroixexpress.com;
    ssl_certificate     /etc/nginx/ssl/stcroixexpress.com/fullchain.pem;
    ssl_certificate_key /etc/nginx/ssl/stcroixexpress.com/privkey.pem;
    access_log /var/log/nginx/stcroix.log main;

    location ^~ /.well-known/acme-challenge/ { root /var/www/acme; }
    location ~* "^/(?:SC-?|X)?([0-9]{7})/?$" { return 301 https://www.norumbegafreight.com/track?pro=X$1; }
    location / { return 301 https://www.norumbegafreight.com$scx_track_page$scx_pro_query; }
}


# =====================================================================
# careers.   ApplyHub closed 2/28.   G. Clark's row 44
# =====================================================================
server {
    listen 203.0.113.14:80;
    listen 203.0.113.14:443 ssl;
    server_name careers.stcroixexpress.com;
    ssl_certificate     /etc/nginx/ssl/stcroixexpress.com/fullchain.pem;
    ssl_certificate_key /etc/nginx/ssl/stcroixexpress.com/privkey.pem;
    access_log /var/log/nginx/stcroix.log main;

    location ^~ /.well-known/acme-challenge/ { root /var/www/acme; }
    location / { return 301 https://www.norumbegafreight.com/careers; }
}
```

## 2a-SCX-APP1-web.config

[Open the file](output/2a-SCX-APP1-web.config) · CONFIG file, 2 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<!-- D:\inetpub\scx\web.config   SCX-APP1. Goes in Saturday, March 21, 2026, about 06:00, with the edge01 and DNS change.
     Keep the old file as web.config.before-0321.
     Changed from the 3/2 copy of SCX-WEB1:
       1. The four file paths go to BGR-FS02. SCX-FS1 leaves with the rack.
          The site's account on SCX-APP1 needs read on scx-bolimg$ and change on scx-bolimg$\_incoming and scx-edi$.
       2. /edi takes requests from edge01 only. edge01 checks the ten partner addresses (30-stcroix.conf), because
          everything SCX-APP1 sees now comes from edge01. The old list here would refuse every partner.
     Mail settings are unchanged: mail.stcroixexpress.com becomes mx1 in DNS on Saturday. -->
<configuration>
  <appSettings>
    <add key="Company" value="St. Croix Valley Express" />
    <add key="ImageRoot" value="\\BGR-FS02\scx-bolimg$" />         <!-- viewer opens the .tif live, /pod/view.asp and /pod/img.asp -->
    <add key="UploadDrop" value="\\BGR-FS02\scx-bolimg$\_incoming" />
    <add key="EdiDrop" value="\\BGR-FS02\scx-edi$\in" />
    <add key="EdiArchive" value="\\BGR-FS02\scx-edi$\done" />
    <add key="SmtpHost" value="mail.stcroixexpress.com" />
    <add key="MailFrom" value="noreply@stcroixexpress.com" />
    <add key="EdiMailFrom" value="edi@stcroixexpress.com" />
    <add key="PageSize" value="40" />
  </appSettings>
  <system.web>
    <compilation debug="false" targetFramework="4.8" />
    <httpRuntime maxRequestLength="35840" executionTimeout="300" />
  </system.web>
  <system.webServer>
    <asp scriptErrorSentToBrowser="false">
      <limits scriptTimeout="00:05:00" maxRequestEntityAllowed="36700160" />
    </asp>
    <defaultDocument enabled="true">
      <files><clear /><add value="default.asp" /></files>
    </defaultDocument>
    <security>
      <requestFiltering>
        <requestLimits maxAllowedContentLength="36700160" />
      </requestFiltering>
    </security>
    <httpErrors errorMode="Custom" existingResponse="PassThrough" />
  </system.webServer>
  <location path="edi">
    <system.webServer>
      <security>
        <ipSecurity allowUnlisted="false" denyAction="Forbidden">
          <add ipAddress="10.10.60.10" allowed="true" />  <!-- edge01 -->
        </ipSecurity>
      </security>
    </system.webServer>
  </location>
</configuration>
```

## 3-mx1-postfix-changes.txt

[Open the file](output/3-mx1-postfix-changes.txt) · text, 28 KB

```
# =====================================================================
# mx1 / mx2: Postfix changes for stcroixexpress.com
# Load Saturday, March 21, 2026, 06:00, before the DNS change. G. Young
# Written against postconf -n and /etc/postfix/virtual (last edit 2026-01-27).
# Not tested on a live Postfix. Section 5 has the checks to run first.
#
#   1  main.cf          3 lines change, 1 line is new
#   2  transport        1 line is new
#   3  virtual, edits   3 entries come out
#   4  virtual, new     paste at the end of the file
#   5  load and check
# =====================================================================


# ---------------------------------------------------------------------
# BEFORE SATURDAY
# ---------------------------------------------------------------------
# a) MBX01 takes 25 MB a message. St. Croix PODs run to 34 MB (22 over 25 MB
#    between 2/8 and 3/9). Raise the limit on MBX01 to 40 MB, receive side and
#    the pod-intake mailbox, or mx1 will accept those and MBX01 will bounce them.
#    SCX-MAIL1 takes 35 MB. 40 leaves room for the headers we add.
# b) All 15 shared mailboxes from the 3/5 notes exist on MBX01 (due 3/13).
# c) mjlevesque@norumbegafreight.com exists on MBX01. The mailbox made 3/4 as
#    mlevesque@ has to be renamed: that address already belongs to
#    M. Ouellette (section 3). If it is not there by Saturday, put
#    dcrosby@norumbegafreight.com (the Houlton manager) on that line until it is.
# d) Make the new virtual file as /etc/postfix/virtual.new during the week and
#    run the section 5 lookups on it. Do not put stcroixexpress.com in
#    virtual_alias_domains before Saturday, or mail our own staff send to
#    St. Croix goes to the new mailboxes early.


# ---------------------------------------------------------------------
# 1. main.cf          run on mx1 AND on mx2, as root
# ---------------------------------------------------------------------
cp -p /etc/postfix/main.cf /etc/postfix/main.cf.before-scx

postconf -e 'virtual_alias_domains = norumbegalogistics.com, stcroixexpress.com'
postconf -e 'recipient_delimiter = +'
postconf -e 'message_size_limit = 36700160'
postconf -e 'mynetworks = 127.0.0.0/8, 10.10.0.0/16, 10.20.0.0/16, 10.30.0.0/16, 10.44.10.77/32, 10.44.12.0/24, 10.44.22.0/24, 10.44.32.0/24, 10.44.42.0/24, 10.44.50.41/32, 10.44.50.42/32'

# virtual_alias_domains   Was norumbegalogistics.com. Do not add
#                         stcroixexpress.com to relay_domains as well.
# recipient_delimiter     New. Without it pod+8812345@ is an unknown address.
#                         533 of those came in from 2/8 to 3/9. Postfix carries
#                         the +PRO on, so pod-intake+8812345@ reaches MBX01.
# message_size_limit      Was 15728640 (15 MB). Now 35 MB, as on SCX-MAIL1.
#                         57 St. Croix messages in 30 days were over 15 MB.
# mynetworks              Added: the four copier networks, the two Machias
#                         copiers by address, and the scale PC at Calais. All
#                         15 send on port 25 with no login. Machias is one flat
#                         network, so the whole /24 is not let in. No office
#                         PCs, phones or guest Wi-Fi. SCX-APP1 (10.10.60.21) is
#                         already covered by 10.10.0.0/16.


# ---------------------------------------------------------------------
# 2. /etc/postfix/transport          add this one line at the end
# ---------------------------------------------------------------------
discard.norumbegafreight.com   discard:

# For noreply@stcroixexpress.com. SCX-MAIL1 throws that mail away today. The
# address has to exist or mx1 refuses SCX-APP1 as a sender.
# The name is internal to Postfix, it needs no DNS record.
# stcroixexpress.com itself needs no transport line.


# ---------------------------------------------------------------------
# 3. /etc/postfix/virtual, what is there now          take these OUT
# ---------------------------------------------------------------------
# Postfix looks up its own answers again. With these three left in, the new
# entries below would be sent on to the old targets.

#  OUT  bgraham@norumbegafreight.com         fleet-safety@norumbegafreight.com
#       Now Bradley Graham's own address. Safety stops getting old vendor mail.
#  OUT  rcyr@norumbegafreight.com            bangor-dock@norumbegafreight.com
#       Now R. Cyr's at Presque Isle.
#  OUT  dispatch-hlt@norumbegafreight.com    dispatch-bgr@norumbegafreight.com
#       St. Croix's Houlton terminal is open and gets this mailbox.

# As commands, on mx1. The first line keeps a copy, the second writes
# virtual.new without the three entries and the comment above each, the third
# must show exactly those six lines going out:
cp -p /etc/postfix/virtual /etc/postfix/virtual.before-scx
awk '/^#/ { if (h) print c; c=$0; h=1; next } /^(bgraham|rcyr|dispatch-hlt)@norumbegafreight[.]com[ \t]/ { h=0; next } { if (h) print c; h=0; print } END { if (h) print c }' /etc/postfix/virtual > /etc/postfix/virtual.new
diff /etc/postfix/virtual /etc/postfix/virtual.new

# LEAVE AS THEY ARE
#   mlevesque@  -> mouellette@      marked "keep", in use. The Houlton
#                                   M. Levesque becomes mjlevesque@ instead.
#   claims@, hr@, payroll@          already go on to claims-intake@, hr-service@
#                                   and payroll-team@. St. Croix mail follows.
#   dock-hlt@   -> bangor-dock@     Nothing from St. Croix uses it.


# ---------------------------------------------------------------------
# 4. /etc/postfix/virtual, new entries          add at the END of virtual.new
# ---------------------------------------------------------------------
# Paste from here to the line "END OF NEW ENTRIES".

# ===== ST. CROIX VALLEY EXPRESS, stcroixexpress.com.  Added 2026-03-21.  Keep through 2028 =====
# No wildcard. An address that is not listed here gets 550.

# --- St. Croix shared mailboxes (working group, 3/5) ---
# pod@ also covers pod+PRO@, see recipient_delimiter. The PRO is carried on to pod-intake+PRO@
dispatch.calais@stcroixexpress.com              dispatch-cal@norumbegafreight.com
dispatch.houlton@stcroixexpress.com             dispatch-hlt@norumbegafreight.com
dispatch.presqueisle@stcroixexpress.com         dispatch-pqi@norumbegafreight.com
dispatch.ellsworth@stcroixexpress.com           dispatch-ell@norumbegafreight.com
dispatch.machias@stcroixexpress.com             dispatch-mac@norumbegafreight.com
office@stcroixexpress.com                       calais-office@norumbegafreight.com
billing@stcroixexpress.com                      billing-scx@norumbegafreight.com
claims@stcroixexpress.com                       claims@norumbegafreight.com
sales@stcroixexpress.com                        sales-scx@norumbegafreight.com
pod@stcroixexpress.com                          pod-intake@norumbegafreight.com
edi@stcroixexpress.com                          edi-support@norumbegafreight.com
hr@stcroixexpress.com                           hr@norumbegafreight.com
payroll@stcroixexpress.com                      payroll@norumbegafreight.com
customerservice@stcroixexpress.com              custserv-scx@norumbegafreight.com
shop@stcroixexpress.com                         shop-cal@norumbegafreight.com

# --- St. Croix role and terminal names ---
204@stcroixexpress.com                          edi-support@norumbegafreight.com
990@stcroixexpress.com                          edi-support@norumbegafreight.com
accounting@stcroixexpress.com                   billing-scx@norumbegafreight.com
ap@stcroixexpress.com                           billing-scx@norumbegafreight.com
benefits@stcroixexpress.com                     hr@norumbegafreight.com
bol@stcroixexpress.com                          pod-intake@norumbegafreight.com
calais@stcroixexpress.com                       calais-office@norumbegafreight.com
cargo.claims@stcroixexpress.com                 claims@norumbegafreight.com
contact@stcroixexpress.com                      calais-office@norumbegafreight.com
credit@stcroixexpress.com                       billing-scx@norumbegafreight.com
csr@stcroixexpress.com                          custserv-scx@norumbegafreight.com
dispatch@stcroixexpress.com                     dispatch-cal@norumbegafreight.com
drivers.recruiting@stcroixexpress.com           hr@norumbegafreight.com
ellsworth@stcroixexpress.com                    dispatch-ell@norumbegafreight.com
fuel@stcroixexpress.com                         calais-office@norumbegafreight.com
gm@stcroixexpress.com                           bgraham@norumbegafreight.com
houlton@stcroixexpress.com                      dispatch-hlt@norumbegafreight.com
images@stcroixexpress.com                       pod-intake@norumbegafreight.com
info@stcroixexpress.com                         calais-office@norumbegafreight.com
invoicing@stcroixexpress.com                    billing-scx@norumbegafreight.com
jobs@stcroixexpress.com                         hr@norumbegafreight.com
machias@stcroixexpress.com                      dispatch-mac@norumbegafreight.com
maintenance@stcroixexpress.com                  shop-cal@norumbegafreight.com
osd@stcroixexpress.com                          claims@norumbegafreight.com
parts@stcroixexpress.com                        shop-cal@norumbegafreight.com
pickup@stcroixexpress.com                       dispatch-cal@norumbegafreight.com
pickups@stcroixexpress.com                      dispatch-cal@norumbegafreight.com
pqi@stcroixexpress.com                          dispatch-pqi@norumbegafreight.com
presqueisle@stcroixexpress.com                  dispatch-pqi@norumbegafreight.com
quotes@stcroixexpress.com                       sales-scx@norumbegafreight.com
rates@stcroixexpress.com                        sales-scx@norumbegafreight.com
reception@stcroixexpress.com                    calais-office@norumbegafreight.com
tires@stcroixexpress.com                        shop-cal@norumbegafreight.com
trace@stcroixexpress.com                        custserv-scx@norumbegafreight.com
tracking@stcroixexpress.com                     custserv-scx@norumbegafreight.com
# D. Howell leaves 3/31. After that take dhowell out of these three
helpdesk@stcroixexpress.com                     dhowell@norumbegafreight.com, webadmin@norumbegafreight.com
it@stcroixexpress.com                           dhowell@norumbegafreight.com, webadmin@norumbegafreight.com
webmaster@stcroixexpress.com                    dhowell@norumbegafreight.com, webadmin@norumbegafreight.com

# --- St. Croix lists, written out in full. all@ is not carried over ---
managers@stcroixexpress.com                     bgraham@norumbegafreight.com, lcarver@norumbegafreight.com, dcrosby@norumbegafreight.com, mviolette@norumbegafreight.com, phooper@norumbegafreight.com, rgetchell@norumbegafreight.com
oncall@stcroixexpress.com                       tmccluskey@norumbegafreight.com, dispatch-cal@norumbegafreight.com, ncampbell@norumbegafreight.com, nnadeau@norumbegafreight.com
# J. Stanhope left 2/6, T. McCluskey has that mail and is already on the list
linehaul@stcroixexpress.com                     tmccluskey@norumbegafreight.com, cbell@norumbegafreight.com, laberry@norumbegafreight.com, thennessey@norumbegafreight.com, tclark@norumbegafreight.com, bhayward@norumbegafreight.com, rbfournier@norumbegafreight.com
safety@stcroixexpress.com                       bgraham@norumbegafreight.com, lcarver@norumbegafreight.com, dcrosby@norumbegafreight.com, mviolette@norumbegafreight.com, phooper@norumbegafreight.com, rgetchell@norumbegafreight.com, pcushing@norumbegafreight.com
# D. Sprague left 1/30, taken off
nightdock@stcroixexpress.com                    tramsdell@norumbegafreight.com, mdaigle@norumbegafreight.com, grhennessey@norumbegafreight.com, kmichaud@norumbegafreight.com, james@norumbegafreight.com, glevesque@norumbegafreight.com

# --- St. Croix forwards to outside companies ---
agent.grandmanan@stcroixexpress.com             freight@whalecovelines.ca
agent.ststephen@stcroixexpress.com              dispatch@chamcooktransfer.ca
agent.woodstock@stcroixexpress.com              office@carletonagency.ca
customs@stcroixexpress.com                      release@millriverbrokers.ca, calais-office@norumbegafreight.com

# --- addresses that only worked because of the old wildcard, with real mail 2/8 to 3/9 ---
# 118 msgs, Pine Tree Loads tenders, 60 minutes to answer. Dispatch, with a copy to the front desk who handle them today
loadtender@stcroixexpress.com                   dispatch-cal@norumbegafreight.com, calais-office@norumbegafreight.com
# 57 msgs, Northern Farm Stores pickup notices, misspelled at their end
dispatch.calias@stcroixexpress.com              dispatch-cal@norumbegafreight.com
# 46 msgs, remittance advices
remit@stcroixexpress.com                        billing-scx@norumbegafreight.com
# 23 msgs, statement queries
ar@stcroixexpress.com                           billing-scx@norumbegafreight.com
# 5 msgs, Katahdin Savings lockbox
statements@stcroixexpress.com                   billing-scx@norumbegafreight.com
# 19 msgs, trace requests
tracing@stcroixexpress.com                      custserv-scx@norumbegafreight.com
# 8 msgs, weekly fuel card exception report. Front desk gets it today
fuelcards@stcroixexpress.com                    calais-office@norumbegafreight.com
# 12 msgs, customers writing first.last
b.graham@stcroixexpress.com                     bgraham@norumbegafreight.com
# 9 msgs
t.mccluskey@stcroixexpress.com                  tmccluskey@norumbegafreight.com
# 7 msgs
l.carver@stcroixexpress.com                     lcarver@norumbegafreight.com

# --- role addresses every mail domain needs ---
# 3 msgs since 2/8, all complaints about the broken SPF record
postmaster@stcroixexpress.com                   webadmin@norumbegafreight.com, gyoung@norumbegafreight.com
abuse@stcroixexpress.com                        webadmin@norumbegafreight.com, gyoung@norumbegafreight.com
# 60 msgs, daily DMARC reports, named in the _dmarc record
dmarc@stcroixexpress.com                        webadmin@norumbegafreight.com

# --- senders. mx1 refuses a St. Croix sender that is not listed (smtpd_reject_unlisted_sender) ---
# ShipNotify sends as this until 9/30. Replies go to customer service
notify@stcroixexpress.com                       custserv-scx@norumbegafreight.com
# the 14 copiers
scanner@stcroixexpress.com                      webadmin@norumbegafreight.com
# scale PC at Calais, 10.44.10.77
scale@stcroixexpress.com                        webadmin@norumbegafreight.com
# SCX-APP1 sends as this. Anything sent back is thrown away, as today
noreply@stcroixexpress.com                      noreply@discard.norumbegafreight.com

# --- St. Croix people, active ---
aharmon@stcroixexpress.com                      aharmon@norumbegafreight.com
akinney@stcroixexpress.com                      akinney@norumbegafreight.com
amclellan@stcroixexpress.com                    ahmclellan@norumbegafreight.com
atrott@stcroixexpress.com                       atrott@norumbegafreight.com
bfarley@stcroixexpress.com                      bfarley@norumbegafreight.com
bgraham@stcroixexpress.com                      bgraham@norumbegafreight.com
bhayward@stcroixexpress.com                     bhayward@norumbegafreight.com
bmarshall@stcroixexpress.com                    bmarshall@norumbegafreight.com
bpomeroy@stcroixexpress.com                     bpomeroy@norumbegafreight.com
bwatts@stcroixexpress.com                       bpwatts@norumbegafreight.com
calbert@stcroixexpress.com                      calbert@norumbegafreight.com
cbell@stcroixexpress.com                        cbell@norumbegafreight.com
cbrackett@stcroixexpress.com                    cbrackett@norumbegafreight.com
ccorey@stcroixexpress.com                       crcorey@norumbegafreight.com
chooper@stcroixexpress.com                      chooper@norumbegafreight.com
cmoores@stcroixexpress.com                      cmoores@norumbegafreight.com
dbell@stcroixexpress.com                        drbell@norumbegafreight.com
dbrown@stcroixexpress.com                       dbrown@norumbegafreight.com
dcrosby@stcroixexpress.com                      dcrosby@norumbegafreight.com
dfrost@stcroixexpress.com                       dfrost@norumbegafreight.com
dhowell@stcroixexpress.com                      dhowell@norumbegafreight.com
dtrask@stcroixexpress.com                       dtrask@norumbegafreight.com
ecaron@stcroixexpress.com                       ecaron@norumbegafreight.com
edunbar@stcroixexpress.com                      edunbar@norumbegafreight.com
ejohnson@stcroixexpress.com                     ejohnson@norumbegafreight.com
etrott@stcroixexpress.com                       etrott@norumbegafreight.com
ewood@stcroixexpress.com                        ewood@norumbegafreight.com
fberry@stcroixexpress.com                       fberry@norumbegafreight.com
fburke@stcroixexpress.com                       fburke@norumbegafreight.com
fday@stcroixexpress.com                         fday@norumbegafreight.com
fgardner@stcroixexpress.com                     fgardner@norumbegafreight.com
fhennessey@stcroixexpress.com                   fhennessey@norumbegafreight.com
fkinney@stcroixexpress.com                      fkinney@norumbegafreight.com
ganderson@stcroixexpress.com                    ganderson@norumbegafreight.com
gbarker@stcroixexpress.com                      gbarker@norumbegafreight.com
gcote@stcroixexpress.com                        gcote@norumbegafreight.com
gday@stcroixexpress.com                         gday@norumbegafreight.com
ghennessey@stcroixexpress.com                   grhennessey@norumbegafreight.com
glevesque@stcroixexpress.com                    glevesque@norumbegafreight.com
gmorang@stcroixexpress.com                      gmorang@norumbegafreight.com
gramsdell@stcroixexpress.com                    gramsdell@norumbegafreight.com
hkinney@stcroixexpress.com                      hkinney@norumbegafreight.com
hwheaton@stcroixexpress.com                     hwheaton@norumbegafreight.com
james@stcroixexpress.com                        james@norumbegafreight.com
jbeckwith@stcroixexpress.com                    jabeckwith@norumbegafreight.com
jcampbell@stcroixexpress.com                    jcampbell@norumbegafreight.com
jday@stcroixexpress.com                         jday@norumbegafreight.com
jdube@stcroixexpress.com                        jdube@norumbegafreight.com
jmathews@stcroixexpress.com                     jmathews@norumbegafreight.com
jpomeroy@stcroixexpress.com                     jpomeroy@norumbegafreight.com
kfournier@stcroixexpress.com                    kfournier@norumbegafreight.com
kgove@stcroixexpress.com                        kgove@norumbegafreight.com
kguptill@stcroixexpress.com                     kguptill@norumbegafreight.com
kmichaud@stcroixexpress.com                     kmichaud@norumbegafreight.com
lberry@stcroixexpress.com                       laberry@norumbegafreight.com
lcarver@stcroixexpress.com                      lcarver@norumbegafreight.com
lcox@stcroixexpress.com                         lscox@norumbegafreight.com
lfeeney@stcroixexpress.com                      lfeeney@norumbegafreight.com
lhooper@stcroixexpress.com                      lhooper@norumbegafreight.com
lmathews@stcroixexpress.com                     lmathews@norumbegafreight.com
lmonahan@stcroixexpress.com                     lamonahan@norumbegafreight.com
lrichardson@stcroixexpress.com                  lrichardson@norumbegafreight.com
lscott@stcroixexpress.com                       lscott@norumbegafreight.com
mdaigle@stcroixexpress.com                      mdaigle@norumbegafreight.com
mgardner@stcroixexpress.com                     mgardner@norumbegafreight.com
mgreenlaw@stcroixexpress.com                    mgreenlaw@norumbegafreight.com
mkelley@stcroixexpress.com                      mkelley@norumbegafreight.com
# mjlevesque@, not mlevesque@ as on the HR list. mlevesque@norumbegafreight.com already belongs to M. Ouellette
mlevesque@stcroixexpress.com                    mjlevesque@norumbegafreight.com
mmorang@stcroixexpress.com                      mmorang@norumbegafreight.com
mthompson@stcroixexpress.com                    mgthompson@norumbegafreight.com
mviolette@stcroixexpress.com                    mviolette@norumbegafreight.com
ncampbell@stcroixexpress.com                    ncampbell@norumbegafreight.com
nhuntley@stcroixexpress.com                     nhuntley@norumbegafreight.com
nkilby@stcroixexpress.com                       nhkilby@norumbegafreight.com
nnadeau@stcroixexpress.com                      nnadeau@norumbegafreight.com
nroix@stcroixexpress.com                        nlroix@norumbegafreight.com
nscott@stcroixexpress.com                       nscott@norumbegafreight.com
nstewart@stcroixexpress.com                     nstewart@norumbegafreight.com
pberry@stcroixexpress.com                       pberry@norumbegafreight.com
pbrown@stcroixexpress.com                       pbrown@norumbegafreight.com
pcolson@stcroixexpress.com                      pcolson@norumbegafreight.com
pcook@stcroixexpress.com                        pcook@norumbegafreight.com
pcorey@stcroixexpress.com                       pcorey@norumbegafreight.com
pcushing@stcroixexpress.com                     pcushing@norumbegafreight.com
phooper@stcroixexpress.com                      phooper@norumbegafreight.com
pjamieson@stcroixexpress.com                    pjamieson@norumbegafreight.com
ptownsend@stcroixexpress.com                    ptownsend@norumbegafreight.com
pward@stcroixexpress.com                        pward@norumbegafreight.com
ralbert@stcroixexpress.com                      ralbert@norumbegafreight.com
rbridges@stcroixexpress.com                     rpbridges@norumbegafreight.com
rbutler@stcroixexpress.com                      rbutler@norumbegafreight.com
rcyr@stcroixexpress.com                         rcyr@norumbegafreight.com
rdennison@stcroixexpress.com                    rdennison@norumbegafreight.com
rfournier@stcroixexpress.com                    rbfournier@norumbegafreight.com
rgetchell@stcroixexpress.com                    rgetchell@norumbegafreight.com
rhooper@stcroixexpress.com                      rahooper@norumbegafreight.com
rmitchell@stcroixexpress.com                    rmitchell@norumbegafreight.com
rrichardson@stcroixexpress.com                  rrichardson@norumbegafreight.com
rseavey@stcroixexpress.com                      rsseavey@norumbegafreight.com
sbarker@stcroixexpress.com                      smbarker@norumbegafreight.com
sfarley@stcroixexpress.com                      sfarley@norumbegafreight.com
smclellan@stcroixexpress.com                    smclellan@norumbegafreight.com
smichaud@stcroixexpress.com                     srmichaud@norumbegafreight.com
sseavey@stcroixexpress.com                      sseavey@norumbegafreight.com
tallen@stcroixexpress.com                       tallen@norumbegafreight.com
tclark@stcroixexpress.com                       tclark@norumbegafreight.com
tdwelley@stcroixexpress.com                     tdwelley@norumbegafreight.com
thennessey@stcroixexpress.com                   thennessey@norumbegafreight.com
tmartin@stcroixexpress.com                      tdmartin@norumbegafreight.com
tmccluskey@stcroixexpress.com                   tmccluskey@norumbegafreight.com
tmorang@stcroixexpress.com                      tmorang@norumbegafreight.com
tramsdell@stcroixexpress.com                    tramsdell@norumbegafreight.com
wbridges@stcroixexpress.com                     wbridges@norumbegafreight.com
wcarver@stcroixexpress.com                      wcarver@norumbegafreight.com
wfeeney@stcroixexpress.com                      wfeeney@norumbegafreight.com
wjohnson@stcroixexpress.com                     whjohnson@norumbegafreight.com
wlank@stcroixexpress.com                        wlank@norumbegafreight.com
wpottle@stcroixexpress.com                      wlpottle@norumbegafreight.com

# --- St. Croix people, former names ---
cwooster@stcroixexpress.com                     crcorey@norumbegafreight.com
etibbetts@stcroixexpress.com                    etrott@norumbegafreight.com
jtibbetts@stcroixexpress.com                    jdube@norumbegafreight.com
ndorr@stcroixexpress.com                        nstewart@norumbegafreight.com
rpineo@stcroixexpress.com                       rmitchell@norumbegafreight.com
tdorr@stcroixexpress.com                        thennessey@norumbegafreight.com

# --- St. Croix people, left ---
# ktheriault@ is left out on purpose: HR wants it to bounce
aparks@stcroixexpress.com                       cbrackett@norumbegafreight.com
aviolette@stcroixexpress.com                    fberry@norumbegafreight.com
dbailey@stcroixexpress.com                      mkelley@norumbegafreight.com
dhartford@stcroixexpress.com                    bhayward@norumbegafreight.com
# HR list sends dsprague to kgillespie and kgillespie back to dsprague, both gone. Their manager gets both
dsprague@stcroixexpress.com                     lcarver@norumbegafreight.com
ecarter@stcroixexpress.com                      chooper@norumbegafreight.com
fleavitt@stcroixexpress.com                     akinney@norumbegafreight.com
jfournier@stcroixexpress.com                    laberry@norumbegafreight.com
jstanhope@stcroixexpress.com                    tmccluskey@norumbegafreight.com
jwallace@stcroixexpress.com                     dbrown@norumbegafreight.com
kgillespie@stcroixexpress.com                   lcarver@norumbegafreight.com
lstevens@stcroixexpress.com                     lscox@norumbegafreight.com
# HR list says jstanhope, who has left too; T. McCluskey has the Stanhope mail
wpomeroy@stcroixexpress.com                     tmccluskey@norumbegafreight.com
# ===== END OF NEW ENTRIES =====


# ---------------------------------------------------------------------
# 5. Load and check
# ---------------------------------------------------------------------
# During the week, on mx1. Nothing is live yet:
postmap /etc/postfix/virtual.new
for a in pod@stcroixexpress.com bgraham@stcroixexpress.com mlevesque@stcroixexpress.com \
         dispatch.houlton@stcroixexpress.com loadtender@stcroixexpress.com scanner@stcroixexpress.com ; do
  echo "$a -> $(postmap -q $a hash:/etc/postfix/virtual.new)" ; done
# None of these may print anything:
for a in bgraham@norumbegafreight.com rcyr@norumbegafreight.com dispatch-hlt@norumbegafreight.com \
         mjlevesque@norumbegafreight.com ktheriault@stcroixexpress.com ; do
  postmap -q $a hash:/etc/postfix/virtual.new ; done
postconf -M discard/unix          # must print a line. It is in the stock master.cf

# Saturday 06:00, on mx1:
#   1. section 1 and section 2
mv /etc/postfix/virtual.new /etc/postfix/virtual ; rm -f /etc/postfix/virtual.new.db
postmap /etc/postfix/virtual /etc/postfix/transport
postfix check && postfix reload
#   2. rsync virtual and transport (and the .db files) to mx2 as usual, run
#      section 1 on mx2, then "postfix check && postfix reload" there.
#      inet_interfaces, myhostname, smtp_bind_address and the certificates
#      stay different on mx2.
#   3. on both:
postconf -n virtual_alias_domains recipient_delimiter message_size_limit mynetworks
postmap -q bgraham@stcroixexpress.com hash:/etc/postfix/virtual
sendmail -bv pod+8812345@stcroixexpress.com       # the report mailed back must show pod-intake+8812345@
sendmail -bv noreply@stcroixexpress.com           # must show the discard transport
#   4. after the DNS change: one scan to email from a copier at each terminal,
#      and a message from an outside account to office@, pod+8812345@ with a
#      22 MB attachment (about 30 MB once encoded), and ktheriault@ (that one must come back).

# Every working day for two weeks, on mx1 and mx2:
grep 'User unknown in virtual alias table' /var/log/maillog | grep -o 'to=<[^>]*>' | sort | uniq -c | sort -rn
# The tracking file covers 30 days only. A customer who writes to a made-up
# St. Croix address once a quarter will show up here first. Add a line for it.

# Six old names get only newsletters and will now bounce: pkeene, hbunker,
# arossi, dmoody, gfickett, jsmall.

# To go back (before the rack is pulled): restore main.cf.before-scx and
# virtual.before-scx, postmap, reload, on both. Then reload the interim zone.

# March 31: take dhowell@ out of it@, helpdesk@ and webmaster@, and ask HR who
# gets dhowell@ itself.
```

## 4-SCX-FS1-share-plan.xlsx

[Open the file](output/4-SCX-FS1-share-plan.xlsx) · Excel workbook, 22 KB

**Sheet: Share plan**

| SCX-FS1 to BGR-FS02: share plan |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every share on SCX-FS1. Shares that are split have one row per part. Sizes are Dwight's of March 9, GB = 1,000,000,000 bytes. |   |   |   |   |   |   |   |   |   |   |   |   |
| SCX-FS1 share | Which part | Size GB | Decision | Drive | New name | New path for users | Folder on BGR-FS02 | Who uses it | First copy, job | First copy starts | Final copy | Why |
| dispatch | All | 141 | Moves | E: | scx-dispatch | \\\\BGR-FS02\\scx-dispatch | E:\\scx\\dispatch | Operations | 3 | Mon Mar 16, 16:30 | Fri Mar 20, 18:00 | Daily work. Unit 417 records are under the legal hold, see Holds. |
| linehaul | All | 93 | Moves | E: | scx-linehaul | \\\\BGR-FS02\\scx-linehaul | E:\\scx\\linehaul | Operations | 3 | Mon Mar 16, 16:30 | Fri Mar 20, 18:00 | Daily work. |
| maintenance | All | 64 | Moves | E: | scx-maintenance | \\\\BGR-FS02\\scx-maintenance | E:\\scx\\maintenance | Shop | 3 | Mon Mar 16, 16:30 | Fri Mar 20, 18:00 | Daily work. Unit 417 records are under the legal hold, see Holds. |
| shop | All | 39 | Moves | E: | scx-shop | \\\\BGR-FS02\\scx-shop | E:\\scx\\shop | Shop | 3 | Mon Mar 16, 16:30 | Fri Mar 20, 18:00 | Daily work. May hold unit 417 repair records. |
| edi\$ | All | 12 | Moves | E: | scx-edi\$ | \\\\BGR-FS02\\scx-edi\$ | E:\\scx\\edi | SCX-APP1, Customer Integration | 3 | Mon Mar 16, 16:30 | Fri Mar 20, 18:00, then Sat Mar 21, 07:00 and Sun Mar 22, 16:00 | SCX-APP1 writes here, see web.config (file 2a). Final copy after the web move, without deleting. |
| safety | All | 58 | Moves | E: | scx-safety | \\\\BGR-FS02\\scx-safety | E:\\scx\\safety | Safety | 5 | Wed Mar 18, 01:30 | Fri Mar 20, 18:00 | Daily work. On E: because F: is full once the imaging files are on it. |
| driverfiles | All | 72 | Moves | E: | scx-driverfiles | \\\\BGR-FS02\\scx-driverfiles | E:\\scx\\driverfiles | Safety | 5 | Wed Mar 18, 01:30 | Fri Mar 20, 18:00 | Daily work. On E: because F: is full. |
| users\$ | All | 160 | Moves | E: | scx-users\$ | \\\\BGR-FS02\\scx-users\$ | E:\\scx\\users | All | 5 | Wed Mar 18, 01:30 | Fri Mar 20, 18:00 | Home folders. Ours are on F:, but these and the imaging files do not both fit there. |
| dockphotos | \\2025 and \\2026 | 44 | Moves | E: | scx-dockphotos | \\\\BGR-FS02\\scx-dockphotos | E:\\scx\\dockphotos | Claims | 5 | Wed Mar 18, 01:30 | Fri Mar 20, 18:00 | Current claims are worked from these. New photos go in this one. |
| dockphotos | \\2019 to \\2024 | 143 | Moves | G: | scx-dockphotos-old | \\\\BGR-FS02\\scx-dockphotos-old | G:\\scx\\dockphotos-old | Claims | 6 | Wed Mar 18, 19:30 | None. Compare only, Fri Mar 20, 18:00 | E: and F: cannot hold all years. Read only, and the first look at an old photo takes 5 to 20 minutes. |
| bolimg\$ | All | 1385 | Moves | F: | scx-bolimg\$ | \\\\BGR-FS02\\scx-bolimg\$ | F:\\scx\\bolimg | SCX-APP1, Billing | 2 | Fri Mar 13, 20:30 | Fri Mar 20, 18:00, then Sat Mar 21, 07:00 and Sun Mar 22, 16:00 | The POD viewer opens these while the customer waits. Filed by hash, not by year, so no part of it is old enough for G:. Only F: has the room. |
| billing | All | 168 | Moves | F: | scx-billing | \\\\BGR-FS02\\scx-billing | F:\\scx\\billing | Billing | 4 | Tue Mar 17, 04:30 | Fri Mar 20, 18:00 | Daily work. Separate from our billing share until the books merge. |
| claims | All | 122 | Moves | F: | scx-claims | \\\\BGR-FS02\\scx-claims | F:\\scx\\claims | Claims | 4 | Tue Mar 17, 04:30 | Fri Mar 20, 18:00 | Daily work. |
| customers | All | 51 | Moves | F: | scx-customers | \\\\BGR-FS02\\scx-customers | F:\\scx\\customers | Sales | 4 | Tue Mar 17, 04:30 | Fri Mar 20, 18:00 | Daily work. |
| rates | All | 34 | Moves | F: | scx-rates | \\\\BGR-FS02\\scx-rates | F:\\scx\\rates | Sales | 4 | Tue Mar 17, 04:30 | Fri Mar 20, 18:00 | Daily work. |
| hr\$ | All | 26 | Moves | F: | scx-hr\$ | \\\\BGR-FS02\\scx-hr\$ | F:\\scx\\hr | HR | 4 | Tue Mar 17, 04:30 | Fri Mar 20, 18:00 | Daily work. HR only. |
| payroll\$ | All | 17 | Moves | F: | scx-payroll\$ | \\\\BGR-FS02\\scx-payroll\$ | F:\\scx\\payroll | HR | 4 | Tue Mar 17, 04:30 | Fri Mar 20, 18:00 | Daily work. Payroll only. |
| forms | All | 2 | Moves | F: | scx-forms | \\\\BGR-FS02\\scx-forms | F:\\scx\\forms | Operations | 4 | Tue Mar 17, 04:30 | Fri Mar 20, 18:00 | Daily work. |
| dashcam | \\2025-08 to \\2025-11, unit-417 only | 24 | Moves | G: | scx-hold-route9\$ | \\\\BGR-FS02\\scx-hold-route9\$ | G:\\scx\\hold-route9\\dashcam | General counsel, Claims, Safety: read only | 1 | Fri Mar 13, 18:00 | None. Compare only, Fri Mar 20, 18:00 | LEGAL HOLD. All unit 417 video, August 1 to November 30, 2025. Copied first, checked file by file, never on the 180 day clean-up. |
| dashcam | \\incidents | 38 | Moves | G: | scx-hold-route9\$ | \\\\BGR-FS02\\scx-hold-route9\$ | G:\\scx\\hold-route9\\incidents | General counsel, Claims, Safety: read only | 1 | Fri Mar 13, 18:00 | None. Compare only, Fri Mar 20, 18:00 | Kept whole with the hold. It may have Route 9 video in it, and nobody has said which folders. |
| dashcam | \\2025-09, September 22 to 30, without unit-417 | 40 | Moves | G: | scx-dashcam\$ | \\\\BGR-FS02\\scx-dashcam\$ | G:\\scx\\dashcam\\2025-09 | Safety | 6 | Wed Mar 18, 19:30 | None. Compare only, Fri Mar 20, 18:00 | Still inside 180 days on March 21. About 40 GB: 9 days of 30. Can be deleted from March 29. |
| dashcam | \\2025-10 to \\2026-01, without unit-417 | 493 | Moves | G: | scx-dashcam\$ | \\\\BGR-FS02\\scx-dashcam\$ | G:\\scx\\dashcam | Safety | 6 | Wed Mar 18, 19:30 | None. Compare only, Fri Mar 20, 18:00 | Inside 180 days. Each month can go when its last day is 180 days old: October on April 29, the last of it on July 17. |
| dashcam | \\2025-08, and \\2025-09 to September 21, without unit-417 | 220 | Stays behind | - | - | - | - | Safety | - | - | - | Older than 180 days and not unit 417. |
| billing\_closed | All | 64 | Moves | G: | scx-billing-closed | \\\\BGR-FS02\\scx-billing-closed | G:\\scx\\billing\_closed | Billing | 6 | Wed Mar 18, 19:30 | None. Compare only, Fri Mar 20, 18:00 | 2012 to 2018, not opened since 2020. |
| tmsarchive | All | 38 | Moves | G: | scx-tmsarchive | \\\\BGR-FS02\\scx-tmsarchive | G:\\scx\\tmsarchive | Operations | 6 | Wed Mar 18, 19:30 | None. Compare only, Fri Mar 20, 18:00 | Last written 2021. Kept, records rule. |
| marketing\_old | All | 21 | Moves | G: | scx-marketing-old | \\\\BGR-FS02\\scx-marketing-old | G:\\scx\\marketing\_old | Sales | 6 | Wed Mar 18, 19:30 | None. Compare only, Fri Mar 20, 18:00 | Last written 2022. Kept, records rule. |
| photos | All | 11 | Moves | G: | scx-photos | \\\\BGR-FS02\\scx-photos | G:\\scx\\photos | Office | 6 | Wed Mar 18, 19:30 | None. Compare only, Fri Mar 20, 18:00 | Not daily work. Kept, records rule. |
| sqlbak | \\final | 9 | Moves | G: | scx-tms-final\$ | \\\\BGR-FS02\\scx-tms-final\$ | G:\\scx\\tms-final | IT | 1 | Fri Mar 13, 18:00 | None. Compare only, Fri Mar 20, 18:00 | The dump the TMS was converted from. Has the dispatch records for unit 417 as they stood on 12/31. |
| sqlbak | Everything except \\final | 196 | Stays behind | - | - | - | - | IT | - | - | - | Old nightly dumps, IT leftovers. \\final has the last state. See Holds before anything is wiped. |
| ghost | All | 233 | Stays behind | - | - | - | - | IT | - | - | - | PC images for Windows 7 and 10. IT leftovers. |
| profiles\$ | All | 142 | Stays behind | - | - | - | - | IT | - | - | - | Roaming profiles, switched off in 2022. IT leftovers. |
| wsus | All | 176 | Stays behind | - | - | - | - | IT | - | - | - | Windows updates, downloaded again when needed. |
| NETLOGON | All | 0.1 | Stays behind | - | - | - | - | IT | - | - | - | Login scripts of the St. Croix domain. Dwight sends George a copy first: the drive letters in use now are in there. |
| SYSVOL | All | 0.2 | Stays behind | - | - | - | - | IT | - | - | - | Part of the St. Croix domain controller, not files. |
| print\$ | All | 1.4 | Stays behind | - | - | - | - | IT | - | - | - | Printer drivers. |
| Total on SCX-FS1 |   | 4337.7 |   |   |   |   |   |   |   |   |   |   |
| Moves |   | 3369 |   |   |   |   |   |   |   |   |   |   |
| Stays behind |   | 968.7 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Volumes after**

| BGR-FS02 volumes after the move |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Used today is Arthur's figure of March 9. Added comes from the Share plan tab. Rule: no volume below 15 percent free. |   |   |   |   |   |   |   |   |   |   |
| Drive | Label | Size GB | Used today GB | Free today | Added GB | Used after GB | Free after GB | Free after | Room left above 15% GB | Rule met |
| E: | OPS | 8000 | 6050 | 0.2437 | 683 | 6733 | 1267 | 0.1584 | 67 | Yes |
| F: | DEPT | 12000 | 8360 | 0.3033 | 1805 | 10165 | 1835 | 0.1529 | 35 | Yes |
| G: | ARCHIVE | 20000 | 16040 | 0.198 | 881 | 16921 | 3079 | 0.154 | 79 | Yes |
| Total |   | 40000 | 30450 |   | 3369 | 33819 | 6181 |   |   |   |
| It only just fits |   |   |   |   |   |   |   |   |   |   |
| Everything people work in comes to 2,488 GB, and E: and F: together have 2,590 GB above the 15 percent line. That is why home folders and safety files are on E:, and dock photos before 2025 are on G:. Nothing more from St. Croix fits on F:. |   |   |   |   |   |   |   |   |   |   |
| What fills it up |   |   |   |   |   |   |   |   |   |   |
| POD uploads through the web site were 1.4 GB in two weeks (March 9 log), about 3 GB a month onto F:. That alone stays inside the limit to July. Our own growth on F: is not in the figures I was given, so look at F: every Monday until the July budget. |   |   |   |   |   |   |   |   |   |   |
| What empties G: again |   |   |   |   |   |   |   |   |   |   |
| Dash-cam months reach 180 days from March 29 to July 17. Deleting them, not the hold, gives back about 530 GB. |   |   |   |   |   |   |   |   |   |   |
| The estimate in here |   |   |   |   |   |   |   |   |   |   |
| September 22 to 30 dash-cam is put at 40 GB: 134 GB without unit 417, times 9 days of 30. If it is more, G: has the room shown above. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Copy schedule**

| Copy schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A. Williams. Line from Downeast to Bangor: 100 Mb/s, copy jobs held to 40 Mb/s Mon-Fri 06:00-18:00.  100 Mb/s is 45 GB an hour, 40 Mb/s is 18. |   |   |   |   |   |   |
| Job | What | Size GB | Starts | Done by | Planned at | Commands, run on BGR-FS02 |
| 1 | Legal hold, TMS dump | 71 | Fri Mar 13, 18:00 | Fri Mar 13, 20:30 | 70% of line | robocopy "\\\\SCX-FS1\\dashcam\\2025-08\\unit-417" "G:\\scx\\hold-route9\\dashcam\\2025-08\\unit-417" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\hold.log<br>robocopy "\\\\SCX-FS1\\dashcam\\2025-09\\unit-417" "G:\\scx\\hold-route9\\dashcam\\2025-09\\unit-417" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 … |
| 2 | Imaging | 1385 | Fri Mar 13, 20:30 | Mon Mar 16, 16:30 | 50% of line | robocopy "\\\\SCX-FS1\\bolimg\$" "F:\\scx\\bolimg" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\bolimg.log |
| 3 | Operations, EDI | 349 | Mon Mar 16, 16:30 | Tue Mar 17, 04:30 | 70% of line | robocopy "\\\\SCX-FS1\\dispatch" "E:\\scx\\dispatch" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\dispatch.log<br>robocopy "\\\\SCX-FS1\\linehaul" "E:\\scx\\linehaul" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\linehaul.log<br>robocopy "\\\\SCX-FS1\\maintenance" … |
| 4 | Billing, claims, sales, HR, payroll, forms | 420 | Tue Mar 17, 04:30 | Wed Mar 18, 01:30 | 70% of line | robocopy "\\\\SCX-FS1\\billing" "F:\\scx\\billing" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\billing.log<br>robocopy "\\\\SCX-FS1\\claims" "F:\\scx\\claims" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\claims.log<br>robocopy "\\\\SCX-FS1\\customers" "F:\\scx\\customers" /E … |
| 5 | Safety, driver files, current dock photos, home folders | 334 | Wed Mar 18, 01:30 | Wed Mar 18, 19:30 | 70% of line | robocopy "\\\\SCX-FS1\\safety" "E:\\scx\\safety" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\safety.log<br>robocopy "\\\\SCX-FS1\\driverfiles" "E:\\scx\\driverfiles" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\driverfiles.log<br>robocopy "\\\\SCX-FS1\\users\$" "E:\\scx\\users" … |
| 6 | Archive: dash-cam, old dock photos, closed years | 810 | Wed Mar 18, 19:30 | Fri Mar 20, 04:30 | 70% of line | robocopy "\\\\SCX-FS1\\dockphotos\\2019" "G:\\scx\\dockphotos-old\\2019" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\dockphotos-old.log<br>robocopy "\\\\SCX-FS1\\dockphotos\\2020" "G:\\scx\\dockphotos-old\\2020" /E /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP … |
|   | Total | 3369 |   |   |   |   |
| Final | Final copies |   | Starts | Done by |   | Commands |
| F1 | Daily-work shares. First set them read only on SCX-FS1. /MIR makes the new copy match, deletions included. |   | Fri Mar 20, 18:00 | Sat Mar 21, 06:00 |   | robocopy "\\\\SCX-FS1\\dispatch" "E:\\scx\\dispatch" /MIR /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\dispatch.log<br>robocopy "\\\\SCX-FS1\\linehaul" "E:\\scx\\linehaul" /MIR /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\linehaul.log<br>robocopy "\\\\SCX-FS1\\maintenance" … |
| F2 | Imaging and EDI, catch up with the week, so that recent PODs are there when SCX-APP1 switches over at 06:00. |   | Fri Mar 20, 18:00 | Sat Mar 21, 05:00 |   | Same two commands as F3 |
| F3 | Imaging and EDI, what SCX-WEB1 took in up to the web move. Never /MIR: SCX-APP1 is writing to the new copy by then. |   | Sat Mar 21, 07:00 | Sat Mar 21, 12:00 |   | robocopy "\\\\SCX-FS1\\edi\$" "E:\\scx\\edi" /E /XO /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\edi.log<br>robocopy "\\\\SCX-FS1\\bolimg\$" "F:\\scx\\bolimg" /E /XO /COPY:DAT /DCOPY:DAT /MT:32 /R:1 /W:2 /NP /LOG+:C:\\scxcopy\\bolimg.log |
| F4 | The same two again, for anyone who was still reaching SCX-WEB1 over the weekend. |   | Sun Mar 22, 16:00 | Sun Mar 22, 17:00 |   | Same two commands as F3 |
| F5 | Hold and archive: list differences, copy nothing. The list must be empty. |   | Fri Mar 20, 18:00 | Fri Mar 20, 20:00 |   | Same commands as jobs 1 and 6, with /L added at the end |
| Why it has to start Friday, March 13 |   |   |   |   |   |   |
| 3,369 GB does not fit in the window. From Friday 18:00 to Sunday 18:00 the line carries 2,160 GB at most. |   |   |   |   |   |   |
| How the times were worked out |   |   |   |   |   |   |
| Planned at half the line speed for the imaging files (11.4 million small ones) and 70 percent for the rest, one job after another. At full line speed it would be done by Tuesday morning, March 17. The old mail going to MBX01 may share this line. If job 2 is not finished by Tuesday morning, March … |   |   |   |   |   |   |
| Dates on the dash-cam files |   |   |   |   |   |   |
| /MAXAGE:20250922 goes by the date on the file. Look at a few September files first. If the dates are copy dates and not recording dates, pick the days by name instead. |   |   |   |   |   |   |
| Permissions |   |   |   |   |   |   |
| The commands bring no permissions across, because the St. Croix groups are not in our domain as far as I know. Set the rights on each new share from the "Who uses it" column. For hr\$, payroll\$ and users\$ do it before job 4 starts, so they are never open. |   |   |   |   |   |   |

**Sheet: Drive letters**

| Drive letters: old path to new path |   |   |   |   |
|---|---|---|---|---|
| G. Young, Saturday, March 21, after final copy F1. Final names. The letters in use now are in the login scripts on \\\\SCX-FS1\\NETLOGON, which I was not given. |   |   |   |   |
| Letter now | Old path | New path | Who | Note |
|   | \\\\SCX-FS1\\dispatch | \\\\BGR-FS02\\scx-dispatch | Operations |   |
|   | \\\\SCX-FS1\\linehaul | \\\\BGR-FS02\\scx-linehaul | Operations |   |
|   | \\\\SCX-FS1\\maintenance | \\\\BGR-FS02\\scx-maintenance | Shop |   |
|   | \\\\SCX-FS1\\shop | \\\\BGR-FS02\\scx-shop | Shop |   |
|   | \\\\SCX-FS1\\safety | \\\\BGR-FS02\\scx-safety | Safety |   |
|   | \\\\SCX-FS1\\driverfiles | \\\\BGR-FS02\\scx-driverfiles | Safety |   |
|   | \\\\SCX-FS1\\users\$ | \\\\BGR-FS02\\scx-users\$ | All | One folder per person: \\\\BGR-FS02\\scx-users\$\\name |
|   | \\\\SCX-FS1\\dockphotos | \\\\BGR-FS02\\scx-dockphotos | Claims | Keep the letter on this one. |
|   | \\\\SCX-FS1\\dockphotos | \\\\BGR-FS02\\scx-dockphotos-old | Claims | 2019 to 2024, read only. Second letter or a shortcut. |
|   | \\\\SCX-FS1\\billing | \\\\BGR-FS02\\scx-billing | Billing |   |
|   | \\\\SCX-FS1\\claims | \\\\BGR-FS02\\scx-claims | Claims |   |
|   | \\\\SCX-FS1\\customers | \\\\BGR-FS02\\scx-customers | Sales |   |
|   | \\\\SCX-FS1\\rates | \\\\BGR-FS02\\scx-rates | Sales |   |
|   | \\\\SCX-FS1\\hr\$ | \\\\BGR-FS02\\scx-hr\$ | HR |   |
|   | \\\\SCX-FS1\\payroll\$ | \\\\BGR-FS02\\scx-payroll\$ | HR |   |
|   | \\\\SCX-FS1\\forms | \\\\BGR-FS02\\scx-forms | Operations |   |
|   | \\\\SCX-FS1\\dashcam | \\\\BGR-FS02\\scx-hold-route9\$ | General counsel, Claims, Safety: read only | Legal hold, read only. No letter. Counsel, Claims and Safety by path. |
|   | \\\\SCX-FS1\\dashcam | \\\\BGR-FS02\\scx-dashcam\$ | Safety | Read only. |
|   | \\\\SCX-FS1\\billing\_closed | \\\\BGR-FS02\\scx-billing-closed | Billing | Read only. |
|   | \\\\SCX-FS1\\tmsarchive | \\\\BGR-FS02\\scx-tmsarchive | Operations | Read only. |
|   | \\\\SCX-FS1\\marketing\_old | \\\\BGR-FS02\\scx-marketing-old | Sales | Read only. |
|   | \\\\SCX-FS1\\photos | \\\\BGR-FS02\\scx-photos | Office | Read only. |
| Not for staff |   |   |   |   |
| scx-bolimg\$ and scx-edi\$ are for SCX-APP1 (and Billing, if they open scans directly today). scx-tms-final\$ is for IT. |   |   |   |   |
| Typed paths and shortcuts |   |   |   |   |
| \\\\SCX-FS1\\ stops working when the rack goes. An alias for the old server name would not help: billing, claims, dispatch, forms, hr\$, maintenance, payroll\$, rates, safety and users\$ are already names of our own shares on BGR-FS02. That is also why every new name starts with scx-. |   |   |   |   |

**Sheet: Holds**

| Legal hold: Route 9 collision, November 12, 2025 |   |   |   |   |
|---|---|---|---|---|
| Counsel's letter of December 8, in force. Nothing covered by it is deleted until counsel says so in writing. |   |   |   |   |
| What | Where it is now | Where it goes | Who | By |
| Dash-cam of unit 417, August 1 to November 30, 2025 (24 GB) | \\\\SCX-FS1\\dashcam\\2025-08 to 2025-11\\unit-417 | \\\\BGR-FS02\\scx-hold-route9\$\\dashcam | A. Williams | Copied first, Fri Mar 13, 18:00 |
| Incident folders, whole (38 GB) | \\\\SCX-FS1\\dashcam\\incidents | \\\\BGR-FS02\\scx-hold-route9\$\\incidents | A. Williams | Fri Mar 13, 18:00 |
| Check: Get-FileHash on every file at both ends, list kept with the copy |   | G:\\scx\\hold-route9\\hashes.csv | A. Williams | Mon Mar 16, 12:00 |
| The old video clean-up job on SCX-FS1 stays off. Dwight meant to turn it back on after the move; it would delete unit 417 | Scheduled task on SCX-FS1 | Not set up on BGR-FS02 for scx-hold-route9\$ | D. Howell | Now |
| Dispatch and maintenance records for unit 417: a frozen copy, so daily work cannot change them. Grace to say which files | dispatch, maintenance, shop, linehaul | \\\\BGR-FS02\\scx-hold-route9\$\\records | G. Bergstrom, A. Williams | Thu Mar 19 |
| TMS as it stood on December 31 (9 GB) | \\\\SCX-FS1\\sqlbak\\final | \\\\BGR-FS02\\scx-tms-final\$ | A. Williams | Fri Mar 13, 18:00 |
| The disks of SCX-FS1 are not wiped or scrapped until counsel has agreed in writing to what was left behind. The nightly TMS dumps may go back to last fall | In the rack at Downeast | Janice to decide, see the cover note | J. Payne | Before the rack is pulled |

## 5-cover-note-St-Croix-cutover.docx

[Open the file](output/5-cover-note-St-Croix-cutover.docx) · Word document, 40 KB

To: Janice Payne March 12, 2026

The build is finished, but it has not been loaded anywhere, so George runs the syntax checks in each file first. The weekend only works if two things start now: **copying on Friday the 13th at 18:00**, and **the name server change on Monday the 16th**. I planned for the rack to go Sunday night as you told Downeast, but I recommend moving that to Friday the 27th (decision 1).

#### What happens when

| **Day**        | **Time** | **Who**             | **What**                                                                                                                                                                                                                                                                                                                             |
|----------------|----------|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Fri Mar 13** | Morning  | Dwight              | Downeast ticket, due Tuesday: the spare mail server must deliver to the name mail.stcroixexpress.com, not to MAIL1's address; TTL on MX, mail and the bare name down to 300. He leaves the dash-cam clean-up job off.                                                                                                                |
|                | By 17:00 | George, Lisa        | Shared mailboxes exist. MBX01 limit up from 25 to 40 MB. M. Levesque's new mailbox renamed to mjlevesque@.                                                                                                                                                                                                                           |
|                | 18:00    | Arthur              | Copying starts, legal hold first. All 3,369 GB will not fit in the weekend; the line carries 2,160.                                                                                                                                                                                                                                  |
| **Mon Mar 16** | 09:00    | George, then Dwight | George loads the interim zone (file 1a). Dwight points the domain at ns1 and ns2. **Last safe moment: Tuesday 06:00.** Old answers live up to 96 hours.                                                                                                                                                                              |
| **Wed Mar 18** | By 17:00 | Ngozi               | Asks Quoddy and Harbor Cold if they send to a host name or to a fixed address. A fixed address will not follow us. Asks Millbrook and Hearthstone how they send; neither shows in two weeks of logs.                                                                                                                                 |
|                | By 17:00 | George, Arthur      | Certificate and file 2 on edge01, checked before anything points at it. Arthur gives APP1 its rights on the two new shares it uses (listed in file 2a).                                                                                                                                                                              |
|                | By 17:00 | Dwight              | Answers: what picks up files from edi\$\in and bolimg\$\\incoming? Do St. Croix PCs still log on to FS1? It is also their domain controller, so if they do, the rack cannot go yet. Which TLS version does each EDI partner use? Does anyone use intranet.stcroixexpress.com? Sends George the login scripts, for the drive letters. |
|                | By 17:00 | Gloria              | Does our driving-feedback page read the unit number (?unit=)? Does /pay work for St. Croix invoices?                                                                                                                                                                                                                                 |
| **Thu Mar 19** | By 17:00 | Grace, Arthur       | Grace names unit 417's dispatch and maintenance records. Arthur makes a frozen copy.                                                                                                                                                                                                                                                 |
| **Fri Mar 20** | 18:00    | Arthur              | St. Croix shares go read only. Final copy, done by Saturday 06:00.                                                                                                                                                                                                                                                                   |
| **Sat Mar 21** | 06:00    | George              | In this order: mx1 and mx2 (file 3), web.config on APP1 (2a), DNS (1b). Then the tests in each file, with a copier scan at every terminal. WEB1 and MAIL1 stay on. Ngozi watches for each partner's first file.                                                                                                                      |
|                | 07:00    | Arthur              | Last imaging and EDI files from WEB1. When done, George sets drive letters.                                                                                                                                                                                                                                                          |
| **Sun Mar 22** | 16:00    | Arthur, George      | Last catch-up copy. Late mail on MAIL1 is moved over.                                                                                                                                                                                                                                                                                |
|                | 18:00    | Janice              | **Rack go or no-go.** Go only if all eight active EDI partners show on edge01 and none on WEB1, copies match, Downeast has confirmed the ticket, and no PC needs FS1.                                                                                                                                                                |
| **Mon Mar 23** | 04:00    | George              | Dispatch starts. He checks refused mail daily for two weeks and adds any real address.                                                                                                                                                                                                                                               |
| **Tue Mar 31** | Before   | Dwight              | Registrar account moved to us. It is in his name and this is his last day. Lisa says who takes his mail.                                                                                                                                                                                                                             |

#### Calls I made

- **Gloria's redirects, or no dead links (Bradley).** No dead links. Four of her addresses are not pages on our site (About, residential, Presque Isle, claim form), so I used the nearest real page. The others land where she wanted, in one hop. Her "send the rest to the home page" would have broken tracking (2,557 visits in two weeks), fuel, pickup, the trailer decals and seven more, so those go to their own pages.

- **No wildcard (George), or no lost mail (Bradley).** No wildcard. I went through 30 days of mail and listed the ten unlisted addresses that get real mail, about 300 messages, among them customers' remittances and Pine Tree's load tenders, which have a 60 minute deadline and now go to Calais dispatch with a copy to the front desk. Rarer ones may still bounce; that is what the daily check is for.

- **Lisa's list.** K. Theriault bounces, as she asked; six customers wrote there last month. Sprague and Gillespie forward to each other and both have left, so L. Carver gets both.

- **Clashes with our own addresses.** Mail for Bradley, R. Cyr and Houlton dispatch would have gone to Safety, the Bangor dock and Bangor dispatch because of old entries on mx1. I take those three out. mlevesque@ stays with M. Ouellette, who still uses it.

- **Dash-cam.** Dwight calls it safe to leave behind. It is not: unit 417 is under counsel's letter, and the rest is kept 180 days. We take 595 GB and leave 220.

- **Disk space.** Every volume stays above 15 percent: E: 15.8, F: 15.3, G: 15.4. To get there, home folders go on E: and dock photos before 2025 on G:, where the first look takes up to 20 minutes. 969 GB stays behind.

- **St. Croix mail is landing in quarantine now.** At least one customer has written to say so. The domain's SPF record is over the lookup limit, and the interim zone fixes it on Monday.

- **Two files you did not ask for.** 1a is the interim zone: Downeast gives mail a 48 hour TTL and does not work weekends, so the domain has to be ours days earlier. 2a is the web.config for APP1. Dwight's copy reads its files from FS1 and would refuse every EDI partner once they come through edge01.

- **Large mail.** mx1 takes 15 MB and MBX01 takes 25. St. Croix customers send PODs up to 34 MB, 57 over our limit in 30 days, so both limits go up.

- **Names that stop on Saturday:** webmail, imap, autodiscover, vpn, ftp, dev, oldwww, lync and intranet. None is a customer address.

#### What I need you to decide

1.  **Move the rack to Friday, March 27? By Friday the 13th.** I recommend yes. The contract is paid to the 31st, so it costs nothing. The cutover itself stays on Saturday. If the rack goes Sunday, there is no way back on Monday, the first real working day, and a partner on a fixed address goes dead. If you keep Sunday, tell Downeast it waits for your call at 18:00.

2.  **Let Fundy Paper and Quoddy Seafoods post EDI on port 80 until June 30? By Wednesday the 18th.** I recommend yes; it is in the file. Both do so today and would fail on a redirect, and their contracts give them until then. If no, George removes two lines and their EDI stops.

3.  **Keep the disks from SCX-FS1? Before the rack goes.** I recommend yes, locked up in Bangor until counsel agrees in writing to what was left behind.

4.  **Buy another DigiCert certificate? By May 1.** The current one ends June 14 and EDI runs to September 30. Our usual Let's Encrypt is free, but older partner software may not trust it. I recommend buying.

**What I tested.** I had no nginx, BIND or Postfix to load these into. Instead I replayed the web log (10,466 requests) and the mail log (6,585 messages) against the rules and every one came out as intended.
