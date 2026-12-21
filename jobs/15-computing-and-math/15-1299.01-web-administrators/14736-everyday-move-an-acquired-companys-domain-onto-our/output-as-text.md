# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## db.maumeebendlinen.com

[Open the file](output/db.maumeebendlinen.com) · COM file, 2 KB

```
;
; maumeebendlinen.com          Maumee Bend Towel & Linen Co., project ACQ-2026-02
; Acquired domain, hosted per IS-214.  Primary: ns1.springwellslinen.com
; S-nn = line on the Services tab of the integration worksheet, revision 4
;
$ORIGIN maumeebendlinen.com.
$TTL 3600
@               IN SOA  ns1.springwellslinen.com. hostmaster.springwellslinen.com. (
                        2026051601      ; serial
                        7200            ; refresh
                        1800            ; retry
                        1209600         ; expire
                        900 )           ; negative cache
; --- name servers
@       86400   IN NS   ns1.springwellslinen.com.
@       86400   IN NS   ns2.springwellslinen.com.
; --- web                                       first-week TTL 300, raise 23 May 2026
@       300     IN A    203.0.113.40
www     300     IN CNAME maumeebendlinen.com.
careers 300     IN CNAME maumeebendlinen.com.   ; S-03, answered by web02
; --- mail                                      first-week TTL 300 on MX, raise 23 May 2026
@       300     IN MX   10 mx1.springwellslinen.com.
@       300     IN MX   20 mx2.springwellslinen.com.
; RouteTally (S-05) sends as billing@ until 30 Jun 2026.  After that date:
; SPF becomes "v=spf1 -all" and DMARC becomes p=reject.
@               IN TXT  "v=spf1 include:_spf.routetally.net -all"       ; S-05, until 30 Jun 2026
_dmarc          IN TXT  "v=DMARC1; p=quarantine; rua=mailto:dmarc@springwellslinen.com"
; --- certificate authority
@               IN CAA  0 issue "digicert.com"
@               IN CAA  0 issue "letsencrypt.org"       ; S-04, LinenTrack renews orders, until 30 Sep 2026
; --- outside services kept
orders          IN CNAME maumeebend.portal.linentrack.net.      ; S-04 LinenTrack, until 30 Sep 2026
rt1._domainkey  IN CNAME rt1.dkim.u4120.routetally.net.         ; S-05 RouteTally, until 30 Jun 2026
rt2._domainkey  IN CNAME rt2.dkim.u4120.routetally.net.         ; S-05 RouteTally, until 30 Jun 2026
em412           IN CNAME u4120.bounce.routetally.net.           ; S-05 RouteTally, until 30 Jun 2026
plantvpn        IN A    192.0.2.77                              ; S-06 plant VPN, until 31 Dec 2026
dosing          IN A    192.0.2.78                              ; S-07 dosing controller, until 31 Dec 2026
; S-08 Google Search Console, until 31 May 2027
@               IN TXT  "google-site-verification=q7Xw2LrT9bKfE0uNmZc5HsVdJ4yPaG1oRi8tQeUx3Mk"
```

## main.cf

[Open the file](output/main.cf) · CF file, 2 KB

```
# /etc/postfix/main.cf                    mx1 and mx2 (same file on both)
# Springwells Linen & Uniform Service, inbound and outbound mail gateways
# Last change: 2026-05-16  maumeebendlinen.com added (ACQ-2026-02)

compatibility_level = 3.6
queue_directory = /var/spool/postfix
command_directory = /usr/sbin
daemon_directory = /usr/lib/postfix/sbin
data_directory = /var/lib/postfix
mail_owner = postfix
setgid_group = postdrop

# --- identity
# myhostname is set per machine in master.cf
mydomain = springwellslinen.com
myorigin = $mydomain
mydestination = localhost.$mydomain, localhost
inet_interfaces = all
inet_protocols = ipv4
smtpd_banner = $myhostname ESMTP
biff = no
append_dot_mydomain = no

# --- who may relay
mynetworks = 127.0.0.0/8, 10.20.0.0/16
# our own domain is passed inward to the mailbox servers
relay_domains = springwellslinen.com
relay_recipient_maps = hash:/etc/postfix/relay_recipients
transport_maps = hash:/etc/postfix/transport
alias_maps = hash:/etc/aliases
alias_database = hash:/etc/aliases
local_recipient_maps = $alias_maps

# --- acquired domains (IS-214).  One map file for each domain.
virtual_alias_domains =
    bluewatercoverall.com,
    lapeertowel.com,
    maumeebendlinen.com
virtual_alias_maps =
    hash:/etc/postfix/virtual.d/bluewatercoverall.com,
    hash:/etc/postfix/virtual.d/lapeertowel.com,
    hash:/etc/postfix/virtual.d/maumeebendlinen.com

# --- TLS
smtpd_tls_cert_file = /etc/postfix/tls/mx.springwellslinen.com.fullchain.pem
smtpd_tls_key_file = /etc/postfix/tls/mx.springwellslinen.com.key
smtpd_tls_security_level = may
smtp_tls_security_level = may
smtp_tls_CAfile = /etc/ssl/certs/ca-certificates.crt
smtpd_tls_session_cache_database = btree:${data_directory}/smtpd_scache
smtp_tls_session_cache_database = btree:${data_directory}/smtp_scache

# --- acceptance
smtpd_helo_required = yes
disable_vrfy_command = yes
smtpd_relay_restrictions =
    permit_mynetworks,
    reject_unauth_destination
smtpd_recipient_restrictions =
    permit_mynetworks,
    reject_non_fqdn_recipient,
    reject_unknown_sender_domain,
    reject_unlisted_recipient
unknown_virtual_alias_reject_code = 550
unknown_relay_recipient_reject_code = 550

# --- filtering
milter_default_action = accept
smtpd_milters = inet:127.0.0.1:8891, inet:127.0.0.1:11332
non_smtpd_milters = $smtpd_milters

# --- limits
message_size_limit = 36700160
mailbox_size_limit = 0
maximal_queue_lifetime = 4d
bounce_queue_lifetime = 1d
recipient_delimiter =
```

## maumeebendlinen.com.conf

[Open the file](output/maumeebendlinen.com.conf) · CONF file, 6 KB

```
# /etc/nginx/conf.d/acquired/maumeebendlinen.com.conf
# Maumee Bend Towel & Linen Co., project ACQ-2026-02.  Hosted per IS-214.  web02
# Read inside the http { } block of nginx.conf; TLS protocol and cipher
# settings, and the default server, are set there.
#
# Redirects follow the Web tab of the integration worksheet, revision 4.
# "return" with a full address does not carry the old query string over.

# /products.php?cat=N   (other arguments, such as &page=2, make no difference)
map $arg_cat $maumeebendlinen_products {
    default https://www.springwellslinen.com/rental;
    1       https://www.springwellslinen.com/rental/table-linen;
    2       https://www.springwellslinen.com/rental/table-linen/napkins;
    3       https://www.springwellslinen.com/rental/aprons;
    4       https://www.springwellslinen.com/rental/kitchen-towels;
    5       https://www.springwellslinen.com/rental/chef-wear;
    6       https://www.springwellslinen.com/rental/hospitality/bed-linen;
    7       https://www.springwellslinen.com/rental/hospitality/bath-linen;
    8       https://www.springwellslinen.com/rental/healthcare/patient-gowns;
    9       https://www.springwellslinen.com/rental/healthcare/scrubs;
    10      https://www.springwellslinen.com/rental/floor-mats;
    11      https://www.springwellslinen.com/rental/uniforms;
    12      https://www.springwellslinen.com/rental/restroom;
}

# /services.php?id=NAME
map $arg_id $maumeebendlinen_services {
    default     https://www.springwellslinen.com/industries;
    restaurants https://www.springwellslinen.com/industries/restaurants;
    hotels      https://www.springwellslinen.com/industries/hospitality;
    clinics     https://www.springwellslinen.com/industries/healthcare;
    industrial  https://www.springwellslinen.com/industries/manufacturing;
}

# --- maumeebendlinen.com and www
server {
    listen 80;
    listen 443 ssl http2;
    server_name maumeebendlinen.com www.maumeebendlinen.com;

    ssl_certificate     /etc/nginx/tls/maumeebendlinen.com.fullchain.pem;
    ssl_certificate_key /etc/nginx/tls/maumeebendlinen.com.key;

    access_log /var/log/nginx/acquired/maumeebendlinen.com.access.log combined;
    error_log  /var/log/nginx/acquired/maumeebendlinen.com.error.log warn;

    # old pages
    location = /                      { return 301 https://www.springwellslinen.com/locations/toledo; }
    location = /index.php             { return 301 https://www.springwellslinen.com/locations/toledo; }
    location = /index.html            { return 301 https://www.springwellslinen.com/locations/toledo; }
    location = /about.php             { return 301 https://www.springwellslinen.com/about; }
    location = /about/history.html    { return 301 "https://www.springwellslinen.com/about/history#toledo"; }
    location = /about/team.html       { return 301 https://www.springwellslinen.com/about; }
    location = /about/plant-tour.html { return 301 https://www.springwellslinen.com/locations/toledo/plant; }
    location = /products.php          { return 301 $maumeebendlinen_products; }
    location = /item.php              { return 301 https://www.springwellslinen.com/rental; }
    location = /services.php          { return 301 $maumeebendlinen_services; }
    location = /service-area.php      { return 301 "https://www.springwellslinen.com/locations/toledo#service-area"; }
    location = /contact.php           { return 301 https://www.springwellslinen.com/contact/toledo; }
    location = /Contact.php           { return 301 https://www.springwellslinen.com/contact/toledo; }
    location = /careers.php           { return 301 https://www.springwellslinen.com/careers/toledo; }

    # short links.  /clean is painted on the trucks, with and without the closing slash
    location = /clean                 { return 301 "https://www.springwellslinen.com/contact/toledo?src=truck"; }
    location = /clean/                { return 301 "https://www.springwellslinen.com/contact/toledo?src=truck"; }
    location = /linencare             { return 301 https://www.springwellslinen.com/resources/linen-care-guide.pdf; }

    # order portal at LinenTrack (S-04, needed until 30 Sep 2026)
    location = /pay.php               { return 301 https://orders.maumeebendlinen.com/pay; }
    location /account/                { return 301 https://orders.maumeebendlinen.com/; }

    # documents
    location = "/docs/Linen Care Guide.pdf"    { return 301 https://www.springwellslinen.com/resources/linen-care-guide.pdf; }
    location = "/docs/Credit Application.pdf"  { return 301 https://www.springwellslinen.com/forms/credit-application; }
    location = "/docs/Textile Loss Policy.pdf" { return 301 https://www.springwellslinen.com/resources/loss-and-damage; }
    location /docs/sds/               { return 301 https://www.springwellslinen.com/resources/safety-data-sheets; }
    location /docs/                   { return 301 https://www.springwellslinen.com/resources; }

    # withdrawn
    location = /docs/W-9.pdf               { return 410; }
    location = "/docs/Price List 2019.pdf" { return 410; }
    location = "/docs/Price List 2023.pdf" { return 410; }

    # news and gallery
    location = /news/2024/new-tunnel-washer.html { return 301 https://www.springwellslinen.com/locations/toledo/plant; }
    location = /news/2025/hospital-week.html     { return 301 https://www.springwellslinen.com/industries/healthcare; }
    location /news/                   { return 301 https://www.springwellslinen.com/news; }
    location /gallery/                { return 301 https://www.springwellslinen.com/locations/toledo/plant; }

    # everything else
    location /                        { return 301 https://www.springwellslinen.com/locations/toledo; }
}

# --- careers.maumeebendlinen.com (S-03), every page to one address
server {
    listen 80;
    listen 443 ssl http2;
    server_name careers.maumeebendlinen.com;

    ssl_certificate     /etc/nginx/tls/maumeebendlinen.com.fullchain.pem;
    ssl_certificate_key /etc/nginx/tls/maumeebendlinen.com.key;

    access_log /var/log/nginx/acquired/maumeebendlinen.com.access.log combined;
    error_log  /var/log/nginx/acquired/maumeebendlinen.com.error.log warn;

    location /                        { return 301 https://www.springwellslinen.com/careers/toledo; }
}
```

## virtual.d/maumeebendlinen.com

[Open the file](output/virtual.d/maumeebendlinen.com) · COM file, 9 KB

```
# /etc/postfix/virtual.d/maumeebendlinen.com
# Maumee Bend Towel & Linen Co., project ACQ-2026-02.  Hosted per IS-214.
# Addresses not listed are refused (550 5.1.1).  No catch-all.

# --- role addresses (IS-214 section 5.4)
postmaster@maumeebendlinen.com          hostmaster@springwellslinen.com
abuse@maumeebendlinen.com               hostmaster@springwellslinen.com
hostmaster@maumeebendlinen.com          hostmaster@springwellslinen.com
webmaster@maumeebendlinen.com           webmaster@springwellslinen.com

# --- people
jrojas@maumeebendlinen.com              jorge.rojas@springwellslinen.com
jorge@maumeebendlinen.com               jorge.rojas@springwellslinen.com
plantmanager@maumeebendlinen.com        jorge.rojas@springwellslinen.com
kmensah@maumeebendlinen.com             kelly.mensah@springwellslinen.com
kelly@maumeebendlinen.com               kelly.mensah@springwellslinen.com
officemanager@maumeebendlinen.com       kelly.mensah@springwellslinen.com
myang@maumeebendlinen.com               marcus.yang@springwellslinen.com
marcus@maumeebendlinen.com              marcus.yang@springwellslinen.com
routesupervisor@maumeebendlinen.com     marcus.yang@springwellslinen.com
lsmith@maumeebendlinen.com              leilani.smith@springwellslinen.com
leilani@maumeebendlinen.com             leilani.smith@springwellslinen.com
# Mr. Griffin has left; his mail goes to Mr. Rojas
rgriffin@maumeebendlinen.com            jorge.rojas@springwellslinen.com
robert@maumeebendlinen.com              jorge.rojas@springwellslinen.com
owner@maumeebendlinen.com               jorge.rojas@springwellslinen.com
president@maumeebendlinen.com           jorge.rojas@springwellslinen.com

# --- office
info@maumeebendlinen.com                tol-office@springwellslinen.com
contact@maumeebendlinen.com             tol-office@springwellslinen.com
hello@maumeebendlinen.com               tol-office@springwellslinen.com
billing@maumeebendlinen.com             tol-billing@springwellslinen.com
statements@maumeebendlinen.com          tol-billing@springwellslinen.com
invoices@maumeebendlinen.com            tol-billing@springwellslinen.com
ar@maumeebendlinen.com                  tol-billing@springwellslinen.com
receivables@maumeebendlinen.com         tol-billing@springwellslinen.com
collections@maumeebendlinen.com         tol-billing@springwellslinen.com
ap@maumeebendlinen.com                  ap-invoices@springwellslinen.com
payables@maumeebendlinen.com            ap-invoices@springwellslinen.com
vendors@maumeebendlinen.com             ap-invoices@springwellslinen.com
payroll@maumeebendlinen.com             payroll@springwellslinen.com
hr@maumeebendlinen.com                  hr@springwellslinen.com
# jobs@ and careers@ do not follow hr@
jobs@maumeebendlinen.com                recruiting@springwellslinen.com
careers@maumeebendlinen.com             recruiting@springwellslinen.com
purchasing@maumeebendlinen.com          procurement@springwellslinen.com
buyer@maumeebendlinen.com               procurement@springwellslinen.com

# --- customers
orders@maumeebendlinen.com              tol-orders@springwellslinen.com
order@maumeebendlinen.com               tol-orders@springwellslinen.com
linenorders@maumeebendlinen.com         tol-orders@springwellslinen.com
service@maumeebendlinen.com             tol-service@springwellslinen.com
customerservice@maumeebendlinen.com     tol-service@springwellslinen.com
cs@maumeebendlinen.com                  tol-service@springwellslinen.com
shortages@maumeebendlinen.com           tol-service@springwellslinen.com
sales@maumeebendlinen.com               tol-sales@springwellslinen.com
quotes@maumeebendlinen.com              tol-sales@springwellslinen.com
newaccounts@maumeebendlinen.com         tol-sales@springwellslinen.com
sales2@maumeebendlinen.com              tol-sales@springwellslinen.com
dispatch@maumeebendlinen.com            tol-dispatch@springwellslinen.com
afterhours@maumeebendlinen.com          tol-dispatch@springwellslinen.com
# emergency@ goes to Dispatch and to Mr. Yang, both
emergency@maumeebendlinen.com           tol-dispatch@springwellslinen.com, marcus.yang@springwellslinen.com

# --- plant
receiving@maumeebendlinen.com           tol-receiving@springwellslinen.com
shipping@maumeebendlinen.com            tol-receiving@springwellslinen.com
cartroom@maumeebendlinen.com            tol-receiving@springwellslinen.com
maintenance@maumeebendlinen.com         tol-maintenance@springwellslinen.com
boiler@maumeebendlinen.com              tol-maintenance@springwellslinen.com
facilities@maumeebendlinen.com          tol-maintenance@springwellslinen.com
washfloor@maumeebendlinen.com           tol-production@springwellslinen.com
tunnelwasher@maumeebendlinen.com        tol-production@springwellslinen.com
finishing@maumeebendlinen.com           tol-production@springwellslinen.com
ironers@maumeebendlinen.com             tol-production@springwellslinen.com
mending@maumeebendlinen.com             tol-production@springwellslinen.com
nightshift@maumeebendlinen.com          tol-production@springwellslinen.com
2ndshift@maumeebendlinen.com            tol-production@springwellslinen.com
inventory@maumeebendlinen.com           tol-inventory@springwellslinen.com
parlevels@maumeebendlinen.com           tol-inventory@springwellslinen.com
par@maumeebendlinen.com                 tol-inventory@springwellslinen.com
safety@maumeebendlinen.com              safety@springwellslinen.com, jorge.rojas@springwellslinen.com
osha@maumeebendlinen.com                safety@springwellslinen.com, jorge.rojas@springwellslinen.com

# --- routes (new numbers run out of step with the old from route 10 on)
route01@maumeebendlinen.com             tol-route601@springwellslinen.com
route02@maumeebendlinen.com             tol-route602@springwellslinen.com
route03@maumeebendlinen.com             tol-route603@springwellslinen.com
route04@maumeebendlinen.com             tol-route604@springwellslinen.com
perrysburg@maumeebendlinen.com          tol-route604@springwellslinen.com
route05@maumeebendlinen.com             tol-route605@springwellslinen.com
route06@maumeebendlinen.com             tol-route606@springwellslinen.com
route07@maumeebendlinen.com             tol-route607@springwellslinen.com
bowlinggreen@maumeebendlinen.com        tol-route607@springwellslinen.com
route08@maumeebendlinen.com             tol-route608@springwellslinen.com
route09@maumeebendlinen.com             tol-route609@springwellslinen.com
route10@maumeebendlinen.com             tol-route609@springwellslinen.com
route11@maumeebendlinen.com             tol-route610@springwellslinen.com
route12@maumeebendlinen.com             tol-route611@springwellslinen.com
monroe@maumeebendlinen.com              tol-route611@springwellslinen.com
route14@maumeebendlinen.com             tol-route612@springwellslinen.com
route15@maumeebendlinen.com             tol-route613@springwellslinen.com
route16@maumeebendlinen.com             tol-route612@springwellslinen.com
routespare@maumeebendlinen.com          tol-dispatch@springwellslinen.com
swing@maumeebendlinen.com               tol-dispatch@springwellslinen.com

# --- groups, written out as the members' new mailboxes, each once
managers@maumeebendlinen.com            jorge.rojas@springwellslinen.com, kelly.mensah@springwellslinen.com,
                                        marcus.yang@springwellslinen.com, leilani.smith@springwellslinen.com
healthcare@maumeebendlinen.com          tol-service@springwellslinen.com, leilani.smith@springwellslinen.com,
                                        tol-route604@springwellslinen.com, tol-route607@springwellslinen.com
hospitals@maumeebendlinen.com           tol-service@springwellslinen.com, leilani.smith@springwellslinen.com,
                                        tol-route604@springwellslinen.com, tol-route607@springwellslinen.com
plantfloor@maumeebendlinen.com          tol-production@springwellslinen.com, tol-maintenance@springwellslinen.com
oncall@maumeebendlinen.com              tol-maintenance@springwellslinen.com, tol-dispatch@springwellslinen.com,
                                        jorge.rojas@springwellslinen.com
drivers@maumeebendlinen.com             tol-route601@springwellslinen.com, tol-route602@springwellslinen.com,
                                        tol-route603@springwellslinen.com, tol-route604@springwellslinen.com,
                                        tol-route605@springwellslinen.com, tol-route606@springwellslinen.com,
                                        tol-route607@springwellslinen.com, tol-route608@springwellslinen.com,
                                        tol-route609@springwellslinen.com, tol-route610@springwellslinen.com,
                                        tol-route611@springwellslinen.com, tol-route612@springwellslinen.com,
                                        tol-route613@springwellslinen.com, tol-dispatch@springwellslinen.com,
                                        marcus.yang@springwellslinen.com
```
