# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ITW\_Procedure\_Template.docx

[Open the file](inputs/ITW_Procedure_Template.docx) · Word document, 39 KB

| **Document no.**     | ITW-PRC-nnn                           |
|----------------------|---------------------------------------|
| **Version / status** | 0.0 Draft \| For approval \| Approved |
| **Applies to**       |                                       |
| **Prepared by**      |                                       |
| **Reviewed by**      |                                       |
| **Approved by**      |                                       |
| **Effective date**   |                                       |

Gray italic text is guidance. Delete it, this paragraph included. Keep the numbered headings. If one does not apply, say so under it. Use the Command style for anything typed or pasted. Values that change from host to host go in \<ANGLE BRACKETS\> and are defined in section 3. Never put a password, key or token in a procedure: name the vault safe and item.

#### 1 Purpose and scope

What this installs, on what, and who is expected to run it. What it does not cover.

#### 2 Before you start

Access, requests and approvals that have to be in place, with lead times. Roughly how long the work takes.

#### 3 Host values

One column per host.

| **Value** | **Host 1** | **Host 2** |
|-----------|------------|------------|
| \<NAME\>  |            |            |
|           |            |            |

#### 4 Procedure

Number every step once, straight through the document. Group the steps under level 2 headings. Give the result the person should see before moving on.

##### 4.1 \[Stage\]

| **Step** | **Do this** | **You should see** |
|----------|-------------|--------------------|
| 1        |             |                    |
| 2        |             |                    |

#### 5 Acceptance checks

What proves the finished host is right. Filled in and attached to the change record.

| **Check** | **Expected** | **Result** | **Initials** |
|-----------|--------------|------------|--------------|
|           |              |            |              |
|           |              |            |              |

#### 6 Backing out

How to leave things safe if the work has to stop, before and after go-live.

#### 7 Reference

For whoever looks after it later: where files, services and logs are, and what to do after a routine change.

#### Appendix A Configuration files

Full text of each file, with path, owner and mode.

#### Revision history

| **Version** | **Date** | **Author** | **Change** |
|-------------|----------|------------|------------|
|             |          |            |            |

## RE\_pool\_members\_for\_the\_three\_new\_web\_nodes.eml

[Open the file](inputs/RE_pool_members_for_the_three_new_web_nodes.eml) · email, 2 KB

```
From: Thomas Valdez <tvaldez@corlearwhitlock.com>
To: Denise Jenkins <djenkins@corlearwhitlock.com>
Cc: Network Operations <netops@corlearwhitlock.com>
Date: Thu, 10 Dec 2026 15:26:09 -0500
Subject: RE: pool members for the three new web nodes

Denise,

All three are in (REQ0419240), added as Disabled. pubweb08 and pubweb09 are in
pool_projects_prd next to 07, stgweb02 is in pool_projects_stg.

For whoever writes it up:

- Disabled members still get monitored. The monitor is an HTTPS GET to /healthz
  every 5 seconds and it wants to see pubweb-ok in the reply. 16 seconds of no
  good answer and it goes red. So the node should show green on our side before
  anyone asks for it to be enabled. If it isn't green we won't enable it.
- Monitor probes and user traffic both come from the same range: 10.48.16.0/28
  for production, 10.48.24.0/28 for staging. Nothing else on the LB will ever
  talk to the node.
- We re-encrypt to the node but don't validate its cert, so an internal cert is
  fine. TLS 1.2 or 1.3.
- We strip any X-Forwarded-For the client sends and put in our own.
- To go live: ticket to the Network Operations queue with the hostname, the pool
  and the CHG number. We enable the member and it starts taking its share of
  traffic straight away (round robin, no persistence). We're staffed until 11 pm
  on weekdays, x4470.
- To take one out: same queue, or call if it's hurting people. We set it Disabled
  and let connections drain, about 5 minutes. Do that BEFORE you stop anything on
  the box.

Tom

Thomas Valdez
Network Engineering, Corlear Whitlock Group


-----Original Message-----
From: Denise Jenkins <djenkins@corlearwhitlock.com>
Sent: Wednesday, December 9, 2026 5:48 PM
To: Thomas Valdez <tvaldez@corlearwhitlock.com>
Subject: pool members for the three new web nodes

Tom - can you get pubweb08, pubweb09 and stgweb02 into the pools, disabled for
now. Jesse and Jessica are building them in January. And can you send me what
they need to know about the LB end, we're writing the procedure this week.

D
```

## pubweb07\_build\_session.log

[Open the file](inputs/pubweb07_build_session.log) · log, 21 KB

```
# ---------------------------------------------------------------------------
# pubweb07 build - terminal log, J. Lawson
# Three sessions: Wed 12/2, Thu 12/3, Mon 12/7/2026
# Saved out of iTerm. Long dnf output cut where you see [...]
# ---------------------------------------------------------------------------


### Wed 12/2 #################################################################

[jlawson@pubweb07 13:06 ~]$ # VM came over from Infra this morning. see what we've got
[jlawson@pubweb07 13:06 ~]$ cat /etc/redhat-release
Red Hat Enterprise Linux release 9.6 (Plow)
[jlawson@pubweb07 13:06 ~]$ hostname -f ; ip -4 -br addr
pubweb07.dmz.corlearwhitlock.com
lo               UNKNOWN        127.0.0.1/8
ens192           UP             10.48.20.37/24
[jlawson@pubweb07 13:07 ~]$ nproc ; free -h | head -2
4
               total        used        free      shared  buff/cache   available
Mem:            15Gi       611Mi        14Gi       8.8Mi       388Mi        14Gi
[jlawson@pubweb07 13:07 ~]$ df -h / /srv
Filesystem                   Size  Used Avail Use% Mounted on
/dev/mapper/vg_sys-lv_root    40G  2.3G   38G   6% /
/dev/mapper/vg_data-lv_srv    60G  460M   60G   1% /srv
[jlawson@pubweb07 13:07 ~]$ getenforce ; timedatectl | grep -E 'zone|synchronized'
Enforcing
                Time zone: America/New_York (EST, -0500)
System clock synchronized: yes
[jlawson@pubweb07 13:08 ~]$ sudo subscription-manager release --show
Release: 9.6
[jlawson@pubweb07 13:08 ~]$ # good, pinned. monitoring agent + log shipper are in the base image, shipper already picks up /var/log/nginx and /var/log/php-fpm
[jlawson@pubweb07 13:09 ~]$ sudo dnf -y update
[...]
Complete!
[jlawson@pubweb07 13:16 ~]$ sudo reboot
Connection to pubweb07.dmz.corlearwhitlock.com closed.

[jlawson@pubweb07 13:19 ~]$ uname -r
5.14.0-570.76.1.el9_6.x86_64
[jlawson@pubweb07 13:20 ~]$ sudo dnf -y install nginx php-fpm php-cli
[...]
Installed:
  nginx-2:1.20.1-22.el9_6.3.x86_64      php-cli-8.0.30-3.el9_6.x86_64
  php-fpm-8.0.30-3.el9_6.x86_64         [...]
Complete!
[jlawson@pubweb07 13:22 ~]$ php -v | head -1
PHP 8.0.30 (cli) (built: Sep 16 2025 08:14:33) (NTS gcc x86_64)
[jlawson@pubweb07 13:22 ~]$ # duh. that's the default, have to turn on the module streams first
[jlawson@pubweb07 13:22 ~]$ sudo dnf -y remove nginx\* php\*
[...]
Complete!
[jlawson@pubweb07 13:23 ~]$ sudo dnf module list nginx php
Updating Subscription Management repositories.
Red Hat Enterprise Linux 9 for x86_64 - AppStream (RPMs)
Name    Stream    Profiles                    Summary
nginx   1.22      common [d]                  nginx webserver
nginx   1.24      common [d]                  nginx webserver
nginx   1.26      common [d]                  nginx webserver
php     8.1       common [d], devel, minimal  PHP scripting language
php     8.2       common [d], devel, minimal  PHP scripting language
php     8.3       common [d], devel, minimal  PHP scripting language

Hint: [d]efault, [e]nabled, [x]disabled, [i]nstalled
[jlawson@pubweb07 13:24 ~]$ sudo dnf -y module enable nginx:1.26 php:8.3
[...]
Enabling module streams:
 nginx                          1.26
 php                            8.3
Complete!
[jlawson@pubweb07 13:26 ~]$ sudo dnf -y install nginx php-fpm php-cli php-mysqlnd php-gd php-intl php-mbstring php-xml php-opcache php-pecl-zip nfs-utils policycoreutils-python-utils
[...]
Complete!
[jlawson@pubweb07 13:28 ~]$ nginx -v ; php -v
nginx version: nginx/1.26.3
PHP 8.3.19 (cli) (built: Mar 12 2025 13:10:27) (NTS gcc x86_64)
Copyright (c) The PHP Group
Zend Engine v4.3.19, Copyright (c) Zend Technologies
    with Zend OPcache v8.3.19, Copyright (c), by Zend Technologies

[jlawson@pubweb07 13:31 ~]$ # cert. get the CSR in now, PKI turns them round next business day
[jlawson@pubweb07 13:31 ~]$ sudo openssl req -new -newkey rsa:3072 -noenc -keyout /etc/pki/tls/private/pubweb07.key -out pubweb07.csr -subj "/C=US/ST=New York/L=New York/O=Corlear Whitlock Group/CN=pubweb07.dmz.corlearwhitlock.com" -addext "subjectAltName=DNS:pubweb07.dmz.corlearwhitlock.com"
[...]
-----
[jlawson@pubweb07 13:32 ~]$ sudo chmod 600 /etc/pki/tls/private/pubweb07.key
[jlawson@pubweb07 13:32 ~]$ openssl req -in pubweb07.csr -noout -subject -verify
Certificate request self-signature verify OK
subject=C=US, ST=New York, L=New York, O=Corlear Whitlock Group, CN=pubweb07.dmz.corlearwhitlock.com
[jlawson@pubweb07 13:36 ~]$ # pasted into https://pki.corp.corlearwhitlock.com, template "Internal Web Server (RSA)". ref PKI-26-11874
[jlawson@pubweb07 13:36 ~]$ # only the LB ever sees this cert. The public wildcard lives on the LB and is Network's

[jlawson@pubweb07 13:40 ~]$ sudo mkdir -p /srv/projects/releases /srv/projects/shared/uploads
[jlawson@pubweb07 13:41 ~]$ sudo vi /etc/fstab
[jlawson@pubweb07 13:43 ~]$ tail -1 /etc/fstab
nas-web-prd.corp.corlearwhitlock.com:/projects_prd/uploads  /srv/projects/shared/uploads  nfs4  rw,hard,vers=4.1,nosuid,nodev,noexec,_netdev  0 0
[jlawson@pubweb07 13:43 ~]$ sudo mount /srv/projects/shared/uploads
mount: (hint) your fstab has been modified, but systemd still uses
       the old version; use 'systemctl daemon-reload' to reload.
mount.nfs4: access denied by server while mounting nas-web-prd.corp.corlearwhitlock.com:/projects_prd/uploads
[jlawson@pubweb07 13:44 ~]$ sudo systemctl daemon-reload
[jlawson@pubweb07 13:44 ~]$ sudo mount /srv/projects/shared/uploads
mount.nfs4: access denied by server while mounting nas-web-prd.corp.corlearwhitlock.com:/projects_prd/uploads
[jlawson@pubweb07 13:51 ~]$ # .37 isn't on the export list. Patricia adding it, REQ0418822. it's per IP so every new node needs one
[jlawson@pubweb07 14:12 ~]$ sudo mount /srv/projects/shared/uploads
[jlawson@pubweb07 14:12 ~]$ findmnt -t nfs4 -o TARGET,SOURCE
TARGET                       SOURCE
/srv/projects/shared/uploads nas-web-prd.corp.corlearwhitlock.com:/projects_prd/uploads
[jlawson@pubweb07 14:12 ~]$ ls -ldn /srv/projects/shared/uploads ; id apache
drwxr-xr-x. 9 48 48 4096 Nov 30 17:22 /srv/projects/shared/uploads
uid=48(apache) gid=48(apache) groups=48(apache)
[jlawson@pubweb07 14:13 ~]$ # uid 48 both ends, good. don't chown anything in there, it's shared with the live pool

[jlawson@pubweb07 14:15 ~]$ curl -fsSO https://artifacts.corp.corlearwhitlock.com/web/projects/projects-2026.11.2.tar.gz
[jlawson@pubweb07 14:15 ~]$ curl -fsSO https://artifacts.corp.corlearwhitlock.com/web/projects/projects-2026.11.2.tar.gz.sha256
[jlawson@pubweb07 14:16 ~]$ sha256sum -c projects-2026.11.2.tar.gz.sha256
projects-2026.11.2.tar.gz: OK
[jlawson@pubweb07 14:16 ~]$ sudo tar -xzf projects-2026.11.2.tar.gz -C /srv/projects/releases
[jlawson@pubweb07 14:17 ~]$ ls /srv/projects/releases/ /srv/projects/releases/2026.11.2/wp-content
/srv/projects/releases/:
2026.11.2

/srv/projects/releases/2026.11.2/wp-content:
index.php  languages  mu-plugins  plugins  themes
[jlawson@pubweb07 14:18 ~]$ sudo chown -R root:apache /srv/projects/releases/2026.11.2
[jlawson@pubweb07 14:18 ~]$ sudo chmod -R u=rwX,go=rX /srv/projects/releases/2026.11.2
[jlawson@pubweb07 14:19 ~]$ sudo vi /srv/projects/shared/wp-config.php
[jlawson@pubweb07 14:21 ~]$ # whole file pasted from the vault: safe WEB-PUBWEB-PRD, item wp-config-prd. Same file on every prod node - DON'T generate new salts, people get logged out when the LB moves them
[jlawson@pubweb07 14:21 ~]$ sudo chown root:apache /srv/projects/shared/wp-config.php ; sudo chmod 640 /srv/projects/shared/wp-config.php
[jlawson@pubweb07 14:22 ~]$ sudo ln -s /srv/projects/shared/wp-config.php /srv/projects/releases/2026.11.2/wp-config.php
[jlawson@pubweb07 14:22 ~]$ sudo ln -s /srv/projects/shared/uploads /srv/projects/releases/2026.11.2/wp-content/uploads
[jlawson@pubweb07 14:23 ~]$ sudo ln -s releases/2026.11.2 /srv/projects/current
[jlawson@pubweb07 14:23 ~]$ ls -l /srv/projects
total 0
lrwxrwxrwx. 1 root root 18 Dec  2 14:23 current -> releases/2026.11.2
drwxr-xr-x. 3 root root 23 Dec  2 14:16 releases
drwxr-xr-x. 3 root root 42 Dec  2 14:21 shared

[jlawson@pubweb07 14:26 ~]$ curl -fsSO https://artifacts.corp.corlearwhitlock.com/tools/wp-cli/wp-cli-2.12.0.phar
[jlawson@pubweb07 14:26 ~]$ sudo install -m 755 wp-cli-2.12.0.phar /usr/local/bin/wp
[jlawson@pubweb07 14:27 ~]$ sudo -u apache wp --path=/srv/projects/current site list --fields=blog_id,url
sudo: wp: command not found
[jlawson@pubweb07 14:27 ~]$ sudo -u apache /usr/local/bin/wp --path=/srv/projects/current site list --fields=blog_id,url | head -5
blog_id	url
1	https://projects.corlearwhitlock.com/
2	https://hunts-point.projects.corlearwhitlock.com/
3	https://gerritsen-seawall.projects.corlearwhitlock.com/
5	https://westchester-yard.projects.corlearwhitlock.com/
[jlawson@pubweb07 14:28 ~]$ # talks to the database. DB grant is for the whole 10.48.20.0/24 per Barbara so nothing to ask for

[jlawson@pubweb07 14:31 ~]$ sudo vi /etc/php.d/90-projects.ini
[jlawson@pubweb07 14:38 ~]$ sudo vi /etc/php-fpm.d/projects.conf
[jlawson@pubweb07 14:44 ~]$ # stock www pool: don't delete www.conf, next php-fpm update puts it back. leave a stub
[jlawson@pubweb07 14:45 ~]$ echo '; not used - pool is in projects.conf. Leave this file here or the rpm puts the stock one back' | sudo tee /etc/php-fpm.d/www.conf
; not used - pool is in projects.conf. Leave this file here or the rpm puts the stock one back
[jlawson@pubweb07 14:45 ~]$ sudo php-fpm -t
[02-Dec-2026 14:45:51] NOTICE: configuration file /etc/php-fpm.conf test is successful

[jlawson@pubweb07 14:46 ~]$ sudo cp -p /etc/nginx/nginx.conf /etc/nginx/nginx.conf.rpm-orig
[jlawson@pubweb07 14:46 ~]$ sudo vi /etc/nginx/nginx.conf
[jlawson@pubweb07 14:55 ~]$ sudo vi /etc/nginx/conf.d/projects.conf
[jlawson@pubweb07 15:19 ~]$ # can't start nginx till the cert's here. rest tomorrow


### Thu 12/3 #################################################################

[jlawson@pubweb07 09:31 ~]$ # PKI-26-11874 issued. two files from the portal, scp'd up: pubweb07.cer + cwg-issuing-ca2.cer
[jlawson@pubweb07 09:31 ~]$ cat pubweb07.cer cwg-issuing-ca2.cer > pubweb07.pem
[jlawson@pubweb07 09:31 ~]$ openssl x509 -in pubweb07.pem -noout -subject -issuer -enddate
subject=C=US, ST=New York, L=New York, O=Corlear Whitlock Group, CN=pubweb07.dmz.corlearwhitlock.com
issuer=O=Corlear Whitlock Group, CN=CWG Issuing CA 2
notAfter=Dec  3 14:02:18 2027 GMT
[jlawson@pubweb07 09:32 ~]$ openssl x509 -in pubweb07.pem -noout -pubkey | sha256sum ; sudo openssl pkey -in /etc/pki/tls/private/pubweb07.key -pubout | sha256sum
6e0f3b5c1d7a94e28b60f4a7c93d1582e7b04f6a1c8d35927fe0ab46d2913c58  -
6e0f3b5c1d7a94e28b60f4a7c93d1582e7b04f6a1c8d35927fe0ab46d2913c58  -
[jlawson@pubweb07 09:33 ~]$ sudo mv pubweb07.pem /etc/pki/tls/certs/
[jlawson@pubweb07 09:33 ~]$ sudo nginx -t
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
[jlawson@pubweb07 09:34 ~]$ sudo systemctl enable --now php-fpm nginx
Created symlink /etc/systemd/system/multi-user.target.wants/php-fpm.service → /usr/lib/systemd/system/php-fpm.service.
Created symlink /etc/systemd/system/multi-user.target.wants/nginx.service → /usr/lib/systemd/system/nginx.service.
Job for nginx.service failed because the control process exited with error code.
See "systemctl status nginx.service" and "journalctl -xeu nginx.service" for details.
[jlawson@pubweb07 09:34 ~]$ sudo journalctl -u nginx -n 4 --no-pager -o cat
nginx: [emerg] cannot load certificate "/etc/pki/tls/certs/pubweb07.pem": BIO_new_file() failed (SSL: error:8000000D:system library::Permission denied:calling fopen(/etc/pki/tls/certs/pubweb07.pem, r) error:10080002:BIO routines::system lib)
nginx: configuration file /etc/nginx/nginx.conf test failed
nginx.service: Control process exited, code=exited, status=1/FAILURE
Failed to start The nginx HTTP and reverse proxy server.
[jlawson@pubweb07 09:35 ~]$ ls -Z /etc/pki/tls/certs/pubweb07.pem
unconfined_u:object_r:user_home_t:s0 /etc/pki/tls/certs/pubweb07.pem

… (the rest is in the original file)
```

## pubweb07\_config\_capture.txt

[Open the file](inputs/pubweb07_config_capture.txt) · text, 8 KB

```
pubweb07.dmz.corlearwhitlock.com - config capture
taken Tue Dec  8 09:12:40 EST 2026 by jlawson

PART 1  FILES WE ADDED OR CHANGED

===== /etc/nginx/nginx.conf   [root:root 644]
# pubweb nodes - stock RHEL nginx.conf minus the default port 80 server block
user nginx;
worker_processes auto;
error_log /var/log/nginx/error.log notice;
pid /run/nginx.pid;

include /usr/share/nginx/modules/*.conf;

events {
    worker_connections 2048;
}

http {
    log_format  main  '$remote_addr - $remote_user [$time_local] "$request" '
                      '$status $body_bytes_sent "$http_referer" '
                      '"$http_user_agent" "$http_x_forwarded_for"';

    access_log  /var/log/nginx/access.log  main;

    sendfile            on;
    tcp_nopush          on;
    keepalive_timeout   65;
    types_hash_max_size 4096;
    server_tokens       off;

    gzip            on;
    gzip_proxied    any;
    gzip_types      text/css application/javascript application/json image/svg+xml;

    include             /etc/nginx/mime.types;
    default_type        application/octet-stream;

    include /etc/nginx/conf.d/*.conf;
}
===== end

===== /etc/nginx/conf.d/projects.conf   [root:root 644]
# projects.corlearwhitlock.com - WordPress network (subdomains)
# LB terminates public TLS and re-encrypts to us on 443. Nothing listens on 80.
server {
    listen 443 ssl default_server;
    server_name projects.corlearwhitlock.com *.projects.corlearwhitlock.com;

    ssl_certificate     /etc/pki/tls/certs/pubweb07.pem;
    ssl_certificate_key /etc/pki/tls/private/pubweb07.key;
    ssl_protocols       TLSv1.2 TLSv1.3;

    root  /srv/projects/current;
    index index.php;

    # client address from the LB
    set_real_ip_from 10.48.16.0/28;
    real_ip_header   X-Forwarded-For;

    # keep in step with post_max_size in /etc/php.d/90-projects.ini
    client_max_body_size 136m;

    access_log /var/log/nginx/projects-access.log main;
    error_log  /var/log/nginx/projects-error.log warn;

    # LB monitor. Answered by php-fpm, so it goes red if fpm is down too
    location = /healthz {
        access_log off;
        include fastcgi_params;
        fastcgi_param SCRIPT_FILENAME $fastcgi_script_name;
        fastcgi_pass unix:/run/php-fpm/projects.sock;
    }

    location = /xmlrpc.php { deny all; }
    location ~ /\.         { deny all; }
    location ~* ^/wp-content/uploads/.*\.php$ { deny all; }

    location / {
        try_files $uri $uri/ /index.php?$args;
    }

    location ~* \.(css|js|png|jpe?g|gif|svg|webp|woff2?)$ {
        expires 7d;
        try_files $uri =404;
    }

    location ~ \.php$ {
        try_files $uri =404;
        include fastcgi_params;
        fastcgi_param SCRIPT_FILENAME $realpath_root$fastcgi_script_name;
        fastcgi_param DOCUMENT_ROOT   $realpath_root;
        fastcgi_read_timeout 120s;
        fastcgi_pass unix:/run/php-fpm/projects.sock;
    }
}
===== end

===== /etc/php.d/90-projects.ini   [root:root 644]
; project sites - overrides for /etc/php.ini and 10-opcache.ini
date.timezone = America/New_York
expose_php = Off
memory_limit = 256M
max_execution_time = 120
upload_max_filesize = 128M
post_max_size = 136M
opcache.memory_consumption = 256
opcache.max_accelerated_files = 20000
opcache.revalidate_freq = 60
===== end

===== /etc/php-fpm.d/projects.conf   [root:root 644]
[projects]
user = apache
group = apache
listen = /run/php-fpm/projects.sock
listen.acl_users = apache,nginx

; whole box is ours so static. ~95 MB a worker
; 16 GB node = 60
pm = static
pm.max_children = 60
pm.max_requests = 500

ping.path = /healthz
ping.response = pubweb-ok

slowlog = /var/log/php-fpm/projects-slow.log
request_slowlog_timeout = 10s
php_admin_value[error_log] = /var/log/php-fpm/projects-error.log
php_admin_flag[log_errors] = on
php_value[session.save_handler] = files
php_value[session.save_path] = /var/lib/php/session
===== end

===== /etc/php-fpm.d/www.conf   [root:root 644]
; not used - pool is in projects.conf. Leave this file here or the rpm puts the stock one back
===== end

===== /usr/local/sbin/projects-cron   [root:root 755]
#!/bin/bash
# run due WP cron events for every live site in the network
set -u
WP="/usr/local/bin/wp --path=/srv/projects/current"

$WP site list --field=url --archived=0 --deleted=0 | while read -r url; do
    $WP cron event run --due-now --url="$url" --quiet </dev/null
done
===== end

===== /etc/systemd/system/projects-cron.service   [root:root 644]
[Unit]
Description=WordPress cron for the project sites network
After=network-online.target remote-fs.target

[Service]
Type=oneshot
User=apache
Group=apache
ExecStart=/usr/local/sbin/projects-cron
===== end

===== /etc/systemd/system/projects-cron.timer   [root:root 644]
[Unit]
Description=Run projects-cron every 5 minutes

[Timer]
OnCalendar=*:0/5

[Install]
WantedBy=timers.target
===== end

===== /etc/fstab  (our line only)   [root:root 644]
nas-web-prd.corp.corlearwhitlock.com:/projects_prd/uploads  /srv/projects/shared/uploads  nfs4  rw,hard,vers=4.1,nosuid,nodev,noexec,_netdev  0 0
===== end

===== /srv/projects/shared/wp-config.php   [root:apache 640]
[not captured - has credentials. Vault: safe WEB-PUBWEB-PRD, item wp-config-prd]
===== end


PART 2  STATE

$ cat /etc/redhat-release ; sudo subscription-manager release --show
Red Hat Enterprise Linux release 9.6 (Plow)
Release: 9.6

$ dnf module list --enabled | awk '/^(nginx|php)/ {print $1,$2,$3}'
nginx 1.26 [e]
php 8.3 [e]

$ rpm -q nginx php-fpm php-cli php-mysqlnd php-gd php-intl php-mbstring php-xml php-opcache php-pecl-zip nfs-utils policycoreutils-python-utils --qf '%{NAME} %{VERSION}\n'
nginx 1.26.3
php-fpm 8.3.19
php-cli 8.3.19
php-mysqlnd 8.3.19
php-gd 8.3.19
php-intl 8.3.19
php-mbstring 8.3.19
php-xml 8.3.19
php-opcache 8.3.19
php-pecl-zip 1.22.3
nfs-utils 2.5.4
policycoreutils-python-utils 3.6

$ /usr/local/bin/wp --version
WP-CLI 2.12.0

$ systemctl is-enabled nginx php-fpm firewalld projects-cron.timer
enabled
enabled
enabled
enabled

$ getenforce ; sudo semanage boolean -l -C
Enforcing
SELinux boolean                State  Default Description

httpd_can_network_connect_db   (on   ,   on)  Allow httpd to can network connect db
httpd_can_sendmail             (on   ,   on)  Allow httpd to can sendmail
httpd_use_nfs                  (on   ,   on)  Allow httpd to use nfs

$ sudo semanage fcontext -l -C
SELinux fcontext                                   type               Context

/srv/projects(/.*)?                                all files          system_u:object_r:httpd_sys_content_t:s0

$ sudo firewall-cmd --list-all
public (active)
  target: default
  icmp-block-inversion: no
  interfaces: ens192
  sources:
  services: ssh
  ports:
  protocols:
  forward: yes
  masquerade: no
  forward-ports:
  source-ports:
  icmp-blocks:
  rich rules:
	rule family="ipv4" source address="10.48.16.0/28" port port="443" protocol="tcp" accept

$ sudo ss -ltnp | awk 'NR>1 {print $4,$6}'
0.0.0.0:22 users:(("sshd",pid=962,fd=3))
0.0.0.0:443 users:(("nginx",pid=1178,fd=6),("nginx",pid=1177,fd=6),("nginx",pid=1176,fd=6),("nginx",pid=1175,fd=6),("nginx",pid=1171,fd=6))
[::]:22 users:(("sshd",pid=962,fd=4))

$ findmnt -t nfs4 -n
/srv/projects/shared/uploads nas-web-prd.corp.corlearwhitlock.com:/projects_prd/uploads nfs4 rw,nosuid,nodev,noexec,relatime,vers=4.1,rsize=1048576,wsize=1048576,namlen=255,hard,proto=tcp,timeo=600,retrans=2,sec=sys,clientaddr=10.48.20.37,local_lock=none,addr=10.48.40.21

$ readlink /srv/projects/current ; ls -l /srv/projects/current/wp-config.php /srv/projects/current/wp-content/uploads
releases/2026.11.2
lrwxrwxrwx. 1 root root 34 Dec  2 14:22 /srv/projects/current/wp-config.php -> /srv/projects/shared/wp-config.php
lrwxrwxrwx. 1 root root 28 Dec  2 14:22 /srv/projects/current/wp-content/uploads -> /srv/projects/shared/uploads

$ sudo ls -lZ /etc/pki/tls/certs/pubweb07.pem /etc/pki/tls/private/pubweb07.key
-rw-r--r--. 1 root root unconfined_u:object_r:cert_t:s0 3842 Dec  3 09:31 /etc/pki/tls/certs/pubweb07.pem
-rw-------. 1 root root unconfined_u:object_r:cert_t:s0 2484 Dec  2 13:31 /etc/pki/tls/private/pubweb07.key
```

## pubweb\_nodes.xlsx

[Open the file](inputs/pubweb_nodes.xlsx) · Excel workbook, 9 KB

**Sheet: Nodes**

| Public web nodes - updated 12/10/2026 D. Jenkins |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Host | IP | Env | vCPU | RAM GB | OS | Stack | FPM workers (pm.max\_children) | Runs WP cron | Status | Build starts | Builder | Notes |
| pubweb01.dmz.corlearwhitlock.com | 10.48.20.31 | PRD | 4 | 8 | RHEL 8.10 | Apache 2.4 / PHP 7.4 |   | N | Legacy - in service |   |   | Old CMS. Retires 2/26/2027 |
| pubweb02.dmz.corlearwhitlock.com | 10.48.20.32 | PRD | 4 | 8 | RHEL 8.10 | Apache 2.4 / PHP 7.4 |   | N | Legacy - in service |   |   | Old CMS. Retires 2/26/2027 |
| pubweb05.dmz.corlearwhitlock.com | 10.48.20.35 | PRD | 4 | 8 | RHEL 8.10 | Apache 2.4 / PHP 7.4 |   | N | Legacy - in service |   |   | Corporate careers pages. Not part of the project sites network |
| pubweb06.dmz.corlearwhitlock.com | 10.48.20.36 | PRD | 4 | 8 | RHEL 8.10 | Apache 2.4 / PHP 7.4 |   | N | Legacy - in service |   |   | Corporate careers pages. Not part of the project sites network |
| pubweb07.dmz.corlearwhitlock.com | 10.48.20.37 | PRD | 4 | 16 | RHEL 9.6 | nginx 1.26 / PHP 8.3 | 60 | Y | Live 12/3/2026 (CHG0093317) | 2026-12-02 | J. Lawson | First node of the new build |
| stgweb02.dmz.corlearwhitlock.com | 10.48.28.22 | STG | 2 | 8 | RHEL 9.6 | nginx 1.26 / PHP 8.3 | 24 | Y | VM ready, not built | 2027-01-04 | J. George | Replaces stgweb01 (shut down 11/20). Only staging node, so it runs cron |
| pubweb08.dmz.corlearwhitlock.com | 10.48.20.38 | PRD | 4 | 16 | RHEL 9.6 | nginx 1.26 / PHP 8.3 | 60 | N | VM ready, not built | 2027-01-06 | J. Turner |   |
| pubweb09.dmz.corlearwhitlock.com | 10.48.20.39 | PRD | 4 | 16 | RHEL 9.6 | nginx 1.26 / PHP 8.3 | 60 | N | VM ready, not built | 2027-01-11 | J. Turner |   |

**Sheet: Environments**

| Project sites network - values by environment |   |   |
|---|---|---|
| Item | PRD | STG |
| Public name | projects.corlearwhitlock.com | projects-stg.corlearwhitlock.com |
| Project sub-sites | \*.projects.corlearwhitlock.com | \*.projects-stg.corlearwhitlock.com |
| Node subnet | 10.48.20.0/24 | 10.48.28.0/24 |
| LB pool | pool\_projects\_prd | pool\_projects\_stg |
| LB source range | 10.48.16.0/28 | 10.48.24.0/28 |
| NFS uploads | nas-web-prd.corp.corlearwhitlock.com:/projects\_prd/uploads | nas-web-stg.corp.corlearwhitlock.com:/projects\_stg/uploads |
| Database | mysql-projects-prd.corp.corlearwhitlock.com:3306 | mysql-projects-stg.corp.corlearwhitlock.com:3306 |
| Database grant | Whole node subnet, nothing to request (B. Matthews) | Whole node subnet, nothing to request (B. Matthews) |
| Vault safe | WEB-PUBWEB-PRD | WEB-PUBWEB-STG |
| Vault item for wp-config.php | wp-config-prd | wp-config-stg |
| SMTP relay | smtp-dmz.corp.corlearwhitlock.com:25 | smtp-dmz.corp.corlearwhitlock.com:25 |
| Code release as of 12/10 | 2026.11.2 | 2026.11.2 |
| Code release note | New nodes go in on whatever the live pool is running that day, not the newest one in artifacts. 2026.12 is due mid January. | Same release as production until 2026.12 testing starts |
| Test page | https://hunts-point.projects.corlearwhitlock.com/ | https://hunts-point.projects-stg.corlearwhitlock.com/ |
| Test image (on NFS) | /wp-content/uploads/2026/10/cwg-logo.png | /wp-content/uploads/2026/10/cwg-logo.png |

**Sheet: Requests**

| Requests and changes for the January builds - as of 12/10/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Number | What | For | With | Status | Done / due |
| REQ0419207 | 3 VMs from the RHEL 9.6 web image, 60 GB /srv | stgweb02, pubweb08, pubweb09 | Infrastructure | Done | 2026-12-09 |
| REQ0419208 | DNS for node names | stgweb02, pubweb08, pubweb09 | Network | Done | 2026-12-09 |
| REQ0419231 | Add node IP to NFS export projects\_prd | pubweb08, pubweb09 | Storage (P. Weaver) | Done | 2026-12-10 |
| REQ0419232 | Add node IP to NFS export projects\_stg | stgweb02 | Storage (P. Weaver) | Open | 2026-12-16 |
| REQ0419240 | LB pool members, added Disabled | stgweb02, pubweb08, pubweb09 | Network (T. Valdez) | Done | 2026-12-10 |
| REQ0419255 | SSH + sudo on the nodes for J. George, J. Turner | stgweb02, pubweb08, pubweb09 | Infrastructure | Done | 2026-12-10 |
| REQ0419256 | Vault read access for J. George, J. Turner | WEB-PUBWEB-PRD, WEB-PUBWEB-STG | Security, waiting on N. Wallace | Open | 2026-12-17 |
| REQ0419257 | PKI portal requester role for J. George, J. Turner | - | Security | Done | 2026-12-09 |
| CHG0093655 | Go-live: enable LB member | stgweb02 | Web Platforms | Scheduled | 2027-01-05 |
| CHG0093656 | Go-live: enable LB member | pubweb08 | Web Platforms | Scheduled | 2027-01-07 |
| CHG0093657 | Go-live: enable LB member | pubweb09 | Web Platforms | Scheduled | 2027-01-12 |
