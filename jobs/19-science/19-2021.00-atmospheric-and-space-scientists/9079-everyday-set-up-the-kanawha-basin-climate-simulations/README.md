# Set up the Kanawha Basin climate simulations

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 9079

> **O\*NET task:** Conduct numerical simulations of climate conditions to understand and predict global or regional weather patterns.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the model configuration files and job-by-job run schedule for two ten-year regional climate simulations of heavy rainfall over the Kanawha River basin. |
|:---|:---|
| Employer (invented) | Coalsmouth Consulting Engineers, Inc., Charleston, WV |
| To hand over | Two WRF configuration files (namelist.wps, namelist.input) and an Excel run schedule workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **10 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Roger Miller, Manager, Atmospheric Modeling  
> **To:** Atmospheric Modeling Group, production setup  
> **Date:** Monday, 14 September 2026, 8:52 AM  
> **Subject:** FW: 26-0417 Kanawha Basin downscaling: plan approved
>
> Good morning,
>
> Please see Victoria's message below. I would be grateful if you would prepare the production setup for these simulations, working from the approved plan and the pilot files. Please let me have the following by noon on Thursday, 17 September:
>
> 1. `namelist.wps`, covering the full period for both domains.
> 2. `namelist.input`, set for the first job of chain CTL-A.
> 3. The run schedule as an Excel workbook. It should contain the job-by-job segment schedule for all four chains with planned start and finish times, the domain geometry with the clearances achieved, and the estimates of run time, core-hours and storage against our allocation.
>
> Lars will run WPS from your file on Friday and will load both namelists as delivered, so they should be complete. Janice Reynolds will receive the workbook, and it should therefore be in a condition to send to her.
>
> Thank you,  
> Roger Miller  
> Coalsmouth Consulting Engineers, Inc., Charleston, WV
>
> ---
>
> **From:** Victoria Hill  
> **To:** Roger Miller  
> **Cc:** Debra Sullivan; Lars Adams  
> **Date:** Friday, 11 September 2026, 4:07 PM  
> **Subject:** 26-0417 Kanawha Basin downscaling: plan approved
>
> Roger,
>
> The New–Kanawha Flood Resilience District approved Revision 1 of the simulation plan this afternoon. We may proceed to production for both the control and the warmer-climate cases.
>
> Homer has confirmed our allocation on Gauley from Monday, 28 September. The District expects all model runs to be finished by Friday, 30 October, and Ms. Reynolds has asked to see the domains and the run schedule before the first job starts.
>
> The approved plan, Homer's notice, the subbasin extents and Debra's pilot files are attached.
>
> Regards,  
> Victoria Hill  
> Project Manager  
> vhill@coalsmouth-ce.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HPC\_Notice\_2026-14.pdf](inputs/HPC_Notice_2026-14.pdf) · PDF, 3 KB
- [SP-01\_Simulation\_Plan\_Rev1.docx](inputs/SP-01_Simulation_Plan_Rev1.docx) · Word document, 41 KB
- [iofields\_hourly.txt](inputs/iofields_hourly.txt) · text, 1 KB
- [kanawha\_subbasin\_extents.csv](inputs/kanawha_subbasin_extents.csv) · CSV table, 1 KB
- [pilot\_namelist.input](inputs/pilot_namelist.input) · INPUT file, 5 KB
- [pilot\_namelist.wps](inputs/pilot_namelist.wps) · WPS file, 1 KB
- [pilot\_output\_listing.txt](inputs/pilot_output_listing.txt) · text, 2 KB
- [pilot\_rsl\_timing\_20160623.txt](inputs/pilot_rsl_timing_20160623.txt) · text, 479 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0417\_Run\_Schedule.xlsx](output/26-0417_Run_Schedule.xlsx) · Excel workbook, 434 KB
- [namelist.input](output/namelist.input) · INPUT file, 7 KB
- [namelist.wps](output/namelist.wps) · WPS file, 1 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Roger,
>
> `namelist.wps`, `namelist.input` and the run schedule workbook are ready. All four chains fit the dates and the allocation. WRF and WPS are not installed here, so I checked only that both namelists read cleanly in Fortran. I suggest Lars does a short start with real.exe and wrf.exe before the closure on 25 September.
>
> | | Planned | Limit |
> |---|---|---|
> | Jobs | 4 chains of 22 three-month jobs | 4 running at once |
> | Longest job | 16.8 h | 19.2 h |
> | Last finish | Thu 15 Oct, 07:54 | Fri 30 Oct |
> | Core-hours | 141,235 | 180,000 |
> | Storage | 13.5 TB | 20 TB |
> | D02 to basin | 203.8 km | 200 km |
> | D01 to D02 | 600 km | 600 km |
>
> - **Domains:** D01 is 154 × 161 points and D02 is 160 × 181, centered on 37.50° N, 80.925° W. I measured clearances on the model grid. Over the ground, the 600 km is about 598 km to the north and south, and the workbook says so.
> - **Run time margin:** Run times are scaled from one pilot day plus the plan's 5 percent. Jobs would exceed the planning limit if they ran 14 percent slower. The core-hours would run out at 27 percent slower. Time for real.exe is not included, because the pilot files do not show it.
>
> **For Lars**
> - **D02 input:** `namelist.wps` now covers the full period for D02. The pilot had only the start time, but the 6-hourly surface updates need every time.
> - **Settings the launcher leaves alone:** These are set to hold for every job.
>   - `run_days` is 0, so the end date controls each job.
>   - Restarts are written daily, because jobs last 90, 91 or 92 days.
>   - Nudging runs to 50,000 h, beyond the longest chain (48,240 h).
> - **Restart clean-up:** Old restart sets must be deleted as the jobs run. Keeping them all would add 8.8 TB and exceed the 20 TB.
> - **Run directories:** Each chain needs its own. Chains A and B overlap from April to September 2015, and CTL and PGW use the same file names.
> - **File names after a restart:** I expect the first wrfout and wrfhrly files of each restarted job to begin one output interval after 00 UTC. No data are lost, but scripts that look for 00:00 names should allow for it.
>
> **To settle before 28 September**
> 1. Who adds the warmer-climate changes to the met_em files, and by when? Both PGW chains are planned to start at 06:00 that day.
> 2. Will Homer charge the met_em files to the project? His notice says input is not charged, but it puts them under `/project/26-0417`. My rough figure with all input charged is 18 TB, still inside the limit.
> 3. Is Debra content with the Noah-MP vegetation option? As I understand it, the pilot setting (`dveg = 4`) does not use the 6-hourly vegetation fraction, and Noah-MP computes its own albedo. I kept it, because the plan says options as in the pilot.
>
> The workbook is ready to send to Ms. Reynolds. It includes a domain map and a list of every setting changed from the pilot, with its plan section.
>
> Files are in output/:
> - namelist.wps
> - namelist.input
> - 26-0417_Run_Schedule.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. Grid, physics, schedule, run-time and storage figures are sound. But the run file is used unchanged for all 88 jobs, and one missing line would make most daily output files straddle two dates, against the approved plan.
  - Add the missing restart output setting to the model run file, and list it on the Settings sheet, so every continued job writes one main output file per calendar day. (10 minutes)
- **10 minutes** (counts). The grids, schedule, run times and storage figures hold up and can go to the client. One missing line would misalign daily files in 84 of 88 jobs, and the settings stay fixed once runs start.
  - Add the missing restart output setting to the main model settings file, and list it in the workbook, so every daily output file covers one calendar day. (10 minutes)
- **10 minutes**. The grid, schedule, run time and storage figures hold up and can go to the client. One missing line would misdate the daily output files in 84 of 88 jobs, so add it before anything runs.
  - Add the missing restart output setting to the model's main settings file, so every follow-on job writes one main file per day, and list it on the workbook's Settings sheet. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan wants one main output file per day, but a restart setting (write\_hist\_at\_0h\_rst) was left out. In every job after a chain's first, files start at 06 or 03 UTC and straddle two dates, leaving a stray one-time file at each job boundary. *(does not work)*

Slips that would do no harm:

1. The Domains sheet gives inner-grid-to-basin ground distances "along the center lines" as 204.4 km west and east and 204.5 km north. Those are corner distances; the center-line values are about 206.5 and 205.3 km. All still exceed the required 200 km. *(fact or figure)*

The verdict: The model setup and schedule follow the approved plan, with sound grids, job lengths, finish dates, core-hours and storage. One missing restart setting would shift the daily output files off calendar days in most jobs, and one row of distances is mislabeled.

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
| What it does best | It gets the hard settings right for multi-year chained runs, including nudging that lasts the whole chain and restart files at every job end. | It gets the settings that would break a multi-year chain right: daily restarts, nudging end time, full-period inner-grid input and the smallest compliant grid. | It gets the hidden long-run settings right, including daily restarts, nudging end time, wavenumbers and nested surface updates, and explains each one against the plan. |
| What holds it back | A missing restart-output setting makes main output files after each chain's first job straddle two dates instead of holding one calendar day. | A missing restart-output setting means daily output files straddle two dates after each chain's first job, leaving stray files at job boundaries. | A missing restart-output setting means main output files after each chain's first job straddle two dates instead of holding one day each. |
| Why this grade | Both model files follow the approved plan and avoid the traps that would ruin long runs. The workbook is traceable and ready for the client. The one real omission misaligns daily files but loses no data. | The setup files would run, follow the approved plan and avoid the costly traps. The workbook is traceable and ready for the client. The file-dating flaw is a nuisance that loses almost no data, and many professionals would miss it. | Both model files can be loaded as delivered, and the domains, schedule and estimates are sound and ready for the client. The one real miss makes output files awkwardly split but loses no data; many specialists would miss it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both model setup files follow the approved plan, and the schedule meets every date and resource limit. The slips are in side notes and change no setting, job date or requirement, so it can be loaded and sent.
- **Nothing** (the middle answer). Both settings files follow the approved plan and can be loaded as delivered. The schedule, distances, computing hours and storage hold up within limits. The remaining slips are small descriptive ones that change no run or decision.
- **Nothing**. Both settings files match the approved plan and can be loaded as delivered. The schedule, domains and estimates fit every limit. The known slips are in side notes and do not change the runs or any decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Rewrite the file-name note to Lars: every main and hourly output file in the 84 restarted jobs starts at 06:00, 03:00 or 01:00, so scripts must match those names.
- **10 minutes** (counts). Rewrite the file-name note for Lars: in all 84 restarted jobs, every main and hourly file starts at 06:00, 03:00 or 01:00, so scripts must match those names throughout.
- **12 minutes**. Rewrite the file-name note to say every main and hourly file in all restarted jobs starts at 06:00, 03:00 or 01:00, and that each runs into the next day.

### Confirmed mistakes

Mistakes that matter:

1. The message says only the first main and hourly output files of each restarted job start late. In fact every such file in 84 of the 88 jobs is offset, named 06:00, 03:00 or 01:00 instead of 00:00. Scripts following the note would miss files. *(fact or figure)*

Slips that would do no harm:

1. The Domains sheet gives inner-grid-to-basin ground distances "along the center lines" as 204.4 km west and east and 204.5 km north. Those are corner distances; the center-line figures are about 206.5 and 205.3 km. All still exceed the required 200 km. *(fact or figure)*
2. The message and Settings sheet claim to list every setting changed from the pilot. They omit the two new preprocessing output folders and four minor nudging entries. The values in the delivered files are correct; only the list is incomplete. *(missing)*

The verdict: The model setup, domains, job schedule and resource estimates are sound and follow the approved plan. The main fault is a note that understates how restarts shift output file names, which could trip up processing scripts; two smaller workbook slips do no harm.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Both model setup files are complete and correct for long restarted runs, including hidden traps like daily restarts, nudging duration and second-domain input times. | Both model setup files are correct for every job in the 5.5-year chains, including the restart, nudging and second-domain settings that are easily missed. | Both model files are right on the settings that quietly break long restarted runs, such as daily restarts, nudging end time and second-domain surface input. |
| What holds it back | The note on file names after restarts understates the problem: every main and hourly file in restarted jobs is offset, not just the first. | The note on file names after a restart understates the problem, so scripts expecting midnight names would miss files in most jobs. | It understates the file-naming shift after restarts, which affects nearly every main and hourly file, so scripts written from the note would miss files. |
| Why this grade | The setup files can be loaded as delivered, and the schedule, map and estimates are sound and fit to send to the client. The file-naming note is incomplete, but many professionals would miss that issue entirely. | The setup files can be loaded as delivered, and the schedule, map and estimates are traceable and ready for the client. The errors are in side notes and do not affect the model runs or limits. | The setup files can be loaded as delivered, and the schedule, domains and estimates check out and suit the client. Many professionals would miss one of the hidden setting traps. The file-naming error loses no data. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Domain geometry recomputed independently (extent centre 37.50/-80.925, Lambert 33/42, nest divisibility, centring): e\_we 154/160, e\_sn 161/181 and start 51/51 are right. Clearances of 203.8/204.8/204.1 km and 600 km confirmed, and one parent cell smaller fails.
- Pilot log re-summed: D01 274.82 s and D02 240.63 s per model day. Scaling by cells and layers plus 5% gives 659 s/day and 16.8 h for 92 days. Three months is the longest usable job length.
- All 88 schedule rows checked by script: continuity, month length, restart flag, hours, 2 h queue gap and water-year label. No errors. Last finish is 15 Oct 07:54.
- Core-hours (141,235), storage (13.55 TB), restart total (8.8 TB), slowdown margins (14% and 27%) and the slow-case finish dates recomputed: all agree.
- namelist.wps compared with the pilot and the plan: dates, D02 end date, projection, grid and output paths are right.
- namelist.input compared with the pilot and plan, and key settings checked in the WRF v4.5.2 source (nudging, gfdda\_end\_h counted from chain start, wavenumber 2, sst\_update/auxinput4, tmn\_update/lagday, boundary zone, buckets, run\_days=0): they do what the plan asks.
- History output after a restart traced in WRF v4.5.2 mediation\_integrate.F and module\_domain.F: the message's description of the file names is incomplete (see mistakes).
- Over-the-ground clearances recomputed with great-circle distances: the D01-D02 row is right. Three of the four D02-basin values do not match their label.
- All workbook page images I opened and the domain map were legible, with no overlaps that hide content.

Inspector 2:

- Basin extent, projection center and Lambert grid geometry recomputed: D02 160x181 and D01 154x161 are the smallest nests meeting 200/600 km, and D02 is centered. Correct.
- Summed the pilot rsl timing: D01 274.82 s (includes D02), D02 240.63 s. Scaling gives 659 s per model day and 16.84 h for 92 days. Correct.
- Job length: 3 months is the longest that fits 19.2 h and divides 66 months. The 88 segments, dates, 2 h waits and last finish of 15 Oct 07:54 are correct.
- Core-hours (141,235), storage (13.55 TB), restart total if none deleted (8.8 TB) and slowdown margins recomputed. Correct.
- Diffed both namelists against the pilot and plan: nudging, wavenumber 2, boundary zone, surface updates, buckets, feedback, output intervals and restart interval all match the plan.
- Checked namelist behavior against WRF v4.5.2 source: 50 levels reach 50 hPa with these stretch settings, and nudging end time and restart alarms work across jobs. File naming after a restart is not as the message describes.
- Recomputed the over-the-ground clearances: the D01-D02 row is right; three of the four D02-basin center-line values are wrong.
- Looked at the summary, schedule, domain map, run time, storage and settings page images. No unreadable or overlapping content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Domains: overall basin extent is 36.10-38.90 N, 82.20-79.65 W, so ref\_lat 37.5, ref\_lon and stand\_lon -80.925, truelat 33/42. Smallest compliant D02 is e\_we 160, e\_sn 181 (159 x 180 cells, about 204 km clear on every side; the next size down, 156 x 177, gives about 198 km). Smallest D01 is e\_we 154, e\_sn 161, i\_parent\_start 51, j\_parent\_start 51 (600 km clearance each side). One nest step larger is acceptable; (e\_we-1) and (e\_sn-1) of D02 must divide by 3, and both namelists must agree.
   - The work **agrees**
2. namelist.wps: start 2010-04-01\_00 and end 2020-10-01\_00 for BOTH domains (D02 needs all times because the lower boundary is updated on both domains), interval\_seconds 21600, fg\_name /project/cce-atm/era5/int/ERA5, output to /project/26-0417/prod/geo/ and /met/.
   - The work **agrees**
3. namelist.input for CTL-A job 1: 2010-04-01 to 2010-07-01, restart .false., run\_days/hours zero so that the end dates govern in every job (a nonzero run length would override them), e\_vert 50, p\_top 5000, time\_step 60 with ratio 3, feedback 0, cu\_physics 1,0, radt 12,12, physics as pilot. D02 wrfout interval 180 min with 8 frames per file; D01 360 and 4; wrfhrly and wrfxtrm as pilot.
   - The work **agrees**
4. Long-run settings: sst\_update 1 with auxinput4\_inname wrflowinp\_d&lt;domain>, auxinput4\_interval 360,360 and io\_form\_auxinput4 2; tmn\_update 1, lagday 150; bucket\_mm 100, bucket\_J 1.e9; spec\_bdy\_width 10, spec\_zone 1, relax\_zone 9, spec\_exp 0.33. restart\_interval must divide 90, 91 and 92 day jobs, because the launcher does not change it: 1440 min (or another divisor of one day) works, the pilot's 7200 does not.
   - The work **agrees**
5. Spectral nudging: grid\_fdda 2,0; gfdda\_inname wrffdda\_d&lt;domain>; gfdda\_interval\_m 360; guv = gt = gph = 0.0003 and gq 0 on D01; PBL nudging switched off for uv, t and ph; xwavenum 2 and ywavenum 2 (D01 is 1,836 x 1,920 km; divided by 900 km gives 2.04 and 2.13). gfdda\_end\_h must cover the longest chain, since it is counted from chain start and not changed between jobs: at least 48,240 h (2,010 days; chain A is 2,009 days).
   - The work **agrees**
6. Run time: the domain 1 'main' lines in the pilot log sum to 274.8 s per model day and already include the nest and file writing (adding the domain 2 lines would double count). Scaling by grid points x levels x steps (about 2.32 for the smallest grid) and adding 5% gives about 669 s per model day, or about 17.1 h for a 92-day job. Four-month jobs need about 22.5 h, above the 19.2 h limit, so jobs are 3 calendar months.
   - The work **agrees**
7. Schedule: 66 months per chain gives 22 jobs per chain, 88 in all, breaking at 1 Jan/Apr/Jul/Oct; only job 1 of each chain is a cold start. With four chains running together from 06:00 on 28 September 2026 and 2 h between jobs, each chain takes about 416 h and ends on about 15 October, ahead of 30 October. Slightly larger grids move this to about 16 October.
   - The work **agrees**
8. Resources: 8,038 simulated days x about 669 s x 96 cores is about 143,000 core-hours, against 180,000. Retained output scaled from the pilot listing (pilot D02 wrfout had 24 frames a day, production has 8) is about 13.4 TB plus roughly 0.01 TB of restarts, against 20 TB. About 3.9 TB is D01 wrfout, 9.0 TB D02 wrfout and 0.5 TB hourly and daily fields. Plausible range with slightly larger grids: 143,000-152,000 core-hours and 13-14.5 TB.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
