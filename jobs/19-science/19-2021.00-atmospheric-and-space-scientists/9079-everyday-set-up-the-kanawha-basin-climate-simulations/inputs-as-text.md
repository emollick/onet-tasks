# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HPC\_Notice\_2026-14.pdf

[Open the file](inputs/HPC_Notice_2026-14.pdf) · PDF, 3 KB

```
HPC Notice 2026-14: Gauley cluster allocation for project 26-0417
Coalsmouth Consulting Engineers, Inc., Scientific Computing. Issued by Homer Hunter, 9 September 2026.
To: Debra Sullivan, Lars Adams, Roger Miller.
1. Allocation
Compute nodes
48 cores per node, 192 GB memory
Partition
long
Wall-clock limit
24 hours per job
Planning limit
Expected run time of a job may not exceed 80 percent of the wall-clock limit (19.2
hours). Jobs planned above this are returned.
Running jobs
4 at one time for this project
Core-hours
180,000, valid 28 September to 18 December 2026
Project storage
/project/26-0417, 20 TB, for model output and restarts. Model input is held on
/project/cce-atm and is not charged to the project.
Queue wait
Allow 2 hours between the end of one job and the start of the next when planning
dates
2. Maintenance
The cluster is closed for maintenance from 18:00 on Friday 25 September. The long partition opens to this
project at 06:00 on Monday 28 September. The next scheduled closure is 21 to 22 November.
3. Data already in place
ERA5 intermediate
files
/project/cce-atm/era5/int/ERA5:YYYY-MM-DD_HH
6-hourly, 1 January 2010 00 UTC to 31 December 2020 18 UTC (16,072 files, none
missing). 37 pressure levels plus surface; four soil layers; SST and sea ice are in the
same files.
Static geography
/project/shared/WPS_GEOG/ (WPS V4 mandatory fields, highest resolution)
WPS output
/project/26-0417/prod/geo/ and /project/26-0417/prod/met/ (directories created,
empty)
Executables
WRF and WPS 4.5.2, the pilot build, module wrf/4.5.2-dmpar
4. Restarts and monitoring
Dependent jobs in a chain are released by the scheduler when the preceding job ends normally. Storage use
is reported to the project each Monday. Please send changes to the job plan to hhunter@coalsmouth-ce.com
two working days ahead.
```

## SP-01\_Simulation\_Plan\_Rev1.docx

[Open the file](inputs/SP-01_Simulation_Plan_Rev1.docx) · Word document, 41 KB

**Kanawha Basin Heavy Rainfall Study, Task 3: dynamical downscaling**

| Client                    | New–Kanawha Flood Resilience District                                |
|---------------------------|----------------------------------------------------------------------|
| Prepared by               | Debra Sullivan, Atmospheric Modeling Group                           |
| Project manager           | Victoria Hill                                                        |
| Client technical reviewer | Janice Reynolds                                                      |
| Rev 0                     | 14 August 2026, issued for review after the June 2016 pilot          |
| Rev 1                     | 11 September 2026, client comments included; approved for production |

#### 1. Purpose

The District will use the simulations to judge how heavy rainfall over the Kanawha River basin (HUC 0505) may change by mid-century. Two ten-year simulations are required: the recent climate, and the same ten years of weather placed in a warmer climate (pseudo-global-warming). Both use WRF-ARW 4.5.2 as built for the pilot.

#### 2. Cases and simulation periods

| **Case** | **Lateral and lower boundary data**                                                   | **Greenhouse gases**                            |
|----------|---------------------------------------------------------------------------------------|-------------------------------------------------|
| CTL      | ERA5, 6-hourly                                                                        | Observed annual values                          |
| PGW      | ERA5 plus monthly CMIP6 multi-model mean changes, SSP3-7.0, 2041–2070 minus 1985–2014 | Annual file shifted to match the warming period |

The PGW changes (wind, temperature, humidity, geopotential, sea surface and soil temperature) are added to the finished met_em files, so a single WPS set serves both cases. The greenhouse gas file is linked into the run directory by the job launcher. The WRF namelist is therefore the same for CTL and PGW.

The analysis period is water years 2011 to 2020 (1 October 2010 to 30 September 2020). Each case is split into two chains that run side by side. Each chain is initialized from ERA5 and is then continuous to its end; its first six months are soil moisture spin-up and are not analyzed.

| **Chain**       | **Initialized (00 UTC)** | **Ends (00 UTC)** | **Water years analyzed** |
|-----------------|--------------------------|-------------------|--------------------------|
| CTL-A and PGW-A | 1 April 2010             | 1 October 2015    | 2011–2015                |
| CTL-B and PGW-B | 1 April 2015             | 1 October 2020    | 2016–2020                |

#### 3. Domains

- Two domains, 12 km (D01) and 4 km (D02), one-way nested, Lambert conformal.

- True latitudes 33° N and 42° N. Projection center and standard longitude at the middle of the basin, where the middle is taken from the overall extent of the nine subbasins in kanawha_subbasin_extents.csv.

- Every edge of D02 is to be at least 200 km from that overall extent, so that convection entering the 4 km grid has distance to develop before it reaches the basin.

- Every edge of D01 is to be at least 600 km from the corresponding edge of D02, with D02 centered in D01.

- These clearances are sufficient. Grid beyond them should be limited to what the nest geometry requires.

- 50 vertical levels on both domains, model top 50 hPa, hybrid coordinate, level spacing controls as in the pilot.

- Terrain and land use from the WPS V4 default static data (GMTED2010 30 arc-second; MODIS 21-class with lakes).

#### 4. Time step and physics

Time steps stay at 60 s on D01 and 20 s on D02, which gave no CFL warnings over the Allegheny Front in the pilot. Physics is the pilot suite:

| **Process**                | **Scheme**                                                                                              |
|----------------------------|---------------------------------------------------------------------------------------------------------|
| Microphysics               | Thompson, both domains                                                                                  |
| Cumulus                    | Kain–Fritsch on D01; convection explicit on D02                                                         |
| Radiation                  | RRTMG longwave and shortwave, called every 12 minutes on both domains; slope and shading effects on D02 |
| Boundary and surface layer | YSU with revised MM5 surface layer                                                                      |
| Land surface               | Noah-MP, four soil layers, options as in the pilot                                                      |

#### 5. Large-scale constraint

A month-long pilot can run freely, but a chain of five and a half years cannot be allowed to drift from the ERA5 circulation. D01 is to be spectrally nudged for the whole length of every chain:

- horizontal wind, temperature and geopotential, all with a coefficient of 3 × 10⁻⁴ s⁻¹;

- only wavelengths of about 900 km and longer, in both directions;

- only above the boundary layer, with 6-hourly analyses;

- no nudging of water vapor, and no nudging of any kind on D02.

The lateral boundary zone of D01 is widened to ten points (one specified, nine relaxation) with an exponential decay factor of 0.33.

#### 6. Surface forcing over long runs

- Sea surface temperature, sea ice, background albedo and vegetation fraction are updated every 6 hours on both domains. Great Lakes surface temperature comes from ERA5 through the same field.

- Deep soil temperature follows the surface climate with a 150-day lag.

- Precipitation accumulation uses a 100 mm bucket and radiation accumulation a 1 × 10⁹ J m⁻² bucket, to keep precision over long accumulations.

#### 7. Output

| **Stream**                                      | **Domain**  | **Interval**           | **Files**   |
|-------------------------------------------------|-------------|------------------------|-------------|
| wrfout (default fields)                         | D01         | 6 h                    | one per day |
| wrfout (default fields)                         | D02         | 3 h (pilot was hourly) | one per day |
| wrfhrly (pilot field list, iofields_hourly.txt) | D02 only    | 1 h                    | one per day |
| wrfxtrm (daily extremes)                        | D01 and D02 | 24 h                   | one per day |

Hourly precipitation accumulation on D02 is retained from the pilot. All four streams are kept for the full length of all chains, spin-up included. Only the two newest restart sets of each chain are kept.

#### 8. Run organization

- Each chain is cut into consecutive jobs covering equal whole numbers of calendar months. The jobs are to be as long as the planning limit in the HPC notice permits.

- Every job uses two nodes, 96 MPI ranks, as in the pilot.

- real.exe is run separately for each job. The first job in a chain is a cold start and all others are restarts from the previous job, so each job has to leave restart files at its own end time.

- From job to job, the launcher rewrites only the start dates, the end dates and the restart flag in namelist.input. Everything else in the file stays as delivered for all 5.5 years.

- Run time is to be estimated from the pilot timing, scaled to the production grid. Add 5 percent for spectral nudging and the extra input and output.

- The launcher reads its dates from the segment schedule: chain, job number, start, end, restart flag, expected wall-clock hours.

#### 9. Differences from the pilot

The pilot was a single free-running month on a smaller grid centered on Charleston, with two-way nesting, 45 levels and fixed sea surface temperature. Sections 3, 5, 6, 7 and 8 replace those choices. Settings not mentioned in this plan are unchanged from the pilot namelists.

#### 10. Approval

| **Role**                      | **Name**        | **Date**    |
|-------------------------------|-----------------|-------------|
| Project manager               | Victoria Hill   | 10 Sep 2026 |
| Manager, Atmospheric Modeling | Roger Miller    | 10 Sep 2026 |
| Client technical reviewer     | Janice Reynolds | 11 Sep 2026 |

## iofields\_hourly.txt

[Open the file](inputs/iofields_hourly.txt) · text, 1 KB

```
+:h:23:T2,Q2,PSFC,U10,V10,TSK
+:h:23:RAINNC,I_RAINNC,PREC_ACC_NC,SNOWNC
+:h:23:SNOW,SNOWH,SFROFF,UDROFF,SMOIS
+:h:23:SWDOWN,GLW
```

## kanawha\_subbasin\_extents.csv

[Open the file](inputs/kanawha_subbasin_extents.csv) · CSV table, 1 KB

| huc8 | subbasin | lat\_south | lat\_north | lon\_west | lon\_east |
|---|---|---|---|---|---|
| 05050001 | Upper New | 36.10 | 37.25 | -81.80 | -80.30 |
| 05050002 | Middle New | 36.85 | 37.75 | -81.60 | -80.15 |
| 05050003 | Greenbrier | 37.50 | 38.75 | -80.90 | -79.65 |
| 05050004 | Lower New | 37.50 | 38.25 | -81.35 | -80.75 |
| 05050005 | Gauley | 37.90 | 38.65 | -81.25 | -80.05 |
| 05050006 | Upper Kanawha | 37.90 | 38.45 | -81.70 | -81.10 |
| 05050007 | Elk | 38.25 | 38.90 | -81.70 | -80.00 |
| 05050008 | Lower Kanawha | 38.20 | 38.90 | -82.20 | -81.35 |
| 05050009 | Coal | 37.70 | 38.45 | -82.00 | -81.20 |

## pilot\_namelist.input

[Open the file](inputs/pilot_namelist.input) · INPUT file, 5 KB

```
 &time_control
 run_days                            = 30,
 run_hours                           = 0,
 run_minutes                         = 0,
 run_seconds                         = 0,
 start_year                          = 2016, 2016,
 start_month                         = 06,   06,
 start_day                           = 01,   01,
 start_hour                          = 00,   00,
 end_year                            = 2016, 2016,
 end_month                           = 07,   07,
 end_day                             = 01,   01,
 end_hour                            = 00,   00,
 interval_seconds                    = 21600,
 input_from_file                     = .true., .true.,
 history_interval                    = 360,  60,
 frames_per_outfile                  = 4,    24,
 restart                             = .false.,
 restart_interval                    = 7200,
 io_form_history                     = 2,
 io_form_restart                     = 2,
 io_form_input                       = 2,
 io_form_boundary                    = 2,
 auxhist23_outname                   = "wrfhrly_d<domain>_<date>",
 auxhist23_interval                  = 0,    60,
 frames_per_auxhist23                = 24,   24,
 io_form_auxhist23                   = 2,
 iofields_filename                   = "NONE_SPECIFIED", "iofields_hourly.txt",
 ignore_iofields_warning             = .true.,
 output_diagnostics                  = 1,
 auxhist3_outname                    = "wrfxtrm_d<domain>_<date>",
 auxhist3_interval                   = 1440, 1440,
 frames_per_auxhist3                 = 1,    1,
 io_form_auxhist3                    = 2,
 debug_level                         = 0,
 /

 &domains
 time_step                           = 60,
 time_step_fract_num                 = 0,
 time_step_fract_den                 = 1,
 max_dom                             = 2,
 e_we                                = 100,  121,
 e_sn                                = 100,  121,
 e_vert                              = 45,   45,
 p_top_requested                     = 5000,
 auto_levels_opt                     = 2,
 dzbot                               = 50.,
 dzstretch_s                         = 1.3,
 dzstretch_u                         = 1.1,
 max_dz                              = 1000.,
 num_metgrid_levels                  = 38,
 num_metgrid_soil_levels             = 4,
 dx                                  = 12000,
 dy                                  = 12000,
 grid_id                             = 1,    2,
 parent_id                           = 0,    1,
 i_parent_start                      = 1,    31,
 j_parent_start                      = 1,    31,
 parent_grid_ratio                   = 1,    3,
 parent_time_step_ratio              = 1,    3,
 feedback                            = 1,
 smooth_option                       = 0,
 /

 &physics
 mp_physics                          = 8,    8,
 cu_physics                          = 1,    0,
 cudt                                = 0,    0,
 ra_lw_physics                       = 4,    4,
 ra_sw_physics                       = 4,    4,
 radt                                = 12,   12,
 ghg_input                           = 1,
 bl_pbl_physics                      = 1,    1,
 bldt                                = 0,    0,
 sf_sfclay_physics                   = 1,    1,
 sf_surface_physics                  = 4,    4,
 num_soil_layers                     = 4,
 num_land_cat                        = 21,
 sf_urban_physics                    = 0,    0,
 slope_rad                           = 0,    1,
 topo_shading                        = 0,    1,
 icloud                              = 1,
 isfflx                              = 1,
 ifsnow                              = 1,
 usemonalb                           = .true.,
 fractional_seaice                   = 0,
 sst_update                          = 0,
 prec_acc_dt                         = 0.,   60.,
 /

 &noah_mp
 dveg                                = 4,
 opt_crs                             = 1,
 opt_btr                             = 1,
 opt_run                             = 3,
 opt_sfc                             = 1,
 opt_frz                             = 1,
 opt_inf                             = 1,
 opt_rad                             = 3,
 opt_alb                             = 1,
 opt_snf                             = 1,
 opt_tbot                            = 2,
 opt_stc                             = 1,
 /

 &fdda
 /

 &dynamics
 hybrid_opt                          = 2,
 etac                                = 0.2,
 w_damping                           = 1,
 diff_opt                            = 2,    2,
 km_opt                              = 4,    4,
 diff_6th_opt                        = 0,    0,
 diff_6th_factor                     = 0.12, 0.12,
 base_temp                           = 290.,
 damp_opt                            = 3,
 zdamp                               = 5000., 5000.,
 dampcoef                            = 0.2,  0.2,
 khdif                               = 0,    0,
 kvdif                               = 0,    0,
 epssm                               = 0.2,  0.2,
 non_hydrostatic                     = .true., .true.,
 moist_adv_opt                       = 1,    1,
 scalar_adv_opt                      = 1,    1,
 gwd_opt                             = 1,    0,
 /

 &bdy_control
 spec_bdy_width                      = 5,
 specified                           = .true., .false.,
 nested                              = .false., .true.,
 /

 &grib2
 /

 &namelist_quilt
 nio_tasks_per_group                 = 0,
 nio_groups                          = 1,
 /
```

## pilot\_namelist.wps

[Open the file](inputs/pilot_namelist.wps) · WPS file, 1 KB

```
&share
 wrf_core = 'ARW',
 max_dom = 2,
 start_date = '2016-06-01_00:00:00','2016-06-01_00:00:00',
 end_date   = '2016-07-01_00:00:00','2016-06-01_00:00:00',
 interval_seconds = 21600,
 io_form_geogrid = 2,
 opt_output_from_geogrid_path = '/project/26-0417/pilot/geo/',
/

&geogrid
 parent_id         =   1,   1,
 parent_grid_ratio =   1,   3,
 i_parent_start    =   1,  31,
 j_parent_start    =   1,  31,
 e_we              = 100, 121,
 e_sn              = 100, 121,
 geog_data_res = 'default','default',
 dx = 12000,
 dy = 12000,
 map_proj = 'lambert',
 ref_lat   =  38.35,
 ref_lon   = -81.63,
 truelat1  =  30.0,
 truelat2  =  60.0,
 stand_lon = -81.63,
 geog_data_path = '/project/shared/WPS_GEOG/',
/

&ungrib
 out_format = 'WPS',
 prefix = 'ERA5',
/

&metgrid
 fg_name = '/project/cce-atm/era5/int/ERA5',
 io_form_metgrid = 2,
 opt_output_from_metgrid_path = '/project/26-0417/pilot/met/',
/
```

## pilot\_output\_listing.txt

[Open the file](inputs/pilot_output_listing.txt) · text, 2 KB

```
$ ls -l /project/26-0417/pilot/run | (extract)

-rw-r----- 1 dsullivan cce-atm     14551964 Aug 11 09:12 wrfinput_d01
-rw-r----- 1 dsullivan cce-atm     21367080 Aug 11 09:12 wrfinput_d02
-rw-r----- 1 dsullivan cce-atm    237184200 Aug 11 09:12 wrfbdy_d01
-rw-r----- 1 dsullivan cce-atm    174401672 Aug 13 06:41 wrfout_d01_2016-06-22_00:00:00
-rw-r----- 1 dsullivan cce-atm   1536947864 Aug 13 06:41 wrfout_d02_2016-06-22_00:00:00
-rw-r----- 1 dsullivan cce-atm     29046720 Aug 13 06:41 wrfhrly_d02_2016-06-22_00:00:00
-rw-r----- 1 dsullivan cce-atm      1420444 Aug 13 06:41 wrfxtrm_d01_2016-06-22_00:00:00
-rw-r----- 1 dsullivan cce-atm      2082700 Aug 13 06:41 wrfxtrm_d02_2016-06-22_00:00:00
-rw-r----- 1 dsullivan cce-atm    174401672 Aug 13 06:46 wrfout_d01_2016-06-23_00:00:00
-rw-r----- 1 dsullivan cce-atm   1536947864 Aug 13 06:46 wrfout_d02_2016-06-23_00:00:00
-rw-r----- 1 dsullivan cce-atm     29046720 Aug 13 06:46 wrfhrly_d02_2016-06-23_00:00:00
-rw-r----- 1 dsullivan cce-atm      1420444 Aug 13 06:46 wrfxtrm_d01_2016-06-23_00:00:00
-rw-r----- 1 dsullivan cce-atm      2082700 Aug 13 06:46 wrfxtrm_d02_2016-06-23_00:00:00
-rw-r----- 1 dsullivan cce-atm    174401672 Aug 13 06:50 wrfout_d01_2016-06-24_00:00:00
-rw-r----- 1 dsullivan cce-atm   1536947864 Aug 13 06:50 wrfout_d02_2016-06-24_00:00:00
-rw-r----- 1 dsullivan cce-atm     29046720 Aug 13 06:50 wrfhrly_d02_2016-06-24_00:00:00
-rw-r----- 1 dsullivan cce-atm      1420444 Aug 13 06:50 wrfxtrm_d01_2016-06-24_00:00:00
-rw-r----- 1 dsullivan cce-atm      2082700 Aug 13 06:50 wrfxtrm_d02_2016-06-24_00:00:00
-rw-r----- 1 dsullivan cce-atm    174401672 Aug 13 06:55 wrfout_d01_2016-06-25_00:00:00
-rw-r----- 1 dsullivan cce-atm   1536947864 Aug 13 06:55 wrfout_d02_2016-06-25_00:00:00
-rw-r----- 1 dsullivan cce-atm     29046720 Aug 13 06:55 wrfhrly_d02_2016-06-25_00:00:00
-rw-r----- 1 dsullivan cce-atm      1420444 Aug 13 06:55 wrfxtrm_d01_2016-06-25_00:00:00
-rw-r----- 1 dsullivan cce-atm      2082700 Aug 13 06:55 wrfxtrm_d02_2016-06-25_00:00:00
-rw-r----- 1 dsullivan cce-atm    182063376 Aug 13 06:59 wrfrst_d01_2016-06-26_00:00:00
-rw-r----- 1 dsullivan cce-atm    267494400 Aug 13 06:59 wrfrst_d02_2016-06-26_00:00:00
```

## pilot\_rsl\_timing\_20160623.txt

[Open the file](inputs/pilot_rsl_timing_20160623.txt) · text, 479 KB

```
# extract of rsl.out.0000, pilot job 118204 - header and model day 2016-06-23 only
taskid: 0 hostname: gly014
 Quilting with   0 groups of   0 I/O tasks.
 Ntasks in X            8 , ntasks in Y           12
  Domain # 1: dx = 12000.000 m
  Domain # 2: dx =  4000.000 m
WRF V4.5.2 MODEL
 *************************************
 Parent domain
 ids,ide,jds,jde            1         100           1         100
 ims,ime,jms,jme           -4          20          -4          16
 ips,ipe,jps,jpe            1          13           1           9
 *************************************
DYNAMICS OPTION: Eulerian Mass Coordinate
 *************************************
 Nesting domain
 ids,ide,jds,jde            1         121           1         121
 ims,ime,jms,jme           -4          25          -4          20
 ips,ipe,jps,jpe            1          15           1          10
 INTERMEDIATE domain
 ids,ide,jds,jde           26          76          26          76
 *************************************
[...]
Timing for Writing wrfout_d01_2016-06-23_00:00:00 for domain        1:    0.70158 elapsed seconds
Timing for processing lateral boundary for domain        1:    0.08245 elapsed seconds
Timing for Writing wrfxtrm_d01_2016-06-23_00:00:00 for domain        1:    0.03100 elapsed seconds
Timing for Writing wrfout_d02_2016-06-23_00:00:00 for domain        2:    0.86309 elapsed seconds
Timing for Writing wrfhrly_d02_2016-06-23_00:00:00 for domain        2:    0.06101 elapsed seconds
Timing for Writing wrfxtrm_d02_2016-06-23_00:00:00 for domain        2:    0.03600 elapsed seconds
Timing for main: time 2016-06-23_00:00:20 on domain   2:    1.12353 elapsed seconds
Timing for main: time 2016-06-23_00:00:40 on domain   2:    0.04703 elapsed seconds
Timing for main: time 2016-06-23_00:01:00 on domain   2:    0.04567 elapsed seconds
Timing for main: time 2016-06-23_00:01:00 on domain   1:    2.10980 elapsed seconds
Timing for main: time 2016-06-23_00:01:20 on domain   2:    0.04284 elapsed seconds
Timing for main: time 2016-06-23_00:01:40 on domain   2:    0.04614 elapsed seconds
Timing for main: time 2016-06-23_00:02:00 on domain   2:    0.04673 elapsed seconds
Timing for main: time 2016-06-23_00:02:00 on domain   1:    0.15271 elapsed seconds
Timing for main: time 2016-06-23_00:02:20 on domain   2:    0.04616 elapsed seconds
Timing for main: time 2016-06-23_00:02:40 on domain   2:    0.04552 elapsed seconds
Timing for main: time 2016-06-23_00:03:00 on domain   2:    0.04546 elapsed seconds
Timing for main: time 2016-06-23_00:03:00 on domain   1:    0.15472 elapsed seconds
Timing for main: time 2016-06-23_00:03:20 on domain   2:    0.04699 elapsed seconds
Timing for main: time 2016-06-23_00:03:40 on domain   2:    0.04449 elapsed seconds
Timing for main: time 2016-06-23_00:04:00 on domain   2:    0.04757 elapsed seconds
Timing for main: time 2016-06-23_00:04:00 on domain   1:    0.15582 elapsed seconds
Timing for main: time 2016-06-23_00:04:20 on domain   2:    0.04527 elapsed seconds
Timing for main: time 2016-06-23_00:04:40 on domain   2:    0.04476 elapsed seconds
Timing for main: time 2016-06-23_00:05:00 on domain   2:    0.04380 elapsed seconds
Timing for main: time 2016-06-23_00:05:00 on domain   1:    0.15023 elapsed seconds
Timing for main: time 2016-06-23_00:05:20 on domain   2:    0.04531 elapsed seconds
Timing for main: time 2016-06-23_00:05:40 on domain   2:    0.04462 elapsed seconds
Timing for main: time 2016-06-23_00:06:00 on domain   2:    0.04381 elapsed seconds
Timing for main: time 2016-06-23_00:06:00 on domain   1:    0.15096 elapsed seconds
Timing for main: time 2016-06-23_00:06:20 on domain   2:    0.04664 elapsed seconds
Timing for main: time 2016-06-23_00:06:40 on domain   2:    0.04488 elapsed seconds
Timing for main: time 2016-06-23_00:07:00 on domain   2:    0.04362 elapsed seconds
Timing for main: time 2016-06-23_00:07:00 on domain   1:    0.15341 elapsed seconds
Timing for main: time 2016-06-23_00:07:20 on domain   2:    0.04445 elapsed seconds
Timing for main: time 2016-06-23_00:07:40 on domain   2:    0.05020 elapsed seconds
Timing for main: time 2016-06-23_00:08:00 on domain   2:    0.04657 elapsed seconds
Timing for main: time 2016-06-23_00:08:00 on domain   1:    0.15983 elapsed seconds
Timing for main: time 2016-06-23_00:08:20 on domain   2:    0.04839 elapsed seconds
Timing for main: time 2016-06-23_00:08:40 on domain   2:    0.04607 elapsed seconds
Timing for main: time 2016-06-23_00:09:00 on domain   2:    0.04536 elapsed seconds
Timing for main: time 2016-06-23_00:09:00 on domain   1:    0.15489 elapsed seconds
Timing for main: time 2016-06-23_00:09:20 on domain   2:    0.04546 elapsed seconds
Timing for main: time 2016-06-23_00:09:40 on domain   2:    0.04588 elapsed seconds
Timing for main: time 2016-06-23_00:10:00 on domain   2:    0.04381 elapsed seconds
Timing for main: time 2016-06-23_00:10:00 on domain   1:    0.15295 elapsed seconds
Timing for main: time 2016-06-23_00:10:20 on domain   2:    0.04586 elapsed seconds
Timing for main: time 2016-06-23_00:10:40 on domain   2:    0.04690 elapsed seconds
Timing for main: time 2016-06-23_00:11:00 on domain   2:    0.04898 elapsed seconds
Timing for main: time 2016-06-23_00:11:00 on domain   1:    0.15593 elapsed seconds
Timing for main: time 2016-06-23_00:11:20 on domain   2:    0.04423 elapsed seconds
Timing for main: time 2016-06-23_00:11:40 on domain   2:    0.04238 elapsed seconds
Timing for main: time 2016-06-23_00:12:00 on domain   2:    0.04545 elapsed seconds
Timing for main: time 2016-06-23_00:12:00 on domain   1:    0.14751 elapsed seconds
Timing for main: time 2016-06-23_00:12:20 on domain   2:    0.16544 elapsed seconds
Timing for main: time 2016-06-23_00:12:40 on domain   2:    0.04693 elapsed seconds
Timing for main: time 2016-06-23_00:13:00 on domain   2:    0.04415 elapsed seconds
Timing for main: time 2016-06-23_00:13:00 on domain   1:    0.33817 elapsed seconds
Timing for main: time 2016-06-23_00:13:20 on domain   2:    0.04507 elapsed seconds
Timing for main: time 2016-06-23_00:13:40 on domain   2:    0.04578 elapsed seconds
Timing for main: time 2016-06-23_00:14:00 on domain   2:    0.04481 elapsed seconds
Timing for main: time 2016-06-23_00:14:00 on domain   1:    0.15093 elapsed seconds
Timing for main: time 2016-06-23_00:14:20 on domain   2:    0.04594 elapsed seconds
Timing for main: time 2016-06-23_00:14:40 on domain   2:    0.04506 elapsed seconds
Timing for main: time 2016-06-23_00:15:00 on domain   2:    0.04534 elapsed seconds
Timing for main: time 2016-06-23_00:15:00 on domain   1:    0.15392 elapsed seconds
Timing for main: time 2016-06-23_00:15:20 on domain   2:    0.04457 elapsed seconds
Timing for main: time 2016-06-23_00:15:40 on domain   2:    0.04618 elapsed seconds
Timing for main: time 2016-06-23_00:16:00 on domain   2:    0.04598 elapsed seconds
Timing for main: time 2016-06-23_00:16:00 on domain   1:    0.15390 elapsed seconds
Timing for main: time 2016-06-23_00:16:20 on domain   2:    0.04500 elapsed seconds
Timing for main: time 2016-06-23_00:16:40 on domain   2:    0.04510 elapsed seconds
Timing for main: time 2016-06-23_00:17:00 on domain   2:    0.04497 elapsed seconds
Timing for main: time 2016-06-23_00:17:00 on domain   1:    0.15182 elapsed seconds
Timing for main: time 2016-06-23_00:17:20 on domain   2:    0.04578 elapsed seconds
Timing for main: time 2016-06-23_00:17:40 on domain   2:    0.04675 elapsed seconds
Timing for main: time 2016-06-23_00:18:00 on domain   2:    0.04402 elapsed seconds
Timing for main: time 2016-06-23_00:18:00 on domain   1:    0.15340 elapsed seconds
Timing for main: time 2016-06-23_00:18:20 on domain   2:    0.04691 elapsed seconds
Timing for main: time 2016-06-23_00:18:40 on domain   2:    0.04487 elapsed seconds
Timing for main: time 2016-06-23_00:19:00 on domain   2:    0.04278 elapsed seconds
Timing for main: time 2016-06-23_00:19:00 on domain   1:    0.15080 elapsed seconds
Timing for main: time 2016-06-23_00:19:20 on domain   2:    0.04362 elapsed seconds
Timing for main: time 2016-06-23_00:19:40 on domain   2:    0.04545 elapsed seconds
Timing for main: time 2016-06-23_00:20:00 on domain   2:    0.04680 elapsed seconds
Timing for main: time 2016-06-23_00:20:00 on domain   1:    0.15119 elapsed seconds
Timing for main: time 2016-06-23_00:20:20 on domain   2:    0.04711 elapsed seconds
Timing for main: time 2016-06-23_00:20:40 on domain   2:    0.04595 elapsed seconds
Timing for main: time 2016-06-23_00:21:00 on domain   2:    0.04527 elapsed seconds
Timing for main: time 2016-06-23_00:21:00 on domain   1:    0.15515 elapsed seconds
Timing for main: time 2016-06-23_00:21:20 on domain   2:    0.04355 elapsed seconds
Timing for main: time 2016-06-23_00:21:40 on domain   2:    0.04428 elapsed seconds
Timing for main: time 2016-06-23_00:22:00 on domain   2:    0.04595 elapsed seconds
Timing for main: time 2016-06-23_00:22:00 on domain   1:    0.15154 elapsed seconds
Timing for main: time 2016-06-23_00:22:20 on domain   2:    0.04662 elapsed seconds
Timing for main: time 2016-06-23_00:22:40 on domain   2:    0.04592 elapsed seconds
Timing for main: time 2016-06-23_00:23:00 on domain   2:    0.04324 elapsed seconds
Timing for main: time 2016-06-23_00:23:00 on domain   1:    0.15188 elapsed seconds
Timing for main: time 2016-06-23_00:23:20 on domain   2:    0.04562 elapsed seconds
Timing for main: time 2016-06-23_00:23:40 on domain   2:    0.04480 elapsed seconds
Timing for main: time 2016-06-23_00:24:00 on domain   2:    0.04585 elapsed seconds
Timing for main: time 2016-06-23_00:24:00 on domain   1:    0.15390 elapsed seconds
Timing for main: time 2016-06-23_00:24:20 on domain   2:    0.16457 elapsed seconds
Timing for main: time 2016-06-23_00:24:40 on domain   2:    0.04625 elapsed seconds
Timing for main: time 2016-06-23_00:25:00 on domain   2:    0.04589 elapsed seconds
Timing for main: time 2016-06-23_00:25:00 on domain   1:    0.33572 elapsed seconds
Timing for main: time 2016-06-23_00:25:20 on domain   2:    0.04563 elapsed seconds
Timing for main: time 2016-06-23_00:25:40 on domain   2:    0.04536 elapsed seconds
Timing for main: time 2016-06-23_00:26:00 on domain   2:    0.04369 elapsed seconds
Timing for main: time 2016-06-23_00:26:00 on domain   1:    0.15270 elapsed seconds
Timing for main: time 2016-06-23_00:26:20 on domain   2:    0.04874 elapsed seconds
Timing for main: time 2016-06-23_00:26:40 on domain   2:    0.04421 elapsed seconds
Timing for main: time 2016-06-23_00:27:00 on domain   2:    0.04610 elapsed seconds
Timing for main: time 2016-06-23_00:27:00 on domain   1:    0.15816 elapsed seconds
Timing for main: time 2016-06-23_00:27:20 on domain   2:    0.04523 elapsed seconds
Timing for main: time 2016-06-23_00:27:40 on domain   2:    0.04444 elapsed seconds
Timing for main: time 2016-06-23_00:28:00 on domain   2:    0.04449 elapsed seconds
Timing for main: time 2016-06-23_00:28:00 on domain   1:    0.15126 elapsed seconds
Timing for main: time 2016-06-23_00:28:20 on domain   2:    0.04501 elapsed seconds
Timing for main: time 2016-06-23_00:28:40 on domain   2:    0.04521 elapsed seconds
Timing for main: time 2016-06-23_00:29:00 on domain   2:    0.04667 elapsed seconds
Timing for main: time 2016-06-23_00:29:00 on domain   1:    0.15299 elapsed seconds
Timing for main: time 2016-06-23_00:29:20 on domain   2:    0.04481 elapsed seconds
Timing for main: time 2016-06-23_00:29:40 on domain   2:    0.04506 elapsed seconds
Timing for main: time 2016-06-23_00:30:00 on domain   2:    0.04488 elapsed seconds
Timing for main: time 2016-06-23_00:30:00 on domain   1:    0.14942 elapsed seconds
Timing for main: time 2016-06-23_00:30:20 on domain   2:    0.04739 elapsed seconds
Timing for main: time 2016-06-23_00:30:40 on domain   2:    0.04558 elapsed seconds
Timing for main: time 2016-06-23_00:31:00 on domain   2:    0.04345 elapsed seconds
Timing for main: time 2016-06-23_00:31:00 on domain   1:    0.15352 elapsed seconds
Timing for main: time 2016-06-23_00:31:20 on domain   2:    0.04706 elapsed seconds
Timing for main: time 2016-06-23_00:31:40 on domain   2:    0.04395 elapsed seconds
Timing for main: time 2016-06-23_00:32:00 on domain   2:    0.04678 elapsed seconds
Timing for main: time 2016-06-23_00:32:00 on domain   1:    0.15587 elapsed seconds
Timing for main: time 2016-06-23_00:32:20 on domain   2:    0.04824 elapsed seconds
Timing for main: time 2016-06-23_00:32:40 on domain   2:    0.04660 elapsed seconds
Timing for main: time 2016-06-23_00:33:00 on domain   2:    0.04451 elapsed seconds
Timing for main: time 2016-06-23_00:33:00 on domain   1:    0.15757 elapsed seconds
Timing for main: time 2016-06-23_00:33:20 on domain   2:    0.04499 elapsed seconds
Timing for main: time 2016-06-23_00:33:40 on domain   2:    0.04510 elapsed seconds
Timing for main: time 2016-06-23_00:34:00 on domain   2:    0.04562 elapsed seconds
Timing for main: time 2016-06-23_00:34:00 on domain   1:    0.15076 elapsed seconds
Timing for main: time 2016-06-23_00:34:20 on domain   2:    0.04882 elapsed seconds
Timing for main: time 2016-06-23_00:34:40 on domain   2:    0.04594 elapsed seconds
Timing for main: time 2016-06-23_00:35:00 on domain   2:    0.04589 elapsed seconds
Timing for main: time 2016-06-23_00:35:00 on domain   1:    0.15739 elapsed seconds
Timing for main: time 2016-06-23_00:35:20 on domain   2:    0.04749 elapsed seconds
Timing for main: time 2016-06-23_00:35:40 on domain   2:    0.04244 elapsed seconds
Timing for main: time 2016-06-23_00:36:00 on domain   2:    0.04612 elapsed seconds
Timing for main: time 2016-06-23_00:36:00 on domain   1:    0.15223 elapsed seconds
Timing for main: time 2016-06-23_00:36:20 on domain   2:    0.16509 elapsed seconds
Timing for main: time 2016-06-23_00:36:40 on domain   2:    0.04464 elapsed seconds
Timing for main: time 2016-06-23_00:37:00 on domain   2:    0.04745 elapsed seconds
Timing for main: time 2016-06-23_00:37:00 on domain   1:    0.33372 elapsed seconds
Timing for main: time 2016-06-23_00:37:20 on domain   2:    0.04541 elapsed seconds
Timing for main: time 2016-06-23_00:37:40 on domain   2:    0.04675 elapsed seconds
Timing for main: time 2016-06-23_00:38:00 on domain   2:    0.04637 elapsed seconds
Timing for main: time 2016-06-23_00:38:00 on domain   1:    0.15380 elapsed seconds
Timing for main: time 2016-06-23_00:38:20 on domain   2:    0.04685 elapsed seconds
Timing for main: time 2016-06-23_00:38:40 on domain   2:    0.04493 elapsed seconds
Timing for main: time 2016-06-23_00:39:00 on domain   2:    0.04698 elapsed seconds
Timing for main: time 2016-06-23_00:39:00 on domain   1:    0.15496 elapsed seconds
Timing for main: time 2016-06-23_00:39:20 on domain   2:    0.04587 elapsed seconds
Timing for main: time 2016-06-23_00:39:40 on domain   2:    0.04634 elapsed seconds
Timing for main: time 2016-06-23_00:40:00 on domain   2:    0.04601 elapsed seconds
Timing for main: time 2016-06-23_00:40:00 on domain   1:    0.15593 elapsed seconds
Timing for main: time 2016-06-23_00:40:20 on domain   2:    0.04444 elapsed seconds
Timing for main: time 2016-06-23_00:40:40 on domain   2:    0.04547 elapsed seconds
Timing for main: time 2016-06-23_00:41:00 on domain   2:    0.04273 elapsed seconds
Timing for main: time 2016-06-23_00:41:00 on domain   1:    0.14958 elapsed seconds
Timing for main: time 2016-06-23_00:41:20 on domain   2:    0.04554 elapsed seconds
Timing for main: time 2016-06-23_00:41:40 on domain   2:    0.04486 elapsed seconds
Timing for main: time 2016-06-23_00:42:00 on domain   2:    0.04796 elapsed seconds
Timing for main: time 2016-06-23_00:42:00 on domain   1:    0.15489 elapsed seconds
Timing for main: time 2016-06-23_00:42:20 on domain   2:    0.04624 elapsed seconds
Timing for main: time 2016-06-23_00:42:40 on domain   2:    0.04469 elapsed seconds
Timing for main: time 2016-06-23_00:43:00 on domain   2:    0.04577 elapsed seconds
Timing for main: time 2016-06-23_00:43:00 on domain   1:    0.15249 elapsed seconds
Timing for main: time 2016-06-23_00:43:20 on domain   2:    0.04570 elapsed seconds
Timing for main: time 2016-06-23_00:43:40 on domain   2:    0.04288 elapsed seconds
Timing for main: time 2016-06-23_00:44:00 on domain   2:    0.04836 elapsed seconds
Timing for main: time 2016-06-23_00:44:00 on domain   1:    0.15543 elapsed seconds
Timing for main: time 2016-06-23_00:44:20 on domain   2:    0.04507 elapsed seconds
Timing for main: time 2016-06-23_00:44:40 on domain   2:    0.04597 elapsed seconds
Timing for main: time 2016-06-23_00:45:00 on domain   2:    0.04665 elapsed seconds
Timing for main: time 2016-06-23_00:45:00 on domain   1:    0.15330 elapsed seconds
Timing for main: time 2016-06-23_00:45:20 on domain   2:    0.04484 elapsed seconds
Timing for main: time 2016-06-23_00:45:40 on domain   2:    0.04365 elapsed seconds
Timing for main: time 2016-06-23_00:46:00 on domain   2:    0.04451 elapsed seconds
Timing for main: time 2016-06-23_00:46:00 on domain   1:    0.14957 elapsed seconds
Timing for main: time 2016-06-23_00:46:20 on domain   2:    0.04586 elapsed seconds
Timing for main: time 2016-06-23_00:46:40 on domain   2:    0.04546 elapsed seconds
Timing for main: time 2016-06-23_00:47:00 on domain   2:    0.04774 elapsed seconds
Timing for main: time 2016-06-23_00:47:00 on domain   1:    0.15565 elapsed seconds
Timing for main: time 2016-06-23_00:47:20 on domain   2:    0.04287 elapsed seconds
Timing for main: time 2016-06-23_00:47:40 on domain   2:    0.04786 elapsed seconds
Timing for main: time 2016-06-23_00:48:00 on domain   2:    0.04548 elapsed seconds
Timing for main: time 2016-06-23_00:48:00 on domain   1:    0.15281 elapsed seconds
Timing for main: time 2016-06-23_00:48:20 on domain   2:    0.16048 elapsed seconds
Timing for main: time 2016-06-23_00:48:40 on domain   2:    0.04748 elapsed seconds
Timing for main: time 2016-06-23_00:49:00 on domain   2:    0.04648 elapsed seconds
Timing for main: time 2016-06-23_00:49:00 on domain   1:    0.33141 elapsed seconds
Timing for main: time 2016-06-23_00:49:20 on domain   2:    0.04546 elapsed seconds
Timing for main: time 2016-06-23_00:49:40 on domain   2:    0.04178 elapsed seconds
Timing for main: time 2016-06-23_00:50:00 on domain   2:    0.04338 elapsed seconds
Timing for main: time 2016-06-23_00:50:00 on domain   1:    0.14552 elapsed seconds
Timing for main: time 2016-06-23_00:50:20 on domain   2:    0.04636 elapsed seconds
Timing for main: time 2016-06-23_00:50:40 on domain   2:    0.04517 elapsed seconds
Timing for main: time 2016-06-23_00:51:00 on domain   2:    0.04427 elapsed seconds
Timing for main: time 2016-06-23_00:51:00 on domain   1:    0.15089 elapsed seconds
Timing for main: time 2016-06-23_00:51:20 on domain   2:    0.04379 elapsed seconds
Timing for main: time 2016-06-23_00:51:40 on domain   2:    0.04641 elapsed seconds
Timing for main: time 2016-06-23_00:52:00 on domain   2:    0.04684 elapsed seconds
Timing for main: time 2016-06-23_00:52:00 on domain   1:    0.15222 elapsed seconds
Timing for main: time 2016-06-23_00:52:20 on domain   2:    0.04647 elapsed seconds
Timing for main: time 2016-06-23_00:52:40 on domain   2:    0.04445 elapsed seconds
Timing for main: time 2016-06-23_00:53:00 on domain   2:    0.04271 elapsed seconds
Timing for main: time 2016-06-23_00:53:00 on domain   1:    0.15027 elapsed seconds
Timing for main: time 2016-06-23_00:53:20 on domain   2:    0.04728 elapsed seconds
Timing for main: time 2016-06-23_00:53:40 on domain   2:    0.04807 elapsed seconds
Timing for main: time 2016-06-23_00:54:00 on domain   2:    0.04432 elapsed seconds
Timing for main: time 2016-06-23_00:54:00 on domain   1:    0.15567 elapsed seconds
Timing for main: time 2016-06-23_00:54:20 on domain   2:    0.04386 elapsed seconds
Timing for main: time 2016-06-23_00:54:40 on domain   2:    0.04538 elapsed seconds
Timing for main: time 2016-06-23_00:55:00 on domain   2:    0.04522 elapsed seconds

… (the rest is in the original file)
```
