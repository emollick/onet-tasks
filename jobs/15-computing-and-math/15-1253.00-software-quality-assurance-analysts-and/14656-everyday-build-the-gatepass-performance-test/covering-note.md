Hi Mark,

`gatepass-perf-build.zip` is ready for Tyler. It has a folder for each box, the smoke check, the build sheet and a `README.txt` with every command he needs. I rehearsed the scripts on a test machine, but not with your real GatePass, nginx or WireMock images, because I couldn't reach the registry.

**What gets built**

| | Production | PERF |
|---|---|---|
| Edge | 2 | 1, full size (can't go below one) |
| API containers | 12 | 3 |
| Workers | 4 | 1 |
| Redis | 4 vCPU, 16 GB | 1 vCPU, 4 GB |
| Postgres | 32 vCPU, 128 GB | 8 vCPU, 32 GB |
| Peak load | 1,880 requests/s | 470 requests/s |

It starts on 5.14.2, which production is running now.

**For Tyler**
- **Start the database box first, right at 09:00.** Allow about 90 minutes. Beatriz measured 55 for the restore, and the rest is my estimate. If the load hasn't started by 11:00, leave the app box for another day.
- **A second run is safe.** It leaves a loaded database alone unless he adds `--replace-database`.

**For Nadia**
- **Changing version:** edit `API_TAG` in `perf-app-01/.env`, then run `install.sh` again. This needs sudo, and as far as I can see only Tyler has it.
- **Fair comparison:** reload the database between the 5.14.2 and rc2 runs, which is another 90 minutes or so.
- **Reading results:** the database is full-size with a quarter of the memory, so it may look slower than production. The edge and Redis have more room to spare than in production, so PERF could miss a bottleneck there.

**What only Wednesday can show**
- **Finance key:** PERF isn't issued one. If GatePass won't start without it, `install.sh` stops and shows the log.
- **Card payment stub:** I assumed the request sends its amount as `amount_cents`, like the sample response. The smoke check can't confirm that, so someone who knows the GatePass code should. If it's wrong, the stub answers $36.00 for every order.

In the rehearsal, the only check that failed was the database CPU limit, because the test machine was too small for 8 vCPU. The build sheet lists the few settings the standard doesn't settle, and none needs an answer before Wednesday.
