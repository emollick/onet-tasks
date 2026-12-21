# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-QA-014\_performance\_test\_environments.docx

[Open the file](inputs/DS-QA-014_performance_test_environments.docx) · Word document, 40 KB

| **Document** | **Version** | **In force from** | **Owner**                             |
|--------------|-------------|-------------------|---------------------------------------|
| DS-QA-014    | 3.1         | 3 November 2025   | Jacqueline Davis, Quality Engineering |

#### 1. What this covers

This standard applies to every PERF environment that Digital Services builds to measure how a production service behaves under load. It does not apply to DEV, TEST or UAT. The ticket that asks for the environment sets the scale.

#### 2. Servers and containers

- Run the image versions that production is running on the day of the export.

- Where production runs two or more active copies of a container, keep the CPU and memory limits of each copy as they are and scale the number of copies. Round up to a whole copy, with a minimum of one.

- Where production runs one active copy, keep one and scale its CPU and memory limits.

- Do not build standby or recovery servers.

- CPU limits on a box may not add up to more than the box has. Leave at least 2 vCPU and 8 GB free for the operating system and the monitoring agent.

#### 3. Settings

Start from the production file and change only what this section, section 4 or section 6 calls for. Anything left as it was in production needs no explanation.

| **Kind of setting**                                                              | **In PERF**                                                                                                                              |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Applies to one copy, one connection, one query, one request or one visitor       | Same as production                                                                                                                       |
| Sized from the CPU or memory of its container                                    | Same proportion of the PERF container as in production                                                                                   |
| Limits the service as a whole, or is set from total load                         | Scale the production total. If production splits the total across several copies, add it up first, then share it across the PERF copies. |
| Timeouts, retries, cache lifetimes, log levels, trace sampling, feature switches | Same as production                                                                                                                       |
| Spring profile                                                                   | Stays at prod, so that the application takes the same path through the code                                                              |
| Addresses, names, certificates, environment labels                               | PERF values                                                                                                                              |

Visitor rate limits stay on. The load generators send an X-Forwarded-For header with a different client address for each simulated visitor, as the CDN does for real ones. The edge has to trust the load generator subnet in place of the CDN ranges.

#### 4. Outside services

PERF never calls an outside service, and never calls another production system inside the Institution. Replace each one with a stub.

- Use one WireMock container for all stubs on a box, with limits of 2 vCPU and 2 GB, named stubs.

- Each stub answers with the normal response only. Failure testing is a separate exercise.

- Delay each call at random so that the stub shows production's p50 and p95 for that call. A fixed delay is not acceptable.

- Identifiers that the real service makes unique must also be unique from the stub.

- Scheduled jobs that work only inside the application, or that call a stubbed service, stay on. Switch off a job that sends files to another department.

#### 5. Data

Use a full-size masked copy of production. Row counts are not scaled, because query plans and index depth depend on them. The DBA team makes the masked copy. After a restore, refresh the planner statistics and check row counts against production before anyone runs load.

#### 6. Separation from production

- No production host name, address, backup repository or certificate may appear in an active PERF setting.

- PERF takes no backups. The database is restored again when it is needed.

- Passwords and keys stay out of the package. The vault agent writes PERF values to /etc/gatepass/secrets.env (or the matching path for the service) on each box.

- Environment labels read perf wherever production reads prod, in traces, logs and database cluster names. The Spring profile is the one exception.

#### 7. The build package

The package lets a system administrator who has not seen the service before install it without asking questions. It holds one folder per box, with everything that box needs. Install scripts stop at the first error and can be run again safely. A second run must never wipe or restore over a loaded database without being told to.

A smoke check runs after installation. It shows that every container is healthy, that the versions and main limits are as intended, that a request gets through the edge to the database and back, and that each stub answers.

The build sheet goes with the package and stays with the test results. It contains:

1.  Boxes and containers, with version, number of copies, CPU and memory, production beside PERF.

2.  Every setting that differs from production, with both values and the reason.

3.  Stubs, with the delay settings and the production figures they came from.

4.  Peak load for this environment, per route, from the production record and the scale.

5.  Known differences from production, and what each could do to the results.

6.  Install order, smoke check and how to back out.

#### Version history

| **Version** | **Date**    | **By**   | **Change**                                                      |
|-------------|-------------|----------|-----------------------------------------------------------------|
| 3.1         | 3 Nov 2025  | J. Davis | Section 4: random delays required, fixed delays withdrawn       |
| 3.0         | 12 May 2025 | J. Davis | Containers replace virtual machine images. Section 7 rewritten. |
| 2.2         | 9 Sep 2024  | T. McCoy | Section 5: full row counts required                             |
| 2.0         | 22 Jan 2024 | T. McCoy | First version to cover services behind the CDN                  |

## RE\_GatePass\_PERF\_boxes\_ready\_REQ-118340.eml

[Open the file](inputs/RE_GatePass_PERF_boxes_ready_REQ-118340.eml) · email, 4 KB

```
From: Carolyn Dixon <dixonc@thornwellinstitution.org>
To: Mark Perkins <perkinsm@thornwellinstitution.org>
Cc: Beatriz Rojas <rojasb@thornwellinstitution.org>, Tyler Brown <brownt@thornwellinstitution.org>, Nadia Parker <parkern@thornwellinstitution.org>
Date: Wed, 14 Jan 2026 15:42:10 -0500
Subject: RE: GatePass PERF boxes - ready (REQ-118340)

Mark,

Both boxes are up and patched. Details below, with Beatriz's database note underneath.

perf-app-01.perf.thornwellinstitution.org
  10.48.70.21   20 vCPU, 48 GB RAM, 200 GB on /
perf-db-01.perf.thornwellinstitution.org
  10.48.70.22   12 vCPU, 48 GB RAM, 100 GB on /, 500 GB on /data

On both:
- RHEL 9.5, SELinux enforcing, Docker Engine 27.4 with the compose plugin 2.32. Docker is already logged in to registry.thornwellinstitution.org.
- Same kernel profile as the production GatePass hosts (swappiness, huge page settings, file limits), so nothing to set there.
- Monitoring agent runs on the box itself and listens on port 4317 of the box's own address. It picks up container logs from journald and sends everything to the PERF tenant.
- Vault agent writes /etc/gatepass/secrets.env (root, 0600). Variable names are the same as production: DB_PASSWORD, REDIS_PASSWORD, PAYMENT_API_KEY, MEMBERS_TOKEN, BOTCHECK_SECRET on the app box, POSTGRES_PASSWORD and DB_PASSWORD on the db box. No finance SFTP key, PERF doesn't get one.
- /opt/gatepass is there and empty. That's where the package should go.

Public name: gatepass-perf.thornwellinstitution.org, points to 10.48.70.21.
Certificate from the internal CA: /etc/pki/gatepass-perf/fullchain.pem and privkey.pem on the app box. Both boxes and the load generators trust the CA.

Load generators: perf-lg-01, 02, 03 at 10.48.72.11, .12, .13. The subnet is 10.48.72.0/28.

Firewall: load generators to app box on 443. App box to db box on 5432. SSH from the admin jump host. Outbound from PERF is closed except for the registry, vault and monitoring.

Storage: /data on the db box is the same SSD tier as production, but it's provisioned at 3,000 IOPS. Production has 12,000.

WireMock is in the registry as registry.thornwellinstitution.org/platform/wiremock:3.10.0. It's the stock image.

Tyler has sudo on both and has the change window on Wednesday 21 January, 09:00 to 13:00 (CHG-31126).

Carolyn Dixon
Hosting Services


-----Original Message-----
From: Beatriz Rojas <rojasb@thornwellinstitution.org>
Sent: Wednesday, January 14, 2026 11:18 AM
To: Carolyn Dixon <dixonc@thornwellinstitution.org>; Mark Perkins <perkinsm@thornwellinstitution.org>
Subject: RE: GatePass PERF boxes - ready (REQ-118340)

Masked copy is on perf-db-01, made from the 11 January backup:

/data/restore/gatepass_masked_20260111/     pg_dump directory format, 31 GB, zstd
/data/restore/roles.sql                     creates gatepass_app (owner) and gatepass_ro, no passwords

- The dump is of the one database, gatepass. It doesn't include CREATE DATABASE.
- gatepass_app needs its password set from DB_PASSWORD after roles.sql runs.
- Extensions (pg_stat_statements, btree_gist) come with the dump. Restore as postgres.
- Restoring with 8 jobs took me 55 minutes on a similar box.
- Nothing dropped in masking, so every table should match production's row counts for that backup. Names, emails and phone numbers are fake, and every email address ends in @example.com.
- Visit slots run through 30 June 2026, so there are plenty open for load scripts.

Beatriz
```

## gatepass-prod.env

[Open the file](inputs/gatepass-prod.env) · ENV file, 3 KB

```
# GatePass application settings - production
# repo: digital-services/gatepass-deploy  path: prod/gatepass-prod.env
# exported 2026-01-12 by rortega
# Read by all passes-api containers. Workers override a few in compose.yml.

APP_ROLE=api
SPRING_PROFILES_ACTIVE=prod
JAVA_OPTS=-Xms2560m -Xmx2560m -XX:+UseG1GC -XX:MaxGCPauseMillis=200
TZ=America/New_York

# --- web server, each container
SERVER_PORT=8080
SERVER_TOMCAT_THREADS_MAX=200
SERVER_TOMCAT_THREADS_MIN_SPARE=50
SERVER_TOMCAT_ACCEPT_COUNT=100
SERVER_TOMCAT_MAX_CONNECTIONS=8192

# --- public address
APP_PUBLIC_URL=https://passes.thornwellinstitution.org
CORS_ALLOWED_ORIGINS=https://www.thornwellinstitution.org,https://passes.thornwellinstitution.org

# --- database. Pool is per container.
DB_URL=jdbc:postgresql://gp-db01.prod.thornwellinstitution.org:5432/gatepass
DB_USER=gatepass_app
# DB_PASSWORD           from secrets.env
DB_POOL_MAX=30
DB_POOL_MIN_IDLE=30
DB_POOL_CONNECTION_TIMEOUT_MS=3000
DB_STATEMENT_TIMEOUT_MS=10000

# --- cache
REDIS_HOST=gp-cache01.prod.thornwellinstitution.org
REDIS_PORT=6379
# REDIS_PASSWORD        from secrets.env
REDIS_TIMEOUT_MS=500
CACHE_AVAILABILITY_TTL_S=15
CACHE_VENUE_TTL_S=3600
SESSION_TTL_S=1800

# --- release day controls
# Both are counted in Redis across all API containers, so they cap the whole service.
WAITING_ROOM_ENABLED=true
WAITING_ROOM_ADMIT_PER_MIN=12000
CHECKOUT_MAX_CONCURRENT=2400
# How long one visitor's hold lasts, and how many passes one order may have
HOLD_MINUTES=10
MAX_PASSES_PER_ORDER=6

# --- outside services
PAYMENT_BASE_URL=https://api.capitolcardpay.com/v2
PAYMENT_MERCHANT_ID=THORNWELL-0417
# PAYMENT_API_KEY       from secrets.env
PAYMENT_TIMEOUT_MS=8000
PAYMENT_RETRIES=0
MEMBERS_BASE_URL=https://members.thornwellinstitution.org/crm/v3
# MEMBERS_TOKEN         from secrets.env
MEMBERS_TIMEOUT_MS=1500
MEMBERS_RETRIES=1
MAIL_BASE_URL=https://mailrelay.thornwellinstitution.org/api
MAIL_FROM=passes@thornwellinstitution.org
MAIL_TIMEOUT_MS=3000
MAIL_RETRIES=3
BOTCHECK_BASE_URL=https://verify.botward.com
# BOTCHECK_SECRET       from secrets.env
BOTCHECK_TIMEOUT_MS=2000
BOTCHECK_RETRIES=0

# --- scheduled jobs, run by one worker at a time (lock in Redis)
JOB_HOLD_SWEEPER_ENABLED=true
JOB_AVAILABILITY_REFRESH_ENABLED=true
JOB_REMINDER_MAIL_ENABLED=true
JOB_FINANCE_EXPORT_ENABLED=true
FINANCE_SFTP_HOST=finance-sftp.thornwellinstitution.org
FINANCE_SFTP_USER=svc_gatepass
FINANCE_SFTP_PATH=/inbound/gatepass/daily
# FINANCE_SFTP_KEY      from secrets.env

# --- features
FEATURE_MEMBER_PRIORITY=true
FEATURE_WALLET_PASS=true
FEATURE_GROUP_ORDERS=true
FEATURE_NEW_SEATMAP=false

# --- logs and traces
LOG_LEVEL_ROOT=INFO
LOG_FORMAT=json
# OTEL_EXPORTER_OTLP_ENDPOINT is the agent on the box itself, port 4317
OTEL_EXPORTER_OTLP_ENDPOINT=http://${HOST_IP}:4317
OTEL_SERVICE_NAME=gatepass
OTEL_RESOURCE_ATTRIBUTES=service.namespace=gatepass,deployment.environment=prod
OTEL_TRACES_SAMPLER=parentbased_traceidratio
OTEL_TRACES_SAMPLER_ARG=0.05
```

## gatepass\_prod\_inventory\_2026-01-12.xlsx

[Open the file](inputs/gatepass_prod_inventory_2026-01-12.xlsx) · Excel workbook, 14 KB

**Sheet: Hosts**

| GatePass production hosts |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| CMDB export, service GATEPASS, 2026-01-12 08:40, run by rortega |   |   |   |   |   |   |   |   |
| Host | Role | IP | vCPU | RAM GB | OS | Site | Status | Notes |
| gp-edge01 | Edge | 10.40.12.11 | 4 | 8 | RHEL 9.5 | DC-1 | Active |   |
| gp-edge02 | Edge | 10.40.12.12 | 4 | 8 | RHEL 9.5 | DC-1 | Active |   |
| gp-app01 | Application | 10.40.12.21 | 8 | 16 | RHEL 9.5 | DC-1 | Active |   |
| gp-app02 | Application | 10.40.12.22 | 8 | 16 | RHEL 9.5 | DC-1 | Active |   |
| gp-app03 | Application | 10.40.12.23 | 8 | 16 | RHEL 9.5 | DC-1 | Active |   |
| gp-app04 | Application | 10.40.12.24 | 8 | 16 | RHEL 9.5 | DC-1 | Active |   |
| gp-app05 | Application | 10.40.12.25 | 8 | 16 | RHEL 9.5 | DC-1 | Retired | Pulled 2025-11-18, CHG-30417. Record kept for audit. |
| gp-wrk01 | Worker | 10.40.12.31 | 6 | 12 | RHEL 9.5 | DC-1 | Active |   |
| gp-wrk02 | Worker | 10.40.12.32 | 6 | 12 | RHEL 9.5 | DC-1 | Active |   |
| gp-cache01 | Cache | 10.40.12.41 | 6 | 24 | RHEL 9.5 | DC-1 | Active |   |
| gp-cache02 | Cache | 10.40.12.42 | 6 | 24 | RHEL 9.5 | DC-1 | Standby | Follows gp-cache01. Manual promotion. Takes no app traffic. |
| gp-db01 | Database | 10.40.12.51 | 36 | 144 | RHEL 9.5 | DC-1 | Active |   |
| gp-db02 | Database | 10.44.12.51 | 36 | 144 | RHEL 9.5 | Ashburn | Standby | Async streaming copy for recovery. App never reads from it. |

**Sheet: Containers**

| GatePass production containers |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| What is running now, read from each host by the inventory agent, 2026-01-12 08:40 |   |   |   |   |   |   |   |   |
| Host | Container | Image | Tag | Digest | CPU limit | Memory limit GB | Started | Status |
| gp-edge01 | edge | registry.thornwellinstitution.org/gatepass/edge | 1.26.2-3 | sha256:6741b6df86728bdcaa3b007fdf15f8759d5708224b22e2b77905d56836d55f0b | 4 | 4 | 2025-12-09 | Running |
| gp-edge02 | edge | registry.thornwellinstitution.org/gatepass/edge | 1.26.2-3 | sha256:6741b6df86728bdcaa3b007fdf15f8759d5708224b22e2b77905d56836d55f0b | 4 | 4 | 2025-12-09 | Running |
| gp-app01 | api-1 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-07 | Running |
| gp-app01 | api-2 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-07 | Running |
| gp-app01 | api-3 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-07 | Running |
| gp-app02 | api-1 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-07 | Running |
| gp-app02 | api-2 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-07 | Running |
| gp-app02 | api-3 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-07 | Running |
| gp-app03 | api-1 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-08 | Running |
| gp-app03 | api-2 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-08 | Running |
| gp-app03 | api-3 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-08 | Running |
| gp-app04 | api-1 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-08 | Running |
| gp-app04 | api-2 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-08 | Running |
| gp-app04 | api-3 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 4 | 2026-01-08 | Running |
| gp-app05 | api-1 | registry.thornwellinstitution.org/gatepass/passes-api | 5.11.3 | sha256:444b0df4afcb8f2726d50711223e5901baaff4c2651599bc1ffce950397ecc56 | 2 | 4 | 2025-09-16 | Retired |
| gp-app05 | api-2 | registry.thornwellinstitution.org/gatepass/passes-api | 5.11.3 | sha256:444b0df4afcb8f2726d50711223e5901baaff4c2651599bc1ffce950397ecc56 | 2 | 4 | 2025-09-16 | Retired |
| gp-app05 | api-3 | registry.thornwellinstitution.org/gatepass/passes-api | 5.11.3 | sha256:444b0df4afcb8f2726d50711223e5901baaff4c2651599bc1ffce950397ecc56 | 2 | 4 | 2025-09-16 | Retired |
| gp-wrk01 | worker-1 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 3 | 2026-01-08 | Running |
| gp-wrk01 | worker-2 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 3 | 2026-01-08 | Running |
| gp-wrk02 | worker-1 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 3 | 2026-01-08 | Running |
| gp-wrk02 | worker-2 | registry.thornwellinstitution.org/gatepass/passes-api | 5.14.2 | sha256:489bfc68eb0606a851902cdbe82a27fb41a4bb8400e340b5a36069170e898fea | 2 | 3 | 2026-01-08 | Running |
| gp-cache01 | cache | registry.thornwellinstitution.org/platform/redis | 7.2.7 | sha256:9d804cb09a2f42425a99a7a49797720b2506acdcdc1870980de687f885586e1a | 4 | 16 | 2025-12-09 | Running |
| gp-cache02 | cache | registry.thornwellinstitution.org/platform/redis | 7.2.7 | sha256:9d804cb09a2f42425a99a7a49797720b2506acdcdc1870980de687f885586e1a | 4 | 16 | 2025-12-09 | Running (standby) |
| gp-db01 | db | registry.thornwellinstitution.org/platform/postgres | 16.6 | sha256:82f571e5ef25b7678913b5c8a33fc871119fa775c0862886aafb9f120b506718 | 32 | 128 | 2025-12-10 | Running |
| gp-db02 | db | registry.thornwellinstitution.org/platform/postgres | 16.6 | sha256:82f571e5ef25b7678913b5c8a33fc871119fa775c0862886aafb9f120b506718 | 32 | 128 | 2025-12-10 | Running (standby) |

**Sheet: Outside services**

| Outside services GatePass calls |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Traces from production, 2025-12-08 to 2026-01-06, time measured at the API container |   |   |   |   |   |   |   |   |   |   |
| Service | Env setting | Method | Path | p50 ms | p95 ms | p99 ms | Error or decline rate | Calls per day (avg) | Normal status | Sample normal response |
| Capitol Card Pay | PAYMENT\_BASE\_URL | POST | /v2/authorizations | 420 | 1150 | 1790 | 0.021 | 5210 | 201 | {"authorization\_id":"cap\_8f2c61d0a7","status":"approved","amount\_cents":3600,"currency":"USD","auth\_code":"T41877"} |
| Capitol Card Pay | PAYMENT\_BASE\_URL | POST | /v2/authorizations/{id}/capture | 260 | 640 | 950 | 0.001 | 5098 | 200 | {"authorization\_id":"cap\_8f2c61d0a7","status":"captured","captured\_at":"2026-01-06T10:14:22Z"} |
| Members (CRM) | MEMBERS\_BASE\_URL | GET | /crm/v3/members/{member\_no}/benefits | 85 | 310 | 540 | 0.004 | 18420 | 200 | {"member\_no":"TI-204418","level":"Contributor","active":true,"priority\_booking":true,"free\_passes":2} |
| Mail relay | MAIL\_BASE\_URL | POST | /api/send | 60 | 140 | 205 | 0 | 27350 | 202 | {"message\_id":"a91e77c2-5f0b-4d1e-9c55-0b6f2f7c1d20","queued":true} |
| BotWard | BOTCHECK\_BASE\_URL | POST | /siteverify | 110 | 270 | 400 | 0.003 | 41900 | 200 | {"success":true,"score":0.93,"action":"hold"} |

**Sheet: Peak traffic**

| Busiest 15 minutes on record |   |   |   |   |   |
|---|---|---|---|---|---|
| Spring pass release, Tuesday 2025-03-04, 10:00 to 10:15, all visitors, measured at the edge |   |   |   |   |   |
| Method | Route | Example query | Requests per second | p50 ms | p95 ms |
| GET | /api/v5/availability | ?venue=NHH&amp;date=2026-04-04 | 1148 | 9 | 41 |
| GET | /api/v5/venues |   | 164 | 12 | 38 |
| POST | /api/v5/holds |   | 236 | 74 | 210 |
| POST | /api/v5/checkout |   | 142 | 890 | 1980 |
| GET | /api/v5/orders/{ref} |   | 118 | 22 | 66 |
| GET | /api/v5/passes/{ref}/qr |   | 72 | 48 | 120 |
| Total |   |   | 1880 |   |   |

**Sheet: Scheduled jobs**

| Scheduled jobs in GatePass |   |   |   |   |
|---|---|---|---|---|
| Run by the workers |   |   |   |   |
| Job | When | Env switch | What it does | What it touches |
| Hold sweeper | every 30 s | JOB\_HOLD\_SWEEPER\_ENABLED | Frees passes from expired holds | GatePass database, Redis |
| Availability refresh | every 60 s | JOB\_AVAILABILITY\_REFRESH\_ENABLED | Rebuilds the open-slot counts | GatePass database, Redis |
| Reminder mail | daily 06:00 | JOB\_REMINDER\_MAIL\_ENABLED | Mails visitors the day before their visit | Mail relay |
| Finance export | daily 02:00 | JOB\_FINANCE\_EXPORT\_ENABLED | Sends yesterday's paid orders to the ledger | finance-sftp.thornwellinstitution.org |

**Sheet: Database tables**

| GatePass database tables |   |   |
|---|---|---|
| From the production backup of 2026-01-11 02:00. Sizes include indexes. |   |   |
| Table (schema public) | Rows | Size GB |
| visitors | 11842306 | 4.9 |
| orders | 19377514 | 9.6 |
| order\_items | 31260882 | 11.8 |
| passes | 58914730 | 24.7 |
| holds | 2204118 | 0.6 |
| slots | 3618240 | 0.9 |
| venues | 41 | 0.0001 |
| exhibitions | 386 | 0.0004 |
| payments | 6120947 | 3.1 |
| mail\_log | 47730265 | 16.2 |
| audit\_event | 33908214 | 12.4 |
| Total | 214977643 | 84.2 |

## prod-compose.yml

[Open the file](inputs/prod-compose.yml) · YAML, 4 KB

```
# GatePass - production compose file
# repo: digital-services/gatepass-deploy  path: prod/compose.yml
# exported 2026-01-12 by rortega
#
# Same file goes on every prod host. Each host starts only its own profile:
#   gp-edge01/02  --profile edge
#   gp-app01..04  --profile api       (three API containers per host)
#   gp-wrk01/02   --profile worker    (two workers per host)
#   gp-cache01    --profile cache
#   gp-db01       --profile db
#
# Host .env supplies API_TAG, EDGE_TAG, CACHE_TAG, DB_TAG, HOST_SHORT, HOST_IP.
# Passwords and keys come from /etc/gatepass/secrets.env, written by the vault agent.
# Started with:
#   docker compose --env-file .env --env-file /etc/gatepass/secrets.env --profile <name> up -d

name: gatepass

x-logging: &logging
  driver: journald
  options:
    tag: "gatepass/{{.Name}}"

x-app: &app
  image: registry.thornwellinstitution.org/gatepass/passes-api:${API_TAG}
  restart: unless-stopped
  env_file:
    - ./gatepass-prod.env
    - /etc/gatepass/secrets.env
  ulimits:
    nofile: { soft: 65536, hard: 65536 }
  logging: *logging
  stop_grace_period: 45s

x-api: &api
  <<: *app
  profiles: [api]
  cpus: 2
  mem_limit: 4g
  healthcheck:
    test: ["CMD", "curl", "-fsS", "http://localhost:8080/actuator/health/readiness"]
    interval: 10s
    timeout: 3s
    retries: 6
    start_period: 60s

x-worker: &worker
  <<: *app
  profiles: [worker]
  cpus: 2
  mem_limit: 3g
  healthcheck:
    test: ["CMD", "curl", "-fsS", "http://localhost:8080/actuator/health/readiness"]
    interval: 10s
    timeout: 3s
    retries: 6
    start_period: 60s

services:

  edge:
    image: registry.thornwellinstitution.org/gatepass/edge:${EDGE_TAG}
    profiles: [edge]
    restart: unless-stopped
    cpus: 4
    mem_limit: 4g
    ports:
      - "80:80"
      - "443:443"
      - "127.0.0.1:8090:8090"     # stub_status, local only
    sysctls:
      net.core.somaxconn: 4096
    ulimits:
      nofile: { soft: 65536, hard: 65536 }
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro,Z
      - /etc/pki/gatepass:/etc/nginx/tls:ro
      - edge-cache:/var/cache/nginx
    logging: *logging

  # INSTANCE_ID goes into hold and order references, so it has to be different
  # for every API and worker container.
  api-1:
    <<: *api
    ports: ["8081:8080"]
    environment:
      INSTANCE_ID: ${HOST_SHORT}-api-1
  api-2:
    <<: *api
    ports: ["8082:8080"]
    environment:
      INSTANCE_ID: ${HOST_SHORT}-api-2
  api-3:
    <<: *api
    ports: ["8083:8080"]
    environment:
      INSTANCE_ID: ${HOST_SHORT}-api-3

  # Same image as the API, switched to background work by APP_ROLE.
  worker-1:
    <<: *worker
    environment: &worker-env
      APP_ROLE: worker
      JAVA_OPTS: "-Xms1792m -Xmx1792m -XX:+UseG1GC -XX:MaxGCPauseMillis=200"
      DB_POOL_MAX: "10"
      DB_POOL_MIN_IDLE: "10"
      INSTANCE_ID: ${HOST_SHORT}-worker-1
  worker-2:
    <<: *worker
    environment:
      <<: *worker-env
      INSTANCE_ID: ${HOST_SHORT}-worker-2

  cache:
    image: registry.thornwellinstitution.org/platform/redis:${CACHE_TAG}
    profiles: [cache]
    restart: unless-stopped
    cpus: 4
    mem_limit: 16g
    ports: ["6379:6379"]
    command: ["redis-server", "/etc/redis/redis.conf", "--requirepass", "${REDIS_PASSWORD}"]
    sysctls:
      net.core.somaxconn: 4096
    volumes:
      - ./redis.conf:/etc/redis/redis.conf:ro,Z
    logging: *logging

  db:
    image: registry.thornwellinstitution.org/platform/postgres:${DB_TAG}
    profiles: [db]
    restart: unless-stopped
    cpus: 32
    mem_limit: 128g
    shm_size: 8g
    ports: ["5432:5432"]
    command: ["postgres", "-c", "config_file=/etc/postgresql/postgresql.conf"]
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_INITDB_ARGS: "--data-checksums --encoding=UTF8 --locale=en_US.UTF-8"
    volumes:
      - ./postgresql.conf:/etc/postgresql/postgresql.conf:ro,Z
      - /data/pgdata:/var/lib/postgresql/data:Z
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d gatepass"]
      interval: 10s
      timeout: 3s
      retries: 6
    stop_grace_period: 120s
    logging: *logging

volumes:
  edge-cache:
```

## prod-nginx.conf

[Open the file](inputs/prod-nginx.conf) · CONF file, 5 KB

```
# GatePass edge - production (gp-edge01, gp-edge02 carry the same file)
# repo: digital-services/gatepass-deploy  path: prod/nginx.conf
# exported 2026-01-12 by rortega

worker_processes  auto;            # 4 vCPU hosts, so 4 workers
worker_rlimit_nofile  65536;
error_log  /dev/stderr warn;
pid        /run/nginx.pid;

events {
    worker_connections  8192;
    multi_accept        on;
}

http {
    include       mime.types;
    default_type  application/octet-stream;
    server_tokens off;

    # Visitors reach us through the CDN. Trust its address ranges only.
    set_real_ip_from  198.51.100.0/24;
    set_real_ip_from  203.0.113.0/24;
    real_ip_header    X-Forwarded-For;
    real_ip_recursive on;

    log_format gp escape=json '{"t":"$time_iso8601","ip":"$remote_addr","m":"$request_method",'
                              '"u":"$uri","s":$status,"rt":$request_time,"urt":"$upstream_response_time",'
                              '"ua":"$upstream_addr","cache":"$upstream_cache_status"}';
    access_log /dev/stdout gp buffer=64k flush=2s;

    sendfile on;
    tcp_nopush on;
    keepalive_timeout  65;
    keepalive_requests 1000;
    client_max_body_size 64k;

    gzip on;
    gzip_types application/json application/javascript text/css image/svg+xml;
    gzip_min_length 1024;

    # Per visitor
    limit_req_zone  $binary_remote_addr  zone=visitor:50m      rate=10r/s;
    limit_req_zone  $binary_remote_addr  zone=holds:20m        rate=2r/s;
    # All visitors together. Finance and the card processor agreed 400 r/s for
    # checkout, half on each edge. (INC-20981, spring 2024)
    limit_req_zone  $server_name         zone=checkout_all:1m  rate=200r/s;
    limit_req_status 429;

    proxy_cache_path /var/cache/nginx/avail levels=1:2 keys_zone=avail:50m max_size=2g inactive=2m use_temp_path=off;

    upstream passes_api {
        zone passes_api 256k;
        least_conn;
        server gp-app01.prod.thornwellinstitution.org:8081 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app01.prod.thornwellinstitution.org:8082 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app01.prod.thornwellinstitution.org:8083 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app02.prod.thornwellinstitution.org:8081 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app02.prod.thornwellinstitution.org:8082 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app02.prod.thornwellinstitution.org:8083 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app03.prod.thornwellinstitution.org:8081 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app03.prod.thornwellinstitution.org:8082 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app03.prod.thornwellinstitution.org:8083 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app04.prod.thornwellinstitution.org:8081 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app04.prod.thornwellinstitution.org:8082 max_conns=250 max_fails=3 fail_timeout=10s;
        server gp-app04.prod.thornwellinstitution.org:8083 max_conns=250 max_fails=3 fail_timeout=10s;
        # gp-app05 pulled 2025-11-18, CHG-30417
        keepalive 64;
        keepalive_timeout 60s;
    }

    server {
        listen 80 default_server;
        server_name _;
        return 301 https://$host$request_uri;
    }

    server {
        listen 443 ssl backlog=4096;
        http2 on;
        server_name passes.thornwellinstitution.org;

        ssl_certificate      /etc/nginx/tls/fullchain.pem;
        ssl_certificate_key  /etc/nginx/tls/privkey.pem;
        ssl_protocols        TLSv1.2 TLSv1.3;
        ssl_session_cache    shared:tls:20m;
        ssl_session_timeout  1h;

        proxy_http_version 1.1;
        proxy_set_header Connection "";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto https;
        proxy_connect_timeout 2s;
        proxy_read_timeout    15s;
        proxy_send_timeout    15s;
        proxy_next_upstream   error timeout http_503;
        proxy_next_upstream_tries 2;

        location = /healthz {
            access_log off;
            default_type text/plain;
            return 200 "ok\n";
        }

        location /actuator/ { return 404; }

        location = /api/v5/availability {
            limit_req zone=visitor burst=20 nodelay;
            proxy_cache avail;
            proxy_cache_key "$uri?$args";
            proxy_cache_valid 200 5s;
            proxy_cache_lock on;
            proxy_cache_use_stale updating error timeout;
            add_header X-Cache $upstream_cache_status always;
            proxy_pass http://passes_api;
        }

        location = /api/v5/holds {
            limit_req zone=holds burst=4 nodelay;
            proxy_pass http://passes_api;
        }

        location = /api/v5/checkout {
            limit_req zone=holds burst=4 nodelay;
            limit_req zone=checkout_all burst=200 nodelay;
            proxy_pass http://passes_api;
        }

        location /api/ {
            limit_req zone=visitor burst=20 nodelay;
            proxy_pass http://passes_api;
        }

        # Pages, images and scripts are served by the CDN, not from here.
        location / { return 404; }
    }

    server {
        listen 8090;
        location = /nginx_status { stub_status; access_log off; }
        location / { return 404; }
    }
}
```

## prod-postgresql.conf

[Open the file](inputs/prod-postgresql.conf) · CONF file, 2 KB

```
# GatePass PostgreSQL 16 - production, gp-db01 (32 vCPU / 128 GB container)
# repo: digital-services/gatepass-deploy  path: prod/postgresql.conf
# exported 2026-01-12 by rortega
# Anything not listed is at the PostgreSQL default.

cluster_name = 'gatepass-prod'
listen_addresses = '*'
port = 5432
password_encryption = scram-sha-256

# connections: 12 API x 30, 4 workers x 10, rest for admin and monitoring
max_connections = 500
superuser_reserved_connections = 5

# memory
shared_buffers = 32GB                   # 25% of container memory
effective_cache_size = 96GB             # 75% of container memory
work_mem = 32MB                         # per sort or hash
maintenance_work_mem = 2GB
huge_pages = try

# cpu
max_worker_processes = 32
max_parallel_workers = 16
max_parallel_workers_per_gather = 4     # per query
max_parallel_maintenance_workers = 4

# planner
random_page_cost = 1.1
effective_io_concurrency = 200
default_statistics_target = 250
jit = off

# write-ahead log and checkpoints
wal_level = replica
synchronous_commit = on
synchronous_standby_names = ''          # gp-db02 follows asynchronously
wal_compression = on
wal_buffers = 64MB
checkpoint_timeout = 15min
checkpoint_completion_target = 0.9
max_wal_size = 32GB                     # set from total write volume on release days
min_wal_size = 8GB
max_wal_senders = 10

# backup
archive_mode = on
archive_command = 'pgbackrest --stanza=gatepass-prod archive-push %p'
archive_timeout = 300

# autovacuum
autovacuum = on
autovacuum_naptime = 30s
autovacuum_vacuum_scale_factor = 0.02
autovacuum_analyze_scale_factor = 0.01

# timeouts
idle_in_transaction_session_timeout = 30s
lock_timeout = 5s

# statistics and logs
shared_preload_libraries = 'pg_stat_statements'
pg_stat_statements.max = 10000
pg_stat_statements.track = top
track_io_timing = on
log_destination = 'stderr'
logging_collector = off
log_min_duration_statement = 500
log_checkpoints = on
log_lock_waits = on
log_autovacuum_min_duration = 1000
log_line_prefix = '%m [%p] %q%u@%d %a '
timezone = 'America/New_York'
```

## prod-redis.conf

[Open the file](inputs/prod-redis.conf) · CONF file, 1 KB

```
# GatePass Redis - production, gp-cache01 (4 vCPU / 16 GB container)
# repo: digital-services/gatepass-deploy  path: prod/redis.conf
# exported 2026-01-12 by rortega
# Password is added on the command line in compose.yml.

bind 0.0.0.0
port 6379
protected-mode yes
tcp-backlog 4096
tcp-keepalive 60
timeout 0
maxclients 10000

# 75% of container memory
maxmemory 12gb
maxmemory-policy volatile-lru
maxmemory-samples 5
lazyfree-lazy-eviction yes
lazyfree-lazy-expire yes

# Nothing is kept across restarts
save ""
appendonly no

# Expiry events release holds that ran out
notify-keyspace-events Ex

slowlog-log-slower-than 10000
slowlog-max-len 512
latency-monitor-threshold 50
loglevel notice
```
