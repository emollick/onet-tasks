# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-07\_monitoring\_standard.docx

[Open the file](inputs/IT-07_monitoring_standard.docx) · Word document, 39 KB

#### 1. Tiers

Every server and every site in the inventory carries a tier. A site follows its own tier, even when it shares a server with sites of another tier. All times are Pacific.

|                                | **Tier 1**                              | **Tier 2**                    | **Tier 3**    | **Staging**             |
|--------------------------------|-----------------------------------------|-------------------------------|---------------|-------------------------|
| **Meaning**                    | Depositions or transcript delivery stop | Business is inconvenienced    | Little effect | Not client-facing       |
| **Site check every**           | 1 minute                                | 5 minutes                     | 15 minutes    | No site checks          |
| **Server up/down check every** | 1 minute                                | 5 minutes                     | \-            | 15 minutes              |
| **Other server checks every**  | 5 minutes                               | 5 minutes                     | \-            | 15 minutes              |
| **Alerts go out**              | Any hour, except the maintenance window | 07:00-19:00, Monday to Friday | Office hours  | Never; status page only |
| **How**                        | Email and text                          | Email and text                | Email         | \-                      |
| **Repeated every**             | 30 minutes                              | 2 hours                       | Not repeated  | \-                      |

- Office hours are 08:00-17:30, Monday to Friday. Company holidays are outside both office hours and the Tier 2 hours.

- Maintenance window: Sunday 02:00-04:00. Checks continue; Tier 1 alerts are held.

- A fault is reported after three failed checks in a row, with retries one minute apart.

- Recovery is always reported to whoever was told of the fault.

#### 2. Who is told

- The Web Administrator receives every alert.

- Text messages are for CRITICAL and DOWN, and their recovery, only. WARNING and UNKNOWN go by email.

- IT Manager: from the third notice onward, a Tier 1 CRITICAL or DOWN that nobody has acknowledged also goes to the IT Manager by email and text. The people already being told continue to be told.

- Business owner: email when the owner’s site check is CRITICAL and when it recovers, in office hours only. Owners are not sent warnings, certificate notices or server alerts.

- If the data center link or a whole server is down, one alert goes out for that, not one for everything behind it.

#### 3. Site checks

- Each site is requested by name over HTTPS at the path in the inventory. The check passes only if the normal answer and the required text are both returned.

- Response time limits are set per site from the last 14 full days of probes. WARNING is twice the 95th percentile of successful (200) probes outside the maintenance window, rounded up to the next half second, and never below 1.0 second. CRITICAL is twice WARNING.

- Redirect-only names are checked for the correct redirect. They have no response time limits.

#### 4. Certificates

Every live site name has its own certificate check, twice a day, whatever its tier. Notices go by email to the Web Administrator and the IT Manager in office hours, on the first failed check, and repeat daily until the certificate is replaced.

| **Certificate**                                          | **WARNING, days left** | **CRITICAL, days left** |
|----------------------------------------------------------|------------------------|-------------------------|
| **Let’s Encrypt, automatic renewal (renews at 30 days)** | 20                     | 10                      |
| **Purchased**                                            | 45                     | 15                      |
| **Vendor-managed**                                       | 14                     | 7                       |

#### 5. Server checks

Every Linux server has the checks below. Processes, ports and file systems are listed in the inventory.

| **Check**                                    | **WARNING**          | **CRITICAL**              |
|----------------------------------------------|----------------------|---------------------------|
| **Load per CPU core, 1/5/15 minute average** | 2.0 / 1.5 / 1.0      | 4.0 / 3.0 / 2.0           |
| **Free swap**                                | Below 50%            | Below 20%                 |
| **File system up to 2 TB, free space**       | Below 20%            | Below 10%                 |
| **File system over 2 TB, free space**        | Below 400 GB         | Below 200 GB              |
| **Listed process**                           | \-                   | None running              |
| **Listed port, from tmr-mon01**              | Connects in over 2 s | Over 5 s or no connection |

#### 6. Company holidays

2026: 1 January, 16 February, 25 May, 3 July (Independence Day observed), 7 September, 26 and 27 November, 24 and 25 December. 2027: 1 January.

## commands.cfg

[Open the file](inputs/commands.cfg) · CFG file, 2 KB

```
###############################################################################
# commands.cfg - notification and check commands
# tmr-mon01:/usr/local/nagios/etc/objects/
#
# $USER1$ = /usr/local/nagios/libexec  (set in resource.cfg)
# Nagios Core 4.4.14, Nagios Plugins 2.4.6, NRPE 4.1.0
#
# 2023-05-16 EI  first version
# 2024-02-20 EI  check_cert added after the January expiry
###############################################################################

# ---- notifications ----------------------------------------------------------

define command {
    command_name    notify-host-by-email
    command_line    /usr/bin/printf "%b" "Type: $NOTIFICATIONTYPE$\nHost: $HOSTALIAS$ ($HOSTNAME$)\nState: $HOSTSTATE$\nAddress: $HOSTADDRESS$\nInfo: $HOSTOUTPUT$\nTime: $LONGDATETIME$\n" | /usr/bin/mail -s "$NOTIFICATIONTYPE$: $HOSTNAME$ is $HOSTSTATE$" $CONTACTEMAIL$
}

define command {
    command_name    notify-service-by-email
    command_line    /usr/bin/printf "%b" "Type: $NOTIFICATIONTYPE$\nService: $SERVICEDESC$\nHost: $HOSTALIAS$ ($HOSTNAME$)\nState: $SERVICESTATE$\nInfo: $SERVICEOUTPUT$\nTime: $LONGDATETIME$\n" | /usr/bin/mail -s "$NOTIFICATIONTYPE$: $SERVICEDESC$ on $HOSTNAME$ is $SERVICESTATE$" $CONTACTEMAIL$
}

define command {
    command_name    notify-host-by-text
    command_line    /usr/bin/printf "%b" "$NOTIFICATIONTYPE$ $HOSTNAME$ $HOSTSTATE$ $SHORTDATETIME$" | /usr/bin/mail $CONTACTPAGER$
}

define command {
    command_name    notify-service-by-text
    command_line    /usr/bin/printf "%b" "$NOTIFICATIONTYPE$ $HOSTNAME$/$SERVICEDESC$ $SERVICESTATE$ $SHORTDATETIME$" | /usr/bin/mail $CONTACTPAGER$
}

# ---- checks -----------------------------------------------------------------

define command {
    command_name    check-host-alive
    command_line    $USER1$/check_ping -H $HOSTADDRESS$ -w 3000.0,80% -c 5000.0,100% -p 5
}

# ARG1 = site name, ARG2 = path
define command {
    command_name    check_https_site
    command_line    $USER1$/check_http -H $ARG1$ -I $HOSTADDRESS$ -S -u $ARG2$ -w 5 -c 10 -t 15
}

# ARG1 = site name
define command {
    command_name    check_cert
    command_line    $USER1$/check_http -H $ARG1$ -I $HOSTADDRESS$ -S -C 14,7
}

# ARG1 = port
define command {
    command_name    check_tcp_port
    command_line    $USER1$/check_tcp -H $HOSTADDRESS$ -p $ARG1$ -w 2 -c 5
}

# ARG1 = command name defined in nrpe_tmr.cfg on the monitored server
define command {
    command_name    check_nrpe
    command_line    $USER1$/check_nrpe -H $HOSTADDRESS$ -t 20 -c $ARG1$
}
```

## contacts.cfg

[Open the file](inputs/contacts.cfg) · CFG file, 3 KB

```
###############################################################################
# contacts.cfg - contacts, contact groups and time periods
# tmr-mon01:/usr/local/nagios/etc/objects/
#
# 2023-05-16 EI  first version
# 2024-11-04 EI  added L. Hall
# 2025-01-06 EI  2025 office holidays
###############################################################################

define contact {
    contact_name                    earl
    alias                           Earl Ivanova
    use                             generic-contact
    service_notification_commands   notify-service-by-email
    host_notification_commands      notify-host-by-email
    email                           eivanova@torreymesareporters.com
}

; second entry for the same person: text messages, CRITICAL/DOWN only
define contact {
    contact_name                    earl-text
    alias                           Earl Ivanova (text)
    use                             generic-contact
    service_notification_options    c,r
    host_notification_options       d,r
    service_notification_commands   notify-service-by-text
    host_notification_commands      notify-host-by-text
    pager                           6195550118@text.torreymesareporters.com
}

define contact {
    contact_name                    lars
    alias                           Lars Hall
    use                             generic-contact
    service_notification_commands   notify-service-by-email
    host_notification_commands      notify-host-by-email
    email                           lhall@torreymesareporters.com
}

define contactgroup {
    contactgroup_name               admins
    alias                           Web and server administrators
    members                         earl,earl-text,lars
}

###############################################################################
# TIME PERIODS  (tmr-mon01 runs on America/Los_Angeles)
###############################################################################

define timeperiod {
    timeperiod_name                 24x7
    alias                           24 hours a day, 7 days a week
    sunday                          00:00-24:00
    monday                          00:00-24:00
    tuesday                         00:00-24:00
    wednesday                       00:00-24:00
    thursday                        00:00-24:00
    friday                          00:00-24:00
    saturday                        00:00-24:00
}

define timeperiod {
    timeperiod_name                 workhours
    alias                           Office hours
    monday                          09:00-17:00
    tuesday                         09:00-17:00
    wednesday                       09:00-17:00
    thursday                        09:00-17:00
    friday                          09:00-17:00
    2025-01-01                      00:00-00:00     ; New Year's Day
    2025-02-17                      00:00-00:00     ; Presidents' Day
    2025-05-26                      00:00-00:00     ; Memorial Day
    2025-07-04                      00:00-00:00     ; Independence Day
    2025-09-01                      00:00-00:00     ; Labor Day
    2025-11-27                      00:00-00:00     ; Thanksgiving
    2025-11-28                      00:00-00:00     ; day after
    2025-12-24                      00:00-00:00     ; Christmas Eve
    2025-12-25                      00:00-00:00     ; Christmas Day
}
```

## hosts\_services.cfg

[Open the file](inputs/hosts_services.cfg) · CFG file, 6 KB

```
###############################################################################
# hosts_services.cfg - everything we watch
# tmr-mon01:/usr/local/nagios/etc/objects/
#
# 2023-05-16 EI  first version
# 2024-02-20 EI  certificate checks
# 2024-09-10 EI  blog
# 2025-06-12 EI  tmr-file01 added
###############################################################################

# ---- HOSTS ------------------------------------------------------------------

define host {
    use                     generic-host
    host_name               tmr-fw01
    alias                   Firewall, Kearny Mesa data center
    address                 10.20.4.1
}

define host {
    use                     generic-host
    host_name               tmr-mon01
    alias                   Nagios server, office
    address                 10.20.1.5
}

define host {
    use                     generic-host
    host_name               tmr-web01
    alias                   Web server
    address                 10.20.4.11
    parents                 tmr-fw01
}

define host {
    use                     generic-host
    host_name               tmr-app01
    alias                   Client portal server
    address                 10.20.4.21
}

define host {
    use                     generic-host
    host_name               tmr-db01
    alias                   Database server (MySQL)
    address                 10.20.4.31
    parents                 tmr-fw01
}

define host {
    use                     generic-host
    host_name               tmr-file01
    alias                   Transcript and video storage
    address                 10.20.4.41
}

define host {
    use                     generic-host
    host_name               tmr-wiki01
    alias                   Staff wiki
    address                 10.20.4.61
    parents                 tmr-fw01
}

define hostgroup {
    hostgroup_name          linux-servers
    alias                   Linux servers with NRPE
    members                 tmr-mon01,tmr-web01,tmr-app01,tmr-db01,tmr-file01,tmr-wiki01
}

# ---- SERVER CHECKS ----------------------------------------------------------

define service {
    use                     generic-service
    hostgroup_name          linux-servers
    service_description     Load
    check_command           check_nrpe!check_load
}

define service {
    use                     generic-service
    hostgroup_name          linux-servers
    service_description     Disk /
    check_command           check_nrpe!check_disk_root
}

define service {
    use                     generic-service
    host_name               tmr-web01,tmr-app01,tmr-wiki01
    service_description     nginx
    check_command           check_nrpe!check_nginx
}

define service {
    use                     generic-service
    host_name               tmr-web01
    service_description     PHP-FPM
    check_command           check_nrpe!check_phpfpm
}

define service {
    use                     generic-service
    host_name               tmr-app01
    service_description     Tomcat
    check_command           check_nrpe!check_tomcat
}

define service {
    use                     generic-service
    host_name               tmr-db01
    service_description     MySQL port
    check_command           check_tcp_port!3306
}

define service {
    use                     generic-service
    host_name               tmr-file01
    service_description     SFTP port
    check_command           check_tcp_port!22
}

define service {
    use                     generic-service
    host_name               tmr-file01
    service_description     Disk /srv/media
    check_command           check_nrpe!check_disk_media
}

# ---- WEB SITES --------------------------------------------------------------

define service {
    use                     generic-service
    host_name               tmr-web01
    service_description     HTTPS www
    check_command           check_https_site!www.torreymesareporters.com!/
}

define service {
    use                     generic-service
    host_name               tmr-web01
    service_description     HTTPS schedule
    check_command           check_https_site!schedule.torreymesareporters.com!/
}

define service {
    use                     generic-service
    host_name               tmr-web01
    service_description     HTTPS blog
    check_command           check_https_site!blog.torreymesareporters.com!/
}

define service {
    use                     generic-service
    host_name               tmr-web01
    service_description     HTTPS reporters
    check_command           check_https_site!reporters.torreymesareporters.com!/calendar/login.php
}

define service {
    use                     generic-service
    host_name               tmr-app01
    service_description     HTTPS portal
    check_command           check_https_site!portal.torreymesareporters.com!/login
}

define service {
    use                     generic-service
    host_name               tmr-app01
    service_description     HTTPS transcripts
    check_command           check_https_site!transcripts.torreymesareporters.com!/
}

define service {
    use                     generic-service
    host_name               tmr-wiki01
    service_description     HTTPS wiki
    check_command           check_https_site!wiki.torreymesareporters.com!/
}

# ---- CERTIFICATES -----------------------------------------------------------

define service {
    use                     generic-service
    host_name               tmr-web01
    service_description     Certificate www
    check_command           check_cert!www.torreymesareporters.com
    check_interval          1440
}

define service {
    use                     generic-service
    host_name               tmr-web01
    service_description     Certificate schedule
    check_command           check_cert!schedule.torreymesareporters.com
    check_interval          1440
}

define service {
    use                     generic-service
    host_name               tmr-app01
    service_description     Certificate portal
    check_command           check_cert!portal.torreymesareporters.com
    check_interval          1440
}
```

## nrpe\_tmr.cfg

[Open the file](inputs/nrpe_tmr.cfg) · CFG file, 1 KB

```
###############################################################################
# nrpe_tmr.cfg - check commands run on the monitored servers
# Goes to /etc/nagios/nrpe.d/nrpe_tmr.cfg. The SAME file is copied to every
# Linux server, so it holds the commands for all of them.
#
# Plugins: /usr/lib/nagios/plugins (Ubuntu package monitoring-plugins)
# dont_blame_nrpe=0 in nrpe.cfg: no arguments are accepted from tmr-mon01
#
# 2023-05-16 EI  first version
# 2025-06-12 EI  media volume on tmr-file01
###############################################################################

command[check_load]=/usr/lib/nagios/plugins/check_load -w 8,6,4 -c 16,12,8
command[check_disk_root]=/usr/lib/nagios/plugins/check_disk -w 15% -c 5% -p /
command[check_disk_media]=/usr/lib/nagios/plugins/check_disk -w 15% -c 5% -p /srv/media
command[check_nginx]=/usr/lib/nagios/plugins/check_procs -c 1: -C nginx
command[check_phpfpm]=/usr/lib/nagios/plugins/check_procs -c 1: -C php-fpm7.4
command[check_tomcat]=/usr/lib/nagios/plugins/check_procs -c 1: -C java -a catalina
```

## probe\_times\_2026-04-06\_to\_04-19.csv

[Open the file](inputs/probe_times_2026-04-06_to_04-19.csv) · CSV table, 627 KB

| probe\_time | site | http\_code | total\_seconds | bytes |
|---|---|---|---|---|
| 2026-04-06 00:00:00 | www.torreymesareporters.com | 200 | 0.339 | 48221 |
| 2026-04-06 00:00:02 | schedule.torreymesareporters.com | 200 | 0.272 | 17881 |
| 2026-04-06 00:00:04 | portal.torreymesareporters.com | 200 | 0.695 | 9370 |
| 2026-04-06 00:00:06 | transcripts.torreymesareporters.com | 200 | 0.787 | 412 |
| 2026-04-06 00:00:08 | exhibits.torreymesareporters.com | 200 | 0.644 | 11295 |
| 2026-04-06 00:00:10 | reporters.torreymesareporters.com | 200 | 0.191 | 6115 |
| 2026-04-06 00:00:12 | pay.torreymesareporters.com | 200 | 1.134 | 23414 |
| 2026-04-06 00:15:00 | www.torreymesareporters.com | 200 | 0.370 | 48202 |
| 2026-04-06 00:15:02 | schedule.torreymesareporters.com | 200 | 0.157 | 17926 |
| 2026-04-06 00:15:04 | portal.torreymesareporters.com | 200 | 0.481 | 9373 |
| 2026-04-06 00:15:06 | transcripts.torreymesareporters.com | 200 | 1.143 | 412 |
| 2026-04-06 00:15:08 | exhibits.torreymesareporters.com | 200 | 0.565 | 11223 |
| 2026-04-06 00:15:10 | reporters.torreymesareporters.com | 200 | 0.374 | 6152 |
| 2026-04-06 00:15:12 | pay.torreymesareporters.com | 200 | 0.681 | 23406 |
| 2026-04-06 00:30:00 | www.torreymesareporters.com | 200 | 0.317 | 48211 |
| 2026-04-06 00:30:02 | schedule.torreymesareporters.com | 200 | 0.341 | 17884 |
| 2026-04-06 00:30:04 | portal.torreymesareporters.com | 200 | 0.546 | 9368 |
| 2026-04-06 00:30:06 | transcripts.torreymesareporters.com | 200 | 1.025 | 412 |
| 2026-04-06 00:30:08 | exhibits.torreymesareporters.com | 200 | 0.695 | 11242 |
| 2026-04-06 00:30:10 | reporters.torreymesareporters.com | 200 | 0.204 | 6085 |
| 2026-04-06 00:30:12 | pay.torreymesareporters.com | 200 | 0.726 | 23347 |
| 2026-04-06 00:45:00 | www.torreymesareporters.com | 200 | 0.361 | 48188 |
| 2026-04-06 00:45:02 | schedule.torreymesareporters.com | 200 | 0.196 | 17869 |
| 2026-04-06 00:45:04 | portal.torreymesareporters.com | 200 | 0.903 | 9368 |
| 2026-04-06 00:45:06 | transcripts.torreymesareporters.com | 200 | 1.318 | 412 |
| 2026-04-06 00:45:08 | exhibits.torreymesareporters.com | 200 | 0.620 | 11255 |
| 2026-04-06 00:45:10 | reporters.torreymesareporters.com | 200 | 0.214 | 6158 |
| 2026-04-06 00:45:12 | pay.torreymesareporters.com | 200 | 0.698 | 23379 |
| 2026-04-06 01:00:00 | www.torreymesareporters.com | 200 | 0.564 | 48195 |
| 2026-04-06 01:00:02 | schedule.torreymesareporters.com | 200 | 0.257 | 17887 |
| 2026-04-06 01:00:04 | portal.torreymesareporters.com | 200 | 0.860 | 9357 |
| 2026-04-06 01:00:06 | transcripts.torreymesareporters.com | 200 | 1.004 | 412 |
| 2026-04-06 01:00:08 | exhibits.torreymesareporters.com | 200 | 0.594 | 11243 |
| 2026-04-06 01:00:10 | reporters.torreymesareporters.com | 200 | 0.195 | 6112 |
| 2026-04-06 01:00:12 | pay.torreymesareporters.com | 200 | 0.772 | 23372 |
| 2026-04-06 01:15:00 | www.torreymesareporters.com | 200 | 0.480 | 48248 |
| 2026-04-06 01:15:02 | schedule.torreymesareporters.com | 200 | 0.245 | 17902 |
| 2026-04-06 01:15:04 | portal.torreymesareporters.com | 200 | 0.677 | 9401 |
| 2026-04-06 01:15:06 | transcripts.torreymesareporters.com | 200 | 0.791 | 412 |
| 2026-04-06 01:15:08 | exhibits.torreymesareporters.com | 200 | 0.507 | 11260 |
| 2026-04-06 01:15:10 | reporters.torreymesareporters.com | 200 | 0.176 | 6145 |
| 2026-04-06 01:15:12 | pay.torreymesareporters.com | 200 | 0.890 | 23337 |
| 2026-04-06 01:30:00 | www.torreymesareporters.com | 200 | 0.465 | 48182 |
| 2026-04-06 01:30:02 | schedule.torreymesareporters.com | 200 | 0.150 | 17878 |
| 2026-04-06 01:30:04 | portal.torreymesareporters.com | 200 | 0.712 | 9365 |
| 2026-04-06 01:30:06 | transcripts.torreymesareporters.com | 200 | 1.041 | 412 |
| 2026-04-06 01:30:08 | exhibits.torreymesareporters.com | 200 | 0.562 | 11285 |
| 2026-04-06 01:30:10 | reporters.torreymesareporters.com | 200 | 0.157 | 6108 |
| 2026-04-06 01:30:12 | pay.torreymesareporters.com | 200 | 0.644 | 23346 |
| 2026-04-06 01:45:00 | www.torreymesareporters.com | 200 | 0.377 | 48222 |
| 2026-04-06 01:45:02 | schedule.torreymesareporters.com | 200 | 0.217 | 17901 |
| 2026-04-06 01:45:04 | portal.torreymesareporters.com | 200 | 1.038 | 9367 |
| 2026-04-06 01:45:06 | transcripts.torreymesareporters.com | 200 | 1.088 | 412 |
| 2026-04-06 01:45:08 | exhibits.torreymesareporters.com | 200 | 0.659 | 11240 |
| 2026-04-06 01:45:10 | reporters.torreymesareporters.com | 200 | 0.198 | 6129 |
| 2026-04-06 01:45:12 | pay.torreymesareporters.com | 200 | 0.995 | 23360 |
| 2026-04-06 02:00:00 | www.torreymesareporters.com | 200 | 0.391 | 48191 |
| 2026-04-06 02:00:02 | schedule.torreymesareporters.com | 200 | 0.254 | 17915 |
| 2026-04-06 02:00:04 | portal.torreymesareporters.com | 200 | 0.800 | 9343 |

… (9,349 more rows in the original file)

## site\_server\_inventory.xlsx

[Open the file](inputs/site_server_inventory.xlsx) · Excel workbook, 12 KB

**Sheet: Servers**

| Torrey Mesa Court Reporters - servers, as of 2026-04-17 (L. Hall) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Server | Address | Status | In service | Tier | Location | OS | vCPU | RAM GB | Swap GB | Purpose | Notes |
| tmr-fw01 | 10.20.4.1 | Live | 2022-08-15 | 1 | Kearny Mesa data center | pfSense |   |   |   | Firewall; office VPN ends here | Every data center server is reached through it. Ping only, no NRPE. |
| tmr-web02 | 10.20.4.12 | Live | 2026-03-27 | 1 | Kearny Mesa data center | Ubuntu 24.04 | 4 | 8 | 4 | PHP sites | Replaces tmr-web01. Several site names on one address, each with its own certificate (SNI). |
| tmr-app01 | 10.20.4.21 | Live | 2021-10-04 | 1 | Kearny Mesa data center | Ubuntu 22.04 | 4 | 16 | 4 | Client portal |   |
| tmr-app02 | 10.20.4.22 | Live | 2026-03-27 | 1 | Kearny Mesa data center | Ubuntu 24.04 | 8 | 16 | 4 | Transcript repository and exhibit rooms | New. Repository moved here from tmr-app01. Two site names on one address (SNI). |
| tmr-db01 | 10.20.4.31 | Live | 2021-10-04 | 1 | Kearny Mesa data center | Ubuntu 24.04 | 4 | 32 | 8 | Database | Rebuilt March 2026: MySQL replaced by PostgreSQL. |
| tmr-file01 | 10.20.4.41 | Live | 2025-06-12 | 1 | Kearny Mesa data center | Ubuntu 22.04 | 2 | 8 | 4 | Transcript and video storage | SFTP moved from port 22 to 2222 on 2026-03-27. |
| tmr-stg01 | 10.20.4.51 | Live | 2026-02-09 | Staging | Kearny Mesa data center | Ubuntu 24.04 | 2 | 8 | 4 | Staging copy of portal and PHP sites |   |
| tmr-mon01 | 10.20.1.5 | Live | 2023-05-16 | 2 | Office, Sorrento Valley | Ubuntu 22.04 | 2 | 4 | 2 | Nagios | On the office network, not behind tmr-fw01. |
| tmr-web01 | 10.20.4.11 | Retired 2026-03-27 | 2019-04-22 |   | Kearny Mesa data center | Ubuntu 20.04 | 2 | 4 | 2 | PHP sites | Powered off. |
| tmr-wiki01 | 10.20.4.61 | Retired 2026-02-20 | 2020-01-13 |   | Kearny Mesa data center | Ubuntu 18.04 | 1 | 2 | 1 | Staff wiki | Content moved to SharePoint. |

**Sheet: Sites**

| Public and client-facing site names |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Site | Status | Tier | Server | Path to check | Normal answer | Text that must appear on the page | Business owner | Certificate | Certificate expires | Notes |
| www.torreymesareporters.com | Live | 2 | tmr-web02 | / | 200 | Certified Court Reporters | Amanda Sims | Let's Encrypt, automatic | 2026-06-24 |   |
| schedule.torreymesareporters.com | Live | 1 | tmr-web02 | /new | 200 | Request a Deposition | Tammy Andrews | Let's Encrypt, automatic | 2026-06-24 |   |
| reporters.torreymesareporters.com | Live | 2 | tmr-web02 | /calendar/login.php | 200 | Reporter Calendar | Mary Guzman | Let's Encrypt, automatic | 2026-06-24 |   |
| portal.torreymesareporters.com | Live | 1 | tmr-app01 | /login | 200 | Sign in to your cases | Tammy Andrews | Purchased (Sectigo OV) | 2026-09-14 |   |
| transcripts.torreymesareporters.com | Live | 1 | tmr-app02 | /status | 200 | repository: ok | Andrea Hussain | Let's Encrypt, automatic | 2026-06-25 | /status also tests the database and the storage mount. |
| exhibits.torreymesareporters.com | Live | 1 | tmr-app02 | /login | 200 | Enter Exhibit Room | Melissa Bradley | Let's Encrypt, automatic | 2026-06-25 | New 2026-03-27. |
| pay.torreymesareporters.com | Live | 2 | Vendor (LedgerLane) | / | 200 | Pay an Invoice | Bernice Hunter | Vendor-managed | 2026-07-02 | Hosted by the vendor; we have no server access. Address may change, so use the site name. Vendor does not answer ping; port 443 is open. |
| cabrillodepo.com | Live | 3 | tmr-web02 | / | 301 to https://www.torreymesareporters.com/cabrillo |   | Amanda Sims | Let's Encrypt, automatic | 2026-06-24 | Redirect-only. Name came with the Cabrillo Deposition purchase, January 2026. |
| blog.torreymesareporters.com | Retired 2026-03-27 |   | tmr-web01 |   |   |   |   |   |   | Posts merged into www. |
| wiki.torreymesareporters.com | Retired 2026-02-20 |   | tmr-wiki01 |   |   |   |   |   |   |   |

**Sheet: Processes**

| Processes that must be running (names as ps shows them) and ports to check from tmr-mon01 |   |   |   |   |
|---|---|---|---|---|
| Server | Service | Process name | Argument to match | Port to check from tmr-mon01 |
| tmr-web02 | nginx | nginx |   |   |
| tmr-web02 | PHP-FPM 8.3 | php-fpm8.3 |   |   |
| tmr-app01 | nginx | nginx |   |   |
| tmr-app01 | Tomcat 10 | java | catalina |   |
| tmr-app02 | nginx | nginx |   |   |
| tmr-app02 | Gunicorn | gunicorn |   |   |
| tmr-db01 | PostgreSQL 16 | postgres |   | 5432 |
| tmr-file01 | SFTP (OpenSSH) | sshd |   | 2222 |
| tmr-file01 | NFS server | nfsd |   | 2049 |
| tmr-stg01 | nginx | nginx |   |   |
| tmr-stg01 | PHP-FPM 8.3 | php-fpm8.3 |   |   |
| tmr-stg01 | Tomcat 10 | java | catalina |   |
| tmr-mon01 | Nagios | nagios |   |   |
| tmr-mon01 | Apache (Nagios pages) | apache2 |   |   |

**Sheet: File systems**

| File systems to watch, sizes on 2026-04-17 |   |   |   |
|---|---|---|---|
| Server | Mount point | Size GB | Used GB |
| tmr-web02 | / | 80 | 29 |
| tmr-app01 | / | 120 | 71 |
| tmr-app02 | / | 80 | 22 |
| tmr-app02 | /srv/exhibits | 1000 | 64 |
| tmr-db01 | / | 60 | 18 |
| tmr-db01 | /var/lib/postgresql | 500 | 212 |
| tmr-file01 | / | 60 | 24 |
| tmr-file01 | /srv/transcripts | 3000 | 1874 |
| tmr-file01 | /srv/media | 8000 | 6910 |
| tmr-stg01 | / | 80 | 37 |
| tmr-mon01 | / | 60 | 33 |

**Sheet: Contacts**

| Contacts for monitoring |   |   |   |   |
|---|---|---|---|---|
| Name | Position | Email | Text address | Status |
| Alan Choi | Web Administrator | achoi@torreymesareporters.com | 6195550142@text.torreymesareporters.com | Current |
| Lars Hall | IT Manager | lhall@torreymesareporters.com | 6195550127@text.torreymesareporters.com | Current |
| Tammy Andrews | Director of Client Services | tandrews@torreymesareporters.com |   | Current |
| Mary Guzman | Deputy Director of Client Services | mguzman@torreymesareporters.com |   | Current |
| Andrea Hussain | Production Manager | ahussain@torreymesareporters.com |   | Current |
| Melissa Bradley | Legal Video and Exhibits Lead | mbradley@torreymesareporters.com |   | Current |
| Bernice Hunter | Accounts Receivable | bhunter@torreymesareporters.com |   | Current |
| Amanda Sims | Marketing Coordinator | asims@torreymesareporters.com |   | Current |
| Earl Ivanova | Systems contractor | eivanova@torreymesareporters.com | 6195550118@text.torreymesareporters.com | Ended 2026-02-27 |

## templates.cfg

[Open the file](inputs/templates.cfg) · CFG file, 2 KB

```
###############################################################################
# templates.cfg - object templates
# tmr-mon01:/usr/local/nagios/etc/objects/
#
# nagios.cfg loads exactly these files from this folder:
#     templates.cfg  commands.cfg  contacts.cfg  hosts_services.cfg
# interval_length=60 (all intervals below are minutes)
#
# 2023-05-16 EI  first version
# 2024-11-04 EI  notification_interval 120 -> 60
###############################################################################

define contact {
    name                            generic-contact
    service_notification_period     24x7
    host_notification_period        24x7
    service_notification_options    w,u,c,r
    host_notification_options       d,u,r
    register                        0
}

define host {
    name                            generic-host
    check_command                   check-host-alive
    check_period                    24x7
    check_interval                  5
    retry_interval                  1
    max_check_attempts              10
    notifications_enabled           1
    notification_period             24x7
    notification_interval           60
    notification_options            d,u,r
    contact_groups                  admins
    event_handler_enabled           1
    flap_detection_enabled          1
    process_perf_data               1
    retain_status_information       1
    retain_nonstatus_information    1
    register                        0
}

define service {
    name                            generic-service
    active_checks_enabled           1
    passive_checks_enabled          1
    check_period                    24x7
    check_interval                  5
    retry_interval                  1
    max_check_attempts              4
    notifications_enabled           1
    notification_period             24x7
    notification_interval           60
    notification_options            w,u,c,r
    contact_groups                  admins
    event_handler_enabled           1
    flap_detection_enabled          1
    process_perf_data               1
    retain_status_information       1
    retain_nonstatus_information    1
    register                        0
}
```
