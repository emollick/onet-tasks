**DSQ-4471: Install package for the GatePass PERF environment**

Opened: Thursday, January 15, 2026
Requested by: Mark Perkins, QA Manager, Digital Services
Team: QA Environments
Needed by: Tuesday, January 20, end of day

Hi there,

Good news, Carolyn's team finally handed over the two PERF boxes for GatePass, our timed-entry pass service. Could you put together the install package? Tyler installs it Wednesday morning, and Nadia starts load runs on Monday the 26th so we know where we stand before the spring pass release in March.

We're going for production at quarter scale. Postgres gets perf-db-01 to itself, and everything else goes on perf-app-01. Build it on the versions production is running now. Nadia wants a baseline on those first, then she'll move to 5.15.0-rc2 just by changing API_TAG, so please keep that in one place.

What I need back is one zip, `gatepass-perf-build.zip`, with:

- a folder for each box, with its compose file, env and config files, and install script (stub files go with the app box)
- a smoke check script Tyler can run once both boxes are up
- the build sheet, as a Word doc

Section 7 of our standard (DS-QA-014) says what the package and build sheet should cover. You won't have a login on the boxes, so Tyler will be working only from what's in the zip.

Attached:

- `prod-compose.yml`, `prod-nginx.conf`, `gatepass-prod.env`, `prod-postgresql.conf`, `prod-redis.conf`: Russell's export of the production setup from Monday
- `gatepass_prod_inventory_2026-01-12.xlsx`: hosts, running containers, outside services, peak traffic, jobs, table sizes
- `RE_GatePass_PERF_boxes_ready_REQ-118340.eml`: Carolyn's handover details, plus Beatriz's note on the masked database
- `DS-QA-014_performance_test_environments.docx`: the standard

Thanks a bunch!

Mark
