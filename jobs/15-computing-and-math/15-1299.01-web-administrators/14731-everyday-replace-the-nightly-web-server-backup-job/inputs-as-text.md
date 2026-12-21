# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_room\_for\_web\_backups.eml

[Open the file](inputs/RE_room_for_web_backups.eml) · email, 3 KB

```
From: Emeka Valdez <evaldez@sevenmtnbreeders.coop>
To: Sandra Williams <swilliams@sevenmtnbreeders.coop>
Cc: Web Administrator <webadmin@sevenmtnbreeders.coop>
Date: Mon, 08 Jun 2026 14:52:17 -0400
Subject: RE: room for web backups, NAS and Reedsville

Sandra,

Both ends are ready. The survey of web01 is in the same folder as the old script.

NAS (here in Centre Hall)
- The web share is 2 TB, mounted on web01 at /mnt/nas-web. Root can write to it and hard links work.
- I made an empty folder for the new job: /mnt/nas-web/web01
- The old backups are in /mnt/nas-web/backups and take up 353 GB. Leave those where they are. I'll clear them out by hand once the new ones have a few weeks behind them.
- Please have the job make sure the share is really mounted before it writes anything. In March the NAS rebooted, the mount dropped, and the backup cheerfully filled up the root disk on web01 instead.

Reedsville depot
- Box is depot01.int.sevenmtnbreeders.coop, Ubuntu 24.04, disk encrypted, 1 TB set aside for this.
- Log in as webbackup with the key at /root/.ssh/id_ed25519_depot on web01. It only takes connections from web01. The host key is already in known_hosts.
- Put things under /backup/web01. It's a normal shell account with rsync on it, so you can prune old sets over ssh. Hard links work there too.
- The line to Reedsville is slow. Keep the backup at or under 50 Mbit/s, and run the big nightly copy after midnight, because the depot's own file sync has the line until then. A small order dump every hour during the day won't bother anyone.

Times on web01
- The call-in board gets busy at 4:45 am, so be done by then.
- The other overnight jobs are in the cron listing. None of them minds a backup running alongside, as long as tables aren't locked for the orders export or the members site.

Alerts go to webalerts@sevenmtnbreeders.coop. Mail from web01 works, I tested it this morning.

I have the change window Thursday the 18th, 8 to 10 pm, and I'll load it then.

Emeka

-----Original Message-----
From: Sandra Williams
Sent: Friday, June 5, 2026 3:18 PM
To: Emeka Valdez
Subject: room for web backups, NAS and Reedsville

Emeka, how much room can I have for web backups, here and down at Reedsville? I want everything on web01 covered this time and I'd like to keep about a year of monthlies. Also is there anything the new job needs to watch out for?

Sandra
```

## app-config-excerpts.txt

[Open the file](inputs/app-config-excerpts.txt) · text, 2 KB

```
Storage and database settings from each live app, passwords and keys blanked.
Copied from web01, 8 June 2026.

----- /srv/www/www/wp-config.php
define( 'DB_NAME', 'smbc_wp' );
define( 'DB_USER', 'wp' );
define( 'DB_PASSWORD', '********' );
define( 'DB_HOST', 'localhost' );
define( 'DB_CHARSET', 'utf8mb4' );
$table_prefix = 'smbc_';
define( 'WP_CACHE', true );
define( 'DISABLE_WP_CRON', true );

----- /srv/www/members/.env
APP_NAME="SMBC Members"
APP_ENV=production
APP_KEY=base64:********
APP_URL=https://members.sevenmtnbreeders.coop
DB_CONNECTION=mysql
DB_HOST=localhost
DB_DATABASE=smbc_members
DB_USERNAME=members
DB_PASSWORD=********
FILESYSTEM_DISK=herdfiles
HERDFILES_ROOT=/srv/data/members-files
QUEUE_CONNECTION=database
SESSION_DRIVER=database
CACHE_STORE=file

----- /srv/www/orders/.env
APP_NAME="SMBC Orders"
APP_ENV=production
APP_KEY=base64:********
APP_URL=https://orders.sevenmtnbreeders.coop
DB_CONNECTION=mysql
DB_HOST=localhost
DB_DATABASE=smbc_orders
DB_USERNAME=orders
DB_PASSWORD=********
FILESYSTEM_DISK=local
SESSION_DRIVER=database
QUEUE_CONNECTION=sync

----- /etc/smbc/sires.env
DJANGO_SETTINGS_MODULE=sires.settings.production
DJANGO_SECRET_KEY=********
DATABASE_URL=postgres://sires_app:********@localhost:5432/sires
MEDIA_ROOT=/srv/media/sires
THUMBNAIL_PREFIX=_thumbs/

----- /etc/systemd/system/sires.service
[Unit]
Description=Sire directory (gunicorn)
After=network.target postgresql.service
[Service]
User=sires
Group=sires
WorkingDirectory=/srv/apps/sires
EnvironmentFile=/etc/smbc/sires.env
ExecStart=/srv/apps/sires/venv/bin/gunicorn -w 4 -b 127.0.0.1:8101 sires.wsgi
Restart=on-failure
[Install]
WantedBy=multi-user.target

----- /etc/smbc/callin.env
FLASK_ENV=production
SECRET_KEY=********
CALLIN_DB=/srv/apps/callin/data/callin.sqlite3
CALLIN_VOICEMAIL=/srv/apps/callin/data/voicemail

----- /etc/systemd/system/callin.service
[Unit]
Description=Technician call-in board (gunicorn)
After=network.target
[Service]
User=callin
Group=callin
WorkingDirectory=/srv/apps/callin
EnvironmentFile=/etc/smbc/callin.env
ExecStart=/srv/apps/callin/venv/bin/gunicorn -w 2 -b 127.0.0.1:8102 callin:app
Restart=on-failure
[Install]
WantedBy=multi-user.target
```

## nginx-sites-enabled.conf

[Open the file](inputs/nginx-sites-enabled.conf) · CONF file, 5 KB

```
# web01: contents of /etc/nginx/sites-enabled, 8 June 2026

# /etc/nginx/sites-enabled/callin
server {
    listen 80;
    server_name callin.sevenmtnbreeders.coop;
    return 301 https://$host$request_uri;
}
server {
    listen 443 ssl http2;
    server_name callin.sevenmtnbreeders.coop;
    ssl_certificate     /etc/letsencrypt/live/callin.sevenmtnbreeders.coop/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/callin.sevenmtnbreeders.coop/privkey.pem;
    location / {
        proxy_pass http://127.0.0.1:8102;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-Proto https;
    }
    location /voicemail/ {
        internal;
        alias /srv/apps/callin/data/voicemail/;
    }
    access_log /var/log/nginx/callin.access.log;
}

# /etc/nginx/sites-enabled/members
server {
    listen 80;
    server_name members.sevenmtnbreeders.coop;
    return 301 https://$host$request_uri;
}
server {
    listen 443 ssl http2;
    server_name members.sevenmtnbreeders.coop;
    ssl_certificate     /etc/letsencrypt/live/members.sevenmtnbreeders.coop/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/members.sevenmtnbreeders.coop/privkey.pem;
    root /srv/www/members/public;
    index index.php;
    client_max_body_size 40m;
    location /_herdfiles/ {
        internal;
        alias /srv/data/members-files/;
    }
    location / {
        try_files $uri $uri/ /index.php?$query_string;
    }
    location ~ \.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/php8.3-fpm-members.sock;
    }
    access_log /var/log/nginx/members.access.log;
}

# /etc/nginx/sites-enabled/orders
server {
    listen 80;
    server_name orders.sevenmtnbreeders.coop;
    return 301 https://$host$request_uri;
}
server {
    listen 443 ssl http2;
    server_name orders.sevenmtnbreeders.coop;
    ssl_certificate     /etc/letsencrypt/live/orders.sevenmtnbreeders.coop/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/orders.sevenmtnbreeders.coop/privkey.pem;
    root /srv/www/orders/public;
    index index.php;
    location / {
        try_files $uri $uri/ /index.php?$query_string;
    }
    location ~ \.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/php8.3-fpm-orders.sock;
    }
    access_log /var/log/nginx/orders.access.log;
}

# /etc/nginx/sites-enabled/redirects
server {
    listen 80;
    server_name smbcgenetics.com www.smbcgenetics.com;
    return 301 https://www.sevenmtnbreeders.coop$request_uri;
}

# /etc/nginx/sites-enabled/sires
server {
    listen 80;
    server_name sires.sevenmtnbreeders.coop;
    return 301 https://$host$request_uri;
}
server {
    listen 443 ssl http2;
    server_name sires.sevenmtnbreeders.coop;
    ssl_certificate     /etc/letsencrypt/live/sires.sevenmtnbreeders.coop/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/sires.sevenmtnbreeders.coop/privkey.pem;
    location /static/ { alias /srv/apps/sires/static/; }
    location /media/  { alias /srv/media/sires/; expires 7d; }
    location / {
        proxy_pass http://127.0.0.1:8101;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-Proto https;
    }
    access_log /var/log/nginx/sires.access.log;
}

# /etc/nginx/sites-enabled/staging
server {
    listen 80;
    server_name staging.sevenmtnbreeders.coop;
    return 301 https://$host$request_uri;
}
server {
    listen 443 ssl http2;
    server_name staging.sevenmtnbreeders.coop;
    ssl_certificate     /etc/letsencrypt/live/staging.sevenmtnbreeders.coop/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/staging.sevenmtnbreeders.coop/privkey.pem;
    root /srv/www/staging;
    index index.php;
    auth_basic "staging";
    auth_basic_user_file /etc/nginx/htpasswd-staging;
    location / {
        try_files $uri $uri/ /index.php?$query_string;
    }
    location ~ \.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/php8.3-fpm-www.sock;
    }
    access_log /var/log/nginx/staging.access.log;
}

# /etc/nginx/sites-enabled/www
server {
    listen 80;
    server_name sevenmtnbreeders.coop www.sevenmtnbreeders.coop;
    return 301 https://$host$request_uri;
}
server {
    listen 443 ssl http2;
    server_name sevenmtnbreeders.coop www.sevenmtnbreeders.coop;
    ssl_certificate     /etc/letsencrypt/live/www.sevenmtnbreeders.coop/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/www.sevenmtnbreeders.coop/privkey.pem;
    root /srv/www/www;
    index index.php;
    client_max_body_size 64m;
    location / {
        try_files $uri $uri/ /index.php?$query_string;
    }
    location ~ \.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/php8.3-fpm-www.sock;
    }
    access_log /var/log/nginx/www.access.log;
}
```

## nightly-backup.log

[Open the file](inputs/nightly-backup.log) · log, 11 KB

```
=== 2026-05-25 start 02:00:01
02:00:01 files www
02:10:55 files members
02:12:26 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:26 db smbc_wp
02:12:46 db smbc_members
02:14:44 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-05-25.tar.gz
2453	/mnt/nas-web/backups/members-2026-05-25.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-05-25.sql.gz
817	/mnt/nas-web/backups/smbc_members-2026-05-25.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-05-25.sql.gz
20612	/mnt/nas-web/backups/www-2026-05-25.tar.gz
=== 2026-05-25 backup complete 02:14:47
=== 2026-05-26 start 02:00:01
02:00:01 files www
02:10:46 files members
02:12:14 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:14 db smbc_wp
02:12:32 db smbc_members
02:14:36 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-05-26.tar.gz
2455	/mnt/nas-web/backups/members-2026-05-26.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-05-26.sql.gz
818	/mnt/nas-web/backups/smbc_members-2026-05-26.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-05-26.sql.gz
20629	/mnt/nas-web/backups/www-2026-05-26.tar.gz
=== 2026-05-26 backup complete 02:14:39
=== 2026-05-27 start 02:00:01
02:00:01 files www
02:10:42 files members
02:12:15 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:15 db smbc_wp
02:12:35 db smbc_members
02:14:38 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-05-27.tar.gz
2459	/mnt/nas-web/backups/members-2026-05-27.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-05-27.sql.gz
819	/mnt/nas-web/backups/smbc_members-2026-05-27.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-05-27.sql.gz
20638	/mnt/nas-web/backups/www-2026-05-27.tar.gz
=== 2026-05-27 backup complete 02:14:41
=== 2026-05-28 start 02:00:01
02:00:01 files www
02:10:53 files members
02:12:25 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:25 db smbc_wp
02:12:42 db smbc_members
02:14:45 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-05-28.tar.gz
2459	/mnt/nas-web/backups/members-2026-05-28.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-05-28.sql.gz
820	/mnt/nas-web/backups/smbc_members-2026-05-28.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-05-28.sql.gz
20629	/mnt/nas-web/backups/www-2026-05-28.tar.gz
=== 2026-05-28 backup complete 02:14:48
=== 2026-05-29 start 02:00:01
02:00:01 files www
02:10:58 files members
02:12:32 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:32 db smbc_wp
02:12:52 db smbc_members
02:14:55 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-05-29.tar.gz
2463	/mnt/nas-web/backups/members-2026-05-29.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-05-29.sql.gz
821	/mnt/nas-web/backups/smbc_members-2026-05-29.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-05-29.sql.gz
20638	/mnt/nas-web/backups/www-2026-05-29.tar.gz
=== 2026-05-29 backup complete 02:14:58
=== 2026-05-30 start 02:00:01
02:00:01 files www
02:10:57 files members
02:12:24 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:24 db smbc_wp
02:12:41 db smbc_members
02:14:43 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-05-30.tar.gz
2466	/mnt/nas-web/backups/members-2026-05-30.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-05-30.sql.gz
822	/mnt/nas-web/backups/smbc_members-2026-05-30.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-05-30.sql.gz
20653	/mnt/nas-web/backups/www-2026-05-30.tar.gz
=== 2026-05-30 backup complete 02:14:46
=== 2026-05-31 start 02:00:01
02:00:01 files www
02:10:47 files members
02:12:23 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:23 db smbc_wp
02:12:40 db smbc_members
02:14:41 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-05-31.tar.gz
2465	/mnt/nas-web/backups/members-2026-05-31.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-05-31.sql.gz
823	/mnt/nas-web/backups/smbc_members-2026-05-31.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-05-31.sql.gz
20649	/mnt/nas-web/backups/www-2026-05-31.tar.gz
=== 2026-05-31 backup complete 02:14:44
=== 2026-06-01 start 02:00:01
02:00:01 files www
02:11:12 files members
02:12:48 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:48 db smbc_wp
02:13:09 db smbc_members
02:15:08 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-06-01.tar.gz
2470	/mnt/nas-web/backups/members-2026-06-01.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-06-01.sql.gz
824	/mnt/nas-web/backups/smbc_members-2026-06-01.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-06-01.sql.gz
20657	/mnt/nas-web/backups/www-2026-06-01.tar.gz
=== 2026-06-01 backup complete 02:15:11
=== 2026-06-02 start 02:00:01
02:00:01 files www
02:10:45 files members
02:12:19 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:19 db smbc_wp
02:12:36 db smbc_members
02:14:39 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-06-02.tar.gz
2473	/mnt/nas-web/backups/members-2026-06-02.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-06-02.sql.gz
825	/mnt/nas-web/backups/smbc_members-2026-06-02.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-06-02.sql.gz
20665	/mnt/nas-web/backups/www-2026-06-02.tar.gz
=== 2026-06-02 backup complete 02:14:42
=== 2026-06-03 start 02:00:01
02:00:01 files www
tar: www/wp-content/cache: file changed as we read it
02:10:50 files members
02:12:25 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:25 db smbc_wp
02:12:45 db smbc_members
02:14:52 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-06-03.tar.gz
2474	/mnt/nas-web/backups/members-2026-06-03.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-06-03.sql.gz
826	/mnt/nas-web/backups/smbc_members-2026-06-03.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-06-03.sql.gz
20679	/mnt/nas-web/backups/www-2026-06-03.tar.gz
=== 2026-06-03 backup complete 02:14:55
=== 2026-06-04 start 02:00:01
02:00:01 files www
02:10:59 files members
02:12:33 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:33 db smbc_wp
02:12:52 db smbc_members
02:14:54 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-06-04.tar.gz
2473	/mnt/nas-web/backups/members-2026-06-04.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-06-04.sql.gz
827	/mnt/nas-web/backups/smbc_members-2026-06-04.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-06-04.sql.gz
20676	/mnt/nas-web/backups/www-2026-06-04.tar.gz
=== 2026-06-04 backup complete 02:14:57
=== 2026-06-05 start 02:00:01
02:00:01 files www
02:10:47 files members
02:12:21 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:21 db smbc_wp
02:12:40 db smbc_members
02:14:47 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-06-05.tar.gz
2476	/mnt/nas-web/backups/members-2026-06-05.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-06-05.sql.gz
828	/mnt/nas-web/backups/smbc_members-2026-06-05.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-06-05.sql.gz
20692	/mnt/nas-web/backups/www-2026-06-05.tar.gz
=== 2026-06-05 backup complete 02:14:50
=== 2026-06-06 start 02:00:01
02:00:01 files www
02:11:13 files members
02:12:48 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:48 db smbc_wp
02:13:06 db smbc_members
02:15:06 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-06-06.tar.gz
2477	/mnt/nas-web/backups/members-2026-06-06.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-06-06.sql.gz
829	/mnt/nas-web/backups/smbc_members-2026-06-06.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-06-06.sql.gz
20694	/mnt/nas-web/backups/www-2026-06-06.tar.gz
=== 2026-06-06 backup complete 02:15:09
=== 2026-06-07 start 02:00:01
02:00:01 files www
02:10:59 files members
02:12:33 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:33 db smbc_wp
02:12:50 db smbc_members
02:14:54 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-06-07.tar.gz
2483	/mnt/nas-web/backups/members-2026-06-07.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-06-07.sql.gz
830	/mnt/nas-web/backups/smbc_members-2026-06-07.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-06-07.sql.gz
20706	/mnt/nas-web/backups/www-2026-06-07.tar.gz
=== 2026-06-07 backup complete 02:14:57
=== 2026-06-08 start 02:00:01
02:00:01 files www
02:10:55 files members
02:12:26 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:26 db smbc_wp
02:12:44 db smbc_members
02:14:40 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-06-08.tar.gz
2482	/mnt/nas-web/backups/members-2026-06-08.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-06-08.sql.gz
831	/mnt/nas-web/backups/smbc_members-2026-06-08.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-06-08.sql.gz
20705	/mnt/nas-web/backups/www-2026-06-08.tar.gz
=== 2026-06-08 backup complete 02:14:43
=== 2026-06-09 start 02:00:01
02:00:01 files www
02:10:55 files members
02:12:25 files fair2021
tar: fair2021: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
02:12:25 db smbc_wp
02:12:42 db smbc_members
02:14:44 db smbc_fair2021
mysqldump: Got error: 1049: "Unknown database 'smbc_fair2021'" when selecting the database
1	/mnt/nas-web/backups/fair2021-2026-06-09.tar.gz
2484	/mnt/nas-web/backups/members-2026-06-09.tar.gz
1	/mnt/nas-web/backups/smbc_fair2021-2026-06-09.sql.gz
832	/mnt/nas-web/backups/smbc_members-2026-06-09.sql.gz
118	/mnt/nas-web/backups/smbc_wp-2026-06-09.sql.gz
20713	/mnt/nas-web/backups/www-2026-06-09.tar.gz
=== 2026-06-09 backup complete 02:14:47
```

## nightly-backup.sh

[Open the file](inputs/nightly-backup.sh) · shell script, 1 KB

```
#!/bin/bash
# nightly backup - web01
# T. Bergstrom  3/2022
#  8/2022 TB  added members
#  9/2023 TB  NAS path changed, was /mnt/nas/web
DEST=/mnt/nas-web/backups
D=$(date +%F)
DBPW='xxxxxxxx'     # blanked in this copy

echo "=== $D start $(date +%T)"

cd /srv/www
for S in www members fair2021; do
  echo "$(date +%T) files $S"
  tar czf $DEST/$S-$D.tar.gz $S
done

for DB in smbc_wp smbc_members smbc_fair2021; do
  echo "$(date +%T) db $DB"
  mysqldump -u root -p"$DBPW" $DB | gzip > $DEST/$DB-$D.sql.gz
done

# TODO nginx conf + certs

find $DEST -name '*.gz' -mtime +14 -delete

du -m $DEST/*-$D.*
echo "=== $D backup complete $(date +%T)"
```

## web-app-register.xlsx

[Open the file](inputs/web-app-register.xlsx) · Excel workbook, 7 KB

**Sheet: Web apps**

| Seven Mountains Breeders Cooperative: web app register |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kept by Isabella Crawford. Last reviewed 5 June 2026 with Sandra. |   |   |   |   |   |   |   |   |   |   |   |
| App | Address | What it is for | Status | Live since | Business owner | Built with | Code on web01 | Database | Other files it keeps | No need to keep (can be rebuilt or is junk) | Notes |
| www | www.sevenmtnbreeders.coop | Public website: news, staff, depots, events | Live | 2019-04 | Tamika Marshall | WordPress, PHP 8.3 | /srv/www/www | MariaDB smbc\_wp | wp-content/uploads | wp-content/cache; wp-content/updraft (zips from an old backup plugin, last one 2022) | Plugin is gone. Tamika is fine with the zips going. |
| members | members.sevenmtnbreeders.coop | Member portal: herd reports, registrations, tank logs | Live | 2022-08 | William Watkins | Laravel, PHP 8.3 | /srv/www/members | MariaDB smbc\_members | /srv/data/members-files | node\_modules; storage/framework; storage/logs | Files moved out of the code folder to /srv/data in Nov 2023. |
| orders | orders.sevenmtnbreeders.coop | Semen, nitrogen and supply orders | Live | 2024-02 | Peggy Scott | Laravel, PHP 8.3 | /srv/www/orders | MariaDB smbc\_orders | storage/app/invoices; public/product-images | storage/framework; storage/logs | About 60 orders on a weekday, 6 am to 8 pm, a few overnight. |
| sires | sires.sevenmtnbreeders.coop | Sire directory: photos, proofs, pedigrees | Live | 2025-03 | Tariq Bergstrom | Django, gunicorn | /srv/apps/sires | PostgreSQL sires | /srv/media/sires | venv (requirements.txt is in the code); /srv/media/sires/\_thumbs (made again on first view) | Originals come off the photographer's cards, so ours is the only copy. |
| callin | callin.sevenmtnbreeders.coop | Technician call-in board: heat calls, routes, voicemail | Live | 2026-01 | Vincent Carpenter | Flask, gunicorn | /srv/apps/callin | SQLite, data/callin.sqlite3 | data/voicemail | venv (requirements.txt is in the code) | In use around the clock, busiest 4:45 to 8 am. |
| staging | staging.sevenmtnbreeders.coop | Test copy of www | In use | 2023-05 | Tamika Marshall | WordPress, PHP 8.3 | /srv/www/staging | none of its own (reads smbc\_wp) |   | All of it. Copied fresh from www whenever we need it. |   |
| redirects | smbcgenetics.com | Old domain, forwards to www | Live | 2019-04 | Tamika Marshall | nginx only | none | none |   |   |   |
| fair2021 | fair.sevenmtnbreeders.coop | Virtual open barn and fair entries | Retired 2023-10 | 2021-07 | Tamika Marshall | PHP | removed | dropped |   |   | Final copy burned to disc, in the IT cabinet. |
| jobs | jobs.sevenmtnbreeders.coop | Job postings | Retired 2022-01 | 2019-09 | Dana Owens | WordPress | removed | dropped |   |   | Postings are a page on www now. |

## web01-cron.txt

[Open the file](inputs/web01-cron.txt) · text, 1 KB

```
root@web01:~# crontab -l
# m h dom mon dow command
0 2 * * *    /usr/local/bin/nightly-backup.sh >> /var/log/nightly-backup.log 2>&1
0 3 * * 0    mysqlcheck --defaults-extra-file=/root/.my.cnf --optimize smbc_members > /dev/null
15 6 * * 1   /usr/local/bin/disk-report.sh

root@web01:~# crontab -u www-data -l
* * * * *    php /srv/www/members/artisan schedule:run > /dev/null 2>&1
*/5 * * * *  php /srv/www/www/wp-cron.php > /dev/null 2>&1
30 1 * * *   php /srv/www/orders/artisan orders:export-accounting   # about 10 min, Dana's file for finance

root@web01:~# crontab -u sires -l
MAILTO=webalerts@sevenmtnbreeders.coop
30 3 * * *   cd /srv/apps/sires && venv/bin/python manage.py sync_photos   # 5-10 min, writes to /srv/media/sires

root@web01:~# crontab -u callin -l
no crontab for callin

root@web01:~# ls /etc/cron.d
certbot  e2scrub_all  php  sysstat
```

## web01-survey-2026-06-08.txt

[Open the file](inputs/web01-survey-2026-06-08.txt) · text, 5 KB

```
web01 survey for the backup rework
taken Mon 8 June 2026, about 10:40 am, E. Valdez

root@web01:~# hostnamectl | egrep 'hostname|System|Kernel'
 Static hostname: web01
Operating System: Ubuntu 24.04.2 LTS
          Kernel: Linux 6.8.0-60-generic

root@web01:~# df -h / /srv /mnt/nas-web
Filesystem                                   Size  Used Avail Use% Mounted on
/dev/sda2                                     78G   33G   42G  45% /
/dev/sdb1                                    245G   83G  150G  36% /srv
nas01:/volume1/web                           2.0T  353G  1.7T  18% /mnt/nas-web

root@web01:~# grep nas-web /etc/fstab
nas01:/volume1/web  /mnt/nas-web  nfs  rw,hard,vers=4.1,_netdev,nofail  0 0

root@web01:~# du -m  (trimmed to the directories that matter)
9874	/srv/www/www/wp-content/uploads
1922	/srv/www/www/wp-content/cache
8913	/srv/www/www/wp-content/updraft
612	/srv/www/www/wp-content/plugins
148	/srv/www/www/wp-content/themes
21472	/srv/www/www/wp-content
21565	/srv/www/www
874	/srv/www/members/node_modules
286	/srv/www/members/vendor
1088	/srv/www/members/storage/logs
604	/srv/www/members/storage/framework
12	/srv/www/members/storage/app
96	/srv/www/members/public
3001	/srv/www/members
241	/srv/www/orders/vendor
702	/srv/www/orders/storage/logs
88	/srv/www/orders/storage/framework
531	/srv/www/orders/storage/app/invoices
164	/srv/www/orders/public/product-images
57	/srv/www/orders/public/build
1812	/srv/www/orders
19873	/srv/www/staging
11902	/srv/data/members-files/herd-reports
2214	/srv/data/members-files/registrations
452	/srv/data/members-files/tank-logs
14568	/srv/data/members-files
684	/srv/apps/sires/venv
122	/srv/apps/sires/static
869	/srv/apps/sires
11436	/srv/media/sires/originals
6738	/srv/media/sires/_thumbs
388	/srv/media/sires/pedigrees
18562	/srv/media/sires
171	/srv/apps/callin/venv
1604	/srv/apps/callin/data/voicemail
96	/srv/apps/callin/data/callin.sqlite3
1881	/srv/apps/callin

root@web01:~# ls -l /srv/apps/callin/data
drwxr-x--- 2 callin callin    118784 Jun  8 10:31 voicemail
-rw-r----- 1 callin callin 100667392 Jun  8 10:38 callin.sqlite3
-rw-r----- 1 callin callin     32768 Jun  8 10:40 callin.sqlite3-shm
-rw-r----- 1 callin callin   2093312 Jun  8 10:40 callin.sqlite3-wal

root@web01:~# mariadb --defaults-extra-file=/root/.my.cnf   (10.11.11-MariaDB)
MariaDB> -- size in MB, data plus index, and number of tables
+---------------+--------+--------+--------+
| database      | mb     | tables | engine |
+---------------+--------+--------+--------+
| smbc_members  |   6184 |     88 | InnoDB |
| smbc_orders   |   1127 |     41 | InnoDB |
| smbc_wp       |    902 |     63 | InnoDB |
+---------------+--------+--------+--------+
MariaDB> -- stored objects
smbc_members    3 triggers, 2 procedures, 1 event
smbc_orders     1 trigger
smbc_wp         none
MariaDB> SELECT user, host FROM mysql.user;
backup@localhost  mariadb.sys@localhost  members@localhost  mysql@localhost
orders@localhost  root@localhost  wp@localhost
MariaDB> SHOW GRANTS FOR backup@localhost;      <- new, made for this job
GRANT SELECT, RELOAD, PROCESS, LOCK TABLES, SHOW VIEW, EVENT, TRIGGER ON *.* TO `backup`@`localhost`
MariaDB> SHOW VARIABLES LIKE 'log_bin';
log_bin  OFF

root@web01:~# ls -l /etc/mysql/backup.cnf       <- [client] user and password for the above
-rw------- 1 root root 58 Jun  8 10:12 /etc/mysql/backup.cnf

root@web01:~# sudo -u postgres psql -l   (PostgreSQL 16.9, peer login as postgres)
 sires      | sires_app | UTF8 | 1418 MB     extensions: plpgsql, pg_trgm
 postgres, template0, template1
 roles: postgres, sires_app, sires_ro

test dumps, gzip -6
 smbc_wp         118 MB     18 s
 smbc_members    831 MB    121 s
 smbc_orders     152 MB     22 s
 sires           239 MB     35 s   (pg_dump -Fc)

root@web01:~# what it takes to run the sites, outside /srv (all of it together is under 10 MB)
 /etc/nginx/                        vhosts are in sites-enabled
 /etc/php/8.3/                      fpm pools: www, members, orders
 /etc/letsencrypt/
 /etc/mysql/  /etc/postgresql/16/
 /etc/smbc/                         sires.env  callin.env
 /etc/systemd/system/               sires.service  callin.service  members-queue.service
 /etc/cron.d/  /var/spool/cron/crontabs/
 /etc/logrotate.d/smbc
 /etc/msmtprc
 /usr/local/bin/                    nightly-backup.sh  disk-report.sh  wp (wp-cli)

services     nginx  php8.3-fpm  mariadb  postgresql  sires  callin  members-queue
file owners  www-data:www-data   /srv/www/*  /srv/data/members-files
             sires:sires         /srv/apps/sires  /srv/media/sires
             callin:callin       /srv/apps/callin
installed    rsync 3.2.7, openssh-client, sqlite3 3.45.1, gzip, pigz, zstd, bsd-mailx (through msmtp, tested OK)
not there    restic, borg
```
