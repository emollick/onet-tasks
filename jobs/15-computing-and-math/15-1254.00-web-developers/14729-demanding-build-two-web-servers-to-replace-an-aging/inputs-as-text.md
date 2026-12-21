# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ITS-STD-031\_web\_server\_baseline\_rev4.docx

[Open the file](inputs/ITS-STD-031_web_server_baseline_rev4.docx) · Word document, 38 KB

| Revision   | 4                                                                                                        |
|------------|----------------------------------------------------------------------------------------------------------|
| Effective  | 17 February 2026                                                                                         |
| Owner      | Victoria Daniels, Information Security                                                                   |
| Applies to | Any server that terminates HTTP or HTTPS for Mission Reach Foodservice, its branches or its subsidiaries |
| Replaces   | rev 3 (CentOS 7 / httpd)                                                                                 |

#### 1. Operating system

1.1 RHEL 9, minimal install, built from the internal mirror by kickstart. Hand-built servers are not accepted into production.

1.2 SELinux enforcing, targeted policy. Permissive domains count as disabled.

1.3 System-wide crypto policy DEFAULT. Any other policy or subpolicy is a variance (section 7).

1.4 Disk layout follows the current template for the server type.

1.5 firewalld on, default deny inbound. Open only the ports a server needs, only to the sources that need them.

1.6 SSH by key only, no root login, reachable from 10.60.5.0/24.

1.7 auditd, chronyd and rsyslog enabled. Security errata applied before go-live and monthly after that.

#### 2. Web server software

2.1 nginx from AppStream, module stream 1.24. Vulnerability scanning and patch windows are set up for that stream. No third-party builds or modules.

2.2 Worker processes run unprivileged under the packaged systemd unit.

2.3 No version strings in headers or error pages.

2.4 A request for a hostname we do not publish gets no site content.

2.5 Dotfiles and version-control directories are never served.

#### 3. TLS

3.1 TLS 1.2 and 1.3 only on any listener that can be reached from outside.

3.2 Cipher suites come from the system policy (PROFILE=SYSTEM). Do not keep hand-written cipher lists in site files.

3.3 HTTP/2 enabled for browser traffic.

3.4 Plain HTTP redirects to HTTPS.

#### 4. Response headers

The following are sent on every HTTPS response to a browser or client, error pages and redirects included:

Strict-Transport-Security: max-age=31536000

X-Content-Type-Options: nosniff

X-Frame-Options: SAMEORIGIN

Referrer-Policy: strict-origin-when-cross-origin

includeSubDomains is not used, some names under the domain are hosted by others.

#### 5. Access control

5.1 Administrative paths are limited to internal addresses. The address tested is the address of the person or device making the request.

5.2 Status and metrics pages are limited to 10.60.5.0/24 or localhost.

#### 6. Logging

6.1 Access logs record the originating client address, hostname, request, status, bytes, duration, TLS protocol and cipher.

6.2 90 days kept on the server, rotated daily and compressed.

6.3 Access, error, secure and audit logs forwarded to the collector over TLS.

#### 7. Variances

7.1 A variance is asked for by the system owner and approved in writing by Information Security before the server takes production traffic. Verbal approvals do not count.

7.2 A request names the clause, the systems or parties affected, the reason, the compensating controls and an end date no more than 180 days out.

7.3 For clause 3.1 the following are required as a minimum: the weaker protocol is offered on an IP address that serves nothing else, the listener accepts only the known source networks, and use is logged so that it can be seen to fall to zero.

7.4 Allow two working days for a decision.

#### Revision history

| Rev | Date        | Change                                                                  |
|-----|-------------|-------------------------------------------------------------------------|
| 1   | Aug 2017    | First issue                                                             |
| 2   | May 2019    | TLS 1.2 recommended, header list added                                  |
| 3   | Nov 2021    | Log retention 30 to 90 days                                             |
| 4   | 17 Feb 2026 | RHEL 9 and nginx. TLS 1.0 and 1.1 withdrawn. Variance section rewritten |

## RE\_what\_sits\_behind\_web01.eml

[Open the file](inputs/RE_what_sits_behind_web01.eml) · email, 4 KB

```
From: Jin Harris <jin.harris@missionreachfoods.com>
To: Diana Bergstrom <diana.bergstrom@missionreachfoods.com>
Cc: Sven Crabtree <sven.crabtree@missionreachfoods.com>, Tammy Phillips <tammy.phillips@missionreachfoods.com>, Igor Pena <igor.pena@missionreachfoods.com>, Danielle Lockhart <danielle.lockhart@missionreachfoods.com>
Date: Fri, 10 Jul 2026 16:47:22 -0500
Subject: Re: Fwd: what sits behind web01 (round-up for the new web boxes)

Diana,

Got something back from everybody, so here it is in one place. Replies are
pasted in as I got them, mine first.

Ground rule from my side: app code is frozen from today until 1 September
for the fall price file work. If something behind the web tier would have
to change to make the new boxes happy, it isn't going to change before then.

ORDERS  (10.60.30.21 and .22, Tomcat 9)
  - jvmRoute is ord1 on .21 and ord2 on .22. The cookie is JSESSIONID, looks
    like 5E1C...A9.ord2.
  - The cart lives in memory on whichever Tomcat started the session. The two
    don't share sessions. A big school district cart can be 300 lines and
    two hours of somebody's day.
  - Tomcat reads X-Forwarded-For and X-Forwarded-Proto. The audit trail on
    price overrides takes its client address from there.
  - Invoices and statements are PDFs under /invoices/ and /statements/, made
    by the app after it checks who's asking. Not files on disk.
  - /reports/statement-run is AR's month end job. The browser sits there
    until the whole thing is built and then gets one PDF. Nothing comes
    down the wire before that. It's ugly, we know.
  - /admin/ is pricing and credit, office and VPN only.

LIVE TRUCKS  (10.60.30.41, node)
  - websocket at /live/ws, used from the orders site. Server pings every
    90 seconds. Customers leave it open on a screen all day.

CATALOGUE  (10.60.30.31)
  - Port 9000 serves from its root, so /products/10432 outside is /10432 to
    the app. Photos come from the same place, /products/10432/photo.jpg.
  - Item numbers are whatever the manufacturer uses, and some have a slash
    in them. Links have it encoded and the router in the app wants it that
    way: 1%2F2-PAN-4 is one segment.
  - feed.xml is a file, the nightly job drops it in the site folder.

DAM / VENDORS  (10.60.30.51)
  - Manufacturers push image and video batches, mostly before 7 in the
    morning. App refuses a batch over 4 GB. It checks the size itself.

Jin

> --- Tammy Phillips, Thu 9 Jul ---
> EDI gateway is on .61:8200. Six partners live, partners.csv has them and
> their current certs are in partner-client-certs.pem. The gateway picks the
> account by comparing X-Client-DN to identity_on_file, character for
> character, nothing clever. Two of them also send ERP_Site and the gateway
> splits the docs on that.
> Anything that needs a partner to change their end goes through me. Lead
> times in the sheet are the real ones, I've been burned.

> --- Igor Pena, Thu 9 Jul ---
> handhelds: 143 CN51s on the trucks. win mobile 6.5, last OS update was
> 2018, there is no newer one. they post signatures and dock photos to
> https://pod.missionreachfoods.com. address is baked in the image and
> every unit would have to come in to the depot to change it.
> replacements (zebra TC58) are bought. rollout runs 24 Aug thru 13 Nov,
> branch by branch, SA last. new app uses the same address.
> if pod is down at 4:30am the trucks go out on paper and I get the call

> --- Danielle Lockhart, Wed 8 Jul ---
> Website publishes from CI (10.60.5.31) over rsync/ssh as user deploy into
> /data/www on web01. I can point it at two servers, just send me the names
> and tell me when. Same deploy key is fine.
> legacy.map is ours. We still get a lot of hits off the old flyer QR codes
> so please keep those going. The ones with utm tags on the end feed the
> campaign report.
> Catering, recipes and the order guide are the busiest pages on the site.

--
Jin Harris
Application Services, Mission Reach Foodservice
```

## haproxy.cfg

[Open the file](inputs/haproxy.cfg) · CFG file, 2 KB

```
# lb-edge-a / lb-edge-b   /etc/haproxy/haproxy.cfg     HAProxy 2.8
# owner: network (P. Kim)                              rev 2026-07-09
# public VIPs float between the pair with keepalived. inside legs:
#   lb-edge-a 10.60.20.4      lb-edge-b 10.60.20.5
# tcp only, certs live on the web nodes

global
    log /dev/log local0
    maxconn 40000
    user haproxy
    group haproxy
    daemon
    stats socket /run/haproxy/admin.sock mode 660 level admin

defaults
    log     global
    mode    tcp
    option  tcplog
    option  dontlognull
    timeout connect 5s
    timeout client  300s
    timeout server  300s
    timeout check   3s
    retries 2

# ------------------------------------------------ www orders api vendors
frontend fe_http
    bind 203.0.113.40:80
    default_backend be_http

frontend fe_https
    bind 203.0.113.40:443
    default_backend be_https

backend be_http
    balance roundrobin
    option httpchk GET /healthz
    http-check expect status 200
    default-server check port 8081 inter 5s fall 3 rise 2
    server web-p1 10.60.20.11:80 send-proxy
    server web-p2 10.60.20.12:80 send-proxy

backend be_https
    balance roundrobin
    option httpchk GET /healthz
    http-check expect status 200
    default-server check port 8081 inter 5s fall 3 rise 2
    server web-p1 10.60.20.11:443 send-proxy
    server web-p2 10.60.20.12:443 send-proxy

# ------------------------------------------------ second address
# .41 came with the block. wired through to 8443 on both nodes, nothing in DNS for it yet,
# use it or don't. down in the checks until something answers /healthz  -pk
frontend fe_alt
    bind 203.0.113.41:443
    default_backend be_alt

backend be_alt
    balance roundrobin
    option httpchk GET /healthz
    http-check expect status 200
    default-server check port 8081 inter 5s fall 3 rise 2
    server web-p1 10.60.20.11:8443 send-proxy
    server web-p2 10.60.20.12:8443 send-proxy

listen stats
    bind 10.60.5.4:8404
    mode http
    stats enable
    stats uri /
```

## httpd.conf

[Open the file](inputs/httpd.conf) · CONF file, 2 KB

```
# web01:/etc/httpd/conf/httpd.conf
# CentOS 7.9, httpd-2.4.6-99.el7.centos.1
# 2014-11-03 initial build (rm)
# 2019-02-18 SC  LogFormat: added proto/cipher/sni, %I %D
# 2021-06-30 SC  Timeout back up to 600 after the AR statement thing

ServerRoot "/etc/httpd"
Listen 80

Include conf.modules.d/*.conf

User apache
Group apache
ServerAdmin webmaster@missionreachfoods.com
ServerName web01.missionreachfoods.com:80

<Directory />
    AllowOverride none
    Require all denied
</Directory>

DocumentRoot "/data/www/site"

<Directory "/data/www">
    AllowOverride None
    Require all granted
</Directory>

<IfModule dir_module>
    DirectoryIndex index.html
</IfModule>

<Files ".ht*">
    Require all denied
</Files>
<DirectoryMatch "/\.(git|svn)">
    Require all denied
</DirectoryMatch>

Timeout 600
KeepAlive On
MaxKeepAliveRequests 200
KeepAliveTimeout 5

<IfModule mpm_event_module>
    ServerLimit           16
    ThreadsPerChild       64
    MaxRequestWorkers   1024
</IfModule>

# %I and %O need mod_logio. %D is microseconds. %t is when the request came in;
# lines land in the file when the request finishes
LogFormat "%h %l %u %t \"%r\" %>s %b %I %D %{SSL_PROTOCOL}x %{SSL_CIPHER}x \"%{SSL_TLS_SNI}x\" %v \"%{User-agent}i\"" ssl_ext
LogFormat "%h %l %u %t \"%r\" %>s %b" common
ErrorLog "logs/error_log"
LogLevel warn
CustomLog "logs/access_log" common

ServerTokens Prod
ServerSignature Off
TraceEnable Off

AddDefaultCharset UTF-8
TypesConfig /etc/mime.types
AddType application/vnd.ms-fontobject .eot
AddType font/woff2 .woff2

<IfModule mod_deflate.c>
    AddOutputFilterByType DEFLATE text/html text/css text/plain application/javascript application/json image/svg+xml text/xml application/xml
</IfModule>

EnableSendfile on

#<Location /balancer-manager>
#    SetHandler balancer-manager
#    Require ip 10.60.5.0/24
#</Location>

# vhosts.conf and nothing else lives in here now
IncludeOptional conf.d/*.conf
```

## legacy.map

[Open the file](inputs/legacy.map) · MAP file, 21 KB

```
# /etc/httpd/maps/legacy.map
# RewriteMap txt: for www  -  old path  new path   (D. Lockhart's team owns the content)
# keys are looked up lowercased

# 2014 site move (old .aspx catalogue)
/catalog/dairy/default.aspx    /categories/dairy
/catalog/dairy/milk.aspx /categories/dairy/milk
/catalog/dairy/butter.aspx /categories/dairy/butter
/catalog/dairy/cheese-shredded.aspx  /categories/dairy/cheese-shredded
/catalog/dairy/cheese-sliced.aspx  /categories/dairy/cheese-sliced
/catalog/dairy/eggs-shell.aspx /categories/dairy/eggs-shell
/catalog/dairy/eggs-liquid.aspx    /categories/dairy/eggs-liquid
/catalog/dairy/cream-heavy.aspx    /categories/dairy/cream-heavy
/catalog/dairy/sour-cream.aspx /categories/dairy/sour-cream
/catalog/dairy/yogurt-bulk.aspx    /categories/dairy/yogurt-bulk
/catalog/produce/default.aspx    /categories/produce
/catalog/produce/avocado.aspx /categories/produce/avocado
/catalog/produce/onion-yellow.aspx /categories/produce/onion-yellow
/catalog/produce/onion-red.aspx    /categories/produce/onion-red
/catalog/produce/tomato-roma.aspx /categories/produce/tomato-roma
/catalog/produce/jalapeno.aspx  /categories/produce/jalapeno
/catalog/produce/cilantro.aspx    /categories/produce/cilantro
/catalog/produce/lime.aspx    /categories/produce/lime
/catalog/produce/potato-russet.aspx /categories/produce/potato-russet
/catalog/produce/lettuce-shred.aspx    /categories/produce/lettuce-shred
/catalog/produce/cabbage.aspx /categories/produce/cabbage
/catalog/meat/default.aspx /categories/meat
/catalog/meat/brisket.aspx    /categories/meat/brisket
/catalog/meat/fajita-inside.aspx  /categories/meat/fajita-inside
/catalog/meat/fajita-outside.aspx /categories/meat/fajita-outside
/catalog/meat/ground-chuck.aspx /categories/meat/ground-chuck
/catalog/meat/pork-shoulder.aspx    /categories/meat/pork-shoulder
/catalog/meat/chorizo.aspx /categories/meat/chorizo
/catalog/meat/chicken-thigh.aspx /categories/meat/chicken-thigh
/catalog/meat/chicken-wing.aspx /categories/meat/chicken-wing
/catalog/meat/menudo-cut.aspx /categories/meat/menudo-cut
/catalog/dry-goods/default.aspx /categories/dry-goods
/catalog/dry-goods/masa-harina.aspx  /categories/dry-goods/masa-harina
/catalog/dry-goods/pinto-beans.aspx /categories/dry-goods/pinto-beans
/catalog/dry-goods/rice-long-grain.aspx /categories/dry-goods/rice-long-grain
/catalog/dry-goods/flour-ap.aspx /categories/dry-goods/flour-ap
/catalog/dry-goods/sugar-granulated.aspx    /categories/dry-goods/sugar-granulated
/catalog/dry-goods/salt-kosher.aspx /categories/dry-goods/salt-kosher
/catalog/dry-goods/chile-ancho.aspx /categories/dry-goods/chile-ancho
/catalog/dry-goods/chile-guajillo.aspx /categories/dry-goods/chile-guajillo
/catalog/dry-goods/cornmeal.aspx    /categories/dry-goods/cornmeal
/catalog/paper/default.aspx /categories/paper
/catalog/paper/napkin-dinner.aspx /categories/paper/napkin-dinner
/catalog/paper/napkin-bev.aspx  /categories/paper/napkin-bev
/catalog/paper/foil-18.aspx /categories/paper/foil-18
/catalog/paper/film-24.aspx /categories/paper/film-24
/catalog/paper/cup-foam-16.aspx /categories/paper/cup-foam-16
/catalog/paper/cup-hot-12.aspx /categories/paper/cup-hot-12
/catalog/paper/lid-dome.aspx /categories/paper/lid-dome
/catalog/paper/clamshell-9.aspx /categories/paper/clamshell-9
/catalog/paper/bag-sack-8.aspx /categories/paper/bag-sack-8
/catalog/janitorial/default.aspx /categories/janitorial
/catalog/janitorial/degreaser.aspx /categories/janitorial/degreaser
/catalog/janitorial/sanitizer-quat.aspx  /categories/janitorial/sanitizer-quat
/catalog/janitorial/bleach.aspx /categories/janitorial/bleach
/catalog/janitorial/mop-head.aspx  /categories/janitorial/mop-head
/catalog/janitorial/liner-44.aspx /categories/janitorial/liner-44
/catalog/janitorial/liner-60.aspx  /categories/janitorial/liner-60
/catalog/janitorial/glove-nitrile.aspx /categories/janitorial/glove-nitrile
/catalog/janitorial/towel-roll.aspx /categories/janitorial/towel-roll
/catalog/smallwares/default.aspx /categories/smallwares
/catalog/smallwares/hotel-pan-full.aspx  /categories/smallwares/hotel-pan-full
/catalog/smallwares/hotel-pan-half.aspx /categories/smallwares/hotel-pan-half
/catalog/smallwares/tongs-12.aspx  /categories/smallwares/tongs-12
/catalog/smallwares/cutting-board.aspx /categories/smallwares/cutting-board
/catalog/smallwares/sheet-pan.aspx /categories/smallwares/sheet-pan
/catalog/smallwares/ladle-6.aspx /categories/smallwares/ladle-6
/catalog/smallwares/squeeze-bottle.aspx /categories/smallwares/squeeze-bottle
/catalog/smallwares/thermometer-probe.aspx /categories/smallwares/thermometer-probe
/catalog/frozen/default.aspx    /categories/frozen
/catalog/frozen/fries-straight.aspx /categories/frozen/fries-straight
/catalog/frozen/fries-crinkle.aspx /categories/frozen/fries-crinkle
/catalog/frozen/tortilla-corn.aspx /categories/frozen/tortilla-corn
/catalog/frozen/tortilla-flour.aspx /categories/frozen/tortilla-flour
/catalog/frozen/tamale-pork.aspx /categories/frozen/tamale-pork
/catalog/frozen/vegetable-mix.aspx  /categories/frozen/vegetable-mix
/catalog/frozen/ice-cream-3gal.aspx /categories/frozen/ice-cream-3gal
/catalog/frozen/dough-ball.aspx /categories/frozen/dough-ball

# print / spec variants
/catalog/dairy/print/butter.aspx /categories/dairy/butter
/catalog/dairy/print/milk.aspx  /categories/dairy/milk
/catalog/dairy/print/eggs-liquid.aspx /categories/dairy/eggs-liquid
/catalog/dairy/print/cream-heavy.aspx  /categories/dairy/cream-heavy
/catalog/dairy/print/cheese-shredded.aspx  /categories/dairy/cheese-shredded
/catalog/dairy/print/cheese-sliced.aspx  /categories/dairy/cheese-sliced
/content/customer-resources/product-specifications/dairy/yogurt-bulk-spec-sheet.pdf  /specs/dairy/yogurt-bulk.pdf
/content/customer-resources/product-specifications/dairy/sour-cream-spec-sheet.pdf    /specs/dairy/sour-cream.pdf
/content/customer-resources/product-specifications/dairy/eggs-liquid-spec-sheet.pdf /specs/dairy/eggs-liquid.pdf
/catalog/produce/print/onion-yellow.aspx /categories/produce/onion-yellow
/catalog/produce/print/cilantro.aspx /categories/produce/cilantro
/catalog/produce/print/onion-red.aspx    /categories/produce/onion-red
/catalog/produce/print/potato-russet.aspx /categories/produce/potato-russet
/catalog/produce/print/lettuce-shred.aspx /categories/produce/lettuce-shred
/catalog/produce/print/lime.aspx /categories/produce/lime
/content/customer-resources/product-specifications/produce/tomato-roma-spec-sheet.pdf    /specs/produce/tomato-roma.pdf
/content/customer-resources/product-specifications/produce/lettuce-shred-spec-sheet.pdf  /specs/produce/lettuce-shred.pdf
/content/customer-resources/product-specifications/produce/avocado-spec-sheet.pdf /specs/produce/avocado.pdf
/catalog/meat/print/menudo-cut.aspx /categories/meat/menudo-cut
/catalog/meat/print/ground-chuck.aspx    /categories/meat/ground-chuck
/catalog/meat/print/fajita-inside.aspx /categories/meat/fajita-inside
/catalog/meat/print/brisket.aspx /categories/meat/brisket
/catalog/meat/print/fajita-outside.aspx /categories/meat/fajita-outside
/catalog/meat/print/chorizo.aspx /categories/meat/chorizo
/content/customer-resources/product-specifications/meat/fajita-inside-spec-sheet.pdf /specs/meat/fajita-inside.pdf
/content/customer-resources/product-specifications/meat/chicken-thigh-spec-sheet.pdf /specs/meat/chicken-thigh.pdf
/content/customer-resources/product-specifications/meat/brisket-spec-sheet.pdf  /specs/meat/brisket.pdf
/catalog/dry-goods/print/sugar-granulated.aspx /categories/dry-goods/sugar-granulated
/catalog/dry-goods/print/rice-long-grain.aspx    /categories/dry-goods/rice-long-grain
/catalog/dry-goods/print/masa-harina.aspx /categories/dry-goods/masa-harina
/catalog/dry-goods/print/chile-guajillo.aspx /categories/dry-goods/chile-guajillo
/catalog/dry-goods/print/salt-kosher.aspx /categories/dry-goods/salt-kosher
/catalog/dry-goods/print/flour-ap.aspx    /categories/dry-goods/flour-ap
/content/customer-resources/product-specifications/dry-goods/pinto-beans-spec-sheet.pdf  /specs/dry-goods/pinto-beans.pdf
/content/customer-resources/product-specifications/dry-goods/chile-guajillo-spec-sheet.pdf  /specs/dry-goods/chile-guajillo.pdf
/content/customer-resources/product-specifications/dry-goods/salt-kosher-spec-sheet.pdf  /specs/dry-goods/salt-kosher.pdf
/catalog/paper/print/napkin-dinner.aspx    /categories/paper/napkin-dinner
/catalog/paper/print/foil-18.aspx /categories/paper/foil-18
/catalog/paper/print/cup-hot-12.aspx /categories/paper/cup-hot-12
/catalog/paper/print/film-24.aspx  /categories/paper/film-24
/catalog/paper/print/clamshell-9.aspx  /categories/paper/clamshell-9
/catalog/paper/print/cup-foam-16.aspx  /categories/paper/cup-foam-16
/content/customer-resources/product-specifications/paper/cup-foam-16-spec-sheet.pdf /specs/paper/cup-foam-16.pdf
/content/customer-resources/product-specifications/paper/foil-18-spec-sheet.pdf  /specs/paper/foil-18.pdf
/content/customer-resources/product-specifications/paper/cup-hot-12-spec-sheet.pdf /specs/paper/cup-hot-12.pdf
/catalog/janitorial/print/liner-60.aspx  /categories/janitorial/liner-60
/catalog/janitorial/print/degreaser.aspx /categories/janitorial/degreaser
/catalog/janitorial/print/towel-roll.aspx /categories/janitorial/towel-roll
/catalog/janitorial/print/bleach.aspx /categories/janitorial/bleach
/catalog/janitorial/print/liner-44.aspx  /categories/janitorial/liner-44
/catalog/janitorial/print/sanitizer-quat.aspx    /categories/janitorial/sanitizer-quat
/content/customer-resources/product-specifications/janitorial/degreaser-spec-sheet.pdf /specs/janitorial/degreaser.pdf
/content/customer-resources/product-specifications/janitorial/bleach-spec-sheet.pdf /specs/janitorial/bleach.pdf
/content/customer-resources/product-specifications/janitorial/liner-44-spec-sheet.pdf  /specs/janitorial/liner-44.pdf
/catalog/smallwares/print/hotel-pan-full.aspx    /categories/smallwares/hotel-pan-full
/catalog/smallwares/print/tongs-12.aspx  /categories/smallwares/tongs-12
/catalog/smallwares/print/ladle-6.aspx /categories/smallwares/ladle-6
/catalog/smallwares/print/sheet-pan.aspx /categories/smallwares/sheet-pan
/catalog/smallwares/print/cutting-board.aspx /categories/smallwares/cutting-board
/catalog/smallwares/print/hotel-pan-half.aspx /categories/smallwares/hotel-pan-half
/content/customer-resources/product-specifications/smallwares/tongs-12-spec-sheet.pdf /specs/smallwares/tongs-12.pdf
/content/customer-resources/product-specifications/smallwares/hotel-pan-half-spec-sheet.pdf /specs/smallwares/hotel-pan-half.pdf
/content/customer-resources/product-specifications/smallwares/ladle-6-spec-sheet.pdf  /specs/smallwares/ladle-6.pdf
/catalog/frozen/print/tamale-pork.aspx /categories/frozen/tamale-pork
/catalog/frozen/print/dough-ball.aspx  /categories/frozen/dough-ball
/catalog/frozen/print/ice-cream-3gal.aspx    /categories/frozen/ice-cream-3gal
/catalog/frozen/print/fries-crinkle.aspx    /categories/frozen/fries-crinkle
/catalog/frozen/print/vegetable-mix.aspx /categories/frozen/vegetable-mix
/catalog/frozen/print/fries-straight.aspx /categories/frozen/fries-straight
/content/customer-resources/product-specifications/frozen/fries-crinkle-spec-sheet.pdf /specs/frozen/fries-crinkle.pdf
/content/customer-resources/product-specifications/frozen/vegetable-mix-spec-sheet.pdf /specs/frozen/vegetable-mix.pdf
/content/customer-resources/product-specifications/frozen/ice-cream-3gal-spec-sheet.pdf /specs/frozen/ice-cream-3gal.pdf

# recipes + chef content
/recipes/detail.aspx/carne-guisada    /recipes/carne-guisada
/blog/2012/01/carne-guisada    /recipes/carne-guisada
/recipes/detail.aspx/tortilla-soup /recipes/tortilla-soup
/blog/2013/02/tortilla-soup /recipes/tortilla-soup
/recipes/detail.aspx/brisket-taco /recipes/brisket-taco
/blog/2014/03/brisket-taco /recipes/brisket-taco
/recipes/detail.aspx/puffy-taco-shells /recipes/puffy-taco-shells
/blog/2015/04/puffy-taco-shells /recipes/puffy-taco-shells
/recipes/detail.aspx/queso-blanco /recipes/queso-blanco
/blog/2016/05/queso-blanco /recipes/queso-blanco
/recipes/detail.aspx/enchilada-gravy  /recipes/enchilada-gravy
/blog/2017/06/enchilada-gravy /recipes/enchilada-gravy
/recipes/detail.aspx/borracho-beans /recipes/borracho-beans
/blog/2018/07/borracho-beans /recipes/borracho-beans
/recipes/detail.aspx/pico-de-gallo /recipes/pico-de-gallo
/blog/2012/08/pico-de-gallo    /recipes/pico-de-gallo
/recipes/detail.aspx/salsa-verde /recipes/salsa-verde
/blog/2013/09/salsa-verde    /recipes/salsa-verde
/recipes/detail.aspx/barbacoa /recipes/barbacoa
/blog/2014/10/barbacoa /recipes/barbacoa
/recipes/detail.aspx/tres-leches /recipes/tres-leches
/blog/2015/11/tres-leches    /recipes/tres-leches
/recipes/detail.aspx/peach-cobbler  /recipes/peach-cobbler
/blog/2016/12/peach-cobbler /recipes/peach-cobbler
/recipes/detail.aspx/chicken-fried-steak /recipes/chicken-fried-steak
/blog/2017/01/chicken-fried-steak /recipes/chicken-fried-steak
/recipes/detail.aspx/king-ranch-casserole /recipes/king-ranch-casserole
/blog/2018/02/king-ranch-casserole    /recipes/king-ranch-casserole
/recipes/detail.aspx/frito-pie /recipes/frito-pie
/blog/2012/03/frito-pie    /recipes/frito-pie
/recipes/detail.aspx/caldo-de-res /recipes/caldo-de-res
/blog/2013/04/caldo-de-res  /recipes/caldo-de-res
/recipes/detail.aspx/migas /recipes/migas
/blog/2014/05/migas /recipes/migas
/recipes/detail.aspx/mexican-rice /recipes/mexican-rice
/blog/2015/06/mexican-rice /recipes/mexican-rice
/recipes/detail.aspx/pan-de-campo    /recipes/pan-de-campo
/blog/2016/07/pan-de-campo /recipes/pan-de-campo
/recipes/detail.aspx/jalapeno-slaw    /recipes/jalapeno-slaw
/blog/2017/08/jalapeno-slaw /recipes/jalapeno-slaw

# branches
/branch_sanantonio.html /locations/san-antonio
/about-us/locations/san-antonio/directions.aspx    /locations/san-antonio
/branch_austin.html /locations/austin
/about-us/locations/austin/directions.aspx /locations/austin
/branch_laredo.html    /locations/laredo
/about-us/locations/laredo/directions.aspx /locations/laredo
/branch_mcallen.html /locations/mcallen
/about-us/locations/mcallen/directions.aspx /locations/mcallen
/branch_corpuschristi.html /locations/corpus-christi
/about-us/locations/corpus-christi/directions.aspx  /locations/corpus-christi
/branch_victoria.html  /locations/victoria
/about-us/locations/victoria/directions.aspx /locations/victoria
/branch_delrio.html /locations/del-rio
/about-us/locations/del-rio/directions.aspx  /locations/del-rio
/branch_eaglepass.html /locations/eagle-pass
/about-us/locations/eagle-pass/directions.aspx    /locations/eagle-pass
/branch_kerrville.html    /locations/kerrville
/about-us/locations/kerrville/directions.aspx    /locations/kerrville
/branch_newbraunfels.html /locations/new-braunfels
/about-us/locations/new-braunfels/directions.aspx    /locations/new-braunfels

# flyers (marketing, rolling)
/flyers/2016/jan-specials.pdf  /specials/archive/2016  2019 spring show
/flyers/2016/feb-specials.pdf    /specials/archive/2016
/flyers/2016/mar-specials.pdf  /specials/archive/2016
/flyers/2016/apr-specials.pdf /specials/archive/2016
/flyers/2016/may-specials.pdf /specials/archive/2016
/flyers/2016/jun-specials.pdf /specials/archive/2016
/flyers/2016/jul-specials.pdf /specials/archive/2016
/flyers/2016/aug-specials.pdf    /specials/archive/2016
/flyers/2016/sep-specials.pdf  /specials/archive/2016
/flyers/2016/oct-specials.pdf /specials/archive/2016
/flyers/2016/nov-specials.pdf /specials/archive/2016
/flyers/2016/dec-specials.pdf /specials/archive/2016
/flyers/2017/jan-specials.pdf    /specials/archive/2017
/flyers/2017/feb-specials.pdf    /specials/archive/2017  ok DL
/flyers/2017/mar-specials.pdf /specials/archive/2017
/flyers/2017/apr-specials.pdf /specials/archive/2017
/flyers/2017/may-specials.pdf /specials/archive/2017
/flyers/2017/jun-specials.pdf /specials/archive/2017
/flyers/2017/jul-specials.pdf /specials/archive/2017
/flyers/2017/aug-specials.pdf /specials/archive/2017
/flyers/2017/sep-specials.pdf /specials/archive/2017
/flyers/2017/oct-specials.pdf /specials/archive/2017
/flyers/2017/nov-specials.pdf /specials/archive/2017
/flyers/2017/dec-specials.pdf /specials/archive/2017
/flyers/2018/jan-specials.pdf /specials/archive/2018
/flyers/2018/feb-specials.pdf    /specials/archive/2018
/flyers/2018/mar-specials.pdf    /specials/archive/2018  per Danielle
/flyers/2018/apr-specials.pdf /specials/archive/2018
/flyers/2018/may-specials.pdf  /specials/archive/2018
/flyers/2018/jun-specials.pdf /specials/archive/2018
/flyers/2018/jul-specials.pdf    /specials/archive/2018
/flyers/2018/aug-specials.pdf /specials/archive/2018
/flyers/2018/sep-specials.pdf /specials/archive/2018
/flyers/2018/oct-specials.pdf /specials/archive/2018
/flyers/2018/nov-specials.pdf /specials/archive/2018
/flyers/2018/dec-specials.pdf /specials/archive/2018
/flyers/2019/jan-specials.pdf /specials/archive/2019
/flyers/2019/feb-specials.pdf /specials/archive/2019
/flyers/2019/mar-specials.pdf    /specials/archive/2019
/flyers/2019/apr-specials.pdf /specials/archive/2019  food show QR code
/flyers/2019/may-specials.pdf /specials/archive/2019
/flyers/2019/jun-specials.pdf /specials/archive/2019
/flyers/2019/jul-specials.pdf  /specials/archive/2019
/flyers/2019/aug-specials.pdf /specials/archive/2019
/flyers/2019/sep-specials.pdf /specials/archive/2019
/flyers/2019/oct-specials.pdf /specials/archive/2019
/flyers/2019/nov-specials.pdf /specials/archive/2019
/flyers/2019/dec-specials.pdf    /specials/archive/2019
/flyers/2020/jan-specials.pdf  /specials/archive/2020
/flyers/2020/feb-specials.pdf /specials/archive/2020
/flyers/2020/mar-specials.pdf /specials/archive/2020
/flyers/2020/apr-specials.pdf /specials/archive/2020
/flyers/2020/may-specials.pdf /specials/archive/2020  printed on truck wraps
/flyers/2020/jun-specials.pdf    /specials/archive/2020
/flyers/2020/jul-specials.pdf  /specials/archive/2020
/flyers/2020/aug-specials.pdf    /specials/archive/2020
/flyers/2020/sep-specials.pdf    /specials/archive/2020
/flyers/2020/oct-specials.pdf /specials/archive/2020
/flyers/2020/nov-specials.pdf /specials/archive/2020
/flyers/2020/dec-specials.pdf /specials/archive/2020
/flyers/2021/jan-specials.pdf    /specials/archive/2021
/flyers/2021/feb-specials.pdf /specials/archive/2021
/flyers/2021/mar-specials.pdf /specials/archive/2021
/flyers/2021/apr-specials.pdf  /specials/archive/2021
/flyers/2021/may-specials.pdf    /specials/archive/2021
/flyers/2021/jun-specials.pdf /specials/archive/2021  yellow pages ad
/flyers/2021/jul-specials.pdf /specials/archive/2021
/flyers/2021/aug-specials.pdf /specials/archive/2021
/flyers/2021/sep-specials.pdf /specials/archive/2021
/flyers/2021/oct-specials.pdf /specials/archive/2021
/flyers/2021/nov-specials.pdf    /specials/archive/2021
/flyers/2021/dec-specials.pdf    /specials/archive/2021
/flyers/2022/jan-specials.pdf    /specials/archive/2022
/flyers/2022/feb-specials.pdf  /specials/archive/2022
/flyers/2022/mar-specials.pdf /specials/archive/2022
/flyers/2022/apr-specials.pdf    /specials/archive/2022
/flyers/2022/may-specials.pdf  /specials/archive/2022
/flyers/2022/jun-specials.pdf /specials/archive/2022
/flyers/2022/jul-specials.pdf /specials/archive/2022  on the 2022 calendar
/flyers/2022/aug-specials.pdf    /specials/archive/2022
/flyers/2022/sep-specials.pdf /specials/archive/2022
/flyers/2022/oct-specials.pdf    /specials/archive/2022
/flyers/2022/nov-specials.pdf /specials/archive/2022
/flyers/2022/dec-specials.pdf  /specials/archive/2022
/flyers/2023/jan-specials.pdf  /specials/archive/2023
/flyers/2023/feb-specials.pdf /specials/archive/2023
/flyers/2023/mar-specials.pdf /specials/archive/2023
/flyers/2023/apr-specials.pdf    /specials/archive/2023
/flyers/2023/may-specials.pdf /specials/archive/2023
/flyers/2023/jun-specials.pdf /specials/archive/2023
/flyers/2023/jul-specials.pdf  /specials/archive/2023
/flyers/2023/aug-specials.pdf  /specials/archive/2023  mailer 4471

… (the rest is in the original file)
```

## partner-client-certs.pem

[Open the file](inputs/partner-client-certs.pem) · PEM file, 8 KB

```
# client certs presently in use by EDI partners - public halves only
# pulled from the gateway trust list 2026-07-06 TP

# HCC
-----BEGIN CERTIFICATE-----
MIID9zCCAt+gAwIBAgIPYzQWATKDdPaXDTr/JL+CMA0GCSqGSIb3DQEBBQUAMIGA
MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxEjAQBgNVBAcMCUtlcnJ2aWxs
ZTEiMCAGA1UECgwZSGlsbCBDb3VudHJ5IENyZWFtZXJ5IExMQzEpMCcGA1UEAwwg
SGlsbCBDb3VudHJ5IENyZWFtZXJ5IElzc3VpbmcgQ0EwHhcNMjQwMjA2MTQxMTAw
WhcNMjkwMjA0MTQxMTAwWjB4MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMx
EjAQBgNVBAcMCUtlcnJ2aWxsZTEiMCAGA1UECgwZSGlsbCBDb3VudHJ5IENyZWFt
ZXJ5IExMQzEMMAoGA1UECwwDRURJMRMwEQYDVQQDDApoY2MtZWRpLTAxMIIBIjAN
BgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAzTNwLpdFyzEKdZ18n3VsVRsncijc
JNiLhCNUWIoT+fvC2qRH+9pl+Usj7VyFMRgf7f+s5As887NiDaoCs5bosLNmkrs3
QGM7W1eVNGovFzGo3jEvqxfJBnJp26nyNYw3tNXBHMH1ATj/CAmE8DYsUBfnO1dM
5LxRNTe2uNOCl8bJcMTPtNntU8XC5nWvB93+DVfIBq3KkKp+4EUHi/DcHJb0HFky
XXn2Rh4YopdB6USYaHtLcBV4R+Do/J60N/+mJ+AURsQ47K7k+g7DVmgizwCxmP/B
XyCt2xHPG6Y0vVGtMYXc7hQQBX7jlLXH/Uhmh5O/AMZpT8qn03s065mAewIDAQAB
o3UwczAMBgNVHRMBAf8EAjAAMA4GA1UdDwEB/wQEAwIFoDATBgNVHSUEDDAKBggr
BgEFBQcDAjAdBgNVHQ4EFgQUXz3YovsVF15HtCWYqlm9Jj0+5h4wHwYDVR0jBBgw
FoAUkUCe5IjC+n5WPao9ayP9lh8ds3UwDQYJKoZIhvcNAQEFBQADggEBALCXBkDh
fJVG2KMb7sVYJZzK+1ddqyHiR906ZkRzOy/EZh9oya3P4NyNtZK1FZjjTraWeiMO
4LHxXXGEV2p9nNyQXYe4u8jYIHd6i6rw+EI2WImlnj8XkfrYxGswFyCpzyuGGcse
6Q0zBRRKqkTZCx6lTCn7rv0V1a9bOYkXoNacJdgkCnysU9iCTgQomDxs7EX/qo6m
OPs6fEKsUuAPiHKAefs7AEaQl/BxtATZAMf+iqh/uUxsi3HY4ad6O7sfv+LYJVEV
Pkv68qtXZd4xXwLCGtyg3Ng47EnKwD+C1MJisHiBnKMuF+BE7gc+shXiZgJwlKrd
1j+dz5tbGp1qG98=
-----END CERTIFICATE-----

# RBP
-----BEGIN CERTIFICATE-----
MIID4TCCAsmgAwIBAgIPRIOcjJZgBuG3KAiGl+xVMA0GCSqGSIb3DQEBCwUAMHEx
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEQMA4GA1UEBwwHTWNBbGxlbjEd
MBsGA1UECgwUUmlvIEJyYXZvIFByb2R1Y2UgQ28xITAfBgNVBAMMGFJCUCBQYXJ0
bmVyIElzc3VpbmcgQ0EgMjAeFw0yNTA0MjIxODA1MDBaFw0yODA0MjExODA1MDBa
MHIxCzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEQMA4GA1UEBwwHTWNBbGxl
bjEdMBsGA1UECgwUUmlvIEJyYXZvIFByb2R1Y2UgQ28xDDAKBgNVBAsMA0VESTEU
MBIGA1UEAwwLYjJiLnJicC5tcmYwggEiMA0GCSqGSIb3DQEBAQUAA4IBDwAwggEK
AoIBAQDJDho/WW34m5yb9bnTfpkwptXo0E0rcmfThnc5fdvHtB4A5XQK7UREEQFI
GxAYHy9V/y8+N7g/6FetnxVjBwg9zaSifQZ3EYfWFwZ219mBe6nPoKmYS/5XnUwY
SOHxP1x4pGmhYL6uE0n4AK51KE9eeHIceINyA1bBn1kUuoK29tbwiVXYXuu+/O79
AAdKv0vfQ6T2mFTVS2ZHthSxyp01AifEQntyKZwKPN29SBxilj9/fIIkpxVLhC6D
V2Bq+qeMBACOkAn5kMX7WRMfWBM1WLbpyXCmQ+cz/+LEWlAUzfOwZ6mP0EbHCuLg
kU9B4RYkjlnB7hGdaqI++B142n1xAgMBAAGjdTBzMAwGA1UdEwEB/wQCMAAwDgYD
VR0PAQH/BAQDAgWgMBMGA1UdJQQMMAoGCCsGAQUFBwMCMB0GA1UdDgQWBBS1LcYD
bO5ULrA+HIRqiSaXyu50LDAfBgNVHSMEGDAWgBT7xPtrc9WmJIUlRaMvA7zzKe3V
xzANBgkqhkiG9w0BAQsFAAOCAQEAdes2rckxH9UU5FwFaiJaGDLenSqln56f/zWh
sKCMNgp5Qgzg8aFkv06yifNPfsyBWNyYanDLBRoKPtrXcIFY1en95aLjEmCO8PiQ
gO+N1PfgbNykc5uX3CFIyG/L2PRdz+wrfmxlhpx3Yx/qLS6znqk3AmJvMlBUwWZ2
cmvpeDWcBs6KUJqkJOYhNFc9etJyBALxc1s5fyMx1EJslnge7j4LnpR/ePbwLtLh
TzQdVputqxq2ksHv7bwnCoXLcGCsmFyTTA0RlAvBwZ1JHwcWcN91QScfWihU+7OU
7ZdudjM+8bnnxewXV7bbaeRPlA01fmdx4u/ixKl5NNRE997L/g==
-----END CERTIFICATE-----

# BCL
-----BEGIN CERTIFICATE-----
MIID6zCCAtOgAwIBAgIQANN/U0JZT982J83k28yMJDANBgkqhkiG9w0BAQsFADBy
MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxFDASBgNVBAcMC1NhbiBBbnRv
bmlvMSEwHwYDVQQKDBhCZXhhciBDb2xkIExvZ2lzdGljcyBJbmMxGjAYBgNVBAMM
EUJDTCBJc3N1aW5nIENBIDA0MB4XDTI1MTAwMTExMDAwMFoXDTI3MTAwMTExMDAw
MFowejELMAkGA1UEBhMCVVMxDjAMBgNVBAgMBVRleGFzMRQwEgYDVQQHDAtTYW4g
QW50b25pbzEhMB8GA1UECgwYQmV4YXIgQ29sZCBMb2dpc3RpY3MgSW5jMQwwCgYD
VQQLDANFREkxFDASBgNVBAMMC2Fzbi1nYXRld2F5MIIBIjANBgkqhkiG9w0BAQEF
AAOCAQ8AMIIBCgKCAQEA5Zq1R2xpnGxGncVk++tMzeZm5S/qaxCI6avoK21eQjMq
+2SzrFtVJsBjbDgCODH1+ry1RM65rs/E5/O89UR/D67qbxQ85k2ZItSbuD6HjDAg
iK9vdE2UZWXhKX/3egcwfPPEmE1eL0L+kkClC+yeLcZhS7yMhDrYQv+7NsBfMzwK
MGVDwV1CaTousK+xzppu7JnOLyGKUe86fjBAfiz2X8463YpjdkbHwRKS+zhasQvI
bIaSGywMoQ8CVWfxPdlyqR/aJ9M24vL2XX8kLAU9oUAXUWQas8BYfGZG5WhrDRMr
bovjYG4C8DOF+K/EWnBbYjP9rJooEp/jdekdbLlG6wIDAQABo3UwczAMBgNVHRMB
Af8EAjAAMA4GA1UdDwEB/wQEAwIFoDATBgNVHSUEDDAKBggrBgEFBQcDAjAdBgNV
HQ4EFgQUvmIWzEOpQpjS5pt0+EYjkGrdpv4wHwYDVR0jBBgwFoAUGE0Vfh8f9lyY
ajMFMs3eCpsmnn8wDQYJKoZIhvcNAQELBQADggEBAGp/1y/HRs4m6g5/riY/PEfb
S+Rt6J6H0/VTAzsW4VFEtTN7gUfgVodZ2edVjg2rrGiwZR3kDhDY9KFWgAc84imn
Mb5hBc0OlEi6yr/Jj4znOXAV1yVnLyqYhXYUZcHPAT/EuT10ZRjJJEMyVMrBw8Vc
PGJc8rhQUAvuv5EqRgeBFlX8Ee+UtbTM+EWuZ8jrhnrH+Dft4Z8Itv1I5dXC0YfB
/Qh5GXy/HHmfFv20hzuL4/ygQXyy0Asg3w0CxstnRFuIFozZttCZ5jJ+TB3/Luty
d/58OO2UBbUf+5guu8zXj3jLFjCdllQIm3PcdtsydV6vdA70CKH+FxrU+7VNwtk=
-----END CERTIFICATE-----

# TCH
-----BEGIN CERTIFICATE-----
MIID9zCCAt+gAwIBAgIQAOAhIpB7EEmACJHPzCQJxjANBgkqhkiG9w0BAQsFADBz
MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxFjAUBgNVBAcMDU5ldyBCcmF1
bmZlbHMxJTAjBgNVBAoMHFRyaS1Db3VudHkgSG9zcGl0YWxpdHkgR3JvdXAxFTAT
BgNVBAMMDFRDSEcgSXNzdWluZzAeFw0yNDExMTIxNzA5MDBaFw0yODExMTExNzA5
MDBaMIGEMQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxFjAUBgNVBAcMDU5l
dyBCcmF1bmZlbHMxJTAjBgNVBAoMHFRyaS1Db3VudHkgSG9zcGl0YWxpdHkgR3Jv
dXAxDDAKBgNVBAsMA0VESTEYMBYGA1UEAwwPdGNoZy1wdXJjaGFzaW5nMIIBIjAN
BgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAvRM4Taoct34JbGyAHSqmP/R8e9/Z
s6gMIsrqvrr5u7L4dyafhLGlSASfvaRbnVkjgxEU99VMo7mjvwfW0a2Qw2foJNrc
zHRU9SrOvnf/D/QX1zbGxp6oxEj8oiCF18MQVPTYEoooMUbKh7iQ+ocCvUSJObmf
/9sqJ6jQXJLRrRLShgm4LBWGJeAbzg+WuP73gs5GcPXLdsOGQB2zZ7fuvJoH3b1c
DSXKAV0ZUEfQ/FM/wNYzsqgHcxkwIa89fHlAeUffFSaJ0/b2hoM/jWSdR3XREaTU
ztvBNmmu9ztnmDiuwe+ZZaPy1rabsdDDjuO9BsY4/Gegtq461lboiwptoQIDAQAB
o3UwczAMBgNVHRMBAf8EAjAAMA4GA1UdDwEB/wQEAwIFoDATBgNVHSUEDDAKBggr
BgEFBQcDAjAdBgNVHQ4EFgQUnkSu5FpKRrPKWeVEnVvhos1blsgwHwYDVR0jBBgw
FoAUS+gIRxxDGw629R9JfHpTP5UYrhgwDQYJKoZIhvcNAQELBQADggEBAF9Us+yl
/54FpwfP9KtGIvZjQmWODaiYzWHi0vBpVcJcOtCjwjPzKRxVElgoEPko1NJu9cbp
BTm6vc90pORdEqEvPRlyq0clWBmpblUbm0ad/8U6nzofqoFYGRgx36i/qXIO0R69
ZAOvpyE93mbn5rQT0/mNng3oN5dEoklY8kIkeOu+TS6MQIDeE5sxsh70rqxjnjfM
4p2N+pzrOYxRrES92EnpcpDS4R1SRRmQLZQRavaMkFVaJSiVhumW1LObaCXmtB/j
RwXq3Z5JonVLp7xvprEztosJfOXjphlZpPot/H8XtvBoNwcCEabCCgrkbK4Brk5n
5j2T2M1AHiZxQsE=
-----END CERTIFICATE-----

# GPP
-----BEGIN CERTIFICATE-----
MIID5TCCAs2gAwIBAgIPXFf1WrGyDBACMNYM+VuFMA0GCSqGSIb3DQEBCwUAMG4x
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEPMA0GA1UEBwwGU2VndWluMSQw
IgYDVQQKDBtHdWFkYWx1cGUgUGFwZXIgJiBQYWNrYWdpbmcxGDAWBgNVBAMMD0dQ
UCBTZXJ2aWNlcyBDQTAeFw0yNTAxMTUyMDQ0MDBaFw0yODAxMTUyMDQ0MDBaMHkx
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEPMA0GA1UEBwwGU2VndWluMSQw
IgYDVQQKDBtHdWFkYWx1cGUgUGFwZXIgJiBQYWNrYWdpbmcxDDAKBgNVBAsMA0VE
STEVMBMGA1UEAwwMZ3BwLXZtaS1wcm9kMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8A
MIIBCgKCAQEAsu6XLD6TINEnV3ryjJFgcDTBKb7uWw1X15pX4zMZ7vHo9EJIENyS
enA28x3mWZyZvj+6C+HBhzpAi9epno3TJxd8l+ugUQ7AtmiIZgfpNapC6H3Wlxla
J0ronCXvNX7m7t0QJxg44xcRB1Ply0iUFEEFWkcUWhvNGlglRVNIW/QxkrOBIisI
EBvcOAVSdcynjsmZIpEWYc7FNizwEkTlpDT3rdvVUVpqtstCGLXocaFgrBs961uA
fifz9f4Ef5U9nKx7Rz5+cNyvNCYSS6grjgDDu6ZLV0DuMYyhlmgFj30wR+jtREe3
zjGqoGvGctxfObvEZXndbijxaPGQBQfhUwIDAQABo3UwczAMBgNVHRMBAf8EAjAA
MA4GA1UdDwEB/wQEAwIFoDATBgNVHSUEDDAKBggrBgEFBQcDAjAdBgNVHQ4EFgQU
FmlFfXzi7w9gBa5xPjDLcG9cRXIwHwYDVR0jBBgwFoAUZZj0HXGKqvfbChpx5en2
Hf/qucwwDQYJKoZIhvcNAQELBQADggEBAE5E8BtyrN4C3xBPF4+VE0iHtfwPXBSa
RGJQZunZ6U5BSelh+q6svEhlDDqwqEOdjAi+msZ0VvzeV1G1E9oRSe6qpmRwHaQr
Htw7uXl4Kvc+mhFKXkzJeqLn1oOqAoE6M98W0vcDFmYG2CzUyAmoeuwcf+Ny6rKC
GC0K/gsjNXRlErO2EWyG7hqXCdhfCQzGSWo73ZEGVb0FsKPlEFkuTYjR/aiWaR7J
311PVIgzuIdgTo+qAZZJY3+9oECoSLQ6Ozw25C7M2uHRHmqFjnA9ZCsTNxCJinY9
zksancfsLaIeLmSDZ9oIu5GLGAlSsMYZ4WjWDhJjup2CaWZ0AAU7/Aw=
-----END CERTIFICATE-----

# LSB
-----BEGIN CERTIFICATE-----
MIID3zCCAsegAwIBAgIPUy6cpWKxjbpIOkVQd3NxMA0GCSqGSIb3DQEBCwUAMGsx
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEPMA0GA1UEBwwGQXVzdGluMSIw
IAYDVQQKDBlMb25lIFN0YXIgQmFrZXJ5IEFsbGlhbmNlMRcwFQYDVQQDDA5MU0JB
IENsaWVudCBDQTAeFw0yNTA3MDgxMDMwMDBaFw0yODA3MDcxMDMwMDBaMHYxCzAJ
BgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEPMA0GA1UEBwwGQXVzdGluMSIwIAYD
VQQKDBlMb25lIFN0YXIgQmFrZXJ5IEFsbGlhbmNlMQwwCgYDVQQLDANFREkxFDAS
BgNVBAMMC2xzYmEtb3JkZXJzMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKC
AQEA4b5qwiBFK/sMi83OTyMi4vXJpaCRMWyXakY9mlgiN2s8OZASAVZ/c1jKy2qS
84iDAPMBic2FGx09Owg+lCmfalorv25xCfDFucDtbFIH3x8xiYiFH4jTGhPrbJqL
rUWfWxbdhPVXiwte4htAv0rabIAjcLOTEoOz4CC1zMs4s7t7GzbO3GApXahvwDMr
pQl1N7szbNryywwafL3B4ckxuBmIjs4sm4a5IqoHBPnmavhF5pneAp/8un3v+MsT
quZhjQoOUVfqFXOWUhFmLUhcfaVJrEYB8glPnLX9ImTvgM5nntBKD6oLzVH2SRwK
B9WhNx9n0Cr8STPy3+HYIF77CQIDAQABo3UwczAMBgNVHRMBAf8EAjAAMA4GA1Ud
DwEB/wQEAwIFoDATBgNVHSUEDDAKBggrBgEFBQcDAjAdBgNVHQ4EFgQUUt6feRu5
WQZpahZoo+GEiAFSo9AwHwYDVR0jBBgwFoAUa5o3A7F3FZeNRst9IZx9NLc1bTUw
DQYJKoZIhvcNAQELBQADggEBAEnddsreZVIdfNJhwr1QAeV3yHN4z9vzu+SERH1W
8nzKKvg8vCGDY09xoigMqPjVKpOIf+mRWjBUKu/aL08V3/g1DzWL+zCfUajotHZ+
0A9pfniGpZrGQ7f/Ssw+0NiIqwXbj8VileZZEJrangLVfy5GqeegHRAh+tn/bPu7
zxYTdMAzFumJRnEaPRLO4npHvEudzYgCE8JCnBE/TAlKwtrLDxY5hC+Nkf91Tu1A
oxBBIo6w9vCviSlDQ66Zpdslc/BuWXafLdHEbZrMwtQza3sU0q6xq7OmtAdmpXee
5JjTxaFEH0+N8z+RHKizIooZusDDrOdlO0jpDZlxcugiu6k=
-----END CERTIFICATE-----
```

## partners-ca.pem

[Open the file](inputs/partners-ca.pem) · PEM file, 17 KB

```
# /etc/pki/tls/partners/partners-ca.pem  (SSLCACertificateFile, api vhost)
# one block per partner, root first

# --- HCC ---
-----BEGIN CERTIFICATE-----
MIIDxjCCAq6gAwIBAgIQAIkrD7LKT/MRxGOFuNVnIDANBgkqhkiG9w0BAQsFADB9
MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxEjAQBgNVBAcMCUtlcnJ2aWxs
ZTEiMCAGA1UECgwZSGlsbCBDb3VudHJ5IENyZWFtZXJ5IExMQzEmMCQGA1UEAwwd
SGlsbCBDb3VudHJ5IENyZWFtZXJ5IFJvb3QgQ0EwHhcNMTcwMzE0MTUwMjAwWhcN
MzcwMzA5MTUwMjAwWjB9MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxEjAQ
BgNVBAcMCUtlcnJ2aWxsZTEiMCAGA1UECgwZSGlsbCBDb3VudHJ5IENyZWFtZXJ5
IExMQzEmMCQGA1UEAwwdSGlsbCBDb3VudHJ5IENyZWFtZXJ5IFJvb3QgQ0EwggEi
MA0GCSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQC7ol7x1Wj4inJxGUlXNIoIteSj
+qQCFV2J1UvoGPz9qDH3lzyPTlIeNmXr5w/TlimRuqXF/bjoxjL6h5Nqw5MmUIF7
U1XPzqdV8PJDxZtgWH2MdvNzrlqF5MQgQ7saqol/F708ie4K/g3aEste6ohjEamm
XwmgFPCtAHKNjiyYjTAAjWXa4oUQdMgahVCg69sL0jAymPRC64XSYeIiQB5zkL9Z
khSCVf1OUhioWOBczJ3toNEZRdZ9dNs/LGuXM8UASBPM2fAtHExJvmJcfX0iCJ5B
bv2Wd/XXfa+4yLwvdvwhj70xeDpiHIZBtu7ho8P7kwnPfGpk0FOT//GLFcSTAgMB
AAGjQjBAMA8GA1UdEwEB/wQFMAMBAf8wDgYDVR0PAQH/BAQDAgEGMB0GA1UdDgQW
BBRq48tMkDNavm3a9m74ZJ1A0PakIzANBgkqhkiG9w0BAQsFAAOCAQEAsGQ5kefg
ICyBvChOZxO2lypShimrV9PAj0NzguoLnyACYygI3nENRATfx1EhD50TrKEtzwSp
9iK5p163i3wjpnPeaG9TKL/AubyknYrXOKYGBZTRK8pSse7Vc7Bn6HnFB+2p0Pd2
RiR7KV51WfD0kj178A+KSzG+2Jf9IZ9zzlgDng/Ojm7PYLdoIaFsZZC89BIqzYNX
arfHyqASn/vjuVGqtn1Ga8klj29JGz1WUGdg+EoutQ79K1yoO68S5GuDxo8Lkk8B
wzg1MppQ/ntk+D0rxG90q4+I/hsFyhZUCp0IoMOkThsyWyHC6gOHWdU1HOHyuxAf
3Lb8NvWru+pPgA==
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
MIID6jCCAtKgAwIBAgIPGvsr9TnaHdB7ZMjlXVxrMA0GCSqGSIb3DQEBCwUAMH0x
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczESMBAGA1UEBwwJS2VycnZpbGxl
MSIwIAYDVQQKDBlIaWxsIENvdW50cnkgQ3JlYW1lcnkgTExDMSYwJAYDVQQDDB1I
aWxsIENvdW50cnkgQ3JlYW1lcnkgUm9vdCBDQTAeFw0xNzAzMTQxNTQwMDBaFw0z
MjAzMTAxNTQwMDBaMIGAMQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxEjAQ
BgNVBAcMCUtlcnJ2aWxsZTEiMCAGA1UECgwZSGlsbCBDb3VudHJ5IENyZWFtZXJ5
IExMQzEpMCcGA1UEAwwgSGlsbCBDb3VudHJ5IENyZWFtZXJ5IElzc3VpbmcgQ0Ew
ggEiMA0GCSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQDjf/DOWXGj95hUmhljWSR9
yPYoWuqjOQ8ubF9oYo6FbyQTRYK5h0YZdqezFOCpDKjvqzBIohHwyoUjPWYqXLc4
RmH0Zwce5cxfVR6l4XPrOD8e951Ez/iNq0tbT5dY5mobsSIuzRnN8Ywx/V2TcUW8
B7L0fu6mGQ8Nusxh6KYqGjzoPT4zfOYlSoZ+FL6Ah0TAaoJsYMwidGF5M2nt+OzF
1HQdY+U2sR516tNcbQWFhrF/4AFcXsZ+37o7KDtyNy53QFH06NxbXtLZ8fBS+0ZF
8hRB/xytHePFDCJW6CwvT4QMXth9AwEvJvz2L0T/fy2XxdHzpuCzJurNy1UO9/zL
AgMBAAGjYzBhMA8GA1UdEwEB/wQFMAMBAf8wDgYDVR0PAQH/BAQDAgEGMB0GA1Ud
DgQWBBSRQJ7kiML6flY9qj1rI/2WHx2zdTAfBgNVHSMEGDAWgBRq48tMkDNavm3a
9m74ZJ1A0PakIzANBgkqhkiG9w0BAQsFAAOCAQEARwNyOFnAgWzAb9UKsJSXfWJJ
QloqRRKIJjlQzwAPpkWfc+CHuGOqhvK3oG7q2hjKxSqU2O14azokCi7PgwGtoJWq
FjjjN26Cq6kZydlyw1QbKf37ZGxygi94Crt/DYO+eqyW7JL1zUaj+u9k7oJ2pHqb
NYDqHR08/IdNNH0dfEQyFMaoHtcEOZM3kc/luA92RY7PxVeySGFh0neDwfnduZkX
dIGyUvgFFZwg+oXWoKTpHC8DlktH4wwne3MplQHP7wm9GEeGheAm02VWLA9sWcgA
l2GMV+jTFk+dmRhAIdiZgfhqHKOFmoRokDcrWg9V3xdovDAZnyvPYtcvgVcRBQ==
-----END CERTIFICATE-----

# --- RBP ---
-----BEGIN CERTIFICATE-----
MIIDojCCAoqgAwIBAgIQAMK7qq8iXwUZyX6ecVeONTANBgkqhkiG9w0BAQUFADBr
MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxEDAOBgNVBAcMB01jQWxsZW4x
HTAbBgNVBAoMFFJpbyBCcmF2byBQcm9kdWNlIENvMRswGQYDVQQDDBJSQlAgQ29y
cG9yYXRlIFJvb3QwHhcNMTIwODIxMDkwMDAwWhcNMzIwODE2MDkwMDAwWjBrMQsw
CQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxEDAOBgNVBAcMB01jQWxsZW4xHTAb
BgNVBAoMFFJpbyBCcmF2byBQcm9kdWNlIENvMRswGQYDVQQDDBJSQlAgQ29ycG9y
YXRlIFJvb3QwggEiMA0GCSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQDgGes4F1xJ
vmSKkOLNAxatZXNKk4x00spLnDTT/0N7RHluzZtP7zkjuXkfC7zxmJeQK0kCHvgY
LGDs5TctBGLIbyjNN94uCyLsQLR6ezlfsLdsOtNt87ZnN3dTzpba/wA+d1FCakEA
CRSUcnkfDhH7V8MpffwCwtu21r3HOkNYc6c0IEExMmPWlZdQLmsBdcCmKf7FJzYz
/M3WycVNsfVeLuQjRrrbSt+f8VfS9q9LZg+utUNIZHBJ740hmvHjhHEuGoNrLf5S
W1qdyd5ZkEIPbWJ/ttnbPxzm2HBQNVlycxeEWK4PhAElc+J7dkrij7yf0OJmi3mp
zWAOF1SBqjM9AgMBAAGjQjBAMA8GA1UdEwEB/wQFMAMBAf8wDgYDVR0PAQH/BAQD
AgEGMB0GA1UdDgQWBBQFiEHM7vNSk8LnUqhQ3kUHgyvEJDANBgkqhkiG9w0BAQUF
AAOCAQEAjNtfA3zouhB+pLT0PEXBBgD4E/aqSM31bAml4B9bze8gms9pTExwUjZ6
SY1N9RDljFg58hSbb7zOhzqQBo0x5Bx75jgK32tSUueR1uAxtlFp0o45KzORdQx0
TJXitY3usEF+xJ/+uI1rif7nxj64a3xuunxTIIAvo/riYiqzm/kShbiTbCzSpYPF
nImoUf4KtuiZKiEYJQGy/QcIw5g/t3sujXsdrXU78jwci3M1M0+HfYkCncn3GN1P
JRhcfjyhPtXWzs6Rd5RjXTiAN1d6b3M01FGftFS5RuiDXTJeUuaoazJiFYf6QlMu
cPHtjjSsA3dU/OVtnPVRSb9Oz0iIZg==
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
MIIDyDCCArCgAwIBAgIPQ7iulcvdQWHiqVaCYuEbMA0GCSqGSIb3DQEBCwUAMGsx
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEQMA4GA1UEBwwHTWNBbGxlbjEd
MBsGA1UECgwUUmlvIEJyYXZvIFByb2R1Y2UgQ28xGzAZBgNVBAMMElJCUCBDb3Jw
b3JhdGUgUm9vdDAeFw0xOTA1MDIxNjIwMDBaFw0zMTA0MjkxNjIwMDBaMHExCzAJ
BgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEQMA4GA1UEBwwHTWNBbGxlbjEdMBsG
A1UECgwUUmlvIEJyYXZvIFByb2R1Y2UgQ28xITAfBgNVBAMMGFJCUCBQYXJ0bmVy
IElzc3VpbmcgQ0EgMjCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEBALdi
Sp8Q47AILHrCpEa9Xb2sr1BWD8d6vqtdU3Pmta6M8lMZ2ullJYG+9YzqqOs5gz6t
RIvP01fA8jeLdi8/zLPcQZRDupuTQpPiBh8t8JfYsKihcOMFhOrPTZeXleGyHUL+
UL14uH6mNe+RRi4dtbJr92Cv5e9yj92GMx4wX9og41IB3HshSv6aWtGhbrydQQg+
uVSp6MnUlPJCLRrVYQ/6tYL5WcWX2TF+OLXwrYh5V+A73HvDTyuhPm2mWEoz4Cwx
MYGt83xGoIQLM1BW3x5rbg6A8f7Mt0j/YMqxlSMxqfOVCMeWw7hzJ3yaMq15CwW9
0Y1UeF6mt/k+9xcOECECAwEAAaNjMGEwDwYDVR0TAQH/BAUwAwEB/zAOBgNVHQ8B
Af8EBAMCAQYwHQYDVR0OBBYEFPvE+2tz1aYkhSVFoy8DvPMp7dXHMB8GA1UdIwQY
MBaAFAWIQczu81KTwudSqFDeRQeDK8QkMA0GCSqGSIb3DQEBCwUAA4IBAQDPFzHi
8gohJB3YTBo76oUkv0fQjo1PFA2gV7jdZOozEPHXS+lJz14ocE7zJZW1/GJjvaym
YybzTEAXutYzNgbEhvK4qEnyV1F4KQEHDRugVHbH0rqUiNYtHiCW6BaAp14S1Tcn
Bqnv1DeXJNt2c1ThpgldhuGwFPAMohSlq4qwRs5/znqtxWwAWNVA9rLtAhT27mvB
tsvNfzXqVPUbiHRb8hrwC10DoH3lD29kA2hDjt1c3z2x/dyye0Ywu24hsVU0SqYz
kEj44ZaymgUJKM2RNfQgHhFCf71MOuRPNv3ix9C41koRY/8yt4MhYIBrpNKUVUf/
g3qoaeZGOH2eOjGi
-----END CERTIFICATE-----

# --- BCL ---
-----BEGIN CERTIFICATE-----
MIIDsTCCApmgAwIBAgIPH2hK4Y39+cSVaElHAkbGMA0GCSqGSIb3DQEBCwUAMHMx
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEUMBIGA1UEBwwLU2FuIEFudG9u
aW8xITAfBgNVBAoMGEJleGFyIENvbGQgTG9naXN0aWNzIEluYzEbMBkGA1UEAwwS
QkNMIFJvb3QgQXV0aG9yaXR5MB4XDTE2MDExMTEyMDAwMFoXDTQxMDEwNDEyMDAw
MFowczELMAkGA1UEBhMCVVMxDjAMBgNVBAgMBVRleGFzMRQwEgYDVQQHDAtTYW4g
QW50b25pbzEhMB8GA1UECgwYQmV4YXIgQ29sZCBMb2dpc3RpY3MgSW5jMRswGQYD
VQQDDBJCQ0wgUm9vdCBBdXRob3JpdHkwggEiMA0GCSqGSIb3DQEBAQUAA4IBDwAw
ggEKAoIBAQCeDNFSUtqBqokC1gjl0aHfjcDyaRIxzvUXdHES6dgoKPpAMi2Tc7ZM
gl42FHGjLk9uFiEW1qlgxpA+SD+SU2qyGDJaL7mktQ8pVKIgpkxH8P0UUMdMNK9U
BV2TYvhutMhS/A1im1ensKZ30rfq6oMkl594HEe60SVingvbBNJpmPHG5cIaVQQi
PBAaBr+U+pspoebMyhDaLrUK/q1P0AQzVi9MirWfCKUUJ92kIDz3aVS2GhMvQCTc
bszeCqzMeOwG7UUk0RH00vJTekQCdGWwk/kmzUPWQQ/9IG/5BIc6oEsssJvrSTik
CwEjwDhhiNi9H37kPgfataUyst5fslI3AgMBAAGjQjBAMA8GA1UdEwEB/wQFMAMB
Af8wDgYDVR0PAQH/BAQDAgEGMB0GA1UdDgQWBBRaPWnlMbLWc3pEr4sJeBjGRFKI
nzANBgkqhkiG9w0BAQsFAAOCAQEALb5Z207JDhtqlhVHbRCr6SAmpqKmFBKq27mW
tSeRtkVGFL4xof4yfI0bzfBE/IVVCaeYQV39rrcMIYF9MAL3M/Bt5ACKbEW7pm/A
BG+bkbIS6Q77UMNpFXpm8EIhD5yh+jeSseBtcKXdvhPzguMaNL5MLjgyEhnRK33c
fqiyfFJJMtmkN7+j5Yk6OQDpg1jvySlfj/qucm3uoHa82POCG+hN2o9vsPx+3B1H
UVFKeay/mDySilbnrAUURM8P97IPwtQfrbCPbaP4Yes/br26RLitR7A/OVGSTA1T
+A/LLstaCVK8MTnXQT0F/pktabPvD8d5yDOrbAgJItzpg/LWsA==
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
MIIDzTCCArWgAwIBAgIPA3DEZuVVJ/hhwHqivY00MA0GCSqGSIb3DQEBCwUAMHMx
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEUMBIGA1UEBwwLU2FuIEFudG9u
aW8xITAfBgNVBAoMGEJleGFyIENvbGQgTG9naXN0aWNzIEluYzEbMBkGA1UEAwwS
QkNMIFJvb3QgQXV0aG9yaXR5MB4XDTE2MDExMTEzMDAwMFoXDTM2MDEwNjEzMDAw
MFowbjELMAkGA1UEBhMCVVMxDjAMBgNVBAgMBVRleGFzMRQwEgYDVQQHDAtTYW4g
QW50b25pbzEhMB8GA1UECgwYQmV4YXIgQ29sZCBMb2dpc3RpY3MgSW5jMRYwFAYD
VQQDDA1CQ0wgUG9saWN5IENBMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKC
AQEAlUvDoCyHhItTWoici7gW/EZoMkRWrDa33g016sIzFo8TNV9TyW/dDiChTJ5T
kpntbM7qb4at8ZC8+fHN9UBRwlQSaD1BrOp/+2kPwo4d241Jb4AKGGAOcf2QeMmk
xeDBLpHT0vGRA/mwxqL0Ms/QqEJ2itR5uG8o0LP9LWGGZlPqi+JSIX2Y+rJYH5dZ
jOlwkdkam4nqySIEdIZ2Kivm4JTc6r1R33WBpiJTebv/YQWFpVER/JFclwEXcJaJ
1cUNQR4EetBsnZUUpOvOWADkVQDOHnex8SWp+1jNvzy4VjAEv3BPOdBYdTcvJZYE
CpZ3EorEXj/N9mAuVcU5gYhOgwIDAQABo2MwYTAPBgNVHRMBAf8EBTADAQH/MA4G
A1UdDwEB/wQEAwIBBjAdBgNVHQ4EFgQUXBLCVCAcN+X6HCZLUAyS5geJfQEwHwYD
VR0jBBgwFoAUWj1p5TGy1nN6RK+LCXgYxkRSiJ8wDQYJKoZIhvcNAQELBQADggEB
AFOAc8aqMdPohTSIIQnB0y/osBa+OZPZfIJeuwx29uEHEbCGyZR76JHoaZC3Phcg
Uz/mMKM0nimfefdFz9mpCFLjIlTlHzKTge6kfGMnkmVi6LvbI9hVaLb8/MQnwJYz
30qz8aswV7F3k8JRNEXZz/BtiJEnfXTNQNjdxxOhe6UsBs+Df7DVi/zZPde+IAko
LV32Iz9T+lO4j0i4Jr4u3tzyHj0evSs0T75XOA2SlXbtiO3zK28QrdFyaCmaDXEZ
qiJ9y4YUF5yMLutmS5l+BI2wAzE0Qdh6a9gD9pbCe600urx66G+5lXfO5g8Qvs+e
9iekxJXnCd9bO4Y5Pu8B7vI=
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
MIIDzTCCArWgAwIBAgIQAONswNFedUV1+j5b7P3D3zANBgkqhkiG9w0BAQsFADBu
MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxFDASBgNVBAcMC1NhbiBBbnRv
bmlvMSEwHwYDVQQKDBhCZXhhciBDb2xkIExvZ2lzdGljcyBJbmMxFjAUBgNVBAMM
DUJDTCBQb2xpY3kgQ0EwHhcNMjEwOTMwMTMzMDAwWhcNMzEwOTI4MTMzMDAwWjBy
MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxFDASBgNVBAcMC1NhbiBBbnRv
bmlvMSEwHwYDVQQKDBhCZXhhciBDb2xkIExvZ2lzdGljcyBJbmMxGjAYBgNVBAMM
EUJDTCBJc3N1aW5nIENBIDA0MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKC
AQEAszeDVHMnaJuH8SIOFZOlmDZQP8MOouEvE0qSsdqpvLu4XLF1AArd8zJvXHDe
qk2E/xcJUDFArF+va+dsIMikocPZs97H4InCncwRDgoNyI8GYLyZpWgerbP9Mu3B
yXCrTqFUdKOgcZKALmL/LXCvtwkDPf0VUj40enW8J9ssOT5xxVBtrrY4d5SEApBQ
M0ebSmKjOBOfmxmIVzH/L2QB8Qp+VrqUrvAaMGKtNLZWZ0w5IC9x+Vfg8E8xyWs4
aUWjKc8Iqf4lxzFY9RFg7uRCRpYvnmjAYfK+bcvelwO7GYbW9u43oRcloeE9M7KE
yP3Gh/lxC33erALTWoVUCjBg4wIDAQABo2MwYTAPBgNVHRMBAf8EBTADAQH/MA4G
A1UdDwEB/wQEAwIBBjAdBgNVHQ4EFgQUGE0Vfh8f9lyYajMFMs3eCpsmnn8wHwYD
VR0jBBgwFoAUXBLCVCAcN+X6HCZLUAyS5geJfQEwDQYJKoZIhvcNAQELBQADggEB
AAcaAGMGzI9oi70GwrzNFIEw+C0jEcu6EZqEPNTfUg80zG8J4337VElbpZjndEIj
ss2ooDUBXOLaGTRtfMMftOs9hp0YN746jlBq0wv0gsCU6xzzkwcpGOf6CfEDj9Ds
6Kxs0b2i8x7PUXARGAfu8sB6I5AZRuTh/Mpi1dLwvsAE6NkTZmalKlqjUDqP4lcL
MH3+C3TfTaF05eb+EpldBXHKLTolyE32pVV+BdXUKbA96omM4mOkn5PRHfXX23LE
MPWLSAJWac7toqnSirKr16FBUMj50YhoDSfIksasEqGUhsKTIxcZdMQyuj7AIik9
58Zfy7iKgLaQT55D5Rb7pew=
-----END CERTIFICATE-----

# --- TCH ---
-----BEGIN CERTIFICATE-----
MIIDvDCCAqSgAwIBAgIQAKw2BN7ITqBzJaZzVp/8CjANBgkqhkiG9w0BAQsFADB4
MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxFjAUBgNVBAcMDU5ldyBCcmF1
bmZlbHMxJTAjBgNVBAoMHFRyaS1Db3VudHkgSG9zcGl0YWxpdHkgR3JvdXAxGjAY
BgNVBAMMEVRDSEcgUHJpdmF0ZSBSb290MB4XDTE1MDYwMzE3MDAwMFoXDTM1MDUy
OTE3MDAwMFoweDELMAkGA1UEBhMCVVMxDjAMBgNVBAgMBVRleGFzMRYwFAYDVQQH
DA1OZXcgQnJhdW5mZWxzMSUwIwYDVQQKDBxUcmktQ291bnR5IEhvc3BpdGFsaXR5
IEdyb3VwMRowGAYDVQQDDBFUQ0hHIFByaXZhdGUgUm9vdDCCASIwDQYJKoZIhvcN
AQEBBQADggEPADCCAQoCggEBALEsDYUvtq9xgthhy87YwtYUAYXrn13m3yioK277
avOK4gKpy/9ODgjl7P7mSSuaY9jfIuLQ0BAYvaFNuftQVJYtY7yDnQFGjamPM/l6
R67I1BTRABbR99G+zqsd8CV1s+s1hadLZ8Gk7S1b3mZwtvy3CVTfpUdNBkaZ4aN4
xQApBeMA9P6s3I9ppHP6xB0coWU6CnY7gLIVNzOr4KGqxrAWuS2/EAD4tbJO1WRe
daM/Hx5UNY6VDPrFbehy4Ye3cXLaJ2KwS2rP/TNnGJqiBQeBLuGRtExNzsFQt7gs
/m7BEKpCAm0nw0Fh063nL/+wJs7wV4ZyYIGqerkzSzinayECAwEAAaNCMEAwDwYD
VR0TAQH/BAUwAwEB/zAOBgNVHQ8BAf8EBAMCAQYwHQYDVR0OBBYEFLqzHLm5XHty
jGpv1EtcFLn0WKVLMA0GCSqGSIb3DQEBCwUAA4IBAQB/YtjGb7EEDCNUWiZN+OGy
UDhTSA48U64DizqZEh1xKGQsUgpjFUgFeXz25POU3A7dk6GruhUE2Efk3hQT2FzL
R7M+TCQypdKl2HlFDBC5Kk0lNxMS0Y0rjWSmwcTYOmceu9jwHRtjSBmSbuduG1ot
nySXNV/20mpXoPi+wa6fvii2R0t0h4HHtwGZxY1lXxwEvGlDI2qOXVFakFZ7eM+C
MnaEemdZROl5eFG76yOzOJYBYUjkDzExudpOgX2/8IpSvrP7apltSjvxAbhwkvS3
ugFMnHWyFaH7i3asKLAEJIn7B8AFzmAXCk3WjRN4p4ya/XgfzBLIbKergDDKM8Nu
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
MIID1zCCAr+gAwIBAgIPQ5q6a59T5eDg+OjH0AvdMA0GCSqGSIb3DQEBCwUAMHgx
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEWMBQGA1UEBwwNTmV3IEJyYXVu
ZmVsczElMCMGA1UECgwcVHJpLUNvdW50eSBIb3NwaXRhbGl0eSBHcm91cDEaMBgG
A1UEAwwRVENIRyBQcml2YXRlIFJvb3QwHhcNMTUwNjAzMTczMDAwWhcNMzMwNTI5
MTczMDAwWjBzMQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxFjAUBgNVBAcM
DU5ldyBCcmF1bmZlbHMxJTAjBgNVBAoMHFRyaS1Db3VudHkgSG9zcGl0YWxpdHkg
R3JvdXAxFTATBgNVBAMMDFRDSEcgSXNzdWluZzCCASIwDQYJKoZIhvcNAQEBBQAD
ggEPADCCAQoCggEBAJ3+ti0oSg+IMtt7PlnJIqX+iIr/0V1e7rR2vvc048JH/dk+
hVqb+i68o9MVuimflQHKR6J1svvQn0c9NvlDaiTfoKnGLWwHNGe93N32VWiKk7Nm
fIGood1wcMjXH4haYzUrEXknhEq9QWokD71VUdm4wa4+R4MqGJfzFrs32AnycyDx
kWffVPtQFT9AZHmyq/t5+3BcVdVt/YI3GcGeRspVVPGmP9iFOsEXjgbIkgAbcAiq
RhgMaXTt50uKeEFTActqgyZdBwI/apsYz1wpA3UDYnABctv0xaqqDubydoT3qrIq
inUjfvcRAYevgvc4LSw+AJwHkuhRIJzKYe4EKTUCAwEAAaNjMGEwDwYDVR0TAQH/
BAUwAwEB/zAOBgNVHQ8BAf8EBAMCAQYwHQYDVR0OBBYEFEvoCEccQxsOtvUfSXx6
Uz+VGK4YMB8GA1UdIwQYMBaAFLqzHLm5XHtyjGpv1EtcFLn0WKVLMA0GCSqGSIb3
DQEBCwUAA4IBAQAlpYZvsc8VRjWSdybKZU7/NvZ5Ko9D30lioz2NABA4+zwgkEzp
IFMcFimXgk7+qE+vQtw+rVR6SNaLzmJ5jAJ5zkIdVJ1kbfTB4SKqVBOWrrqeLuQE
ixqDZKGyatW1wOCxQKm8NhIg7ZCwsmTqST2Y12+RO2VN8LZVl1eiJhwf3P9DSRpR
KWW9CPzWdnFWygY4fz3UG6UbCSuwUepthA69Cndbjbzh/210Gx7gJpEht/bzOCCR
g/y8IvgH0JeVFaen8HKwqVkfR2zO0hZhXovrF1hUsLaKbGIV7Lc7P3MtpP6rdP5h
gs8RgJj3YCMP9vPFdiCn51sj8J9ydUhyp8TV
-----END CERTIFICATE-----

# --- GPP ---
-----BEGIN CERTIFICATE-----
MIIDoDCCAoigAwIBAgIQAOSBgk77gnQe6+tC37ZVjTANBgkqhkiG9w0BAQsFADBq
MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxDzANBgNVBAcMBlNlZ3VpbjEk
MCIGA1UECgwbR3VhZGFsdXBlIFBhcGVyICYgUGFja2FnaW5nMRQwEgYDVQQDDAtH
UFAgUm9vdCBDQTAeFw0xNDEwMDcwODAwMDBaFw0zNDEwMDIwODAwMDBaMGoxCzAJ
BgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEPMA0GA1UEBwwGU2VndWluMSQwIgYD
VQQKDBtHdWFkYWx1cGUgUGFwZXIgJiBQYWNrYWdpbmcxFDASBgNVBAMMC0dQUCBS
b290IENBMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAkBqSDnWbZCnW
74fmft6yYogAN+G8ImFDO9ONmNzNhztxaGS5We3xvpyCPHczcwrBNMHd8QEvJn8y
eAmuAwplZlMbMdDi/4Ar5dfsr9Vm8IeZ9M1Q5IgE0xOinOFY3RP9GD8iJwFKSt52
tcjVD2rLgmkEbigpGVBLifpmm1ofn2ueM9LeU0TWKLecbTAwwMyK5g3qAuEliaR6
1cwCkVUZTn95DCKigf5P97EI0fRb2nwD0VXBy/39lciNcVc7ov2/1h1j91HIbsDQ
IixK3wCACRWl3KLEIn6WsmCB5woOY/j8qnMFhR9Uio4rz3tkWMkEZS5L3G7v7XyA
I6Jlt0HTNwIDAQABo0IwQDAPBgNVHRMBAf8EBTADAQH/MA4GA1UdDwEB/wQEAwIB
BjAdBgNVHQ4EFgQUeb6ZYG63fciBPbX9IF+0CRIPtNgwDQYJKoZIhvcNAQELBQAD
ggEBACaosU3NOLqG4sxPa+y7GBlLv2dr32kGjhhxv24Lf/xkkFQNj1B/lEwWUTcd
ZKjA2dhXgfZdSIUNocpLpCy8uSPfo3gCAORh7drm9D/iyY5ACgQSWPvRwTU0xQPf
FyC9dXyU6qQYlsBV0s+5AJbSCHQNljI/Pr49p3p3tp08iJMRMhNZC+jtPvoQnejZ
mct3fy8L18AbEGLuwMVm5UNMRRuTfHdd72PzReqyUvrWDrZ29z/qRLsqfr0WpX90
sXDUAmI+lAicuwvJwRGHr+UwrTfEqbJl9pYR0e4NqrGXeKx2aoXudA42j3dVZ9Cp
/bEqNPpuRvM1VID42j2sn0JJ+7I=
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
MIIDxDCCAqygAwIBAgIPQ9yDdQx3DlGbw1BDoJRrMA0GCSqGSIb3DQEBBQUAMGox
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEPMA0GA1UEBwwGU2VndWluMSQw
IgYDVQQKDBtHdWFkYWx1cGUgUGFwZXIgJiBQYWNrYWdpbmcxFDASBgNVBAMMC0dQ
UCBSb290IENBMB4XDTE0MTAwNzA4NDUwMFoXDTMwMTAwMzA4NDUwMFowbjELMAkG
A1UEBhMCVVMxDjAMBgNVBAgMBVRleGFzMQ8wDQYDVQQHDAZTZWd1aW4xJDAiBgNV
BAoMG0d1YWRhbHVwZSBQYXBlciAmIFBhY2thZ2luZzEYMBYGA1UEAwwPR1BQIFNl
cnZpY2VzIENBMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAs0xB8T3x
K7wqysX7SkUlURYjZ0AIXhRdsJhLlQGfSyOu+9Q5JwiBw3RN/Up4v7TOauMiRJ1a
27TvBvzrlUVTQmo+cP7pw2IbvCPjlU2ameSW4AfoVSVxnC8j/DTJXHpyyaMVNmiY
/tglFdBlq5pj+brJRxekOzZhHSPR735EoubUxLnBZDdAkqZglkn0GXhQJOCqcFqb
n5ATWw4EhvMpi+ApigjYTBuOOAUruOcDQzP0yHPH7bJeMasClz7WK1cAejN9lpIz
2I3SZjDBBf5HmWC5AH2BYMcaF1+MnXKA6B0sPHr3wOqr89DLtsseKfiGcuC3w0GN
3rQLN41Yp6vb0wIDAQABo2MwYTAPBgNVHRMBAf8EBTADAQH/MA4GA1UdDwEB/wQE
AwIBBjAdBgNVHQ4EFgQUZZj0HXGKqvfbChpx5en2Hf/qucwwHwYDVR0jBBgwFoAU
eb6ZYG63fciBPbX9IF+0CRIPtNgwDQYJKoZIhvcNAQEFBQADggEBAFh/6r3PFhtr
lYRgfeGYLJciXltTr6wSPnJw8HWor3ZNLs9hsKnCidul2Fcq/qtRdLn66yXwsmVc
ROsryI+y2GPvSBthEu7y0K2qqzhLoSXp9MhivP1KfmyKYc5yqm9slaOyapfXFbdY
g/GYHsIwmZHCA+y76u6FltPaVvmpLqogfFXfkDEMEHMzWUn7oq0sTbv3X0iJGR79
1I2uyKTR3+qfyAnbSGkPGq5JtIiY465SSCz9GAYH/yNR+qLFvB2iZE39mHt1yWff
Fk5YKfPFrgaplAx+1+80u+Pg684txkUF9T8r3axqeHIXBcA3cC8kD0E3H2dAGZce
QlzbbMbg6cE=
-----END CERTIFICATE-----

# --- LSB ---
-----BEGIN CERTIFICATE-----
MIIDnTCCAoWgAwIBAgIPOLjAN7qw08474x4YqxdUMA0GCSqGSIb3DQEBCwUAMGkx
CzAJBgNVBAYTAlVTMQ4wDAYDVQQIDAVUZXhhczEPMA0GA1UEBwwGQXVzdGluMSIw
IAYDVQQKDBlMb25lIFN0YXIgQmFrZXJ5IEFsbGlhbmNlMRUwEwYDVQQDDAxMU0JB
IFJvb3QgRzIwHhcNMjAwMjE4MTAwMDAwWhcNNDAwMjEzMTAwMDAwWjBpMQswCQYD
VQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxDzANBgNVBAcMBkF1c3RpbjEiMCAGA1UE
CgwZTG9uZSBTdGFyIEJha2VyeSBBbGxpYW5jZTEVMBMGA1UEAwwMTFNCQSBSb290
IEcyMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAsSdlRpj+tPcjuw43
GH2g1fbvsC0pF6GU8Y9G5B2h6T9zo5nnSWxA6cfRDkSATa8oUwpl0eIlVWhMqxZ0
ujtD0QCCdinaacMkbf07bQod8hGbQQxEm/ReEE67meD1s9XxNbSb4VTWT5j7KOG7
kyxmUNBA7dXtiO8cBj+T6y+IR1c34HDHbnPScaTBFvx57U6FWbHYchBUJtdSKXUy
D8Bk3/t57WU+3bzUZJ7Xe7Wif1BzackBf6XlkzZ6li6R0Qh07Oc1yeZdChWxvk6m
ECLnZTmOEDPbReYVJdJJLTe3948OlbEQIz4wyFOXObgYIvFrZB3qgkT/bkPP1OpE
KAukcQIDAQABo0IwQDAPBgNVHRMBAf8EBTADAQH/MA4GA1UdDwEB/wQEAwIBBjAd
BgNVHQ4EFgQUYXWpFnHfeQONzaNmZgTAO6IvD/0wDQYJKoZIhvcNAQELBQADggEB
AJH43adhqDzypDTwSGRlG0OJZXCNQt39ODD8h9eAxXzNggbP2dUCXUDRDEBhS94R
hCPnXtu8ZBXE4N1DoYKc3vktiGHQSC3CTFYabNBNaJJjL4FOX5isQx15/AyiCPyb
tsXk/YAumJmFd6uDKIKaDGeXEicQlhpJ0qEbtEngzjaVRfjJjfV1/a7QrkgKQysF
Hldtujsc+CgWouoBZT2cvG2LVdsceyd5RQf052r9gLLMEbQfE/iFzBbYnlYE/xSb
5ieOQTphhrI5x2vXGIxW9HeRzLfO/0uXhL73/VMCxMiiJ+dTa16KZ0/4kAjFGfUR
LiyjhyyXg3DEpkL0gyOqEAU=
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
MIIDwTCCAqmgAwIBAgIQALqQDQ3gDpBNdmlpgzQP0jANBgkqhkiG9w0BAQsFADBp
MQswCQYDVQQGEwJVUzEOMAwGA1UECAwFVGV4YXMxDzANBgNVBAcMBkF1c3RpbjEi
MCAGA1UECgwZTG9uZSBTdGFyIEJha2VyeSBBbGxpYW5jZTEVMBMGA1UEAwwMTFNC
QSBSb290IEcyMB4XDTIwMDIxODExMDAwMFoXDTM1MDIxNDExMDAwMFowazELMAkG
A1UEBhMCVVMxDjAMBgNVBAgMBVRleGFzMQ8wDQYDVQQHDAZBdXN0aW4xIjAgBgNV
BAoMGUxvbmUgU3RhciBCYWtlcnkgQWxsaWFuY2UxFzAVBgNVBAMMDkxTQkEgQ2xp
ZW50IENBMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAsIuydus2n3VO
nIamjHozTJBJxBqWW+R9snZYN75JSZy/gBrTn9uK44xqNUBHJFGpTvX90qfWArRK
tCjwQzefi85ji1grt63fkCoVSFiLcYUoVIhl38oeKPzgBr4QJozLiss1RFlMS7xT
SEr8YJeqG9BeLmRbtUhMX4sxd1b2tv3qiUPG31S3bQLFL8qLM0+CxBFa8iTEERQU
7oIFX0Z3mnuAEoW7fc8jIRPdMPnfM7tKQjqYdQNrBr+/thiYEAKNj98GQBVDuqMi
4OMlfA/UzodYx+JJJA8JhKduq6SvEBW73dV8CuHtAf/PranukFnQ7YhC/b1mhVB2
9OdKw3AV5QIDAQABo2MwYTAPBgNVHRMBAf8EBTADAQH/MA4GA1UdDwEB/wQEAwIB
BjAdBgNVHQ4EFgQUa5o3A7F3FZeNRst9IZx9NLc1bTUwHwYDVR0jBBgwFoAUYXWp
FnHfeQONzaNmZgTAO6IvD/0wDQYJKoZIhvcNAQELBQADggEBAEMv6iGSK5fq95ru
x8/HX0yrmUJiyl1avTtyEMMS5fZoHe3fYa54eLH7fsNLu/m4IXlP0jZixYsNkIRB
1hUqz+rtEDkZ3BPbz8RQzEAAxlZ7mDaa2iMAAGixK9qY/poIvTjDCTlqvkmMBL+q
KUHXtKknrEbFasdAAkd2qH3jOfXZG3z/JuNRONuZ9W7GWmAI7x8YMaIz7YqAkDo+
xYFwJ0nyzw+UpSOJ1r7k9TWKs7Lm36lEK7ULBXrGRfDBq7IJtXIck0cfyRvqf3Pu
MWmrTF1it1Xvq8Y1hGMv+QtNr7c/hhyt42WXG/ZANvksIzFw35kipPFrUXjmYNRD
axTRwCs=
-----END CERTIFICATE-----
```

## partners.csv

[Open the file](inputs/partners.csv) · CSV table, 1 KB

| partner\_code | partner | gateway\_account | identity\_on\_file | typical\_volume\_per\_day | sends | client\_software | cert\_change\_lead\_time | notes |
|---|---|---|---|---|---|---|---|---|
| HCC | Hill Country Creamery LLC | 40118 | /C=US/ST=Texas/L=Kerrville/O=Hill Country Creamery LLC/OU=EDI/CN=hcc-edi-01 | \~60 docs | 810, 856, 867 | Cleo Harmony | 15 business days | their IT is one person |
| RBP | Rio Bravo Produce Co | 40131 | /C=US/ST=Texas/L=McAllen/O=Rio Bravo Produce Co/OU=EDI/CN=b2b.rbp.mrf | \~140 docs | 810, 832, 856 | in-house (.NET 4.8) | 5 business days |   |
| BCL | Bexar Cold Logistics Inc | 40140 | /C=US/ST=Texas/L=San Antonio/O=Bexar Cold Logistics Inc/OU=EDI/CN=asn-gateway | \~210 docs | 856, 945, 947 | MuleSoft | 10 business days | cross-dock on Frio City Rd. ASNs go by route so late ones hurt |
| TCH | Tri-County Hospitality Group | 40152 | /C=US/ST=Texas/L=New Braunfels/O=Tri-County Hospitality Group/OU=EDI/CN=tchg-purchasing | \~95 docs | 850, 855 pull | vendor appliance (2013) | no changes possible before Q1 2027 replacement | biggest of the six by revenue. \$31M FY25 |
| GPP | Guadalupe Paper &amp; Packaging | 40166 | /C=US/ST=Texas/L=Seguin/O=Guadalupe Paper &amp; Packaging/OU=EDI/CN=gpp-vmi-prod | \~45 docs | 846, 810 | webMethods | 20 business days | new issuing CA takes a change board on their side |
| LSB | Lone Star Bakery Alliance | 40171 | /C=US/ST=Texas/L=Austin/O=Lone Star Bakery Alliance/OU=EDI/CN=lsba-orders | \~70 docs | 850, 810 | Cleo Harmony | 10 business days | co-op of 14 bakeries |

## repo-snapshot-rhel9.txt

[Open the file](inputs/repo-snapshot-rhel9.txt) · text, 2 KB

```
[svc-patch@repo01 ~]$ cat /srv/mirror/rhel9/SNAPSHOT
rhel-9.6 x86_64  BaseOS + AppStream   synced 2026-07-06 02:10 CDT
served at http://repo.missionreachfoods.com/rhel9/{BaseOS,AppStream}/
install tree / boot images: http://repo.missionreachfoods.com/rhel9/BaseOS/
no EPEL, no nginx.org repo, no internet from 10.60.20.0/24

[svc-patch@repo01 ~]$ dnf --disablerepo='*' --enablerepo='mirror-rhel9-*' module list nginx php nodejs
mirror-rhel9-appstream
Name         Stream      Profiles                                Summary
nginx        1.22        common [d]                              nginx webserver
nginx        1.24        common [d]                              nginx webserver
nginx        1.26        common [d]                              nginx webserver
nodejs       20          common [d], development, minimal, s2i   Javascript runtime
nodejs       22          common [d], development, minimal, s2i   Javascript runtime
php          8.2         common [d], devel, minimal              PHP scripting language
php          8.3         common [d], devel, minimal              PHP scripting language

Hint: [d]efault, [e]nabled, [x]disabled, [i]nstalled

[svc-patch@repo01 ~]$ dnf --disablerepo='*' --enablerepo='mirror-rhel9-*' list --available 'nginx*'     # with nginx:1.24 enabled
Available Packages
nginx.x86_64                            1:1.24.0-4.module+el9.6.0     mirror-rhel9-appstream
nginx-all-modules.noarch                1:1.24.0-4.module+el9.6.0     mirror-rhel9-appstream
nginx-core.x86_64                       1:1.24.0-4.module+el9.6.0     mirror-rhel9-appstream
nginx-filesystem.noarch                 1:1.24.0-4.module+el9.6.0     mirror-rhel9-appstream
nginx-mod-devel.x86_64                  1:1.24.0-4.module+el9.6.0     mirror-rhel9-appstream
nginx-mod-http-image-filter.x86_64      1:1.24.0-4.module+el9.6.0     mirror-rhel9-appstream
nginx-mod-http-perl.x86_64              1:1.24.0-4.module+el9.6.0     mirror-rhel9-appstream
nginx-mod-http-xslt-filter.x86_64       1:1.24.0-4.module+el9.6.0     mirror-rhel9-appstream
nginx-mod-mail.x86_64                   1:1.24.0-4.module+el9.6.0     mirror-rhel9-appstream
nginx-mod-stream.x86_64                 1:1.24.0-4.module+el9.6.0     mirror-rhel9-appstream

other bits people ask about, all present:
  policycoreutils-python-utils  nfs-utils  rsyslog  logrotate  chrony  firewalld
  open-vm-tools  audit  aide  setools-console  bind-utils  tcpdump  rsync
  rsyslog-gnutls  rsyslog-openssl  python3  openssl  tar  unzip
```

## ssl\_access\_log-20260707

[Open the file](inputs/ssl_access_log-20260707) · file, 3.6 MB

```
99.217.2.242 - - [07/Jul/2026:00:00:05 -0500] "GET /catalog/v2/prices?page=56 HTTP/1.1" 200 64609 692 273657 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
199.125.245.115 - - [07/Jul/2026:00:01:17 -0500] "GET /catalog/v2/items?page=7 HTTP/1.1" 200 77400 548 388548 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
136.61.215.23 - - [07/Jul/2026:00:01:21 -0500] "GET /catalog/v2/availability?page=31 HTTP/1.1" 200 361396 536 610363 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
99.217.2.242 - - [07/Jul/2026:00:03:54 -0500] "GET /catalog/v2/items?page=66 HTTP/1.1" 200 50491 672 348879 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
184.1.22.237 - - [07/Jul/2026:00:04:33 -0500] "GET /vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php HTTP/1.1" 404 5118 367 1081 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "python-requests/2.32.3"
174.190.222.155 - - [07/Jul/2026:00:07:40 -0500] "GET /xmlrpc.php HTTP/1.1" 404 5164 317 836 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "www.missionreachfoods.com" www.missionreachfoods.com "python-requests/2.32.3"
207.101.18.223 - - [07/Jul/2026:00:09:06 -0500] "GET /wp-login.php HTTP/1.1" 404 5026 261 922 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "www.missionreachfoods.com" www.missionreachfoods.com "-"
104.188.8.4 - - [07/Jul/2026:00:12:06 -0500] "GET /catalog/v2/availability?page=62 HTTP/1.1" 200 344499 621 465024 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
136.61.215.23 - - [07/Jul/2026:00:13:40 -0500] "GET /catalog/v2/availability?page=47 HTTP/1.1" 200 50214 686 646121 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
136.61.215.23 - - [07/Jul/2026:00:17:54 -0500] "GET /catalog/v2/availability?page=66 HTTP/1.1" 200 104883 556 486201 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
104.188.8.4 - - [07/Jul/2026:00:18:03 -0500] "GET /catalog/v2/prices?page=14 HTTP/1.1" 200 232809 695 86929 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
136.61.215.23 - - [07/Jul/2026:00:20:12 -0500] "GET /catalog/v2/prices?page=19 HTTP/1.1" 200 123040 677 371649 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
184.101.199.20 - - [07/Jul/2026:00:20:49 -0500] "GET /.git/config HTTP/1.1" 404 5091 203 1265 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "curl/8.7.1"
99.217.2.242 - - [07/Jul/2026:00:23:04 -0500] "GET /catalog/v2/prices?page=22 HTTP/1.1" 200 40625 706 333604 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
99.1.77.31 - - [07/Jul/2026:00:23:39 -0500] "GET /.env HTTP/1.1" 404 5200 198 1342 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "python-requests/2.32.3"
209.168.154.86 - - [07/Jul/2026:00:24:30 -0500] "GET /wp-login.php HTTP/1.1" 404 5108 331 1143 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "Mozilla/5.0"
199.125.245.115 - - [07/Jul/2026:00:25:50 -0500] "GET /catalog/v2/prices?page=3 HTTP/1.1" 200 264652 776 457929 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
199.125.245.115 - - [07/Jul/2026:00:26:11 -0500] "GET /catalog/v2/availability?page=34 HTTP/1.1" 200 99781 700 466144 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
136.137.131.201 - - [07/Jul/2026:00:31:39 -0500] "GET /vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php HTTP/1.1" 404 5007 236 731 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "curl/8.7.1"
47.230.225.159 - - [07/Jul/2026:00:34:05 -0500] "GET /catalog/v2/availability?page=78 HTTP/1.1" 200 113032 508 619953 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
47.230.225.159 - - [07/Jul/2026:00:38:57 -0500] "GET /catalog/v2/prices?page=36 HTTP/1.1" 200 333633 779 302058 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
162.55.196.215 - - [07/Jul/2026:00:40:06 -0500] "GET /catalog/v2/prices?page=21 HTTP/1.1" 200 259679 768 518795 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
72.78.33.179 - - [07/Jul/2026:00:40:51 -0500] "GET /phpmyadmin/ HTTP/1.1" 404 5106 418 1355 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "-"
47.9.23.115 - - [07/Jul/2026:00:49:12 -0500] "GET / HTTP/1.1" 200 31877 235 2998 TLSv1.1 ECDHE-RSA-AES256-SHA "-" www.missionreachfoods.com "Mozilla/5.0 zgrab/0.x"
104.173.94.166 - - [07/Jul/2026:00:50:38 -0500] "GET /xmlrpc.php HTTP/1.1" 404 5056 239 1420 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "-"
47.230.225.159 - - [07/Jul/2026:00:52:33 -0500] "GET /catalog/v2/items?page=29 HTTP/1.1" 200 338126 844 82684 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
99.217.2.242 - - [07/Jul/2026:00:53:34 -0500] "GET /catalog/v2/prices?page=13 HTTP/1.1" 200 279178 797 509964 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
47.1.158.94 - - [07/Jul/2026:00:54:41 -0500] "GET /catalog/v2/availability?page=39 HTTP/1.1" 200 304183 720 345605 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
199.125.245.115 - - [07/Jul/2026:00:54:42 -0500] "GET /catalog/v2/availability?page=62 HTTP/1.1" 200 338094 832 345679 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
199.125.245.115 - - [07/Jul/2026:00:59:00 -0500] "GET /catalog/v2/prices?page=20 HTTP/1.1" 200 218328 523 34269 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
99.217.2.242 - - [07/Jul/2026:00:59:36 -0500] "GET /catalog/v2/availability?page=16 HTTP/1.1" 200 319768 765 419049 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
66.212.92.166 - - [07/Jul/2026:00:59:39 -0500] "GET /catalog/v2/items?page=25 HTTP/1.1" 200 362544 626 567500 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
207.79.173.110 - - [07/Jul/2026:01:00:45 -0500] "GET /catalog/v2/prices?page=30 HTTP/1.1" 200 30479 560 352480 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
47.230.225.159 - - [07/Jul/2026:01:01:09 -0500] "GET /catalog/v2/prices?page=29 HTTP/1.1" 200 166109 540 690710 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
72.48.201.19 - - [07/Jul/2026:01:01:26 -0500] "POST /edi/inbound HTTP/1.1" 202 181 831778 364153 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "RBP.Edi.Client/4.8"
72.48.201.19 - - [07/Jul/2026:01:01:30 -0500] "POST /edi/inbound HTTP/1.1" 202 150 192041 1306111 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "RBP.Edi.Client/4.8"
38.122.70.9 - - [07/Jul/2026:01:01:50 -0500] "POST /edi/inbound HTTP/1.1" 202 125 161419 1260295 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Harmony/6.2"
66.196.14.82 - - [07/Jul/2026:01:03:12 -0500] "POST /edi/inbound HTTP/1.1" 202 169 61915 1961957 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Harmony/6.2"
207.79.173.110 - - [07/Jul/2026:01:04:35 -0500] "GET /catalog/v2/items?page=64 HTTP/1.1" 200 296664 564 345194 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
199.125.245.115 - - [07/Jul/2026:01:04:37 -0500] "GET /catalog/v2/prices?page=10 HTTP/1.1" 200 376254 750 80521 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
104.219.33.7 - - [07/Jul/2026:01:06:21 -0500] "POST /edi/inbound HTTP/1.1" 202 173 558017 1023396 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "AHC/1.0 (MuleSoft)"
69.15.88.130 - - [07/Jul/2026:01:07:24 -0500] "POST /edi/inbound HTTP/1.1" 202 133 442784 562710 TLSv1.2 AES256-GCM-SHA384 "-" api.missionreachfoods.com "-"
162.55.196.215 - - [07/Jul/2026:01:07:41 -0500] "GET /catalog/v2/prices?page=19 HTTP/1.1" 200 339408 787 49330 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
216.117.6.41 - - [07/Jul/2026:01:08:53 -0500] "POST /edi/inbound HTTP/1.1" 202 129 662448 764212 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "webMethods/10.15"
72.48.201.19 - - [07/Jul/2026:01:09:50 -0500] "POST /edi/inbound HTTP/1.1" 202 133 38247 2406637 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "RBP.Edi.Client/4.8"
66.212.92.166 - - [07/Jul/2026:01:10:13 -0500] "GET /catalog/v2/prices?page=38 HTTP/1.1" 200 333306 835 53567 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
99.74.29.107 - - [07/Jul/2026:01:10:38 -0500] "GET /wp-login.php HTTP/1.1" 403 5009 362 983 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "curl/8.7.1"
104.188.8.4 - - [07/Jul/2026:01:10:41 -0500] "GET /catalog/v2/items?page=76 HTTP/1.1" 200 246928 526 341194 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
69.15.88.130 - - [07/Jul/2026:01:11:31 -0500] "POST /edi/inbound HTTP/1.1" 202 192 698768 2672361 TLSv1.2 AES256-GCM-SHA384 "-" api.missionreachfoods.com "-"
199.125.245.115 - - [07/Jul/2026:01:11:50 -0500] "GET /catalog/v2/prices?page=74 HTTP/1.1" 200 285499 831 580065 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
199.125.245.115 - - [07/Jul/2026:01:13:01 -0500] "GET /catalog/v2/items?page=49 HTTP/1.1" 200 295831 538 314540 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
72.48.201.19 - - [07/Jul/2026:01:14:18 -0500] "POST /edi/inbound HTTP/1.1" 202 165 812706 2039974 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "RBP.Edi.Client/4.8"
66.196.14.82 - - [07/Jul/2026:01:14:36 -0500] "POST /edi/inbound HTTP/1.1" 202 133 343655 171089 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Harmony/6.2"
47.230.225.159 - - [07/Jul/2026:01:15:35 -0500] "GET /catalog/v2/items?page=71 HTTP/1.1" 200 274262 718 102900 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
47.230.225.159 - - [07/Jul/2026:01:16:47 -0500] "GET /catalog/v2/availability?page=14 HTTP/1.1" 200 21827 679 361531 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
47.1.158.94 - - [07/Jul/2026:01:17:40 -0500] "GET /catalog/v2/availability?page=40 HTTP/1.1" 200 303104 660 518788 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
47.230.225.159 - - [07/Jul/2026:01:19:11 -0500] "GET /catalog/v2/availability?page=70 HTTP/1.1" 200 138777 739 536485 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
104.219.33.7 - - [07/Jul/2026:01:19:40 -0500] "POST /edi/inbound HTTP/1.1" 202 134 750971 1529762 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "AHC/1.0 (MuleSoft)"
136.61.215.23 - - [07/Jul/2026:01:20:10 -0500] "GET /catalog/v2/items?page=29 HTTP/1.1" 200 71576 748 289630 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
216.117.6.41 - - [07/Jul/2026:01:22:16 -0500] "POST /edi/inbound HTTP/1.1" 202 102 774843 1000583 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "webMethods/10.15"
69.15.88.130 - - [07/Jul/2026:01:22:31 -0500] "POST /edi/inbound HTTP/1.1" 202 106 618130 840542 TLSv1.2 AES256-GCM-SHA384 "-" api.missionreachfoods.com "-"
199.125.245.115 - - [07/Jul/2026:01:25:40 -0500] "GET /catalog/v2/prices?page=57 HTTP/1.1" 200 365908 535 29589 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
38.122.70.9 - - [07/Jul/2026:01:26:39 -0500] "POST /edi/inbound HTTP/1.1" 202 178 178114 1661968 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Harmony/6.2"
199.125.245.115 - - [07/Jul/2026:01:27:46 -0500] "GET /catalog/v2/availability?page=71 HTTP/1.1" 200 151949 870 127616 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
104.219.33.7 - - [07/Jul/2026:01:29:13 -0500] "POST /edi/inbound HTTP/1.1" 202 122 843483 197035 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "AHC/1.0 (MuleSoft)"
24.63.145.185 - - [07/Jul/2026:01:31:06 -0500] "GET /products/feed.xml HTTP/1.1" 200 2841907 408 477329 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "www.missionreachfoods.com" www.missionreachfoods.com "PriceSync/3.1"
104.219.33.7 - - [07/Jul/2026:01:31:16 -0500] "POST /edi/inbound HTTP/1.1" 202 112 639498 2707375 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "AHC/1.0 (MuleSoft)"
199.125.245.115 - - [07/Jul/2026:01:32:01 -0500] "GET /catalog/v2/prices?page=25 HTTP/1.1" 200 184778 635 596045 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
104.188.8.4 - - [07/Jul/2026:01:33:27 -0500] "GET /catalog/v2/prices?page=75 HTTP/1.1" 200 166788 896 37409 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
69.15.88.130 - - [07/Jul/2026:01:34:20 -0500] "GET /edi/outbound/855 HTTP/1.1" 200 86811 895 794703 TLSv1.2 AES256-GCM-SHA384 "-" api.missionreachfoods.com "-"
69.15.88.130 - - [07/Jul/2026:01:36:19 -0500] "GET /edi/outbound/855 HTTP/1.1" 200 83058 785 533291 TLSv1.2 AES256-GCM-SHA384 "-" api.missionreachfoods.com "-"
66.212.92.166 - - [07/Jul/2026:01:37:46 -0500] "GET /catalog/v2/availability?page=19 HTTP/1.1" 200 258347 769 578785 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
104.219.33.7 - - [07/Jul/2026:01:38:56 -0500] "POST /edi/inbound HTTP/1.1" 202 96 383702 2551676 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "AHC/1.0 (MuleSoft)"
136.61.215.23 - - [07/Jul/2026:01:39:00 -0500] "GET /catalog/v2/prices?page=49 HTTP/1.1" 200 226560 568 115180 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
47.230.225.159 - - [07/Jul/2026:01:39:15 -0500] "GET /catalog/v2/items?page=4 HTTP/1.1" 200 113263 574 435395 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
104.219.33.7 - - [07/Jul/2026:01:39:20 -0500] "POST /edi/inbound HTTP/1.1" 202 196 850302 954253 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "AHC/1.0 (MuleSoft)"
47.1.158.94 - - [07/Jul/2026:01:40:16 -0500] "GET /catalog/v2/availability?page=75 HTTP/1.1" 200 277655 875 421936 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
136.18.95.92 - - [07/Jul/2026:01:40:49 -0500] "GET /.git/config HTTP/1.1" 403 5191 349 454 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "www.missionreachfoods.com" www.missionreachfoods.com "Mozilla/5.0"
209.82.155.217 - - [07/Jul/2026:01:40:59 -0500] "GET /products/feed.xml HTTP/1.1" 200 2841907 540 189323 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "www.missionreachfoods.com" www.missionreachfoods.com "PriceSync/3.1"
184.39.83.73 - - [07/Jul/2026:01:43:03 -0500] "GET /phpmyadmin/ HTTP/1.1" 404 5030 313 1041 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "-"
136.61.215.23 - - [07/Jul/2026:01:43:57 -0500] "GET /catalog/v2/availability?page=73 HTTP/1.1" 200 255837 586 138062 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "api.missionreachfoods.com" api.missionreachfoods.com "okhttp/4.12.0"
66.196.14.82 - - [07/Jul/2026:01:44:18 -0500] "POST /edi/inbound HTTP/1.1" 202 141 534531 2724608 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Harmony/6.2"
104.219.33.7 - - [07/Jul/2026:01:46:36 -0500] "POST /edi/inbound HTTP/1.1" 202 179 398252 648517 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "AHC/1.0 (MuleSoft)"
207.79.173.110 - - [07/Jul/2026:01:46:45 -0500] "GET /catalog/v2/availability?page=15 HTTP/1.1" 200 106218 832 181726 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"
207.79.173.110 - - [07/Jul/2026:01:46:57 -0500] "GET /catalog/v2/items?page=74 HTTP/1.1" 200 103065 702 109772 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
216.117.6.41 - - [07/Jul/2026:01:48:14 -0500] "POST /edi/inbound HTTP/1.1" 202 93 24662 2851099 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "webMethods/10.15"
38.122.70.9 - - [07/Jul/2026:01:49:23 -0500] "POST /edi/inbound HTTP/1.1" 202 178 135593 1837722 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Harmony/6.2"
69.15.88.130 - - [07/Jul/2026:01:50:16 -0500] "POST /edi/inbound HTTP/1.1" 202 128 789999 2140525 TLSv1.2 AES256-GCM-SHA384 "-" api.missionreachfoods.com "-"
174.116.181.41 - - [07/Jul/2026:01:51:56 -0500] "GET / HTTP/1.1" 200 31877 159 1803 TLSv1.1 ECDHE-RSA-AES256-SHA "-" www.missionreachfoods.com "Mozilla/5.0 zgrab/0.x"
162.190.225.114 - - [07/Jul/2026:01:53:28 -0500] "GET /vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php HTTP/1.1" 404 5090 297 1367 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "-"
69.15.88.130 - - [07/Jul/2026:01:53:41 -0500] "POST /edi/inbound HTTP/1.1" 202 187 714491 2755251 TLSv1.2 AES256-GCM-SHA384 "-" api.missionreachfoods.com "-"
99.217.2.242 - - [07/Jul/2026:01:55:05 -0500] "GET /catalog/v2/availability?page=38 HTTP/1.1" 200 193151 500 64908 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "axios/1.7.2"
104.167.16.231 - - [07/Jul/2026:01:55:59 -0500] "GET /products/feed.xml HTTP/1.1" 200 2841907 478 377426 TLSv1.2 ECDHE-RSA-AES128-GCM-SHA256 "www.missionreachfoods.com" www.missionreachfoods.com "PriceSync/3.1"
66.196.14.82 - - [07/Jul/2026:01:57:00 -0500] "POST /edi/inbound HTTP/1.1" 202 93 741928 1492370 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Harmony/6.2"
207.79.173.110 - - [07/Jul/2026:01:57:58 -0500] "GET /catalog/v2/items?page=29 HTTP/1.1" 200 210860 850 630917 TLSv1.2 ECDHE-RSA-AES256-GCM-SHA384 "api.missionreachfoods.com" api.missionreachfoods.com "Toast-Connector/2.4"

… (the rest is in the original file)
```

## vhosts.conf

[Open the file](inputs/vhosts.conf) · CONF file, 6 KB

```
# web01:/etc/httpd/conf.d/vhosts.conf
# public IP is NATed straight to 10.60.20.10, so %h / Require ip see the real client

Listen 443 https
SSLPassPhraseDialog    exec:/usr/libexec/httpd-ssl-pass-dialog
SSLSessionCache        shmcb:/run/httpd/sslcache(512000)
SSLSessionCacheTimeout 300
SSLRandomSeed startup file:/dev/urandom 256
SSLCryptoDevice builtin

SSLProtocol            all -SSLv2 -SSLv3
SSLCipherSuite         HIGH:MEDIUM:!aNULL:!MD5:!SEED:!IDEA
SSLHonorCipherOrder    on
SSLCertificateFile      /etc/pki/tls/certs/star.missionreachfoods.com.crt
SSLCertificateChainFile /etc/pki/tls/certs/star.missionreachfoods.com-chain.crt
SSLCertificateKeyFile   /etc/pki/tls/private/star.missionreachfoods.com.key

Header always set X-Content-Type-Options "nosniff"

ProxyRequests Off
ProxyPreserveHost On
ProxyTimeout 600

# ---------------------------------------------------------------- port 80
<VirtualHost *:80>
    ServerName www.missionreachfoods.com
    ServerAlias missionreachfoods.com orders.missionreachfoods.com api.missionreachfoods.com vendors.missionreachfoods.com
    RewriteEngine On
    RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [R=301,L]
</VirtualHost>

# ---------------------------------------------------------------- www
<VirtualHost *:443>
    ServerName www.missionreachfoods.com
    ServerAlias missionreachfoods.com
    DocumentRoot /data/www/site
    SSLEngine on
    CustomLog logs/ssl_access_log ssl_ext
    ErrorLog  logs/www_error_log

    AllowEncodedSlashes NoDecode

    RewriteEngine On
    RewriteCond %{HTTP_HOST} ^missionreachfoods\.com$ [NC]
    RewriteRule ^ https://www.missionreachfoods.com%{REQUEST_URI} [R=301,L]

    # old site -> new site
    RewriteMap lc     int:tolower
    RewriteMap legacy txt:/etc/httpd/maps/legacy.map
    RewriteCond ${legacy:${lc:%{REQUEST_URI}}} (.+)
    RewriteRule ^ %1 [R=301,L]

    # pre-2014 catalogue links, still on laminated order sheets
    RewriteCond %{QUERY_STRING} (?:^|&)sku=([0-9A-Za-z-]+)
    RewriteRule ^/item\.php$ /products/%1? [R=301,L]

    <Directory /data/www/site>
        Options -Indexes +MultiViews
    </Directory>
    <FilesMatch "\.(css|js|png|jpe?g|gif|svg|woff2?|pdf)$">
        Header set Cache-Control "public, max-age=2592000"
    </FilesMatch>

    Alias /specs/ /mnt/specs/
    <Directory /mnt/specs>
        Options Indexes
        IndexOptions FancyIndexing NameWidth=*
        Require all granted
    </Directory>

    # catalogue app renders these, photos included
    ProxyPass        /products/feed.xml !
    ProxyPass        /products/ http://10.60.30.31:9000/ nocanon
    ProxyPassReverse /products/ http://10.60.30.31:9000/
    ProxyPass        /contact/send http://10.60.30.31:9010/send
    ProxyPassReverse /contact/send http://10.60.30.31:9010/send

    <Location /server-status>
        SetHandler server-status
        Require ip 10.60.5.0/24
    </Location>

    ErrorDocument 404 /errors/404.html
    ErrorDocument 503 /errors/maint.html
</VirtualHost>

# ---------------------------------------------------------------- orders
<Proxy balancer://orders>
    BalancerMember http://10.60.30.21:8080 route=ord1 retry=30
    BalancerMember http://10.60.30.22:8080 route=ord2 retry=30
    ProxySet stickysession=JSESSIONID|jsessionid lbmethod=byrequests
</Proxy>

<VirtualHost *:443>
    ServerName orders.missionreachfoods.com
    SSLEngine on
    CustomLog logs/ssl_access_log ssl_ext
    ErrorLog  logs/orders_error_log
    RequestHeader set X-Forwarded-Proto "https"

    Alias /static/ /data/www/orders-static/
    <Directory /data/www/orders-static>
        Options None
        Header set Cache-Control "public, max-age=31536000, immutable"
    </Directory>

    <Location /admin/>
        Require ip 10.0.0.0/8
    </Location>

    ProxyPass        /static/ !
    ProxyPass        /live/   ws://10.60.30.41:3000/live/
    ProxyPass        /        balancer://orders/
    ProxyPassReverse /        balancer://orders/
</VirtualHost>

# ---------------------------------------------------------------- api
# partners come in with their own client cert on /edi/ only.
# /hooks/ is the card processor + the fuel card people, /catalog/v2/ is key auth in the app
<VirtualHost *:443>
    ServerName api.missionreachfoods.com
    SSLEngine on
    CustomLog logs/ssl_access_log ssl_ext
    ErrorLog  logs/api_error_log

    SSLCACertificateFile /etc/pki/tls/partners/partners-ca.pem
    SSLVerifyClient none
    SSLVerifyDepth  3
    SSLOptions      +StdEnvVars +LegacyDNStringFormat

    RequestHeader set   X-Forwarded-Proto "https"
    RequestHeader unset X-Client-DN
    RequestHeader unset X-Client-Serial

    <Location /edi/>
        SSLVerifyClient require
        RequestHeader set X-Client-DN     "%{SSL_CLIENT_S_DN}s"
        RequestHeader set X-Client-Serial "%{SSL_CLIENT_M_SERIAL}s"
    </Location>

    ProxyPass        /edi/        http://10.60.30.61:8200/edi/
    ProxyPassReverse /edi/        http://10.60.30.61:8200/edi/
    ProxyPass        /catalog/v2/ http://10.60.30.61:8200/catalog/v2/
    ProxyPass        /hooks/      http://10.60.30.61:8210/hooks/
</VirtualHost>

# ---------------------------------------------------------------- pod (driver handhelds)
<VirtualHost *:443>
    ServerName pod.missionreachfoods.com
    SSLEngine on
    CustomLog logs/ssl_access_log ssl_ext
    ErrorLog  logs/pod_error_log
    RequestHeader set X-Forwarded-Proto "https"

    # no unit number, no service
    RewriteEngine On
    RewriteCond %{HTTP:Device_Id} ^$
    RewriteRule ^ - [F]

    ProxyPass        / http://10.60.30.71:8080/
    ProxyPassReverse / http://10.60.30.71:8080/
</VirtualHost>

# ---------------------------------------------------------------- vendors (DAM)
<VirtualHost *:443>
    ServerName vendors.missionreachfoods.com
    SSLEngine on
    CustomLog logs/ssl_access_log ssl_ext
    ErrorLog  logs/vendors_error_log
    RequestHeader set X-Forwarded-Proto "https"

    ProxyPass        / http://10.60.30.51:8090/
    ProxyPassReverse / http://10.60.30.51:8090/
</VirtualHost>

# promo2019 vhost removed 2020-01-06 SC
```

## web-p-build-sheet.xlsx

[Open the file](inputs/web-p-build-sheet.xlsx) · Excel workbook, 11 KB

**Sheet: VMs**

| item | web-p1 | web-p2 | remarks |
|---|---|---|---|
| fqdn | web-p1.missionreachfoods.com | web-p2.missionreachfoods.com | short names in CMDB |
| CMDB / change | CI-20871 | CI-20872 | CHG-11846 |
| vCPU / RAM | 4 / 8 GB | 4 / 8 GB | can grow later, not this month |
| firmware | UEFI, secure boot on | UEFI, secure boot on |   |
| disk 1 | sda 80 GB | sda 80 GB | see Disk layout |
| disk 2 | sdb 120 GB | sdb 120 GB | /data |
| nic | ens192, VLAN 620 | ens192, VLAN 620 | VMXNET3 |
| ip | 10.60.20.11/24 | 10.60.20.12/24 | static |
| gateway | 10.60.20.1 | 10.60.20.1 |   |
| dns | 10.60.5.10, 10.60.5.11 | 10.60.5.10, 10.60.5.11 | search missionreachfoods.com |
| ntp | ntp1.missionreachfoods.com, ntp2.missionreachfoods.com | same | America/Chicago |
| syslog | logs1.missionreachfoods.com (10.60.5.20):6514 tcp/tls | same | collector uses the public wildcard, so the normal system trust store covers it |
| boots from | boot ISO + inst.ks=http://repo.missionreachfoods.com/ks/&lt;host&gt;.cfg | same | install tree in repo-snapshot-rhel9.txt |
| state | empty, powered off | empty, powered off | SC 29 Jun |

**Sheet: Disk layout**

| mount | size | fs | device | mount options | remarks |
|---|---|---|---|---|---|
| /boot/efi | 600 MB | vfat | sda |   |   |
| /boot | 1 GB | xfs | sda | nodev,nosuid |   |
| swap | 4 GB | swap | sda / vg\_sys |   |   |
| / | 20 GB | xfs | sda / vg\_sys |   |   |
| /home | 2 GB | xfs | sda / vg\_sys | nodev,nosuid |   |
| /tmp | 4 GB | xfs | sda / vg\_sys | nodev,nosuid,noexec |   |
| /var | 10 GB | xfs | sda / vg\_sys | nodev | about 8.5 GB free once patched |
| /var/tmp | 2 GB | xfs | sda / vg\_sys | nodev,nosuid,noexec |   |
| /var/log | 20 GB | xfs | sda / vg\_sys | nodev,nosuid,noexec | web01 writes \~410 MB of access log a day before gzip |
| /var/log/audit | 5 GB | xfs | sda / vg\_sys | nodev,nosuid,noexec |   |
| /data | rest of sdb | xfs | sdb / vg\_data | nodev,nosuid | web content. 22 GB used on web01 today |
| This is the standard web template (T-RHEL9-WEB r3). Storage sizes the LUNs off it so the sda numbers are fixed until the next refresh. |   |   |   |   |   |

**Sheet: Files already there**

| what | where it will be | who puts it there | remarks |
|---|---|---|---|
| wildcard cert | /etc/pki/tls/certs/star.missionreachfoods.com.crt | InfoSec, after first boot | leaf only, RSA 2048, SANs \*.missionreachfoods.com + apex |
| intermediate | /etc/pki/tls/certs/star.missionreachfoods.com-chain.crt | InfoSec, after first boot |   |
| key | /etc/pki/tls/private/star.missionreachfoods.com.key | InfoSec, after first boot | 0600 root, no passphrase |
| partner CAs | /etc/pki/tls/partners/partners-ca.pem | InfoSec, after first boot | same file as in this folder |
| site content | /data/www/site, /data/www/orders-static | CI publish job, see mail | user deploy |
| spec sheets | filer01.missionreachfoods.com:/export/specs | NFS v4.1, read only | web01 has it on /mnt/specs |

**Sheet: Accounts**

| account | purpose | groups | ssh public key | remarks |
|---|---|---|---|---|
| root |   |   | none | locked, console rescue goes through vCenter |
| scrabtree | admin | wheel | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIIxbrqlF7233/x9hqXXOaI1U9Oa3WcIxuH1IoJMhzGVh scrabtree@mrf-admin | sudo without password until PAM is joined, SC |
| deploy | CI publish into /data/www |   | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIO501kdetEQlx8kG+YvoUnMZNpdrkHEvfTc4qWxSmC+K deploy@ci01 | uid 1450 on web01, owns /data/www. needs a shell for rsync |

**Sheet: Flows today**

| from | to | port | what | remarks |
|---|---|---|---|---|
| internet | 10.60.20.10 (web01) | 80, 443 | NAT from 203.0.113.38 | goes away with web01 |
| 10.60.20.10 | 10.60.30.21, .22 | 8080 | orders Tomcats | host firewall on each, source locked to .10 |
| 10.60.20.10 | 10.60.30.31 | 9000, 9010 | catalogue app, contact form | same |
| 10.60.20.10 | 10.60.30.41 | 3000 | live truck hub | same |
| 10.60.20.10 | 10.60.30.51 | 8090 | DAM | same |
| 10.60.20.10 | 10.60.30.61 | 8200, 8210 | EDI gateway, hooks | same |
| 10.60.20.10 | 10.60.30.71 | 8080 | POD service | same |
| 10.60.20.10 | filer01 10.60.40.15 | 2049 | specs export | export list on the filer is by host |
| 10.60.5.0/24 | 10.60.20.0/24 | 22 | admin ssh, and CI at 10.60.5.31 |   |
| 10.60.20.4, .5 | 10.60.20.11, .12 | 80, 443, 8443, 8081 | load balancers | opened on the VLAN 9 Jul PK |

**Sheet: Names**

| name | points at now | ttl | remarks |
|---|---|---|---|
| missionreachfoods.com / www | 203.0.113.38 | 300 | dropped to 300 on 8 Jul |
| orders | 203.0.113.38 | 300 |   |
| api | 203.0.113.38 | 300 | one name for every partner, it is in all their contracts |
| vendors | 203.0.113.38 | 300 |   |
| pod | 203.0.113.38 | 300 |   |
| Piotr makes the DNS changes on the night. .38 stays NATed to web01 until it is powered off on Fri 31 July. |   |   |   |
