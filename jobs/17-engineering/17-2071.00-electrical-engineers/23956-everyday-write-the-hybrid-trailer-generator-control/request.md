**Lolo Ridge Mobile Power, Missoula: Engineering Work Order**

| | |
|---|---|
| WO | CF-2026-0418 |
| Opened | Mon 14 Sep 2026, Fatima Stephens (Controls) |
| Queue | Controls firmware |
| Product | HPT-60 hybrid trailer, PCM-4 controller |
| Type | New module |
| Needed by | Thu 17 Sep, end of day |

**Title:** Write genload, the generator and load management module for HPT-60

**Description**

The HPT-60 needs its generator start/stop, KG transfer, battery charge setpoint and feeder shedding code. Randy's functional description and signal list are both at rev C and the interface header is frozen, so please write the module to those.

Put it in C as `genload.c`. Add your working data to `gl_t` in `genload.h` and leave the rest of the header as it is, because io_scan and the HMI already build against it.

Run it on the host bench against all eight cases and fix whatever turns up. Don't change `bench.c` or the case file. If a case ends somewhere other than where the functional description says it should, the module is wrong.

Jesse Lewis loads it on trailer HPT60-003 Friday morning for the yard test. Linh Taylor will compare the trailer against your bench log, so the log has to come from the code you hand in.

**Attached**

- `LRMP-FD-0612_rC_HPT-60_genload.docx`: functional description
- `LRMP-SL-0612_rC_HPT-60_signals_setpoints.xlsx`: signals and setpoints
- `genload.h`: interface
- `bench.c`, `cases.csv`: host bench and cases. Build and run lines are at the top of `bench.c`
- `camp_profile_2026-08-14.csv`: one day of feeder load from our loggers at Skookum Butte camp, PV scaled to the HPT-60 array. The bench reads it
- `batt_heater.c`: released module, for house style only. It is not part of this build

**Hand back**

- `genload.c`
- `genload.h`
- `bench_log.csv` and `bench_summary.csv` from the final run

Fatima Stephens
fstephens@loloridgemobile.com
