# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1 New setup for mon1/etc/alertmanager/alertmanager.yml

[Open the file](output/1%20New%20setup%20for%20mon1/etc/alertmanager/alertmanager.yml) · YAML, 4 KB

```
# Who hears about trouble, and when. What counts as trouble is in /etc/prometheus/rules.yml.
#
# Phones are rung through Pushover. The old text-message addresses (vtext.com and
# txt.att.net) are gone on purpose: they never reached the two AT&T phones.

global:
  smtp_smarthost: smtp.prairiemailhost.net:587
  smtp_from: alerts@soldierriversales.com
  smtp_auth_username: alerts@soldierriversales.com
  smtp_auth_password_file: /etc/alertmanager/secrets/smtp

templates:
  - /etc/alertmanager/templates/srss.tmpl

time_intervals:
  # Central time, summer and winter, whatever the server clock says.
  - name: website_hours
    time_intervals:
      - times: [{start_time: "07:00", end_time: "21:30"}]
        location: America/Chicago
  - name: overnight
    time_intervals:
      - times: [{start_time: "21:30", end_time: "24:00"}, {start_time: "00:00", end_time: "07:00"}]
        location: America/Chicago

# Everything is grouped by kind of trouble, so twelve websites down is one message.
# When a second barn joins the same trouble, a new message goes out within 30 seconds
# naming both.
route:
  receiver: email
  group_by: [alertname]
  group_wait: 1m
  group_interval: 5m
  repeat_interval: 24h
  routes:

    - matchers: [tier="heartbeat"]
      receiver: healthchecks
      group_wait: 0s
      group_interval: 30s      # so one heartbeat every 30 seconds
      repeat_interval: 20s

    - matchers: [tier="everyone"]
      receiver: everyone_phones
      group_wait: 0s
      group_interval: 30s
      repeat_interval: 12h

    # A sale is on, or within the hour. Any hour of the day or night.
    - matchers: [tier="sale"]
      receiver: duty_phone
      group_wait: 20s
      group_interval: 30s
      repeat_interval: 12h

    # Certificates about to run out, and email not going out: duty phone in the day, once
    # a day until it is fixed. Comes up overnight, rings at 7:00 am.
    - matchers: [tier="day", alertname!="WebsiteDown"]
      receiver: duty_phone
      active_time_intervals: [website_hours]
      group_wait: 30s
      group_interval: 5m
      repeat_interval: 24h

    # Websites. These two go together: phone in the day, email overnight. Still down at
    # 7:00 am, the phone rings then.
    - matchers: [tier="day"]
      receiver: duty_phone
      active_time_intervals: [website_hours]
      group_wait: 30s
      group_interval: 30s
      repeat_interval: 12h
      continue: true
    - matchers: [tier="day"]
      receiver: email
      active_time_intervals: [overnight]

inhibit_rules:
  # One thing down is one message.
  - source_matchers: [alertname="EverythingDown"]
    target_matchers: [alertname=~"BiddingDown|WebsiteDown|MonitorBlind|BiddingOutLong"]
  - source_matchers: [alertname="BiddingOutLong"]
    target_matchers: [alertname="CheckNotAnswering", job="ringman"]
  - source_matchers: [alertname="CertNotLoaded"]
    target_matchers: [alertname=~"CertExpiring"]
    equal: [name]
  - source_matchers: [alertname="CertLastDays"]
    target_matchers: [alertname=~"CertExpiring|CertNotLoaded"]
    equal: [name]

receivers:

  - name: email
    email_configs:
      - to: tech@soldierriversales.com
        send_resolved: true
        headers: {Subject: '{{ template "srss.mail.subject" . }}'}
        html: ''
        text: '{{ template "srss.mail.text" . }}'

  # priority 2 = rings through silent mode and again every minute until somebody taps
  # "acknowledge", for up to an hour. When it is over a quiet note follows (-1, no sound).
  # If one barn is back while another is still down, one ordinary sound (1).
  - name: duty_phone
    pushover_configs:
      - token_file: /etc/alertmanager/secrets/pushover_token.clean
        user_key_file: /etc/alertmanager/secrets/pushover_duty.clean
        title: '{{ template "srss.phone.title" . }}'
        message: '{{ template "srss.phone.message" . }}'
        priority: '{{ if ne .Status "firing" }}-1{{ else if .Alerts.Resolved }}1{{ else }}2{{ end }}'
        retry: 1m
        expire: 1h
        send_resolved: true

  - name: everyone_phones
    pushover_configs:
      - token_file: /etc/alertmanager/secrets/pushover_token.clean
        user_key_file: /etc/alertmanager/secrets/pushover_everyone.clean
        title: '{{ template "srss.phone.title" . }}'
        message: '{{ template "srss.phone.message" . }}'
        priority: '{{ if ne .Status "firing" }}-1{{ else }}2{{ end }}'
        retry: 1m
        expire: 1h
        send_resolved: true

  - name: healthchecks
    webhook_configs:
      - url: https://hc-ping.com/6f0c2d1e-58b7-4a39-9c44-b1d7e2a90f35
        send_resolved: false
```

## 1 New setup for mon1/etc/alertmanager/templates/srss.tmpl

[Open the file](output/1%20New%20setup%20for%20mon1/etc/alertmanager/templates/srss.tmpl) · TMPL file, 6 KB

```
{{/* Words on the phone and in the email. The barn list is here because an alarm only
     carries the barn code. New barn: add it to both lists. */}}

{{ define "srss.barn" -}}
{{- if eq . "aspinwall" }}Aspinwall
{{- else if eq . "bigsioux" }}Big Sioux
{{- else if eq . "boyerbend" }}Boyer Bend
{{- else if eq . "buffaloridge" }}Buffalo Ridge
{{- else if eq . "crossk" }}Cross K
{{- else if eq . "danishhills" }}Danish Hills
{{- else if eq . "elkhornfork" }}Elkhorn Fork
{{- else if eq . "grandriver" }}Grand River
{{- else if eq . "hatcreek" }}Hat Creek
{{- else if eq . "soldiervalley" }}Soldier Valley
{{- else if eq . "threerivers" }}Three Rivers
{{- else if eq . "westfork" }}West Fork
{{- else }}{{ . }}
{{- end }}
{{- end }}

{{ define "srss.office" -}}
{{- if eq . "aspinwall" }}712-555-0118
{{- else if eq . "bigsioux" }}605-555-0141
{{- else if eq . "boyerbend" }}712-555-0126
{{- else if eq . "buffaloridge" }}507-555-0163
{{- else if eq . "crossk" }}402-555-0137
{{- else if eq . "danishhills" }}712-555-0182
{{- else if eq . "elkhornfork" }}402-555-0155
{{- else if eq . "grandriver" }}605-555-0109
{{- else if eq . "hatcreek" }}308-555-0174
{{- else if eq . "soldiervalley" }}712-555-0133
{{- else if eq . "threerivers" }}515-555-0190
{{- else if eq . "westfork" }}712-555-0167
{{- else }}see list
{{- end }}
{{- end }}

{{ define "srss.what" -}}
{{- if eq . "BiddingDown" }}BIDDING DOWN
{{- else if eq . "PictureStopped" }}PICTURE STOPPED
{{- else if eq . "WebsiteDown" }}WEBSITE DOWN
{{- else if eq . "RecordingsFillingUp" }}RECORDINGS DISK FILLING
{{- else if eq . "MonitorBlind" }}CANNOT SEE
{{- else if eq . "CertLastDays" }}CERTIFICATE RUNNING OUT
{{- else if eq . "MailNotGoingOut" }}EMAIL NOT GOING OUT
{{- else if eq . "EverythingDown" }}EVERYTHING OFF THE AIR
{{- else if eq . "BiddingOutLong" }}Bidding down
{{- else if eq . "MarketReportLate" }}Market report not up
{{- else if eq . "RecordingsLow" }}Recordings disk getting full
{{- else if eq . "CertNotLoaded" }}New certificate not in use
{{- else if eq . "CertExpiring" }}Certificate needs renewing
{{- else if eq . "SaleNotOnCalendar" }}Sale open that is not on the calendar
{{- else if eq . "CalendarNeedsDates" }}Sale calendar needs dates
{{- else if eq . "CalendarFileBad" }}Mistake in the sale calendar file
{{- else if eq . "CheckNotAnswering" }}Server or check not answering
{{- else if eq . "DiskLow" }}Disk getting full
{{- else if eq . "MemoryLow" }}Memory running low
{{- else if eq . "ClockOff" }}Server clock off
{{- else if eq . "PhoneServiceFailing" }}Phone alarms not getting through
{{- else }}{{ . }}
{{- end }}
{{- end }}

{{/* A barn, a certificate name, a server, or "what": whichever the alarm has. */}}
{{ define "srss.where" -}}
{{- if .Labels.barn }}{{ template "srss.barn" .Labels.barn }}
{{- else if .Labels.name }}{{ .Labels.name }}
{{- else if .Labels.host }}{{ .Labels.host }}
{{- else if .Labels.what }}{{ .Labels.what }}
{{- else }}mon1
{{- end }}
{{- end }}

{{ define "srss.list" -}}
{{- range $i, $a := . }}{{ if $i }}, {{ end }}{{ template "srss.where" $a }}{{ end }}
{{- end }}

{{ define "srss.phone.title" -}}
{{- if .CommonLabels.test }}TEST. {{ end }}{{ if eq .Status "firing" }}{{ template "srss.what" .GroupLabels.alertname }}{{ with .Alerts.Firing }}{{ if or (index . 0).Labels.barn (index . 0).Labels.what (index . 0).Labels.name }}: {{ template "srss.list" . }}{{ end }}{{ end }}
{{- else }}Over: {{ template "srss.what" .GroupLabels.alertname }}{{ with .Alerts.Resolved }}{{ if or (index . 0).Labels.barn (index . 0).Labels.what (index . 0).Labels.name }}: {{ template "srss.list" . }}{{ end }}{{ end }}
{{- end }}
{{- end }}

{{ define "srss.phone.offices" -}}
{{- range .Alerts.Firing }}
{{ template "srss.barn" .Labels.barn }} {{ template "srss.office" .Labels.barn }}
{{- end }}
{{- end }}

{{ define "srss.phone.message" -}}
{{- if ne .Status "firing" }}Cleared. Either it is working again, or the sale was closed or put on Break.
{{- else if eq .GroupLabels.alertname "BiddingDown" }}Bidding is not working and a sale is on or within the hour. CALL THE SALE OFFICE, every barn listed (owed within 10 minutes of it going down), then Bryan 712-555-0105.
{{- template "srss.phone.offices" . }}
{{- else if eq .GroupLabels.alertname "PictureStopped" }}No new video and no Break marked. CALL THE SALE OFFICE, every barn listed: is the camera off on purpose, or the sale over? If not, Juan 712-555-0107.
{{- template "srss.phone.offices" . }}
{{- else if eq .GroupLabels.alertname "WebsiteDown" }}Down, or showing the wrong page, for 10 minutes. Look at the website, then call Bryan 712-555-0105. Bidding is checked separately.
{{- else if eq .GroupLabels.alertname "RecordingsFillingUp" }}Full in under 4 hours at this rate, and the picture stops for every barn when it fills. Call Juan 712-555-0107 now. Delete nothing newer than 45 days.
{{- else if eq .GroupLabels.alertname "EverythingDown" }}Every website and all bidding are down. Whoever is on duty takes charge and calls every barn with a sale on. Everybody else, call the duty person.
{{- else if eq .GroupLabels.alertname "CertLastDays" }}When it runs out, visitors get a security warning instead of the site. If it is bid or stream.soldierriversales.com, bidding and video stop for EVERY barn. Call Bryan 712-555-0105, and for bid or stream the office too, 712-555-0101.
{{- else if eq .GroupLabels.alertname "MailNotGoingOut" }}Alarm email has not gone out for half an hour. Call Bryan 712-555-0105. Phone alarms still work.
{{- else }}
{{- range .Alerts.Firing }}{{ .Annotations.summary }}
{{ end }}Call Bryan 712-555-0105.
{{- end }}
{{- if and (eq .Status "firing") .Alerts.Resolved }}
Cleared: {{ template "srss.list" .Alerts.Resolved }}
{{- end }}
{{- end }}

{{ define "srss.mail.subject" -}}
{{- if ne .Status "firing" }}Over: {{ end }}{{ template "srss.what" .GroupLabels.alertname }}{{ if eq .Status "firing" }}: {{ template "srss.list" .Alerts.Firing }}{{ else }}: {{ template "srss.list" .Alerts.Resolved }}{{ end }}
{{- end }}

{{ define "srss.mail.text" -}}
{{- if .Alerts.Firing }}NEEDS LOOKING AT
{{ range .Alerts.Firing }}
  {{ template "srss.where" . }}: {{ .Annotations.summary }}
  (since {{ .StartsAt.UTC.Format "Mon Jan 2 15:04" }} UTC)
{{ end }}
{{- end }}
{{- if .Alerts.Resolved }}
NOW ALL RIGHT
{{ range .Alerts.Resolved }}
  {{ template "srss.where" . }}: ended {{ .EndsAt.UTC.Format "Mon Jan 2 15:04" }} UTC
{{ end }}
{{- end }}
Sent once, then once a day until it is fixed. UTC is five hours ahead of Central through October, six from November 1.
{{ end }}
```

## 1 New setup for mon1/etc/cron.d/srss-calendar

[Open the file](output/1%20New%20setup%20for%20mon1/etc/cron.d/srss-calendar) · file, 1 KB

```
# Picks up changes to /etc/prometheus/calendar/sales.csv every ten minutes.
*/10 * * * * root /usr/bin/python3 /usr/local/bin/make_sale_calendar.py --quiet 2>/dev/null
```

## 1 New setup for mon1/etc/prometheus/blackbox.yml

[Open the file](output/1%20New%20setup%20for%20mon1/etc/prometheus/blackbox.yml) · YAML, 3 KB

```
modules:

  # Bidding and video playlists: anything but a 2xx answer within 9 seconds is a failure.
  http_2xx:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4

  # One per website. The theme writes the barn code into the <body> tag of every page
  # (class="... barn-threerivers"), and that is the only safe thing to look for: the
  # barn NAMES are no good, because every site lists all twelve barns at the bottom.
  # If the theme is ever changed, check that "barn-<code>" is still in the <body> tag.

  site_aspinwall:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-aspinwall\b'

  site_bigsioux:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-bigsioux\b'

  site_boyerbend:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-boyerbend\b'

  site_buffaloridge:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-buffaloridge\b'

  site_crossk:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-crossk\b'

  site_danishhills:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-danishhills\b'

  site_elkhornfork:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-elkhornfork\b'

  site_grandriver:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-grandriver\b'

  site_hatcreek:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-hatcreek\b'

  site_soldiervalley:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-soldiervalley\b'

  site_threerivers:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-threerivers\b'

  site_westfork:
    prober: http
    timeout: 9s
    http:
      method: GET
      preferred_ip_protocol: ip4
      fail_if_not_ssl: true
      fail_if_body_not_matches_regexp:
        - '<body[^>]*class="[^"]*\bbarn-westfork\b'
```

## 1 New setup for mon1/etc/prometheus/calendar/sales.csv

[Open the file](output/1%20New%20setup%20for%20mon1/etc/prometheus/calendar/sales.csv) · CSV table, 7 KB

| barn | type | start\_local | close\_local | timezone | hours | what |
|---|---|---|---|---|---|---|
| danishhills | ring | 2026-10-09 12:30 |   | America/Chicago | 3 | Already held. Here so the missing Oct 9 report is chased |
| buffaloridge | ring | 2026-10-12 10:00 |   | America/Chicago | 6 | Regular sale |
| aspinwall | ring | 2026-10-12 11:00 |   | America/Chicago | 4 | Regular sale |
| grandriver | ring | 2026-10-13 10:00 |   | America/Denver | 6 | Regular sale |
| boyerbend | ring | 2026-10-13 12:00 |   | America/Chicago | 5 | Regular sale |
| bigsioux | ring | 2026-10-14 10:00 |   | America/Chicago | 6 | Regular sale |
| elkhornfork | ring | 2026-10-14 12:00 |   | America/Chicago | 5 | Regular sale |
| westfork | ring | 2026-10-15 10:00 |   | America/Chicago | 3 | Regular sale |
| hatcreek | ring | 2026-10-15 10:00 |   | America/Denver | 7 | Regular sale |
| crossk | ring | 2026-10-16 10:00 |   | America/Chicago | 7 | Calf &amp; yearling special |
| grandriver | ring | 2026-10-17 09:00 |   | America/Denver | 8 | Early calf special |
| elkhornfork | ring | 2026-10-17 11:00 |   | America/Chicago | 7 | Special calf sale |
| buffaloridge | ring | 2026-10-19 09:00 |   | America/Chicago | 9 | Calf special |
| aspinwall | ring | 2026-10-19 11:00 |   | America/Chicago | 4 | Regular sale |
| grandriver | ring | 2026-10-20 09:00 |   | America/Denver | 9 | Calf special #2 |
| boyerbend | ring | 2026-10-20 12:00 |   | America/Chicago | 5 | Regular sale |
| bigsioux | ring | 2026-10-21 09:00 |   | America/Chicago | 9 | Calf special |
| elkhornfork | ring | 2026-10-21 12:00 |   | America/Chicago | 5 | Regular sale |
| hatcreek | ring | 2026-10-22 08:30 |   | America/Denver | 10 | Feature calf sale |
| crossk | ring | 2026-10-23 10:00 |   | America/Chicago | 8 | Calf special |
| danishhills | ring | 2026-10-23 12:30 |   | America/Chicago | 3 | Regular sale |
| elkhornfork | ring | 2026-10-24 10:00 |   | America/Chicago | 9 | Special calf sale |
| hatcreek | ring | 2026-10-24 09:00 |   | America/Denver | 8 | All-Angus calf special |
| buffaloridge | ring | 2026-10-26 09:00 |   | America/Chicago | 10 | Calf special |
| aspinwall | ring | 2026-10-26 10:00 |   | America/Chicago | 8 | Calf special |
| boyerbend | ring | 2026-10-27 10:00 |   | America/Chicago | 8 | Calf special |
| grandriver | ring | 2026-10-27 09:00 |   | America/Denver | 10 | Calf special #3 |
| bigsioux | ring | 2026-10-28 09:00 |   | America/Chicago | 10 | Calf special |
| elkhornfork | ring | 2026-10-28 11:00 |   | America/Chicago | 8 | Calf special |
| hatcreek | ring | 2026-10-29 08:30 |   | America/Denver | 11 | Feature calf sale |
| westfork | ring | 2026-10-29 10:00 |   | America/Chicago | 3 | Regular sale |
| grandriver | ring | 2026-10-29 18:00 |   | America/Denver | 4 | Bred cow evening sale |
| crossk | ring | 2026-10-30 10:00 |   | America/Chicago | 9 | Calf special |
| elkhornfork | ring | 2026-10-31 10:00 |   | America/Chicago | 9 | Special calf sale |
| hatcreek | ring | 2026-10-31 09:00 |   | America/Denver | 8 | Red Angus &amp; Hereford special |
| grandriver | ring | 2026-11-01 13:00 |   | America/Denver | 4 | Lemmon Butte Angus production sale |
| buffaloridge | ring | 2026-11-02 09:00 |   | America/Chicago | 10 | Calf special |
| aspinwall | ring | 2026-11-02 10:00 |   | America/Chicago | 8 | Calf special |
| grandriver | ring | 2026-11-03 09:00 |   | America/Denver | 10 | Calf special #4 |
| boyerbend | ring | 2026-11-03 12:00 |   | America/Chicago | 5 | Regular sale |
| bigsioux | ring | 2026-11-04 09:00 |   | America/Chicago | 10 | Calf special |
| elkhornfork | ring | 2026-11-04 12:00 |   | America/Chicago | 5 | Regular sale |
| hatcreek | ring | 2026-11-05 08:30 |   | America/Denver | 11 | Feature calf sale |
| soldiervalley | timed | 2026-11-06 08:00 | 2026-11-09 20:00 | America/Chicago |   | Fall tack &amp; saddle timed online |
| crossk | ring | 2026-11-06 11:00 |   | America/Chicago | 5 | Regular sale |
| elkhornfork | ring | 2026-11-07 10:00 |   | America/Chicago | 9 | Special calf sale |
| hatcreek | ring | 2026-11-07 09:00 |   | America/Denver | 8 | Weigh-up &amp; bred heifer special |
| threerivers | ring | 2026-11-07 10:00 |   | America/Chicago | 4 | Regular sale |
| buffaloridge | ring | 2026-11-09 10:00 |   | America/Chicago | 6 | Regular sale |
| aspinwall | ring | 2026-11-09 11:00 |   | America/Chicago | 4 | Regular sale |
| grandriver | ring | 2026-11-10 09:00 |   | America/Denver | 9 | Calf special #5 |
| boyerbend | ring | 2026-11-10 12:00 |   | America/Chicago | 5 | Regular sale |
| bigsioux | ring | 2026-11-11 09:00 |   | America/Chicago | 9 | Calf special |
| elkhornfork | ring | 2026-11-11 12:00 |   | America/Chicago | 5 | Regular sale |
| hatcreek | ring | 2026-11-12 08:30 |   | America/Denver | 10 | Feature calf sale |
| westfork | ring | 2026-11-12 10:00 |   | America/Chicago | 3 | Regular sale |
| grandriver | ring | 2026-11-12 18:00 |   | America/Denver | 4 | Bred cow evening sale |
| crossk | ring | 2026-11-13 11:00 |   | America/Chicago | 5 | Regular sale |
| danishhills | ring | 2026-11-13 12:30 |   | America/Chicago | 3 | Regular sale |

… (49 more rows in the original file)

## 1 New setup for mon1/etc/prometheus/prometheus.yml

[Open the file](output/1%20New%20setup%20for%20mon1/etc/prometheus/prometheus.yml) · YAML, 6 KB

```
# mon1 looks at everything from INSIDE the rack: /etc/hosts here points our public
# names at 10.20.0.x. So none of these checks can see a lost uplink. The heartbeat
# to Healthchecks.io covers that (Watchdog in rules.yml).

global:
  scrape_interval: 15s
  scrape_timeout: 10s
  evaluation_interval: 15s

rule_files:
  - /etc/prometheus/rules.yml

alerting:
  alertmanagers:
    - static_configs:
        - targets: ["127.0.0.1:9093"]

scrape_configs:

  - job_name: node
    static_configs:
      - targets: ["10.20.0.11:9100"]
        labels: {host: web1}
      - targets: ["10.20.0.12:9100"]
        labels: {host: web2}
      - targets: ["10.20.0.13:9100"]
        labels: {host: stream1}
      - targets: ["10.20.0.14:9100"]
        labels: {host: db1}
      - targets: ["10.20.0.15:9100"]     # also carries the sale calendar
        labels: {host: mon1}

  # Ringman says which sales are open or on Break, and when reports went up.
  - job_name: ringman
    static_configs:
      - targets: ["10.20.0.12:9464"]
        labels: {host: web2}

  # hls_exporter says when the newest piece of video was written for each barn.
  - job_name: hls
    static_configs:
      - targets: ["10.20.0.13:9610"]
        labels: {host: stream1}

  - job_name: prometheus
    static_configs:
      - targets: ["127.0.0.1:9090"]
        labels: {host: mon1}

  - job_name: alertmanager
    static_configs:
      - targets: ["127.0.0.1:9093"]
        labels: {host: mon1}

  # Each website has its own blackbox module, site_<barn code>, which fails if the
  # page that comes back is not that barn's page.
  - job_name: website
    metrics_path: /probe
    static_configs:
      - targets: ["https://www.aspinwalllivestock.com/"]
        labels: {barn: aspinwall}
      - targets: ["https://www.bigsiouxstockyards.com/"]
        labels: {barn: bigsioux}
      - targets: ["https://www.boyerbendsalebarn.com/"]
        labels: {barn: boyerbend}
      - targets: ["https://www.buffaloridgeauction.com/"]
        labels: {barn: buffaloridge}
      - targets: ["https://www.crosskandsons.com/"]
        labels: {barn: crossk}
      - targets: ["https://www.danishhillsdairy.com/"]
        labels: {barn: danishhills}
      - targets: ["https://www.elkhornforklivestock.com/"]
        labels: {barn: elkhornfork}
      - targets: ["https://www.grandriverlivestock.com/"]
        labels: {barn: grandriver}
      - targets: ["https://www.hatcreeklivestock.com/"]
        labels: {barn: hatcreek}
      - targets: ["https://www.soldiervalleyhorse.com/"]
        labels: {barn: soldiervalley}
      - targets: ["https://www.threeriverssheepandgoat.com/"]
        labels: {barn: threerivers}
      - targets: ["https://www.westforkfeederpigs.com/"]
        labels: {barn: westfork}
    relabel_configs:
      - source_labels: [barn]
        target_label: __param_module
        replacement: site_$1
      - source_labels: [__address__]
        target_label: __param_target
      - source_labels: [__param_target]
        target_label: instance
      - target_label: __address__
        replacement: 127.0.0.1:9115

  - job_name: bidding
    metrics_path: /probe
    params:
      module: [http_2xx]
    static_configs:
      - targets: ["https://bid.soldierriversales.com/aspinwall/health"]
        labels: {barn: aspinwall}
      - targets: ["https://bid.soldierriversales.com/bigsioux/health"]
        labels: {barn: bigsioux}
      - targets: ["https://bid.soldierriversales.com/boyerbend/health"]
        labels: {barn: boyerbend}
      - targets: ["https://bid.soldierriversales.com/buffaloridge/health"]
        labels: {barn: buffaloridge}
      - targets: ["https://bid.soldierriversales.com/crossk/health"]
        labels: {barn: crossk}
      - targets: ["https://bid.soldierriversales.com/danishhills/health"]
        labels: {barn: danishhills}
      - targets: ["https://bid.soldierriversales.com/elkhornfork/health"]
        labels: {barn: elkhornfork}
      - targets: ["https://bid.soldierriversales.com/grandriver/health"]
        labels: {barn: grandriver}
      - targets: ["https://bid.soldierriversales.com/hatcreek/health"]
        labels: {barn: hatcreek}
      - targets: ["https://bid.soldierriversales.com/soldiervalley/health"]
        labels: {barn: soldiervalley}
      - targets: ["https://bid.soldierriversales.com/threerivers/health"]
        labels: {barn: threerivers}
      - targets: ["https://bid.soldierriversales.com/westfork/health"]
        labels: {barn: westfork}
    relabel_configs:
      - source_labels: [__address__]
        target_label: __param_target
      - source_labels: [__param_target]
        target_label: instance
      - target_label: __address__
        replacement: 127.0.0.1:9115

  # Answers 404 whenever a barn has no picture up, which is most of the week. No
  # alarm is hung on this by itself: it is a second opinion for when hls_exporter
  # is not answering. Soldier Valley sells by timed online sale only, so no video.
  - job_name: video
    metrics_path: /probe
    params:
      module: [http_2xx]
    static_configs:
      - targets: ["https://stream.soldierriversales.com/hls/aspinwall/index.m3u8"]
        labels: {barn: aspinwall}
      - targets: ["https://stream.soldierriversales.com/hls/bigsioux/index.m3u8"]
        labels: {barn: bigsioux}
      - targets: ["https://stream.soldierriversales.com/hls/boyerbend/index.m3u8"]
        labels: {barn: boyerbend}
      - targets: ["https://stream.soldierriversales.com/hls/buffaloridge/index.m3u8"]
        labels: {barn: buffaloridge}
      - targets: ["https://stream.soldierriversales.com/hls/crossk/index.m3u8"]
        labels: {barn: crossk}
      - targets: ["https://stream.soldierriversales.com/hls/danishhills/index.m3u8"]
        labels: {barn: danishhills}
      - targets: ["https://stream.soldierriversales.com/hls/elkhornfork/index.m3u8"]
        labels: {barn: elkhornfork}
      - targets: ["https://stream.soldierriversales.com/hls/grandriver/index.m3u8"]
        labels: {barn: grandriver}
      - targets: ["https://stream.soldierriversales.com/hls/hatcreek/index.m3u8"]
        labels: {barn: hatcreek}
      - targets: ["https://stream.soldierriversales.com/hls/threerivers/index.m3u8"]
        labels: {barn: threerivers}
      - targets: ["https://stream.soldierriversales.com/hls/westfork/index.m3u8"]
        labels: {barn: westfork}
    relabel_configs:
      - source_labels: [__address__]
        target_label: __param_target
      - source_labels: [__param_target]
        target_label: instance
      - target_label: __address__
        replacement: 127.0.0.1:9115
```

## 1 New setup for mon1/etc/prometheus/rules.yml

[Open the file](output/1%20New%20setup%20for%20mon1/etc/prometheus/rules.yml) · YAML, 16 KB

```
# What counts as trouble, and how long it has to last.
# WHO hears about it, and at what hours, is in /etc/alertmanager/alertmanager.yml.
# The label "tier" on each alert is what connects the two:
#   everyone = all phones, any hour          sale  = duty phone, any hour
#   day      = duty phone 7:00 am-9:30 pm Central, email overnight
#   email    = tech@ only                    heartbeat = Healthchecks.io
#
# After any edit:  promtool check rules /etc/prometheus/rules.yml
#                  promtool test rules /etc/prometheus/tests/rules_test.yml

groups:

  # ---------------------------------------------------------------------------
  # Everything that can ring a phone during a sale. Worked out every 5 seconds,
  # because the agreement gives us 3 minutes on bidding and 5 on video.
  # ---------------------------------------------------------------------------
  - name: sale
    interval: 5s
    rules:

      # --- Is a sale on? -------------------------------------------------------

      # Open in Ringman. If Ringman dies, keep the last thing it told us (6 h), and
      # if it comes back saying "closed" without a clerk having closed the sale,
      # give the clerk 30 minutes to open it again.
      - record: srss:sale_open
        expr: |
          max by (barn) (last_over_time(ringman_sale_open[6h]) == 1)
          or
          (
            max by (barn) (max_over_time(ringman_sale_open[30m]) == 1)
            unless on (barn)
            (time() - last_over_time(ringman_last_sale_closed_timestamp_seconds[6h]) < 1800)
          )

      # On the calendar: from 60 minutes before a ring sale (agreement 1.3) until it
      # has been closed, or until its expected end if it never opened at all.
      - record: srss:sale_scheduled
        expr: |
          max by (barn) (
            (
              (srss_sale_watch_from_seconds <= time())
              and
              (srss_sale_watch_until_seconds > time())
            )
            unless
            (
              srss_sale_watch_from_seconds
              <= on (barn) group_left ()
              max by (barn) (last_over_time(ringman_last_sale_closed_timestamp_seconds[6h]))
            )
          ) > bool 0

      # "Sale Time" in the agreement.
      - record: srss:sale_time
        expr: max by (barn) (srss:sale_open or srss:sale_scheduled)

      # Open ring sales only. Timed online sales have no video.
      - record: srss:ring_open
        expr: |
          srss:sale_open
          unless on (barn)
          (
            (srss_sale_watch_from_seconds{type="timed"} - 3600 <= time())
            and
            (srss_sale_watch_until_seconds{type="timed"} + 43200 > time())
          )

      # --- Bidding -------------------------------------------------------------

      # Bad = nine checks in a row failed (a little over two minutes), or bidders are
      # being thrown out and let back in: down at least twice in 5 minutes, with six
      # or more failed checks.
      - record: srss:bidding_bad
        expr: |
          (
            max_over_time(probe_success{job="bidding"}[140s]) == 0
            and
            count_over_time(probe_success{job="bidding"}[140s]) >= 8
          )
          or
          (
            changes(probe_success{job="bidding"}[5m]) >= 3
            and
            (count_over_time(probe_success{job="bidding"}[5m]) - sum_over_time(probe_success{job="bidding"}[5m])) >= 6
          )

      - alert: BiddingDown
        expr: srss:bidding_bad and on (barn) srss:sale_time
        keep_firing_for: 3m
        labels: {tier: sale}
        annotations:
          summary: "Online bidding is not working for this barn, and it has a sale on or starting within the hour."

      # --- Video ---------------------------------------------------------------

      # Looks at the time of the newest piece of video, not at whether the page
      # answers: a frozen picture still answers. Quiet during a Break. If the video
      # reporter (hls_exporter) is dead but the playlist is there, MonitorBlind says
      # so instead.
      - alert: PictureStopped
        expr: |
          (time() - max by (barn) (last_over_time(hls_last_segment_timestamp_seconds[6h])) > 60)
          and on (barn) srss:ring_open
          unless on (barn) (last_over_time(ringman_sale_on_break[6h]) == 1)
          unless on (barn) ((probe_success{job="video"} == 1) and on () (count(up{job="hls"} == 0) > 0))
        for: 3m
        keep_firing_for: 2m
        labels: {tier: sale}
        annotations:
          summary: "No new video for this barn. Its ring sale is open and the clerk has not marked a Break."

      # --- Recordings disk (when it fills, the picture stops too) --------------

      - alert: RecordingsFillingUp
        expr: |
          (
            predict_linear(node_filesystem_avail_bytes{mountpoint="/srv/recordings"}[1h], 4 * 3600) < 0
            or
            node_filesystem_avail_bytes{mountpoint="/srv/recordings"} < 5e9
          )
          and on () (count(srss:ring_open) > 0)
        for: 10m
        keep_firing_for: 1h
        labels: {tier: sale}
        annotations:
          summary: "At the rate we are recording, the recordings disk on stream1 is full in under four hours, and the picture stops when it fills."

      # --- We cannot see, during a sale ---------------------------------------

      - alert: MonitorBlind
        expr: (count(up{job="bidding"} == 0) > 0) and on () (count(srss:sale_time) > 0)
        for: 3m
        labels: {tier: sale, what: bidding}
        annotations:
          summary: "mon1 cannot check bidding (blackbox_exporter on mon1 is not answering) and a sale is on."

      - alert: MonitorBlind
        expr: |
          (count(up{job="ringman"} == 0) > 0)
          and on () (count(probe_success{job="bidding"} == 1) > 0)
          and on () (count(srss:sale_time) > 0)
        for: 3m
        labels: {tier: sale, what: ringman}
        annotations:
          summary: "Bidding works, but Ringman has stopped telling mon1 which sales are open or on Break."

      - alert: MonitorBlind
        expr: |
          (count(srss:ring_open and on (barn) (probe_success{job="video"} == 1)) > 0)
          and on () (count(up{job="hls"} == 0) > 0)
          or
          (count(srss:ring_open unless on (barn) last_over_time(hls_last_segment_timestamp_seconds[6h])) > 0)
        for: 3m
        labels: {tier: sale, what: video}
        annotations:
          summary: "A ring sale is open and mon1 cannot tell whether its picture is moving."

      # --- Everything we have is off the air ----------------------------------

      # Seen from inside the rack: every website AND every barn's bidding down at once.
      # (A lost uplink is caught from outside by the heartbeat, see Watchdog.)
      - alert: EverythingDown
        expr: |
          (count(probe_success{job="website"} == 0) == count(probe_success{job="website"}))
          and on () (count(probe_success{job="bidding"} == 0) == count(probe_success{job="bidding"}))
          and on () (count(srss:sale_time) > 0)
        for: 90s
        keep_firing_for: 2m
        labels: {tier: everyone}
        annotations:
          summary: "Every website and all bidding are down at once, with a sale on."

      - alert: EverythingDown
        expr: |
          (count(probe_success{job="website"} == 0) == count(probe_success{job="website"}))
          and on () (count(probe_success{job="bidding"} == 0) == count(probe_success{job="bidding"}))
          unless on () (count(srss:sale_time) > 0)
        for: 5m
        keep_firing_for: 2m
        labels: {tier: everyone}
        annotations:
          summary: "Every website and all bidding have been down at once for five minutes."

  # ---------------------------------------------------------------------------
  # Duty phone 7:00 am to 9:30 pm Central, email overnight.
  # ---------------------------------------------------------------------------
  - name: daytime
    rules:

      # "Down" includes showing some other barn's page: each site is checked for its
      # own barn code in the page (see blackbox.yml).
      - alert: WebsiteDown
        expr: probe_success{job="website"} == 0
        for: 10m
        keep_firing_for: 5m
        labels: {tier: day}
        annotations:
          summary: "The barn's website has been down, or showing something other than its own page, for ten minutes."

      # Ours (*.soldierriversales.com) is ordered by hand and took nine days last time,
      # so it gets ten days. The barns' own renew themselves, so three.
      - alert: CertLastDays
        expr: |
          min by (name) (label_replace(probe_ssl_earliest_cert_expiry{instance!~".*soldierriversales.*"}, "name", "$1", "instance", "https://([^/]+)/.*")) - time() < 3 * 86400
          or
          min by (name) (label_replace(probe_ssl_earliest_cert_expiry{instance=~".*soldierriversales.*"}, "name", "$1", "instance", "https://([^/]+)/.*")) - time() < 10 * 86400
        for: 15m
        labels: {tier: day}
        annotations:
          summary: "Runs out in {{ $value | humanizeDuration }}."

      # Email is how everything non-urgent reaches us, so if it breaks, use the phone.
      - alert: MailNotGoingOut
        expr: sum by (integration) (increase(alertmanager_notifications_failed_total{integration="email"}[15m])) > 0
        for: 30m
        labels: {tier: day}
        annotations:
          summary: "mon1 has not been able to send email for half an hour."

  # ---------------------------------------------------------------------------
  # Email to tech@ only. Read by whoever is on duty, with coffee.
  # ---------------------------------------------------------------------------
  - name: email
    rules:

      - alert: BiddingOutLong
        expr: probe_success{job="bidding"} == 0
        for: 10m
        keep_firing_for: 5m
        labels: {tier: email}
        annotations:
          summary: "Bidding has been down more than ten minutes. The phone rings once a barn is within an hour of its sale. Better fixed before then."

      - alert: MarketReportLate
        expr: |
          max by (barn, sale) (
            (srss_report_due_timestamp_seconds - 3600 <= time())
            and (srss_report_due_timestamp_seconds + 14 * 86400 > time())
            and (srss_sale_watch_from_seconds{type="ring"} > on (barn) group_left () max by (barn) (ringman_report_posted_timestamp_seconds))
            and (srss_sale_watch_from_seconds{type="ring"} < on (barn) group_left () max by (barn) (ringman_last_sale_closed_timestamp_seconds))
          )
        for: 2m
        keep_firing_for: 15m
        labels: {tier: email}
        annotations:
          summary: "The market report for the {{ $labels.sale }} sale is not up. It is due by noon of the next business day. Post it, or tell the barn why not."

      - alert: RecordingsLow
        expr: node_filesystem_avail_bytes{mountpoint="/srv/recordings"} < 100e9
        for: 30m
        labels: {tier: email}
        annotations:
          summary: "{{ $value | humanize }}B left on the recordings disk. A big day in calf run uses 50 to 80 GB. When it is full the picture stops for every barn. Nothing newer than 45 days may be deleted (agreement 6.1)."

      # Renewed on web1's disk, but nginx is still handing out the old one.
      - alert: CertNotLoaded
        expr: |
          label_replace(probe_ssl_earliest_cert_expiry{job="website"}, "name", "$1", "instance", "https://([^/]+)/.*")
          < on (name)
          (cert_file_not_after_seconds - 3600)
        for: 30m
        labels: {tier: email}
        annotations:
          summary: "A new certificate is on web1's disk but visitors still get the old one, good until {{ $value | humanizeTimestamp }}. Fix: systemctl reload nginx on web1."

      - alert: CertExpiring
        expr: |
          min by (name) (label_replace(probe_ssl_earliest_cert_expiry{instance!~".*soldierriversales.*"}, "name", "$1", "instance", "https://([^/]+)/.*")) - time() < 21 * 86400
        for: 30m
        labels: {tier: email}
        annotations:
          summary: "{{ $value | humanizeDuration }} left, and certbot should have renewed it at 30 days. On web1 run: certbot renew, then systemctl reload nginx."

      - alert: CertExpiring
        expr: |
          min by (name) (label_replace(probe_ssl_earliest_cert_expiry{instance=~".*soldierriversales.*"}, "name", "$1", "instance", "https://([^/]+)/.*")) - time() < 35 * 86400
        for: 30m
        labels: {tier: email}
        annotations:
          summary: "{{ $value | humanizeDuration }} left. This one is ordered by hand from Sectigo, took nine days last time, and they phone the office to verify. It has to be put on web2 and stream1 when it comes."

      - alert: SaleNotOnCalendar
        expr: |
          srss:sale_open
          unless on (barn)
          (
            (srss_sale_watch_from_seconds - 7200 <= time())
            and
            (srss_sale_watch_from_seconds + 18 * 3600 > time() or srss_sale_watch_until_seconds + 12 * 3600 > time())
          )
        for: 10m
        labels: {tier: email}
        annotations:
          summary: "This barn has a sale open that is not in /etc/prometheus/calendar/sales.csv. It is being watched, but it was not watched for the hour before it opened."

      - alert: CalendarNeedsDates
        expr: |
          (max(srss_sale_watch_from_seconds) < time() + 5 * 86400)
          or
          absent(srss_sale_watch_from_seconds)
        for: 30m
        labels: {tier: email}
        annotations:
          summary: "The sale calendar on mon1 is empty or runs out within five days. Add the next sales to /etc/prometheus/calendar/sales.csv."

      - alert: CalendarFileBad
        expr: (srss_calendar_problem == 1) or (node_textfile_scrape_error{host="mon1"} == 1)
        for: 15m
        labels: {tier: email}
        annotations:
          summary: "The last change to sales.csv has a mistake in it, so mon1 is still using the calendar from before. Run make_sale_calendar.py on mon1 and it will say which line."

      - alert: CheckNotAnswering
        expr: count by (job, host) (up == 0) > 0
        for: 15m
        labels: {tier: email}
        annotations:
          summary: "No answer from the {{ $labels.job }} check for 15 minutes. Whatever it watches is not being watched."

      - alert: DiskLow
        expr: node_filesystem_avail_bytes{mountpoint="/"} / node_filesystem_size_bytes{mountpoint="/"} < 0.15
        for: 30m
        labels: {tier: email}
        annotations:
          summary: "Main disk has {{ $value | humanizePercentage }} left."

      - alert: MemoryLow
        expr: node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes < 0.10
        for: 15m
        labels: {tier: email}
        annotations:
          summary: "{{ $value | humanizePercentage }} of memory left. On web2 this is how Ringman died on July 23."

      - alert: ClockOff
        expr: node_timex_sync_status == 0
        for: 1h
        labels: {tier: email}
        annotations:
          summary: "This server's clock is not being kept in step. A clock a minute out will set off false picture alarms."

      - alert: PhoneServiceFailing
        expr: sum by (integration) (increase(alertmanager_notifications_failed_total{integration="pushover"}[15m])) > 0
        for: 2m
        keep_firing_for: 1h
        labels: {tier: email}
        annotations:
          summary: "mon1 tried to ring a phone through Pushover and could not. Find out which alarm it was and whether anybody heard."

  # ---------------------------------------------------------------------------
  # The heartbeat. Always firing. Alertmanager passes it to Healthchecks.io every
  # 30 seconds. When it stops arriving (uplink lost, rack dark, mon1 or either
  # program dead) Healthchecks.io rings everybody from outside the building.
  # Do not silence this one.
  # ---------------------------------------------------------------------------
  - name: heartbeat
    rules:
      - alert: Watchdog
        expr: vector(1)
        labels: {tier: heartbeat}
        annotations:
          summary: "Always on. Proof that mon1 is working and can reach the outside."
```

## 1 New setup for mon1/etc/prometheus/tests/rules\_test.yml

[Open the file](output/1%20New%20setup%20for%20mon1/etc/prometheus/tests/rules_test.yml) · YAML, 10 KB

```
# Run with:  promtool test rules /etc/prometheus/tests/rules_test.yml
# Small made-up incidents, each with the answer we want. Times count from zero.

rule_files:
  - ../rules.yml

evaluation_interval: 5s

tests:

  - name: bidding down during an open sale rings in under three minutes, a short stumble does not
    interval: 15s
    input_series:
      - series: 'ringman_sale_open{barn="boyerbend"}'
        values: '1x200'
      - series: 'ringman_sale_open{barn="crossk"}'
        values: '1x200'
      - series: 'ringman_sale_open{barn="aspinwall"}'
        values: '0+0x200'
      # down for good from 10:00
      - series: 'probe_success{job="bidding", barn="boyerbend"}'
        values: '1x39 0+0x100'
      # eight failed checks, then fine
      - series: 'probe_success{job="bidding", barn="crossk"}'
        values: '1x39 0+0x7 1x100'
      # down, but no sale
      - series: 'probe_success{job="bidding", barn="aspinwall"}'
        values: '1x39 0+0x100'
    promql_expr_test:
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="sale", barn!=""})
        eval_time: 12m
        exp_samples: []
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="sale", barn!=""})
        eval_time: 12m10s
        exp_samples:
          - labels: '{alertname="BiddingDown", barn="boyerbend"}'
            value: 1
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="email", alertname="BiddingOutLong"})
        eval_time: 21m
        exp_samples:
          - labels: '{alertname="BiddingOutLong", barn="boyerbend"}'
            value: 1
          - labels: '{alertname="BiddingOutLong", barn="aspinwall"}'
            value: 1

  - name: bidders thrown out and let back in (August 4) rings
    interval: 15s
    input_series:
      - series: 'ringman_sale_open{barn="boyerbend"}'
        values: '1x200'
      - series: 'probe_success{job="bidding", barn="boyerbend"}'
        values: '1x39 0+0x2 1x3 0+0x3 1x2 0+0x2 1x4 0+0x3 1x100'
    promql_expr_test:
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="sale", barn!=""})
        eval_time: 12m45s
        exp_samples:
          - labels: '{alertname="BiddingDown", barn="boyerbend"}'
            value: 1

  - name: Ringman dies in the middle of a sale (July 23) and we still know a sale was on
    interval: 15s
    input_series:
      - series: 'ringman_sale_open{barn="hatcreek"}'
        values: '1x39 stale'
      - series: 'ringman_sale_open{barn="aspinwall"}'
        values: '0+0x39 stale'
      - series: 'probe_success{job="bidding", barn="hatcreek"}'
        values: '1x39 0+0x100'
      - series: 'probe_success{job="bidding", barn="aspinwall"}'
        values: '1x39 0+0x100'
    promql_expr_test:
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="sale", barn!=""})
        eval_time: 20m
        exp_samples:
          - labels: '{alertname="BiddingDown", barn="hatcreek"}'
            value: 1

  - name: Ringman already dead when the hour before a sale begins (August 31) rings at once, and only for that barn
    interval: 15s
    input_series:
      - series: 'srss_sale_watch_from_seconds{barn="buffaloridge", sale="a", type="ring"}'
        values: '3600x800'
      - series: 'srss_sale_watch_until_seconds{barn="buffaloridge", sale="a", type="ring"}'
        values: '30000x800'
      - series: 'srss_sale_watch_from_seconds{barn="aspinwall", sale="b", type="ring"}'
        values: '7200x800'
      - series: 'srss_sale_watch_until_seconds{barn="aspinwall", sale="b", type="ring"}'
        values: '30000x800'
      - series: 'probe_success{job="bidding", barn="buffaloridge"}'
        values: '0+0x800'
      - series: 'probe_success{job="bidding", barn="aspinwall"}'
        values: '0+0x800'
    promql_expr_test:
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="sale", barn!=""})
        eval_time: 59m
        exp_samples: []
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="sale", barn!=""})
        eval_time: 60m10s
        exp_samples:
          - labels: '{alertname="BiddingDown", barn="buffaloridge"}'
            value: 1
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="sale", barn!=""})
        eval_time: 120m10s
        exp_samples:
          - labels: '{alertname="BiddingDown", barn="buffaloridge"}'
            value: 1
          - labels: '{alertname="BiddingDown", barn="aspinwall"}'
            value: 1

  - name: a sale that has been closed is no longer watched, even inside its calendar hours
    interval: 15s
    input_series:
      - series: 'srss_sale_watch_from_seconds{barn="westfork", sale="a", type="ring"}'
        values: '60x400'
      - series: 'srss_sale_watch_until_seconds{barn="westfork", sale="a", type="ring"}'
        values: '30000x400'
      - series: 'ringman_sale_open{barn="westfork"}'
        values: '1x80 0+0x300'
      - series: 'ringman_last_sale_closed_timestamp_seconds{barn="westfork"}'
        values: '0+0x80 1205x300'
    promql_expr_test:
      - expr: srss:sale_time
        eval_time: 19m
        exp_samples:
          - labels: 'srss:sale_time{barn="westfork"}'
            value: 1
      - expr: srss:sale_time
        eval_time: 21m
        exp_samples: []

  - name: frozen picture rings, a Break does not, a timed online sale has no picture to lose
    interval: 15s
    input_series:
      - series: 'ringman_sale_open{barn="bigsioux"}'
        values: '1x200'
      - series: 'ringman_sale_open{barn="hatcreek"}'
        values: '1x200'
      - series: 'ringman_sale_open{barn="elkhornfork"}'
        values: '1x200'
      - series: 'ringman_sale_on_break{barn="bigsioux"}'
        values: '0+0x200'
      - series: 'ringman_sale_on_break{barn="elkhornfork"}'
        values: '0+0x46 1x100'
      - series: 'srss_sale_watch_from_seconds{barn="hatcreek", sale="t", type="timed"}'
        values: '0+0x200'
      - series: 'srss_sale_watch_until_seconds{barn="hatcreek", sale="t", type="timed"}'
        values: '99999x200'
      # picture stops at 10:00. The player would still say LIVE.
      - series: 'hls_last_segment_timestamp_seconds{barn="bigsioux"}'
        values: '0+15x40 600x100'
      - series: 'hls_last_segment_timestamp_seconds{barn="elkhornfork"}'
        values: '0+15x40 600x100'
      - series: 'hls_last_segment_timestamp_seconds{barn="hatcreek"}'
        values: '0+0x200'
    promql_expr_test:
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="sale"})
        eval_time: 14m
        exp_samples: []
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="sale", barn!=""})
        eval_time: 14m15s
        exp_samples:
          - labels: '{alertname="PictureStopped", barn="bigsioux"}'
            value: 1

  - name: website down ten minutes
    interval: 15s
    input_series:
      - series: 'probe_success{job="website", barn="threerivers"}'
        values: '1x19 0+0x100'
      - series: 'probe_success{job="website", barn="crossk"}'
        values: '1x19 0+0x14 1x100'
    promql_expr_test:
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="day"})
        eval_time: 14m
        exp_samples: []
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", tier="day"})
        eval_time: 15m15s
        exp_samples:
          - labels: '{alertname="WebsiteDown", barn="threerivers"}'
            value: 1

  - name: all websites and all bidding down at once goes to everybody
    interval: 15s
    input_series:
      - series: 'probe_success{job="website", barn="crossk"}'
        values: '1x19 0+0x100'
      - series: 'probe_success{job="website", barn="westfork"}'
        values: '1x19 0+0x100'
      - series: 'probe_success{job="bidding", barn="crossk"}'
        values: '1x19 0+0x100'
      - series: 'probe_success{job="bidding", barn="westfork"}'
        values: '1x19 0+0x100'
    promql_expr_test:
      - expr: count(ALERTS{alertstate="firing", tier="everyone"})
        eval_time: 9m
        exp_samples: []
      - expr: count(ALERTS{alertstate="firing", tier="everyone"})
        eval_time: 10m15s
        exp_samples:
          - labels: '{}'
            value: 1

  - name: new certificate on disk but the old one still being handed out (October 3)
    interval: 15s
    input_series:
      - series: 'probe_ssl_earliest_cert_expiry{job="website", barn="threerivers", instance="https://www.threeriverssheepandgoat.com/"}'
        values: '9000000x400'
      - series: 'cert_file_not_after_seconds{name="www.threeriverssheepandgoat.com", instance="10.20.0.11:9100"}'
        values: '19000000x400'
      - series: 'probe_ssl_earliest_cert_expiry{job="website", barn="westfork", instance="https://www.westforkfeederpigs.com/"}'
        values: '19000000x400'
      - series: 'cert_file_not_after_seconds{name="www.westforkfeederpigs.com", instance="10.20.0.11:9100"}'
        values: '19000000x400'
    promql_expr_test:
      - expr: count by (alertname, name) (ALERTS{alertstate="firing", tier="email", name!=""})
        eval_time: 40m
        exp_samples:
          - labels: '{alertname="CertNotLoaded", name="www.threeriverssheepandgoat.com"}'
            value: 1

  - name: market report not up an hour before it is due
    interval: 1m
    input_series:
      - series: 'srss_sale_watch_from_seconds{barn="westfork", sale="a", type="ring"}'
        values: '600x300'
      - series: 'srss_report_due_timestamp_seconds{barn="westfork", sale="a", type="ring"}'
        values: '10800x300'
      - series: 'ringman_last_sale_closed_timestamp_seconds{barn="westfork"}'
        values: '0+0x60 3600x240'
      - series: 'ringman_report_posted_timestamp_seconds{barn="westfork"}'
        values: '30x300'
      - series: 'srss_sale_watch_from_seconds{barn="crossk", sale="a", type="ring"}'
        values: '600x300'
      - series: 'srss_report_due_timestamp_seconds{barn="crossk", sale="a", type="ring"}'
        values: '10800x300'
      - series: 'ringman_last_sale_closed_timestamp_seconds{barn="crossk"}'
        values: '0+0x60 3600x240'
      - series: 'ringman_report_posted_timestamp_seconds{barn="crossk"}'
        values: '30x100 6000x200'
    promql_expr_test:
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", alertname="MarketReportLate"})
        eval_time: 119m
        exp_samples: []
      - expr: count by (alertname, barn) (ALERTS{alertstate="firing", alertname="MarketReportLate"})
        eval_time: 125m
        exp_samples:
          - labels: '{alertname="MarketReportLate", barn="westfork"}'
            value: 1
```

## 1 New setup for mon1/INSTALL.txt

[Open the file](output/1%20New%20setup%20for%20mon1/INSTALL.txt) · text, 9 KB

```
NEW MONITORING ON MON1 - STEPS FOR BRYAN

Switch on Monday, October 19. Start at 6:00 am and be done by 7:45. Buffalo Ridge
sells at 9:00, so the agreement has us watching it from 8:00.
If it is not right by 7:45, put the old files back (step 8) and tell Janet and Tunde.

The folders here are laid out like mon1 itself:
  etc/prometheus/        prometheus.yml, rules.yml, blackbox.yml
  etc/prometheus/calendar/sales.csv         every sale, October 12 to December 19
  etc/prometheus/tests/rules_test.yml       made-up incidents with the right answers
  etc/alertmanager/      alertmanager.yml, templates/srss.tmpl
  etc/cron.d/srss-calendar                  picks up calendar changes every 10 minutes
  usr/local/bin/         make_sale_calendar.py, check_mon1.py
  var/lib/node_exporter/textfile/           the calendar, already made

I have called the services prometheus, alertmanager and blackbox_exporter. If yours
are named differently (systemctl list-units | grep -i -E 'prom|alert|blackbox'),
use your names.


PART 1 - FRIDAY OR THE WEEKEND. Nothing changes until something is restarted.

1. Save what is there now.
     sudo mkdir -p /root/mon1-before
     sudo cp -a /etc/prometheus /etc/alertmanager /root/mon1-before/

2. Copy the new files in. From inside this folder:
     sudo cp -r etc usr var /
     sudo chmod 755 /usr/local/bin/make_sale_calendar.py /usr/local/bin/check_mon1.py
     sudo chown root:root /etc/cron.d/srss-calendar && sudo chmod 644 /etc/cron.d/srss-calendar
     sudo chmod -R a+rX /etc/prometheus /etc/alertmanager/templates /etc/alertmanager/alertmanager.yml
   Then copies of the Pushover keys without the line end. The key files are 31 bytes
   for a 30-letter key, and Alertmanager may send that extra character along, which
   Pushover would refuse:
     sudo sh -c 'cd /etc/alertmanager/secrets
       for k in pushover_token pushover_duty pushover_everyone; do
         tr -d "\r\n" < $k > $k.clean
         chown alertmanager:alertmanager $k.clean; chmod 400 $k.clean
       done; ls -l *.clean'
   All three should be 30 bytes.

3. Check the files. DO NOT GO ON unless every one of these passes. They have been
   replayed against the summer's history with a stand-in program, but not yet through
   the real promtool and amtool, which were not to hand.
     promtool check config /etc/prometheus/prometheus.yml
     promtool test rules /etc/prometheus/tests/rules_test.yml
     amtool check-config /etc/alertmanager/alertmanager.yml
     blackbox_exporter --config.file=/etc/prometheus/blackbox.yml --config.check
     python3 /usr/local/bin/make_sale_calendar.py        (lists 108 sales)
   And who gets a daytime alarm - should print duty_phone,email :
     amtool config routes test --config.file=/etc/alertmanager/alertmanager.yml \
       tier=day alertname=WebsiteDown

4. On healthchecks.io:
   a. The spare check (ends 90f35). Name: "EVERYTHING OFF THE AIR, or mon1 is dead".
      Period 1 minute, grace 1 minute. Turn on Pushover "everyone" at Emergency
      priority for down and lowest for up, and tech@. It stays quiet until the first heartbeat arrives.
   b. The nightly dump check. Turn OFF Pushover, leave tech@ on. As it stands, a
      missed backup wakes all of us at 2 am.
   On pushover.com: "duty" holds one person. "everyone" holds you, Tunde, Amber and
   Juan, plus Janet if she wants it.
   On each phone: in the Pushover app, allow emergency/critical alerts to break
   through silent mode and Do Not Disturb.


PART 2 - MONDAY, OCTOBER 19

5. 6:00 am. Switch.
     sudo systemctl restart blackbox_exporter prometheus alertmanager
     systemctl status blackbox_exporter prometheus alertmanager
   Wait six minutes, then
     python3 /usr/local/bin/check_mon1.py
   It must end with ALL GOOD. It also lists what is wrong right now. Expect to see
   CertExpiring for bid and stream, CertNotLoaded for Cross K and Elkhorn Fork, and
   MarketReportLate for Danish Hills, unless somebody has fixed those.

6. Prove it rings. Warn whoever holds the duty phone and everybody else first. (Ask
   Evelyn to move "duty" to Tunde by 7:45 today. Until then it is still Amber.)

   a. One phone, one message. On mon1:
        amtool --alertmanager.url=http://127.0.0.1:9093 alert add \
          alertname=BiddingDown tier=sale barn=boyerbend test=yes
      The duty phone, and no other, rings within half a minute: "TEST. BIDDING DOWN:
      Boyer Bend". Put it on silent first. It should ring anyway, and keep ringing
      each minute until it is acknowledged.
   b. Second barn. Within five minutes, the same again with barn=grandriver. One new
      message that names both barns. A quiet "Over" follows about five minutes later.
   c. Everybody.
        amtool --alertmanager.url=http://127.0.0.1:9093 alert add \
          alertname=EverythingDown tier=everyone test=yes
      All phones ring.
   d. The whole chain, bidding. Nobody is selling yet, so this is safe until 8:00.
      Add a pretend sale to /etc/prometheus/calendar/sales.csv:
        danishhills,ring,2026-10-19 07:00,,America/Chicago,1,DRILL
      and run make_sale_calendar.py. Then in /etc/hosts ON MON1 ONLY, change the
      address for bid.soldierriversales.com to 127.0.0.1. Bidders are not touched,
      only mon1's view. Inside three minutes the duty phone says BIDDING DOWN: Danish
      Hills, and no other barn. PUT /etc/hosts BACK, take the DRILL line out, run
      make_sale_calendar.py again.
   e. The 7 o'clock rule, website. At about 6:45 change the address for
      www.threeriverssheepandgoat.com in mon1's /etc/hosts to 127.0.0.1. At 6:56 an
      email comes. At 7:00 the phone rings WEBSITE DOWN: Three Rivers. Put it back.
   f. The outside alarm.
        sudo systemctl stop alertmanager
      Within two to three minutes all phones ring from Healthchecks.io. Then
        sudo systemctl start alertmanager

7. Run check_mon1.py once more (six minutes after the last restart). ALL GOOD, and
   /etc/hosts and sales.csv back as they were? Tell Janet, Tunde and Evelyn it is live.

8. To go back to the old setup:
     sudo rm /etc/cron.d/srss-calendar
     sudo cp -a /root/mon1-before/prometheus /root/mon1-before/alertmanager /etc/
     sudo systemctl restart blackbox_exporter prometheus alertmanager
   and pause the spare check on healthchecks.io.


PART 3 - NOT ON MON1, BUT NEEDED. In order of urgency.

A. stream1, by Friday October 23: the recordings disk will not hold calf run. At 3.1 GB
   per hour of sale and 45 days kept it is full between October 24 and 28, and the
   picture stops for every barn when it fills. The peak in mid to late November needs
   about 1,550 to 1,850 GB and we have 1,314, so allow 700 GB more. The sums are in the
   workbook, "Disk forecast". Janet has been asked to decide. If new space cannot be in
   by the 23rd, move the oldest recordings to db1 for a few days (it had 208 GB free on
   October 12; leave it at least 60).
   Do not shorten the purge below 45 days. That is agreement 6.1.

B. web1, now: nginx is still handing out the old certificates for Elkhorn Fork (good
   until Nov 4, 9:13 pm Central) and Cross K (Nov 8, 7:46 am). The new ones are on the
   disk. This is October 3 all over again. Fix today, and for good:
     sudo systemctl reload nginx
     printf '#!/bin/sh\nsystemctl reload nginx\n' | sudo tee /etc/letsencrypt/renewal-hooks/deploy/reload-nginx
     sudo chmod 755 /etc/letsencrypt/renewal-hooks/deploy/reload-nginx
   All the other barns renew between now and November 28 and each would do the same.

C. db1, before Friday November 6: the nightly dump locks the whole database, so every
   barn's bidding is off from 2:10 am for over three minutes, and longer every month
   (a minute and a half in July). In a timed sale that is a real outage and the phone
   will ring for it. All our tables are InnoDB, so in /usr/local/bin/dump_all.sh change
     --lock-all-tables     to     --single-transaction --quick
   (The two do not work together, so take the old one out.) Try it by day with no sale
   on and watch check_mon1.py's bidding line stay good. After November 1 it runs at
   1:10 am our time.

D. web2 and stream1, about the end of October: put on the new *.soldierriversales.com
   certificate as soon as Evelyn has it, and reload. The old one dies Saturday,
   November 14, 5:59 pm. If it is still in place on November 4, the phone rings.

E. The card for the duty phone has a blank for the Loess Bluffs support number. I did not have it.
   Write it in before anybody tapes one up.

F. Your Sunday 9:20 pm Ringman restarts: not on November 8, November 22 or December 6.
   A timed sale is open (agreement 7.1), and the duty phone would ring.


LIVING WITH IT

Calendar change or a new sale: edit /etc/prometheus/calendar/sales.csv, barn's own local
time, then run make_sale_calendar.py to see that it took (cron does it anyway within ten
minutes). A mistake leaves the old calendar in force and sends an email. January's dates
go in here too, before January 4.

Working on mon1 itself, or rebooting it: pause the spare check on healthchecks.io first,
or everybody's phone rings. Un-pause it after.

New barn: prometheus.yml (three places), blackbox.yml, templates/srss.tmpl (two lists),
BARNS in make_sale_calendar.py, and the numbers in check_mon1.py.

Theme change on the websites: "barn-<code>" must stay in the <body> tag.

Why not the old text addresses: the email-to-text ones never reached the AT&T phones.
Why not the Ringman text service as a backup: it runs on web2 beside Ringman, so it is
likely to be down at the same moment, and I could not tell whose phones it would text.
```

## 1 New setup for mon1/usr/local/bin/check\_mon1.py

[Open the file](output/1%20New%20setup%20for%20mon1/usr/local/bin/check_mon1.py) · Python code, 5 KB

```
#!/usr/bin/env python3
"""Is mon1 seeing everything it should? Run on mon1 after any change:  python3 check_mon1.py

Only reads. Rings nobody. Prints ok or FAIL for each thing, then what is wrong right now.
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

PROM, AM, BLACKBOX = "http://127.0.0.1:9090", "http://127.0.0.1:9093", "http://127.0.0.1:9115"
if len(sys.argv) > 1:                       # for trying the script out somewhere else
    PROM = AM = BLACKBOX = sys.argv[1]
failures = 0


def get(url):
    with urllib.request.urlopen(url, timeout=15) as r:
        return r.read().decode()


def ask(expr):
    d = json.loads(get(PROM + "/api/v1/query?" + urllib.parse.urlencode({"query": expr})))
    return [(x["metric"], float(x["value"][1])) for x in d["data"]["result"]]


def check(what, test):
    global failures
    try:
        good, detail = test()
    except Exception as e:                  # anything unexpected is a failed check, not a crash
        good, detail = False, f"{type(e).__name__}: {e}"
    failures += not good
    print(f"{'ok  ' if good else 'FAIL'}  {what}{'' if good else '   <-- ' + str(detail)}")


def count(expr, want):
    def test():
        got = ask(f"count({expr})")
        n = int(got[0][1]) if got else 0
        return n == want, f"expected {want}, got {n}"
    return test


def all_up():
    down = [m.get("instance") for m, v in ask("up") if v != 1]
    n = len(ask("up"))
    return not down and n == 44, f"{n} of 44 targets known, not answering: {down or 'none'}"


def page_test(site, module, want):
    def test():
        q = urllib.parse.urlencode({"target": site, "module": module})
        got = [l for l in get(f"{BLACKBOX}/probe?{q}").splitlines() if l.startswith("probe_success")]
        return got == [f"probe_success {want}"], got
    return test


def receivers():
    got = sorted(r["name"] for r in json.loads(get(AM + "/api/v2/receivers")))
    return got == ["duty_phone", "email", "everyone_phones", "healthchecks"], got


def heartbeat():
    sent = ask('sum(increase(alertmanager_notifications_total{integration="webhook"}[5m]))')
    bad = ask('sum(increase(alertmanager_notifications_failed_total{integration="webhook"}[5m]))')
    s, b = (sent[0][1] if sent else 0), (bad[0][1] if bad else 0)
    return s >= 5 and b == 0, f"{s:.0f} sent and {b:.0f} failed in five minutes (wait five minutes after a restart and try again)"


def next_sale():
    now = time.time()
    later = sorted((v, m["barn"]) for m, v in ask("srss_sale_watch_from_seconds") if v > now)
    if not later:
        return False, "no sales ahead of us in the calendar"
    when = datetime.fromtimestamp(later[0][0], ZoneInfo("America/Chicago"))
    print(f"      next barn to be watched: {later[0][1]}, from {when:%a %b %d %I:%M %p} Central")
    return True, ""


check("every target is answering (44)", all_up)
check("12 websites up, each showing its own page", count('probe_success{job="website"} == 1', 12))
check("12 bidding checks good", count('probe_success{job="bidding"} == 1', 12))
check("Ringman tells us about 12 barns", count("ringman_sale_open", 12))
check("video times for 11 barns", count("hls_last_segment_timestamp_seconds", 11))
check("certificate files for 12 websites", count("cert_file_not_after_seconds", 12))
check("recordings disk is visible", count('node_filesystem_avail_bytes{mountpoint="/srv/recordings"}', 1))
check("sale calendar is loaded", next_sale)
check("sale calendar has no mistakes", count("srss_calendar_problem == 0", 1))
check("Aspinwall's page passes as Aspinwall", page_test("https://www.aspinwalllivestock.com/", "site_aspinwall", 1))
check("Aspinwall's page FAILS as Three Rivers (August 20)", page_test("https://www.aspinwalllivestock.com/", "site_threerivers", 0))
check("Alertmanager has the new settings", receivers)
check("the heartbeat alert is on", count('ALERTS{alertname="Watchdog",alertstate="firing"}', 1))
check("heartbeats are leaving the building", heartbeat)

try:
    print("\nAlarms on right now (Watchdog left out):")
    now_on = [m for m, v in ask('ALERTS{alertstate="firing",alertname!="Watchdog"}')]
    for m in sorted(now_on, key=lambda m: (m["tier"], m["alertname"])):
        where = m.get("barn") or m.get("name") or m.get("host") or m.get("what") or ""
        print(f"  {m['tier']:9}{m['alertname']:22}{where}")
    if not now_on:
        print("  none")
except Exception as e:
    print(f"  could not ask: {e}")
print(f"\n{'ALL GOOD' if not failures else str(failures) + ' FAILED'}")
sys.exit(1 if failures else 0)
```

## 1 New setup for mon1/usr/local/bin/make\_sale\_calendar.py

[Open the file](output/1%20New%20setup%20for%20mon1/usr/local/bin/make_sale_calendar.py) · Python code, 6 KB

```
#!/usr/bin/env python3
"""Turn the sale calendar (sales.csv) into numbers Prometheus can use.

  make_sale_calendar.py            read sales.csv and write the calendar for mon1
  make_sale_calendar.py --check    read it, say what is wrong or list the sales, write nothing

Runs from cron every ten minutes, so normally you only edit
/etc/prometheus/calendar/sales.csv and wait. One line per sale:

  barn,type,start_local,close_local,timezone,hours,what
  hatcreek,ring,2026-10-29 08:30,,America/Denver,11,Feature calf sale
  hatcreek,timed,2026-11-20 08:00,2026-11-23 20:00,America/Denver,,Bred heifers

Times are the BARN'S OWN local time. Daylight saving is worked out here.
If there is a mistake anywhere the old calendar is left alone, and an email goes out.
Needs nothing but Python 3.9 or newer.
"""
import argparse
import csv
import os
import sys
import tempfile
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

BARNS = {
    "aspinwall", "bigsioux", "boyerbend", "buffaloridge", "crossk", "danishhills",
    "elkhornfork", "grandriver", "hatcreek", "soldiervalley", "threerivers", "westfork",
}
ZONES = {"America/Chicago", "America/Denver"}
CENTRAL = ZoneInfo("America/Chicago")
CSV = "/etc/prometheus/calendar/sales.csv"
OUTDIR = "/var/lib/node_exporter/textfile"
COLUMNS = ["barn", "type", "start_local", "close_local", "timezone", "hours", "what"]


def local(text, zone):
    t = datetime.strptime(text.strip(), "%Y-%m-%d %H:%M")
    return t.replace(tzinfo=ZoneInfo(zone))


def report_due(day):
    """Noon Central on the next business day, Monday to Friday (agreement 1.4, 5.5)."""
    day += timedelta(days=1)
    while day.weekday() > 4:
        day += timedelta(days=1)
    return datetime.combine(day, time(12, 0), tzinfo=CENTRAL)


def read(path):
    sales, problems, seen = [], [], set()
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            return [], [f"first line must be: {','.join(COLUMNS)}"]
        for row in reader:
            n = reader.line_num
            try:
                barn, kind, zone = row["barn"].strip(), row["type"].strip(), row["timezone"].strip()
                if not barn or barn.startswith("#"):
                    continue
                if barn not in BARNS:
                    raise ValueError(f"no barn called {barn!r}")
                if zone not in ZONES:
                    raise ValueError("timezone must be America/Chicago or America/Denver")
                start = local(row["start_local"], zone)
                if kind == "ring":
                    hours = float(row["hours"])
                    if not 0 < hours <= 16:
                        raise ValueError("hours must be between 1 and 16")
                    watch_from = start.timestamp() - 3600          # agreement 1.3
                    watch_until = start.timestamp() + hours * 3600
                    due = report_due(start.date())
                elif kind == "timed":
                    close = local(row["close_local"], zone)
                    if close <= start:
                        raise ValueError("close_local is not after start_local")
                    watch_from = start.timestamp()
                    watch_until = close.timestamp() + 1800         # soft close
                    due = None                                     # 5.5 is ring sales only
                else:
                    raise ValueError("type must be ring or timed")
                name = start.strftime("%Y-%m-%d")
                if (barn, name) in seen:
                    name = start.strftime("%Y-%m-%d_%H%M")
                if (barn, name) in seen:
                    raise ValueError("this sale is in the file twice")
                seen.add((barn, name))
                sales.append((barn, name, kind, int(watch_from), int(watch_until), due, start, row["what"] or ""))
            except (ValueError, KeyError, AttributeError, TypeError) as e:
                problems.append(f"line {n}: {e}")
    if not sales and not problems:
        problems.append("there are no sales in the file")
    return sales, problems


def write(path, text):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".calendar")
    with os.fdopen(fd, "w") as f:
        f.write(text)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


def render(sales):
    out = []
    for metric, text, pick in (
        ("srss_sale_watch_from_seconds", "When Sale Time begins (agreement 1.3).", 3),
        ("srss_sale_watch_until_seconds", "When to stop expecting a sale that never opened.", 4),
    ):
        out += [f"# HELP {metric} {text}", f"# TYPE {metric} gauge"]
        out += [f'{metric}{{barn="{s[0]}",sale="{s[1]}",type="{s[2]}"}} {s[pick]}' for s in sales]
    metric = "srss_report_due_timestamp_seconds"
    out += [f"# HELP {metric} Market report due, noon Central next business day (agreement 5.5).", f"# TYPE {metric} gauge"]
    out += [f'{metric}{{barn="{s[0]}",sale="{s[1]}",type="{s[2]}"}} {int(s[5].timestamp())}' for s in sales if s[5]]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", default=CSV)
    ap.add_argument("--outdir", default=OUTDIR)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    try:
        sales, problems = read(a.csv)
    except OSError as e:
        sales, problems = [], [str(e)]
    if not a.check:
        write(os.path.join(a.outdir, "srss_calendar_status.prom"),
              "# HELP srss_calendar_problem 1 if sales.csv could not be used.\n"
              "# TYPE srss_calendar_problem gauge\n"
              f"srss_calendar_problem {1 if problems else 0}\n")
    if problems:
        print("sales.csv was NOT used. The calendar from before is still in force.", *problems, sep="\n  ", file=sys.stderr)
        return 1
    if not a.check:
        write(os.path.join(a.outdir, "srss_calendar.prom"), render(sales))
    if not a.quiet:
        for s in sorted(sales, key=lambda s: s[3]):
            c = datetime.fromtimestamp(s[3], CENTRAL)
            print(f"{s[0]:14}{s[2]:6} starts {s[6]:%a %b %d %I:%M %p} {s[6].tzname()}   watched from {c:%a %I:%M %p} {c.tzname()}   {s[7]}")
        print(f"{len(sales)} sales")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## 1 New setup for mon1/var/lib/node\_exporter/textfile/srss\_calendar.prom

[Open the file](output/1%20New%20setup%20for%20mon1/var/lib/node_exporter/textfile/srss_calendar.prom) · PROM file, 29 KB

```
# HELP srss_sale_watch_from_seconds When Sale Time begins (agreement 1.3).
# TYPE srss_sale_watch_from_seconds gauge
srss_sale_watch_from_seconds{barn="danishhills",sale="2026-10-09",type="ring"} 1791563400
srss_sale_watch_from_seconds{barn="buffaloridge",sale="2026-10-12",type="ring"} 1791813600
srss_sale_watch_from_seconds{barn="aspinwall",sale="2026-10-12",type="ring"} 1791817200
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-10-13",type="ring"} 1791903600
srss_sale_watch_from_seconds{barn="boyerbend",sale="2026-10-13",type="ring"} 1791907200
srss_sale_watch_from_seconds{barn="bigsioux",sale="2026-10-14",type="ring"} 1791986400
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-10-14",type="ring"} 1791993600
srss_sale_watch_from_seconds{barn="westfork",sale="2026-10-15",type="ring"} 1792072800
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-10-15",type="ring"} 1792076400
srss_sale_watch_from_seconds{barn="crossk",sale="2026-10-16",type="ring"} 1792159200
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-10-17",type="ring"} 1792245600
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-10-17",type="ring"} 1792249200
srss_sale_watch_from_seconds{barn="buffaloridge",sale="2026-10-19",type="ring"} 1792414800
srss_sale_watch_from_seconds{barn="aspinwall",sale="2026-10-19",type="ring"} 1792422000
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-10-20",type="ring"} 1792504800
srss_sale_watch_from_seconds{barn="boyerbend",sale="2026-10-20",type="ring"} 1792512000
srss_sale_watch_from_seconds{barn="bigsioux",sale="2026-10-21",type="ring"} 1792587600
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-10-21",type="ring"} 1792598400
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-10-22",type="ring"} 1792675800
srss_sale_watch_from_seconds{barn="crossk",sale="2026-10-23",type="ring"} 1792764000
srss_sale_watch_from_seconds{barn="danishhills",sale="2026-10-23",type="ring"} 1792773000
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-10-24",type="ring"} 1792850400
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-10-24",type="ring"} 1792850400
srss_sale_watch_from_seconds{barn="buffaloridge",sale="2026-10-26",type="ring"} 1793019600
srss_sale_watch_from_seconds{barn="aspinwall",sale="2026-10-26",type="ring"} 1793023200
srss_sale_watch_from_seconds{barn="boyerbend",sale="2026-10-27",type="ring"} 1793109600
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-10-27",type="ring"} 1793109600
srss_sale_watch_from_seconds{barn="bigsioux",sale="2026-10-28",type="ring"} 1793192400
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-10-28",type="ring"} 1793199600
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-10-29",type="ring"} 1793280600
srss_sale_watch_from_seconds{barn="westfork",sale="2026-10-29",type="ring"} 1793282400
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-10-29",type="ring"} 1793314800
srss_sale_watch_from_seconds{barn="crossk",sale="2026-10-30",type="ring"} 1793368800
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-10-31",type="ring"} 1793455200
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-10-31",type="ring"} 1793455200
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-11-01",type="ring"} 1793559600
srss_sale_watch_from_seconds{barn="buffaloridge",sale="2026-11-02",type="ring"} 1793628000
srss_sale_watch_from_seconds{barn="aspinwall",sale="2026-11-02",type="ring"} 1793631600
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-11-03",type="ring"} 1793718000
srss_sale_watch_from_seconds{barn="boyerbend",sale="2026-11-03",type="ring"} 1793725200
srss_sale_watch_from_seconds{barn="bigsioux",sale="2026-11-04",type="ring"} 1793800800
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-11-04",type="ring"} 1793811600
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-11-05",type="ring"} 1793889000
srss_sale_watch_from_seconds{barn="soldiervalley",sale="2026-11-06",type="timed"} 1793973600
srss_sale_watch_from_seconds{barn="crossk",sale="2026-11-06",type="ring"} 1793980800
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-11-07",type="ring"} 1794063600
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-11-07",type="ring"} 1794063600
srss_sale_watch_from_seconds{barn="threerivers",sale="2026-11-07",type="ring"} 1794063600
srss_sale_watch_from_seconds{barn="buffaloridge",sale="2026-11-09",type="ring"} 1794236400
srss_sale_watch_from_seconds{barn="aspinwall",sale="2026-11-09",type="ring"} 1794240000
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-11-10",type="ring"} 1794322800
srss_sale_watch_from_seconds{barn="boyerbend",sale="2026-11-10",type="ring"} 1794330000
srss_sale_watch_from_seconds{barn="bigsioux",sale="2026-11-11",type="ring"} 1794405600
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-11-11",type="ring"} 1794416400
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-11-12",type="ring"} 1794493800
srss_sale_watch_from_seconds{barn="westfork",sale="2026-11-12",type="ring"} 1794495600
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-11-12",type="ring"} 1794528000
srss_sale_watch_from_seconds{barn="crossk",sale="2026-11-13",type="ring"} 1794585600
srss_sale_watch_from_seconds{barn="danishhills",sale="2026-11-13",type="ring"} 1794591000
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-11-14",type="ring"} 1794668400
srss_sale_watch_from_seconds{barn="buffaloridge",sale="2026-11-16",type="ring"} 1794841200
srss_sale_watch_from_seconds{barn="aspinwall",sale="2026-11-16",type="ring"} 1794844800
srss_sale_watch_from_seconds{barn="boyerbend",sale="2026-11-17",type="ring"} 1794927600
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-11-17",type="ring"} 1794931200
srss_sale_watch_from_seconds{barn="bigsioux",sale="2026-11-18",type="ring"} 1795014000
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-11-18",type="ring"} 1795021200
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-11-19",type="ring"} 1795098600
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-11-20",type="timed"} 1795186800
srss_sale_watch_from_seconds{barn="crossk",sale="2026-11-20",type="ring"} 1795190400
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-11-21",type="ring"} 1795273200
srss_sale_watch_from_seconds{barn="buffaloridge",sale="2026-11-23",type="ring"} 1795446000
srss_sale_watch_from_seconds{barn="aspinwall",sale="2026-11-23",type="ring"} 1795449600
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-11-24",type="ring"} 1795536000
srss_sale_watch_from_seconds{barn="boyerbend",sale="2026-11-24",type="ring"} 1795539600
srss_sale_watch_from_seconds{barn="bigsioux",sale="2026-11-25",type="ring"} 1795618800
srss_sale_watch_from_seconds{barn="westfork",sale="2026-11-25",type="ring"} 1795618800
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-11-25",type="ring"} 1795626000
srss_sale_watch_from_seconds{barn="crossk",sale="2026-11-27",type="ring"} 1795795200
srss_sale_watch_from_seconds{barn="buffaloridge",sale="2026-11-30",type="ring"} 1796050800
srss_sale_watch_from_seconds{barn="aspinwall",sale="2026-11-30",type="ring"} 1796054400
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-12-01",type="ring"} 1796137200
srss_sale_watch_from_seconds{barn="boyerbend",sale="2026-12-01",type="ring"} 1796144400
srss_sale_watch_from_seconds{barn="bigsioux",sale="2026-12-02",type="ring"} 1796223600
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-12-02",type="ring"} 1796230800
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-12-03",type="ring"} 1796313600
srss_sale_watch_from_seconds{barn="soldiervalley",sale="2026-12-04",type="timed"} 1796392800
srss_sale_watch_from_seconds{barn="crossk",sale="2026-12-04",type="ring"} 1796400000
srss_sale_watch_from_seconds{barn="threerivers",sale="2026-12-05",type="ring"} 1796482800
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-12-05",type="ring"} 1796486400
srss_sale_watch_from_seconds{barn="buffaloridge",sale="2026-12-07",type="ring"} 1796655600
srss_sale_watch_from_seconds{barn="aspinwall",sale="2026-12-07",type="ring"} 1796659200
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-12-08",type="ring"} 1796745600
srss_sale_watch_from_seconds{barn="boyerbend",sale="2026-12-08",type="ring"} 1796749200
srss_sale_watch_from_seconds{barn="bigsioux",sale="2026-12-09",type="ring"} 1796828400
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-12-09",type="ring"} 1796835600
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-12-10",type="ring"} 1796914800
srss_sale_watch_from_seconds{barn="westfork",sale="2026-12-10",type="ring"} 1796914800
srss_sale_watch_from_seconds{barn="crossk",sale="2026-12-11",type="ring"} 1797004800
srss_sale_watch_from_seconds{barn="danishhills",sale="2026-12-11",type="ring"} 1797010200
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-12-12",type="ring"} 1797087600
srss_sale_watch_from_seconds{barn="buffaloridge",sale="2026-12-14",type="ring"} 1797260400
srss_sale_watch_from_seconds{barn="aspinwall",sale="2026-12-14",type="ring"} 1797264000
srss_sale_watch_from_seconds{barn="grandriver",sale="2026-12-15",type="ring"} 1797350400
srss_sale_watch_from_seconds{barn="boyerbend",sale="2026-12-15",type="ring"} 1797354000
srss_sale_watch_from_seconds{barn="bigsioux",sale="2026-12-16",type="ring"} 1797433200
srss_sale_watch_from_seconds{barn="elkhornfork",sale="2026-12-16",type="ring"} 1797440400
srss_sale_watch_from_seconds{barn="hatcreek",sale="2026-12-17",type="ring"} 1797523200
srss_sale_watch_from_seconds{barn="crossk",sale="2026-12-18",type="ring"} 1797609600
# HELP srss_sale_watch_until_seconds When to stop expecting a sale that never opened.
# TYPE srss_sale_watch_until_seconds gauge
srss_sale_watch_until_seconds{barn="danishhills",sale="2026-10-09",type="ring"} 1791577800
srss_sale_watch_until_seconds{barn="buffaloridge",sale="2026-10-12",type="ring"} 1791838800
srss_sale_watch_until_seconds{barn="aspinwall",sale="2026-10-12",type="ring"} 1791835200
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-10-13",type="ring"} 1791928800
srss_sale_watch_until_seconds{barn="boyerbend",sale="2026-10-13",type="ring"} 1791928800
srss_sale_watch_until_seconds{barn="bigsioux",sale="2026-10-14",type="ring"} 1792011600
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-10-14",type="ring"} 1792015200
srss_sale_watch_until_seconds{barn="westfork",sale="2026-10-15",type="ring"} 1792087200
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-10-15",type="ring"} 1792105200
srss_sale_watch_until_seconds{barn="crossk",sale="2026-10-16",type="ring"} 1792188000
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-10-17",type="ring"} 1792278000
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-10-17",type="ring"} 1792278000
srss_sale_watch_until_seconds{barn="buffaloridge",sale="2026-10-19",type="ring"} 1792450800
srss_sale_watch_until_seconds{barn="aspinwall",sale="2026-10-19",type="ring"} 1792440000
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-10-20",type="ring"} 1792540800
srss_sale_watch_until_seconds{barn="boyerbend",sale="2026-10-20",type="ring"} 1792533600
srss_sale_watch_until_seconds{barn="bigsioux",sale="2026-10-21",type="ring"} 1792623600
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-10-21",type="ring"} 1792620000
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-10-22",type="ring"} 1792715400
srss_sale_watch_until_seconds{barn="crossk",sale="2026-10-23",type="ring"} 1792796400
srss_sale_watch_until_seconds{barn="danishhills",sale="2026-10-23",type="ring"} 1792787400
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-10-24",type="ring"} 1792886400
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-10-24",type="ring"} 1792882800
srss_sale_watch_until_seconds{barn="buffaloridge",sale="2026-10-26",type="ring"} 1793059200
srss_sale_watch_until_seconds{barn="aspinwall",sale="2026-10-26",type="ring"} 1793055600
srss_sale_watch_until_seconds{barn="boyerbend",sale="2026-10-27",type="ring"} 1793142000
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-10-27",type="ring"} 1793149200
srss_sale_watch_until_seconds{barn="bigsioux",sale="2026-10-28",type="ring"} 1793232000
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-10-28",type="ring"} 1793232000
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-10-29",type="ring"} 1793323800
srss_sale_watch_until_seconds{barn="westfork",sale="2026-10-29",type="ring"} 1793296800
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-10-29",type="ring"} 1793332800
srss_sale_watch_until_seconds{barn="crossk",sale="2026-10-30",type="ring"} 1793404800
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-10-31",type="ring"} 1793491200
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-10-31",type="ring"} 1793487600
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-11-01",type="ring"} 1793577600
srss_sale_watch_until_seconds{barn="buffaloridge",sale="2026-11-02",type="ring"} 1793667600
srss_sale_watch_until_seconds{barn="aspinwall",sale="2026-11-02",type="ring"} 1793664000
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-11-03",type="ring"} 1793757600
srss_sale_watch_until_seconds{barn="boyerbend",sale="2026-11-03",type="ring"} 1793746800
srss_sale_watch_until_seconds{barn="bigsioux",sale="2026-11-04",type="ring"} 1793840400
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-11-04",type="ring"} 1793833200
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-11-05",type="ring"} 1793932200
srss_sale_watch_until_seconds{barn="soldiervalley",sale="2026-11-06",type="timed"} 1794277800
srss_sale_watch_until_seconds{barn="crossk",sale="2026-11-06",type="ring"} 1794002400
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-11-07",type="ring"} 1794099600
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-11-07",type="ring"} 1794096000
srss_sale_watch_until_seconds{barn="threerivers",sale="2026-11-07",type="ring"} 1794081600
srss_sale_watch_until_seconds{barn="buffaloridge",sale="2026-11-09",type="ring"} 1794261600
srss_sale_watch_until_seconds{barn="aspinwall",sale="2026-11-09",type="ring"} 1794258000
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-11-10",type="ring"} 1794358800
srss_sale_watch_until_seconds{barn="boyerbend",sale="2026-11-10",type="ring"} 1794351600
srss_sale_watch_until_seconds{barn="bigsioux",sale="2026-11-11",type="ring"} 1794441600
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-11-11",type="ring"} 1794438000
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-11-12",type="ring"} 1794533400
srss_sale_watch_until_seconds{barn="westfork",sale="2026-11-12",type="ring"} 1794510000
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-11-12",type="ring"} 1794546000
srss_sale_watch_until_seconds{barn="crossk",sale="2026-11-13",type="ring"} 1794607200
srss_sale_watch_until_seconds{barn="danishhills",sale="2026-11-13",type="ring"} 1794605400
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-11-14",type="ring"} 1794700800
srss_sale_watch_until_seconds{barn="buffaloridge",sale="2026-11-16",type="ring"} 1794866400
srss_sale_watch_until_seconds{barn="aspinwall",sale="2026-11-16",type="ring"} 1794862800
srss_sale_watch_until_seconds{barn="boyerbend",sale="2026-11-17",type="ring"} 1794960000
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-11-17",type="ring"} 1794956400
srss_sale_watch_until_seconds{barn="bigsioux",sale="2026-11-18",type="ring"} 1795039200
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-11-18",type="ring"} 1795042800
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-11-19",type="ring"} 1795138200
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-11-20",type="timed"} 1795491000
srss_sale_watch_until_seconds{barn="crossk",sale="2026-11-20",type="ring"} 1795212000
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-11-21",type="ring"} 1795305600
srss_sale_watch_until_seconds{barn="buffaloridge",sale="2026-11-23",type="ring"} 1795471200
srss_sale_watch_until_seconds{barn="aspinwall",sale="2026-11-23",type="ring"} 1795467600
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-11-24",type="ring"} 1795561200
srss_sale_watch_until_seconds{barn="boyerbend",sale="2026-11-24",type="ring"} 1795561200
srss_sale_watch_until_seconds{barn="bigsioux",sale="2026-11-25",type="ring"} 1795644000
srss_sale_watch_until_seconds{barn="westfork",sale="2026-11-25",type="ring"} 1795633200
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-11-25",type="ring"} 1795647600
srss_sale_watch_until_seconds{barn="crossk",sale="2026-11-27",type="ring"} 1795816800
srss_sale_watch_until_seconds{barn="buffaloridge",sale="2026-11-30",type="ring"} 1796076000
srss_sale_watch_until_seconds{barn="aspinwall",sale="2026-11-30",type="ring"} 1796072400
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-12-01",type="ring"} 1796169600
srss_sale_watch_until_seconds{barn="boyerbend",sale="2026-12-01",type="ring"} 1796166000
srss_sale_watch_until_seconds{barn="bigsioux",sale="2026-12-02",type="ring"} 1796248800
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-12-02",type="ring"} 1796252400
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-12-03",type="ring"} 1796342400
srss_sale_watch_until_seconds{barn="soldiervalley",sale="2026-12-04",type="timed"} 1796697000
srss_sale_watch_until_seconds{barn="crossk",sale="2026-12-04",type="ring"} 1796421600
srss_sale_watch_until_seconds{barn="threerivers",sale="2026-12-05",type="ring"} 1796500800
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-12-05",type="ring"} 1796511600
srss_sale_watch_until_seconds{barn="buffaloridge",sale="2026-12-07",type="ring"} 1796680800
srss_sale_watch_until_seconds{barn="aspinwall",sale="2026-12-07",type="ring"} 1796677200
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-12-08",type="ring"} 1796770800
srss_sale_watch_until_seconds{barn="boyerbend",sale="2026-12-08",type="ring"} 1796770800
srss_sale_watch_until_seconds{barn="bigsioux",sale="2026-12-09",type="ring"} 1796853600
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-12-09",type="ring"} 1796857200
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-12-10",type="ring"} 1796947200
srss_sale_watch_until_seconds{barn="westfork",sale="2026-12-10",type="ring"} 1796929200
srss_sale_watch_until_seconds{barn="crossk",sale="2026-12-11",type="ring"} 1797026400
srss_sale_watch_until_seconds{barn="danishhills",sale="2026-12-11",type="ring"} 1797024600
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-12-12",type="ring"} 1797116400
srss_sale_watch_until_seconds{barn="buffaloridge",sale="2026-12-14",type="ring"} 1797285600
srss_sale_watch_until_seconds{barn="aspinwall",sale="2026-12-14",type="ring"} 1797282000
srss_sale_watch_until_seconds{barn="grandriver",sale="2026-12-15",type="ring"} 1797375600
srss_sale_watch_until_seconds{barn="boyerbend",sale="2026-12-15",type="ring"} 1797375600
srss_sale_watch_until_seconds{barn="bigsioux",sale="2026-12-16",type="ring"} 1797458400
srss_sale_watch_until_seconds{barn="elkhornfork",sale="2026-12-16",type="ring"} 1797462000
srss_sale_watch_until_seconds{barn="hatcreek",sale="2026-12-17",type="ring"} 1797552000
srss_sale_watch_until_seconds{barn="crossk",sale="2026-12-18",type="ring"} 1797631200
# HELP srss_report_due_timestamp_seconds Market report due, noon Central next business day (agreement 5.5).
# TYPE srss_report_due_timestamp_seconds gauge
srss_report_due_timestamp_seconds{barn="danishhills",sale="2026-10-09",type="ring"} 1791824400
srss_report_due_timestamp_seconds{barn="buffaloridge",sale="2026-10-12",type="ring"} 1791910800
srss_report_due_timestamp_seconds{barn="aspinwall",sale="2026-10-12",type="ring"} 1791910800
srss_report_due_timestamp_seconds{barn="grandriver",sale="2026-10-13",type="ring"} 1791997200

… (the rest is in the original file)
```

## 1 New setup for mon1/var/lib/node\_exporter/textfile/srss\_calendar\_status.prom

[Open the file](output/1%20New%20setup%20for%20mon1/var/lib/node_exporter/textfile/srss_calendar_status.prom) · PROM file, 1 KB

```
# HELP srss_calendar_problem 1 if sales.csv could not be used.
# TYPE srss_calendar_problem gauge
srss_calendar_problem 0
```

## 2 Look back July 13 to October 11.xlsx

[Open the file](output/2%20Look%20back%20July%2013%20to%20October%2011.xlsx) · Excel workbook, 36 KB

**Sheet: Start here**

| Look back: the new alarms against July 13 to October 11, 2026 |   |   |
|---|---|---|
| If the new rules had been running this summer. Times are Central throughout. |   |   |
| The short of it | Number | Where to look |
| Entries in Evelyn's trouble log | 15 | Trouble log |
| ... where a phone would have rung | 13 | The duty phone in twelve, everybody's in one (26-36). Email came first in three (26-40, 26-46, 26-49) |
| ... where only an email would have come | 1 | 26-45, the West Fork market report, before it was late |
| ... where we still would not have been told | 1 | 26-38, a rattling encoder fan |
| Alarms with a time limit in the agreement, one per barn or message | 16 | Trouble log, "Minutes" |
| ... that came inside the limit | 16 | Trouble log, "In time?" |
| Slowest bidding alarm, in minutes (3 allowed) | 2.6 | Trouble log |
| Slowest picture alarm, in minutes (5 allowed) | 4.4 | Trouble log |
| Other times a phone would have gone off, in thirteen weeks | 7 | Other phone alarms. Three were the nightly backup |
| Repeat and early rings for trouble already in the log | 7 | Other phone alarms, second list |
| Rings between 9:30 pm and 6 am | 6 | All at 2:12 am, all the nightly backup in a timed sale. None once it is fixed |
| Emails to tech@, in thirteen weeks | 82 | Emails |
| The telephone call to the sale office is still ours to make. The alarm gets the duty person there with about seven of the ten minutes left. |   |   |
| "Disk forecast" is not about the past. It shows the recordings disk filling up in the last week of October. Please look at that one first. |   |   |

**Sheet: Trouble log**

| Evelyn's trouble log, played back against the new rules |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every entry, July 13 to October 11. Barns that went down separately have their own line, because the agreement counts each barn on its own. Times are Central. "Minutes" runs from the start of trouble to the phone going off. Add a few seconds for delivery. |   |   |   |   |   |   |   |   |   |   |   |
| Green = told inside the time the agreement allows. Yellow = an early warning or email. Red = we would still not have been told. |   |   |   |   |   |   |   |   |   |   |   |
| Log no. | Barn | What happened | Trouble began | Told? | Who | Told at | Minutes | Agreement allows (min) | In time? | What happened at the time | Notes |
| 26-31 | Hat Creek, West Fork | Ringman quit in the middle of both sales | 2026-07-23 12:42 | Phone | Duty phone only | 2026-07-23 12:44 | 2.5 | 3 | Yes | Hat Creek called us at 12:50. No text ever reached Amber. | One message naming both barns. |
| 26-33 | Boyer Bend | Bidders thrown out and let back in, 1:05 to 1:31 | 2026-08-04 13:05 | Phone | Duty phone only | 2026-08-04 13:08 | 2.6 | 3 | Yes | Anna called the office at 1:24. | It was never down for three minutes straight, so the new rules also count repeated drops. |
| 26-34 | Cross K | No picture for 22 minutes, their own internet | 2026-08-07 12:34 | Phone | Duty phone only | 2026-08-07 12:39 | 4.4 | 5 | Yes | A buyer in Kansas called Tammy. | Owed even when the fault is theirs (agreement 5.7). |
| 26-36 | Everybody (Elkhorn Fork and Big Sioux selling) | Colo uplink lost, nothing reachable from outside | 2026-08-12 13:10 | Phone | All phones | 2026-08-12 13:12 | 2 | 3 | Yes | Juan happened to be standing at Elkhorn Fork. | From Healthchecks.io, outside the building, at 1:12 at the latest. mon1 itself saw nothing wrong with bidding and could not have called out anyway. One stray PICTURE STOPPED might follow about 2:02, as the line came back. |
| 26-37 | Three Rivers | Website showing Aspinwall's page | 2026-08-20 14:20 | Phone | Duty phone only | 2026-08-20 14:30 | 10.5 | 60 | Yes | A customer called about 9 the next morning. | Start time is Bryan's, from the log. If nobody had fixed it the phone would have reminded us at 7:00 the next morning. |
| 26-38 | Boyer Bend | Encoder fan rattling, not down | n/a | NO |   | never | n/a | n/a | n/a | Juan heard it and changed the fan. | Nothing reports on fans. If the encoder had quit in a sale, PICTURE STOPPED would ring. |
| 26-40 | Buffalo Ridge | Ringman off since Sunday night's update: the night before | 2026-08-30 22:41 | Email | tech@ | 2026-08-30 22:52 | n/a | n/a | n/a | Nobody knew. | No sale was on, so your rule 1 makes it an email, waiting with the morning coffee. The next sale was 11 hours off. |
| 26-40 | Buffalo Ridge | Same, when the hour before the 10:00 sale began | 2026-08-31 09:00 | Phone | Duty phone only | 2026-08-31 09:00 | 0.3 | 3 | Yes | The clerk found it at 9:45. Sale opened six minutes late. | An hour to fix what took seven minutes. Aspinwall's hour began at 10:00, after it was fixed. |
| 26-41 | Big Sioux | Picture froze, player still said LIVE | 2026-09-02 13:21 | Phone | Duty phone only | 2026-09-02 13:25 | 4.4 | 5 | Yes | 40 minutes. Amber had the page open and thought they were between drafts. | The new rule looks at the time of the newest video, not at whether the player answers. |
| 26-42 | All twelve websites | Websites gone 11:05 to 12:20 | 2026-09-04 11:05 | Phone | Duty phone only | 2026-09-04 11:16 | 10.5 | 60 | Yes | Juan got 11 emails and nothing on his phone. | One message naming twelve barns. Danish Hills is taken from the log, mon1 was not watching it. |
| 26-44 | Buffalo Ridge | Bidding hung nine minutes at 7:48 pm | 2026-09-14 19:48 | Phone | Duty phone only | 2026-09-14 19:50 | 2.5 | 3 | Yes | Bryan had gone to supper. The calendar said done by 4. | We go by when the clerk closes the sale, not by the calendar. |
| 26-45 | West Fork | September 3 market report never posted | 2026-09-04 12:00 | Email | tech@ | 2026-09-04 11:03 | n/a | n/a | n/a | West Fork asked after twelve days. | Email 57 minutes BEFORE it was late, and again each day until posted. "Began" is when it was due. |
| 26-46 | Hat Creek | Recordings disk filling: day before | n/a | Phone | Duty phone only | 2026-09-16 17:04 | n/a | n/a | n/a | The old disk alarm was on every day, so nobody read it. | Less than four hours of room left at the rate we were recording. There would also have been an email most days from August 6. |
| 26-46 | Hat Creek | Same: second warning | n/a | Phone | Duty phone only | 2026-09-17 11:39 | n/a | n/a | n/a |   | Four hours before it filled. |
| 26-46 | Hat Creek | Disk full at 3:40, picture stopped until 4:35 | 2026-09-17 15:40 | Phone | Duty phone only | 2026-09-17 15:44 | 4.4 | 5 | Yes |   | Only if both warnings had been ignored. |
| 26-47 | Boyer Bend | Bidding down, database connections | 2026-09-22 13:02 | Phone | Duty phone only | 2026-09-22 13:04 | 2.5 | 3 | Yes | Amber called Boyer Bend. |   |
| 26-47 | Grand River | Same trouble two minutes later | 2026-09-22 13:04 | Phone | Duty phone only | 2026-09-22 13:06 | 2.3 | 3 | Yes | Nobody told Amber, so nobody told Grand River. | A new message naming both barns. A third, with one ordinary sound, when Boyer Bend came back and Grand River had not. |
| 26-48 | Soldier Valley | Nightly backup locks bidding: Saturday | 2026-09-26 02:10 | Phone | Duty phone only | 2026-09-26 02:12 | 2.5 | 3 | Yes | Bryan was woken three nights running. | A timed sale was open and bidders really were locked out for about three minutes, so it rings. Fix the backup and these stop. |
| 26-48 | Soldier Valley | Same: Sunday | 2026-09-27 02:10 | Phone | Duty phone only | 2026-09-27 02:12 | 2.5 | 3 | Yes |   |   |
| 26-48 | Soldier Valley | Same: Monday | 2026-09-28 02:10 | Phone | Duty phone only | 2026-09-28 02:12 | 2.5 | 3 | Yes | An Oklahoma bidder wrote to ask. |   |
| 26-49 | Three Rivers | Website certificate: new one on the disk, old one still in use | 2026-09-03 07:00 | Email | tech@ | 2026-09-03 07:31 | n/a | n/a | n/a | Nobody knew for a month. | Email every morning for 30 days, naming the one-line fix. |
| 26-49 | Three Rivers | Same: three days to go | n/a | Phone | Duty phone only | 2026-09-30 07:27 | n/a | n/a | n/a |   | Only if the emails had been ignored. Again October 1 and 2. |
| 26-49 | Three Rivers | Same: ran out, security warning on sale day | 2026-10-03 07:12 | Phone | Duty phone only | 2026-10-03 07:22 | 10.5 | 60 | Yes | Customers met a warning for an hour and 40 minutes. | Only if all of the above had been ignored. |

**Sheet: Other phone alarms**

| Every other time a phone would have gone off in those thirteen weeks |   |   |   |   |   |
|---|---|---|---|---|---|
| Only the duty phone, every time. Nothing in this first list is in the trouble log. "Lasted" is how long the trouble really went on. |   |   |   |   |   |
| When (Central) | Barn | Alarm | Lasted | What it was | Is it worth a ring? |
| 2026-07-29 12:01 | Big Sioux | PICTURE STOPPED | 41 min | Camera off for noon lunch, and the clerk did not mark a Break. They marked it every other Wednesday this summer. | The agreement says ring unless there is a Break. A reminder to Big Sioux is cheaper than a looser rule. |
| 2026-08-04 16:30 | Boyer Bend | BIDDING DOWN | 2 min | Bidding did not answer for two minutes, three hours after the trouble at 1:05. | Yes. It was back about when the phone rang, but a sale was on. |
| 2026-08-17 10:53 | Buffalo Ridge | BIDDING DOWN | 2 min | Bidding did not answer for two minutes. | Yes, same. |
| 2026-08-22 02:12 | Soldier Valley | BIDDING DOWN | 2 min | Nightly backup locked bidding during their timed sale. | Real, but it should not happen. It stops when the backup is fixed. |
| 2026-08-23 02:12 | Soldier Valley | BIDDING DOWN | 2 1/2 min | Same. | Same. |
| 2026-08-24 02:12 | Soldier Valley | BIDDING DOWN | 2 min | Same. | Same. |
| 2026-10-07 15:09 | Big Sioux | BIDDING DOWN | 2 min | Bidding did not answer for a little over two minutes. | Yes. |
| Second and third rings for trouble that IS in the log |   |   |   |   |   |
| When (Central) | Barn | Alarm | Log no. | Why it rang again |   |
| 2026-08-21 07:00 | Three Rivers | WEBSITE DOWN | 26-37 | Still showing the wrong page at 7 the next morning. |   |
| 2026-09-16 17:04 | (all barns) | RECORDINGS DISK FILLING | 26-46 | Early warning, the day before. |   |
| 2026-09-17 11:39 | (all barns) | RECORDINGS DISK FILLING | 26-46 | Early warning, four hours before. |   |
| 2026-09-22 13:16 | Grand River | BIDDING DOWN | 26-47 | Boyer Bend was back, Grand River was not. One ordinary sound. |   |
| 2026-09-30 07:27 | Three Rivers | CERTIFICATE RUNNING OUT | 26-49 | Three days left, emails not acted on. |   |
| 2026-10-01 07:32 | Three Rivers | CERTIFICATE RUNNING OUT | 26-49 | Two days left. |   |
| 2026-10-02 07:37 | Three Rivers | CERTIFICATE RUNNING OUT | 26-49 | One day left. |   |
| Where I drew the line on short bidding outages |   |   |   |   |   |
| Ring after about | Rings in 13 weeks | What you would be living with |   |   |   |
| 30 seconds | 44 | Bidding stumbles for half a minute three times a week. It would cry wolf again. |   |   |   |
| 1 minute | 17 | More than one a week, nearly all back before you could look. |   |   |   |
| 1 1/2 minutes | 7 | Four more than I chose. |   |   |   |
| 2 minutes (chosen) | 3 | The three above. Waiting longer would break the three minutes in the agreement. |   |   |   |
| Counts sale-time bidding outages that are not in the log and not the nightly backup. |   |   |   |   |   |

**Sheet: Emails**

| What would have gone to tech@ by email |   |   |   |   |
|---|---|---|---|---|
| Only the kinds the history lets me play back. "Cleared" notes are not counted. Each is sent once, then once a day until fixed. |   |   |   |   |
| Email | How many | First | Last | What it was about |
| New certificate not in use | 33 | 2026-09-03 07:31 | 2026-10-11 07:41 | Three Rivers, September 3 to 29, then Elkhorn Fork from October 6 and Cross K from October 9. Those two are still waiting today. From September 30 to October 2 the phone rang for it instead. |
| Recordings disk getting full | 30 | 2026-08-06 17:34 | 2026-09-17 12:42 | Under 100 GB left, on and off from August 6 until the purge was changed on September 17. |
| Market report not up | 11 | 2026-09-04 11:03 | 2026-09-14 11:53 | West Fork's September 3 report, every day until it was posted on the 15th. |
| Bidding down over ten minutes | 4 | 2026-07-23 12:53 | 2026-09-22 13:18 | July 23, August 30 (Ringman did not come back from the update), September 22 (one for each barn). |
| Website down overnight | 2 | 2026-08-20 21:31 | 2026-09-20 03:17 | Three Rivers on August 20, when the phone goes quiet at 9:30 pm. All websites September 20, 3:06 to 3:48 am, which nobody had noticed or logged. |
| Certificate needs renewing | 2 | 2026-10-10 19:31 | 2026-10-11 19:36 | Our own \*.soldierriversales.com, 35 days left on October 10. It runs out November 14. |
| Total | 82 |   |   | About one a day, most of them the same few reminders. Two repairs, the disk and the certificate, account for nearly all of it. |

**Sheet: The rules**

| What sets off what |   |   |   |   |   |
|---|---|---|---|---|---|
| The same rules that are in the files for mon1, in plain words. "At worst" is from the moment trouble starts to the message leaving mon1. |   |   |   |   |   |
| Alarm | What sets it off | Who | When | At worst | Agreement |
| EVERYTHING OFF THE AIR | mon1 cannot get a message out of the building for two minutes (seen from outside), or all websites and all bidding are down at once | Everybody | Any hour | About 2 1/4 minutes. With no sale on, 5 1/2 if it is only the websites and bidding | 5.1: 3 minutes |
| BIDDING DOWN | Nine checks in a row fail (one every 15 seconds), or bidding drops at least twice in five minutes | Duty phone | From an hour before a sale until the clerk closes it. Timed sales, day and night | 2 minutes 45 seconds | 5.1: 3 minutes |
| PICTURE STOPPED | No new video for four minutes, ring sale open, no Break marked | Duty phone | While a ring sale is open | 4 minutes 30 seconds | 5.2: 5 minutes |
| WEBSITE DOWN | A barn's website is down, or showing anything but its own page, for ten minutes | Duty phone | 7:00 am to 9:30 pm. Overnight an email, and the phone at 7:00 if it is still down | 11 minutes 30 seconds | 5.3: 1 hour |
| RECORDINGS DISK FILLING | At the present rate the recordings disk is full within four hours | Duty phone | While a ring sale is open | 10 to 15 minutes | Protects 5.2 and 6.1 |
| CANNOT SEE | mon1 has lost sight of bidding or video for three minutes | Duty phone | Sale time | 3 minutes 40 seconds | Protects 5.1 and 5.2 |
| CERTIFICATE RUNNING OUT | Three days left on a barn's, ten on our own | Duty phone, once a day | 7:00 am to 9:30 pm | n/a | Protects 5.1 to 5.3 |
| EMAIL NOT GOING OUT | mon1 has failed to send email for half an hour | Duty phone | 7:00 am to 9:30 pm | n/a | n/a |
| Emails to tech@ | Bidding down with no sale near; market report not up by 11 am on the day it is due; recordings disk under 100 GB; certificates needing renewal or not in use; a sale that is not on the calendar; the calendar running out; a server not answering; disk, memory or clock trouble; a phone alarm that did … | tech@ | Any hour | n/a | 5.5: noon next business day |

**Sheet: Disk forecast**

| Will the recordings disk hold calf run? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| No. At the rate of the last thirteen weeks it fills in the last week of October and stays short until after the last sale. Change the blue cells to try other figures. |   |   |   |   |   |   |   |
| GB recorded per hour of sale |   |   | 3.09 | From the history: 2,009 GB in thirteen weeks |   |   |   |
| Barns run over Tammy's hours by |   |   | 0.15 | September ran 15% over, October so far 24% |   |   |   |
| Disk holds (GB) |   |   | 1314 | stream1 /srv/recordings |   |   |   |
| First day it is full |   |   | 2026-10-24 |   |   |   |   |
| Most it would need (GB) |   |   | 1769.96 |   |   |   |   |
| Short by (GB) |   |   | 455.961 |   |   |   |   |
| Date | Hours of ring sales | GB recorded | GB on disk, 45 days kept | GB left | Full? | Actual or forecast | Disk size |
| 2026-09-01 |   | 38.3 | 1211.5 | 102.5 |   | Actual | 1314 |
| 2026-09-02 |   | 35.1 | 1244.1 | 69.9 |   | Actual | 1314 |
| 2026-09-03 |   | 32.8 | 1276.9 | 37.1 |   | Actual | 1314 |
| 2026-09-04 |   | 16.5 | 1267.8 | 46.2 |   | Actual | 1314 |
| 2026-09-05 |   | 11.7 | 1250.7 | 63.3 |   | Actual | 1314 |
| 2026-09-06 |   | 0 | 1214.5 | 99.5 |   | Actual | 1314 |
| 2026-09-07 |   | 0 | 1185.2 | 128.8 |   | Actual | 1314 |
| 2026-09-08 |   | 35.9 | 1203.4 | 110.6 |   | Actual | 1314 |
| 2026-09-09 |   | 37.3 | 1238.4 | 75.6 |   | Actual | 1314 |
| 2026-09-10 |   | 24.7 | 1263.1 | 50.9 |   | Actual | 1314 |
| 2026-09-11 |   | 28.7 | 1259.5 | 54.5 |   | Actual | 1314 |
| 2026-09-12 |   | 0 | 1241.6 | 72.4 |   | Actual | 1314 |
| 2026-09-13 |   | 0 | 1205.8 | 108.2 |   | Actual | 1314 |
| 2026-09-14 |   | 46.6 | 1228.2 | 85.8 |   | Actual | 1314 |
| 2026-09-15 |   | 39.3 | 1252.3 | 61.7 |   | Actual | 1314 |
| 2026-09-16 |   | 37.3 | 1289.6 | 24.4 |   | Actual | 1314 |
| 2026-09-17 |   | 29.2 | 1032.5 | 281.5 |   | Actual | 1314 |
| 2026-09-18 |   | 17.4 | 1013.8 | 300.2 |   | Actual | 1314 |
| 2026-09-19 |   | 0 | 979.8 | 334.2 |   | Actual | 1314 |
| 2026-09-20 |   | 0 | 947.3 | 366.7 |   | Actual | 1314 |
| 2026-09-21 |   | 36.2 | 968.5 | 345.5 |   | Actual | 1314 |
| 2026-09-22 |   | 42.3 | 1010.8 | 303.2 |   | Actual | 1314 |
| 2026-09-23 |   | 38.7 | 1049.5 | 264.5 |   | Actual | 1314 |
| 2026-09-24 |   | 25.7 | 1041.4 | 272.6 |   | Actual | 1314 |
| 2026-09-25 |   | 30.1 | 1052.2 | 261.8 |   | Actual | 1314 |
| 2026-09-26 |   | 0 | 1012.5 | 301.5 |   | Actual | 1314 |
| 2026-09-27 |   | 0 | 992 | 322 |   | Actual | 1314 |
| 2026-09-28 |   | 37.8 | 1001.8 | 312.2 |   | Actual | 1314 |
| 2026-09-29 |   | 40.8 | 1042.5 | 271.5 |   | Actual | 1314 |
| 2026-09-30 |   | 41.5 | 1084 | 230 |   | Actual | 1314 |
| 2026-10-01 |   | 36.5 | 1086.9 | 227.1 |   | Actual | 1314 |
| 2026-10-02 |   | 17.3 | 1067.3 | 246.7 |   | Actual | 1314 |
| 2026-10-03 |   | 15.7 | 1047.2 | 266.8 |   | Actual | 1314 |
| 2026-10-04 |   | 0 | 1014.8 | 299.2 |   | Actual | 1314 |
| 2026-10-05 |   | 40.5 | 1041 | 273 |   | Actual | 1314 |
| 2026-10-06 |   | 43.7 | 1084.7 | 229.3 |   | Actual | 1314 |
| 2026-10-07 |   | 40.3 | 1124.9 | 189.1 |   | Actual | 1314 |
| 2026-10-08 |   | 29.2 | 1119.5 | 194.5 |   | Actual | 1314 |
| 2026-10-09 |   | 31.4 | 1134.2 | 179.8 |   | Actual | 1314 |
| 2026-10-10 |   | 0 | 1099.5 | 214.5 |   | Actual | 1314 |
| 2026-10-11 |   | 0 | 1073.4 | 240.6 |   | Actual | 1314 |
| 2026-10-12 | 10 | 35.535 | 1074.34 | 239.665 |   | Forecast | 1314 |
| 2026-10-13 | 11 | 39.0885 | 1086.32 | 227.677 |   | Forecast | 1314 |
| 2026-10-14 | 11 | 39.0885 | 1125.41 | 188.588 |   | Forecast | 1314 |
| 2026-10-15 | 10 | 35.535 | 1160.95 | 153.053 |   | Forecast | 1314 |
| 2026-10-16 | 7 | 24.8745 | 1152.62 | 161.379 |   | Forecast | 1314 |
| 2026-10-17 | 15 | 53.3025 | 1167.62 | 146.376 |   | Forecast | 1314 |
| 2026-10-18 | 0 | 0 | 1132.52 | 181.476 |   | Forecast | 1314 |
| 2026-10-19 | 13 | 46.1955 | 1145.92 | 168.081 |   | Forecast | 1314 |
| 2026-10-20 | 14 | 49.749 | 1179.17 | 134.832 |   | Forecast | 1314 |
| 2026-10-21 | 14 | 49.749 | 1217.22 | 96.7825 |   | Forecast | 1314 |

… (59 more rows in the original file)

(1 chart on this sheet)

**Sheet: How I did this**

| How the look back was done, and how far to trust it |   |
|---|---|
| The rules | I ran the actual rule and routing files meant for mon1, not a copy of them, through a stand-in for Prometheus and Alertmanager, every five seconds from July 13 to October 11. Bryan still has to run the real programs' own checks before the switch (INSTALL.txt, step 3). |
| Bidding and websites | Bryan's list of every failed check. Checks ran every 15 seconds, so a start time can be up to 15 seconds late. |
| Sales and Breaks | The Ringman sales log: scheduled start, opened, closed, Break. "Who" is the job, not the name. I had no duty list for the summer. |
| Video | The list of gaps in the video. Ringman's and the video server's own reports have only existed since August, so before then I rebuilt what they would have said from these two lists. |
| Recordings disk | Midnight figures only. I spread each day's recording over the hours a sale was open. The two disk alarms on September 16 and 17 could be off by half an hour or so. |
| Taken from the log, not from mon1 | Three Rivers' wrong page (start and end times), the uplink on August 12, and Danish Hills in the September 4 website outage. The old checks could not see any of these. |
| Danish Hills | Never added to mon1, so there is no history of their website or bidding from August 14 on, beyond what hit every barn. Trouble of their own could be missing here. They are in the new setup. |
| Certificates | Only Three Rivers, Elkhorn Fork, Cross K and our own could be worked out. The others may have had a few more reminder emails. |
| Not possible to play back | Short losses of the uplink too brief for anyone to log, memory and server clock trouble, and alarms about mon1 itself. The uplink one matters most: those would ring every phone, any hour. |
| Disk forecast | Uses Tammy's calendar and expected hours. 45 days kept works out as 46 days on the disk, which matches what was there in September and October to within about 35 GB. |

## 3 Letter to Janet.docx

[Open the file](output/3%20Letter%20to%20Janet.docx) · Word document, 39 KB

October 16, 2026

Dear Janet,

The new alarms are ready to switch on Monday the 19th. Bryan should start at 6, because Buffalo Ridge sells at 9 and the agreement has us watching from 8. Some checks can only be run on mon1 itself. They are in his steps, along with how to put the old setup back if he is not satisfied by 7:45.

Played back against the summer, we would have been told about 14 of the 15 things in Evelyn's log. Thirteen would have rung a phone, every one inside the agreement's times. West Fork's missing market report would have come by email. The miss is a rattling fan. In thirteen weeks the phone would have gone off seven other times. They are all in the workbook. Danish Hills was never on the old monitoring. They are on the new one.

**One thing cannot wait. The recordings disk will fill between October 24 and 28, and when it fills the picture stops at every barn,** as it did at Hat Creek in September. Calf run records more than it can hold, and we have promised to keep 45 days. This is decision 1 below.

##### What sets off a phone

| **Trouble**                                                                                       | **Whose phone** | **When**                                                                             |
|---------------------------------------------------------------------------------------------------|-----------------|--------------------------------------------------------------------------------------|
| Everything we have is off the air                                                                 | Everybody       | Any hour                                                                             |
| Bidding is down for a barn, or keeps dropping out                                                 | Duty person     | From an hour before a sale until the clerk closes it, night included for timed sales |
| The picture stops or freezes, and no Break is marked                                              | Duty person     | While a ring sale is open                                                            |
| A website is down for ten minutes, or shows the wrong barn                                        | Duty person     | 7 am to 9:30 pm. Overnight it waits until 7                                          |
| The recordings disk will be full within four hours, or the monitoring cannot see bidding or video | Duty person     | While a sale is on                                                                   |
| A security certificate is nearly out, or our alarm email has quit working                         | Duty person     | 7 am to 9:30 pm                                                                      |

The phone keeps ringing each minute until somebody acknowledges it, for up to an hour. One trouble is one message. If a second barn joins in, a new message names both. I have dropped the old texts, which never reached Amber's or Juan's phones, and gone to the Pushover app you already have.

##### What only sends an email to tech@

Bidding down with no sale near. A market report not up by 11 on the day it is due. The recordings disk getting low. Certificates to renew. A sale missing from the calendar. A server in trouble.

##### Where I had to choose

- **Short bidding outages.** It rings after a little over two minutes, the longest I can wait and still keep the three in the agreement. Some will be over by the time you look: three this summer. Ringing at one minute would have meant fourteen more.

- **Ringman down overnight.** With no sale on, that is an email, by your rule. The phone rings an hour before the next sale.

- **Everybody's phone.** That alarm comes from outside our building, and it cannot tell a lost line from a dead mon1. If only mon1 dies, all of you will be woken for it. I would rather that than another August 12.

##### What it still cannot see

A picture that is moving but black, silent or on the wrong camera. A Break the clerk forgot to take off, or a sale the clerk never opened. Equipment about to fail. Trouble past a website's front page. Trouble reaching us from outside while our own line is up. And it cannot call the sale office. That is still the duty person's job, with about seven of the ten minutes left.

##### What I need you to decide

1.  **More room for recordings, by Friday the 23rd.** We need about 700 GB more. I recommend buying it, and having Juan price it Monday. The only other lasting way is to ask every barn to accept fewer than 45 days. If it cannot be in by the 23rd, Bryan can park the oldest recordings on db1 for a few days.

2.  **A second person.** If whoever is on duty misses the alarm, nobody else hears it. That follows your rule 3, so I left it. I suggest putting a second person on the duty phone on days with three or more sales.

3.  **Calls in the night.** In a timed sale the agreement has us calling the sale office even at 2 am. I suggest asking Soldier Valley and Hat Creek, in writing, whether they want that. Until they answer, we call. The first timed sale opens November 6.

##### What somebody needs to do

| **Job**                                                                                                                                                                                                                        | **Who** | **By**       |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|--------------|
| **Order our own certificate** (bidding and video for every barn). It runs out Saturday, November 14, with Elkhorn Fork selling. Last time took nine days and we missed two verifying calls.                                    | Evelyn  | Order now    |
| **Danish Hills market report** for October 9. It was due Monday noon and was still not up Monday evening. Post it or call them.                                                                                                | Tammy   | Today        |
| **Load the new website certificates.** Elkhorn Fork's website will show a security warning from the evening of November 4 and Cross K's from November 8, the same fault as Three Rivers on October 3. Bryan has a lasting fix. | Bryan   | Monday       |
| **Nightly backup.** It shuts off bidding at every barn for three minutes about 2 am. Unless it is fixed, the phone will ring on all nine nights of this fall's timed sales.                                                    | Bryan   | November 5   |
| **Missed-backup notice.** Today it rings everybody at night. Make it an email.                                                                                                                                                 | Bryan   | Monday       |
| **Move the duty phone to the new person by 7:45 on Mondays.** Buffalo Ridge is watched from 8 on October 19, October 26 and November 2.                                                                                        | Evelyn  | Every Monday |
| **Tell Bryan or me about every calendar change.** It has to be typed in on mon1. January's dates go in before January 4.                                                                                                       | Tammy   | Ongoing      |
| **Remind Big Sioux and Hat Creek to mark Break at noon.** If they forget, the phone rings.                                                                                                                                     | Tammy   | This week    |

With thanks,

Tunde

## 4 When the phone goes off.pdf

[Open the file](output/4%20When%20the%20phone%20goes%20off.pdf) · PDF, 36 KB

```
When the phone goes off
1. Tap acknowledge. It rings every minute until you do.   2. Read which barns are named. Every one of them
counts.   3. On a red alarm in a sale, call the sale office before you try to fix anything. "We see it, we are on it, I
will call you back."
Your phone says
What it means
Do first
Call
EVERYTHING OFF
THE AIR
Nothing of ours can be
reached, or the monitor itself
is dead. Everybody's phone
rings, any hour.
Open a barn's website on your phone, wi-fi
off. Dead? Call every barn with a sale on.
Opens fine? Only the monitor is down, so
watch the sales yourself. Duty person takes
charge, the rest call in.
Sale offices, then
Bryan, then Loess
Bluffs
BIDDING DOWN
Bidders at the barns named
cannot bid. A sale is on, or
starts within the hour.
Call the sale office of every barn named,
within 7 minutes of the ring. Then look at the
bidding page.
Sale office, then
Bryan, then Tunde
PICTURE
STOPPED
No new video for four
minutes, and no Break
marked. The player may still
say LIVE.
Call the sale office right away. Camera off on
purpose? Ask the clerk to mark Break. Sale
over? Ask the clerk to close it. If neither, is
their power and internet on?
Sale office, then
Juan
RECORDINGS
DISK FILLING
Full in under 4 hours. Then
the picture stops at every
barn.
Do not wait. Delete nothing newer than 45
days.
Juan, then Bryan
CANNOT SEE
Our monitor has gone blind
during a sale. The sale may
be fine.
Open the bidding page and the video of every
barn selling and keep an eye on them until it
is fixed.
Bryan. For video,
Juan
WEBSITE DOWN
A barn's site has been down
ten minutes, or shows the
wrong barn. Rings 7 am to
9:30 pm.
Open the site, wi-fi off. Right barn? Security
warning? Tell Bryan which. If that barn sells
today, let them know.
Bryan, then Tunde
CERTIFICATE
RUNNING OUT
Days left until people get a
security warning instead of
the page.
Read the name in the message. If it says bid
or stream, it is every barn's bidding and
video.
Bryan. For bid or
stream, Evelyn too
EMAIL NOT
GOING OUT
Alarm email is stuck. Phone
alarms still work.
Nothing to check.
Bryan
Sale offices
Aspinwall 712-555-0118
Cross K 402-555-0137
Hat Creek 308-555-0174
Big Sioux 605-555-0141
Danish Hills 712-555-0182
Soldier Valley 712-555-0133
Boyer Bend 712-555-0126
Elkhorn Fork 402-555-0155
Three Rivers 515-555-0190
Buffalo Ridge 507-555-0163
Grand River 605-555-0109
West Fork 712-555-0167
  Loess Bluffs Colocation support ______________________
Us
Bryan 712-555-0105
Juan 712-555-0107
Tunde 712-555-0102
Amber 712-555-0104
Evelyn, office 712-555-0101
Janet 712-555-0100
If the next name on the list is you, or does not answer, go on to the next. A second message may name more barns:
call the new ones too. A quiet "Over" message means the alarm has cleared. Night alarms are real: they only ring when
a sale is open or everything is down. Write it in the trouble log the same day.
With your morning coffee: read the tech@ email. It holds everything that could wait, and nobody else is chasing it.
```
