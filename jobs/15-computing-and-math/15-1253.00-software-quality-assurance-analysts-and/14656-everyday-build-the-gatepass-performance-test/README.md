# Build the GatePass performance test environment package

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14656

> **O\*NET task:** Install and configure recreations of software production environments to allow testing of software performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a museum pass service's production setup into a quarter-scale performance test environment that an administrator can install, with config files, scripts and a build sheet. |
|:---|:---|
| Employer (invented) | Thornwell Institution (museums and research), Washington, DC |
| To hand over | Zip package with compose and config files, install and smoke check scripts, and a Word build sheet |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 24) |
| Left for a person after the AI | **15 minutes**, so 98.8% of a person's time is saved (three judges: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **DSQ-4471: Install package for the GatePass PERF environment**
>
> Opened: Thursday, January 15, 2026  
> Requested by: Mark Perkins, QA Manager, Digital Services  
> Team: QA Environments  
> Needed by: Tuesday, January 20, end of day
>
> Hi there,
>
> Good news, Carolyn's team finally handed over the two PERF boxes for GatePass, our timed-entry pass service. Could you put together the install package? Tyler installs it Wednesday morning, and Nadia starts load runs on Monday the 26th so we know where we stand before the spring pass release in March.
>
> We're going for production at quarter scale. Postgres gets perf-db-01 to itself, and everything else goes on perf-app-01. Build it on the versions production is running now. Nadia wants a baseline on those first, then she'll move to 5.15.0-rc2 just by changing API_TAG, so please keep that in one place.
>
> What I need back is one zip, `gatepass-perf-build.zip`, with:
>
> - a folder for each box, with its compose file, env and config files, and install script (stub files go with the app box)
> - a smoke check script Tyler can run once both boxes are up
> - the build sheet, as a Word doc
>
> Section 7 of our standard (DS-QA-014) says what the package and build sheet should cover. You won't have a login on the boxes, so Tyler will be working only from what's in the zip.
>
> Attached:
>
> - `prod-compose.yml`, `prod-nginx.conf`, `gatepass-prod.env`, `prod-postgresql.conf`, `prod-redis.conf`: Russell's export of the production setup from Monday
> - `gatepass_prod_inventory_2026-01-12.xlsx`: hosts, running containers, outside services, peak traffic, jobs, table sizes
> - `RE_GatePass_PERF_boxes_ready_REQ-118340.eml`: Carolyn's handover details, plus Beatriz's note on the masked database
> - `DS-QA-014_performance_test_environments.docx`: the standard
>
> Thanks a bunch!
>
> Mark

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-QA-014\_performance\_test\_environments.docx](inputs/DS-QA-014_performance_test_environments.docx) · Word document, 40 KB
- [RE\_GatePass\_PERF\_boxes\_ready\_REQ-118340.eml](inputs/RE_GatePass_PERF_boxes_ready_REQ-118340.eml) · email, 4 KB
- [gatepass-prod.env](inputs/gatepass-prod.env) · ENV file, 3 KB
- [gatepass\_prod\_inventory\_2026-01-12.xlsx](inputs/gatepass_prod_inventory_2026-01-12.xlsx) · Excel workbook, 14 KB
- [prod-compose.yml](inputs/prod-compose.yml) · YAML, 4 KB
- [prod-nginx.conf](inputs/prod-nginx.conf) · CONF file, 5 KB
- [prod-postgresql.conf](inputs/prod-postgresql.conf) · CONF file, 2 KB
- [prod-redis.conf](inputs/prod-redis.conf) · CONF file, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [gatepass-perf-build.zip](output/gatepass-perf-build.zip) · ZIP archive, 74 KB

Covering note. The graders had it too.

> Hi Mark,
>
> `gatepass-perf-build.zip` is ready for Tyler. It has a folder for each box, the smoke check, the build sheet and a `README.txt` with every command he needs. I rehearsed the scripts on a test machine, but not with your real GatePass, nginx or WireMock images, because I couldn't reach the registry.
>
> **What gets built**
>
> | | Production | PERF |
> |---|---|---|
> | Edge | 2 | 1, full size (can't go below one) |
> | API containers | 12 | 3 |
> | Workers | 4 | 1 |
> | Redis | 4 vCPU, 16 GB | 1 vCPU, 4 GB |
> | Postgres | 32 vCPU, 128 GB | 8 vCPU, 32 GB |
> | Peak load | 1,880 requests/s | 470 requests/s |
>
> It starts on 5.14.2, which production is running now.
>
> **For Tyler**
> - **Start the database box first, right at 09:00.** Allow about 90 minutes. Beatriz measured 55 for the restore, and the rest is my estimate. If the load hasn't started by 11:00, leave the app box for another day.
> - **A second run is safe.** It leaves a loaded database alone unless he adds `--replace-database`.
>
> **For Nadia**
> - **Changing version:** edit `API_TAG` in `perf-app-01/.env`, then run `install.sh` again. This needs sudo, and as far as I can see only Tyler has it.
> - **Fair comparison:** reload the database between the 5.14.2 and rc2 runs, which is another 90 minutes or so.
> - **Reading results:** the database is full-size with a quarter of the memory, so it may look slower than production. The edge and Redis have more room to spare than in production, so PERF could miss a bottleneck there.
>
> **What only Wednesday can show**
> - **Finance key:** PERF isn't issued one. If GatePass won't start without it, `install.sh` stops and shows the log.
> - **Card payment stub:** I assumed the request sends its amount as `amount_cents`, like the sample response. The smoke check can't confirm that, so someone who knows the GatePass code should. If it's wrong, the stub answers \$36.00 for every order.
>
> In the rehearsal, the only check that failed was the database CPU limit, because the test machine was too small for 8 vCPU. The build sheet lists the few settings the standard doesn't settle, and none needs an answer before Wednesday.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The sizing, settings, stand-in services, database load and build sheet are sound. But the promised one-line version change can end in seven false failures and an instruction not to start load runs, which would stall Nadia.
  - Correct the app box installer so running it again, as when changing version, does not block the web front end from its settings file and trigger false failures. (15 minutes)
- **20 minutes** (counts). The package is complete, correctly scaled and clear enough to install from. But the planned switch to the new version reruns the installer, which can trigger false failures and a warning not to start testing.
  - Change the app box installer so that running it again, as when switching version, no longer locks the running web front end out of its settings file, and repack the zip. (20 minutes)
- **20 minutes**. The sizing, settings, stubs, database load and instructions are sound. But the planned move to the next version reruns the installer, which can trigger seven false failures and a warning not to start load runs.
  - Change the app box installer so a repeat run, such as a version change, no longer locks the running web front end out of its settings file, then test a repeat run. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Rerunning the app box installer, as when changing version, can lock the running web front end out of its own settings file under the boxes' security system (SELinux). The smoke check then shows seven false failures and says not to start load runs. *(does not work)*

The verdict: The package is complete, with correct scaling, versions, stubs and peak load, and clear instructions. Its one real fault is that rerunning the app installer, as the planned version change requires, can make the smoke check report false failures on these security-enforced boxes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Scaling is right throughout, including subtle edge and database limits, and the database loads safely under a temporary name until row counts match. | Scales every production setting correctly by the standard, with reasons, and wraps it in careful install scripts that never overwrite a loaded database. | Scales every production setting correctly to a quarter and loads the database so that a failed or repeated install cannot damage good data. |
| What holds it back | Rerunning the app installer to change version can lock the running web front end out of its settings file, causing seven false smoke-check failures. | Rerunning the app installer to change version can lock the web front end's settings file, so the smoke check reports seven false failures. | Rerunning the app installer, as the version change requires, can make the smoke check report seven false failures and wrongly block load runs. |
| Why this grade | Wednesday's first install should work as written, and the settings, stubs and build sheet are more careful than most professionals manage. The version-change rerun can raise false alarms, which costs time but is easily fixed. | Wednesday's install and the baseline should work from the zip alone, and the sizing and build sheet are unusually thorough. The version-change fault would cost Nadia some confusion and a fix, but most professionals' packages would carry more errors. | Wednesday's first install and the baseline should work, with careful scaling, safe database loading and clear instructions. The false alarm on a version change would cost some hours, but most professionals' packages would carry more or worse faults. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The sizing, settings, stubs and instructions are sound and complete. But the database installer will probably stop after its 55-minute restore, and rerunning fails the same way, which could cost Tyler his Wednesday window. The fix is small.
  - Change the step after the database restore so it only refreshes statistics, not a full clean-up of eight tables at once, then test that the script still runs. (15 minutes)
- **15 minutes** (counts). The package is complete and carefully scaled, but the database install will probably stop after its 55-minute restore, and running it again repeats the failure. Tyler has only the zip and a four-hour window, so fix that first.
  - Change the step after the database restore so it only refreshes statistics, then test it, because the current cleaning step will probably run out of shared memory and stop the install. (15 minutes)
- **20 minutes**. The sizing, settings, stubs and instructions are sound. But the database install will probably stop after its 55-minute restore, and a rerun fails the same way, which could use up Wednesday's window. The fix is small.
  - Change the step after the database restore so it only refreshes statistics, instead of also cleaning eight tables at once, then rerun it briefly and rebuild the zip. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. After the 55-minute database restore, the statistics step cleans eight tables at once and will probably run out of the container's 2 GB shared memory. The install then stops, and a rerun repeats the restore and fails again. It should only refresh statistics. *(does not work)*

Slips that would do no harm:

1. The build sheet says the scripts ran start to finish on a test machine too small for 8 processors. The database installer refuses any machine with fewer than 10, so something was altered for the rehearsal, and this should have been stated. *(fact or figure)*

The verdict: The sizing, versions, scaled limits, stubs and build sheet are right and thoroughly explained. But the database installer will probably fail just after the 55-minute restore, and again on every retry, which could cost Tyler his Wednesday window unless one command is changed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **2** | 2 |
| Accuracy | about the same | worse | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | worse |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Scaling is right throughout, every changed setting has a reason, and the smoke check really proves containers, limits, database path and stub delays. | Scaling is careful and fully explained: one-edge checkout limit, connection caps, realistic stub delays, peak load per route and a searching smoke check. | Scaling is right throughout, including connection and checkout limits across two edges, and every changed setting is listed with both values and a reason. |
| What holds it back | The database installer's statistics step will probably run out of shared memory after the 55-minute restore, and a rerun repeats the same failure. | The database installer will probably fail just after the 55-minute restore, and rerunning it repeats the restore and the failure. | After the 55-minute restore, the database installer vacuums eight tables at once, probably exhausts shared memory and stops; a rerun repeats the failure. |
| Why this grade | Sizing, stubs, checks and build sheet are above the usual standard. But the database install will probably stop after an hour on the day, and Tyler must diagnose it himself. The fix is small, the disruption is not. | Nearly everything is excellent, but the database install will likely stop after an hour's loading, and again on rerun. Tyler has only this package and a four-hour window, so it needs a small fix before use. | The settings, stubs, checks and build sheet are excellent. But the database install will probably stop after an hour and fail again on rerun, costing Tyler his change window. It needs a small fix before use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Sizing: worked out copies, CPU and memory from the inventory and the standard. Edge 1, API 3, worker 1, Redis 1 vCPU/4 GB and db 8 vCPU/32 GB all match, and both boxes keep the required headroom.
- Settings: compared every PERF config file with its production original. The scaled totals (3000, 600, 100 r/s, 125 connections, 8GB/24GB, 3gb) are right, the changes are listed in the build sheet, and no production names are left active.
- Peak load: each route divided by 4 and the 470 total are correct, and so are the shares.
- Stubs: ran the mappings in real WireMock 3.10.0 with the package's main options. All five calls gave the right status and body, ids were unique, and the Members delay measured p50 95 ms and p95 323 ms.
- Stub delay sums: sigma, p95 and p99 figures in the build sheet recalculate correctly.
- Compose files: both parse with docker compose and resolve HOST\_IP, API\_TAG and the secrets. All three scripts pass a bash syntax check.
- Row counts and image digests match the inventory.
- Database install: ran the installer's vacuumdb command on PostgreSQL 16 with the package's postgresql.conf (shared\_buffers lowered to fit the test machine), a 2 GB /dev/shm and multi-GB tables. It failed every time with a shared memory error.
- Build sheet: rendered all 9 pages. All six required sections are there and readable.

Inspector 2:

- Read the brief, the standard, the inventory and the handover email first, and worked out scaling, copies, limits and peak load: 3 API, 1 worker, 1 edge, Redis 1 vCPU/4 GB, database 8 vCPU/32 GB and 470 requests/s all match.
- Diffed nginx.conf and gatepass-perf.env against the production files, and compared redis.conf, postgresql.conf and the compose files by reading: every change I found is listed in the build sheet. Checkout limit, waiting room, worker\_processes, trusted subnet, archive off and finance export off are right.
- Checked the expected row counts against the inventory: all 11 tables match.
- Recalculated the stub sigmas and p99 figures: correct.
- Ran the stub mappings in the real WireMock 3.10.0 standalone jar with the package's options: all five calls gave the right status and body, ids were random, and 200 card authorizations gave p50 458 ms and p95 1,129 ms.
- Ran the installer's vacuumdb command on PostgreSQL 16.15 with the submitted postgresql.conf (only shared\_buffers, max\_wal\_size, port and paths changed), a 2 GB /dev/shm and five synthetic 2.5 GB tables with two indexes each: it FAILED with 'could not resize shared memory segment ... No space left on device'. A quarter-scale version failed the same way.
- Read both install scripts, the smoke check and the README steps line by line: rerun protection, replace-database flow and back-out are sound apart from the mistakes listed.
- Rendered the build sheet and looked at all 9 pages at reduced size: all six required sections are there and nothing overlaps or is cut off.
- Not tested: the GatePass, edge and platform images, and the compose files under Docker, because no Docker daemon was running. My final cleanup command was refused, so a test PostgreSQL, a WireMock process and test files in /work/pgt and /work/wm may remain.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Copies and limits: edge 1 (2/4 rounded up) at 4 vCPU/4 GB; API 3 (12/4; retired gp-app05 not counted) at 2 vCPU/4 GB; worker 1 (4/4) at 2 vCPU/3 GB; Redis 1 at 1 vCPU/4 GB; Postgres 1 at 8 vCPU/32 GB; one WireMock at 2 vCPU/2 GB. No standby cache or database. App box total 15 of 20 vCPU and 25 of 48 GB; db box 8 of 12 vCPU and 32 of 48 GB.
   - The work **agrees**
2. Versions from the running-container list: edge 1.26.2-3, passes-api 5.14.2 (API and worker, one API\_TAG), redis 7.2.7, postgres 16.6, wiremock 3.10.0. Not 5.11.3 (retired host) and not 5.15.0-rc2 (later run).
   - The work **agrees**
3. PostgreSQL scaled to a quarter: shared\_buffers 8GB, effective\_cache\_size 24GB, maintenance\_work\_mem 512MB, wal\_buffers 16MB, max\_worker\_processes 8, max\_parallel\_workers 4, max\_wal\_size 8GB, min\_wal\_size 2GB, max\_connections 125, container shm\_size 2g. Unchanged: work\_mem 32MB, max\_parallel\_workers\_per\_gather 4, planner, checkpoint and timeout settings. archive\_command to the production pgBackRest stanza removed or archiving off; cluster\_name gatepass-perf.
   - The work **agrees**
4. Connections: per-container pools stay 30 (API) and 10 (worker), so 3 x 30 + 1 x 10 = 100 connections, inside max\_connections 125. API heap stays 2560m, worker heap 1792m, Tomcat threads 200. Redis maxmemory 3gb (75% of 4 GB), volatile-lru unchanged.
   - The work **agrees**
5. Service-wide limits: edge checkout\_all is 200 r/s on each of two edges = 400 r/s, so 100 r/s on the single PERF edge (burst 2 x 200 = 400, so 100). WAITING\_ROOM\_ADMIT\_PER\_MIN 12000 to 3000; CHECKOUT\_MAX\_CONCURRENT 2400 to 600. Per-visitor limits stay at 10 r/s and 2 r/s.
   - The work **agrees**
6. Edge: worker\_processes must come out as 4 (set to 4 or pin CPUs), because auto would count the 20 vCPU of the box; set\_real\_ip\_from 10.48.72.0/28 replaces the CDN ranges; server\_name gatepass-perf.thornwellinstitution.org; certificate from /etc/pki/gatepass-perf; upstream lists the three PERF API containers.
   - The work **agrees**
7. Stub delays as WireMock lognormal, median = p50, sigma = ln(p95/p50)/1.645: authorization 420 ms/0.61, capture 260/0.55, member benefits 85/0.79, mail 60/0.52, bot check 110/0.55. Authorization and mail message IDs generated per call. Finance export job off; hold sweeper, availability refresh and reminder mail stay on; Spring profile stays prod; trace label becomes perf.
   - The work **agrees**
8. Peak load at quarter scale: 470 requests/s in total (1,880/4): availability 287, venues 41, holds 59, checkout 35.5, orders 29.5, QR 18. Main known differences: 84 GB database fits in production's 128 GB but not in 32 GB, so more disk reads; 3,000 against 12,000 IOPS is exactly a quarter; one edge at full size is twice the scaled edge capacity; app tiers share one box; no CDN, standby or WAL archiving.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
