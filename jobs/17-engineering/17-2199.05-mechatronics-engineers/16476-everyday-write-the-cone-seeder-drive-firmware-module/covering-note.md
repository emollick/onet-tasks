I've written the cone drive module and its unit tests. They build with the supplied Makefile without warnings, and all 49 tests pass. Nothing has run on the target yet.

**Field log replay:** it gives 6 plots, 1 missed trip and exactly 16,000 steps in each plot. That matches Mason's notes in the log header. The largest lag was 147 steps.

**Method:** each tick issues the largest step batch that still lets the cone ramp down and stop on the target. The cone therefore can't pass the target, even if the planter stops dead. The worst steady-speed lag up to 5,000 steps/s was 193 steps, against the limit of 320. The file header explains this for Piotr.

**Please check these two readings of the SRS:**
- **CD-22, homing stop:** I count the 180 steps from the cone position when the edge is first read, so that tick's own batch is included. The cone stops 180 to 199 steps into the 400-step flag. Counting from the next tick would add up to 20 steps.
- **CD-11, motor enable delay:** the first step comes on the third tick after the one that follows `cone_drive_home()`. That is one tick more than the minimum, so task jitter can't cut the 20 ms short.

**For Piotr:**
- **RAM:** the module uses 60 bytes of static RAM when compiled for Cortex-M0+ with clang; the limit is 128.
- **Timing:** each tick makes at most one 64-bit division. I expect it to be well inside 200 µs, but I have not measured it, so please check it on the target.
- **Running the tests:** `field_log_2026-04-29.csv` must be in the same folder as the source.

**For Robert and Mason:**
- **Short plots:** at the log's speed of about 1.3 m/s, a 1,500 mm plot will raise the lag fault. The step rate limit allows only 1.125 m/s at that length.
- **Lag at higher speed:** above 5,000 steps/s the lag grows to about 1,140 steps (7% of a revolution) at full rate, without a fault. The SRS sets no limit there.
- **Lost steps:** the flag check can't see a loss of fewer than about 180 steps. Small losses add up from plot to plot until the cone leaves the flag or is homed again.

I put "Issue A, 2026-05-14, A. Morrison" in both file headers, because SWP-012 requires an author. Please correct it if that should read differently. `cone_drive.h` and `bsp_cone.h` are unchanged.

Files are in output/:
- cone_drive.c
- test_cone_drive.c
- test_results.txt
