# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ITW-PRC-031\_Project\_Sites\_Web\_Node\_Build\_v1.0.docx

[Open the file](output/ITW-PRC-031_Project_Sites_Web_Node_Build_v1.0.docx) · Word document, 65 KB

| **Document no.**     | ITW-PRC-031                                                                                                                                   |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **Version / status** | 1.0 For approval                                                                                                                              |
| **Applies to**       | stgweb02, pubweb08, pubweb09 (all .dmz.corlearwhitlock.com). Section 7 also covers pubweb07, which is already live on the same configuration. |
| **Prepared by**      | Margaret Santos                                                                                                                               |
| **Reviewed by**      | Denise Jenkins                                                                                                                                |
| **Approved by**      | Nicholas Wallace                                                                                                                              |
| **Effective date**   | On approval                                                                                                                                   |

#### 1 Purpose and scope

This takes one of the three new web nodes from the bare VM Infrastructure handed over to live behind the load balancer. It is written for evening operations: you need to know Linux, but not nginx, PHP-FPM or the project sites.

**What you are building.** The project sites are one WordPress network: a main site plus one sub-site per project, all from the same code and database. A visitor’s request passes through these parts:

| **Part**           | **What it does**                                                                                                                                  |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| Load balancer (LB) | Run by Network. Holds the public certificate, picks a node, and connects to it on port 443. It checks every node’s /healthz page every 5 seconds. |
| nginx              | The web server on the node. Serves images and style sheets itself and hands PHP pages to PHP-FPM.                                                 |
| PHP-FPM            | Runs the WordPress code in a fixed number of worker processes.                                                                                    |
| WordPress code     | A numbered release on the node’s own disk, under /srv/projects.                                                                                   |
| Uploads share      | Pictures and documents, on an NFS share that every node in the environment mounts. On pubweb08 and pubweb09 it is the live production share.      |
| Database           | MySQL, off the node. Each environment has its own.                                                                                                |

**Not covered:** creating the VM, DNS, the LB pools, the public certificate, the content of the sites, and rolling a new code release out to the live pool. pubweb01, 02, 05 and 06 run older software and are nothing to do with this procedure.

**Source.** The settings are the ones running on pubweb07, captured on December 8, 2026. Only the values in section 3 differ from host to host.

**Coming back later to change something?** Go to section 7. It says where everything lives and which settings have to change together.

#### 2 Before you start

##### 2.1 Plan on two evenings

The node’s certificate comes back the next business day, so the work splits in two. Allow about 2½ hours for each evening. The first pubweb07 build took roughly 2¼ hours up to the certificate wait and 1¾ hours after it, detours included.

| **Host** | **Builder**    | **Evening 1: 4.1 to 4.8** | **Evening 2: 4.9 to 4.13** | **Go-live change** |
|----------|----------------|---------------------------|----------------------------|--------------------|
| stgweb02 | Jesse George   | Mon, January 4, 2027      | Tue, January 5, 2027       | CHG0093655         |
| pubweb08 | Jessica Turner | Wed, January 6, 2027      | Thu, January 7, 2027       | CHG0093656         |
| pubweb09 | Jessica Turner | Mon, January 11, 2027     | Tue, January 12, 2027      | CHG0093657         |

- **Evening 1:** send the certificate request (4.2) as early in the shift as you can. Everything in evening 2 waits for it.

- **Evening 2:** Network Operations is staffed until 11 pm on weekdays. Ask for the node to be enabled by 10 pm, so there is an hour of cover if it has to come out again. If you will miss that, stop at the end of 4.12 and go live another evening. If the certificate has not come back, see 4.14.

##### 2.2 What has to be in place

Status is as of December 10, 2026. If an item marked **Open** is still open on the day, do not start the host it affects. The one exception is the staging mail clearance, which holds back only steps [*44*](#step_cr) and [*45*](#step_ct).

| **What**                                                                 | **Host**           | **Reference** | **Status**                                                       |
|--------------------------------------------------------------------------|--------------------|---------------|------------------------------------------------------------------|
| VM from the RHEL 9.6 web image, 60 GB /srv                               | All                | REQ0419207    | Done                                                             |
| DNS for the node name                                                    | All                | REQ0419208    | Done                                                             |
| SSH and sudo for both builders                                           | All                | REQ0419255    | Done                                                             |
| Certificate (PKI) portal requester role for both builders                | All                | REQ0419257    | Done                                                             |
| LB pool member, added Disabled                                           | All                | REQ0419240    | Done                                                             |
| Node IP on the production uploads export                                 | pubweb08, pubweb09 | REQ0419231    | Done                                                             |
| Node IP on the staging uploads export                                    | stgweb02           | REQ0419232    | **Open**, due December 16                                        |
| Read access to the vault safes for both builders                         | All                | REQ0419256    | **Open**, due December 17                                        |
| Live code release noted in the change record                             | stgweb02, pubweb08 | Change in 2.1 | Web Platforms, before evening 1 and again, dated, on go-live day |
| Web Platforms confirms staging may send mail, including the cron backlog | stgweb02           | CHG0093655    | **Open**. Holds steps [*44*](#step_cr) and [*45*](#step_ct) only |
| Go-live change approved                                                  | All                | Change in 2.1 | Scheduled                                                        |
| Database access, mail relay                                              | All                | None needed   | Both already admit the whole node subnet                         |

##### 2.3 Who to ask about the parts we do not run

| **Problem with**                           | **Ask**                                                                                                           |
|--------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| LB pool, node not green, enable or disable | Network Operations queue, or x4470 until 11 pm on weekdays. If users are being hurt outside those hours, see 6.2. |
| Uploads share                              | Storage (P. Weaver)                                                                                               |
| Vault or certificate portal access         | Security                                                                                                          |
| Certificate not back on evening 2          | Web Platforms, through the change record. See 4.14.                                                               |
| The VM, SSH or sudo                        | Infrastructure                                                                                                    |

##### 2.4 How to use this document

- **Open it in Word, not as a PDF.** Copying from a PDF loses the indents in the configuration files.

- **Names in angle brackets**, such as \<NODE\>, stand for a value in your host’s column in section 3. Replace them, brackets included, before you press Enter. Miss one and the shell normally answers “No such file or directory” or “syntax error” and does nothing.

- The configuration files in Appendix A are already filled in for each host. Paste them as they are.

- If you do not get the result in the right-hand column, stop and look in 4.14.

- Leave SELinux in Enforcing mode. Every problem it causes in this build has a proper fix in 4.14.

#### 3 Host values

Use one column only. Staging and production differ in more than the name.

| **Value**                       | **stgweb02**                                                    | **pubweb08**                                                    | **pubweb09**                                                    |
|---------------------------------|-----------------------------------------------------------------|-----------------------------------------------------------------|-----------------------------------------------------------------|
| \<NODE\>                        | stgweb02                                                        | pubweb08                                                        | pubweb09                                                        |
| Full name                       | stgweb02.dmz.corlearwhitlock.com                                | pubweb08.dmz.corlearwhitlock.com                                | pubweb09.dmz.corlearwhitlock.com                                |
| \<NODE_IP\>                     | 10.48.28.22                                                     | 10.48.20.38                                                     | 10.48.20.39                                                     |
| Environment                     | **Staging**                                                     | **Production**                                                  | **Production**                                                  |
| vCPU / RAM                      | 2 / 8 GB                                                        | 4 / 16 GB                                                       | 4 / 16 GB                                                       |
| \<PUBLIC_NAME\>                 | projects-stg.corlearwhitlock.com                                | projects.corlearwhitlock.com                                    | projects.corlearwhitlock.com                                    |
| \<RELEASE\>                     | 2026.11.2 as of December 10. Confirm at step [*17*](#step_rel). | 2026.11.2 as of December 10. Confirm at step [*17*](#step_rel). | 2026.11.2 as of December 10. Confirm at step [*17*](#step_rel). |
| \<WORKERS\>                     | 24                                                              | 60                                                              | 60                                                              |
| Runs WordPress cron             | **Yes** (do 4.11)                                               | **No** (skip 4.11)                                              | **No** (skip 4.11)                                              |
| \<LB_RANGE\>                    | 10.48.24.0/28                                                   | 10.48.16.0/28                                                   | 10.48.16.0/28                                                   |
| \<LB_POOL\>                     | pool_projects_stg                                               | pool_projects_prd                                               | pool_projects_prd                                               |
| \<NFS_EXPORT\>                  | nas-web-stg.corp.corlearwhitlock.com:/projects_stg/uploads      | nas-web-prd.corp.corlearwhitlock.com:/projects_prd/uploads      | nas-web-prd.corp.corlearwhitlock.com:/projects_prd/uploads      |
| \<VAULT_SAFE\>                  | WEB-PUBWEB-STG                                                  | WEB-PUBWEB-PRD                                                  | WEB-PUBWEB-PRD                                                  |
| \<VAULT_ITEM\>                  | wp-config-stg                                                   | wp-config-prd                                                   | wp-config-prd                                                   |
| \<CHG\>                         | CHG0093655                                                      | CHG0093656                                                      | CHG0093657                                                      |
| nginx site file                 | [*A.2*](#a.2-etcnginxconf.dprojects.conf-stgweb02)              | [*A.3*](#a.3-etcnginxconf.dprojects.conf-pubweb08)              | [*A.4*](#a.4-etcnginxconf.dprojects.conf-pubweb09)              |
| PHP-FPM pool file               | [*A.6*](#a.6-etcphp-fpm.dprojects.conf-stgweb02)                | [*A.7*](#a.7-etcphp-fpm.dprojects.conf-pubweb08-pubweb09)       | [*A.7*](#a.7-etcphp-fpm.dprojects.conf-pubweb08-pubweb09)       |
| /etc/fstab line                 | [*A.12*](#a.12-etcfstab-added-line-stgweb02)                    | [*A.13*](#a.13-etcfstab-added-line-pubweb08-pubweb09)           | [*A.13*](#a.13-etcfstab-added-line-pubweb08-pubweb09)           |
| Database (set in wp-config.php) | mysql-projects-stg.corp.corlearwhitlock.com:3306                | mysql-projects-prd.corp.corlearwhitlock.com:3306                | mysql-projects-prd.corp.corlearwhitlock.com:3306                |

#### 4 Procedure

Evening 1 is 4.1 to 4.8. Evening 2 is 4.9 to 4.13.

##### 4.1 Check and update the VM

[TABLE]

##### 4.2 Request the node certificate

Only the LB sees this certificate. The public one lives on the LB and belongs to Network.

[TABLE]

##### 4.3 Install the software

[TABLE]

##### 4.4 Set SELinux permissions

SELinux stops web processes from using the network or NFS until told otherwise. Setting this now avoids failures later that look like something else.

[TABLE]

##### 4.5 Mount the uploads share

**On pubweb08 and pubweb09 this share is live.** Never run chown, chmod, restorecon or rm on anything under /srv/projects/shared/uploads.

[TABLE]

##### 4.6 Install the site code

[TABLE]

##### 4.7 Configure PHP-FPM

Appendix A starts with how to paste a file in.

[TABLE]

##### 4.8 Configure nginx

[TABLE]

**End of evening 1.** nginx cannot be tested or started until the certificate is in, so leave both services off. The node is safe to leave like this.

##### 4.9 Install the certificate

[TABLE]

##### 4.10 Start and test

These tests run on the node itself. The LB is not involved yet and no user can reach it.

[TABLE]

##### 4.11 Scheduled jobs: stgweb02 only

**On pubweb08 and pubweb09, skip to step [*46*](#step_fw).** WordPress cron sends the mailings and publishes scheduled posts. Exactly one node per environment runs it, or every mailing goes out twice. In production that is pubweb07.

[TABLE]

##### 4.12 Open the firewall and reboot

[TABLE]

##### 4.13 Go live

[TABLE]

##### 4.14 If you do not see the expected result

If this table does not solve it, leave the node Disabled, follow section 6, and put what you saw in the change record for Web Platforms.

[TABLE]

#### 5 Acceptance checks

Run 1 to 14 after the reboot in step [*47*](#step_rb), and 15 to 17 at go-live. On stgweb02 only, run 18 and 19 straight after go-live: they test two things users depend on. Fill in one copy per host and attach it to the change record.

| Host     |     | Change |     |
|----------|-----|--------|-----|
| Built by |     | Date   |     |

[TABLE]

#### 6 Backing out

##### 6.1 Before go-live

The pool member is Disabled, so no user reaches the node and you can stop after any step. Pick up later at the step you reached. If you stop for longer than overnight:

- Leave the pool member Disabled, note the last finished step in \<CHG\>, and ask for the change to be rescheduled.

- stgweb02: if the timer is already on, turn it off with sudo systemctl disable --now projects-cron.timer.

- To switch the node off: sudo systemctl disable --now nginx php-fpm.

**Never clear out /srv/projects while the share is mounted.** rm -rf carries on into the share and can delete the live uploads. Run sudo umount /srv/projects/shared/uploads first and check that findmnt -t nfs4 shows nothing.

##### 6.2 After go-live

1\. **Get it out of the pool first.** Ticket to the Network Operations queue with the hostname and \<LB_POOL\>: “please disable”. If users are being affected, call x4470.

2\. Wait about 5 minutes for connections to drain. sudo tail -f /var/log/nginx/projects-access.log should go quiet.

3\. Only then stop, change or reboot anything on the node. The one exception is the emergency stop below.

4\. Record it in \<CHG\>. To come back, repeat section 5 and then 4.13.

In production the other nodes carry on without it. stgweb02 is the only staging node, so taking it out takes staging down. After 11 pm and at weekends a ticket waits until Network is next staffed.

**Emergency stop.** If a production node is hurting users and Network is not staffed, do not wait for the ticket. Stop nginx on that node. Do it on one node only, and only while another production node is in service, or the sites go down:

sudo systemctl disable --now nginx

The LB stops using the node in about 16 seconds. Requests in progress are cut off. disable keeps nginx off if the node reboots.

Then send the ticket in 1 and note the time in \<CHG\>. Leave nginx off until Network confirms the member is Disabled, because the LB uses an enabled node again as soon as it looks healthy. To come back, run sudo systemctl enable --now nginx, then follow 4.

#### 7 Reference

For whoever changes these nodes later. Every node in an environment must carry the same configuration, so make any change on all of them, and update Appendix A and the revision history here.

##### 7.1 The nodes

| **Host** | **IP**      | **Environment** | **Workers** | **Cron** | **Notes**                                                                                                                                                                           |
|----------|-------------|-----------------|-------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| pubweb07 | 10.48.20.37 | Production      | 60          | **Yes**  | Live December 3, 2026 (CHG0093317). Certificate expires December 3, 2027. Site file: [*A.3*](#a.3-etcnginxconf.dprojects.conf-pubweb08) with pubweb07 in the two certificate lines. |
| pubweb08 | 10.48.20.38 | Production      | 60          | No       | Certificate expiry: see check 14 in its change record                                                                                                                               |
| pubweb09 | 10.48.20.39 | Production      | 60          | No       | As above                                                                                                                                                                            |
| stgweb02 | 10.48.28.22 | Staging         | 24          | **Yes**  | Only staging node. Replaced stgweb01. Cron starts once staging mail is cleared (step [*44*](#step_cr)).                                                                             |

##### 7.2 Where things live

[TABLE]

##### 7.3 Changing something

Try it on stgweb02 first. Then do production one node at a time. Anything that restarts a service or reboots: take the node out of the pool first (6.2). A reload is quick, but a PHP-FPM reload can cut off requests in progress, such as a long upload, so drain for that too or pick a quiet time.

Test before applying: sudo nginx -t or sudo php-fpm -t. Apply with sudo systemctl reload nginx or sudo systemctl reload php-fpm. Finish with steps [*38*](#step_hz) to [*41*](#step_img).

[TABLE]

##### 7.4 After routine patching

sudo dnf -y update stays within RHEL 9.6, nginx 1.26 and PHP 8.3 because the release and module streams are fixed (steps [*2*](#step_pin) and [*7*](#step_mod)). Drain the node, update, reboot, then:

- Check for replacement files: sudo find /etc/nginx /etc/php-fpm.d /etc/php.d -name '\*.rpmnew'. Ours stay in use. Read any new one for changes we need.

- Check /etc/php-fpm.d/www.conf is still the one-line stub.

- Run checks 1 to 14 in section 5, then ask Network to confirm green and enable the node.

#### Appendix A Configuration files

**To paste a file in:** open it with sudo vi and the path. If it already has text in it, type :%d and Enter to clear it, **except in /etc/fstab**. Type :set paste and Enter, then i. Paste. Press Esc, type :wq and Enter. Copy only the shaded lines. Files made this way come out as root:root 644. Where the mode is different, the step sets it.

**/etc/fstab is different** ([*A.12*](#a.12-etcfstab-added-line-stgweb02), [*A.13*](#a.13-etcfstab-added-line-pubweb08-pubweb09)). Never clear it: it holds the system’s own mounts, and the VM may not start without them. Type :set paste and Enter, then G and o to open a new last line. Paste the one line. Press Esc, type :wq and Enter.

##### A.1 /etc/nginx/nginx.conf

All three hosts. Owner root:root, mode 644. Step [*29*](#step_ngm).

\# pubweb nodes - stock RHEL nginx.conf minus the default port 80 server block

user nginx;

worker_processes auto;

error_log /var/log/nginx/error.log notice;

pid /run/nginx.pid;

include /usr/share/nginx/modules/\*.conf;

events {

worker_connections 2048;

}

http {

log_format main '\$remote_addr - \$remote_user \[\$time_local\] "\$request" '

'\$status \$body_bytes_sent "\$http_referer" '

'"\$http_user_agent" "\$http_x_forwarded_for"';

access_log /var/log/nginx/access.log main;

sendfile on;

tcp_nopush on;

keepalive_timeout 65;

types_hash_max_size 4096;

server_tokens off;

gzip on;

gzip_proxied any;

gzip_types text/css application/javascript application/json image/svg+xml;

include /etc/nginx/mime.types;

default_type application/octet-stream;

include /etc/nginx/conf.d/\*.conf;

}

##### A.2 /etc/nginx/conf.d/projects.conf: stgweb02

stgweb02 only. Owner root:root, mode 644. Step [*30*](#step_ngs).

\# projects-stg.corlearwhitlock.com - WordPress network (subdomains)

\# LB terminates public TLS and re-encrypts to us on 443. Nothing listens on 80.

server {

listen 443 ssl default_server;

server_name projects-stg.corlearwhitlock.com \*.projects-stg.corlearwhitlock.com;

ssl_certificate /etc/pki/tls/certs/stgweb02.pem;

ssl_certificate_key /etc/pki/tls/private/stgweb02.key;

ssl_protocols TLSv1.2 TLSv1.3;

root /srv/projects/current;

index index.php;

\# client address from the LB

set_real_ip_from 10.48.24.0/28;

real_ip_header X-Forwarded-For;

\# keep in step with post_max_size in /etc/php.d/90-projects.ini

client_max_body_size 136m;

access_log /var/log/nginx/projects-access.log main;

error_log /var/log/nginx/projects-error.log warn;

\# LB monitor. Answered by php-fpm, so it goes red if fpm is down too

location = /healthz {

access_log off;

include fastcgi_params;

fastcgi_param SCRIPT_FILENAME \$fastcgi_script_name;

fastcgi_pass unix:/run/php-fpm/projects.sock;

}

location = /xmlrpc.php { deny all; }

location ~ /\\ { deny all; }

location ~\* ^/wp-content/uploads/.\*\\php\$ { deny all; }

location / {

try_files \$uri \$uri/ /index.php?\$args;

}

location ~\* \\(css\|js\|png\|jpe?g\|gif\|svg\|webp\|woff2?)\$ {

expires 7d;

try_files \$uri =404;

}

location ~ \\php\$ {

try_files \$uri =404;

include fastcgi_params;

fastcgi_param SCRIPT_FILENAME \$realpath_root\$fastcgi_script_name;

fastcgi_param DOCUMENT_ROOT \$realpath_root;

fastcgi_read_timeout 120s;

fastcgi_pass unix:/run/php-fpm/projects.sock;

}

}

##### A.3 /etc/nginx/conf.d/projects.conf: pubweb08

pubweb08 only. Owner root:root, mode 644. Step [*30*](#step_ngs).

\# projects.corlearwhitlock.com - WordPress network (subdomains)

\# LB terminates public TLS and re-encrypts to us on 443. Nothing listens on 80.

server {

listen 443 ssl default_server;

server_name projects.corlearwhitlock.com \*.projects.corlearwhitlock.com;

ssl_certificate /etc/pki/tls/certs/pubweb08.pem;

ssl_certificate_key /etc/pki/tls/private/pubweb08.key;

ssl_protocols TLSv1.2 TLSv1.3;

root /srv/projects/current;

index index.php;

\# client address from the LB

set_real_ip_from 10.48.16.0/28;

real_ip_header X-Forwarded-For;

\# keep in step with post_max_size in /etc/php.d/90-projects.ini

client_max_body_size 136m;

access_log /var/log/nginx/projects-access.log main;

error_log /var/log/nginx/projects-error.log warn;

\# LB monitor. Answered by php-fpm, so it goes red if fpm is down too

location = /healthz {

access_log off;

include fastcgi_params;

fastcgi_param SCRIPT_FILENAME \$fastcgi_script_name;

fastcgi_pass unix:/run/php-fpm/projects.sock;

}

location = /xmlrpc.php { deny all; }

location ~ /\\ { deny all; }

location ~\* ^/wp-content/uploads/.\*\\php\$ { deny all; }

location / {

try_files \$uri \$uri/ /index.php?\$args;

}

location ~\* \\(css\|js\|png\|jpe?g\|gif\|svg\|webp\|woff2?)\$ {

expires 7d;

try_files \$uri =404;

}

location ~ \\php\$ {

try_files \$uri =404;

include fastcgi_params;

fastcgi_param SCRIPT_FILENAME \$realpath_root\$fastcgi_script_name;

fastcgi_param DOCUMENT_ROOT \$realpath_root;

fastcgi_read_timeout 120s;

fastcgi_pass unix:/run/php-fpm/projects.sock;

}

}

##### A.4 /etc/nginx/conf.d/projects.conf: pubweb09

pubweb09 only. Owner root:root, mode 644. Step [*30*](#step_ngs).

\# projects.corlearwhitlock.com - WordPress network (subdomains)

\# LB terminates public TLS and re-encrypts to us on 443. Nothing listens on 80.

server {

listen 443 ssl default_server;

server_name projects.corlearwhitlock.com \*.projects.corlearwhitlock.com;

ssl_certificate /etc/pki/tls/certs/pubweb09.pem;

ssl_certificate_key /etc/pki/tls/private/pubweb09.key;

ssl_protocols TLSv1.2 TLSv1.3;

root /srv/projects/current;

index index.php;

\# client address from the LB

set_real_ip_from 10.48.16.0/28;

real_ip_header X-Forwarded-For;

\# keep in step with post_max_size in /etc/php.d/90-projects.ini

client_max_body_size 136m;

access_log /var/log/nginx/projects-access.log main;

error_log /var/log/nginx/projects-error.log warn;

\# LB monitor. Answered by php-fpm, so it goes red if fpm is down too

location = /healthz {

access_log off;

include fastcgi_params;

fastcgi_param SCRIPT_FILENAME \$fastcgi_script_name;

fastcgi_pass unix:/run/php-fpm/projects.sock;

}

location = /xmlrpc.php { deny all; }

location ~ /\\ { deny all; }

location ~\* ^/wp-content/uploads/.\*\\php\$ { deny all; }

location / {

try_files \$uri \$uri/ /index.php?\$args;

}

location ~\* \\(css\|js\|png\|jpe?g\|gif\|svg\|webp\|woff2?)\$ {

expires 7d;

try_files \$uri =404;

}

location ~ \\php\$ {

try_files \$uri =404;

include fastcgi_params;

fastcgi_param SCRIPT_FILENAME \$realpath_root\$fastcgi_script_name;

fastcgi_param DOCUMENT_ROOT \$realpath_root;

fastcgi_read_timeout 120s;

fastcgi_pass unix:/run/php-fpm/projects.sock;

}

}

##### A.5 /etc/php.d/90-projects.ini

All three hosts. Owner root:root, mode 644. Step [*25*](#step_ini).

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

##### A.6 /etc/php-fpm.d/projects.conf: stgweb02

stgweb02 only (8 GB). Owner root:root, mode 644. Step [*26*](#step_fpm).

\[projects\]

user = apache

group = apache

listen = /run/php-fpm/projects.sock

listen.acl_users = apache,nginx

; whole box is ours so static. ~95 MB a worker

; 8 GB node = 24

pm = static

pm.max_children = 24

pm.max_requests = 500

ping.path = /healthz

ping.response = pubweb-ok

slowlog = /var/log/php-fpm/projects-slow.log

request_slowlog_timeout = 10s

php_admin_value\[error_log\] = /var/log/php-fpm/projects-error.log

php_admin_flag\[log_errors\] = on

php_value\[session.save_handler\] = files

php_value\[session.save_path\] = /var/lib/php/session

##### A.7 /etc/php-fpm.d/projects.conf: pubweb08, pubweb09

pubweb08 and pubweb09 (16 GB). Owner root:root, mode 644. Step [*26*](#step_fpm).

\[projects\]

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

php_admin_value\[error_log\] = /var/log/php-fpm/projects-error.log

php_admin_flag\[log_errors\] = on

php_value\[session.save_handler\] = files

php_value\[session.save_path\] = /var/lib/php/session

##### A.8 /etc/php-fpm.d/www.conf

All three hosts. Owner root:root, mode 644. Step [*27*](#step_www).

; not used - pool is in projects.conf. Leave this file here or the rpm puts the stock one back

##### A.9 /usr/local/sbin/projects-cron

stgweb02 only. Owner root:root, mode 755. Step [*42*](#step_cs).

\#!/bin/bash

\# run due WP cron events for every live site in the network

set -u

WP="/usr/local/bin/wp --path=/srv/projects/current"

\$WP site list --field=url --archived=0 --deleted=0 \| while read -r url; do

\$WP cron event run --due-now --url="\$url" --quiet \</dev/null

done

##### A.10 /etc/systemd/system/projects-cron.service

stgweb02 only. Owner root:root, mode 644. Step [*43*](#step_cu).

\[Unit\]

Description=WordPress cron for the project sites network

After=network-online.target remote-fs.target

\[Service\]

Type=oneshot

User=apache

Group=apache

ExecStart=/usr/local/sbin/projects-cron

##### A.11 /etc/systemd/system/projects-cron.timer

stgweb02 only. Owner root:root, mode 644. Step [*43*](#step_cu).

\[Unit\]

Description=Run projects-cron every 5 minutes

\[Timer\]

OnCalendar=\*:0/5

\[Install\]

WantedBy=timers.target

##### A.12 /etc/fstab, added line: stgweb02

stgweb02 only. Owner root:root, mode 644. Step [*14*](#step_fstab). **Add this line at the end. Never clear the file.** One line: it wraps here, but do not break it.

nas-web-stg.corp.corlearwhitlock.com:/projects_stg/uploads /srv/projects/shared/uploads nfs4 rw,hard,vers=4.1,nosuid,nodev,noexec,\_netdev 0 0

##### A.13 /etc/fstab, added line: pubweb08, pubweb09

pubweb08 and pubweb09. Owner root:root, mode 644. Step [*14*](#step_fstab). **Add this line at the end. Never clear the file.** One line: it wraps here, but do not break it.

nas-web-prd.corp.corlearwhitlock.com:/projects_prd/uploads /srv/projects/shared/uploads nfs4 rw,hard,vers=4.1,nosuid,nodev,noexec,\_netdev 0 0

##### A.14 /srv/projects/shared/wp-config.php

All three hosts. Owner root:apache, mode 640. Step [*20*](#step_wpc).

Not reproduced, because it holds credentials. stgweb02: vault safe WEB-PUBWEB-STG, item wp-config-stg. pubweb08 and pubweb09: safe WEB-PUBWEB-PRD, item wp-config-prd.

#### Revision history

| **Version** | **Date**   | **Author**      | **Change**                                              |
|-------------|------------|-----------------|---------------------------------------------------------|
| 1.0         | 12/11/2026 | Margaret Santos | First issue, for approval. Based on the pubweb07 build. |
