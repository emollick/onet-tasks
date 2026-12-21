# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WS-07-web-server-standard.docx

[Open the file](inputs/WS-07-web-server-standard.docx) · Word document, 40 KB

| Document    | Owner                                | Approved                                   | Next review |
|-------------|--------------------------------------|--------------------------------------------|-------------|
| WS-07 rev 4 | Brandon Parker, Network and Security | Thomas Ross, Director of IT, March 3, 2026 | March 2027  |

#### 1. Scope

1.1 Applies to every server that answers web requests from the internet, on any operating system. A build sheet can set something different for one server. If it does, the build sheet applies.

#### 2. Operating system

2.1 Use a long-term support release that is still getting security updates. Install only what the server needs.

2.2 Security updates install by themselves every day. Other updates are done by hand.

2.3 If an update needs a restart, the server restarts by itself on Sunday at 3:00 am Eastern. It never restarts on its own at any other time.

2.4 Time zone is America/New_York. Time comes from the company time servers.

2.5 Site files live on their own disk, apart from the operating system.

#### 3. Access

3.1 SSH takes keys only. No passwords, no keyboard-interactive login, no root login.

3.2 Only members of the group sshusers can log in over SSH. The group is listed in the SSH configuration.

3.3 sudo is given by group, with only the commands that role needs. Service accounts get none.

3.4 Private keys and files that hold passwords are readable by root, plus the one service that needs them. They never sit under a folder the web server publishes.

#### 4. Host firewall

4.1 Drop everything inbound that is not on the build sheet. The host firewall is on and starts with the server.

#### 5. Web server

5.1 Every site is HTTPS only. Port 80 does nothing but redirect.

5.2 Port 80 and the alternate names of a site send the visitor straight to the final HTTPS address with one redirect, not a chain.

5.3 A request for a name the server does not host gets no page and no certificate. The connection is closed.

5.4 Do not give away the server software version, in headers or on error pages.

5.5 Files and folders that start with a dot are never served. The one exception is /.well-known.

5.6 No directory listings unless the build sheet asks for one.

5.7 The server runs the sites as an account that cannot write to the site files. Folders an application must write to are opened one at a time, and scripts in those folders do not run.

5.8 Upload limits are set for each site from the build sheet.

5.9 Each site has its own configuration file. Settings shared by all the sites are written once and included.

5.10 HTTP/2 is on. Text, style sheets, scripts, JSON and SVG go out compressed.

#### 6. TLS

6.1 TLS 1.2 and TLS 1.3 only. Session tickets are off.

6.2 For TLS 1.2 offer only these suites. The order does not matter, so let the client choose:

> ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:  
> ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:  
> ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305

6.3 Certificate and key are kept in /etc/ssl/hoytlathrop. Key file mode is 0600, owner root.

#### 7. Response headers

7.1 These go out on every HTTPS response from every site, including redirects and error pages:

| Header                    | Value                           |
|---------------------------|---------------------------------|
| Strict-Transport-Security | max-age=31536000                |
| X-Content-Type-Options    | nosniff                         |
| X-Frame-Options           | SAMEORIGIN                      |
| Referrer-Policy           | strict-origin-when-cross-origin |

7.2 Do not add includeSubDomains or preload. Some inside tools under hoytlathrop.com still run on plain HTTP.

#### 8. Logs

8.1 Each site has its own access log and error log, named for the site.

8.2 The log collector expects this layout for access logs, one line for each request. A dash stands for an empty value:

> client_ip host \[ISO 8601 time\] "request line" status bytes request_seconds backend_seconds "referrer" "user agent"
>
> 10.44.18.23 trade.hoytlathrop.com \[2026-02-11T09:14:07-05:00\] "GET /orders/open HTTP/2.0" 200 18422 0.184 0.183 "https://trade.hoytlathrop.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"

8.3 Logs rotate daily, are compressed, and are kept for 90 days.

#### 9. Monitoring

9.1 The web server publishes its basic status counters at /nginx_status (or /server-status on Apache) on port 8081, on the inside address, to the monitoring server only. It is not reachable through any public site name.

#### Revision history

| Rev | Date            | By        | Change                                                                                               |
|-----|-----------------|-----------|------------------------------------------------------------------------------------------------------|
| 1   | May 14, 2019    | T. Ross   | First issue                                                                                          |
| 2   | October 6, 2021 | B. Parker | TLS 1.0 and 1.1 removed. Response headers added                                                      |
| 3   | June 20, 2024   | B. Parker | CentOS 7 removed from the approved list. Keys only for SSH                                           |
| 4   | March 3, 2026   | B. Parker | Log layout changed for the new collector. Sunday restart window. Retention raised from 30 to 90 days |

## careers-htaccess.txt

[Open the file](inputs/careers-htaccess.txt) · text, 1 KB

```
# /var/www/careers/.htaccess
# last change: aromero 2026-07-22, dropped the PHP 5 block, app is on 8.3 now

DirectoryIndex index.php

RewriteEngine On
RewriteBase /

# nothing in these is ever served
RewriteRule ^(app|bin|config|storage|vendor)(/|$) - [F,L]
RewriteRule ^composer\.(json|lock)$ - [F,L]

# links in old job alert emails: job.php?id=1234
RewriteCond %{QUERY_STRING} ^id=([0-9]+)$
RewriteRule ^job\.php$ /jobs/%1? [R=301,L]

# Front controller. index.php reads REQUEST_URI itself, no route= needed.
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME} !-d
RewriteRule ^ index.php [L]

# index.php is the only script that gets requested directly.
# /uploads holds employee photos and branch photos, never scripts
# (there is also a php_flag engine off in /uploads/.htaccess)

<FilesMatch "\.(css|js|png|jpg|jpeg|webp|svg|woff2)$">
    Header set Cache-Control "public, max-age=2592000"
</FilesMatch>

# resumes
php_value upload_max_filesize 10M
php_value post_max_size 12M
php_value max_execution_time 60
php_value memory_limit 256M
php_value date.timezone America/New_York
php_flag  display_errors off
```

## redirects.csv

[Open the file](inputs/redirects.csv) · CSV table, 5 KB

| old\_url | new\_url | code | hits\_90d | note |
|---|---|---|---|---|
| /branch.php?id=1 | /branches/buffalo-hertel/ | 301 | 30 |   |
| /branch.php?id=2 | /branches/cheektowaga/ | 301 | 48 |   |
| /branch.php?id=3 | /branches/tonawanda/ | 301 | 16 |   |
| /branch.php?id=4 | /branches/buffalo-hertel/ | 301 | 34 | branch closed, send to nearest |
| /branch.php?id=5 | /branches/lockport/ | 301 | 31 |   |
| /branch.php?id=6 | /branches/niagara-falls/ | 301 | 119 |   |
| /branch.php?id=7 | /branches/batavia/ | 301 | 9 |   |
| /branch.php?id=8 | /branches/orchard-park/ | 301 | 76 |   |
| /branch.php?id=9 | /branches/rochester-west/ | 301 | 259 |   |
| /branch.php?id=10 | /branches/rochester-henrietta/ | 301 | 14 |   |
| /branch.php?id=11 | /branches/dunkirk/ | 301 | 23 |   |
| /branch.php?id=12 | /branches/jamestown/ | 301 | 16 |   |
| /branch.php?id=14 | /branches/geneva/ | 301 | 10 |   |
| /branch.php?id=15 | /branches/canandaigua/ | 301 | 13 |   |
| /branch.php?id=16 | /branches/hornell/ | 301 | 127 |   |
| /branch.php?id=17 | /branches/olean/ | 301 | 32 |   |
| /branch.php?id=18 | /branches/corning/ | 301 | 18 |   |
| /branch.php?id=19 | /branches/elmira/ | 301 | 15 |   |
| /branch.php?id=21 | /branches/ithaca/ | 301 | 90 |   |
| /branch.php?id=22 | /branches/auburn/ | 301 | 14 |   |
| /branch.php?id=23 | /branches/syracuse/ | 301 | 10 |   |
| /branch.php?id=24 | /branches/syracuse/ | 301 | 9 | branch closed, send to nearest |
| /branch.php?id=25 | /branches/oswego/ | 301 | 11 |   |
| /branch.php?id=26 | /branches/watertown/ | 301 | 27 |   |
| /branch.php?id=27 | /branches/utica/ | 301 | 30 |   |
| /branch.php?id=28 | /branches/rome/ | 301 | 9 |   |
| /branch.php?id=30 | /branches/binghamton/ | 301 | 153 |   |
| /branch.php?id=31 | /branches/erie-west-12th/ | 301 | 299 |   |
| /branch.php?id=32 | /branches/erie-west-12th/ | 301 | 11 | branch closed, send to nearest |
| /branch.php?id=33 | /branches/meadville/ | 301 | 12 |   |
| /branch.php?id=34 | /branches/bradford/ | 301 | 15 |   |
| /branch.php?id=35 | /branches/warren-pa/ | 301 | 13 |   |
| /branch.php?id=37 | /branches/ashtabula/ | 301 | 32 |   |
| /branch.php?id=38 | /branches/mentor/ | 301 | 11 |   |
| /branch.php?id=39 | /branches/cleveland-brookpark/ | 301 | 12 |   |
| /branch.php?id=41 | /branches/akron/ | 301 | 12 |   |
| /branch.php?id=42 | /branches/youngstown/ | 301 | 13 |   |
| /branch.php?id=43 | /branches/albany/ | 301 | 10 |   |
| /branch.php?id=44 | /branches/schenectady/ | 301 | 12 |   |
| /branch.php?id=46 | /branches/plattsburgh/ | 301 | 12 |   |
| /branch.php | /branches/ | 301 | 3866 | no id, or any id not in this list |
| /index.php | / | 301 | 28 |   |
| /home.html | / | 301 | 31 |   |
| /aboutus.html | /about/ | 301 | 80 |   |
| /about/history.html | /about/#history | 301 | 15 |   |
| /about/leadership.php | /about/leadership/ | 301 | 16 |   |
| /locations.html | /branches/ | 301 | 13 |   |
| /locations | /branches/ | 301 | 12 |   |
| /locations/ | /branches/ | 301 | 10 |   |
| /branches.html | /branches/ | 301 | 29 |   |
| /linecard.html | /brands/ | 301 | 22 |   |
| /Line%20Card.pdf | https://docs.hoytlathrop.com/spec/line-card-2026.pdf | 301 | 43 |   |
| /employment.html | https://careers.hoytlathrop.com/ | 301 | 14 |   |
| /careers | https://careers.hoytlathrop.com/ | 301 | 113 |   |
| /careers/ | https://careers.hoytlathrop.com/ | 301 | 13 |   |
| /login.html | https://trade.hoytlathrop.com/login | 301 | 46 |   |
| /counter | https://trade.hoytlathrop.com/ | 301 | 15 | queue screen is retired |
| /contactus.html | /contact/ | 301 | 204 |   |
| /contactus.php | /contact/ | 301 | 14 |   |

… (38 more rows in the original file)

## web03-system.txt

[Open the file](inputs/web03-system.txt) · text, 4 KB

```
[tmartinez@web03 ~]$ date
Mon Aug 10 14:22:41 EDT 2026

[tmartinez@web03 ~]$ cat /etc/centos-release ; uname -r ; uptime
CentOS Linux release 7.9.2009 (Core)
3.10.0-1160.119.1.el7.x86_64
 14:22:47 up 203 days,  5:11,  1 user,  load average: 0.31, 0.28, 0.24

[tmartinez@web03 ~]$ free -m
              total        used        free      shared  buff/cache   available
Mem:           7821        2106         388         214        5326        5194
Swap:          4095          61        4034

[tmartinez@web03 ~]$ df -h / /srv
Filesystem               Size  Used Avail Use% Mounted on
/dev/mapper/centos-root   48G   31G   18G  64% /
/dev/sdb1                150G  127G   16G  90% /srv

[tmartinez@web03 ~]$ sudo du -sh /var/www/* /srv/docs/*
1.9G    /var/www/careers
212M    /var/www/counter
840M    /var/www/trade
3.4G    /var/www/www
41G     /srv/docs/cad
12K     /srv/docs/index.html
9.8G    /srv/docs/price-books
22G     /srv/docs/sds
54G     /srv/docs/spec

[tmartinez@web03 ~]$ ls -l /var/www/careers /var/www/trade
/var/www/careers:
total 148
drwxr-xr-x.  9 deploy apache   4096 Jul 22 09:14 app
drwxr-xr-x.  5 deploy apache   4096 Jul 22 09:14 assets
drwxr-xr-x.  2 deploy apache   4096 Jul 22 09:14 bin
-rw-r--r--.  1 deploy apache   1204 Jul 22 09:14 composer.json
-rw-r--r--.  1 deploy apache  88317 Jul 22 09:14 composer.lock
drwxr-xr-x.  2 deploy apache   4096 Jul 22 09:14 config
-rw-r--r--.  1 deploy apache   2217 Jul 22 09:14 index.php
-rw-r--r--.  1 deploy apache     67 Mar  3  2021 robots.txt
drwxrwx---.  6 apache apache   4096 Aug 10 02:15 storage
drwxrwxr-x. 48 apache apache   4096 Aug  7 16:40 uploads
drwxr-xr-x. 22 deploy apache   4096 Jul 22 09:14 vendor

/var/www/trade:
total 12
drwxr-xr-x. 2 deploy apache 4096 Nov 18  2024 maintenance
drwxr-xr-x. 9 deploy apache 4096 Jul 29 20:02 static

[tmartinez@web03 ~]$ ls -a /var/www/www | head -40
.
..
.git
.well-known
404.html
about
assets
branches
brands
contact
favicon.ico
images
index.html
news
privacy.html
products
promotions
quote
returns.html
robots.txt
search
services
sitemap.xml
terms.html

[tmartinez@web03 ~]$ ls -a /var/www/www/.well-known
.  ..  security.txt

[tmartinez@web03 ~]$ sudo cat /etc/cron.d/careers
# close postings past their end date, send the hiring digest
15 2 * * *  apache  /usr/bin/php /var/www/careers/bin/console postings:nightly >> /var/log/careers-nightly.log 2>&1

[tmartinez@web03 ~]$ sudo crontab -l
no crontab for root

[tmartinez@web03 ~]$ rpm -qa 'php*' | sort
php83-php-cli-8.3.14-1.el7.remi.x86_64
php83-php-common-8.3.14-1.el7.remi.x86_64
php83-php-gd-8.3.14-1.el7.remi.x86_64
php83-php-intl-8.3.14-1.el7.remi.x86_64
php83-php-mbstring-8.3.14-1.el7.remi.x86_64
php83-php-mysqlnd-8.3.14-1.el7.remi.x86_64
php83-php-opcache-8.3.14-1.el7.remi.x86_64
php83-php-pdo-8.3.14-1.el7.remi.x86_64
php83-php-pecl-zip-1.22.4-1.el7.remi.x86_64
php83-php-xml-8.3.14-1.el7.remi.x86_64
php83-php-8.3.14-1.el7.remi.x86_64

[tmartinez@web03 ~]$ sudo php -r 'echo implode(" ", array_map("strtolower", get_loaded_extensions()));'
core date libxml openssl pcre zlib filter hash readline reflection spl session standard ctype curl dom fileinfo gd iconv intl mbstring mysqlnd pdo pdo_mysql phar simplexml tokenizer xml xmlreader xmlwriter zip zend opcache

[tmartinez@web03 ~]$ ps -eo rss,comm | awk '/httpd/{n++;s+=$1} END{print n" procs, avg "int(s/n/1024)" MB"}'
34 procs, avg 58 MB

[tmartinez@web03 ~]$ for s in www trade docs careers counter; do echo "$s $(sudo awk -v d="09/Aug/2026" 'index($0,d)' /var/log/httpd/${s}_access_log | wc -l)"; done
www 48117
trade 61904
docs 22380
careers 3312
counter 0
```

## web03-vhosts.conf

[Open the file](inputs/web03-vhosts.conf) · CONF file, 8 KB

```
# web03:/etc/httpd/conf.d/sites.conf
# Pulled 2026-08-10 by T. Martinez for the web11 build.
# Apache/2.4.6 (CentOS 7), mod_php, mod_proxy, mod_access_compat loaded.

ServerTokens Prod
ServerSignature Off
Timeout 60
KeepAlive On
KeepAliveTimeout 5
FileETag MTime Size

# SNI catch-all was never set up here. Unknown names fall through to www.
NameVirtualHost *:80
NameVirtualHost *:443

SSLProtocol all -SSLv2 -SSLv3
SSLCipherSuite HIGH:!aNULL:!MD5:!3DES
SSLHonorCipherOrder on
SSLCertificateFile      /etc/pki/tls/certs/hoytlathrop_2026.crt
SSLCertificateKeyFile   /etc/pki/tls/private/hoytlathrop_2026.key
SSLCertificateChainFile /etc/pki/tls/certs/digicert_chain.crt

AddOutputFilterByType DEFLATE text/html text/css text/plain text/xml
AddOutputFilterByType DEFLATE application/javascript application/json application/xml image/svg+xml

# ---------------------------------------------------------------------
# www  - public site, static HTML from the site builder
# ---------------------------------------------------------------------
<VirtualHost *:80>
    ServerName  www.hoytlathrop.com
    ServerAlias hoytlathrop.com hoytandlathrop.com www.hoytandlathrop.com
    RewriteEngine On
    RewriteRule ^/?(.*)$ https://%{HTTP_HOST}/$1 [R=301,L]
</VirtualHost>

<VirtualHost *:443>
    ServerName  www.hoytlathrop.com
    ServerAlias hoytlathrop.com hoytandlathrop.com www.hoytandlathrop.com
    SSLEngine On
    DocumentRoot /var/www/www

    RewriteEngine On
    RewriteCond %{HTTP_HOST} !^www\.hoytlathrop\.com$ [NC]
    RewriteRule ^/?(.*)$ https://www.hoytlathrop.com/$1 [R=301,L]

    # old pages (partial, C. Torres has the full list)
    Redirect 301 /aboutus.html        https://www.hoytlathrop.com/about/
    Redirect 301 /locations.html      https://www.hoytlathrop.com/branches/
    Redirect 301 /linecard.html       https://www.hoytlathrop.com/brands/
    Redirect 301 /employment.html     https://careers.hoytlathrop.com/
    RewriteCond %{QUERY_STRING} ^id=17$
    RewriteRule ^/branch\.php$ https://www.hoytlathrop.com/branches/olean/? [R=301,L]

    # /terms serves terms.html, /returns serves returns.html, and so on
    RewriteCond %{DOCUMENT_ROOT}%{REQUEST_URI}.html -f
    RewriteRule ^(.+[^/])$ $1.html [L]

    <Directory /var/www/www>
        Options -Indexes +FollowSymLinks
        AllowOverride None
        DirectoryIndex index.html
        Require all granted
    </Directory>

    # quote request form on /contact/ and /quote/, small Node service on app35
    ProxyPass        /api/quote  http://10.20.14.35:3000/quote
    ProxyPassReverse /api/quote  http://10.20.14.35:3000/quote
    ProxyPreserveHost On

    # builder puts a hash in every file name under /assets
    <Location /assets/>
        Header set Cache-Control "public, max-age=31536000, immutable"
    </Location>
    <Location /images/>
        Header set Cache-Control "public, max-age=2592000"
    </Location>
    <FilesMatch "\.html$">
        Header set Cache-Control "no-cache"
    </FilesMatch>

    ErrorDocument 404 /404.html
    ErrorLog  logs/www_error_log
    CustomLog logs/www_access_log combined
</VirtualHost>

# ---------------------------------------------------------------------
# trade - contractor portal, Tomcat on app31 and app32
# ---------------------------------------------------------------------
<VirtualHost *:80>
    ServerName trade.hoytlathrop.com
    Redirect 301 / https://trade.hoytlathrop.com/
</VirtualHost>

<VirtualHost *:443>
    ServerName trade.hoytlathrop.com
    SSLEngine On
    DocumentRoot /var/www/trade

    # Sessions are NOT replicated between the two Tomcats. A user who
    # changes server gets logged out and loses the cart.  (E. Lynch)
    <Proxy balancer://tradepool>
        BalancerMember http://10.20.14.31:8080 route=trade1 retry=30
        BalancerMember http://10.20.14.32:8080 route=trade2 retry=30
        ProxySet stickysession=JSESSIONID|jsessionid
    </Proxy>
    <Proxy balancer://tradews>
        BalancerMember ws://10.20.14.31:8080 route=trade1 retry=30
        BalancerMember ws://10.20.14.32:8080 route=trade2 retry=30
        ProxySet stickysession=JSESSIONID|jsessionid
    </Proxy>

    ProxyPreserveHost On
    # Tomcat RemoteIpValve reads X-Forwarded-For and this one. Without it
    # the portal builds http:// links and the login loops.
    RequestHeader set X-Forwarded-Proto "https"

    # served from disk, not from Tomcat
    ProxyPass /static/      !
    ProxyPass /maintenance/ !

    # live stock counts, socket stays open all day at the counter PCs
    ProxyPass /ws/      balancer://tradews/ws/ timeout=3600

    # month-end statements and job cost reports are slow
    ProxyPass /reports/ balancer://tradepool/reports/ timeout=300

    ProxyPass        /  balancer://tradepool/ timeout=60
    ProxyPassReverse /  balancer://tradepool/

    # takeoff uploads (PDF plans, spreadsheets)
    LimitRequestBody 52428800

    # Tomcat manager, admin subnet only
    <Location /manager>
        Require ip 10.20.5.0/24
    </Location>

    <Directory /var/www/trade>
        Options -Indexes
        AllowOverride None
        Require all granted
    </Directory>
    <Location /static/>
        Header set Cache-Control "public, max-age=604800"
    </Location>

    # page shown when both Tomcats are down
    ErrorDocument 503 /maintenance/index.html

    ErrorLog  logs/trade_error_log
    CustomLog logs/trade_access_log combined
</VirtualHost>

# ---------------------------------------------------------------------
# docs - spec sheets, SDS, CAD, price books
# ---------------------------------------------------------------------
<VirtualHost *:80>
    ServerName docs.hoytlathrop.com
    Redirect 301 / https://docs.hoytlathrop.com/
</VirtualHost>

<VirtualHost *:443>
    ServerName docs.hoytlathrop.com
    SSLEngine On
    DocumentRoot /srv/docs

    <Directory /srv/docs>
        Options -Indexes
        AllowOverride None
        DirectoryIndex index.html
        Order allow,deny
        Allow from all
    </Directory>

    <Directory /srv/docs/sds>
        Options +Indexes
        IndexOptions FancyIndexing NameWidth=* HTMLTable SuppressDescription
    </Directory>

    # the portal's PDF viewer fetches spec sheets by script
    <Location /spec/>
        Header set Access-Control-Allow-Origin "https://trade.hoytlathrop.com"
        Header set Access-Control-Expose-Headers "Accept-Ranges, Content-Length, Content-Range"
        Header set Cache-Control "public, max-age=86400"
    </Location>

    # CAD and Revit files should download, not open in the browser
    <Location /cad/>
        ForceType application/octet-stream
        Header set Content-Disposition attachment
    </Location>

    # Price books. Branches get straight in. Outside reps get the
    # password prompt.  (J. Guzman)
    <Directory /srv/docs/price-books>
        Order deny,allow
        Deny from all
        Allow from 10.20 10.44 192.168.7
        AuthType Basic
        AuthName "Hoyt & Lathrop price books"
        AuthUserFile /etc/httpd/conf/price-books.htpasswd
        Require valid-user
        Satisfy Any
        Header set X-Robots-Tag "noindex, nofollow"
        Header set Cache-Control "private, no-store"
    </Directory>

    ErrorLog  logs/docs_error_log
    CustomLog logs/docs_access_log combined
</VirtualHost>

# ---------------------------------------------------------------------
# careers - PHP app, rules are in its own .htaccess
# ---------------------------------------------------------------------
<VirtualHost *:80>
    ServerName careers.hoytlathrop.com
    Redirect 301 / https://careers.hoytlathrop.com/
</VirtualHost>

<VirtualHost *:443>
    ServerName careers.hoytlathrop.com
    SSLEngine On
    DocumentRoot /var/www/careers

    SetEnv APP_ENV    production
    SetEnv APP_CONFIG /etc/hoytlathrop/careers.ini

    <Directory /var/www/careers>
        Options -Indexes +FollowSymLinks
        AllowOverride All
        Require all granted
    </Directory>

    # store and branch managers reviewing applicants
    <Location /hiring>
        Require ip 10.20.0.0/16 10.44.0.0/16
    </Location>

    ErrorLog  logs/careers_error_log
    CustomLog logs/careers_access_log combined
</VirtualHost>

# ---------------------------------------------------------------------
# counter - old will-call queue screen. Retired March 2025.
# ---------------------------------------------------------------------
<VirtualHost *:443>
    ServerName counter.hoytlathrop.com
    SSLEngine On
    DocumentRoot /var/www/counter
    DirectoryIndex queue.php
    ErrorLog  logs/counter_error_log
    CustomLog logs/counter_access_log combined
</VirtualHost>
```

## web11-build-sheet.xlsx

[Open the file](inputs/web11-build-sheet.xlsx) · Excel workbook, 13 KB

**Sheet: Server**

| web11 build sheet   \|   Infrastructure ticket INF-20418 |   |   |
|---|---|---|
| Item | Value | Note |
| Hostname | web11.hoytlathrop.net | .net is the internal zone. The public sites are on .com |
| Purpose | Public web server, replaces web03 |   |
| Platform | VMware guest, cluster BUF-B | Buffalo, Seneca St data room |
| CPU / memory | 4 vCPU / 8 GB |   |
| Operating system | Ubuntu Server 24.04 LTS | Installed 8/11, nothing added. See web11-first-boot.txt |
| Web server | nginx from the Ubuntu repository | No third-party repositories on this one |
| PHP | php8.3-fpm from the Ubuntu repository | Careers only |
| Packages | Straight from archive.ubuntu.com | Outbound 80 and 443 are open from this VLAN |
| Owner | Infrastructure (T. Martinez) for the OS, Web Services (P. Mitchell) for nginx and the sites |   |
| Build date | Thursday 8/20/2026, 6:00 pm | At the VM console, not over SSH |
| Goes live | Sunday 8/23/2026, 5:00 am | B. Parker moves the public address from web03 to web11 on the firewall and changes inside DNS. web03 stays up until 8/31 |
| Standard | WS-07 rev 4 | Where this sheet differs from WS-07, this sheet wins |

**Sheet: Network**

| Network |   |   |
|---|---|---|
| Item | Value | Note |
| Interface | ens192 | On DHCP now, has to be static |
| Address | 10.20.12.41/24 | VLAN 112, web |
| Gateway | 10.20.12.1 |   |
| DNS servers | 10.20.5.10, 10.20.5.11 |   |
| Search domain | hoytlathrop.net |   |
| Time servers | ntp1.hoytlathrop.net, ntp2.hoytlathrop.net | Use these, not the Ubuntu pool |
| IPv6 | Not used on this VLAN |   |
| Staff networks | 10.20.0.0/16 | Buffalo headquarters and data room |
| Staff networks | 10.44.0.0/16 | Branches |
| Staff networks | 10.60.0.0/22 | VPN, added 2024 |
| Retired | 192.168.7.0/24 | Lackawanna warehouse, closed 2023. Do not carry over |
| Admin subnet | 10.20.5.0/24 | Infrastructure workstations, build runner, monitoring |
| Client addresses | Passed through unchanged | The firewall does a one-to-one NAT, no load balancer or CDN in front. Staff reach the sites by inside DNS and show up with their own 10.x address |

**Sheet: Storage**

| Storage |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Disk | Size | Use | File system | Mount | Options | Note |
| sda | 60 GB | Operating system, logs | ext4 on LVM | / | as installed | Leave as it is |
| sdb | 250 GB | Site files | ext4, label srv | /srv | defaults,nodev,nosuid,noatime | Blank. One partition or whole disk, either is fine. Mount by label or UUID |

**Sheet: Accounts**

| Accounts and groups |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Login | Person | Role | Groups | sudo | SSH | Public key |
| hladmin | (built-in) | Console account from the install | as installed | yes, as installed | no | Password is in the vault. Keep it for the console |
| tmartinez | Terrence Martinez | Infrastructure | sshusers, sudo | yes, with password | yes | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIMuu6sfETontAbCbUcjBVn4Fms1kZg8j0Dxeq2GxhPAg tmartinez@hl-ws-114 |
| bparker | Brandon Parker | Network and security | sshusers, sudo | yes, with password | yes | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIF8g0XLP+c/ejGtiQ9z/VgXK3XCo8RgDCu6PJdumcoI9 bparker@hl-ws-109 |
| pmitchell | Peggy Mitchell | Web Services | sshusers, webops | nginx only | yes | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIKEg1bOE/Q7mVeJARLGguILhGKtNAU+JrSV4CIMyKLia pmitchell@hl-ws-231 |
| aalvarado | Andrea Alvarado | Web Services | sshusers, webops | nginx only | yes | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIA4f2MhxKIT52m89c8qWute71wtJw6+Yck1F83Bfq3q3 aalvarado@hl-ws-236 |
| elynch | Emily Lynch | Portal development | sshusers | no | yes | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAID+v7fD8LWQxbkP1yaOTCYq/zubHNaMGqk0dJi6TuKj6 elynch@hl-ws-240 |
| aromero | Arjun Romero | Careers development | sshusers | no | yes | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIHhY29GVK0g44u5sCCAM2exoFFgbDQaALozaMAzTUYq3 aromero@hl-ws-242 |
| deploy | (service) | Build runner 10.20.5.22 pushes site files with rsync | sshusers | no | yes | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIMAud0qXgxABtIhF+gzawGf6E2s7gLNGDlbxPSIMH1oV deploy@hl-build02 |
| nginx only: members of webops may run "nginx -t", "systemctl reload nginx" and "systemctl status nginx" with sudo and no password. Nothing else. |   |   |   |   |   |   |
| Everyone in sshusers can read /var/log/nginx (group adm). |   |   |   |   |   |   |
| Terrence and Brandon set their own passwords at the console the first time. |   |   |   |   |   |   |

**Sheet: Firewall**

| Host firewall, inbound (everything else is dropped, outbound is open) |   |   |   |
|---|---|---|---|
| Port | Protocol | From | Use |
| 80 | tcp | Anywhere | Redirect to HTTPS |
| 443 | tcp | Anywhere | Sites |
| 22 | tcp | 10.20.5.0/24 | SSH, admin subnet |
| 22 | tcp | 10.60.0.0/22 | SSH, VPN |
| 8081 | tcp | 10.20.5.40 | nginx status page, read by the monitoring server |

**Sheet: Sites**

| Sites on web11 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Site | Other names | Files on web11 | Served by | Largest upload | Who looks after it | Note |
| www.hoytlathrop.com | hoytlathrop.com, hoytandlathrop.com, www.hoytandlathrop.com | /srv/www/www | nginx, static files | none | C. Torres | /api/quote goes to http://10.20.14.35:3000/quote as now. Redirects come from redirects.csv |
| trade.hoytlathrop.com |   | /srv/www/trade (static and maintenance) | Tomcat on 10.20.14.31:8080 and 10.20.14.32:8080 | 50 MB | E. Lynch | The Tomcats are not changing. Keep the maintenance page for when both are down |
| docs.hoytlathrop.com |   | /srv/docs | nginx, static files | none | J. Guzman | /sds keeps its file listing, contractors browse it. Price books: staff networks go straight in, everyone else gets the password prompt |
| careers.hoytlathrop.com |   | /srv/www/careers | PHP 8.3 FPM | 10 MB a file, 12 MB a form | A. Romero | App writes to storage and uploads only. /hiring is for staff networks only. The nightly job on web03 has to come across, but install it switched off. Terrence turns it on at go-live and turns web03 off, so the hiring digest does not go out twice |
| counter.hoytlathrop.com |   |   |   |   |   | Retired. Not on web11 |

**Sheet: Copied over**

| What gets copied from web03 and when |   |   |   |   |
|---|---|---|---|---|
| On web03 | On web11 | Who | When | Note |
| Certificate with its chain, exported by B. Parker | /root/staging/fullchain.pem | T. Martinez | Before the build | DigiCert, covers hoytlathrop.com, \*.hoytlathrop.com, hoytandlathrop.com, \*.hoytandlathrop.com. Runs to 1/14/2027 |
| Private key | /root/staging/privkey.pem | T. Martinez | Before the build | RSA 2048, no passphrase |
| /etc/httpd/conf/price-books.htpasswd | /root/staging/price-books.htpasswd | T. Martinez | Before the build | 61 outside reps, apr1 hashes |
| /etc/hoytlathrop/careers.ini | /root/staging/careers.ini | T. Martinez | Before the build | Database and mail logins for the careers app |
| /var/www/www, /var/www/trade, /var/www/careers | /srv/www/ | E. Lynch | After the build, Friday 8/21 | Pushed as deploy from the build runner, 10.20.5.22, then again Sunday 4:30 am |
| /srv/docs | /srv/docs/ | E. Lynch | After the build, Friday 8/21 | About 127 GB, pushed the same way |

## web11-first-boot.txt

[Open the file](inputs/web11-first-boot.txt) · text, 4 KB

```
hladmin@web11:~$ # captured at the VM console 2026-08-11, nothing installed yet beyond the server image  (TM)

hladmin@web11:~$ hostnamectl | sed -n '1,9p'
 Static hostname: web11
       Icon name: computer-vm
         Chassis: vm
      Machine ID: 5d0c7be1f3a94a0e9b6c2f8841d7e635
         Boot ID: 9e24a6c7701b4f6a8a7c34d2b0f1c958
  Virtualization: vmware
Operating System: Ubuntu 24.04.4 LTS
          Kernel: Linux 6.8.0-117-generic
    Architecture: x86-64

hladmin@web11:~$ nproc ; free -m
4
               total        used        free      shared  buff/cache   available
Mem:            7939         512        7018           1         671        7427
Swap:           4095           0        4095

hladmin@web11:~$ lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS
NAME                       SIZE TYPE FSTYPE      MOUNTPOINTS
sda                         60G disk
├─sda1                       1M part
├─sda2                       2G part ext4        /boot
└─sda3                      58G part LVM2_member
  └─ubuntu--vg-ubuntu--lv   58G lvm  ext4        /
sdb                        250G disk
sr0                       1024M rom

hladmin@web11:~$ ip -br a
lo               UNKNOWN        127.0.0.1/8 ::1/128
ens192           UP             10.20.12.187/24 metric 100 fe80::250:56ff:fe9a:41c2/64

hladmin@web11:~$ ls -l /etc/netplan ; sudo cat /etc/netplan/50-cloud-init.yaml
total 4
-rw------- 1 root root 366 Aug 11 10:07 50-cloud-init.yaml
# This file is generated from information provided by the datasource.  Changes
# to it will not persist across an instance reboot.  To disable cloud-init's
# network configuration capabilities, write a file
# /etc/cloud/cloud.cfg.d/99-disable-network-config.cfg with the following:
# network: {config: disabled}
network:
    ethernets:
        ens192:
            dhcp4: true
    version: 2

hladmin@web11:~$ timedatectl | sed -n '1,7p'
               Local time: Tue 2026-08-11 14:31:08 UTC
           Universal time: Tue 2026-08-11 14:31:08 UTC
                 RTC time: Tue 2026-08-11 14:31:08
                Time zone: Etc/UTC (Etc, +0000)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: no

hladmin@web11:~$ systemctl is-active systemd-timesyncd chrony ufw unattended-upgrades ssh.socket
active
inactive
active
active
active

hladmin@web11:~$ sudo ufw status
Status: inactive

hladmin@web11:~$ sudo ss -tlnp
State   Recv-Q  Send-Q   Local Address:Port   Peer Address:Port  Process
LISTEN  0       4096     127.0.0.53%lo:53          0.0.0.0:*      users:(("systemd-resolve",pid=742,fd=15))
LISTEN  0       4096        127.0.0.54:53          0.0.0.0:*      users:(("systemd-resolve",pid=742,fd=17))
LISTEN  0       4096                 *:22                *:*      users:(("systemd",pid=1,fd=102))

hladmin@web11:~$ ls -l /etc/ssh/sshd_config.d ; sudo cat /etc/ssh/sshd_config.d/50-cloud-init.conf
total 4
-rw------- 1 root root 27 Aug 11 10:07 50-cloud-init.conf
PasswordAuthentication yes

hladmin@web11:~$ id ; getent group www-data
uid=1000(hladmin) gid=1000(hladmin) groups=1000(hladmin),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),101(lxd)
www-data:x:33:

hladmin@web11:~$ sudo apt-get update 2>&1 | tail -2
Fetched 4,118 kB in 2s (2,059 kB/s)
Reading package lists... Done

hladmin@web11:~$ for p in nginx php8.3-fpm php8.3-mysql chrony ufw unattended-upgrades; do printf '%-22s' $p; apt-cache policy $p | awk '/Installed/{i=$2} /Candidate/{print "installed " i "   candidate " $2}'; done
nginx                 installed (none)   candidate 1.24.0-2ubuntu7.16
php8.3-fpm            installed (none)   candidate 8.3.6-0ubuntu0.24.04.10
php8.3-mysql          installed (none)   candidate 8.3.6-0ubuntu0.24.04.10
chrony                installed (none)   candidate 4.5-1ubuntu4.2
ufw                   installed 0.36.2-6   candidate 0.36.2-6
unattended-upgrades   installed 2.9.1+nmu4ubuntu1   candidate 2.9.1+nmu4ubuntu1

hladmin@web11:~$ ls -l /srv /root 2>/dev/null
/srv:
total 0
```
