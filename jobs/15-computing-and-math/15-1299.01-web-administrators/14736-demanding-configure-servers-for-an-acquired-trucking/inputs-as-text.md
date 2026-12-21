# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## edge01-nginx-T.txt

[Open the file](inputs/edge01-nginx-T.txt) · text, 5 KB

```
[root@edge01 ~]# nginx -v
nginx version: nginx/1.26.2
[root@edge01 ~]# nginx -T
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
# configuration file /etc/nginx/nginx.conf:
user  nginx;
worker_processes  auto;
error_log  /var/log/nginx/error.log notice;
pid        /run/nginx.pid;

events {
    worker_connections  4096;
}

http {
    include       /etc/nginx/mime.types;
    default_type  application/octet-stream;

    log_format  main  '$remote_addr - $remote_user [$time_local] "$request" $status $body_bytes_sent '
                      '"$http_referer" "$http_user_agent" $host $request_time';
    access_log  /var/log/nginx/access.log  main;

    sendfile             on;
    keepalive_timeout    65;
    server_tokens        off;
    client_max_body_size 8m;

    ssl_protocols        TLSv1.2 TLSv1.3;
    ssl_session_cache    shared:SSL:20m;
    ssl_prefer_server_ciphers off;

    gzip on;
    gzip_types text/css application/javascript application/json image/svg+xml;

    include /etc/nginx/conf.d/*.conf;
}

# configuration file /etc/nginx/snippets/proxy.conf:
# house proxy settings, include in every proxied location
proxy_http_version  1.1;
proxy_set_header    Host              $http_host;
proxy_set_header    X-Real-IP         $remote_addr;
proxy_set_header    X-Forwarded-For   $proxy_add_x_forwarded_for;
proxy_set_header    X-Forwarded-Proto $scheme;
proxy_connect_timeout 5s;
proxy_read_timeout  30s;
proxy_send_timeout  30s;

# configuration file /etc/nginx/conf.d/00-default.conf:
# everything on 80 goes to https on the main site
server {
    listen 80 default_server;
    server_name _;
    location /.well-known/acme-challenge/ { root /var/www/acme; }
    location / { return 301 https://www.norumbegafreight.com$request_uri; }
}

# configuration file /etc/nginx/conf.d/10-www.conf:
# certs on this box: certbot, http-01, Let's Encrypt, renew timer twice daily
server {
    listen 203.0.113.10:443 ssl default_server;
    server_name norumbegafreight.com norumbegalogistics.com www.norumbegalogistics.com;
    ssl_certificate     /etc/letsencrypt/live/www.norumbegafreight.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/www.norumbegafreight.com/privkey.pem;
    return 301 https://www.norumbegafreight.com$request_uri;
}

server {
        listen 203.0.113.10:443 ssl;
        server_name www.norumbegafreight.com;
        ssl_certificate     /etc/letsencrypt/live/www.norumbegafreight.com/fullchain.pem;
        ssl_certificate_key /etc/letsencrypt/live/www.norumbegafreight.com/privkey.pem;
        root /srv/www/current;

        # 2024 site rebuild
        rewrite ^/(.+)/$ https://www.norumbegafreight.com/$1 permanent;
        location = /services                { return 301 https://www.norumbegafreight.com/shipping; }
        location = /services/reefer         { return 301 https://www.norumbegafreight.com/shipping/temperature-controlled; }
        location = /locations               { return 301 https://www.norumbegafreight.com/terminals; }
        location = /locations/presqueisle   { return 301 https://www.norumbegafreight.com/terminals/presque-isle; }
        location = /tools/fuel              { return 301 https://www.norumbegafreight.com/resources/fuel-surcharge; }
        location = /rates                   { return 301 https://www.norumbegafreight.com/quote; }
        location = /customs                 { return 301 https://www.norumbegafreight.com/shipping/cross-border; }
        location = /claims                  { return 301 https://www.norumbegafreight.com/resources/claims; }
        location = /osd                     { return 301 https://www.norumbegafreight.com/claims; }
        location = /forms                   { return 301 https://www.norumbegafreight.com/resources/forms; }
        location = /about-us                { return 301 https://www.norumbegafreight.com/about; }
        location = /employment              { return 301 https://www.norumbegafreight.com/careers; }
        location = /jobs/drivers            { return 301 https://www.norumbegafreight.com/careers/drivers; }
        location = /home                    { return 301 https://www.norumbegafreight.com/; }
        location = /insurance               { return 301 https://www.norumbegafreight.com/resources/insurance-certificate; }
        location ~ ^/services/(ltl|truckload|expedited|cross-border|hazmat)$ { return 301 https://www.norumbegafreight.com/shipping/$1; }
        location ~ ^/locations/([a-z-]+)$ { return 301 https://www.norumbegafreight.com/terminals/$1; }

        location ~ ^/(fr/suivi|track|quote|pickup|fr/ramassage)$ {
            include /etc/nginx/snippets/proxy.conf;
            proxy_pass http://10.10.60.31:8080;
        }

        location / {
            try_files $uri $uri.html $uri/index.html =404;
        }
        error_page 404 /404.html;
}

# configuration file /etc/nginx/conf.d/20-portal.conf:
server {
    listen 203.0.113.11:443 ssl;
    server_name portal.norumbegafreight.com api.norumbegafreight.com;
    ssl_certificate     /etc/letsencrypt/live/portal.norumbegafreight.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/portal.norumbegafreight.com/privkey.pem;
    client_max_body_size 20m;
    location / {
        include /etc/nginx/snippets/proxy.conf;
        proxy_pass http://10.10.60.35:8080;
    }
}
[root@edge01 ~]# ip -br addr
lo      UNKNOWN  127.0.0.1/8
ens192  UP       203.0.113.10/27 203.0.113.11/27 203.0.113.14/27
ens224  UP       10.10.60.10/24
```

## howell-handover-2026-03-09.eml

[Open the file](inputs/howell-handover-2026-03-09.eml) · email, 3 KB

```
From: Dwight Howell <dhowell@stcroixexpress.com>
To: Janice Payne <jpayne@norumbegafreight.com>
Cc: George Young <gyoung@norumbegafreight.com>, Arthur Williams <awilliams@norumbegafreight.com>
Date: Mon, 09 Mar 2026 17:18:40 -0400
Subject: St. Croix handover, exports are in the folder

Janice,

Everything you asked for is in the folder. Notes so nobody has to ring me at the weekend.

The rack. Three machines at Downeast: WEB1, MAIL1, FS1. Downeast also runs our DNS and a spare mail server (mxbackup) that takes mail when MAIL1 is down and passes it to MAIL1 when it is back. It keeps trying for five days.

DNS. Downeast changes records by ticket only. They work tickets Monday to Friday, 8 to 5, and they ask for two business days. I have never got a change out of them on a weekend. The registrar account is mine, though, and I can point the domain at new name servers myself any day, takes a minute. George's ns1 and ns2 have both been pulling a copy of the zone from Downeast since February 20. When you say go, he makes ns1 the master and ns2 pulls from ns1.

Certificate. It is a DigiCert wildcard, *.stcroixexpress.com plus the bare name, good until June 14. I have it with the key as a .pfx and will give it to George on a stick.

Copiers. 14 of them across the five terminals. They scan to email with no login on port 25, to mail.stcroixexpress.com or smtp.stcroixexpress.com depending on who set them up. I am doing the rounds in April to change them, not before.

Mail. The address export is complete, every address I have set up is in it. The wildcard line at the bottom has been there since 2008. Whatever isn't a real address drops into the office mailbox and the front desk picks through it, mostly junk.
The tracking file is all mail in and out since February 8. The server takes up to 35 MB a message.

Web. Two weeks of IIS logs, nothing filtered. WEB1 answers on 80 and 443 the same way. It doesn't care about capitals in addresses, and people have been typing them all kinds of ways since 1998. The web.config is what is on APP1 now, I copied it over as is.

FS1. The share list has sizes and my comments. Staff are used to \\SCX-FS1\ paths but they mostly go by drive letter. The job that cleared old dash-cam video has been off since December. I was going to turn it back on once the move was over.

My last day is the 31st.

Dwight
```

## mx1-postfix.txt

[Open the file](inputs/mx1-postfix.txt) · text, 11 KB

```
[root@mx1 ~]# postconf -n
alias_database = hash:/etc/aliases
alias_maps = hash:/etc/aliases
biff = no
bounce_queue_lifetime = 2d
command_directory = /usr/sbin
compatibility_level = 3.6
daemon_directory = /usr/libexec/postfix
data_directory = /var/lib/postfix
disable_vrfy_command = yes
header_checks = pcre:/etc/postfix/header_checks
inet_interfaces = 203.0.113.25, 10.10.50.25, 127.0.0.1
inet_protocols = ipv4
mail_owner = postfix
message_size_limit = 15728640
milter_default_action = accept
mydestination = $myhostname, localhost.$mydomain, localhost
mydomain = norumbegafreight.com
myhostname = mx1.norumbegafreight.com
mynetworks = 127.0.0.0/8, 10.10.0.0/16, 10.20.0.0/16, 10.30.0.0/16
myorigin = $mydomain
non_smtpd_milters = $smtpd_milters
queue_directory = /var/spool/postfix
relay_domains = norumbegafreight.com
relay_recipient_maps = proxy:ldap:/etc/postfix/ldap-recipients.cf
smtp_bind_address = 203.0.113.27
smtp_tls_security_level = may
smtpd_banner = $myhostname ESMTP
smtpd_client_connection_rate_limit = 120
smtpd_helo_required = yes
smtpd_milters = inet:127.0.0.1:11332
smtpd_recipient_restrictions = permit_mynetworks, reject_unauth_destination, reject_unknown_sender_domain
smtpd_reject_unlisted_sender = yes
smtpd_relay_restrictions = permit_mynetworks, reject_unauth_destination
smtpd_tls_cert_file = /etc/letsencrypt/live/mx1.norumbegafreight.com/fullchain.pem
smtpd_tls_key_file = /etc/letsencrypt/live/mx1.norumbegafreight.com/privkey.pem
smtpd_tls_security_level = may
transport_maps = hash:/etc/postfix/transport
unknown_local_recipient_reject_code = 550
virtual_alias_domains = norumbegalogistics.com
virtual_alias_maps = hash:/etc/postfix/virtual

[root@mx1 ~]# cat /etc/postfix/transport
norumbegafreight.com      smtp:[10.10.50.20]
norumbegalogistics.com    smtp:[10.10.50.20]

[root@mx1 ~]# ssh mx2 'postconf -n' | diff - <(postconf -n)
< inet_interfaces = 203.0.113.26, 10.10.50.26, 127.0.0.1
< myhostname = mx2.norumbegafreight.com
< smtp_bind_address = 203.0.113.28
(cert paths differ too; everything else is pushed from mx1)

[root@mx1 ~]# cat /etc/postfix/virtual
# /etc/postfix/virtual   mx1 is master, rsync to mx2 after postmap
# last edit 2026-01-27 gy

# --- logistics arm, folded in 2017 ---
@norumbegalogistics.com                       @norumbegafreight.com

# --- role addresses ---
postmaster@norumbegafreight.com               webadmin@norumbegafreight.com, gyoung@norumbegafreight.com
abuse@norumbegafreight.com                    webadmin@norumbegafreight.com, gyoung@norumbegafreight.com
hostmaster@norumbegafreight.com               gyoung@norumbegafreight.com
webmaster@norumbegafreight.com                webadmin@norumbegafreight.com
info@norumbegafreight.com                     custserv@norumbegafreight.com
contact@norumbegafreight.com                  custserv@norumbegafreight.com
customerservice@norumbegafreight.com          custserv@norumbegafreight.com
sales@norumbegafreight.com                    sales-east@norumbegafreight.com, sales-west@norumbegafreight.com
quotes@norumbegafreight.com                   sales-east@norumbegafreight.com, sales-west@norumbegafreight.com
rates@norumbegafreight.com                    pricing@norumbegafreight.com
claims@norumbegafreight.com                   claims-intake@norumbegafreight.com
osd@norumbegafreight.com                      claims-intake@norumbegafreight.com
billing@norumbegafreight.com                  ar-team@norumbegafreight.com
ar@norumbegafreight.com                       ar-team@norumbegafreight.com
remit@norumbegafreight.com                    ar-team@norumbegafreight.com
ap@norumbegafreight.com                       ap-team@norumbegafreight.com
invoices@norumbegafreight.com                 ap-team@norumbegafreight.com
hr@norumbegafreight.com                       hr-service@norumbegafreight.com
payroll@norumbegafreight.com                  payroll-team@norumbegafreight.com
jobs@norumbegafreight.com                     recruiting@norumbegafreight.com
careers@norumbegafreight.com                  recruiting@norumbegafreight.com
benefits@norumbegafreight.com                 hr-service@norumbegafreight.com
safety@norumbegafreight.com                   fleet-safety@norumbegafreight.com
edi@norumbegafreight.com                      edi-support@norumbegafreight.com
dispatch@norumbegafreight.com                 dispatch-bgr@norumbegafreight.com
pickup@norumbegafreight.com                   dispatch-bgr@norumbegafreight.com
pickups@norumbegafreight.com                  dispatch-bgr@norumbegafreight.com
tracing@norumbegafreight.com                  custserv@norumbegafreight.com
pod@norumbegafreight.com                      pod-intake@norumbegafreight.com
bol@norumbegafreight.com                      pod-intake@norumbegafreight.com
press@norumbegafreight.com                    gclark@norumbegafreight.com
media@norumbegafreight.com                    gclark@norumbegafreight.com
legal@norumbegafreight.com                    general-counsel@norumbegafreight.com
privacy@norumbegafreight.com                  general-counsel@norumbegafreight.com
scan@norumbegafreight.com                     pod-intake@norumbegafreight.com
fleet@norumbegafreight.com                    shop-bgr@norumbegafreight.com
maintenance@norumbegafreight.com              shop-bgr@norumbegafreight.com
breakdown@norumbegafreight.com                shop-bgr@norumbegafreight.com, dispatch-bgr@norumbegafreight.com

# --- terminals ---
# Houlton closed 10/2023, Bangor covers
dispatch-hlt@norumbegafreight.com             dispatch-bgr@norumbegafreight.com
# Rockland nights
dispatch-rkl@norumbegafreight.com             dispatch-wtv@norumbegafreight.com
# Dover NH closed 2019
dispatch-nh@norumbegafreight.com              dispatch-ptl@norumbegafreight.com
# Houlton closed 10/2023
dock-hlt@norumbegafreight.com                 bangor-dock@norumbegafreight.com
# Lewiston weekend cover
dispatch-lew@norumbegafreight.com             dispatch-aug@norumbegafreight.com
# Dover NH closed 2019
dock-nh@norumbegafreight.com                  portland-dock@norumbegafreight.com
# Portland shop closed 2022
shop-ptl@norumbegafreight.com                 shop-bgr@norumbegafreight.com
# Skowhegan is a drop yard
dispatch-skw@norumbegafreight.com             dispatch-wtv@norumbegafreight.com

# --- people: name changes, leavers ---
# B. Graham left 8/2021, Safety wanted his vendor mail
bgraham@norumbegafreight.com                  fleet-safety@norumbegafreight.com
# retired 11/2022
btrott@norumbegafreight.com                   esprague@norumbegafreight.com
# name change 6/2021
cbouchard@norumbegafreight.com                kcyr@norumbegafreight.com
# retired 11/2023
cfrost@norumbegafreight.com                   cdube@norumbegafreight.com
# left 6/2024
dcushing@norumbegafreight.com                 frobb@norumbegafreight.com
# retired 11/2022
dhooper@norumbegafreight.com                  arobb@norumbegafreight.com
# name change 7/2022
eclark@norumbegafreight.com                   wviolette@norumbegafreight.com
# left 3/2018
eguptill@norumbegafreight.com                 rfletcher@norumbegafreight.com
# left 6/2018
ekelley@norumbegafreight.com                  fcote@norumbegafreight.com
# left 9/2024
fjordan@norumbegafreight.com                  sleavitt@norumbegafreight.com
# retired 4/2025
fstewart@norumbegafreight.com                 hhall@norumbegafreight.com
# name change 3/2019
gbagley@norumbegafreight.com                  lcrane@norumbegafreight.com
# retired 3/2021
ghatt@norumbegafreight.com                    abell@norumbegafreight.com
# retired 12/2021
gkinney@norumbegafreight.com                  kcarter@norumbegafreight.com
# name change 8/2024
gsprague@norumbegafreight.com                 bcorey@norumbegafreight.com
# left 11/2024
hbagley@norumbegafreight.com                  psherrard@norumbegafreight.com
# retired 6/2022
hbarker@norumbegafreight.com                  shall@norumbegafreight.com
# retired 7/2023
hbeckwith@norumbegafreight.com                kmclellan@norumbegafreight.com
# left 5/2024
hcote@norumbegafreight.com                    pkilby@norumbegafreight.com
# left 10/2025
hdennison@norumbegafreight.com                hroix@norumbegafreight.com
# name change 8/2024
hward@norumbegafreight.com                    rwatts@norumbegafreight.com
# left 1/2024
jbeal@norumbegafreight.com                    cjohnson@norumbegafreight.com
# left 6/2025
khooper@norumbegafreight.com                  lclark@norumbegafreight.com
# name change 8/2023
lgagnon@norumbegafreight.com                  pmclellan@norumbegafreight.com
# retired 11/2024
lmoores@norumbegafreight.com                  fmahar@norumbegafreight.com
# retired 4/2024
lzwicker@norumbegafreight.com                 phall@norumbegafreight.com
# name change 3/2024, keep - cards and customers still use it
mlevesque@norumbegafreight.com                mouellette@norumbegafreight.com
# left 12/2021
mrichardson@norumbegafreight.com              mtrask@norumbegafreight.com
# name change 9/2019
msprague@norumbegafreight.com                 mouellette@norumbegafreight.com
# left 5/2018
nanderson@norumbegafreight.com                ecrane@norumbegafreight.com
# retired 1/2021
nbouchard@norumbegafreight.com                cdaigle@norumbegafreight.com
# left 10/2024
nellis@norumbegafreight.com                   swatts@norumbegafreight.com
# name change 9/2018
nfarley@norumbegafreight.com                  lemery@norumbegafreight.com
# left 3/2019
npomeroy@norumbegafreight.com                 akilby@norumbegafreight.com
# name change 1/2023
pgetchell@norumbegafreight.com                pmarshall@norumbegafreight.com
# retired 6/2022
rcyr@norumbegafreight.com                     bangor-dock@norumbegafreight.com
# retired 8/2020
rouellette@norumbegafreight.com               kfoss@norumbegafreight.com
# retired 3/2023
sgray@norumbegafreight.com                    gdoucette@norumbegafreight.com
# retired 1/2023
swright@norumbegafreight.com                  wlambert@norumbegafreight.com
# left 2/2021
tbishop@norumbegafreight.com                  dkelley@norumbegafreight.com
# left 4/2024
tellis@norumbegafreight.com                   nbailey@norumbegafreight.com
# left 7/2019
tlambert@norumbegafreight.com                 pross@norumbegafreight.com
# name change 11/2022
tlevesque@norumbegafreight.com                psmith@norumbegafreight.com
# name change 8/2020
tmonahan@norumbegafreight.com                 sthompson@norumbegafreight.com
# retired 7/2023
wcurrier@norumbegafreight.com                 ecook@norumbegafreight.com
# left 4/2023
wharmon@norumbegafreight.com                  mbailey@norumbegafreight.com
# retired 4/2023
wlevesque@norumbegafreight.com                ndennison@norumbegafreight.com

# --- projects ---
winterfreight2024@norumbegafreight.com        pricing@norumbegafreight.com
tms-project@norumbegafreight.com              edi-support@norumbegafreight.com, webadmin@norumbegafreight.com
st-croix-project@norumbegafreight.com         webadmin@norumbegafreight.com, gyoung@norumbegafreight.com, nreed@norumbegafreight.com
```

## scx-mail-and-people.xlsx

[Open the file](inputs/scx-mail-and-people.xlsx) · Excel workbook, 19 KB

**Sheet: Mail server export**

| SCX-MAIL1 address export, stcroixexpress.com, run 03/09/2026 16:42 |   |   |   |   |   |
|---|---|---|---|---|---|
| Address | Type | Delivers to / members | Mailbox MB | Last logon | Created |
| 204@stcroixexpress.com | Alias | edi@stcroixexpress.com |   |   | 08/28/2021 |
| 990@stcroixexpress.com | Alias | edi@stcroixexpress.com |   |   | 04/03/2010 |
| accounting@stcroixexpress.com | Alias | billing@stcroixexpress.com |   |   | 11/04/2009 |
| agent.grandmanan@stcroixexpress.com | Forward | freight@whalecovelines.ca |   |   | 05/08/2021 |
| agent.ststephen@stcroixexpress.com | Forward | dispatch@chamcooktransfer.ca |   |   | 09/04/2018 |
| agent.woodstock@stcroixexpress.com | Forward | office@carletonagency.ca |   |   | 01/23/2023 |
| aharmon@stcroixexpress.com | Mailbox |   | 10013 | 03/03/2026 | 05/27/2021 |
| akinney@stcroixexpress.com | Mailbox |   | 3497 | 03/09/2026 | 06/29/2016 |
| all@stcroixexpress.com | Group | (all mailboxes) |   |   | 11/02/2014 |
| amclellan@stcroixexpress.com | Mailbox |   | 15346 | 03/09/2026 | 03/03/2020 |
| ap@stcroixexpress.com | Alias | billing@stcroixexpress.com |   |   | 06/14/2020 |
| aparks@stcroixexpress.com | Mailbox |   | 9573 | 12/27/2025 | 04/06/2009 |
| atrott@stcroixexpress.com | Mailbox |   | 15230 | 03/08/2026 | 03/07/2022 |
| aviolette@stcroixexpress.com | Mailbox |   | 7561 | 12/13/2025 | 12/25/2020 |
| benefits@stcroixexpress.com | Alias | hr@stcroixexpress.com |   |   | 08/07/2018 |
| bfarley@stcroixexpress.com | Mailbox |   | 13252 | 03/08/2026 | 11/22/2024 |
| bgraham@stcroixexpress.com | Mailbox |   | 14695 | 03/02/2026 | 09/17/2022 |
| bhayward@stcroixexpress.com | Mailbox |   | 15607 | 03/03/2026 | 02/22/2015 |
| billing@stcroixexpress.com | Shared |   | 24890 | 03/09/2026 | 12/30/2012 |
| bmarshall@stcroixexpress.com | Mailbox |   | 1011 | 03/09/2026 | 02/02/2021 |
| bol@stcroixexpress.com | Alias | pod@stcroixexpress.com |   |   | 07/08/2009 |
| bpomeroy@stcroixexpress.com | Mailbox |   | 13618 | 03/08/2026 | 12/29/2017 |
| bwatts@stcroixexpress.com | Mailbox |   | 1418 | 03/08/2026 | 12/09/2017 |
| calais@stcroixexpress.com | Alias | office@stcroixexpress.com |   |   | 09/06/2015 |
| calbert@stcroixexpress.com | Mailbox |   | 13901 | 03/09/2026 | 02/23/2018 |
| cargo.claims@stcroixexpress.com | Alias | claims@stcroixexpress.com |   |   | 01/13/2014 |
| cbell@stcroixexpress.com | Mailbox |   | 13660 | 03/07/2026 | 07/24/2019 |
| cbrackett@stcroixexpress.com | Mailbox |   | 10894 | 03/09/2026 | 06/29/2021 |
| ccorey@stcroixexpress.com | Mailbox |   | 3761 | 03/04/2026 | 05/29/2023 |
| chooper@stcroixexpress.com | Mailbox |   | 4277 | 03/05/2026 | 08/22/2009 |
| claims@stcroixexpress.com | Shared |   | 3491 | 03/08/2026 | 03/04/2011 |
| cmoores@stcroixexpress.com | Mailbox |   | 10230 | 03/08/2026 | 08/12/2018 |
| contact@stcroixexpress.com | Alias | office@stcroixexpress.com |   |   | 06/24/2015 |
| credit@stcroixexpress.com | Alias | billing@stcroixexpress.com |   |   | 06/30/2014 |
| csr@stcroixexpress.com | Alias | customerservice@stcroixexpress.com |   |   | 05/29/2017 |
| customerservice@stcroixexpress.com | Shared |   | 14108 | 03/08/2026 | 10/11/2011 |
| customs@stcroixexpress.com | Forward | release@millriverbrokers.ca; office@stcroixexpress.com |   |   | 05/26/2019 |
| cwooster@stcroixexpress.com | Alias | ccorey@stcroixexpress.com |   |   | 01/04/2022 |
| dbailey@stcroixexpress.com | Mailbox |   | 6737 | 12/14/2025 | 10/21/2020 |
| dbell@stcroixexpress.com | Mailbox |   | 193 | 03/05/2026 | 03/17/2011 |
| dbrown@stcroixexpress.com | Mailbox |   | 468 | 03/07/2026 | 11/17/2020 |
| dcrosby@stcroixexpress.com | Mailbox |   | 5311 | 03/05/2026 | 01/16/2022 |
| dfrost@stcroixexpress.com | Mailbox |   | 6525 | 03/05/2026 | 11/17/2009 |
| dhartford@stcroixexpress.com | Mailbox |   | 14619 | 12/16/2025 | 10/19/2018 |
| dhowell@stcroixexpress.com | Mailbox |   | 13715 | 03/04/2026 | 05/24/2010 |
| dispatch.calais@stcroixexpress.com | Shared |   | 10752 | 03/09/2026 | 05/13/2008 |
| dispatch.ellsworth@stcroixexpress.com | Shared |   | 26610 | 03/09/2026 | 04/01/2008 |
| dispatch.houlton@stcroixexpress.com | Shared |   | 23421 | 03/08/2026 | 09/29/2013 |
| dispatch.machias@stcroixexpress.com | Shared |   | 25903 | 03/09/2026 | 02/28/2008 |
| dispatch.presqueisle@stcroixexpress.com | Shared |   | 31042 | 03/09/2026 | 09/10/2013 |
| dispatch@stcroixexpress.com | Alias | dispatch.calais@stcroixexpress.com |   |   | 02/27/2016 |
| drivers.recruiting@stcroixexpress.com | Alias | hr@stcroixexpress.com |   |   | 02/06/2012 |
| dsprague@stcroixexpress.com | Mailbox |   | 13904 | 01/30/2026 | 07/06/2010 |
| dtrask@stcroixexpress.com | Mailbox |   | 8955 | 03/02/2026 | 11/16/2020 |
| ecaron@stcroixexpress.com | Mailbox |   | 5407 | 03/06/2026 | 04/05/2017 |
| ecarter@stcroixexpress.com | Mailbox |   | 13397 | 02/24/2026 | 03/09/2016 |
| edi@stcroixexpress.com | Shared |   | 23758 | 03/09/2026 | 10/13/2009 |
| edunbar@stcroixexpress.com | Mailbox |   | 14636 | 03/03/2026 | 05/21/2012 |

… (145 more rows in the original file)

**Sheet: HR new addresses**

| St. Croix mailboxes - new addresses. HR / L. Hoffman, rev 4, 03/06/2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Standard: first initial + last name. If taken, first + middle initial + last name. Checked against the mailbox list on MBX01. Mailboxes for everyone Active were created 03/04. |   |   |   |   |   |   |   |   |   |
| Badge | Terminal | Current address | MI | Status | Last day | New address | Forward mail to | Manager | Note |
| 5250 | Calais | ralbert@stcroixexpress.com | S | Active |   | ralbert@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5281 | Calais | james@stcroixexpress.com | G | Active |   | james@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5225 | Calais | dbailey@stcroixexpress.com | P | Terminated | 12/14/2025 |   | mkelley@stcroixexpress.com | lcarver@stcroixexpress.com |   |
| 5188 | Calais | sbarker@stcroixexpress.com | M | Active |   | smbarker@norumbegafreight.com |   | lcarver@stcroixexpress.com | sbarker@norumbegafreight.com taken |
| 5125 | Calais | cbell@stcroixexpress.com | R | Active |   | cbell@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5124 | Calais | fberry@stcroixexpress.com | B | Active |   | fberry@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5300 | Calais | lberry@stcroixexpress.com | A | Active |   | laberry@norumbegafreight.com |   | lcarver@stcroixexpress.com | lberry@norumbegafreight.com taken |
| 5305 | Calais | fburke@stcroixexpress.com | P | Active |   | fburke@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5216 | Calais | rbutler@stcroixexpress.com | A | Active |   | rbutler@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5259 | Calais | ncampbell@stcroixexpress.com | A | Active |   | ncampbell@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5129 | Calais | jcampbell@stcroixexpress.com | G | Active |   | jcampbell@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5197 | Calais | ecarter@stcroixexpress.com | L | Terminated | 02/24/2026 |   | chooper@stcroixexpress.com | lcarver@stcroixexpress.com |   |
| 5161 | Calais | lcarver@stcroixexpress.com | E | Active |   | lcarver@norumbegafreight.com |   | bgraham@stcroixexpress.com |   |
| 5287 | Calais | tclark@stcroixexpress.com | J | Active |   | tclark@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5297 | Calais | pcolson@stcroixexpress.com | J | Active |   | pcolson@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5158 | Calais | pcook@stcroixexpress.com | W | Active |   | pcook@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5252 | Calais | pcorey@stcroixexpress.com | A | Active |   | pcorey@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5257 | Calais | gcote@stcroixexpress.com | J | Active |   | gcote@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5219 | Calais | pcushing@stcroixexpress.com | B | Active |   | pcushing@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5109 | Calais | mdaigle@stcroixexpress.com | C | Active |   | mdaigle@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5298 | Calais | jdube@stcroixexpress.com | B | Active |   | jdube@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5242 | Calais | lfeeney@stcroixexpress.com | B | Active |   | lfeeney@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5181 | Calais | jfournier@stcroixexpress.com | D | Terminated | 01/13/2026 |   | lberry@stcroixexpress.com | lcarver@stcroixexpress.com |   |
| 5272 | Calais | dfrost@stcroixexpress.com | P | Active |   | dfrost@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5171 | Calais | kgillespie@stcroixexpress.com | A | Terminated | 02/20/2026 |   | dsprague@stcroixexpress.com | lcarver@stcroixexpress.com | Covers for D. Sprague |
| 5237 | Calais | kgove@stcroixexpress.com | H | Active |   | kgove@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5246 | Calais | bgraham@stcroixexpress.com | T | Active |   | bgraham@norumbegafreight.com |   |   | VP Operations, St. Croix Region |
| 5279 | Calais | mgreenlaw@stcroixexpress.com | L | Active |   | mgreenlaw@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5167 | Calais | ghennessey@stcroixexpress.com | R | Active |   | grhennessey@norumbegafreight.com |   | lcarver@stcroixexpress.com | ghennessey@norumbegafreight.com taken |
| 5156 | Calais | thennessey@stcroixexpress.com | S | Active |   | thennessey@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5196 | Calais | lhooper@stcroixexpress.com | C | Active |   | lhooper@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5292 | Calais | chooper@stcroixexpress.com | C | Active |   | chooper@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5152 | Calais | dhowell@stcroixexpress.com | R | Active | 03/31/2026 | dhowell@norumbegafreight.com |   | jpayne@norumbegafreight.com | Last day 03/31/2026 |
| 5217 | Calais | nhuntley@stcroixexpress.com | P | Active |   | nhuntley@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5149 | Calais | mkelley@stcroixexpress.com | P | Active |   | mkelley@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5275 | Calais | hkinney@stcroixexpress.com | A | Active |   | hkinney@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5123 | Calais | glevesque@stcroixexpress.com | E | Active |   | glevesque@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5239 | Calais | bmarshall@stcroixexpress.com | A | Active |   | bmarshall@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5227 | Calais | jmathews@stcroixexpress.com | C | Active |   | jmathews@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5207 | Calais | tmccluskey@stcroixexpress.com | G | Active |   | tmccluskey@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5238 | Calais | smichaud@stcroixexpress.com | R | Active |   | srmichaud@norumbegafreight.com |   | lcarver@stcroixexpress.com | smichaud@norumbegafreight.com taken |
| 5133 | Calais | kmichaud@stcroixexpress.com | J | Active |   | kmichaud@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5213 | Calais | rmitchell@stcroixexpress.com | J | Active |   | rmitchell@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5210 | Calais | lmonahan@stcroixexpress.com | A | Active |   | lamonahan@norumbegafreight.com |   | lcarver@stcroixexpress.com | lmonahan@norumbegafreight.com taken |
| 5201 | Calais | nnadeau@stcroixexpress.com | B | Active |   | nnadeau@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5206 | Calais | jpomeroy@stcroixexpress.com | A | Active |   | jpomeroy@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5224 | Calais | bpomeroy@stcroixexpress.com | M | Active |   | bpomeroy@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5296 | Calais | tramsdell@stcroixexpress.com | E | Active |   | tramsdell@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5291 | Calais | lscott@stcroixexpress.com | H | Active |   | lscott@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5269 | Calais | dsprague@stcroixexpress.com | M | Terminated | 01/30/2026 |   | kgillespie@stcroixexpress.com | lcarver@stcroixexpress.com |   |
| 5127 | Calais | jstanhope@stcroixexpress.com | P | Terminated | 02/06/2026 |   | tmccluskey@stcroixexpress.com | lcarver@stcroixexpress.com |   |
| 5153 | Calais | ktheriault@stcroixexpress.com | B | Terminated | 02/13/2026 |   |   | lcarver@stcroixexpress.com | Involuntary. No forward, let it bounce (L. Hoffman) |
| 5278 | Calais | dtrask@stcroixexpress.com | H | Active |   | dtrask@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5223 | Calais | aviolette@stcroixexpress.com | R | Terminated | 12/13/2025 |   | fberry@stcroixexpress.com | lcarver@stcroixexpress.com |   |
| 5147 | Calais | pward@stcroixexpress.com | H | Active |   | pward@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5143 | Calais | hwheaton@stcroixexpress.com | C | Active |   | hwheaton@norumbegafreight.com |   | lcarver@stcroixexpress.com |   |
| 5253 | Houlton | jbeckwith@stcroixexpress.com | A | Active |   | jabeckwith@norumbegafreight.com |   | dcrosby@stcroixexpress.com | jbeckwith@norumbegafreight.com taken |

… (75 more rows in the original file)

## scx-mail1-tracking.csv

[Open the file](inputs/scx-mail1-tracking.csv) · CSV table, 1,017 KB

| time | msg\_id | dir | client\_ip | mail\_from | rcpt\_to | delivered\_to | size\_bytes | spam\_score | result | subject |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-08 01:26:41 | 3F10A005 | IN | 198.18.71.34 | noreply@freightleads-now.com | mhcb5i@stcroixexpress.com | - | 132183 | 19.1 | 550 spam | SEO audit for your website |
| 2026-02-08 01:52:33 | 3F10A00D | IN | 198.18.115.132 | dmarcreport@inboxstats.net | dmarc@stcroixexpress.com | office@stcroixexpress.com | 5694 | -0.5 | 250 OK | Report domain: stcroixexpress.com |
| 2026-02-08 03:12:56 | 3F10A014 | OUT | 10.44.8.15 | noreply@stcroixexpress.com | receiving@potatolandcoop.com | - | 37110 |   | 250 OK | POD copy for PRO 8827873 |
| 2026-02-08 03:22:49 | 3F10A01A | IN | 198.18.178.221 | j.smith@qz-trading.com | director@stcroixexpress.com | office@stcroixexpress.com | 443371 | 7.5 | 250 OK tagged | Shared document |
| 2026-02-08 04:16:55 | 3F10A021 | IN | 198.18.70.125 | info@secure-docview.net | phennessey@stcroixexpress.com | - | 55178 | 22.3 | 550 spam | Toner 70% off |
| 2026-02-08 04:18:22 | 3F10A028 | IN | 198.18.11.236 | sales@secure-docview.net | fax@stcroixexpress.com | - | 10048 | 16.1 | 550 spam | Shared document |
| 2026-02-08 04:29:39 | 3F10A02F | IN | 198.18.208.83 | noreply-wms@northernfarmstores.com | dispatch.calias@stcroixexpress.com | office@stcroixexpress.com | 23404 | -0.0 | 250 OK | Pickup ready store 16, 4 plt |
| 2026-02-08 04:37:48 | 3F10A031 | IN | 198.18.138.47 | info@besttoner-deals.com | xerox@stcroixexpress.com | - | 8618 | 11.6 | 550 spam | You have 1 new voicemail |
| 2026-02-08 05:44:26 | 3F10A038 | IN | 198.18.78.179 | noreply-dmarc@bigmailreports.com | dmarc@stcroixexpress.com | office@stcroixexpress.com | 5385 | -0.5 | 250 OK | Report domain: stcroixexpress.com |
| 2026-02-08 06:01:07 | 3F10A045 | OUT | 10.44.10.77 | scale@stcroixexpress.com | office@stcroixexpress.com | - | 4847 |   | 250 OK | Scale tickets |
| 2026-02-08 07:27:01 | 3F10A04A | IN | 198.18.82.248 | sales@luxwatch-sale.net | fax@stcroixexpress.com | - | 13860 | 14.7 | 550 spam | Toner 70% off |
| 2026-02-08 07:34:53 | 3F10A04E | OUT | 10.44.8.15 | noreply@stcroixexpress.com | shipping@sunrisebakeries.com | - | 35891 |   | 250 OK | POD copy for PRO 8839665 |
| 2026-02-08 07:53:09 | 3F10A059 | OUT | 10.44.8.15 | noreply@stcroixexpress.com | logistics@harborcoldstorage.com | - | 31565 |   | 250 OK | POD copy for PRO 8817134 |
| 2026-02-08 07:55:56 | 3F10A05E | IN | 198.18.214.38 | shipping@fundypaper.ca | mthompson@stcroixexpress.com | mthompson@stcroixexpress.com | 16081 | 1.9 | 250 OK | Rate on 6 skids |
| 2026-02-08 08:10:33 | 3F10A064 | IN | 198.18.4.32 | office@grandlakeoutfitters.com | sales@stcroixexpress.com | sales@stcroixexpress.com | 12569 | 0.6 | 250 OK | Refused freight 8849747 |
| 2026-02-08 08:13:26 | 3F10A06F | OUT | 10.44.22.21 | scanner@stcroixexpress.com | mdaigle@stcroixexpress.com | - | 414970 |   | 250 OK | Scan from copier |
| 2026-02-08 08:21:43 | 3F10A075 | IN | 198.18.212.1 | docs@frontierexport.ca | pod+8829291@stcroixexpress.com | pod@stcroixexpress.com | 22450299 | -0.4 | 250 OK | POD 8829291 |
| 2026-02-08 08:33:06 | 3F10A07B | IN | 198.18.156.212 | info@luxwatch-sale.net | zeaton@stcroixexpress.com | - | 13904 | 15.3 | 550 spam | Shared document |
| 2026-02-08 08:50:27 | 3F10A07F | OUT | 10.44.20.206 | rrichardson@stcroixexpress.com | freight@borderlumber.com | - | 23437 |   | 250 OK | thanks |
| 2026-02-08 08:55:19 | 3F10A08A | IN | 198.18.212.1 | docs@frontierexport.ca | rrichardson@stcroixexpress.com | rrichardson@stcroixexpress.com | 4766 | -0.9 | 250 OK | BOL attached |
| 2026-02-08 09:04:04 | 3F10A08F | OUT | 10.44.8.15 | noreply@stcroixexpress.com | office@carletonagency.ca | - | 38769 |   | 250 OK | POD copy for PRO 8817788 |
| 2026-02-08 09:28:11 | 3F10A094 | IN | 198.18.112.103 | sales@invoice-portal-x.com | remittance@stcroixexpress.com | - | 24206 | 15.5 | 550 spam | Quotation needed urgent |
| 2026-02-08 09:32:29 | 3F10A09F | OUT | 10.44.12.24 | scanner@stcroixexpress.com | gramsdell@stcroixexpress.com | - | 4645674 |   | 250 OK | Scan from copier |
| 2026-02-08 09:35:24 | 3F10A0A1 | OUT | 10.44.10.153 | pcushing@stcroixexpress.com | ar@cobscookseafood.com | - | 20851 |   | 250 OK | Refused freight 8826874 |
| 2026-02-08 09:39:52 | 3F10A0AD | IN | 198.18.53.111 | logistics@harborcoldstorage.com | billing@stcroixexpress.com | billing@stcroixexpress.com | 13056 | 0.0 | 250 OK | RE: pickup 2/2 |
| 2026-02-08 09:46:35 | 3F10A0B4 | OUT | 10.44.8.15 | edi@stcroixexpress.com | office@carletonagency.ca | - | 6445 |   | 250 OK | EDI 997 exception |
| 2026-02-08 09:47:20 | 3F10A0B9 | OUT | 10.44.10.164 | jmathews@stcroixexpress.com | docs@frontierexport.ca | - | 48447 |   | 250 OK | BOL attached |
| 2026-02-08 09:51:17 | 3F10A0BF | IN | 198.18.193.123 | noreply@freightleads-now.com | fax@stcroixexpress.com | office@stcroixexpress.com | 21554 | 8.6 | 250 OK tagged | Toner 70% off |
| 2026-02-08 10:05:07 | 3F10A0C6 | IN | 198.18.230.182 | tenders@pinetreeloads.com | loadtender@stcroixexpress.com | office@stcroixexpress.com | 35390 | -1.1 | 250 OK | LOAD TENDER 407460 - respond within 60 min |
| 2026-02-08 10:06:08 | 3F10A0CF | IN | 198.18.48.179 | office@carletonagency.ca | ganderson@stcroixexpress.com | ganderson@stcroixexpress.com | 420920 | -1.0 | 250 OK | Rate on 14 skids |
| 2026-02-08 10:17:32 | 3F10A0D4 | IN | 198.18.79.106 | warehouse@acadiamarinesupply.com | ap@stcroixexpress.com | billing@stcroixexpress.com | 151080 | -1.0 | 250 OK | RE: 20 pallets Tuesday |
| 2026-02-08 11:07:02 | 3F10A0DB | IN | 198.18.155.120 | traffic@whitingpress.com | customerservice@stcroixexpress.com | customerservice@stcroixexpress.com | 203734 | 1.0 | 250 OK | Pickup request 6 pcs |
| 2026-02-08 11:16:37 | 3F10A0E2 | IN | 198.18.68.118 | j.smith@invoice-portal-x.com | wmitchell@stcroixexpress.com | - | 58819 | 13.2 | 550 spam | You have 1 new voicemail |
| 2026-02-08 11:25:57 | 3F10A0E8 | IN | 198.18.76.42 | inbound@maritimetissue.ca | accounting@stcroixexpress.com | billing@stcroixexpress.com | 206146 | 1.8 | 250 OK | Where is this? 8845249 |
| 2026-02-08 11:39:11 | 3F10A0F2 | IN | 198.18.52.67 | sales@vip-loanfast.com | fzwicker@stcroixexpress.com | office@stcroixexpress.com | 67355 | 9.4 | 250 OK tagged | Quotation needed urgent |
| 2026-02-08 11:41:04 | 3F10A0F5 | OUT | 10.44.20.129 | ccorey@stcroixexpress.com | traffic@downriverfeeds.com | - | 25646 |   | 250 OK | Short 1 ctn PRO 8835462 |
| 2026-02-08 11:57:15 | 3F10A100 | IN | 198.18.90.168 | transport@saintjohnforge.ca | billing@stcroixexpress.com | billing@stcroixexpress.com | 223936 | 1.6 | 250 OK | RE: RE: PRO 8815357 status |
| 2026-02-08 11:57:20 | 3F10A108 | IN | 198.18.68.103 | noreply@luxwatch-sale.net | rmichaud@stcroixexpress.com | office@stcroixexpress.com | 61802 | 9.6 | 250 OK tagged | Toner 70% off |
| 2026-02-08 12:01:55 | 3F10A10F | IN | 198.18.162.170 | billing@invoice-portal-x.com | zbrackett@stcroixexpress.com | - | 33927 | 12.4 | 550 spam | Shared document |
| 2026-02-08 12:16:42 | 3F10A111 | OUT | 10.44.50.186 | sseavey@stcroixexpress.com | jobsite@perryconcrete.com | - | 70947 |   | 250 OK | Delivery appt PRO 8836514 |
| 2026-02-08 12:18:36 | 3F10A119 | IN | 198.18.79.106 | warehouse@acadiamarinesupply.com | pod+8816315@stcroixexpress.com | pod@stcroixexpress.com | 5259213 | -0.3 | 250 OK | POD 8816315 |
| 2026-02-08 12:22:30 | 3F10A11F | IN | 198.18.87.45 | purchasing@hancockhardware.com | pickup@stcroixexpress.com | dispatch.calais@stcroixexpress.com | 164539 | -0.1 | 250 OK | Pickup request 19 pcs |
| 2026-02-08 12:24:23 | 3F10A12C | IN | 198.18.57.159 | ar@cobscookseafood.com | quotes@stcroixexpress.com | sales@stcroixexpress.com | 66327 | -1.0 | 250 OK | Delivery appt PRO 8832938 |
| 2026-02-08 13:04:39 | 3F10A130 | OUT | 10.44.8.15 | noreply@stcroixexpress.com | transport@saintjohnforge.ca | - | 8334 |   | 250 OK | POD copy for PRO 8821925 |
| 2026-02-08 13:18:20 | 3F10A134 | IN | 198.18.45.247 | ap@millbrookdairy.com | customerservice@stcroixexpress.com | customerservice@stcroixexpress.com | 47761 | 0.2 | 250 OK | Pickup request 14 pcs |
| 2026-02-08 13:21:08 | 3F10A13D | IN | 198.18.48.179 | office@carletonagency.ca | sales@stcroixexpress.com | sales@stcroixexpress.com | 83910 | -0.4 | 250 OK | Weather delay? |
| 2026-02-08 13:43:44 | 3F10A148 | IN | 198.18.168.63 | store14@northernfarmstores.com | ewood@stcroixexpress.com | ewood@stcroixexpress.com | 19320 | 0.9 | 250 OK | Refused freight 8816279 |
| 2026-02-08 14:00:12 | 3F10A14D | IN | 198.18.70.71 | receiving@potatolandcoop.com | claims@stcroixexpress.com | claims@stcroixexpress.com | 45854 | -0.2 | 250 OK | RE: pickup 2/24 |
| 2026-02-08 14:01:20 | 3F10A155 | OUT | 10.44.10.77 | scale@stcroixexpress.com | office@stcroixexpress.com | - | 4151 |   | 250 OK | Scale tickets |
| 2026-02-08 14:29:54 | 3F10A158 | IN | 198.18.230.182 | tenders@pinetreeloads.com | loadtender@stcroixexpress.com | office@stcroixexpress.com | 23863 | -1.0 | 250 OK | LOAD TENDER 409474 - respond within 60 min |
| 2026-02-08 15:35:26 | 3F10A164 | IN | 198.18.212.1 | docs@frontierexport.ca | pickup@stcroixexpress.com | dispatch.calais@stcroixexpress.com | 24216 | 0.3 | 250 OK | Delivery appt PRO 8833894 |
| 2026-02-08 16:24:42 | 3F10A168 | IN | 198.18.26.62 | desk@bayviewcannery.com | office@stcroixexpress.com | office@stcroixexpress.com | 15846 | 2.1 | 250 OK | RE: RE: PRO 8841862 status |
| 2026-02-08 16:41:57 | 3F10A16F | IN | 198.18.112.214 | sales@invoice-portal-x.com | nanderson@stcroixexpress.com | office@stcroixexpress.com | 27471 | 8.6 | 250 OK tagged | Shared document |
| 2026-02-08 17:58:05 | 3F10A174 | OUT | 10.44.8.15 | edi@stcroixexpress.com | traffic@downriverfeeds.com | - | 5956 |   | 250 OK | EDI 997 exception |
| 2026-02-08 19:25:23 | 3F10A17F | IN | 198.18.17.140 | noreply@vip-loanfast.com | kharmon@stcroixexpress.com | - | 43793 | 16.0 | 550 spam | SEO audit for your website |
| 2026-02-08 20:51:12 | 3F10A185 | IN | 198.18.88.125 | info@luxwatch-sale.net | pchandler@stcroixexpress.com | - | 43173 | 11.9 | 550 spam | Shared document |
| 2026-02-08 22:01:11 | 3F10A189 | OUT | 10.44.10.77 | scale@stcroixexpress.com | office@stcroixexpress.com | - | 4123 |   | 250 OK | Scale tickets |
| 2026-02-08 22:07:44 | 3F10A192 | IN | 198.18.115.108 | noreply@qz-trading.com | finance@stcroixexpress.com | office@stcroixexpress.com | 86140 | 9.2 | 250 OK tagged | You have 1 new voicemail |
| 2026-02-08 22:15:56 | 3F10A199 | IN | 198.18.133.149 | sales@luxwatch-sale.net | ubeckwith@stcroixexpress.com | - | 23104 | 17.3 | 550 spam | Increase your freight leads |

… (6,526 more rows in the original file)

## scx-web.config

[Open the file](inputs/scx-web.config) · CONFIG file, 2 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<!-- D:\inetpub\scx\web.config   SCX-WEB1, copied as is to SCX-APP1 2026-03-02 (dh) -->
<configuration>
  <appSettings>
    <add key="Company" value="St. Croix Valley Express" />
    <add key="ImageRoot" value="\\SCX-FS1\bolimg$" />         <!-- viewer opens the .tif live, /pod/view.asp and /pod/img.asp -->
    <add key="UploadDrop" value="\\SCX-FS1\bolimg$\_incoming" />
    <add key="EdiDrop" value="\\SCX-FS1\edi$\in" />
    <add key="EdiArchive" value="\\SCX-FS1\edi$\done" />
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
          <add ipAddress="192.0.2.14" allowed="true" />  <!-- Maritime Tissue -->
          <add ipAddress="192.0.2.37" allowed="true" />  <!-- Border Lumber -->
          <add ipAddress="192.0.2.41" allowed="true" />  <!-- Downriver Feeds -->
          <add ipAddress="192.0.2.52" allowed="true" />  <!-- Fundy Paper -->
          <add ipAddress="192.0.2.133" allowed="true" />  <!-- Quoddy Seafoods -->
          <add ipAddress="192.0.2.140" allowed="true" />  <!-- Harbor Cold Storage -->
          <add ipAddress="192.0.2.64" subnetMask="255.255.255.192" allowed="true" />  <!-- Pine Tree Loads -->
          <add ipAddress="192.0.2.201" allowed="true" />  <!-- Northern Farm Stores -->
          <add ipAddress="192.0.2.209" allowed="true" />  <!-- Millbrook Dairy -->
          <add ipAddress="192.0.2.218" allowed="true" />  <!-- Hearthstone Furniture -->
        </ipSecurity>
      </security>
    </system.webServer>
  </location>
</configuration>
```

## scx-web1-iis-0224-0309.log

[Open the file](inputs/scx-web1-iis-0224-0309.log) · log, 2.1 MB

```
#Software: Microsoft Internet Information Services 10.0
#Version: 1.0
#Date: 2026-02-24 00:00:00
#Fields: date time s-ip cs-method cs-uri-stem cs-uri-query s-port c-ip cs-version cs(User-Agent) cs(Referer) cs-host sc-status sc-bytes cs-bytes time-taken
2026-02-24 00:15:26 198.51.100.20 POST /wp-content/plugins/hello.php - 443 198.18.211.133 HTTP/1.1 zgrab/0.x - www.stcroixexpress.com 404 1245 672 107
2026-02-24 00:30:11 198.51.100.20 GET /docs/bol-blank.pdf - 443 198.18.151.37 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - stcroixexpress.com 200 3678 803 507
2026-02-24 00:46:07 198.51.100.20 GET /admin.php - 443 198.18.95.26 HTTP/1.1 Mozlila/5.0+(Linux) - 198.51.100.20 404 1245 807 440
2026-02-24 00:54:32 198.51.100.20 GET /.git/config - 80 198.18.255.95 HTTP/1.1 Mozlila/5.0+(Linux) - 198.51.100.20 404 1245 558 597
2026-02-24 01:02:01 198.51.100.20 GET /admin.php - 443 198.18.168.93 HTTP/1.1 python-requests/2.27.1 - www.stcroixexpress.com 404 1245 790 286
2026-02-24 01:06:37 198.51.100.20 POST /xmlrpc.php - 443 198.18.11.204 HTTP/1.1 zgrab/0.x - 198.51.100.20 404 1245 459 115
2026-02-24 02:15:05 198.51.100.20 POST /edi/batch.asp - 443 192.0.2.14 HTTP/1.1 BizTalk/2016 - edi.stcroixexpress.com 200 495 5062652 114522
2026-02-24 02:38:28 198.51.100.20 POST /admin.php - 443 198.18.51.187 HTTP/1.1 python-requests/2.27.1 - www.stcroixexpress.com 404 1245 680 305
2026-02-24 02:42:49 198.51.100.20 GET /.git/config - 443 198.18.64.24 HTTP/1.1 zgrab/0.x - www.stcroixexpress.com 404 1245 776 388
2026-02-24 02:49:15 198.51.100.20 GET /track.asp - 80 198.18.54.208 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+rv:135.0)+Gecko/20100101+Firefox/135.0 - www.stcroixexpress.com 200 31156 913 180
2026-02-24 02:53:13 198.51.100.20 GET /track.asp pro=SC-8813743 443 198.18.128.122 HTTP/1.1 Mozilla/5.0+(Linux;+Android+14)+AppleWebKit/537.36+Chrome/132.0.0.0+Mobile+Safari/537.36 - stcroixexpress.com 200 13895 1098 610
2026-02-24 02:55:00 198.51.100.20 POST /edi/batch.asp - 443 192.0.2.201 HTTP/1.1 NFS-WMS/7 - edi.stcroixexpress.com 200 650 2025289 60050
2026-02-24 02:55:35 198.51.100.20 GET /track.asp PRO=8824667 443 198.18.131.145 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+Win64;+x64)+AppleWebKit/537.36+(KHTML,+like+Gecko)+Chrome/133.0.0.0+Safari/537.36 - stcroixexpress.com 200 40507 761 563
2026-02-24 02:58:18 198.51.100.20 GET /Default.asp - 443 198.18.112.4 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+rv:135.0)+Gecko/20100101+Firefox/135.0 - www.stcroixexpress.com 200 15473 715 471
2026-02-24 03:06:36 198.51.100.20 GET /quote.asp - 80 198.18.146.238 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+Win64;+x64)+AppleWebKit/537.36+(KHTML,+like+Gecko)+Chrome/133.0.0.0+Safari/537.36 - www.stcroixexpress.com 200 22274 594 696
2026-02-24 03:09:19 198.51.100.20 GET /services/truckload.asp - 80 198.18.13.119 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - stcroixexpress.com 200 8933 892 323
2026-02-24 03:37:00 198.51.100.20 GET /xmlrpc.php - 443 198.18.88.246 HTTP/1.1 zgrab/0.x - 198.51.100.20 404 1245 434 270
2026-02-24 04:07:44 198.51.100.20 GET /track.asp - 443 198.18.78.84 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - stcroixexpress.com 200 40100 659 96
2026-02-24 04:13:31 198.51.100.20 GET /pickup.asp - 443 198.18.241.150 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - www.stcroixexpress.com 200 33699 464 565
2026-02-24 04:21:25 198.51.100.20 POST /edi/inbound.asp - 443 192.0.2.70 HTTP/1.1 PTL-Connect/5.8 - edi.stcroixexpress.com 200 429 19250 1729
2026-02-24 04:22:29 198.51.100.20 GET /edi/status.asp ref=496596 443 192.0.2.70 HTTP/1.1 PTL-Connect/5.8 - edi.stcroixexpress.com 200 356 784 691
2026-02-24 04:22:55 198.51.100.20 POST /edi/inbound.asp - 443 192.0.2.70 HTTP/1.1 PTL-Connect/5.8 - edi.stcroixexpress.com 200 383 12799 434
2026-02-24 04:23:51 198.51.100.20 POST /edi/inbound.asp - 80 192.0.2.52 HTTP/1.1 MSXML2.ServerXMLHTTP - edi.stcroixexpress.com 200 545 18018 1390
2026-02-24 04:26:13 198.51.100.20 GET /docs/bol-blank.pdf - 443 198.18.51.206 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+Win64;+x64)+AppleWebKit/537.36+(KHTML,+like+Gecko)+Chrome/133.0.0.0+Safari/537.36 - www.stcroixexpress.com 200 17080 890 56
2026-02-24 04:26:21 198.51.100.20 POST /edi/inbound.asp - 443 192.0.2.201 HTTP/1.1 NFS-WMS/7 - edi.stcroixexpress.com 200 633 7970 140
2026-02-24 04:26:31 198.51.100.20 POST /.git/config - 443 198.18.204.189 HTTP/1.1 python-requests/2.27.1 - www.stcroixexpress.com 404 1245 1066 537
2026-02-24 04:31:37 198.51.100.20 GET /track.asp pro=8800099 443 198.18.114.107 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+Win64;+x64)+AppleWebKit/537.36+(KHTML,+like+Gecko)+Chrome/133.0.0.0+Safari/537.36 - stcroixexpress.com 200 8735 939 599
2026-02-24 04:32:07 198.51.100.20 GET /terminals/calais.asp - 443 198.18.11.133 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - www.stcroixexpress.com 200 8761 589 48
2026-02-24 04:33:19 198.51.100.20 GET /images/logo.gif - 443 198.18.245.207 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - www.stcroixexpress.com 200 16478 1027 474
2026-02-24 04:34:13 198.51.100.20 GET /Track.asp pro=8822028 443 198.18.3.200 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+Win64;+x64)+AppleWebKit/537.36+(KHTML,+like+Gecko)+Chrome/133.0.0.0+Safari/537.36 - www.stcroixexpress.com 200 25261 747 247
2026-02-24 04:42:07 198.51.100.20 POST /edi/inbound.asp - 443 192.0.2.71 HTTP/1.1 PTL-Connect/5.8 - edi.stcroixexpress.com 200 689 12215 1035
2026-02-24 04:46:07 198.51.100.20 GET /default.asp - 80 198.18.64.134 HTTP/1.1 Mozilla/5.0+(Linux;+Android+14)+AppleWebKit/537.36+Chrome/132.0.0.0+Mobile+Safari/537.36 - www.stcroixexpress.com 200 22807 409 449
2026-02-24 04:50:40 198.51.100.20 POST /edi/inbound.asp - 443 192.0.2.14 HTTP/1.1 BizTalk/2016 - edi.stcroixexpress.com 200 610 16089 1420
2026-02-24 04:51:06 198.51.100.20 GET /default.asp - 80 198.18.191.214 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - www.stcroixexpress.com 200 15159 500 247
2026-02-24 05:02:41 198.51.100.20 GET /track.asp pro=8810348 80 198.18.138.215 HTTP/1.1 Mozilla/5.0+(Linux;+Android+14)+AppleWebKit/537.36+Chrome/132.0.0.0+Mobile+Safari/537.36 - www.stcroixexpress.com 200 18687 725 210
2026-02-24 05:06:28 198.51.100.20 GET /pod/view.asp pro=8822871 443 198.18.211.211 HTTP/1.1 Mozilla/5.0+(Linux;+Android+14)+AppleWebKit/537.36+Chrome/132.0.0.0+Mobile+Safari/537.36 - www.stcroixexpress.com 200 6064 449 252
2026-02-24 05:06:29 198.51.100.20 GET /pod/img.asp pro=8822871&pg=1 443 198.18.211.211 HTTP/1.1 Mozilla/5.0+(Linux;+Android+14)+AppleWebKit/537.36+Chrome/132.0.0.0+Mobile+Safari/537.36 https://www.stcroixexpress.com/pod/view.asp?pro=8822871 www.stcroixexpress.com 200 650364 699 2485
2026-02-24 05:11:50 198.51.100.20 GET /track.asp pro=8794166 80 198.18.200.189 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+Win64;+x64)+AppleWebKit/537.36+(KHTML,+like+Gecko)+Chrome/133.0.0.0+Safari/537.36 - www.stcroixexpress.com 200 13188 602 104
2026-02-24 05:12:52 198.51.100.20 GET /terminals/calais.asp - 443 198.18.88.189 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+Win64;+x64)+AppleWebKit/537.36+(KHTML,+like+Gecko)+Chrome/133.0.0.0+Safari/537.36 - stcroixexpress.com 200 5647 914 158
2026-02-24 05:13:49 198.51.100.20 POST /edi/inbound.asp - 80 192.0.2.133 HTTP/1.0 WinHttp-Post/1.0 - - 200 691 23726 840
2026-02-24 05:17:16 198.51.100.20 POST /pod/upload.asp - 443 198.18.40.12 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+Win64;+x64)+AppleWebKit/537.36+Chrome/131.0.0.0+Safari/537.36 https://www.stcroixexpress.com/pod/upload.asp www.stcroixexpress.com 200 18862 6807185 32084
2026-02-24 05:17:35 198.51.100.20 GET /Track.asp pro=8791368 443 198.18.107.1 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+Win64;+x64)+AppleWebKit/537.36+(KHTML,+like+Gecko)+Chrome/133.0.0.0+Safari/537.36 - stcroixexpress.com 200 29848 1053 313
2026-02-24 05:24:39 198.51.100.20 GET /track.asp pro=SC-8829017 443 198.18.215.211 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - www.stcroixexpress.com 200 35613 736 435
2026-02-24 05:25:18 198.51.100.20 GET /images/logo.gif - 443 198.18.238.218 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - stcroixexpress.com 200 20289 391 343
2026-02-24 05:26:02 198.51.100.20 GET /Track.asp pro=8810697 80 198.18.70.30 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+rv:135.0)+Gecko/20100101+Firefox/135.0 - www.stcroixexpress.com 200 22373 780 459
2026-02-24 05:28:25 198.51.100.20 POST /.git/config - 443 198.18.53.130 HTTP/1.1 Mozlila/5.0+(Linux) - www.stcroixexpress.com 404 1245 818 547
2026-02-24 05:30:21 198.51.100.20 GET /services/crossborder.asp - 443 198.18.74.18 HTTP/1.1 Mozilla/5.0+(Linux;+Android+14)+AppleWebKit/537.36+Chrome/132.0.0.0+Mobile+Safari/537.36 - www.stcroixexpress.com 200 25454 906 491
2026-02-24 05:32:08 198.51.100.20 POST /edi/inbound.asp - 443 192.0.2.201 HTTP/1.1 NFS-WMS/7 - edi.stcroixexpress.com 200 377 10165 832
2026-02-24 05:32:37 198.51.100.20 GET /favicon.ico - 80 198.18.79.32 HTTP/1.1 Mozilla/5.0+(Linux;+Android+14)+AppleWebKit/537.36+Chrome/132.0.0.0+Mobile+Safari/537.36 - www.stcroixexpress.com 200 2482 996 464
2026-02-24 05:32:49 198.51.100.20 GET /NEWS/MERGER.ASP - 443 198.18.153.74 HTTP/1.1 Mozilla/5.0+(Linux;+Android+14)+AppleWebKit/537.36+Chrome/132.0.0.0+Mobile+Safari/537.36 - stcroixexpress.com 200 32485 556 333
2026-02-24 05:40:15 198.51.100.20 POST /edi/inbound.asp - 80 192.0.2.52 HTTP/1.1 MSXML2.ServerXMLHTTP - edi.stcroixexpress.com 200 443 7313 1608
2026-02-24 05:44:48 198.51.100.20 POST /edi/inbound.asp - 443 192.0.2.201 HTTP/1.1 NFS-WMS/7 - edi.stcroixexpress.com 200 340 22587 1743
2026-02-24 05:48:08 198.51.100.20 GET /edi/status.asp ref=417122 443 192.0.2.14 HTTP/1.1 PTL-Connect/5.8 - edi.stcroixexpress.com 200 454 914 138
2026-02-24 05:49:29 198.51.100.20 GET /Services.asp - 443 198.18.217.166 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - www.stcroixexpress.com 200 4097 1065 349
2026-02-24 05:52:05 198.51.100.20 GET /Services/Reefer.asp - 443 198.18.93.218 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - www.stcroixexpress.com 200 37911 1035 578
2026-02-24 05:52:23 198.51.100.20 GET /admin.php - 443 198.18.134.52 HTTP/1.1 python-requests/2.27.1 - www.stcroixexpress.com 404 1245 888 492
2026-02-24 05:56:50 198.51.100.20 GET /docs/scve-100.pdf - 443 198.18.1.84 HTTP/1.1 Mozilla/5.0+(Windows+NT+10.0;+Win64;+x64)+AppleWebKit/537.36+(KHTML,+like+Gecko)+Chrome/133.0.0.0+Safari/537.36 - stcroixexpress.com 200 10603 536 251
2026-02-24 05:57:50 198.51.100.20 GET /edi/status.asp ref=403041 443 192.0.2.70 HTTP/1.1 PTL-Connect/5.8 - edi.stcroixexpress.com 200 366 926 113
2026-02-24 05:58:26 198.51.100.20 POST /edi/inbound.asp - 443 192.0.2.70 HTTP/1.1 PTL-Connect/5.8 - edi.stcroixexpress.com 200 510 7757 214
2026-02-24 06:07:57 198.51.100.20 GET /track.asp pro=8792984 443 198.18.187.226 HTTP/1.1 Mozilla/5.0+(Linux;+Android+14)+AppleWebKit/537.36+Chrome/132.0.0.0+Mobile+Safari/537.36 - www.stcroixexpress.com 200 41752 694 110
2026-02-24 06:08:52 198.51.100.20 GET /fuel.asp - 443 198.18.202.51 HTTP/1.1 fsc-fetch/2.1 - stcroixexpress.com 200 5577 402 457
2026-02-24 06:09:03 198.51.100.20 GET /favicon.ico - 443 198.18.188.14 HTTP/1.1 Mozilla/5.0+(iPhone;+CPU+iPhone+OS+18_3+like+Mac+OS+X)+AppleWebKit/605.1.15+Mobile/15E148 - stcroixexpress.com 200 24605 889 398
2026-02-24 06:09:15 198.51.100.20 POST /admin.php - 443 198.18.52.154 HTTP/1.1 zgrab/0.x - 198.51.100.20 404 1245 472 75

… (the rest is in the original file)
```

## servers-networks-shares.xlsx

[Open the file](inputs/servers-networks-shares.xlsx) · Excel workbook, 14 KB

**Sheet: Public addresses**

| 203.0.113.0/27, DMZ. Hosts carry these addresses directly, no NAT. Rev 03/04/2026 G. Young |   |   |   |
|---|---|---|---|
| Address | Name | Use | Updated |
| 203.0.113.1 | gw-dmz | Gateway | 2023 |
| 203.0.113.2 | nat-out | Office browsing | 2023 |
| 203.0.113.10 | edge01 | www.norumbegafreight.com | 03/2024 |
| 203.0.113.11 | edge01 | Portal and API | 03/2024 |
| 203.0.113.12 | ns1 | Name server (BIND 9.18) | 2023 |
| 203.0.113.13 | ns2 | Name server (BIND 9.18), secondary of ns1 | 2023 |
| 203.0.113.14 | edge01 | Free. Was portal staging, address still up on edge01 | 11/2025 |
| 203.0.113.15 | vc01 | Video bridge | 2022 |
| 203.0.113.25 | mx1 | Mail in | 2023 |
| 203.0.113.26 | mx2 | Mail in | 2023 |
| 203.0.113.27 | mx1 | Mail out | 2023 |
| 203.0.113.28 | mx2 | Mail out | 2023 |
| 203.0.113.30 | vpn | Remote access | 2025 |

**Sheet: Hosts**

| Servers in scope, Bangor data room. Rev 03/04/2026 |   |   |   |
|---|---|---|---|
| Host | Address | Role | Notes |
| edge01 | 10.10.60.10 | nginx | Public side on the DMZ addresses |
| mx1 / mx2 | 10.10.50.25 / .26 | Postfix | mx2 takes its maps from mx1 |
| MBX01 | 10.10.50.20 | Mailbox server | Takes mail from mx1 and mx2. Accepts name+anything@ for every mailbox. Maximum message 25 MB |
| SCX-APP1 | 10.10.60.21 | IIS 10 | Copy of SCX-WEB1, built 03/02. Port 80 only. Site bindings by host name: www., edi., track. and stcroixexpress.com. No blank binding. Opens \\\\SCX-FS1 by name |
| BGR-FS02 | 10.10.40.12 | Windows file server | See volumes and shares |
| SCX-WEB1 | 198.51.100.20 / 10.44.8.15 | IIS 10 | Downeast Colo rack |
| SCX-MAIL1 | 198.51.100.25 | Mail | Downeast Colo rack |
| SCX-FS1 | 10.44.8.18 | Windows file server | Downeast Colo rack |

**Sheet: St. Croix terminals**

| St. Croix terminal networks, renumbered January 2026. Reach Bangor and the DMZ over the site tunnels, source addresses unchanged |   |   |
|---|---|---|
| Terminal | Network | Subnet |
| Downeast Colo | Server rack | 10.44.8.0/24 |
| Calais | Office PCs | 10.44.10.0/24 |
| Calais | Copiers and label printers | 10.44.12.0/24 |
| Calais | Phones | 10.44.14.0/24 |
| Calais | Driver lounge Wi-Fi (guest) | 10.44.19.0/24 |
| Houlton | Office PCs | 10.44.20.0/24 |
| Houlton | Copiers and label printers | 10.44.22.0/24 |
| Houlton | Phones | 10.44.24.0/24 |
| Houlton | Driver lounge Wi-Fi (guest) | 10.44.29.0/24 |
| Presque Isle | Office PCs | 10.44.30.0/24 |
| Presque Isle | Copiers and label printers | 10.44.32.0/24 |
| Presque Isle | Phones | 10.44.34.0/24 |
| Presque Isle | Driver lounge Wi-Fi (guest) | 10.44.39.0/24 |
| Ellsworth | Office PCs | 10.44.40.0/24 |
| Ellsworth | Copiers and label printers | 10.44.42.0/24 |
| Ellsworth | Phones | 10.44.44.0/24 |
| Ellsworth | Driver lounge Wi-Fi (guest) | 10.44.49.0/24 |
| Machias | Office PCs, copiers (one flat network) | 10.44.50.0/24 |
| Machias | Driver lounge Wi-Fi (guest) | 10.44.59.0/24 |

**Sheet: Circuits**

| Circuits that matter for the move |   |   |   |
|---|---|---|---|
| From | To | Rate | Rule |
| Downeast Colo rack (SCX-FS1) | Bangor data room | 100 Mb/s | Copy jobs: 40 Mb/s limit Mon-Fri 06:00-18:00, full rate at all other times |
| Calais terminal | Bangor data room | 50 Mb/s | Users and phones only. No copy jobs |
| Bangor data room | Internet | 500 Mb/s |   |

**Sheet: BGR-FS02 volumes**

| BGR-FS02 volumes, as of 03/09/2026. GB = 1,000,000,000 bytes, same as the SCX-FS1 list |   |   |   |   |   |
|---|---|---|---|---|---|
| Drive | Label | Disk | Size GB | Used GB | Notes |
| E: | OPS | SSD | 8000 | 6050 | Dispatch, shop, EDI. 20 minute snapshots |
| F: | DEPT | SAS | 12000 | 8360 | Department shares, home folders, imaging |
| G: | ARCHIVE | SATA + tape | 20000 | 16040 | Read only once loaded. Files not opened for 14 days go to tape, first read after that takes 5 to 20 minutes |

**Sheet: BGR-FS02 shares**

| Shares already on BGR-FS02 |   |   |
|---|---|---|
| Share | Drive | Who |
| archive\$ | G: | IT |
| billing | F: | A/R |
| claims | F: | Claims |
| dispatch | E: | Bangor dispatch |
| dock | E: | Operations |
| engineering | F: | Facilities |
| fleet | E: | Fleet |
| forms | F: | All |
| hr\$ | F: | HR |
| imaging\$ | F: | Billing |
| legal\$ | F: | General counsel |
| maintenance | E: | Shops |
| marketing | F: | Marketing |
| payroll\$ | F: | Payroll |
| pricing | F: | Sales |
| rates | F: | Sales |
| safety | F: | Safety |
| training | F: | All |
| users\$ | F: | Home folders |

**Sheet: SCX-FS1 shares**

| SCX-FS1 shares, listed 03/09/2026 by D. Howell |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Share | Path | Size GB | Files | Last write | Department | Comment |
| bolimg\$ | D:\\bolimg | 1385 | 11412706 | 03/09/2026 | Billing | Scans of BOLs and PODs. 256 folders 00-FF by hash, not by year |
| billing | E:\\data\\billing | 168 | 402118 | 03/09/2026 | Billing |   |
| billing\_closed | E:\\data\\billing\_closed | 64 | 188230 | 02/11/2020 | Billing | 2012-2018. Nobody has opened it since the audit |
| claims | E:\\data\\claims | 122 | 96410 | 03/09/2026 | Claims |   |
| customers | E:\\data\\customers | 51 | 74112 | 03/06/2026 | Sales | Contracts, rate letters |
| dashcam | F:\\dashcam | 815 | 61877 | 01/18/2026 | Safety | Trucks switched to the vendor cloud 1/18, nothing new lands here. Biggest waste on the box, safe to leave behind |
| dispatch | E:\\data\\dispatch | 141 | 231804 | 03/09/2026 | Operations |   |
| dockphotos | E:\\data\\dockphotos | 187 | 214366 | 03/09/2026 | Claims | OS&amp;D photos, by year |
| driverfiles | E:\\data\\driverfiles | 72 | 88207 | 03/05/2026 | Safety | Driver qualification files |
| edi\$ | E:\\edi | 12 | 310442 | 03/09/2026 | IT | EDI drop and archive |
| forms | E:\\data\\forms | 2 | 611 | 02/20/2026 | Operations |   |
| ghost | F:\\ghost | 233 | 94 | 07/14/2021 | IT | PC images, Windows 7 and 10 |
| hr\$ | E:\\data\\hr | 26 | 19876 | 03/06/2026 | HR |   |
| linehaul | E:\\data\\linehaul | 93 | 120553 | 03/09/2026 | Operations |   |
| maintenance | E:\\data\\maintenance | 64 | 143872 | 03/09/2026 | Shop | Work orders, unit files |
| marketing\_old | E:\\data\\marketing | 21 | 9034 | 08/30/2022 | Sales | Old brochures |
| NETLOGON | C:\\Windows\\SYSVOL\\...\\scripts | 0.1 | 22 | 05/02/2024 | IT |   |
| payroll\$ | E:\\data\\payroll | 17 | 12408 | 03/06/2026 | HR |   |
| photos | E:\\data\\photos | 11 | 6120 | 12/19/2025 | Office | Picnics, retirements |
| print\$ | C:\\Windows\\...\\drivers | 1.4 | 3104 | 11/02/2023 | IT |   |
| profiles\$ | F:\\profiles | 142 | 1904331 | 06/30/2022 | IT | Roaming profiles, turned off 2022 |
| rates | E:\\data\\rates | 34 | 20517 | 03/09/2026 | Sales |   |
| safety | E:\\data\\safety | 58 | 47019 | 03/09/2026 | Safety |   |
| shop | E:\\data\\shop | 39 | 58810 | 03/09/2026 | Shop |   |
| sqlbak | F:\\sqlbak | 205 | 731 | 12/31/2025 | IT | Old TMS nightly dumps. TMS was converted 12/31, the dump it was converted from is in \\final (9 GB) |
| SYSVOL | C:\\Windows\\SYSVOL\\sysvol | 0.2 | 310 | 05/02/2024 | IT |   |
| tmsarchive | E:\\data\\tmsarchive | 38 | 2290 | 01/04/2021 | Operations | Trip records out of the system before 2020 |
| users\$ | E:\\users | 160 | 688214 | 03/09/2026 | All | Home folders |
| wsus | F:\\wsus | 176 | 22806 | 03/08/2026 | IT |   |

**Sheet: SCX-FS1 folders**

| Two of the big ones broken out |   |   |
|---|---|---|
| Folder | Size GB | Comment |
| dashcam\\2025-08 | 132 | unit-417 is 6 GB of it |
| dashcam\\2025-09 | 141 | unit-417 is 7 GB of it |
| dashcam\\2025-10 | 138 | unit-417 is 6 GB of it |
| dashcam\\2025-11 | 151 | unit-417 is 5 GB of it |
| dashcam\\2025-12 | 149 |   |
| dashcam\\2026-01 | 66 | to 1/18 |
| dashcam\\incidents | 38 | Copied out by Safety, one folder per incident |
| dockphotos\\2019 | 19 |   |
| dockphotos\\2020 | 21 |   |
| dockphotos\\2021 | 22 |   |
| dockphotos\\2022 | 24 |   |
| dockphotos\\2023 | 26 |   |
| dockphotos\\2024 | 31 |   |
| dockphotos\\2025 | 36 |   |
| dockphotos\\2026 | 8 |   |

## stcroixexpress-dns-export.txt

[Open the file](inputs/stcroixexpress-dns-export.txt) · text, 4 KB

```
; stcroixexpress.com  -  export from Downeast Colo control panel, 2026-03-06 09:12 EST
$ORIGIN stcroixexpress.com.
$TTL 86400
@                  IN SOA   ns1.downeastcolo.net. hostmaster.downeastcolo.net. (
                            2062021901 ; serial
                            10800      ; refresh
                            3600       ; retry
                            604800     ; expire
                            86400 )    ; minimum
@                  IN NS    ns1.downeastcolo.net.
@                  IN NS    ns2.downeastcolo.net.
@           172800 IN MX    10 mail.stcroixexpress.com.
@           172800 IN MX    30 mxbackup.downeastcolo.net.
@                  IN A     198.51.100.20
@                  IN TXT   "v=spf1 a mx include:spf.shipnotify.net include:_spf.paybridge.net include:mail.loadboardpro.com ~all"
@                  IN TXT   "google-site-verification=Zk3vQe0mT1cX9b7rWn5uL2yHs8dPfA6gJ4oRtE_iKqM"
@                  IN TXT   "MS=ms38412077"
@                  IN CAA   0 issue "digicert.com"
_dmarc             IN TXT   "v=DMARC1; p=quarantine; adkim=s; aspf=s; rua=mailto:dmarc@stcroixexpress.com"
www                IN CNAME stcroixexpress.com.
track              IN CNAME www
edi                IN A     198.51.100.20
mail        172800 IN A     198.51.100.25
smtp               IN CNAME mail
webmail            IN CNAME mail
imap               IN CNAME mail
autodiscover       IN CNAME mail
pay                IN CNAME stcroix.hosted.paybridge.net.
careers            IN CNAME stcroixexpress.applyhub.com.
notify             IN MX    10 feedback.shipnotify.net.
notify             IN TXT   "v=spf1 include:spf.shipnotify.net -all"
sn1._domainkey     IN CNAME sn1.dkim.shipnotify.net.
sn2._domainkey     IN CNAME sn2.dkim.shipnotify.net.
pb2025._domainkey  IN CNAME pb2025.dkim.paybridge.net.
lbp._domainkey     IN CNAME lbp.dkim.loadboardpro.com.
ftp                IN A     198.51.100.22       ; off since January
vpn                IN A     198.51.100.28
dev                IN A     198.51.100.29
oldwww             IN A     192.0.2.250
intranet           IN A     10.44.10.12
lync               IN CNAME webdir.online.lync-hosting.net.
; end of export


; ---- lookups run from ns1.norumbegafreight.com, 2026-03-09 ----
$ dig +short TXT spf.shipnotify.net
"v=spf1 include:spf-a.shipnotify.net include:spf-b.shipnotify.net include:spf-c.shipnotify.net ~all"
$ dig +short TXT spf-a.shipnotify.net
"v=spf1 ip4:198.18.64.0/24 ip4:198.18.65.0/24 ~all"
$ dig +short TXT spf-b.shipnotify.net
"v=spf1 ip4:198.18.72.0/23 ~all"
$ dig +short TXT spf-c.shipnotify.net
"v=spf1 ip4:198.19.4.0/22 ip4:198.19.96.0/24 ~all"
$ dig +short TXT _spf.paybridge.net
"v=spf1 include:_spf-us.paybridge.net include:_spf-ca.paybridge.net ~all"
$ dig +short TXT _spf-us.paybridge.net
"v=spf1 ip4:198.18.200.0/24 ~all"
$ dig +short TXT _spf-ca.paybridge.net
"v=spf1 ip4:198.19.200.0/25 ~all"
$ dig +short TXT mail.loadboardpro.com
"v=spf1 include:relay.loadboardpro.com ~all"
$ dig +short TXT relay.loadboardpro.com
"v=spf1 ip4:198.19.31.0/24 ~all"
$ dig +short TXT norumbegafreight.com
"v=spf1 mx ip4:203.0.113.27 ip4:203.0.113.28 include:spf.peoplehub-mail.com include:_spf.mailpress-send.com include:spf.fleetdesk-ops.com -all"
$ dig +short TXT spf.peoplehub-mail.com
"v=spf1 include:out.peoplehub-mail.com ~all"
$ dig +short TXT out.peoplehub-mail.com
"v=spf1 ip4:198.18.90.0/24 ~all"
$ dig +short TXT _spf.mailpress-send.com
"v=spf1 include:_a.mailpress-send.com include:_b.mailpress-send.com ~all"
$ dig +short TXT _a.mailpress-send.com
"v=spf1 ip4:198.19.60.0/23 ~all"
$ dig +short TXT _b.mailpress-send.com
"v=spf1 ip4:198.19.70.0/23 ~all"
$ dig +short TXT spf.fleetdesk-ops.com
"v=spf1 include:mailer.fleetdesk-ops.com ~all"
$ dig +short TXT mailer.fleetdesk-ops.com
"v=spf1 ip4:198.18.120.0/24 ~all"
$ dig +noall +answer MX norumbegafreight.com
norumbegafreight.com.  3600 IN MX 10 mx1.norumbegafreight.com.
norumbegafreight.com.  3600 IN MX 20 mx2.norumbegafreight.com.
$ dig +noall +answer SOA stcroixexpress.com @ns2.norumbegafreight.com
stcroixexpress.com.   86400 IN SOA ns1.downeastcolo.net. hostmaster.downeastcolo.net. 2062021901 10800 3600 604800 86400
```

## web-redirects.xlsx

[Open the file](inputs/web-redirects.xlsx) · Excel workbook, 7 KB

**Sheet: Redirects**

| St. Croix site: where each page should go |   |   |   |   |
|---|---|---|---|---|
| G. Clark, Marketing - v3, 02/27/2026. Targets taken from our site plan. |   |   |   |   |
| # | Old page (stcroixexpress.com) | Page title | New page | Comment |
| 1 | /default.asp | Home page | https://www.norumbegafreight.com/st-croix | Banner goes live 3/21 |
| 2 | /about.asp | About St. Croix Valley Express | https://www.norumbegafreight.com/about/st-croix |   |
| 3 | /history.asp | Our story since 1961 | https://www.norumbegafreight.com/about/history |   |
| 4 | /contact.asp | Contact us | https://www.norumbegafreight.com/contact/ |   |
| 5 | /services.asp | Services overview | https://www.norumbegafreight.com/services |   |
| 6 | /services/ltl.asp | LTL freight | https://www.norumbegafreight.com/services/ltl |   |
| 7 | /services/truckload.asp | Truckload | https://www.norumbegafreight.com/services/truckload |   |
| 8 | /services/expedited.asp | Expedited / hot shot | https://www.norumbegafreight.com/services/expedited |   |
| 9 | /services/reefer.asp | Reefer and heated | https://www.norumbegafreight.com/services/reefer |   |
| 10 | /services/crossborder.asp | Canada service | https://www.norumbegafreight.com/services/cross-border |   |
| 11 | /services/hazmat.asp | Hazmat | https://www.norumbegafreight.com/shipping/hazmat |   |
| 12 | /services/residential.asp | Home delivery | https://www.norumbegafreight.com/shipping/residential-delivery | Check wording w/ Bradley |
| 13 | /terminals/calais.asp | Calais terminal | https://www.norumbegafreight.com/locations/calais |   |
| 14 | /terminals/houlton.asp | Houlton terminal | https://www.norumbegafreight.com/locations/houlton |   |
| 15 | /terminals/machias.asp | Machias terminal | https://www.norumbegafreight.com/locations/machias |   |
| 16 | /terminals/ellsworth.asp | Ellsworth terminal | https://www.norumbegafreight.com/locations/ellsworth |   |
| 17 | /terminals/presqueisle.asp | Presque Isle terminal | https://www.norumbegafreight.com/terminals/presqueisle |   |
| 18 | /quote.asp | Rate request | https://www.norumbegafreight.com/rates | High priority |
| 19 | /customs.asp | Customs paperwork | https://www.norumbegafreight.com/customs |   |
| 20 | /careers.asp | Work with us | https://www.norumbegafreight.com/employment |   |
| 21 | /careers/drivers.asp | Driver jobs | https://www.norumbegafreight.com/jobs/drivers |   |
| 22 | /careers/dock.asp | Dock jobs | https://www.norumbegafreight.com/careers/dock |   |
| 23 | /osd.asp | Over, short and damaged | https://www.norumbegafreight.com/osd |   |
| 24 | /forms.asp | Forms | https://www.norumbegafreight.com/forms |   |
| 25 | /forms/claimform.asp | Claim form | https://www.norumbegafreight.com/resources/claim-form |   |
| 26 | /insurance.asp | Insurance certificate | https://www.norumbegafreight.com/insurance |   |
| 27 | /news.asp | News | http://norumbegafreight.com/news |   |
| 28 | /news/merger.asp | Joining Norumbega | http://norumbegafreight.com/news/2026-01-st-croix-joins-norumbega | Linked from the press release |
| 29 | /transit.asp | Transit time map | https://www.norumbegafreight.com/resources/transit-times |   |
| 30 | /holiday.asp | Holiday schedule | https://www.norumbegafreight.com/resources/holiday-schedule |   |
| 31 | /privacy.asp | Privacy | https://www.norumbegafreight.com/privacy |   |
| 32 | /safety.asp | Safety | https://www.norumbegafreight.com/about/safety-record |   |
| 33 | /community.asp | In the community | https://www.norumbegafreight.com/about/community |   |
| 34 | /page.asp?id=3 | Hours and cut-off times | https://www.norumbegafreight.com/contact/ |   |
| 35 | /page.asp?id=7 | Road postings | https://www.norumbegafreight.com/news/2026-02-weight-postings |   |
| 36 | /page.asp?id=9 | Packing tips | https://www.norumbegafreight.com/forms |   |
| 37 | /page.asp?id=11 | Freeze protection | https://www.norumbegafreight.com/services/reefer |   |
| 38 | /page.asp?id=14 | Island freight | https://www.norumbegafreight.com/locations/ellsworth |   |
| 39 | /page.asp?id=18 | Shipping to New Brunswick | https://www.norumbegafreight.com/customs |   |
| 40 | /page.asp?id=22 | EDI set-up | https://www.norumbegafreight.com/resources/edi |   |
| 41 | /page.asp?id=26 | Pay a bill | https://www.norumbegafreight.com/pay | Until billing merges |
| 42 | /page.asp?id=27 | Our people | https://www.norumbegafreight.com/about/leadership |   |
| 43 | /page.asp?id=30 | Media | https://www.norumbegafreight.com/contact/media |   |
| 44 | careers.stcroixexpress.com | Old job board | https://www.norumbegafreight.com/careers/ | ApplyHub is closed |
| 45 | (anything else) |   | https://www.norumbegafreight.com/ | Send the rest to our home page please |

## working-group-notes-2026-03-05.docx

[Open the file](inputs/working-group-notes-2026-03-05.docx) · Word document, 39 KB

#### St. Croix integration: working group notes

Thursday, March 5, 2026, 10:00 to 11:25, Bangor, Conference Room B and by phone from Calais  
Present: Janice Payne (IT Infrastructure, chair), George Young (network and mail), Arthur Williams (storage, notes), Gloria Clark (Marketing), Ngozi Reed (Customer Integration), Grace Bergstrom (Claims and Billing), Lisa Hoffman (HR), Bradley Graham (VP Operations, St. Croix Region), Dwight Howell (St. Croix IT)

##### 1. Dates

The window is Friday, March 20, 18:00 to Sunday, March 22, 18:00. St. Croix stops dispatching at 17:00 Friday and starts again 04:00 Monday. Web and mail swing to Bangor at 06:00 Saturday, March 21. The Downeast Colo contract is paid through March 31 and will not be renewed.

From Monday, March 23, St. Croix staff work from their norumbegafreight.com mailboxes. MBX01 is already syncing the old mail, so old messages are not part of this weekend.

##### 2. Web site

- Gloria has the page list. She would like anything not on it sent to our home page.

- Everything under /edi and /pod stays alive on SCX-APP1, behind edge01, until September 30. All the rest of the old site is retired on the 21st.

- Ngozi: ten companies have EDI agreements with St. Croix. Their contracts give them notice to June 30 to change over to our API. None of them will touch their side before then, so what they send today has to keep working as it is.

- Tracking. St. Croix shipments are loaded in our TMS now. Their seven-digit PRO is stored with an X in front, for example X8812345. Our tracking page is /track?pro= and the French one is /fr/suivi?pro=. Anything not in that form comes back "not found". St. Croix prints PROs with SC- in front on its freight bills; the SC- is not part of the number.

- George: house rule on edge01 is HTTPS only, and port 80 does nothing but redirect. Exceptions are Janice's to approve, one at a time, with an end date.

- Bradley: the "How's my driving" decals stay on the St. Croix trailers until they are repainted, probably two years. The code on them opens /hmd.asp with the unit number.

##### 3. Mail

- stcroixexpress.com addresses keep working through 2028. Bradley: customers and vendors have had these addresses for twenty years and he does not want one of their messages lost.

- George: no wildcard addresses on mx1 and mx2. We took the last one off in 2019 and it is not coming back.

- Lisa's list gives everyone's new address, and who takes mail for people who have left. If Lisa's list says mail for someone should bounce, it bounces.

- The lists (managers, oncall, linehaul, safety, nightdock) keep working. The all@ list does not carry over.

- Shared mailboxes, agreed with Bradley and Grace:

| St. Croix mailbox     | Delivers to                        | Remark                              |
|-----------------------|------------------------------------|-------------------------------------|
| dispatch.calais@      | dispatch-cal@norumbegafreight.com  |                                     |
| dispatch.houlton@     | dispatch-hlt@norumbegafreight.com  | Houlton terminal                    |
| dispatch.presqueisle@ | dispatch-pqi@norumbegafreight.com  |                                     |
| dispatch.ellsworth@   | dispatch-ell@norumbegafreight.com  |                                     |
| dispatch.machias@     | dispatch-mac@norumbegafreight.com  |                                     |
| office@               | calais-office@norumbegafreight.com | Front desk, Calais                  |
| billing@              | billing-scx@norumbegafreight.com   | Separate until the books are merged |
| claims@               | claims@norumbegafreight.com        | Claims merges on day one            |
| sales@                | sales-scx@norumbegafreight.com     | Bradley's team, not ours            |
| pod@                  | pod-intake@norumbegafreight.com    | See below                           |
| edi@                  | edi-support@norumbegafreight.com   | Ngozi's team                        |
| hr@                   | hr@norumbegafreight.com            |                                     |
| payroll@              | payroll@norumbegafreight.com       |                                     |
| customerservice@      | custserv-scx@norumbegafreight.com  |                                     |
| shop@                 | shop-cal@norumbegafreight.com      |                                     |

- pod-intake@ is read by the imaging system. It takes the PRO from the address when it is there, the same way SCX-MAIL1 does today, and files the scan without anyone touching it.

- George will have all the shared mailboxes in the table created on MBX01 by March 13.

##### 4. Domain and outside services

- We keep stcroixexpress.com and host it ourselves on ns1 and ns2.

- ShipNotify keeps sending tracking notices from notify@stcroixexpress.com until September 30. PayBridge keeps sending invoices from billing@stcroixexpress.com and running pay.stcroixexpress.com until year end. LoadBoard Pro was cancelled in January. ApplyHub ended February 28.

- SCX-APP1 sends its POD copies and EDI notices out through our gateways as noreply@ and edi@stcroixexpress.com.

- Norumbega staff will not send from the St. Croix domain.

##### 5. Files

- All St. Croix shares that are kept go to BGR-FS02. SCX-FS1 is not coming to Bangor.

- Arthur: no volume on BGR-FS02 goes below 15 percent free. There is no money for another shelf until the July budget.

- Arthur: anything a department works in day to day goes on E: or F:.

- Records: dash-cam video is kept 180 days. Everything else on the St. Croix shares is kept for now unless it is plainly IT leftovers.

- Grace: counsel's letter of December 8 on the November 12 Route 9 collision is still in force. Keep all dash-cam from unit 417, August 1 through November 30, 2025, and the dispatch and maintenance records for that unit. Nothing covered by the letter is deleted until counsel says so in writing.

- George will set the St. Croix drive letters from the share plan on Saturday, so he needs final names and paths.

##### 6. Actions

| Who     | What                                       | By            |
|---------|--------------------------------------------|---------------|
| Janice  | Assign the configuration build             | March 10      |
| Dwight  | Hand over exports and logs                 | March 9       |
| Lisa    | Revised address list                       | March 6, done |
| Arthur  | Free space figures                         | March 9       |
| George  | Shared mailboxes on MBX01                  | March 13      |
| Bradley | Tell customers about the new tracking page | March 16      |

## www-sitemap.xml

[Open the file](inputs/www-sitemap.xml) · XML, 7 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://www.norumbegafreight.com/</loc><lastmod>2025-07-31</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/about</loc><lastmod>2025-11-11</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/about/history</loc><lastmod>2026-02-13</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/about/leadership</loc><lastmod>2026-02-18</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/about/safety-record</loc><lastmod>2025-07-23</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/about/community</loc><lastmod>2025-09-23</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/careers</loc><lastmod>2026-01-02</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/careers/drivers</loc><lastmod>2026-02-07</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/careers/dock</loc><lastmod>2026-01-12</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/careers/office</loc><lastmod>2025-10-01</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/careers/mechanics</loc><lastmod>2025-06-02</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/contact</loc><lastmod>2025-07-12</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/contact/driving-feedback</loc><lastmod>2025-07-27</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/contact/media</loc><lastmod>2025-10-26</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/quote</loc><lastmod>2025-07-21</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/pickup</loc><lastmod>2026-01-17</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/track</loc><lastmod>2025-06-06</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/pay</loc><lastmod>2026-02-07</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/shipping</loc><lastmod>2025-11-08</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/shipping/ltl</loc><lastmod>2025-09-16</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/shipping/truckload</loc><lastmod>2025-12-21</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/shipping/expedited</loc><lastmod>2025-10-07</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/shipping/cross-border</loc><lastmod>2025-11-26</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/shipping/temperature-controlled</loc><lastmod>2025-11-30</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/shipping/residential</loc><lastmod>2025-12-10</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/shipping/hazmat</loc><lastmod>2026-02-18</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals</loc><lastmod>2025-07-10</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/augusta</loc><lastmod>2025-11-22</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/bangor</loc><lastmod>2025-07-16</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/calais</loc><lastmod>2025-10-28</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/ellsworth</loc><lastmod>2025-10-26</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/houlton</loc><lastmod>2026-01-21</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/lewiston</loc><lastmod>2025-08-12</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/machias</loc><lastmod>2025-11-06</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/portland</loc><lastmod>2025-06-13</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/presque-isle</loc><lastmod>2025-12-06</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/rockland</loc><lastmod>2025-12-04</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/skowhegan</loc><lastmod>2026-01-23</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terminals/waterville</loc><lastmod>2026-01-03</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources</loc><lastmod>2025-07-17</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/claims</loc><lastmod>2025-12-22</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/edi</loc><lastmod>2026-02-11</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/forms</loc><lastmod>2025-07-30</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/forms/bol.pdf</loc><lastmod>2026-01-04</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/forms/claim-form.pdf</loc><lastmod>2026-02-15</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/forms/w9.pdf</loc><lastmod>2026-02-07</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/fuel-surcharge</loc><lastmod>2025-12-21</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/holiday-schedule</loc><lastmod>2026-02-24</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/insurance-certificate</loc><lastmod>2025-10-11</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/tariffs</loc><lastmod>2026-01-02</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/tariffs/nfs-100.pdf</loc><lastmod>2026-02-01</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/tariffs/scve-100.pdf</loc><lastmod>2026-02-18</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/resources/transit-times</loc><lastmod>2026-02-21</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/st-croix</loc><lastmod>2025-06-13</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/news</loc><lastmod>2025-09-23</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/news/2025-10-driver-of-the-year</loc><lastmod>2025-08-06</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/news/2025-12-winter-operations</loc><lastmod>2025-06-26</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/news/2026-01-st-croix-joins-norumbega</loc><lastmod>2026-02-23</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/news/2026-02-weight-postings</loc><lastmod>2025-07-23</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/fr</loc><lastmod>2026-01-06</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/fr/contact</loc><lastmod>2026-01-27</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/fr/ramassage</loc><lastmod>2025-08-12</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/fr/services</loc><lastmod>2026-02-02</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/fr/suivi</loc><lastmod>2025-09-26</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/privacy</loc><lastmod>2025-08-02</lastmod></url>
  <url><loc>https://www.norumbegafreight.com/terms</loc><lastmod>2026-01-20</lastmod></url>
</urlset>
```
