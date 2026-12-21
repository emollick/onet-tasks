# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## deploy\_2026-05-11.log

[Open the file](inputs/deploy_2026-05-11.log) · log, 3 KB

```
2026-05-11 21:36:02 deploy.sh start  target=qa host=dockline-qa release=4.18.0-rc2 by=wthomas
2026-05-11 21:36:02 current release: 4.18.0-rc1  (/opt/dockline/current -> /opt/dockline/releases/4.18.0-rc1)
2026-05-11 21:36:03 [fetch] http://artifacts.shadesvalleymotor.com/dockline/dockline-4.18.0rc2-py3-none-any.whl
2026-05-11 21:36:05 [fetch] sha256 ok  1,284,611 bytes
2026-05-11 21:36:05 [fetch] http://artifacts.shadesvalleymotor.com/dockline/migrations-4.18.0-rc2.tar.gz
2026-05-11 21:36:06 [fetch] sha256 ok  96,204 bytes
2026-05-11 21:36:07 [unpack] /opt/dockline/releases/4.18.0-rc2
2026-05-11 21:36:09 [venv] python 3.11.9
2026-05-11 21:36:31 [venv] installed: PyYAML 6.0.1, psycopg2 2.9.9, requests 2.31.0, dockline 4.18.0rc2
2026-05-11 21:36:31 [venv] pip check: no broken requirements
2026-05-11 21:36:32 [config] source: infra-config/qa/dockline-qa.yaml rev 41 (2026-05-11 wthomas)
2026-05-11 21:36:32 [config] yaml parses, 42 settings
2026-05-11 21:36:32 [config] installed /etc/dockline/dockline-qa.yaml  sha256 ef433c868a1a9a49...
2026-05-11 21:36:32 [config] previous rev 40 kept as /etc/dockline/dockline-qa.yaml.rc1  sha256 cd1c823e3b591413...
2026-05-11 21:36:33 [stop] dockline-api: stopping 4 workers
2026-05-11 21:36:41 [stop] dockline-api stopped
2026-05-11 21:36:41 [stop] dockline-edi-worker stopped
2026-05-11 21:36:42 [stop] dockline-scheduler stopped
2026-05-11 21:36:42 [db] snapshot dockline_qa before migrate
2026-05-11 21:40:18 [db] snapshot ok  nas-02:/backups/pre-deploy/dockline_qa_20260511_2136.dump
2026-05-11 21:40:19 [migrate] host=pg-qa-01 db=dockline_qa table=schema_version allow_out_of_order=false
2026-05-11 21:40:19 [migrate] schema_version, last 4 rows:
2026-05-11 21:40:19 [migrate]   0184  edi_outbox_attempts         2026-04-13 21:22:40
2026-05-11 21:40:19 [migrate]   0185  invoice_customer_idx        2026-04-13 21:22:41
2026-05-11 21:40:19 [migrate]   0186  terminal_dock_hours         2026-04-13 21:22:41
2026-05-11 21:40:19 [migrate]   0188  invoice_number_width        2026-05-06 12:10:07
2026-05-11 21:40:19 [migrate] current version 0188
2026-05-11 21:40:19 [migrate] 189 files found in release
2026-05-11 21:40:19 [migrate]   0001 - 0186  already applied
2026-05-11 21:40:19 [migrate]   0187_appointment_window.sql        skipped: version is below current 0188
2026-05-11 21:40:19 [migrate]   0188_invoice_number_width.sql      already applied
2026-05-11 21:40:19 [migrate]   0189_tracking_event_pro_idx.sql    applying
2026-05-11 21:40:58 [migrate]   0189_tracking_event_pro_idx.sql    ok (38.6 s)
2026-05-11 21:40:58 [migrate] current version 0189
2026-05-11 21:40:58 [migrate] done: 1 applied, 1 skipped, 0 failed   exit 0
2026-05-11 21:40:59 [link] /opt/dockline/current -> /opt/dockline/releases/4.18.0-rc2
2026-05-11 21:41:00 [start] dockline-scheduler started
2026-05-11 21:41:01 [start] dockline-edi-worker started
2026-05-11 21:41:07 [start] dockline-api started, 6 workers
2026-05-11 21:41:27 [smoke] GET /health                      200
2026-05-11 21:41:28 [smoke] package metadata version         4.18.0-rc2
2026-05-11 21:41:28 [smoke] 2 of 2 passed
2026-05-11 21:41:29 [clean] releases kept: 4.18.0-rc2, 4.18.0-rc1, 4.17.3
2026-05-11 21:41:29 deploy.sh finished  exit 0  elapsed 5m27s
```

## dockline-app\_2026-05-12.log

[Open the file](inputs/dockline-app_2026-05-12.log) · log, 170 KB

```
2026-05-11 21:41:07,420 INFO    [main] [-] dockline.main - DockLine 4.18.0-rc2 starting, environment=qa pid=18822
2026-05-11 21:41:07,421 INFO    [main] [-] dockline.config - loaded 42 settings from /etc/dockline/dockline-qa.yaml
2026-05-11 21:41:07,822 INFO    [main] [-] dockline.db - connected host=pg-qa-01.shadesvalleymotor.com db=dockline_qa pool=20
2026-05-11 21:41:07,823 INFO    [main] [-] dockline.web - listening on 0.0.0.0:8080 workers=6
2026-05-11 21:41:07,824 INFO    [main] [-] dockline.edi.worker - outbox worker started, poll=5s
2026-05-11 21:41:07,825 INFO    [main] [-] dockline.scheduler - jobs registered: certwatch, backup, purge_documents, gps_import
2026-05-11 21:41:27,826 INFO    [api-4] [40b7f62c] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 21:41:52,826 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=38 rejected=0
2026-05-11 21:43:27,826 INFO    [api-2] [14c70d13] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 21:45:27,826 INFO    [api-5] [67c2bb7c] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 21:46:52,827 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=44 rejected=0
2026-05-11 21:47:27,827 INFO    [api-2] [639a3bcc] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 21:49:27,827 INFO    [api-3] [3e9dfdec] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 21:51:27,829 INFO    [api-4] [8e919d27] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 21:51:52,827 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=34 rejected=0
2026-05-11 21:53:27,829 INFO    [api-6] [b70a4ab7] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 21:55:27,829 INFO    [api-4] [370c4e86] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 21:56:52,828 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=32 rejected=0
2026-05-11 21:57:27,830 INFO    [api-3] [eb711594] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 21:59:27,831 INFO    [api-6] [1d0cee43] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 22:01:27,832 INFO    [api-2] [68caa41a] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 22:01:52,829 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=48 rejected=0
2026-05-11 22:03:27,834 INFO    [api-1] [13caac4b] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 22:05:27,835 INFO    [api-2] [cd07b101] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 22:06:52,830 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=38 rejected=0
2026-05-11 22:07:27,836 INFO    [api-1] [621ffd0f] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:09:27,838 INFO    [api-2] [d5762ebf] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:11:27,838 INFO    [api-3] [06933e17] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 22:11:52,831 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=39 rejected=0
2026-05-11 22:13:27,839 INFO    [api-1] [20148dee] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:15:27,840 INFO    [api-3] [b2bb3ab9] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 22:16:52,832 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=44 rejected=0
2026-05-11 22:17:27,840 INFO    [api-4] [009e52e7] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:19:27,842 INFO    [api-1] [bf3b1f71] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 22:21:27,842 INFO    [api-1] [4961e01d] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:21:52,833 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=35 rejected=0
2026-05-11 22:23:27,843 INFO    [api-6] [55778822] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:25:27,844 INFO    [api-1] [7dde5502] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 22:26:52,834 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=46 rejected=0
2026-05-11 22:27:27,845 INFO    [api-2] [571f8586] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 22:29:27,845 INFO    [api-4] [fb000585] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 22:31:27,846 INFO    [api-2] [a5d42853] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 22:31:52,835 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=44 rejected=0
2026-05-11 22:33:27,847 INFO    [api-5] [fbf4576d] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 22:35:27,848 INFO    [api-6] [ed220807] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 22:36:52,836 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=33 rejected=0
2026-05-11 22:37:27,848 INFO    [api-3] [4e3c6ddf] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:39:27,849 INFO    [api-2] [a1347ce4] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 22:41:27,850 INFO    [api-1] [324853b9] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:41:52,837 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=42 rejected=0
2026-05-11 22:43:27,851 INFO    [api-1] [d2cb16b9] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 22:45:27,852 INFO    [api-6] [970e5355] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 22:46:52,838 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=40 rejected=0
2026-05-11 22:47:27,853 INFO    [api-5] [be9a37db] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:49:27,854 INFO    [api-1] [a1614dd0] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 22:51:27,854 INFO    [api-3] [8efbe095] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:51:52,839 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=35 rejected=0
2026-05-11 22:53:27,856 INFO    [api-2] [6b535c03] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 22:55:27,857 INFO    [api-5] [d036c7c9] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 22:56:52,840 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=34 rejected=0
2026-05-11 22:57:27,858 INFO    [api-5] [c43dd796] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 22:59:27,858 INFO    [api-2] [ac1f427b] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 23:01:27,859 INFO    [api-6] [ccaaffcb] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 23:01:52,842 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=31 rejected=0
2026-05-11 23:03:27,860 INFO    [api-1] [7a0eba26] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 23:05:27,862 INFO    [api-5] [08003d3b] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 23:06:52,842 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=36 rejected=0
2026-05-11 23:07:27,863 INFO    [api-4] [eda664a6] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 23:09:27,863 INFO    [api-4] [f6553f21] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 23:11:27,864 INFO    [api-2] [6f7b4a16] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 23:11:52,843 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=34 rejected=0
2026-05-11 23:13:27,865 INFO    [api-2] [36ef43dd] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 23:15:27,866 INFO    [api-6] [4c8417eb] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 23:16:52,844 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=34 rejected=0
2026-05-11 23:17:27,867 INFO    [api-2] [4ec26f49] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 23:19:27,867 INFO    [api-4] [5d6e00b5] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 23:21:27,868 INFO    [api-3] [642e249d] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 23:21:52,844 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=35 rejected=0
2026-05-11 23:23:27,868 INFO    [api-1] [8226fe86] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 23:25:27,870 INFO    [api-3] [28fbf061] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 23:26:52,845 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=38 rejected=0
2026-05-11 23:27:27,871 INFO    [api-6] [a5dfcebe] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 23:29:27,873 INFO    [api-6] [521f1b63] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 23:31:27,873 INFO    [api-6] [a480fc67] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 23:31:52,846 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=47 rejected=0
2026-05-11 23:33:27,874 INFO    [api-4] [ad8b5fd9] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 23:35:27,876 INFO    [api-2] [b50e9b6f] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 23:36:52,847 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=42 rejected=0
2026-05-11 23:37:27,876 INFO    [api-2] [55ee933e] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 23:39:27,877 INFO    [api-6] [f8b6a43f] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 23:41:27,878 INFO    [api-4] [c278bd06] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 23:41:52,848 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=38 rejected=0
2026-05-11 23:43:27,879 INFO    [api-4] [c2345141] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 23:45:27,880 INFO    [api-3] [c9e4d2e0] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-11 23:46:52,848 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=34 rejected=0
2026-05-11 23:47:27,881 INFO    [api-3] [bf39ac8f] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 23:49:27,881 INFO    [api-6] [b5ed2f43] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 23:51:27,882 INFO    [api-6] [f531c204] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-11 23:51:52,849 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=40 rejected=0
2026-05-11 23:53:27,883 INFO    [api-6] [aa789e97] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 23:55:27,883 INFO    [api-6] [df0b858c] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-11 23:56:52,851 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=39 rejected=0
2026-05-11 23:57:27,884 INFO    [api-6] [f85251ab] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-11 23:59:27,885 INFO    [api-2] [763a7c8e] dockline.access - GET /health 200 3ms client=lb-qa tc=-
2026-05-12 00:01:27,887 INFO    [api-6] [a03cde6d] dockline.access - GET /health 200 1ms client=lb-qa tc=-
2026-05-12 00:01:52,851 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=41 rejected=0
2026-05-12 00:03:27,888 INFO    [api-1] [98f1bda3] dockline.access - GET /health 200 4ms client=lb-qa tc=-
2026-05-12 00:05:27,888 INFO    [api-3] [dd7cb42d] dockline.access - GET /health 200 2ms client=lb-qa tc=-
2026-05-12 00:06:52,853 INFO    [scheduler] [-] dockline.gps.importer - import complete positions=40 rejected=0
2026-05-12 00:07:27,890 INFO    [api-1] [851fedc1] dockline.access - GET /health 200 2ms client=lb-qa tc=-

… (the rest is in the original file)
```

## dockline-qa\_rev40.yaml

[Open the file](inputs/dockline-qa_rev40.yaml) · YAML, 1 KB

```
# DockLine - QA environment
# Host dockline-qa.shadesvalleymotor.com   Owner: Infrastructure (W. Thomas)
# rev 40  2026-05-06  wthomas  4.18.0-rc1

service:
  name: dockline
  environment: qa
  release: 4.18.0-rc1
  bind: 0.0.0.0:8080
  workers: 4
  request_log: true

database:
  host: pg-qa-01.shadesvalleymotor.com
  port: 5432
  name: dockline_qa
  user: dockline_app
  password_file: /etc/dockline/secrets/pg_qa
  pool_size: 20
  slow_query_ms: 2000
  migrations:
    table: schema_version
    allow_out_of_order: false

logging:
  file: /var/log/dockline/dockline-app.log
  level: INFO
  timestamps: local             # server is on America/Chicago
  rotate_mb: 200

calendar:
  timezone: America/Chicago
  holidays_file: /etc/dockline/holidays_2026.csv

rating:
  max_ltl_weight: 20000
  fsc_table: DOE_PADD3          # Gulf Coast average, per Pricing 2025-01-06

edi:
  sender_id: SVML
  as2:
    url: https://as2-stub.qa.shadesvalleymotor.com:8443/as2/inbound
    ca_bundle: /etc/dockline/tls/internal-ca.pem
    timeout_s: 20
    max_attempts: 5
    retry_wait_s: 15
  outbox_poll_s: 5

gps:
  provider: stub
  import_every_s: 300

documents:
  store: /srv/dockline-qa/documents
  retain_days: 14

features:
  customer_portal: true
  driver_app_sync: false

maintenance:
  certwatch_cron: "0 1 * * *"
  backup_cron: "15 2 * * *"     # pg_dump of dockline_qa to nas-02
  purge_documents_cron: "30 3 * * *"

monitoring:
  health_path: /health
  statsd_host: statsd.shadesvalleymotor.com
  statsd_prefix: dockline.qa
```

## dockline-qa\_rev41.yaml

[Open the file](inputs/dockline-qa_rev41.yaml) · YAML, 2 KB

```
# DockLine - QA environment
# Host dockline-qa.shadesvalleymotor.com   Owner: Infrastructure (W. Thomas)
# rev 40  2026-05-06  wthomas  4.18.0-rc1
# rev 41  2026-05-11  wthomas  4.18.0-rc2; workers and AS2 attempts to match production; tz to UTC

service:
  name: dockline
  environment: qa
  release: 4.18.0-rc2
  bind: 0.0.0.0:8080
  workers: 6
  request_log: true

database:
  host: pg-qa-01.shadesvalleymotor.com
  port: 5432
  name: dockline_qa
  user: dockline_app
  password_file: /etc/dockline/secrets/pg_qa
  pool_size: 20
  slow_query_ms: 2000
  migrations:
    table: schema_version
    allow_out_of_order: false

logging:
  file: /var/log/dockline/dockline-app.log
  level: INFO
  timestamps: local             # server is on America/Chicago
  rotate_mb: 200

calendar:
  timezone: UTC
  holidays_file: /etc/dockline/holidays_2026.csv

rating:
  max_ltl_weight: 20000
  fsc_table: DOE_PADD3          # Gulf Coast average, per Pricing 2025-01-06

edi:
  sender_id: SVML
  as2:
    url: https://as2-stub.qa.shadesvalleymotor.com:8443/as2/inbound
    ca_bundle: /etc/dockline/tls/internal-ca.pem
    timeout_s: 20
    max_attempts: 3
    retry_wait_s: 15
  outbox_poll_s: 5

gps:
  provider: stub
  import_every_s: 300

documents:
  store: /srv/dockline-qa/documents
  retain_days: 30

features:
  customer_portal: true
  driver_app_sync: false

maintenance:
  certwatch_cron: "0 1 * * *"
  backup_cron: "15 2 * * *"     # pg_dump of dockline_qa to nas-02
  purge_documents_cron: "30 3 * * *"

monitoring:
  health_path: /health
  statsd_host: statsd.shadesvalleymotor.com
  statsd_prefix: dockline.qa
```

## rc1\_to\_rc2.patch

[Open the file](inputs/rc1_to_rc2.patch) · PATCH file, 11 KB

```
commit 7f7b69ed09e47ff7093dfb5c9cb40506b0a66a35
Author: Anita Sims <asims@shadesvalleymotor.com>
Date:   Thu May 7 10:42:37 2026 -0500

    DKL-2268 Appointment windows

    Consignees give us a window, not a time. appt_window_end is optional;
    a single-time appointment leaves it null.

diff --git a/CHANGELOG.md b/CHANGELOG.md
index f8fbe2e..fc0da77 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -1,10 +1,11 @@
 # DockLine changelog
 
 ## 4.18.0 (unreleased)
 - DKL-2262 Customer statement shows open items only.
+- DKL-2268 Delivery appointments accept a window (appt_start to appt_window_end). Migration 0187.
 - DKL-2274 Dispatch board sorted by ready date, then ready time.
 
 ## 4.17.3 (2026-05-06, hotfix)
 - DKL-2299 Invoice numbers widened to 14 characters (migration 0188).
 
 ## 4.17.2 (2026-04-16)
diff --git a/dockline/appointments/repository.py b/dockline/appointments/repository.py
index c085a95..d4192a9 100644
--- a/dockline/appointments/repository.py
+++ b/dockline/appointments/repository.py
@@ -3,17 +3,19 @@ from dockline import db
 
 
 def insert(appt):
     return db.one(
         """
         INSERT INTO delivery_appointment
-               (pro_number, terminal, appt_start, dock_door, status)
-        VALUES (%s, %s, %s, %s, 'BOOKED')
-        RETURNING appointment_id, pro_number, terminal, appt_start, dock_door, status
+               (pro_number, terminal, appt_start, appt_window_end, dock_door, status)
+        VALUES (%s, %s, %s, %s, %s, 'BOOKED')
+        RETURNING appointment_id, pro_number, terminal, appt_start, appt_window_end,
+                  dock_door, status
         """,
-        (appt["pro_number"], appt["terminal"], appt["appt_start"], appt.get("dock_door")),
+        (appt["pro_number"], appt["terminal"], appt["appt_start"],
+         appt.get("appt_window_end"), appt.get("dock_door")),
     )
 
 
 def get(appointment_id):
     return db.one(
         "SELECT * FROM delivery_appointment WHERE appointment_id = %s", (appointment_id,)
diff --git a/dockline/appointments/service.py b/dockline/appointments/service.py
index 2ee1e2f..751e46f 100644
--- a/dockline/appointments/service.py
+++ b/dockline/appointments/service.py
@@ -34,12 +34,16 @@ def _check_hours(term, start):
 
 
 def create(body):
     start = _parse(body.get("appt_start"), "appt_start")
     term = _terminal(body.get("terminal"))
     _check_hours(term, start)
+    if body.get("appt_window_end"):
+        end = _parse(body["appt_window_end"], "appt_window_end")
+        if end <= start:
+            raise Invalid("appt_window_end must be after appt_start")
     if db.one("SELECT 1 AS x FROM shipment WHERE pro_number = %s", (body.get("pro_number"),)) is None:
         raise NotFound(f"PRO {body.get('pro_number')} not on file")
     if repository.booked_at(term["code"], body["appt_start"]) >= term["dock_doors"]:
         raise Conflict("no dock door free at that time")
     row = repository.insert(body)
     log.info("appointment %s booked pro=%s terminal=%s", row["appointment_id"],
diff --git a/migrations/0187_appointment_window.sql b/migrations/0187_appointment_window.sql
new file mode 100644
index 0000000..209a5b7
--- /dev/null
+++ b/migrations/0187_appointment_window.sql
@@ -0,0 +1,2 @@
+-- DKL-2268 delivery windows
+ALTER TABLE delivery_appointment ADD COLUMN appt_window_end timestamptz;

commit 155a5a6b5e9d75a633d4042d8fa1fac506d52cbd
Author: Daniel Griffin <dgriffin@shadesvalleymotor.com>
Date:   Thu May 7 14:05:52 2026 -0500

    DKL-2281 Group fuel surcharge settings

    Makes room for the per-customer fuel caps in 4.19. No change to the maths.

diff --git a/config/dockline.example.yaml b/config/dockline.example.yaml
index 80c56cc..b85ca29 100644
--- a/config/dockline.example.yaml
+++ b/config/dockline.example.yaml
@@ -8,13 +8,14 @@ database:
   slow_query_ms: 2000
   migrations:
     allow_out_of_order: false
 
 rating:
   max_ltl_weight: 20000
-  fsc_table: DOE_PADD3          # fuel surcharge table, DOE region
+  fuel_surcharge:
+    table: DOE_PADD3            # was rating.fsc_table before 4.18
 
 calendar:
   timezone: America/Chicago     # business time zone, used for every customer-facing date
 
 edi:
   as2:
diff --git a/dockline/rating/engine.py b/dockline/rating/engine.py
index ac0905f..4727a6a 100644
--- a/dockline/rating/engine.py
+++ b/dockline/rating/engine.py
@@ -14,13 +14,13 @@ DEFAULT_FSC_TABLE = "DOE_US"
 
 def money(value):
     return value.quantize(CENT, rounding=ROUND_HALF_UP)
 
 
 def _fsc_table():
-    return config.get("rating.fsc_table", DEFAULT_FSC_TABLE)
+    return config.get("rating.fuel_surcharge.table", DEFAULT_FSC_TABLE)
 
 
 def _fsc_pct(table, rate_date):
     row = db.one(
         "SELECT pct FROM fsc_rate WHERE table_code = %s AND effective_date <= %s "
         "ORDER BY effective_date DESC LIMIT 1",

commit 2621a6dd4ac69efaad5ac525d3832b80f85d08dd
Author: Daniel Griffin <dgriffin@shadesvalleymotor.com>
Date:   Thu May 7 15:31:08 2026 -0500

    DKL-2285 Add LGPU accessorial

diff --git a/CHANGELOG.md b/CHANGELOG.md
index fc0da77..3229758 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -1,12 +1,13 @@
 # DockLine changelog
 
 ## 4.18.0 (unreleased)
 - DKL-2262 Customer statement shows open items only.
 - DKL-2268 Delivery appointments accept a window (appt_start to appt_window_end). Migration 0187.
 - DKL-2274 Dispatch board sorted by ready date, then ready time.
+- DKL-2285 New accessorial LGPU, liftgate at pickup.
 
 ## 4.17.3 (2026-05-06, hotfix)
 - DKL-2299 Invoice numbers widened to 14 characters (migration 0188).
 
 ## 4.17.2 (2026-04-16)
 - DKL-2243 EDI outbox parks a message after the last attempt.
diff --git a/dockline/rating/accessorials.py b/dockline/rating/accessorials.py
index dc4c8ef..e1c9245 100644
--- a/dockline/rating/accessorials.py
+++ b/dockline/rating/accessorials.py
@@ -2,12 +2,13 @@
 from decimal import Decimal
 
 from dockline.errors import Invalid
 
 CHARGES = {
     "LGDL": ("Liftgate at delivery", Decimal("95.00")),
+    "LGPU": ("Liftgate at pickup", Decimal("95.00")),
     "RESD": ("Residential delivery", Decimal("110.00")),
     "INSD": ("Inside delivery", Decimal("85.00")),
     "APPT": ("Delivery appointment", Decimal("35.00")),
     "HAZM": ("Hazardous material", Decimal("42.50")),
 }
 

commit 2ecaed65dfc28a4dc1f853eef179e976a25cc04f
Author: Daniel Griffin <dgriffin@shadesvalleymotor.com>
Date:   Fri May 8 09:17:44 2026 -0500

    DKL-2277 Look up weight breaks with bisect

    Rating profile showed the linear scan on the big customer tariffs.

diff --git a/dockline/rating/breaks.py b/dockline/rating/breaks.py
index 3509d83..7b28717 100644
--- a/dockline/rating/breaks.py
+++ b/dockline/rating/breaks.py
@@ -1,20 +1,18 @@
 """Weight-break selection for LTL tariffs."""
+from bisect import bisect_left
 
 LABELS = {0: "L5C", 500: "M5C", 1000: "M1M", 2000: "M2M", 5000: "M5M", 10000: "M10M"}
 
 
 def find_break(rows, weight):
     """Return the tariff row that applies to an actual weight.
 
     rows are sorted by break_min ascending.
     """
-    chosen = rows[0]
-    for row in rows:
-        if weight >= row["break_min"]:
-            chosen = row
-    return chosen
+    idx = bisect_left([row["break_min"] for row in rows], weight)
+    return rows[max(idx - 1, 0)]
 
 
 def next_break(rows, row):
     idx = rows.index(row)
     return rows[idx + 1] if idx + 1 < len(rows) else None

commit c55c942314beb85db3a616bece8f5fb2b7630cd1
Author: Guadalupe Larson <glarson@shadesvalleymotor.com>
Date:   Fri May 8 11:26:19 2026 -0500

    DKL-2290 214 delay code, send AS2-From header

diff --git a/dockline/edi/outbound.py b/dockline/edi/outbound.py
index 0b3174e..5cd07b7 100644
--- a/dockline/edi/outbound.py
+++ b/dockline/edi/outbound.py
@@ -9,12 +9,13 @@ log = logging.getLogger("dockline.edi.outbound")
 
 STATUS_CODES = {
     "PICKED_UP": "AF",
     "IN_TRANSIT": "X6",
     "OUT_FOR_DELIVERY": "J1",
     "DELIVERED": "D1",
+    "DELAYED": "SD",
 }
 
 
 def build_214(pro, event):
     return "~".join(["ST*214*0001", f"B10*{pro}*{pro}*SVML", f"AT7*{STATUS_CODES[event]}*NS",
                      "SE*4*0001"])
@@ -43,13 +44,13 @@ def enqueue(doc_type, partner, reference, payload):
 def send(row):
     """Deliver one outbox row. Returns True when the partner gateway acknowledged it."""
     url = config.get("edi.as2.url")
     attempt = row["attempts"] + 1
     try:
         reply = requests.post(url, data=row["payload"], timeout=config.get("edi.as2.timeout_s"),
-                              headers={"AS2-To": row["partner"]})
+                              headers={"AS2-From": "SVML", "AS2-To": row["partner"]})
         reply.raise_for_status()
     except requests.RequestException as exc:
         final = attempt >= config.get("edi.as2.max_attempts")
         status = "PARKED" if final else "RETRY"
         log.log(logging.ERROR if final else logging.WARNING,
                 "send failed msg=%s doc=%s attempt=%d/%d status=%s: %s", row["msg_id"],

commit 35eae78de0e3b32425368cdc9ce3a018d2cd28c0
Author: Anita Sims <asims@shadesvalleymotor.com>
Date:   Fri May 8 13:50:03 2026 -0500

    DKL-2279 Print HM line on the BOL

diff --git a/CHANGELOG.md b/CHANGELOG.md
index 3229758..14190ba 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -1,12 +1,13 @@
 # DockLine changelog
 
 ## 4.18.0 (unreleased)
 - DKL-2262 Customer statement shows open items only.
 - DKL-2268 Delivery appointments accept a window (appt_start to appt_window_end). Migration 0187.
 - DKL-2274 Dispatch board sorted by ready date, then ready time.
+- DKL-2279 BOL prints the HM line for hazardous shipments.
 - DKL-2285 New accessorial LGPU, liftgate at pickup.
 
 ## 4.17.3 (2026-05-06, hotfix)
 - DKL-2299 Invoice numbers widened to 14 characters (migration 0188).
 
 ## 4.17.2 (2026-04-16)
diff --git a/dockline/documents/bol.py b/dockline/documents/bol.py
index ac00480..9c7aa94 100644
--- a/dockline/documents/bol.py
+++ b/dockline/documents/bol.py
@@ -16,10 +16,12 @@ def render(pro, kind="BOL"):
         f"{kind}  PRO {ship['pro_number']}",
         f"SHIPPER  {ship['customer']}",
         f"CONSIGNEE  {ship['consignee'][:NAME_WIDTH]}",
         f"FROM {ship['origin_zip']}  TO {ship['dest_zip']}",
         f"PCS {ship['pieces']}  WT {ship['weight']} LB  CL {ship['freight_class']}",
     ]
+    if ship["hazmat"]:
+        lines.append("HM  X  PLACARDS OFFERED")
     if kind == "DR":
         lines.append("RECEIVED BY ____________________  DATE __________")
     log.info("rendered %s pro=%s dpi=%s lines=%d", kind, pro, dpi, len(lines))
     return {"pro_number": pro, "kind": kind, "content_type": "application/pdf", "text": lines}

commit f4394dc46c8bd4ad6e737e93f9d0f56dd261371a
Author: Lisa Stone <lstone@shadesvalleymotor.com>
Date:   Mon May 11 08:38:26 2026 -0500

    DKL-2296 Index tracking_event by PRO

diff --git a/migrations/0189_tracking_event_pro_idx.sql b/migrations/0189_tracking_event_pro_idx.sql
new file mode 100644
index 0000000..cad46a8
--- /dev/null
+++ b/migrations/0189_tracking_event_pro_idx.sql
@@ -0,0 +1,2 @@
+-- DKL-2296
+CREATE INDEX tracking_event_pro_idx ON tracking_event (pro_number, event_id);

commit abde1be08dc7b43bb94c5a444d4b24b890af50ca
Author: Wanda Snyder <wsnyder@shadesvalleymotor.com>
Date:   Mon May 11 15:12:40 2026 -0500

    Release 4.18.0-rc2

diff --git a/dockline/__init__.py b/dockline/__init__.py
index 564c8ae..b39304f 100644
--- a/dockline/__init__.py
+++ b/dockline/__init__.py
@@ -1 +1 @@
-__version__ = "4.18.0-rc1"
+__version__ = "4.18.0-rc2"
```

## results\_2026-05-12.xml

[Open the file](inputs/results_2026-05-12.xml) · XML, 78 KB

```
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="dockline-nightly" errors="3" failures="36" skipped="0" tests="190" time="2794.229" timestamp="2026-05-12T01:30:02.114000-05:00" hostname="qa-runner-02">
<testcase classname="tests.api.test_appointments" name="test_dock_slots[APT-001]" file="tests/api/test_appointments.py" line="7" time="14.579"><properties><property name="tc" value="APT-001" /></properties></testcase>
<testcase classname="tests.api.test_appointments" name="test_dock_slots[APT-002]" file="tests/api/test_appointments.py" line="7" time="13.348"><properties><property name="tc" value="APT-002" /></properties></testcase>
<testcase classname="tests.api.test_appointments" name="test_dock_slots[APT-003]" file="tests/api/test_appointments.py" line="7" time="9.865"><properties><property name="tc" value="APT-003" /></properties></testcase>
<testcase classname="tests.api.test_appointments" name="test_bad_date_is_rejected" file="tests/api/test_appointments.py" line="17" time="14.413"><properties><property name="tc" value="APT-004" /></properties></testcase>
<testcase classname="tests.api.test_appointments" name="test_outside_dock_hours_is_rejected" file="tests/api/test_appointments.py" line="22" time="10.652"><properties><property name="tc" value="APT-005" /></properties></testcase>
<testcase classname="tests.api.test_appointments" name="test_unknown_pro_is_rejected" file="tests/api/test_appointments.py" line="28" time="10.087"><properties><property name="tc" value="APT-006" /></properties></testcase>
<testcase classname="tests.api.test_appointments" name="test_window_must_end_after_start" file="tests/api/test_appointments.py" line="34" time="13.786"><properties><property name="tc" value="APT-007" /></properties></testcase>
<testcase classname="tests.api.test_appointments" name="test_book_single_time" file="tests/api/test_appointments.py" line="41" time="10.633"><properties><property name="tc" value="APT-008" /></properties><failure message="AssertionError: expected HTTP 201, got 500 {'error': 'internal error'} [X-Request-Id 77c964b4]">client = &lt;tests.support.client.Client object at 0x7f28b6d77ac0&gt;

    @pytest.mark.case("APT-008")
    def test_book_single_time(client):
        body = {"pro_number": book(client), "terminal": "ATL", "appt_start": "2026-06-04T10:00:00-04:00"}
&gt;       appt = ok(client.post("/v1/appointments", body), 201)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: expected HTTP 201, got 500 {'error': 'internal error'} [X-Request-Id 77c964b4]

tests/api/test_appointments.py:45: AssertionError</failure></testcase>
<testcase classname="tests.api.test_appointments" name="test_book_window" file="tests/api/test_appointments.py" line="48" time="10.842"><properties><property name="tc" value="APT-009" /></properties><failure message="AssertionError: expected HTTP 201, got 500 {'error': 'internal error'} [X-Request-Id 538af8b4]">client = &lt;tests.support.client.Client object at 0x7f28b6e11a50&gt;

    @pytest.mark.case("APT-009")
    def test_book_window(client):
        body = {"pro_number": book(client), "terminal": "ATL", "appt_start": "2026-06-04T10:00:00-04:00",
                "appt_window_end": "2026-06-04T14:00:00-04:00"}
&gt;       appt = ok(client.post("/v1/appointments", body), 201)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: expected HTTP 201, got 500 {'error': 'internal error'} [X-Request-Id 538af8b4]

tests/api/test_appointments.py:53: AssertionError</failure></testcase>
<testcase classname="tests.api.test_appointments" name="test_fetch_appointment" file="tests/api/test_appointments.py" line="56" time="14.051"><properties><property name="tc" value="APT-010" /></properties><error message="failed on setup with &quot;AssertionError: expected HTTP 201, got 500 {'error': 'internal error'} [X-Request-Id b25c0cd2]&quot;">client = &lt;tests.support.client.Client object at 0x7f28b6e11d50&gt;

    @pytest.fixture
    def appointment(client):
        pro = book(client)
        body = {"pro_number": pro, "terminal": "ATL", "appt_start": "2026-06-04T10:00:00-04:00"}
&gt;       return ok(client.post("/v1/appointments", body), 201)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: expected HTTP 201, got 500 {'error': 'internal error'} [X-Request-Id b25c0cd2]

tests/conftest.py:30: AssertionError</error></testcase>
<testcase classname="tests.api.test_appointments" name="test_reschedule" file="tests/api/test_appointments.py" line="62" time="15.046"><properties><property name="tc" value="APT-011" /></properties><error message="failed on setup with &quot;AssertionError: expected HTTP 201, got 500 {'error': 'internal error'} [X-Request-Id 58999045]&quot;">client = &lt;tests.support.client.Client object at 0x7f28b6dcb3e0&gt;

    @pytest.fixture
    def appointment(client):
        pro = book(client)
        body = {"pro_number": pro, "terminal": "ATL", "appt_start": "2026-06-04T10:00:00-04:00"}
&gt;       return ok(client.post("/v1/appointments", body), 201)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: expected HTTP 201, got 500 {'error': 'internal error'} [X-Request-Id 58999045]

tests/conftest.py:30: AssertionError</error></testcase>
<testcase classname="tests.api.test_appointments" name="test_cancel" file="tests/api/test_appointments.py" line="69" time="14.941"><properties><property name="tc" value="APT-012" /></properties><error message="failed on setup with &quot;AssertionError: expected HTTP 201, got 500 {'error': 'internal error'} [X-Request-Id 08ddfb4f]&quot;">client = &lt;tests.support.client.Client object at 0x7f28b6ad0050&gt;

    @pytest.fixture
    def appointment(client):
        pro = book(client)
        body = {"pro_number": pro, "terminal": "ATL", "appt_start": "2026-06-04T10:00:00-04:00"}
&gt;       return ok(client.post("/v1/appointments", body), 201)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: expected HTTP 201, got 500 {'error': 'internal error'} [X-Request-Id 08ddfb4f]

tests/conftest.py:30: AssertionError</error></testcase>
<testcase classname="tests.api.test_appointments" name="test_unknown_appointment_is_404" file="tests/api/test_appointments.py" line="75" time="11.203"><properties><property name="tc" value="APT-013" /></properties></testcase>
<testcase classname="tests.api.test_appointments" name="test_reschedule_unknown_is_404" file="tests/api/test_appointments.py" line="80" time="13.468"><properties><property name="tc" value="APT-014" /></properties></testcase>
<testcase classname="tests.api.test_billing" name="test_invoice_linehaul[BIL-001]" file="tests/api/test_billing.py" line="7" time="13.624"><properties><property name="tc" value="BIL-001" /></properties></testcase>
<testcase classname="tests.api.test_billing" name="test_invoice_linehaul[BIL-002]" file="tests/api/test_billing.py" line="7" time="14.978"><properties><property name="tc" value="BIL-002" /></properties></testcase>
<testcase classname="tests.api.test_billing" name="test_invoice_linehaul[BIL-003]" file="tests/api/test_billing.py" line="7" time="14.387"><properties><property name="tc" value="BIL-003" /></properties></testcase>
<testcase classname="tests.api.test_billing" name="test_invoice_linehaul[BIL-004]" file="tests/api/test_billing.py" line="7" time="10.667"><properties><property name="tc" value="BIL-004" /></properties></testcase>
<testcase classname="tests.api.test_billing" name="test_invoice_linehaul[BIL-005]" file="tests/api/test_billing.py" line="7" time="12.289"><properties><property name="tc" value="BIL-005" /></properties></testcase>
<testcase classname="tests.api.test_billing" name="test_invoice_linehaul[BIL-006]" file="tests/api/test_billing.py" line="7" time="14.005"><properties><property name="tc" value="BIL-006" /></properties></testcase>
<testcase classname="tests.api.test_billing" name="test_invoice_total[BIL-007]" file="tests/api/test_billing.py" line="21" time="9.988"><properties><property name="tc" value="BIL-007" /></properties><failure message="AssertionError: assert '518.95' == '507.89'&#10;  &#10;  - 507.89&#10;  + 518.95">client = &lt;tests.support.client.Client object at 0x7f28b6c4da90&gt;
customer = 'IRNVLV', tariff = 'C2231', dest_zip = '30336', freight_class = '70'
weight = 4380, accessorials = [], total = '507.89'

    @pytest.mark.parametrize("customer, tariff, dest_zip, freight_class, weight, accessorials, total", [
        pytest.param("IRNVLV", "C2231", "30336", "70", 4380, [], "507.89", id="BIL-007"),
        pytest.param("HOOVHV", "SVML500", "37408", "150", 390, ['LGDL', 'RESD'], "704.19", id="BIL-008"),
        pytest.param("BESDRM", "C2188", "39209", "85", 2275, [], "417.78", id="BIL-009"),
        pytest.param("MAGFAS", "C2207", "32219", "70", 5000, [], "708.10", id="BIL-010"),
    ])
    def test_invoice_total(client, customer, tariff, dest_zip, freight_class, weight, accessorials, total):
        pro = deliver(client, customer=customer, tariff=tariff, dest_zip=dest_zip,
                      freight_class=freight_class, weight=weight, accessorials=accessorials)
&gt;       assert ok(client.post(f"/v1/invoices/{pro}"), 201)["total"] == total
E       AssertionError: assert '518.95' == '507.89'
E         
E         - 507.89
E         + 518.95

tests/api/test_billing.py:31: AssertionError</failure></testcase>
<testcase classname="tests.api.test_billing" name="test_invoice_total[BIL-008]" file="tests/api/test_billing.py" line="21" time="13.924"><properties><property name="tc" value="BIL-008" /></properties><failure message="AssertionError: assert '715.06' == '704.19'&#10;  &#10;  - 704.19&#10;  + 715.06">client = &lt;tests.support.client.Client object at 0x7f28b6cb1ac0&gt;
customer = 'HOOVHV', tariff = 'SVML500', dest_zip = '37408'
freight_class = '150', weight = 390, accessorials = ['LGDL', 'RESD']
total = '704.19'

    @pytest.mark.parametrize("customer, tariff, dest_zip, freight_class, weight, accessorials, total", [
        pytest.param("IRNVLV", "C2231", "30336", "70", 4380, [], "507.89", id="BIL-007"),
        pytest.param("HOOVHV", "SVML500", "37408", "150", 390, ['LGDL', 'RESD'], "704.19", id="BIL-008"),
        pytest.param("BESDRM", "C2188", "39209", "85", 2275, [], "417.78", id="BIL-009"),
        pytest.param("MAGFAS", "C2207", "32219", "70", 5000, [], "708.10", id="BIL-010"),
    ])
    def test_invoice_total(client, customer, tariff, dest_zip, freight_class, weight, accessorials, total):
        pro = deliver(client, customer=customer, tariff=tariff, dest_zip=dest_zip,
                      freight_class=freight_class, weight=weight, accessorials=accessorials)
&gt;       assert ok(client.post(f"/v1/invoices/{pro}"), 201)["total"] == total
E       AssertionError: assert '715.06' == '704.19'
E         
E         - 704.19
E         + 715.06

tests/api/test_billing.py:31: AssertionError</failure></testcase>
<testcase classname="tests.api.test_billing" name="test_invoice_total[BIL-009]" file="tests/api/test_billing.py" line="21" time="14.325"><properties><property name="tc" value="BIL-009" /></properties><failure message="AssertionError: assert '426.88' == '417.78'&#10;  &#10;  - 417.78&#10;  + 426.88">client = &lt;tests.support.client.Client object at 0x7f28b6c7a350&gt;
customer = 'BESDRM', tariff = 'C2188', dest_zip = '39209', freight_class = '85'
weight = 2275, accessorials = [], total = '417.78'

    @pytest.mark.parametrize("customer, tariff, dest_zip, freight_class, weight, accessorials, total", [
        pytest.param("IRNVLV", "C2231", "30336", "70", 4380, [], "507.89", id="BIL-007"),
        pytest.param("HOOVHV", "SVML500", "37408", "150", 390, ['LGDL', 'RESD'], "704.19", id="BIL-008"),
        pytest.param("BESDRM", "C2188", "39209", "85", 2275, [], "417.78", id="BIL-009"),
        pytest.param("MAGFAS", "C2207", "32219", "70", 5000, [], "708.10", id="BIL-010"),
    ])

… (the rest is in the original file)
```

## triage\_2026-05-11\_rc1.xlsx

[Open the file](inputs/triage_2026-05-11_rc1.xlsx) · Excel workbook, 32 KB

**Sheet: Run**

| Nightly run | 2026-05-11 |
|---|---|
| Build | 4.18.0-rc1 |
| QA config | rev 40 |
| Started | 01:30:01 |
| Finished | 02:10:34 |
| Tests run | 186 |
| Passed | 182 |
| Failed | 4 |
| Errors in setup | 0 |
| Separate sources | 3 |
| Triaged by | Tyler Bryant |
| Sent to triage call | 2026-05-11 14:00 |

**Sheet: Failures**

| TC | Test | Result | What the run shows | Source | Also | Evidence | New or known |
|---|---|---|---|---|---|---|---|
| BIL-014 | test\_void\_invoice | FAIL | HTTP 500 on POST /v1/invoices/604118290 instead of 201 | S1 |   | app log 366-381: AdminShutdown raised inside db.py:28 | New |
| BIL-015 | test\_void\_twice\_is\_refused | FAIL | HTTP 500 on POST /v1/shipments instead of 201 | S1 |   | app log 384-397: same AdminShutdown, reconnect at 398 | New |
| DOC-006 | test\_bol\_prints\_full\_consignee\_name | FAIL | Consignee printed as "Chattahoochee Industrial Suppl", cut at 30 characters | S2 |   | dockline/documents/bol.py:9 NAME\_WIDTH = 30 | Known, DKL-2240 |
| TRM-002 | test\_terminal\_for\_zip | FAIL | 35124 (Pelham) returns HSV, should be BHM | S3 |   | zip\_terminal row for 351 reads HSV; code returns the row as stored | Known, DKL-2256 |

**Sheet: Sources**

| Ref | Layer | What broke | Where | First seen | Why this and not something else | Tests | Route to | Correct before rerun |
|---|---|---|---|---|---|---|---|---|
| S1 | Environment | PostgreSQL on pg-qa-01 was restarted by the monthly OS patch job while the run was going. Open connections were dropped. | pg-qa-01, patch window 01:30-02:00 | 01:35:48, app log line 366 | Both failures fall inside 14 seconds. The same calls passed in BIL-011, BIL-012 and from BIL-016 on, with no change of build or data between. | 2 | Wei Thomas | Move the patch window clear of the nightly run. Nothing to change in DockLine. |
| S2 | Open defect | BOL layout cuts the consignee name at 30 characters. The BOL form allows 45. | dockline/documents/bol.py:9 | Carried from 2026-04-20 | Fails the same way every night since the test was added. Shipment record holds the full name. | 1 | Anita Sims | Nothing. Scheduled for 4.19 under DKL-2240. |
| S3 | Open defect | ZIP prefix 351 is loaded against Huntsville in the terminal table. | table zip\_terminal, zip3 = 351 | Carried from 2026-04-27 | The other six ZIPs in the same test pass through the same query. | 1 | Lisa Stone | Nothing. Waiting on the corrected terminal file under DKL-2256. |

**Sheet: Routing**

| Layer | Covers | Route to |
|---|---|---|
| Code | Rating, billing | Daniel Griffin |
| Code | Shipments, appointments, pickups, documents, tracking | Anita Sims |
| Code | EDI | Guadalupe Larson |
| Configuration | QA environment file | Wei Thomas |
| Environment | Servers, certificates, scheduled jobs, network, partner stubs | Wei Thomas |
| Database | Schema, migrations, reference tables | Lisa Stone |
| Test data | Test code, payload files, expected values | Billy Turner |
| Open defect | Already in the tracker. Give the DKL number. | Owner of the DKL item |
| Release | Anything that would also affect the production release | Copy Wanda Snyder |
