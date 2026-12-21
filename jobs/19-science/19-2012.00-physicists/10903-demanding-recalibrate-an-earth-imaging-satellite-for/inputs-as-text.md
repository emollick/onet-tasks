# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IQ-TN-031\_gain\_trend\_draft.docx

[Open the file](inputs/IQ-TN-031_gain_trend_draft.docx) · Word document, 37 KB

#### SR-2 gain trend, first two quarters

To: Donna Wang From: Alexander Richardson Date: 10 April 2026 Ref: IQ-TN-031 (draft)

Landsat 9 matchups over the six desert sites from October to early April, dark terms from CPF v1.2, one straight line per band. K is given relative to CPF v1.2.

| Band  | K on 15 Oct 2025 | Slope, % per year | Scatter about line, % | K on 31 Dec 2026 if line holds |
|-------|------------------|-------------------|-----------------------|--------------------------------|
| Blue  | 0.972            | -9.6              | 1.5                   | 0.856                          |
| Green | 1.002            | -5.3              | 1.5                   | 0.937                          |
| Red   | 0.988            | -0.4              | 1.5                   | 0.983                          |
| NIR   | 0.978            | +1.9              | 1.4                   | 1.001                          |

Blue is falling at close to ten percent a year and green at about half that. Red and NIR are flat within the scatter. This looks like ordinary early-life throughput loss.

Red edge has no Landsat 9 band. I have left it at the prelaunch value.

Proposal: put these slopes in as a single epoch and carry the lines forward to the end of the year. I can turn that round in a day. Not yet released as a CPF.

Matchups with a visible cloud or dust edge in the ROI were dropped by hand.

## README\_matchup\_files.txt

[Open the file](inputs/README_matchup_files.txt) · text, 2 KB

```
SR-2 CALIBRATION FILE SET - COLUMN NOTES
Extractor: roi_pull 3.4      Pulled 2026-09-11 by D. Silva
Times are UTC. Angles are in degrees.

matchups_L9.csv    SR-2 against Landsat 9 OLI-2, Collection 2 Level-1
matchups_S2B.csv   SR-2 against Sentinel-2B MSI, Level-1C
  match_id             one row per SR-2 / reference pair, within one day of each other.
                       An SR-2 collect can appear in both files.
  tdi, t_line_ms       stages and line time of the SR-2 scene
  sr2_sza, sr2_saa     solar zenith and azimuth at the ROI, SR-2 time
  sr2_vza, sr2_vaa     view zenith and azimuth at the ROI, SR-2
  ref_vza, ref_vaa     view zenith and azimuth at the ROI, reference sensor
                       All azimuths are clockwise from north, looking from the ROI
                       toward the Sun or toward the satellite.
  pwv_cm               column water vapour on the day, reanalysis
  q_<band>             SR-2 ROI mean, raw counts (dark not removed)
  qsd_<band>           SR-2 ROI standard deviation, counts
  dn_<band>            reference ROI mean of the pixel values as distributed
  ref_roi_cv_pct       reference ROI standard deviation / mean, red band, percent
  ref_product          product name, shortened
  Remaining columns are copied from the reference product metadata.

dark_collects.csv      night-side open-ocean collects, South Pacific boxes A-C
  sun_zenith_deg       at the target
  q_mean, q_sd         array mean and pixel SD, raw counts

archive_deliveries.csv every SR-2 order shipped to date, all processed with CPF v1.2
  q_med_<band>         scene median, raw counts (dark not removed); blank = not delivered

pics_site_data.xlsx
  toa_profiles         modelled top-of-atmosphere reflectance, 1 nm, each site at four
                       water vapour columns (two-way air mass 2.3)
  brdf_weights         RossThick / LiSparse-Reciprocal kernel weights, h/b = 2, b/r = 1

spectral_response.xlsx relative spectral response, peak = 1, and the solar curve behind
                       the ESUN values in SEI-ICD-0042

sr2_ops_log.xlsx       flight operations event log and focal plane temperature
```

## SEI-ICD-0042\_RevC\_SR2\_CPF.pdf

[Open the file](inputs/SEI-ICD-0042_RevC_SR2_CPF.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
SEI-ICD-0042 Rev C   SR-2 Calibration Parameter File   Splitrock Earth Imaging, Inc.
Page 1
Interface Control Document: SR-2 Calibration
Parameter File (CPF)
Document
SEI-ICD-0042
Revision
C   (2025-09-22)
Owner
Ground Processing (L. Robertson)
Approved
D. Wang, Image Quality;  T. Burke, Flight Operations
1 Scope
This document fixes the content and format of the CPF read by the SR-2 Level-1 processor (L1P). One CPF is
in force at a time. The L1P reads the whole file and selects the epoch that contains the scene acquisition time,
so a new CPF replaces the old one for archive reprocessing as well as for new acquisitions.
2 Sensor
SR-2 carries a five-band pushbroom camera with back-thinned silicon TDI CCDs (4 to 64 stages, 12-bit readout,
full scale 4095 counts). All bands share one TDI setting and one line time per scene. Off-nadir looks to 28
degrees are used for tasking.
Band
Name
Nominal passband, nm
ESUN, W m-2 um-1
B
Blue
453-519
1966.5
G
Green
521-601
1837.1
R
Red
628-694
1539.5
RE
Red edge
698-736
1366.9
N
Near infrared
758-901
1066.0
3 Radiometric model
The L1P treats every pixel of band b, acquired with N TDI stages and line time tline (ms), as
Q  =  DB  +  DR * N * t_line  +  K(t) * N * t_line * L
L    spectral radiance, W m-2 sr-1 um-1
Q    raw count
DB   dark bias, counts
DR   dark rate, counts per stage per ms
K    responsivity, counts per (stage ms) per (W m-2 sr-1 um-1)
Top-of-atmosphere reflectance in the delivered product is then
rho  =  pi * L * d^2 / ( ESUN * cos(SZA) )        d = Earth-Sun distance, AU
rho is the solar-weighted average over the band. ESUN values are those in section 2. They are also compiled
into the customer plug-ins and printed in product metadata, so they are fixed for the life of SR-2 and a CPF must
carry them unchanged.
4 File content
JSON, UTF-8, one object. File name sr2_cpf_v<major>.<minor>.json.

--- page 2 of 2 ---
SEI-ICD-0042 Rev C   SR-2 Calibration Parameter File   Splitrock Earth Imaging, Inc.
Page 2
Field
Type
Meaning
sensor, cpf_version, issued, author
string
Identification. issued is YYYY-MM-DD.
esun_W_m2_um
object
One number per band.
epochs
array
1 to 8 epoch objects in time order.
epochs[].id, start, end, basis
string
Times are ISO 8601 UTC, to the second.
epochs[].bands.<band>.K0
number
K at the epoch start.
epochs[].bands.<band>.K1_per_day
number
Slope of K, per day since epoch start. May be zero.
epochs[].bands.<band>.dark_bias
number
DB. Constant within an epoch.
epochs[].bands.<band>.dark_rate
number
DR. Constant within an epoch.
Within an epoch K(t) = K0 + K1_per_day * (t - start), with t - start in decimal days.
5 Epoch rules
5.1 Epochs run from 2025-10-15T00:00:00Z to the last second of the quarter for which the CPF is issued. Each
epoch starts one second after the previous one ends. No gaps, no overlaps.
5.2 K may step by more than 0.3 % across an epoch boundary only where the boundary coincides with an event
in the flight operations log. Otherwise customers see a seam in time series.
5.3 All five bands are present in every epoch.
6 Reissue of delivered scenes
6.1 When a new CPF comes into force, every delivered order is evaluated. The test quantity is the relative
change in scene-median rho, 100 * (rho_new / rho_delivered - 1), for each band the customer received.
6.2 An order is reissued if the change exceeds 3.0 % in magnitude in any delivered band. Orders below that are
left alone; customers have asked us not to churn their time series.
6.3 Bands that were not delivered do not count.
7 Change record
Rev
Date
Change
A
2025-02-11
First issue
B
2025-06-30
Added red edge. Line time moved to ms
C
2025-09-22
Epoch array replaces single table. Section 6 added
```

## archive\_deliveries.csv

[Open the file](inputs/archive_deliveries.csv) · CSV table, 24 KB

| order\_id | acquired\_utc | customer | area | lat | lon | cover | tdi | t\_line\_ms | bands\_delivered | q\_med\_B | q\_med\_G | q\_med\_R | q\_med\_RE | q\_med\_N | cpf |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SO-26002 | 2025-10-17T17:39:51Z | AGV-Prairie Coop | Beadle SD | 44.4 | -98.3 | rangeland | 24 | 0.0992 | BGRN | 962.5 | 1252.6 | 1068.1 |   | 1108.2 | 1.2 |
| SO-26004 | 2025-10-20T17:23:51Z | AGV-Northern Crop Ins | Nobles MN | 43.7 | -95.8 | bare soil | 24 | 0.1007 | R/RE/N |   |   | 1257.4 | 1776.7 | 1170.8 | 1.2 |
| SO-26006 | 2025-10-21T17:36:10Z | GOV-James River WDD | Brookings SD | 44.4 | -96.8 | reservoir | 64 | 0.1 | BG | 2742.6 | 2090.7 |   |   |   | 1.2 |
| SO-26009 | 2025-10-24T17:30:03Z | GOV-James River WDD | Nobles MN | 43.7 | -95.8 | reservoir | 64 | 0.1009 | BG | 1892.6 | 1351.5 |   |   |   | 1.2 |
| SO-26014 | 2025-10-25T16:59:49Z | AGV-Prairie Coop | Nobles MN | 43.7 | -95.8 | bare soil | 24 | 0.098 | BGRN | 843.4 | 943.0 | 1160.1 |   | 988.3 | 1.2 |
| SO-26016 | 2025-10-26T17:20:08Z | AGV-Northern Crop Ins | Lyon IA | 43.4 | -96.2 | alfalfa | 32 | 0.0989 | BGRN | 758.3 | 755.9 | 539.0 |   | 1846.5 | 1.2 |
| SO-26020 | 2025-10-26T17:25:31Z | GOV-James River WDD | Nobles MN | 43.7 | -95.8 | reservoir | 64 | 0.0986 | BGRN | 1920.9 | 1460.1 | 779.5 |   | 258.1 | 1.2 |
| SO-26021 | 2025-10-27T17:13:41Z | AGV-Prairie Coop | Minnehaha SD | 43.7 | -96.8 | alfalfa | 32 | 0.0965 | R/RE/N |   |   | 714.4 | 1719.3 | 2441.9 | 1.2 |
| SO-26026 | 2025-10-27T17:51:14Z | AGV-Northern Crop Ins | Beadle SD | 44.4 | -98.3 | rangeland | 16 | 0.0987 | BGRN | 626.7 | 702.0 | 651.2 |   | 794.4 | 1.2 |
| SO-26028 | 2025-10-28T17:28:50Z | AGV-Prairie Coop | Minnehaha SD | 43.7 | -96.8 | alfalfa | 32 | 0.0976 | BGRN | 964.6 | 1125.6 | 670.2 |   | 2071.2 | 1.2 |
| SO-26032 | 2025-10-28T17:32:35Z | AGV-Northern Crop Ins | Lyon IA | 43.4 | -96.2 | alfalfa | 32 | 0.1008 | BGRN | 895.9 | 1114.3 | 636.0 |   | 2312.7 | 1.2 |
| SO-26033 | 2025-10-28T17:33:46Z | AGV-Prairie Coop | Minnehaha SD | 43.7 | -96.8 | bare soil | 16 | 0.1005 | BGR | 633.7 | 761.1 | 813.5 |   |   | 1.2 |
| SO-26037 | 2025-10-29T17:25:48Z | AGV-Prairie Coop | Nobles MN | 43.7 | -95.8 | alfalfa | 32 | 0.0966 | BGRN | 980.9 | 1216.1 | 673.1 |   | 2318.7 | 1.2 |
| SO-26040 | 2025-10-30T17:06:28Z | AGV-Prairie Coop | Nobles MN | 43.7 | -95.8 | bare soil | 16 | 0.1017 | BGR | 630.4 | 703.1 | 766.6 |   |   | 1.2 |
| SO-26044 | 2025-10-31T17:15:08Z | AGV-Prairie Coop | Nobles MN | 43.7 | -95.8 | alfalfa | 32 | 0.104 | R/RE/N |   |   | 621.2 | 1692.7 | 2277.8 | 1.2 |
| SO-26047 | 2025-11-10T15:14:58Z | AGV-Cerrado Agro | Cordoba AR | -32.6 | -63.5 | soybean | 24 | 0.1018 | R/RE/N |   |   | 870.6 | 2667.2 | 3582.6 | 1.2 |
| SO-26049 | 2025-11-11T17:41:11Z | AGV-Prairie Coop | Dawson NE | 40.9 | -99.8 | alfalfa | 32 | 0.0979 | R/RE/N |   |   | 660.7 | 1664.9 | 2305.4 | 1.2 |
| SO-26052 | 2025-11-12T14:28:46Z | AGV-Cerrado Agro | Parana BR | -24.3 | -52.5 | rangeland | 16 | 0.1047 | BGRN | 1060.2 | 1347.9 | 1231.7 |   | 1308.9 | 1.2 |
| SO-26055 | 2025-11-12T14:48:25Z | AGV-Cerrado Agro | Mato Grosso BR | -13.1 | -56.0 | rangeland | 16 | 0.0981 | R/RE/N |   |   | 1177.5 | 1757.5 | 1400.2 | 1.2 |
| SO-26057 | 2025-11-15T17:23:49Z | GOV-Corn Belt RTK | Minnehaha SD | 43.7 | -96.8 | urban | 16 | 0.1022 | BGR | 618.1 | 670.2 | 628.8 |   |   | 1.2 |
| SO-26060 | 2025-11-16T15:15:44Z | AGV-Cerrado Agro | Cordoba AR | -32.6 | -63.5 | soybean | 24 | 0.1015 | R/RE/N |   |   | 810.9 | 2590.3 | 3901.0 | 1.2 |
| SO-26063 | 2025-11-16T15:20:19Z | AGV-Cerrado Agro | Cordoba AR | -32.6 | -63.5 | bare soil | 16 | 0.1009 | R/RE/N |   |   | 1477.0 | 1839.5 | 1204.7 | 1.2 |
| SO-26067 | 2025-11-17T14:57:01Z | AGV-Cerrado Agro | Cordoba AR | -32.6 | -63.5 | corn | 32 | 0.1002 | BGRN | 1552.2 | 1640.9 | 966.3 |   | 3676.8 | 1.2 |
| SO-26070 | 2025-11-20T17:39:09Z | AGV-Prairie Coop | Brookings SD | 44.4 | -96.8 | bare soil | 16 | 0.1 | BGR | 566.7 | 645.7 | 793.8 |   |   | 1.2 |
| SO-26072 | 2025-11-22T17:28:15Z | AGV-Northern Crop Ins | Brookings SD | 44.4 | -96.8 | alfalfa | 32 | 0.1024 | R/RE/N |   |   | 610.5 | 1537.4 | 1773.6 | 1.2 |
| SO-26077 | 2025-11-23T17:24:43Z | GOV-Corn Belt RTK | Lyon IA | 43.4 | -96.2 | urban | 16 | 0.0979 | BGRN | 685.5 | 604.4 | 647.8 |   | 480.7 | 1.2 |
| SO-26078 | 2025-11-26T17:27:22Z | AGV-Prairie Coop | Brookings SD | 44.4 | -96.8 | bare soil | 24 | 0.0938 | BGR | 608.0 | 736.1 | 814.9 |   |   | 1.2 |
| SO-26082 | 2025-11-27T14:33:28Z | AGV-Cerrado Agro | Parana BR | -24.3 | -52.5 | soybean | 24 | 0.1056 | R/RE/N |   |   | 1021.0 | 2920.9 | 3902.8 | 1.2 |
| SO-26086 | 2025-11-27T17:27:29Z | AGV-Northern Crop Ins | Lyon IA | 43.4 | -96.2 | bare soil | 16 | 0.1031 | BGRN | 600.8 | 650.7 | 721.3 |   | 567.1 | 1.2 |
| SO-26087 | 2025-11-27T17:29:33Z | GOV-James River WDD | Brookings SD | 44.4 | -96.8 | reservoir | 64 | 0.0998 | BGR | 1503.0 | 1218.1 | 648.8 |   |   | 1.2 |
| SO-26090 | 2025-11-27T17:35:12Z | GOV-James River WDD | Dawson NE | 40.9 | -99.8 | reservoir | 64 | 0.1099 | BGR | 2119.9 | 1821.1 | 880.9 |   |   | 1.2 |
| SO-26093 | 2025-11-28T14:41:42Z | AGV-Cerrado Agro | Parana BR | -24.3 | -52.5 | soybean | 32 | 0.1031 | BGR/RE/N | 1488.3 | 1673.9 | 990.8 | 2377.1 | 3700.1 | 1.2 |
| SO-26098 | 2025-12-07T17:08:07Z | GOV-Corn Belt RTK | Brookings SD | 44.4 | -96.8 | stubble/snow | 4 | 0.0981 | BGR | 474.6 | 476.4 | 532.9 |   |   | 1.2 |
| SO-26099 | 2025-12-09T14:47:45Z | AGV-Cerrado Agro | Mato Grosso BR | -13.1 | -56.0 | bare soil | 24 | 0.1009 | R/RE/N |   |   | 2380.6 | 3441.9 | 1857.8 | 1.2 |
| SO-26102 | 2025-12-10T17:25:46Z | ENG-Tri-State Survey | Brookings SD | 44.4 | -96.8 | urban | 16 | 0.1059 | BGRN | 535.7 | 578.7 | 629.7 |   | 439.4 | 1.2 |
| SO-26106 | 2025-12-11T14:21:37Z | AGV-Cerrado Agro | Parana BR | -24.3 | -52.5 | rangeland | 24 | 0.1042 | BGRN | 1523.0 | 1868.8 | 1670.9 |   | 1764.6 | 1.2 |
| SO-26108 | 2025-12-12T17:26:31Z | ENG-Tri-State Survey | Lyon IA | 43.4 | -96.2 | stubble/snow | 4 | 0.0994 | BGR | 535.9 | 602.0 | 517.8 |   |   | 1.2 |
| SO-26112 | 2025-12-14T15:09:16Z | AGV-Cerrado Agro | Cordoba AR | -32.6 | -63.5 | soybean | 32 | 0.1 | BGRN | 1573.2 | 1653.4 | 982.8 |   | 3785.3 | 1.2 |
| SO-26116 | 2025-12-15T17:17:45Z | GOV-Corn Belt RTK | Brookings SD | 44.4 | -96.8 | stubble/snow | 4 | 0.1042 | BGRN | 542.9 | 538.8 | 503.4 |   | 284.6 | 1.2 |
| SO-26119 | 2025-12-15T17:26:20Z | GOV-Corn Belt RTK | Dawson NE | 40.9 | -99.8 | stubble/snow | 4 | 0.1007 | BGR | 559.1 | 626.8 | 595.2 |   |   | 1.2 |
| SO-26121 | 2025-12-19T17:16:58Z | ENG-Tri-State Survey | Beadle SD | 44.4 | -98.3 | stubble/snow | 4 | 0.0998 | BGR | 495.0 | 569.6 | 530.5 |   |   | 1.2 |
| SO-26123 | 2025-12-21T17:44:02Z | AGV-Prairie Coop | Dawson NE | 40.9 | -99.8 | bare soil | 24 | 0.1009 | BGRN | 786.6 | 942.6 | 945.8 |   | 830.4 | 1.2 |
| SO-26126 | 2025-12-22T17:09:25Z | ENG-Tri-State Survey | Nobles MN | 43.7 | -95.8 | stubble/snow | 4 | 0.1035 | BGR | 628.7 | 633.8 | 631.2 |   |   | 1.2 |
| SO-26130 | 2025-12-24T17:26:12Z | GOV-Corn Belt RTK | Lyon IA | 43.4 | -96.2 | stubble/snow | 4 | 0.1036 | BGRN | 572.0 | 566.4 | 594.6 |   | 325.5 | 1.2 |
| SO-26134 | 2025-12-27T14:39:06Z | AGV-Cerrado Agro | Mato Grosso BR | -13.1 | -56.0 | bare soil | 24 | 0.1 | BGR | 1724.2 | 1939.7 | 2032.5 |   |   | 1.2 |
| SO-26135 | 2025-12-31T15:03:05Z | AGV-Cerrado Agro | Cordoba AR | -32.6 | -63.5 | rangeland | 16 | 0.101 | R/RE/N |   |   | 1373.0 | 1721.6 | 1252.0 | 1.2 |
| SO-26140 | 2025-12-31T15:27:45Z | AGV-Cerrado Agro | Cordoba AR | -32.6 | -63.5 | bare soil | 24 | 0.1004 | BGR | 1492.1 | 1688.2 | 1819.1 |   |   | 1.2 |
| SO-26142 | 2025-12-31T17:13:19Z | GOV-Corn Belt RTK | Nobles MN | 43.7 | -95.8 | urban | 16 | 0.1068 | BGRN | 570.4 | 540.6 | 561.5 |   | 405.6 | 1.2 |
| SO-26145 | 2026-01-01T14:20:19Z | AGV-Cerrado Agro | Parana BR | -24.3 | -52.5 | corn | 32 | 0.1007 | BGR/RE/N | 1600.7 | 1937.9 | 1119.5 | 2782.2 | 3876.9 | 1.2 |
| SO-26149 | 2026-01-03T17:41:47Z | GOV-Corn Belt RTK | Dawson NE | 40.9 | -99.8 | stubble/snow | 4 | 0.1006 | BGRN | 607.7 | 630.8 | 632.8 |   | 323.0 | 1.2 |
| SO-26152 | 2026-01-04T14:28:21Z | AGV-Cerrado Agro | Mato Grosso BR | -13.1 | -56.0 | rangeland | 24 | 0.1037 | R/RE/N |   |   | 2112.0 | 2846.3 | 2167.4 | 1.2 |
| SO-26153 | 2026-01-07T14:54:41Z | AGV-Cerrado Agro | Cordoba AR | -32.6 | -63.5 | bare soil | 16 | 0.1007 | BGR | 1159.3 | 1340.1 | 1395.8 |   |   | 1.2 |
| SO-26158 | 2026-01-08T14:34:24Z | AGV-Cerrado Agro | Mato Grosso BR | -13.1 | -56.0 | soybean | 24 | 0.1012 | BGR/RE/N | 1220.8 | 1389.9 | 817.3 | 2187.4 | 2579.3 | 1.2 |
| SO-26159 | 2026-01-08T17:35:16Z | GOV-Corn Belt RTK | Beadle SD | 44.4 | -98.3 | urban | 16 | 0.1019 | BGR | 583.1 | 701.6 | 732.3 |   |   | 1.2 |
| SO-26163 | 2026-01-16T14:23:31Z | AGV-Cerrado Agro | Parana BR | -24.3 | -52.5 | soybean | 32 | 0.0992 | BGR/RE/N | 1524.3 | 1618.8 | 955.4 | 2644.2 | 3932.5 | 1.2 |
| SO-26167 | 2026-01-18T17:14:03Z | ENG-Tri-State Survey | Beadle SD | 44.4 | -98.3 | stubble/snow | 4 | 0.1039 | BGRN | 578.4 | 622.3 | 588.4 |   | 357.0 | 1.2 |
| SO-26169 | 2026-01-24T17:35:19Z | ENG-Tri-State Survey | Brookings SD | 44.4 | -96.8 | stubble/snow | 4 | 0.103 | BGR | 649.5 | 712.5 | 622.5 |   |   | 1.2 |
| SO-26171 | 2026-01-25T14:28:08Z | AGV-Cerrado Agro | Parana BR | -24.3 | -52.5 | bare soil | 24 | 0.1035 | BGRN | 1735.1 | 2010.8 | 2136.9 |   | 1696.1 | 1.2 |
| SO-26175 | 2026-01-26T15:00:54Z | AGV-Cerrado Agro | Cordoba AR | -32.6 | -63.5 | bare soil | 16 | 0.0972 | BGR | 1050.2 | 1080.7 | 1346.0 |   |   | 1.2 |

… (135 more rows in the original file)

## dark\_collects.csv

[Open the file](inputs/dark_collects.csv) · CSV table, 25 KB

| collect\_id | utc | target | sun\_zenith\_deg | tdi | t\_line\_ms | band | q\_mean | q\_sd |
|---|---|---|---|---|---|---|---|---|
| DK001 | 2025-10-16T08:00:00Z | SPAC-B | 150.9 | 16 | 0.1028 | B | 69.8 | 3.35 |
| DK001 | 2025-10-16T08:00:00Z | SPAC-B | 150.9 | 16 | 0.1028 | G | 65.92 | 3.38 |
| DK001 | 2025-10-16T08:00:00Z | SPAC-B | 150.9 | 16 | 0.1028 | R | 70.39 | 3.37 |
| DK001 | 2025-10-16T08:00:00Z | SPAC-B | 150.9 | 16 | 0.1028 | RE | 67.9 | 3.27 |
| DK001 | 2025-10-16T08:00:00Z | SPAC-B | 150.9 | 16 | 0.1028 | N | 73.66 | 3.31 |
| DK002 | 2025-10-19T07:25:41Z | SPAC-C | 114.5 | 32 | 0.1005 | B | 75.59 | 3.45 |
| DK002 | 2025-10-19T07:25:41Z | SPAC-C | 114.5 | 32 | 0.1005 | G | 73.41 | 3.67 |
| DK002 | 2025-10-19T07:25:41Z | SPAC-C | 114.5 | 32 | 0.1005 | R | 77.93 | 3.58 |
| DK002 | 2025-10-19T07:25:41Z | SPAC-C | 114.5 | 32 | 0.1005 | RE | 74.86 | 3.61 |
| DK002 | 2025-10-19T07:25:41Z | SPAC-C | 114.5 | 32 | 0.1005 | N | 81.73 | 3.64 |
| DK003 | 2025-10-23T07:36:48Z | SPAC-A | 118.2 | 64 | 0.101 | B | 89.49 | 3.91 |
| DK003 | 2025-10-23T07:36:48Z | SPAC-A | 118.2 | 64 | 0.101 | G | 88.31 | 3.94 |
| DK003 | 2025-10-23T07:36:48Z | SPAC-A | 118.2 | 64 | 0.101 | R | 92.52 | 3.96 |
| DK003 | 2025-10-23T07:36:48Z | SPAC-A | 118.2 | 64 | 0.101 | RE | 88.88 | 4.02 |
| DK003 | 2025-10-23T07:36:48Z | SPAC-A | 118.2 | 64 | 0.101 | N | 95.82 | 4.01 |
| DK004 | 2025-10-26T07:39:10Z | SPAC-B | 134.0 | 8 | 0.1016 | B | 65.68 | 3.14 |
| DK004 | 2025-10-26T07:39:10Z | SPAC-B | 134.0 | 8 | 0.1016 | G | 63.12 | 3.19 |
| DK004 | 2025-10-26T07:39:10Z | SPAC-B | 134.0 | 8 | 0.1016 | R | 67.12 | 3.3 |
| DK004 | 2025-10-26T07:39:10Z | SPAC-B | 134.0 | 8 | 0.1016 | RE | 64.41 | 3.27 |
| DK004 | 2025-10-26T07:39:10Z | SPAC-B | 134.0 | 8 | 0.1016 | N | 68.9 | 3.27 |
| DK005 | 2025-10-30T07:32:00Z | SPAC-C | 140.3 | 48 | 0.0995 | B | 82.36 | 3.73 |
| DK005 | 2025-10-30T07:32:00Z | SPAC-C | 140.3 | 48 | 0.0995 | G | 79.78 | 3.74 |
| DK005 | 2025-10-30T07:32:00Z | SPAC-C | 140.3 | 48 | 0.0995 | R | 85.22 | 3.87 |
| DK005 | 2025-10-30T07:32:00Z | SPAC-C | 140.3 | 48 | 0.0995 | RE | 81.64 | 3.8 |
| DK005 | 2025-10-30T07:32:00Z | SPAC-C | 140.3 | 48 | 0.0995 | N | 88.61 | 3.79 |
| DK006 | 2025-11-02T07:14:03Z | SPAC-A | 131.3 | 8 | 0.1047 | B | 65.27 | 3.16 |
| DK006 | 2025-11-02T07:14:03Z | SPAC-A | 131.3 | 8 | 0.1047 | G | 62.82 | 3.23 |
| DK006 | 2025-11-02T07:14:03Z | SPAC-A | 131.3 | 8 | 0.1047 | R | 67.39 | 3.23 |
| DK006 | 2025-11-02T07:14:03Z | SPAC-A | 131.3 | 8 | 0.1047 | RE | 63.94 | 3.3 |
| DK006 | 2025-11-02T07:14:03Z | SPAC-A | 131.3 | 8 | 0.1047 | N | 69.95 | 3.2 |
| DK007 | 2025-11-05T07:17:29Z | SPAC-B | 149.3 | 16 | 0.1031 | B | 69.15 | 3.39 |
| DK007 | 2025-11-05T07:17:29Z | SPAC-B | 149.3 | 16 | 0.1031 | G | 66.34 | 3.34 |
| DK007 | 2025-11-05T07:17:29Z | SPAC-B | 149.3 | 16 | 0.1031 | R | 70.56 | 3.4 |
| DK007 | 2025-11-05T07:17:29Z | SPAC-B | 149.3 | 16 | 0.1031 | RE | 67.72 | 3.26 |
| DK007 | 2025-11-05T07:17:29Z | SPAC-B | 149.3 | 16 | 0.1031 | N | 73.86 | 3.32 |
| DK008 | 2025-11-09T07:09:12Z | SPAC-C | 123.7 | 32 | 0.0957 | B | 75.6 | 3.5 |
| DK008 | 2025-11-09T07:09:12Z | SPAC-C | 123.7 | 32 | 0.0957 | G | 72.61 | 3.56 |
| DK008 | 2025-11-09T07:09:12Z | SPAC-C | 123.7 | 32 | 0.0957 | R | 77.12 | 3.64 |
| DK008 | 2025-11-09T07:09:12Z | SPAC-C | 123.7 | 32 | 0.0957 | RE | 73.65 | 3.54 |
| DK008 | 2025-11-09T07:09:12Z | SPAC-C | 123.7 | 32 | 0.0957 | N | 80.14 | 3.57 |
| DK009 | 2025-11-12T07:07:33Z | SPAC-A | 134.1 | 64 | 0.0982 | B | 89.14 | 3.83 |
| DK009 | 2025-11-12T07:07:33Z | SPAC-A | 134.1 | 64 | 0.0982 | G | 87.16 | 3.96 |
| DK009 | 2025-11-12T07:07:33Z | SPAC-A | 134.1 | 64 | 0.0982 | R | 92.22 | 4.01 |
| DK009 | 2025-11-12T07:07:33Z | SPAC-A | 134.1 | 64 | 0.0982 | RE | 88.0 | 4.0 |
| DK009 | 2025-11-12T07:07:33Z | SPAC-A | 134.1 | 64 | 0.0982 | N | 96.11 | 4.09 |
| DK010 | 2025-11-17T07:00:25Z | SPAC-B | 95.1 | 8 | 0.1028 | B | 66.87 | 3.29 |
| DK010 | 2025-11-17T07:00:25Z | SPAC-B | 95.1 | 8 | 0.1028 | G | 63.42 | 3.33 |
| DK010 | 2025-11-17T07:00:25Z | SPAC-B | 95.1 | 8 | 0.1028 | R | 67.2 | 3.22 |
| DK010 | 2025-11-17T07:00:25Z | SPAC-B | 95.1 | 8 | 0.1028 | RE | 64.88 | 3.26 |
| DK010 | 2025-11-17T07:00:25Z | SPAC-B | 95.1 | 8 | 0.1028 | N | 69.97 | 3.25 |
| DK011 | 2025-11-21T06:25:17Z | SPAC-C | 124.2 | 32 | 0.1041 | B | 76.35 | 3.54 |
| DK011 | 2025-11-21T06:25:17Z | SPAC-C | 124.2 | 32 | 0.1041 | G | 73.44 | 3.74 |
| DK011 | 2025-11-21T06:25:17Z | SPAC-C | 124.2 | 32 | 0.1041 | R | 78.49 | 3.54 |
| DK011 | 2025-11-21T06:25:17Z | SPAC-C | 124.2 | 32 | 0.1041 | RE | 75.3 | 3.64 |
| DK011 | 2025-11-21T06:25:17Z | SPAC-C | 124.2 | 32 | 0.1041 | N | 81.98 | 3.54 |
| DK012 | 2025-11-26T06:08:39Z | SPAC-A | 93.9 | 8 | 0.0984 | B | 67.68 | 3.25 |
| DK012 | 2025-11-26T06:08:39Z | SPAC-A | 93.9 | 8 | 0.0984 | G | 64.51 | 3.25 |
| DK012 | 2025-11-26T06:08:39Z | SPAC-A | 93.9 | 8 | 0.0984 | R | 68.34 | 3.19 |
| DK012 | 2025-11-26T06:08:39Z | SPAC-A | 93.9 | 8 | 0.0984 | RE | 65.66 | 3.24 |

… (356 more rows in the original file)

## matchups\_L9.csv

[Open the file](inputs/matchups_L9.csv) · CSV table, 29 KB

| match\_id | sr2\_scene | site | sr2\_utc | tdi | t\_line\_ms | sr2\_sza | sr2\_saa | sr2\_vza | sr2\_vaa | pwv\_cm | q\_B | qsd\_B | q\_G | qsd\_G | q\_R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L0001 | SR2\_20251017T103056 | Algeria 3 | 2025-10-17T10:30:56Z | 8 | 0.0999 | 41.11 | 163.5 | 17.3 | 276.1 | 1.48 | 831.9 | 12.8 | 1143.5 | 16.8 | 1408.9 |
| L0002 | SR2\_20251021T092547 | Libya 4 | 2025-10-21T09:25:47Z | 8 | 0.1036 | 40.89 | 162.9 | 19.6 | 275.0 | 0.76 | 878.2 | 8.2 | 1219.4 | 11.7 | 1535.4 |
| L0003 | SR2\_20251021T104554 | Algeria 5 | 2025-10-21T10:45:54Z | 8 | 0.1015 | 43.56 | 162.1 | 15.9 | 105.0 | 1.49 | 818.9 | 10.6 | 1116.2 | 14.3 | 1362.8 |
| L0004 | SR2\_20251029T095955 | Libya 1 | 2025-10-29T09:59:55Z | 8 | 0.1025 | 39.96 | 160.7 | 10.6 | 101.7 | 1.39 | 864.7 | 12.8 | 1242.5 | 18.9 | 1638.4 |
| L0005 | SR2\_20251102T113321 | Mauritania 2 | 2025-11-02T11:33:21Z | 8 | 0.0971 | 37.45 | 161.8 | 13.9 | 282.2 | 1.11 | 795.9 | 11.2 | 1126.7 | 15.2 | 1470.1 |
| L0006 | SR2\_20251105T091844 | Libya 4 | 2025-11-05T09:18:44Z | 8 | 0.102 | 46.06 | 162.7 | 23.3 | 275.0 | 0.96 | 793.0 | 6.2 | 1107.1 | 9.0 | 1391.6 |
| L0007 | SR2\_20251107T104424 | Algeria 5 | 2025-11-07T10:44:24Z | 8 | 0.0963 | 48.96 | 163.9 | 8.1 | 280.9 | 1.14 | 700.1 | 7.3 | 958.2 | 10.4 | 1158.4 |
| L0008 | SR2\_20251118T111926 | Mauritania 1 | 2025-11-18T11:19:26Z | 8 | 0.1018 | 41.7 | 157.4 | 22.2 | 283.3 | 1.52 | 791.2 | 10.0 | 1122.0 | 15.5 | 1412.1 |
| L0009 | SR2\_20251119T101604 | Algeria 3 | 2025-11-19T10:16:04Z | 8 | 0.1028 | 51.84 | 162.3 | 22.0 | 283.9 | 0.72 | 715.4 | 9.5 | 982.9 | 13.2 | 1218.5 |
| L0010 | SR2\_20251121T092007 | Libya 4 | 2025-11-21T09:20:07Z | 8 | 0.0992 | 50.16 | 164.0 | 16.1 | 95.9 | 0.82 | 742.3 | 9.2 | 1026.2 | 11.9 | 1304.9 |
| L0011 | SR2\_20251123T105147 | Algeria 5 | 2025-11-23T10:51:47Z | 8 | 0.1048 | 52.62 | 166.5 | 19.5 | 92.9 | 1.29 | 730.9 | 10.8 | 991.6 | 14.7 | 1229.1 |
| L0012 | SR2\_20251201T095450 | Libya 1 | 2025-12-01T09:54:50Z | 8 | 0.0972 | 48.59 | 161.1 | 7.1 | 99.4 | 0.8 | 701.2 | 7.0 | 1003.6 | 10.6 | 1340.4 |
| L0013 | SR2\_20251203T111104 | Mauritania 2 | 2025-12-03T11:11:04Z | 8 | 0.0983 | 46.64 | 156.2 | 7.7 | 98.6 | 0.85 | 712.5 | 8.9 | 1011.3 | 12.3 | 1317.1 |
| L0014 | SR2\_20251203T113101 | Mauritania 1 | 2025-12-03T11:31:01Z | 8 | 0.0989 | 43.77 | 161.1 | 22.1 | 277.3 | 1.21 | 734.1 | 10.0 | 1034.6 | 16.2 | 1322.9 |
| L0015 | SR2\_20251204T102522 | Algeria 3 | 2025-12-04T10:25:22Z | 8 | 0.0999 | 54.2 | 164.5 | 22.3 | 272.7 | 1.22 | 681.4 | 8.8 | 929.7 | 12.9 | 1156.8 |
| L0016 | SR2\_20251208T092834 | Libya 4 | 2025-12-08T09:28:34Z | 8 | 0.1004 | 52.69 | 165.5 | 20.6 | 271.2 | 0.65 | 723.7 | 8.1 | 1005.9 | 12.3 | 1278.6 |
| L0017 | SR2\_20251209T103858 | Algeria 5 | 2025-12-09T10:38:58Z | 8 | 0.1001 | 56.06 | 162.0 | 10.9 | 273.4 | 0.62 | 616.7 | 6.2 | 832.7 | 8.2 | 1035.6 |
| L0018 | SR2\_20251217T095118 | Libya 1 | 2025-12-17T09:51:18Z | 8 | 0.1036 | 50.84 | 158.7 | 21.2 | 102.2 | 0.8 | 711.7 | 10.6 | 1020.0 | 16.4 | 1366.3 |
| L0019 | SR2\_20251219T113258 | Mauritania 2 | 2025-12-19T11:32:58Z | 8 | 0.1004 | 46.57 | 161.1 | 15.0 | 284.6 | 0.74 | 721.6 | 9.2 | 1033.3 | 14.9 | 1347.1 |
| L0020 | SR2\_20251220T101815 | Algeria 3 | 2025-12-20T10:18:15Z | 8 | 0.1028 | 56.23 | 161.0 | 8.6 | 105.1 | 0.72 | 675.4 | 8.6 | 919.9 | 11.2 | 1157.4 |
| L0021 | SR2\_20251225T104931 | Algeria 5 | 2025-12-25T10:49:31Z | 8 | 0.1036 | 56.37 | 163.0 | 22.8 | 276.9 | 0.7 | 652.7 | 8.7 | 896.9 | 12.3 | 1105.8 |
| L0022 | SR2\_20260103T112236 | Mauritania 2 | 2026-01-03T11:22:36Z | 8 | 0.1016 | 47.51 | 155.7 | 20.9 | 274.1 | 0.86 | 689.9 | 9.4 | 994.6 | 14.9 | 1284.8 |
| L0023 | SR2\_20260104T112444 | Mauritania 1 | 2026-01-04T11:24:44Z | 8 | 0.0991 | 46.14 | 154.9 | 21.2 | 279.8 | 1.16 | 707.6 | 9.8 | 1009.1 | 14.2 | 1291.1 |
| L0024 | SR2\_20260105T101111 | Algeria 3 | 2026-01-05T10:11:11Z | 8 | 0.1016 | 56.58 | 156.8 | 13.8 | 279.0 | 0.85 | 639.6 | 6.3 | 871.7 | 8.2 | 1108.9 |
| L0025 | SR2\_20260108T092311 | Libya 4 | 2026-01-08T09:23:11Z | 8 | 0.0999 | 53.49 | 159.8 | 16.0 | 96.8 | 0.77 | 699.0 | 8.5 | 976.6 | 12.6 | 1253.1 |
| L0026 | SR2\_20260110T104118 | Algeria 5 | 2026-01-10T10:41:18Z | 8 | 0.1023 | 56.09 | 158.3 | 7.1 | 280.9 | 0.48 | 627.9 | 8.1 | 860.6 | 12.5 | 1068.1 |
| L0027 | SR2\_20260118T100413 | Libya 1 | 2026-01-18T10:04:13Z | 8 | 0.1001 | 48.28 | 156.9 | 18.7 | 99.9 | 1.35 | 735.6 | 7.5 | 1067.0 | 10.8 | 1421.9 |
| L0028 | SR2\_20260121T102456 | Algeria 3 | 2026-01-21T10:24:56Z | 8 | 0.1006 | 53.37 | 157.7 | 11.5 | 284.1 | 0.5 | 671.3 | 8.3 | 925.5 | 11.9 | 1160.9 |
| L0029 | SR2\_20260121T111114 | Mauritania 2 | 2026-01-21T11:11:14Z | 8 | 0.1026 | 46.88 | 148.7 | 22.9 | 100.0 | 0.53 | 734.5 | 8.8 | 1061.0 | 14.0 | 1380.7 |
| L0030 | SR2\_20260121T112402 | Mauritania 1 | 2026-01-21T11:24:02Z | 8 | 0.1069 | 44.36 | 151.0 | 17.6 | 278.8 | 0.73 | 797.8 | 10.0 | 1122.3 | 14.9 | 1450.0 |
| L0031 | SR2\_20260125T090705 | Libya 4 | 2026-01-25T09:07:05Z | 8 | 0.0994 | 52.38 | 152.3 | 18.3 | 287.4 | 0.9 | 672.5 | 6.7 | 939.4 | 9.1 | 1196.8 |
| L0032 | SR2\_20260127T104700 | Algeria 5 | 2026-01-27T10:47:00Z | 8 | 0.0978 | 52.74 | 156.9 | 15.9 | 284.9 | 1.33 | 642.8 | 9.4 | 880.2 | 14.5 | 1095.2 |
| L0033 | SR2\_20260203T095924 | Libya 1 | 2026-02-03T09:59:24Z | 8 | 0.098 | 45.4 | 152.2 | 23.0 | 97.7 | 0.8 | 926.1 | 77.0 | 1238.5 | 103.3 | 1549.4 |
| L0034 | SR2\_20260205T111849 | Mauritania 1 | 2026-02-05T11:18:49Z | 8 | 0.1035 | 41.92 | 145.6 | 7.0 | 99.5 | 0.78 | 805.7 | 10.2 | 1152.4 | 14.5 | 1477.6 |
| L0035 | SR2\_20260205T112310 | Mauritania 2 | 2026-02-05T11:23:10Z | 12 | 0.1013 | 42.32 | 148.5 | 20.6 | 272.3 | 0.81 | 1111.9 | 15.1 | 1612.6 | 22.2 | 2118.9 |
| L0036 | SR2\_20260206T101839 | Algeria 3 | 2026-02-06T10:18:39Z | 8 | 0.0983 | 50.2 | 153.1 | 19.2 | 280.6 | 1.18 | 694.0 | 7.3 | 958.3 | 11.2 | 1202.0 |
| L0037 | SR2\_20260210T091337 | Libya 4 | 2026-02-10T09:13:37Z | 8 | 0.0979 | 47.73 | 151.0 | 16.9 | 280.7 | 0.92 | 721.3 | 7.5 | 1014.2 | 11.7 | 1302.1 |
| L0038 | SR2\_20260219T095314 | Libya 1 | 2026-02-19T09:53:14Z | 8 | 0.0999 | 41.49 | 146.7 | 14.7 | 279.0 | 0.97 | 774.8 | 8.3 | 1144.2 | 11.8 | 1516.5 |
| L0039 | SR2\_20260220T113254 | Mauritania 2 | 2026-02-20T11:32:54Z | 8 | 0.0976 | 36.76 | 147.7 | 6.4 | 283.6 | 1.47 | 795.1 | 9.9 | 1148.8 | 14.0 | 1502.6 |
| L0040 | SR2\_20260221T112429 | Mauritania 1 | 2026-02-21T11:24:29Z | 8 | 0.101 | 36.65 | 142.7 | 15.5 | 99.8 | 0.49 | 839.4 | 9.0 | 1196.4 | 13.4 | 1542.8 |
| L0041 | SR2\_20260222T101355 | Algeria 3 | 2026-02-22T10:13:55Z | 8 | 0.0997 | 45.73 | 148.7 | 21.8 | 287.9 | 0.85 | 772.7 | 9.9 | 1077.7 | 14.5 | 1354.0 |
| L0042 | SR2\_20260225T090920 | Libya 4 | 2026-02-25T09:09:20Z | 8 | 0.1002 | 43.42 | 146.6 | 21.5 | 108.1 | 0.68 | 830.0 | 9.2 | 1173.3 | 14.0 | 1492.2 |
| L0043 | SR2\_20260306T095840 | Libya 1 | 2026-03-06T09:58:40Z | 8 | 0.0995 | 35.67 | 144.7 | 9.0 | 96.4 | 1.81 | 860.3 | 9.6 | 1256.2 | 13.1 | 1664.7 |
| L0044 | SR2\_20260308T110759 | Mauritania 1 | 2026-03-08T11:07:59Z | 8 | 0.0982 | 34.5 | 132.0 | 8.0 | 280.4 | 0.66 | 806.4 | 6.0 | 1152.8 | 9.0 | 1485.8 |
| L0045 | SR2\_20260311T100752 | Algeria 3 | 2026-03-11T10:07:52Z | 12 | 0.0988 | 40.38 | 143.2 | 14.7 | 275.1 | 1.14 | 1160.9 | 16.8 | 1636.7 | 24.9 | 2056.2 |
| L0046 | SR2\_20260315T104428 | Algeria 5 | 2026-03-15T10:44:28Z | 12 | 0.0973 | 37.63 | 148.0 | 7.3 | 279.2 | 1.23 | 1156.5 | 15.2 | 1622.2 | 22.5 | 2028.8 |
| L0047 | SR2\_20260324T095828 | Libya 1 | 2026-03-24T09:58:28Z | 8 | 0.1018 | 29.13 | 139.1 | 9.4 | 273.8 | 1.17 | 880.1 | 10.7 | 1296.8 | 15.6 | 1753.9 |
| L0048 | SR2\_20260324T113539 | Mauritania 1 | 2026-03-24T11:35:39Z | 8 | 0.1046 | 24.39 | 135.1 | 9.5 | 110.6 | 1.02 | 964.6 | 10.3 | 1382.6 | 16.6 | 1784.8 |
| L0049 | SR2\_20260325T111547 | Mauritania 2 | 2026-03-25T11:15:47Z | 8 | 0.0999 | 28.12 | 129.5 | 15.3 | 104.4 | 1.12 | 881.6 | 12.0 | 1295.5 | 17.2 | 1697.9 |
| L0050 | SR2\_20260326T102807 | Algeria 3 | 2026-03-26T10:28:07Z | 8 | 0.0983 | 32.19 | 147.3 | 20.4 | 93.2 | 0.88 | 913.9 | 10.2 | 1280.3 | 14.6 | 1621.8 |
| L0051 | SR2\_20260407T094144 | Libya 1 | 2026-04-07T09:41:44Z | 8 | 0.0945 | 27.22 | 126.4 | 11.4 | 283.0 | 0.39 | 861.7 | 9.9 | 1268.1 | 15.6 | 1699.0 |
| L0052 | SR2\_20260410T111612 | Mauritania 1 | 2026-04-10T11:16:12Z | 8 | 0.0988 | 22.95 | 116.8 | 11.0 | 269.8 | 0.52 | 888.8 | 11.5 | 1279.6 | 17.6 | 1642.1 |
| L0053 | SR2\_20260412T101631 | Algeria 3 | 2026-04-12T10:16:31Z | 8 | 0.0979 | 27.58 | 137.6 | 16.8 | 277.9 | 0.92 | 920.0 | 8.1 | 1281.2 | 11.6 | 1625.5 |
| L0054 | SR2\_20260415T091629 | Libya 4 | 2026-04-15T09:16:29Z | 8 | 0.1 | 24.9 | 135.3 | 10.0 | 97.2 | 0.78 | 963.9 | 10.7 | 1379.6 | 16.7 | 1765.5 |
| L0055 | SR2\_20260416T103817 | Algeria 5 | 2026-04-16T10:38:17Z | 12 | 0.0998 | 26.77 | 137.1 | 18.8 | 283.4 | 1.43 | 1313.4 | 17.2 | 1846.3 | 23.1 | 2315.1 |
| L0056 | SR2\_20260426T112015 | Mauritania 2 | 2026-04-26T11:20:15Z | 8 | 0.1001 | 18.79 | 109.8 | 17.6 | 289.1 | 0.96 | 982.4 | 10.4 | 1398.7 | 14.0 | 1818.1 |
| L0057 | SR2\_20260427T111737 | Mauritania 1 | 2026-04-27T11:17:37Z | 8 | 0.0993 | 19.27 | 103.5 | 22.6 | 286.6 | 0.74 | 951.8 | 9.4 | 1329.5 | 13.1 | 1698.1 |
| L0058 | SR2\_20260428T102055 | Algeria 3 | 2026-04-28T10:20:55Z | 8 | 0.1009 | 22.12 | 133.1 | 22.3 | 108.3 | 1.24 | 1038.4 | 12.8 | 1428.9 | 17.4 | 1790.2 |
| L0059 | SR2\_20260430T085906 | Libya 4 | 2026-04-30T08:59:06Z | 8 | 0.0971 | 23.89 | 120.6 | 10.2 | 97.8 | 1.21 | 1020.7 | 12.6 | 1425.4 | 17.8 | 1779.5 |

… (40 more rows and more columns in the original file)

## matchups\_S2B.csv

[Open the file](inputs/matchups_S2B.csv) · CSV table, 49 KB

| match\_id | sr2\_scene | site | sr2\_utc | tdi | t\_line\_ms | sr2\_sza | sr2\_saa | sr2\_vza | sr2\_vaa | pwv\_cm | q\_B | qsd\_B | q\_G | qsd\_G | q\_R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S0001 | SR2\_20251017T091702 | Libya 4 | 2025-10-17T09:17:02Z | 8 | 0.0952 | 40.19 | 158.8 | 16.7 | 284.7 | 1.78 | 823.5 | 9.4 | 1134.3 | 13.2 | 1420.7 |
| S0002 | SR2\_20251018T104012 | Algeria 5 | 2025-10-18T10:40:12Z | 8 | 0.0977 | 42.96 | 159.5 | 21.3 | 106.0 | 2.39 | 799.1 | 8.1 | 1071.7 | 10.2 | 1324.5 |
| S0003 | SR2\_20251022T102248 | Algeria 3 | 2025-10-22T10:22:48Z | 8 | 0.1038 | 43.31 | 161.6 | 15.3 | 103.5 | 1.06 | 869.2 | 8.8 | 1189.2 | 13.0 | 1485.6 |
| S0004 | SR2\_20251024T100621 | Libya 1 | 2025-10-24T10:06:21Z | 8 | 0.1004 | 37.91 | 162.1 | 13.8 | 281.9 | 1.15 | 852.1 | 10.7 | 1227.8 | 16.7 | 1619.6 |
| S0005 | SR2\_20251026T112616 | Mauritania 2 | 2025-10-26T11:26:16Z | 8 | 0.0987 | 35.89 | 157.7 | 15.9 | 283.8 | 1.04 | 837.6 | 10.9 | 1192.2 | 16.1 | 1542.1 |
| S0006 | SR2\_20251026T113507 | Mauritania 1 | 2025-10-26T11:35:07Z | 8 | 0.1008 | 33.96 | 159.6 | 16.1 | 282.0 | 1.42 | 878.7 | 8.6 | 1231.6 | 12.3 | 1584.6 |
| S0007 | SR2\_20251027T092936 | Libya 4 | 2025-10-27T09:29:36Z | 8 | 0.0994 | 42.63 | 165.3 | 17.3 | 278.7 | 1.27 | 841.6 | 9.0 | 1172.6 | 13.9 | 1467.3 |
| S0008 | SR2\_20251029T105728 | Algeria 5 | 2025-10-29T10:57:28Z | 12 | 0.1036 | 45.52 | 167.3 | 20.1 | 270.4 | 0.88 | 1181.8 | 16.4 | 1613.4 | 20.7 | 1994.6 |
| S0009 | SR2\_20251103T101139 | Libya 1 | 2025-11-03T10:11:39Z | 8 | 0.0967 | 40.72 | 165.7 | 11.8 | 281.4 | 0.76 | 797.1 | 9.7 | 1146.0 | 13.0 | 1506.3 |
| S0010 | SR2\_20251104T112729 | Mauritania 2 | 2025-11-04T11:27:29Z | 8 | 0.0956 | 38.49 | 159.9 | 20.1 | 107.4 | 0.9 | 778.4 | 7.9 | 1109.0 | 12.3 | 1436.9 |
| S0011 | SR2\_20251105T113218 | Mauritania 1 | 2025-11-05T11:32:18Z | 8 | 0.1027 | 37.19 | 160.5 | 8.4 | 98.6 | 1.05 | 854.6 | 9.9 | 1208.9 | 13.0 | 1538.4 |
| S0012 | SR2\_20251107T093544 | Libya 4 | 2025-11-07T09:35:44Z | 8 | 0.1009 | 45.71 | 168.4 | 23.6 | 104.2 | 1.05 | 801.5 | 11.5 | 1101.9 | 17.6 | 1400.7 |
| S0013 | SR2\_20251108T105035 | Algeria 5 | 2025-11-08T10:50:35Z | 8 | 0.0997 | 48.9 | 165.9 | 11.4 | 285.8 | 1.37 | 723.4 | 6.0 | 984.2 | 7.9 | 1206.1 |
| S0014 | SR2\_20251111T101510 | Algeria 3 | 2025-11-11T10:15:10Z | 8 | 0.1002 | 49.87 | 161.7 | 18.4 | 281.0 | 0.82 | 736.4 | 7.8 | 1005.3 | 11.1 | 1255.0 |
| S0015 | SR2\_20251113T100850 | Libya 1 | 2025-11-13T10:08:50Z | 8 | 0.103 | 43.72 | 165.5 | 15.4 | 290.8 | 1.12 | 811.2 | 8.8 | 1183.5 | 14.5 | 1550.1 |
| S0016 | SR2\_20251115T113402 | Mauritania 2 | 2025-11-15T11:34:02Z | 8 | 0.0974 | 41.02 | 163.4 | 7.2 | 275.1 | 1.44 | 768.7 | 8.8 | 1096.8 | 13.5 | 1416.6 |
| S0017 | SR2\_20251116T092722 | Libya 4 | 2025-11-16T09:27:22Z | 8 | 0.0995 | 48.56 | 166.1 | 18.2 | 271.5 | 1.33 | 750.4 | 7.9 | 1059.2 | 11.2 | 1325.3 |
| S0018 | SR2\_20251118T104646 | Algeria 5 | 2025-11-18T10:46:46Z | 8 | 0.0994 | 51.74 | 165.1 | 11.3 | 275.1 | 1.05 | 682.6 | 7.7 | 926.7 | 11.1 | 1149.4 |
| S0019 | SR2\_20251120T101002 | Algeria 3 | 2025-11-20T10:10:02Z | 8 | 0.1012 | 52.49 | 160.6 | 20.8 | 274.4 | 0.64 | 697.2 | 7.9 | 964.0 | 12.1 | 1202.1 |
| S0020 | SR2\_20251123T094426 | Libya 1 | 2025-11-23T09:44:26Z | 8 | 0.1043 | 47.85 | 158.1 | 13.5 | 93.8 | 1.3 | 780.0 | 10.8 | 1120.3 | 15.5 | 1495.3 |
| S0021 | SR2\_20251125T113015 | Mauritania 2 | 2025-11-25T11:30:15Z | 8 | 0.0997 | 43.58 | 162.3 | 20.7 | 95.4 | 1.03 | 767.5 | 6.7 | 1093.1 | 9.7 | 1431.2 |
| S0022 | SR2\_20251126T092753 | Libya 4 | 2025-11-26T09:27:53Z | 8 | 0.0996 | 50.79 | 166.1 | 11.6 | 286.6 | 1.08 | 732.9 | 11.7 | 1008.2 | 15.3 | 1288.7 |
| S0023 | SR2\_20251128T104336 | Algeria 5 | 2025-11-28T10:43:36Z | 8 | 0.1027 | 54.07 | 164.0 | 14.0 | 100.7 | 1.23 | 677.6 | 8.2 | 917.5 | 11.1 | 1137.4 |
| S0024 | SR2\_20251130T101256 | Algeria 3 | 2025-11-30T10:12:56Z | 8 | 0.1045 | 54.34 | 161.3 | 10.0 | 281.9 | 1.7 | 688.4 | 11.5 | 950.5 | 15.4 | 1183.8 |
| S0025 | SR2\_20251203T100106 | Libya 1 | 2025-12-03T10:01:06Z | 8 | 0.1046 | 48.48 | 162.8 | 9.0 | 99.1 | 0.78 | 751.0 | 7.3 | 1088.3 | 10.0 | 1443.8 |
| S0026 | SR2\_20251205T113437 | Mauritania 2 | 2025-12-05T11:34:37Z | 8 | 0.0963 | 45.04 | 163.2 | 11.0 | 280.2 | 1.34 | 707.6 | 8.0 | 1017.1 | 12.7 | 1323.7 |
| S0027 | SR2\_20251205T113619 | Mauritania 1 | 2025-12-05T11:36:19Z | 8 | 0.1024 | 43.68 | 162.6 | 18.5 | 105.5 | 0.82 | 782.8 | 9.2 | 1106.4 | 13.5 | 1427.3 |
| S0028 | SR2\_20251208T104318 | Algeria 5 | 2025-12-08T10:43:18Z | 12 | 0.103 | 55.66 | 163.3 | 9.9 | 277.1 | 0.95 | 958.3 | 12.7 | 1297.9 | 17.1 | 1613.0 |
| S0029 | SR2\_20251210T102004 | Algeria 3 | 2025-12-10T10:20:04Z | 8 | 0.1034 | 55.32 | 162.5 | 6.5 | 280.2 | 0.89 | 671.6 | 7.6 | 927.4 | 11.2 | 1163.5 |
| S0030 | SR2\_20251213T100247 | Libya 1 | 2025-12-13T10:02:47Z | 8 | 0.1045 | 49.63 | 162.4 | 7.5 | 101.6 | 1.25 | 747.1 | 10.0 | 1078.3 | 15.5 | 1415.2 |
| S0031 | SR2\_20251215T092347 | Libya 4 | 2025-12-15T09:23:47Z | 8 | 0.0981 | 53.68 | 163.5 | 23.1 | 94.6 | 1.28 | 691.3 | 10.2 | 960.6 | 14.8 | 1211.0 |
| S0032 | SR2\_20251215T111820 | Mauritania 2 | 2025-12-15T11:18:20Z | 8 | 0.0979 | 47.5 | 157.4 | 9.0 | 285.6 | 0.94 | 690.5 | 11.2 | 979.6 | 16.3 | 1284.5 |
| S0033 | SR2\_20251215T113004 | Mauritania 1 | 2025-12-15T11:30:04Z | 8 | 0.1039 | 45.32 | 159.7 | 15.0 | 100.4 | 0.98 | 778.8 | 11.1 | 1102.3 | 14.8 | 1420.7 |
| S0034 | SR2\_20251218T104235 | Algeria 5 | 2025-12-18T10:42:35Z | 8 | 0.1002 | 56.61 | 162.0 | 11.2 | 99.0 | 1.29 | 627.5 | 9.8 | 845.1 | 13.3 | 1057.8 |
| S0035 | SR2\_20251221T101326 | Algeria 3 | 2025-12-21T10:13:26Z | 8 | 0.0998 | 56.62 | 159.6 | 14.5 | 278.4 | 1.4 | 635.7 | 8.2 | 868.5 | 11.5 | 1084.1 |
| S0036 | SR2\_20251223T095832 | Libya 1 | 2025-12-23T09:58:32Z | 8 | 0.1028 | 50.55 | 159.9 | 11.7 | 284.6 | 1.33 | 710.2 | 8.4 | 1024.2 | 11.4 | 1351.7 |
| S0037 | SR2\_20251225T111631 | Mauritania 2 | 2025-12-25T11:16:31Z | 8 | 0.1024 | 48.21 | 155.5 | 8.9 | 268.5 | 0.87 | 707.1 | 8.3 | 1013.8 | 13.4 | 1324.6 |
| S0038 | SR2\_20251225T112514 | Mauritania 1 | 2025-12-25T11:25:14Z | 8 | 0.1016 | 46.25 | 156.8 | 15.6 | 103.0 | 0.99 | 753.4 | 7.4 | 1072.4 | 12.1 | 1370.7 |
| S0039 | SR2\_20251226T092918 | Libya 4 | 2025-12-26T09:29:18Z | 8 | 0.0955 | 53.73 | 163.5 | 23.4 | 285.0 | 0.63 | 644.4 | 6.2 | 900.8 | 9.1 | 1133.0 |
| S0040 | SR2\_20251228T103557 | Algeria 5 | 2025-12-28T10:35:57Z | 8 | 0.1009 | 57.31 | 159.0 | 13.4 | 282.3 | 0.67 | 611.2 | 9.2 | 826.9 | 12.9 | 1031.9 |
| S0041 | SR2\_20251230T101103 | Algeria 3 | 2025-12-30T10:11:03Z | 8 | 0.0987 | 56.87 | 157.7 | 18.6 | 99.5 | 2.0 | 628.7 | 6.0 | 860.2 | 8.8 | 1080.1 |
| S0042 | SR2\_20260101T100843 | Libya 1 | 2026-01-01T10:08:43Z | 8 | 0.1031 | 49.69 | 161.4 | 21.0 | 284.7 | 0.97 | 711.7 | 10.3 | 1025.2 | 16.2 | 1351.6 |
| S0043 | SR2\_20260103T112236 | Mauritania 2 | 2026-01-03T11:22:36Z | 8 | 0.1016 | 47.51 | 155.7 | 20.9 | 274.1 | 0.86 | 689.9 | 9.4 | 994.6 | 14.9 | 1284.8 |
| S0044 | SR2\_20260105T093442 | Libya 4 | 2026-01-05T09:34:42Z | 8 | 0.0958 | 52.96 | 163.4 | 9.1 | 279.6 | 0.58 | 931.4 | 95.8 | 1166.7 | 124.1 | 1349.9 |
| S0045 | SR2\_20260107T104546 | Algeria 5 | 2026-01-07T10:45:46Z | 8 | 0.0995 | 56.05 | 160.0 | 7.1 | 109.6 | 1.3 | 625.9 | 6.7 | 855.6 | 8.4 | 1056.7 |
| S0046 | SR2\_20260109T101425 | Algeria 3 | 2026-01-09T10:14:25Z | 8 | 0.0949 | 55.97 | 156.9 | 8.5 | 100.2 | 0.7 | 630.6 | 6.4 | 860.5 | 9.9 | 1078.0 |
| S0047 | SR2\_20260112T094804 | Libya 1 | 2026-01-12T09:48:04Z | 8 | 0.0971 | 50.63 | 153.6 | 10.5 | 286.4 | 0.63 | 653.5 | 7.7 | 936.2 | 10.5 | 1251.8 |
| S0048 | SR2\_20260113T111814 | Mauritania 1 | 2026-01-13T11:18:14Z | 8 | 0.1043 | 46.11 | 151.2 | 17.4 | 286.5 | 0.96 | 746.8 | 10.9 | 1057.3 | 14.7 | 1366.0 |
| S0049 | SR2\_20260114T092048 | Libya 4 | 2026-01-14T09:20:48Z | 8 | 0.106 | 52.98 | 158.1 | 11.7 | 280.1 | 0.84 | 727.8 | 10.4 | 1023.2 | 14.1 | 1283.3 |
| S0050 | SR2\_20260114T111627 | Mauritania 2 | 2026-01-14T11:16:27Z | 8 | 0.1015 | 47.24 | 151.7 | 6.4 | 285.7 | 0.74 | 702.4 | 8.0 | 1005.7 | 11.7 | 1313.7 |
| S0051 | SR2\_20260119T102003 | Algeria 3 | 2026-01-19T10:20:03Z | 8 | 0.1003 | 54.14 | 156.7 | 23.5 | 101.2 | 1.6 | 668.7 | 6.9 | 915.4 | 9.1 | 1152.6 |
| S0052 | SR2\_20260122T100326 | Libya 1 | 2026-01-22T10:03:26Z | 8 | 0.1039 | 47.65 | 155.9 | 16.3 | 99.4 | 0.43 | 751.2 | 9.5 | 1105.4 | 13.2 | 1461.4 |
| S0053 | SR2\_20260124T112856 | Mauritania 1 | 2026-01-24T11:28:56Z | 8 | 0.1024 | 43.28 | 151.8 | 6.5 | 287.2 | 0.88 | 765.6 | 9.3 | 1081.4 | 13.9 | 1398.6 |
| S0054 | SR2\_20260125T090705 | Libya 4 | 2026-01-25T09:07:05Z | 8 | 0.0994 | 52.38 | 152.3 | 18.3 | 287.4 | 0.9 | 672.5 | 6.7 | 939.4 | 9.1 | 1196.8 |
| S0055 | SR2\_20260125T110638 | Mauritania 2 | 2026-01-25T11:06:38Z | 8 | 0.0962 | 46.78 | 146.5 | 21.3 | 279.5 | 1.12 | 673.6 | 5.8 | 964.5 | 9.2 | 1263.5 |
| S0056 | SR2\_20260129T104005 | Algeria 3 | 2026-01-29T10:40:05Z | 8 | 0.1026 | 50.47 | 160.6 | 23.4 | 111.8 | 0.74 | 729.7 | 8.9 | 1017.4 | 13.3 | 1265.6 |
| S0057 | SR2\_20260131T101250 | Libya 1 | 2026-01-31T10:12:50Z | 8 | 0.0971 | 44.84 | 157.0 | 22.4 | 277.1 | 1.09 | 716.3 | 7.0 | 1033.6 | 11.0 | 1365.1 |
| S0058 | SR2\_20260204T091200 | Libya 4 | 2026-02-04T09:12:00Z | 12 | 0.0978 | 49.56 | 151.7 | 22.0 | 283.1 | 1.16 | 1043.5 | 10.0 | 1482.3 | 15.1 | 1881.9 |
| S0059 | SR2\_20260204T111951 | Mauritania 1 | 2026-02-04T11:19:51Z | 8 | 0.0981 | 42.03 | 146.2 | 17.8 | 102.4 | 0.93 | 758.7 | 9.6 | 1078.6 | 14.1 | 1394.9 |

… (115 more rows and more columns in the original file)

## pics\_site\_data.xlsx

[Open the file](inputs/pics_site_data.xlsx) · Excel workbook, 63 KB

**Sheet: sites**

| site | lat | lon | roi |
|---|---|---|---|
| Libya 4 | 28.55 | 23.39 | 20 x 20 km |
| Libya 1 | 24.42 | 13.35 | 20 x 20 km |
| Algeria 3 | 30.32 | 7.66 | 20 x 20 km |
| Algeria 5 | 31.02 | 2.23 | 20 x 20 km |
| Mauritania 1 | 19.4 | -9.3 | 20 x 20 km |
| Mauritania 2 | 20.85 | -8.78 | 20 x 20 km |

**Sheet: toa\_profiles**

| wavelength\_nm | Libya 4 \| 0.5 cm | Libya 4 \| 1 cm | Libya 4 \| 2 cm | Libya 4 \| 4 cm | Libya 1 \| 0.5 cm | Libya 1 \| 1 cm | Libya 1 \| 2 cm | Libya 1 \| 4 cm | Algeria 3 \| 0.5 cm | Algeria 3 \| 1 cm | Algeria 3 \| 2 cm | Algeria 3 \| 4 cm | Algeria 5 \| 0.5 cm | Algeria 5 \| 1 cm | Algeria 5 \| 2 cm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 420 | 0.1935 | 0.1935 | 0.1935 | 0.1935 | 0.1841 | 0.1841 | 0.1841 | 0.1841 | 0.1935 | 0.1935 | 0.1935 | 0.1935 | 0.1888 | 0.1888 | 0.1888 |
| 421 | 0.1938 | 0.1938 | 0.1938 | 0.1938 | 0.1844 | 0.1844 | 0.1844 | 0.1844 | 0.1938 | 0.1938 | 0.1938 | 0.1938 | 0.1891 | 0.1891 | 0.1891 |
| 422 | 0.1941 | 0.1941 | 0.1941 | 0.1941 | 0.1846 | 0.1846 | 0.1846 | 0.1846 | 0.1941 | 0.1941 | 0.1941 | 0.1941 | 0.1894 | 0.1894 | 0.1894 |
| 423 | 0.1944 | 0.1944 | 0.1944 | 0.1944 | 0.1849 | 0.1849 | 0.1849 | 0.1849 | 0.1944 | 0.1944 | 0.1944 | 0.1944 | 0.1897 | 0.1897 | 0.1897 |
| 424 | 0.1947 | 0.1947 | 0.1947 | 0.1947 | 0.1852 | 0.1852 | 0.1852 | 0.1852 | 0.1947 | 0.1947 | 0.1947 | 0.1947 | 0.19 | 0.19 | 0.19 |
| 425 | 0.195 | 0.195 | 0.195 | 0.195 | 0.1855 | 0.1855 | 0.1855 | 0.1855 | 0.195 | 0.195 | 0.195 | 0.195 | 0.1903 | 0.1903 | 0.1903 |
| 426 | 0.1953 | 0.1953 | 0.1953 | 0.1953 | 0.1858 | 0.1858 | 0.1858 | 0.1858 | 0.1953 | 0.1953 | 0.1953 | 0.1953 | 0.1906 | 0.1906 | 0.1906 |
| 427 | 0.1956 | 0.1956 | 0.1956 | 0.1956 | 0.1861 | 0.1861 | 0.1861 | 0.1861 | 0.1957 | 0.1957 | 0.1957 | 0.1957 | 0.1909 | 0.1909 | 0.1909 |
| 428 | 0.196 | 0.196 | 0.196 | 0.196 | 0.1864 | 0.1864 | 0.1864 | 0.1864 | 0.196 | 0.196 | 0.196 | 0.196 | 0.1913 | 0.1913 | 0.1913 |
| 429 | 0.1963 | 0.1963 | 0.1963 | 0.1963 | 0.1868 | 0.1868 | 0.1868 | 0.1868 | 0.1963 | 0.1963 | 0.1963 | 0.1963 | 0.1916 | 0.1916 | 0.1916 |
| 430 | 0.1967 | 0.1967 | 0.1967 | 0.1967 | 0.1871 | 0.1871 | 0.1871 | 0.1871 | 0.1967 | 0.1967 | 0.1967 | 0.1967 | 0.192 | 0.192 | 0.192 |
| 431 | 0.197 | 0.197 | 0.197 | 0.197 | 0.1874 | 0.1874 | 0.1874 | 0.1874 | 0.1971 | 0.1971 | 0.1971 | 0.1971 | 0.1923 | 0.1923 | 0.1923 |
| 432 | 0.1974 | 0.1974 | 0.1974 | 0.1974 | 0.1878 | 0.1878 | 0.1878 | 0.1878 | 0.1974 | 0.1974 | 0.1974 | 0.1974 | 0.1927 | 0.1927 | 0.1927 |
| 433 | 0.1978 | 0.1978 | 0.1978 | 0.1978 | 0.1882 | 0.1882 | 0.1882 | 0.1882 | 0.1978 | 0.1978 | 0.1978 | 0.1978 | 0.193 | 0.193 | 0.193 |
| 434 | 0.1982 | 0.1982 | 0.1982 | 0.1982 | 0.1885 | 0.1885 | 0.1885 | 0.1885 | 0.1982 | 0.1982 | 0.1982 | 0.1982 | 0.1934 | 0.1934 | 0.1934 |
| 435 | 0.1986 | 0.1986 | 0.1986 | 0.1986 | 0.1889 | 0.1889 | 0.1889 | 0.1889 | 0.1986 | 0.1986 | 0.1986 | 0.1986 | 0.1938 | 0.1938 | 0.1938 |
| 436 | 0.1989 | 0.1989 | 0.1989 | 0.1989 | 0.1893 | 0.1893 | 0.1893 | 0.1893 | 0.199 | 0.199 | 0.199 | 0.199 | 0.1942 | 0.1942 | 0.1942 |
| 437 | 0.1993 | 0.1993 | 0.1993 | 0.1993 | 0.1897 | 0.1897 | 0.1897 | 0.1897 | 0.1994 | 0.1994 | 0.1994 | 0.1994 | 0.1946 | 0.1946 | 0.1946 |
| 438 | 0.1998 | 0.1998 | 0.1998 | 0.1998 | 0.19 | 0.19 | 0.19 | 0.19 | 0.1998 | 0.1998 | 0.1998 | 0.1998 | 0.195 | 0.195 | 0.195 |
| 439 | 0.2002 | 0.2002 | 0.2002 | 0.2002 | 0.1904 | 0.1904 | 0.1904 | 0.1904 | 0.2002 | 0.2002 | 0.2002 | 0.2002 | 0.1954 | 0.1954 | 0.1954 |
| 440 | 0.2006 | 0.2006 | 0.2006 | 0.2006 | 0.1908 | 0.1908 | 0.1908 | 0.1908 | 0.2006 | 0.2006 | 0.2006 | 0.2006 | 0.1958 | 0.1958 | 0.1958 |
| 441 | 0.201 | 0.201 | 0.201 | 0.201 | 0.1912 | 0.1912 | 0.1912 | 0.1912 | 0.2011 | 0.2011 | 0.2011 | 0.2011 | 0.1962 | 0.1962 | 0.1962 |
| 442 | 0.2014 | 0.2014 | 0.2014 | 0.2014 | 0.1916 | 0.1916 | 0.1916 | 0.1916 | 0.2015 | 0.2015 | 0.2015 | 0.2015 | 0.1966 | 0.1966 | 0.1966 |
| 443 | 0.2019 | 0.2019 | 0.2019 | 0.2019 | 0.192 | 0.192 | 0.192 | 0.192 | 0.2019 | 0.2019 | 0.2019 | 0.2019 | 0.197 | 0.197 | 0.197 |
| 444 | 0.2023 | 0.2023 | 0.2023 | 0.2023 | 0.1925 | 0.1925 | 0.1925 | 0.1925 | 0.2023 | 0.2023 | 0.2023 | 0.2023 | 0.1974 | 0.1974 | 0.1974 |
| 445 | 0.2028 | 0.2028 | 0.2028 | 0.2028 | 0.1929 | 0.1929 | 0.1929 | 0.1929 | 0.2028 | 0.2028 | 0.2028 | 0.2028 | 0.1979 | 0.1979 | 0.1979 |
| 446 | 0.2032 | 0.2032 | 0.2032 | 0.2032 | 0.1933 | 0.1933 | 0.1933 | 0.1933 | 0.2032 | 0.2032 | 0.2032 | 0.2032 | 0.1983 | 0.1983 | 0.1983 |
| 447 | 0.2036 | 0.2036 | 0.2036 | 0.2036 | 0.1937 | 0.1937 | 0.1937 | 0.1937 | 0.2037 | 0.2037 | 0.2037 | 0.2037 | 0.1987 | 0.1987 | 0.1987 |
| 448 | 0.2041 | 0.2041 | 0.2041 | 0.2041 | 0.1941 | 0.1941 | 0.1941 | 0.1941 | 0.2041 | 0.2041 | 0.2041 | 0.2041 | 0.1991 | 0.1991 | 0.1991 |
| 449 | 0.2045 | 0.2045 | 0.2045 | 0.2045 | 0.1946 | 0.1946 | 0.1946 | 0.1946 | 0.2046 | 0.2046 | 0.2046 | 0.2046 | 0.1996 | 0.1996 | 0.1996 |
| 450 | 0.205 | 0.205 | 0.205 | 0.205 | 0.195 | 0.195 | 0.195 | 0.195 | 0.205 | 0.205 | 0.205 | 0.205 | 0.2 | 0.2 | 0.2 |
| 451 | 0.2055 | 0.2055 | 0.2055 | 0.2055 | 0.1955 | 0.1955 | 0.1955 | 0.1955 | 0.2055 | 0.2055 | 0.2055 | 0.2055 | 0.2004 | 0.2004 | 0.2004 |
| 452 | 0.206 | 0.206 | 0.206 | 0.206 | 0.1959 | 0.1959 | 0.1959 | 0.1959 | 0.206 | 0.206 | 0.206 | 0.206 | 0.2009 | 0.2009 | 0.2009 |
| 453 | 0.2066 | 0.2066 | 0.2066 | 0.2066 | 0.1965 | 0.1965 | 0.1965 | 0.1965 | 0.2065 | 0.2065 | 0.2065 | 0.2065 | 0.2015 | 0.2015 | 0.2015 |
| 454 | 0.2072 | 0.2072 | 0.2072 | 0.2072 | 0.197 | 0.197 | 0.197 | 0.197 | 0.2071 | 0.2071 | 0.2071 | 0.2071 | 0.202 | 0.202 | 0.202 |
| 455 | 0.2079 | 0.2079 | 0.2079 | 0.2079 | 0.1976 | 0.1976 | 0.1976 | 0.1976 | 0.2078 | 0.2078 | 0.2078 | 0.2078 | 0.2026 | 0.2026 | 0.2026 |
| 456 | 0.2086 | 0.2086 | 0.2086 | 0.2086 | 0.1983 | 0.1983 | 0.1983 | 0.1983 | 0.2084 | 0.2084 | 0.2084 | 0.2084 | 0.2032 | 0.2032 | 0.2032 |
| 457 | 0.2093 | 0.2093 | 0.2093 | 0.2093 | 0.1989 | 0.1989 | 0.1989 | 0.1989 | 0.2092 | 0.2092 | 0.2092 | 0.2092 | 0.2039 | 0.2039 | 0.2039 |
| 458 | 0.2101 | 0.2101 | 0.2101 | 0.2101 | 0.1996 | 0.1996 | 0.1996 | 0.1996 | 0.2099 | 0.2099 | 0.2099 | 0.2099 | 0.2046 | 0.2046 | 0.2046 |
| 459 | 0.2109 | 0.2109 | 0.2109 | 0.2109 | 0.2004 | 0.2004 | 0.2004 | 0.2004 | 0.2107 | 0.2107 | 0.2107 | 0.2107 | 0.2053 | 0.2053 | 0.2053 |
| 460 | 0.2117 | 0.2117 | 0.2117 | 0.2117 | 0.2011 | 0.2011 | 0.2011 | 0.2011 | 0.2115 | 0.2115 | 0.2115 | 0.2115 | 0.2061 | 0.2061 | 0.2061 |
| 461 | 0.2126 | 0.2126 | 0.2126 | 0.2126 | 0.2019 | 0.2019 | 0.2019 | 0.2019 | 0.2123 | 0.2123 | 0.2123 | 0.2123 | 0.2068 | 0.2068 | 0.2068 |
| 462 | 0.2135 | 0.2135 | 0.2135 | 0.2135 | 0.2028 | 0.2028 | 0.2028 | 0.2028 | 0.2132 | 0.2132 | 0.2132 | 0.2132 | 0.2076 | 0.2076 | 0.2076 |
| 463 | 0.2144 | 0.2144 | 0.2144 | 0.2144 | 0.2036 | 0.2036 | 0.2036 | 0.2036 | 0.2141 | 0.2141 | 0.2141 | 0.2141 | 0.2084 | 0.2084 | 0.2084 |
| 464 | 0.2154 | 0.2154 | 0.2154 | 0.2154 | 0.2045 | 0.2045 | 0.2045 | 0.2045 | 0.215 | 0.215 | 0.215 | 0.215 | 0.2093 | 0.2093 | 0.2093 |
| 465 | 0.2164 | 0.2164 | 0.2164 | 0.2164 | 0.2054 | 0.2054 | 0.2054 | 0.2054 | 0.2159 | 0.2159 | 0.2159 | 0.2159 | 0.2102 | 0.2102 | 0.2102 |
| 466 | 0.2174 | 0.2174 | 0.2174 | 0.2174 | 0.2063 | 0.2063 | 0.2063 | 0.2063 | 0.2169 | 0.2169 | 0.2169 | 0.2169 | 0.211 | 0.211 | 0.211 |
| 467 | 0.2185 | 0.2185 | 0.2185 | 0.2185 | 0.2072 | 0.2072 | 0.2072 | 0.2072 | 0.2179 | 0.2179 | 0.2179 | 0.2179 | 0.2119 | 0.2119 | 0.2119 |
| 468 | 0.2195 | 0.2195 | 0.2195 | 0.2195 | 0.2082 | 0.2082 | 0.2082 | 0.2082 | 0.2189 | 0.2189 | 0.2189 | 0.2189 | 0.2129 | 0.2129 | 0.2129 |
| 469 | 0.2206 | 0.2206 | 0.2206 | 0.2206 | 0.2092 | 0.2092 | 0.2092 | 0.2092 | 0.2199 | 0.2199 | 0.2199 | 0.2199 | 0.2138 | 0.2138 | 0.2138 |
| 470 | 0.2217 | 0.2217 | 0.2217 | 0.2217 | 0.2102 | 0.2102 | 0.2102 | 0.2102 | 0.221 | 0.221 | 0.221 | 0.221 | 0.2147 | 0.2147 | 0.2147 |
| 471 | 0.2228 | 0.2228 | 0.2228 | 0.2228 | 0.2112 | 0.2112 | 0.2112 | 0.2112 | 0.222 | 0.222 | 0.222 | 0.222 | 0.2157 | 0.2157 | 0.2157 |
| 472 | 0.2239 | 0.2239 | 0.2239 | 0.2239 | 0.2122 | 0.2122 | 0.2122 | 0.2122 | 0.2231 | 0.2231 | 0.2231 | 0.2231 | 0.2167 | 0.2167 | 0.2167 |
| 473 | 0.2251 | 0.2251 | 0.2251 | 0.2251 | 0.2132 | 0.2132 | 0.2132 | 0.2132 | 0.2242 | 0.2242 | 0.2242 | 0.2242 | 0.2177 | 0.2177 | 0.2177 |
| 474 | 0.2262 | 0.2262 | 0.2262 | 0.2262 | 0.2143 | 0.2143 | 0.2143 | 0.2143 | 0.2253 | 0.2253 | 0.2253 | 0.2253 | 0.2187 | 0.2187 | 0.2187 |
| 475 | 0.2274 | 0.2274 | 0.2274 | 0.2274 | 0.2154 | 0.2154 | 0.2154 | 0.2154 | 0.2263 | 0.2263 | 0.2263 | 0.2263 | 0.2197 | 0.2197 | 0.2197 |
| 476 | 0.2286 | 0.2286 | 0.2286 | 0.2286 | 0.2165 | 0.2165 | 0.2165 | 0.2165 | 0.2275 | 0.2275 | 0.2275 | 0.2275 | 0.2207 | 0.2207 | 0.2207 |
| 477 | 0.2298 | 0.2298 | 0.2298 | 0.2298 | 0.2175 | 0.2175 | 0.2175 | 0.2175 | 0.2286 | 0.2286 | 0.2286 | 0.2286 | 0.2217 | 0.2217 | 0.2217 |
| 478 | 0.2309 | 0.2309 | 0.2309 | 0.2309 | 0.2186 | 0.2186 | 0.2186 | 0.2186 | 0.2297 | 0.2297 | 0.2297 | 0.2297 | 0.2227 | 0.2227 | 0.2227 |

… (482 more rows and more columns in the original file)

**Sheet: brdf\_weights**

| site | modis\_band | centre\_nm | f\_iso | f\_vol | f\_geo |
|---|---|---|---|---|---|
| Libya 4 | b3 | 470 | 0.2092 | 0.0281 | 0.0041 |
| Libya 4 | b4 | 555 | 0.3236 | 0.0405 | 0.007 |
| Libya 4 | b1 | 645 | 0.4483 | 0.0521 | 0.0106 |
| Libya 4 | b2 | 858 | 0.5763 | 0.0629 | 0.0142 |
| Libya 1 | b3 | 470 | 0.1986 | 0.0326 | 0.0046 |
| Libya 1 | b4 | 555 | 0.3182 | 0.0488 | 0.0082 |
| Libya 1 | b1 | 645 | 0.4622 | 0.0658 | 0.013 |
| Libya 1 | b2 | 858 | 0.5967 | 0.0797 | 0.0174 |
| Algeria 3 | b3 | 470 | 0.2083 | 0.0328 | 0.0043 |
| Algeria 3 | b4 | 555 | 0.3171 | 0.0465 | 0.0072 |
| Algeria 3 | b1 | 645 | 0.4338 | 0.0591 | 0.0108 |
| Algeria 3 | b2 | 858 | 0.5499 | 0.0703 | 0.0143 |
| Algeria 5 | b3 | 470 | 0.2023 | 0.0322 | 0.0038 |
| Algeria 5 | b4 | 555 | 0.3046 | 0.0452 | 0.0063 |
| Algeria 5 | b1 | 645 | 0.4123 | 0.0568 | 0.0092 |
| Algeria 5 | b2 | 858 | 0.5287 | 0.0684 | 0.0123 |
| Mauritania 1 | b3 | 470 | 0.1916 | 0.026 | 0.0035 |
| Mauritania 1 | b4 | 555 | 0.2992 | 0.0379 | 0.006 |
| Mauritania 1 | b1 | 645 | 0.4186 | 0.0493 | 0.0092 |
| Mauritania 1 | b2 | 858 | 0.5465 | 0.0603 | 0.0125 |
| Mauritania 2 | b3 | 470 | 0.1902 | 0.031 | 0.0038 |
| Mauritania 2 | b4 | 555 | 0.3009 | 0.0457 | 0.0066 |
| Mauritania 2 | b1 | 645 | 0.4282 | 0.0604 | 0.0102 |
| Mauritania 2 | b2 | 858 | 0.5567 | 0.0737 | 0.0138 |

## spectral\_response.xlsx

[Open the file](inputs/spectral_response.xlsx) · Excel workbook, 52 KB

**Sheet: SR-2**

| wavelength\_nm | B | G | R | RE | N |
|---|---|---|---|---|---|
| 420 | 0 | 0 | 0 | 0 | 0 |
| 421 | 0 | 0 | 0 | 0 | 0 |
| 422 | 0 | 0 | 0 | 0 | 0 |
| 423 | 0 | 0 | 0 | 0 | 0 |
| 424 | 0 | 0 | 0 | 0 | 0 |
| 425 | 0 | 0 | 0 | 0 | 0 |
| 426 | 0 | 0 | 0 | 0 | 0 |
| 427 | 0 | 0 | 0 | 0 | 0 |
| 428 | 0 | 0 | 0 | 0 | 0 |
| 429 | 0 | 0 | 0 | 0 | 0 |
| 430 | 0 | 0 | 0 | 0 | 0 |
| 431 | 0 | 0 | 0 | 0 | 0 |
| 432 | 0 | 0 | 0 | 0 | 0 |
| 433 | 0 | 0 | 0 | 0 | 0 |
| 434 | 0 | 0 | 0 | 0 | 0 |
| 435 | 0.0001 | 0 | 0 | 0 | 0 |
| 436 | 0.0002 | 0 | 0 | 0 | 0 |
| 437 | 0.0003 | 0 | 0 | 0 | 0 |
| 438 | 0.0005 | 0 | 0 | 0 | 0 |
| 439 | 0.0008 | 0 | 0 | 0 | 0 |
| 440 | 0.0013 | 0 | 0 | 0 | 0 |
| 441 | 0.0022 | 0 | 0 | 0 | 0 |
| 442 | 0.0036 | 0 | 0 | 0 | 0 |
| 443 | 0.0059 | 0 | 0 | 0 | 0 |
| 444 | 0.0097 | 0 | 0 | 0 | 0 |
| 445 | 0.0159 | 0 | 0 | 0 | 0 |
| 446 | 0.0259 | 0 | 0 | 0 | 0 |
| 447 | 0.0419 | 0 | 0 | 0 | 0 |
| 448 | 0.0673 | 0 | 0 | 0 | 0 |
| 449 | 0.1062 | 0 | 0 | 0 | 0 |
| 450 | 0.1633 | 0 | 0 | 0 | 0 |
| 451 | 0.2421 | 0 | 0 | 0 | 0 |
| 452 | 0.3421 | 0 | 0 | 0 | 0 |
| 453 | 0.456 | 0 | 0 | 0 | 0 |
| 454 | 0.5714 | 0 | 0 | 0 | 0 |
| 455 | 0.6753 | 0 | 0 | 0 | 0 |
| 456 | 0.7595 | 0 | 0 | 0 | 0 |
| 457 | 0.8222 | 0 | 0 | 0 | 0 |
| 458 | 0.866 | 0 | 0 | 0 | 0 |
| 459 | 0.8952 | 0 | 0 | 0 | 0 |
| 460 | 0.9137 | 0 | 0 | 0 | 0 |
| 461 | 0.9249 | 0 | 0 | 0 | 0 |
| 462 | 0.9309 | 0 | 0 | 0 | 0 |
| 463 | 0.9335 | 0 | 0 | 0 | 0 |
| 464 | 0.9338 | 0 | 0 | 0 | 0 |
| 465 | 0.9326 | 0 | 0 | 0 | 0 |
| 466 | 0.9305 | 0 | 0 | 0 | 0 |
| 467 | 0.9279 | 0 | 0 | 0 | 0 |
| 468 | 0.9254 | 0 | 0 | 0 | 0 |
| 469 | 0.9231 | 0 | 0 | 0 | 0 |
| 470 | 0.9215 | 0 | 0 | 0 | 0 |
| 471 | 0.9206 | 0 | 0 | 0 | 0 |
| 472 | 0.9207 | 0 | 0 | 0 | 0 |
| 473 | 0.9219 | 0 | 0 | 0 | 0 |
| 474 | 0.9241 | 0 | 0 | 0 | 0 |
| 475 | 0.9274 | 0 | 0 | 0 | 0 |
| 476 | 0.9316 | 0 | 0 | 0 | 0 |
| 477 | 0.9366 | 0 | 0 | 0 | 0 |
| 478 | 0.9421 | 0 | 0 | 0 | 0 |

… (482 more rows in the original file)

**Sheet: OLI-2**

| wavelength\_nm | B2 | B3 | B4 | B5 |
|---|---|---|---|---|
| 420 | 0 | 0 | 0 | 0 |
| 421 | 0 | 0 | 0 | 0 |
| 422 | 0 | 0 | 0 | 0 |
| 423 | 0 | 0 | 0 | 0 |
| 424 | 0 | 0 | 0 | 0 |
| 425 | 0 | 0 | 0 | 0 |
| 426 | 0 | 0 | 0 | 0 |
| 427 | 0 | 0 | 0 | 0 |
| 428 | 0 | 0 | 0 | 0 |
| 429 | 0 | 0 | 0 | 0 |
| 430 | 0 | 0 | 0 | 0 |
| 431 | 0 | 0 | 0 | 0 |
| 432 | 0 | 0 | 0 | 0 |
| 433 | 0 | 0 | 0 | 0 |
| 434 | 0 | 0 | 0 | 0 |
| 435 | 0 | 0 | 0 | 0 |
| 436 | 0 | 0 | 0 | 0 |
| 437 | 0 | 0 | 0 | 0 |
| 438 | 0 | 0 | 0 | 0 |
| 439 | 0.0002 | 0 | 0 | 0 |
| 440 | 0.0003 | 0 | 0 | 0 |
| 441 | 0.0006 | 0 | 0 | 0 |
| 442 | 0.0011 | 0 | 0 | 0 |
| 443 | 0.0022 | 0 | 0 | 0 |
| 444 | 0.0043 | 0 | 0 | 0 |
| 445 | 0.0083 | 0 | 0 | 0 |
| 446 | 0.0161 | 0 | 0 | 0 |
| 447 | 0.0309 | 0 | 0 | 0 |
| 448 | 0.0585 | 0 | 0 | 0 |
| 449 | 0.1078 | 0 | 0 | 0 |
| 450 | 0.1897 | 0 | 0 | 0 |
| 451 | 0.3105 | 0 | 0 | 0 |
| 452 | 0.4608 | 0 | 0 | 0 |
| 453 | 0.6131 | 0 | 0 | 0 |
| 454 | 0.739 | 0 | 0 | 0 |
| 455 | 0.8271 | 0 | 0 | 0 |
| 456 | 0.8821 | 0 | 0 | 0 |
| 457 | 0.914 | 0 | 0 | 0 |
| 458 | 0.9315 | 0 | 0 | 0 |
| 459 | 0.9403 | 0 | 0 | 0 |
| 460 | 0.9439 | 0 | 0 | 0 |
| 461 | 0.9444 | 0 | 0 | 0 |
| 462 | 0.9428 | 0 | 0 | 0 |
| 463 | 0.9401 | 0 | 0 | 0 |
| 464 | 0.9367 | 0 | 0 | 0 |
| 465 | 0.9331 | 0 | 0 | 0 |
| 466 | 0.9299 | 0 | 0 | 0 |
| 467 | 0.9272 | 0 | 0 | 0 |
| 468 | 0.9255 | 0 | 0 | 0 |
| 469 | 0.9248 | 0 | 0 | 0 |
| 470 | 0.9255 | 0 | 0 | 0 |
| 471 | 0.9274 | 0 | 0 | 0 |
| 472 | 0.9306 | 0 | 0 | 0 |
| 473 | 0.9349 | 0 | 0 | 0 |
| 474 | 0.9402 | 0 | 0 | 0 |
| 475 | 0.9461 | 0 | 0 | 0 |
| 476 | 0.9524 | 0 | 0 | 0 |
| 477 | 0.9586 | 0 | 0 | 0 |
| 478 | 0.9645 | 0 | 0 | 0 |

… (482 more rows in the original file)

**Sheet: MSI\_S2B**

| wavelength\_nm | B2 | B3 | B4 | B5 | B8 | B8A |
|---|---|---|---|---|---|---|
| 420 | 0 | 0 | 0 | 0 | 0 | 0 |
| 421 | 0 | 0 | 0 | 0 | 0 | 0 |
| 422 | 0 | 0 | 0 | 0 | 0 | 0 |
| 423 | 0 | 0 | 0 | 0 | 0 | 0 |
| 424 | 0 | 0 | 0 | 0 | 0 | 0 |
| 425 | 0 | 0 | 0 | 0 | 0 | 0 |
| 426 | 0 | 0 | 0 | 0 | 0 | 0 |
| 427 | 0 | 0 | 0 | 0 | 0 | 0 |
| 428 | 0 | 0 | 0 | 0 | 0 | 0 |
| 429 | 0 | 0 | 0 | 0 | 0 | 0 |
| 430 | 0 | 0 | 0 | 0 | 0 | 0 |
| 431 | 0 | 0 | 0 | 0 | 0 | 0 |
| 432 | 0 | 0 | 0 | 0 | 0 | 0 |
| 433 | 0 | 0 | 0 | 0 | 0 | 0 |
| 434 | 0 | 0 | 0 | 0 | 0 | 0 |
| 435 | 0 | 0 | 0 | 0 | 0 | 0 |
| 436 | 0 | 0 | 0 | 0 | 0 | 0 |
| 437 | 0 | 0 | 0 | 0 | 0 | 0 |
| 438 | 0 | 0 | 0 | 0 | 0 | 0 |
| 439 | 0 | 0 | 0 | 0 | 0 | 0 |
| 440 | 0 | 0 | 0 | 0 | 0 | 0 |
| 441 | 0.0001 | 0 | 0 | 0 | 0 | 0 |
| 442 | 0.0002 | 0 | 0 | 0 | 0 | 0 |
| 443 | 0.0003 | 0 | 0 | 0 | 0 | 0 |
| 444 | 0.0005 | 0 | 0 | 0 | 0 | 0 |
| 445 | 0.0008 | 0 | 0 | 0 | 0 | 0 |
| 446 | 0.0013 | 0 | 0 | 0 | 0 | 0 |
| 447 | 0.0022 | 0 | 0 | 0 | 0 | 0 |
| 448 | 0.0036 | 0 | 0 | 0 | 0 | 0 |
| 449 | 0.0058 | 0 | 0 | 0 | 0 | 0 |
| 450 | 0.0095 | 0 | 0 | 0 | 0 | 0 |
| 451 | 0.0156 | 0 | 0 | 0 | 0 | 0 |
| 452 | 0.0254 | 0 | 0 | 0 | 0 | 0 |
| 453 | 0.0412 | 0 | 0 | 0 | 0 | 0 |
| 454 | 0.0661 | 0 | 0 | 0 | 0 | 0 |
| 455 | 0.1044 | 0 | 0 | 0 | 0 | 0 |
| 456 | 0.1609 | 0 | 0 | 0 | 0 | 0 |
| 457 | 0.239 | 0 | 0 | 0 | 0 | 0 |
| 458 | 0.3385 | 0 | 0 | 0 | 0 | 0 |
| 459 | 0.4524 | 0 | 0 | 0 | 0 | 0 |
| 460 | 0.5683 | 0 | 0 | 0 | 0 | 0 |
| 461 | 0.6732 | 0 | 0 | 0 | 0 | 0 |
| 462 | 0.7586 | 0 | 0 | 0 | 0 | 0 |
| 463 | 0.8225 | 0 | 0 | 0 | 0 | 0 |
| 464 | 0.8674 | 0 | 0 | 0 | 0 | 0 |
| 465 | 0.8971 | 0 | 0 | 0 | 0 | 0 |
| 466 | 0.9157 | 0 | 0 | 0 | 0 | 0 |
| 467 | 0.9264 | 0 | 0 | 0 | 0 | 0 |
| 468 | 0.9315 | 0 | 0 | 0 | 0 | 0 |
| 469 | 0.9327 | 0 | 0 | 0 | 0 | 0 |
| 470 | 0.9312 | 0 | 0 | 0 | 0 | 0 |
| 471 | 0.9279 | 0 | 0 | 0 | 0 | 0 |
| 472 | 0.9235 | 0 | 0 | 0 | 0 | 0 |
| 473 | 0.9188 | 0 | 0 | 0 | 0 | 0 |
| 474 | 0.9141 | 0 | 0 | 0 | 0 | 0 |
| 475 | 0.9099 | 0 | 0 | 0 | 0 | 0 |
| 476 | 0.9067 | 0 | 0 | 0 | 0 | 0 |
| 477 | 0.9047 | 0 | 0 | 0 | 0 | 0 |
| 478 | 0.9041 | 0 | 0 | 0 | 0 | 0 |

… (482 more rows in the original file)

**Sheet: solar\_E0**

| wavelength\_nm | E0\_W\_m-2\_um-1 |
|---|---|
| 420 | 1710 |
| 421 | 1703 |
| 422 | 1696 |
| 423 | 1689 |
| 424 | 1682 |
| 425 | 1675 |
| 426 | 1668 |
| 427 | 1661 |
| 428 | 1654 |
| 429 | 1647 |
| 430 | 1640 |
| 431 | 1659 |
| 432 | 1678 |
| 433 | 1697 |
| 434 | 1716 |
| 435 | 1735 |
| 436 | 1754 |
| 437 | 1773 |
| 438 | 1792 |
| 439 | 1811 |
| 440 | 1830 |
| 441 | 1853 |
| 442 | 1876 |
| 443 | 1899 |
| 444 | 1922 |
| 445 | 1945 |
| 446 | 1968 |
| 447 | 1991 |
| 448 | 2014 |
| 449 | 2037 |
| 450 | 2060 |
| 451 | 2059 |
| 452 | 2058 |
| 453 | 2057 |
| 454 | 2056 |
| 455 | 2055 |
| 456 | 2054 |
| 457 | 2053 |
| 458 | 2052 |
| 459 | 2051 |
| 460 | 2050 |
| 461 | 2046 |
| 462 | 2042 |
| 463 | 2038 |
| 464 | 2034 |
| 465 | 2030 |
| 466 | 2026 |
| 467 | 2022 |
| 468 | 2018 |
| 469 | 2014 |
| 470 | 2010 |
| 471 | 2013 |
| 472 | 2016 |
| 473 | 2019 |
| 474 | 2022 |
| 475 | 2025 |
| 476 | 2028 |
| 477 | 2031 |
| 478 | 2034 |

… (482 more rows in the original file)

## sr2\_cpf\_v1.2.json

[Open the file](inputs/sr2_cpf_v1.2.json) · JSON data, 1 KB

```
{
 "sensor": "SR-2",
 "cpf_version": "1.2",
 "issued": "2025-10-14",
 "author": "K. Hernandez",
 "esun_W_m2_um": {
  "B": 1966.5,
  "G": 1837.1,
  "R": 1539.5,
  "RE": 1366.9,
  "N": 1066.0
 },
 "epochs": [
  {
   "id": "E1",
   "start": "2025-10-15T00:00:00Z",
   "end": "2026-09-30T23:59:59Z",
   "basis": "prelaunch sphere + early orbit checkout",
   "bands": {
    "B": {
     "K0": 9.12,
     "K1_per_day": 0.0,
     "dark_bias": 61.8,
     "dark_rate": 4.31
    },
    "G": {
     "K0": 9.86,
     "K1_per_day": 0.0,
     "dark_bias": 58.9,
     "dark_rate": 4.48
    },
    "R": {
     "K0": 11.04,
     "K1_per_day": 0.0,
     "dark_bias": 63.4,
     "dark_rate": 4.52
    },
    "RE": {
     "K0": 12.37,
     "K1_per_day": 0.0,
     "dark_bias": 60.2,
     "dark_rate": 4.4
    },
    "N": {
     "K0": 8.215,
     "K1_per_day": 0.0,
     "dark_bias": 66.0,
     "dark_rate": 4.67
    }
   }
  }
 ]
}
```

## sr2\_ops\_log.xlsx

[Open the file](inputs/sr2_ops_log.xlsx) · Excel workbook, 17 KB

**Sheet: events**

| utc | subsystem | entry | op |
|---|---|---|---|
| 2025-10-15 00:00 | PAY | Commissioning closed. CPF v1.2 in force | TB |
| 2025-10-20 11:54 | ADCS | Momentum dump, 0.84 N m s | TB |
| 2025-10-22 14:15 | CDH | Recorder bank 2 scrubbed | TB |
| 2025-10-27 09:31 | PROP | Drag make-up burn, 27 s | JS |
| 2025-10-29 14:33 | PAY | Dark collect sequence nominal | TB |
| 2025-10-31 08:01 | ADCS | Momentum dump, 1.58 N m s | JS |
| 2025-11-04 22:30 | CDH | Recorder bank 6 scrubbed | JS |
| 2025-11-06 19:56 | TASK | Weekly tasking load 25W45 uplinked | TB |
| 2025-11-13 17:16 | PAY | Dark collect sequence nominal | KH |
| 2025-11-15 17:32 | EPS | Array offset trimmed, 1.1 deg | JS |
| 2025-11-20 05:48 | PROP | Drag make-up burn, 65 s | KH |
| 2025-11-25 04:59 | PAY | Dark collect sequence nominal | TB |
| 2025-11-30 08:55 | EPS | Array offset trimmed, 1.3 deg | JS |
| 2025-12-02 21:14 | ADCS | Star tracker B blinded 4 min, recovered | JS |
| 2025-12-05 09:28 | TASK | Weekly tasking load 25W49 uplinked | KH |
| 2025-12-08 20:40 | EPS | Array offset trimmed, 0.6 deg | TB |
| 2025-12-11 12:09 | COMM | Ground pass lost, station Punta Arenas. Data recovered next pass | JS |
| 2025-12-13 09:28 | CDH | Recorder bank 6 scrubbed | KH |
| 2025-12-16 11:06 | ADCS | Momentum dump, 0.82 N m s | JS |
| 2025-12-21 22:12 | ADCS | Momentum dump, 1.44 N m s | JS |
| 2025-12-23 11:18 | ADCS | Momentum dump, 0.35 N m s | TB |
| 2025-12-26 05:46 | ADCS | Momentum dump, 1.84 N m s | TB |
| 2025-12-31 11:57 | PROP | Drag make-up burn, 13 s | KH |
| 2026-01-05 07:23 | PROP | Drag make-up burn, 59 s | JS |
| 2026-01-09 01:15 | PAY | Dark collect sequence nominal | TB |
| 2026-01-11 06:49 | EPS | Array offset trimmed, 2.7 deg | TB |
| 2026-01-14 04:21 | EPS | Array offset trimmed, 1.8 deg | KH |
| 2026-01-17 21:17 | ADCS | Gyro bias update 1.87 | JS |
| 2026-01-22 01:33 | CDH | Clock drift corrected, 6 ms | KH |
| 2026-01-24 06:45 | EPS | Array offset trimmed, 1.7 deg | JS |
| 2026-01-26 16:42 | ADCS | Gyro bias update 1.23 | TB |
| 2026-01-30 23:31 | ADCS | Momentum dump, 1.76 N m s | JS |
| 2026-02-04 05:42 | CDH | Recorder bank 4 scrubbed | TB |
| 2026-02-07 21:07 | TASK | Weekly tasking load 26W06 uplinked | TB |
| 2026-02-10 06:27 | CDH | Recorder bank 7 scrubbed | JS |
| 2026-02-13 00:16 | PAY | Dark collect sequence nominal | KH |
| 2026-02-14 22:58 | CDH | Clock drift corrected, 4 ms | TB |
| 2026-02-17 03:50 | EPS | Battery string 2 recharge limit raised to 4.10 V | JS |
| 2026-02-19 00:04 | ADCS | Gyro bias update 0.63 | TB |
| 2026-02-22 19:04 | ADCS | Gyro bias update 1.7 | JS |
| 2026-02-28 01:31 | ADCS | Momentum dump, 1.59 N m s | JS |
| 2026-03-04 04:59 | ADCS | Momentum dump, 1.09 N m s | TB |
| 2026-03-07 12:37 | CDH | Recorder bank 2 scrubbed | KH |
| 2026-03-12 03:44 | ADCS | Momentum dump, 0.62 N m s | KH |
| 2026-03-15 06:04 | PAY | Dark collect sequence nominal | KH |
| 2026-03-18 17:07 | ADCS | Momentum dump, 0.23 N m s | TB |
| 2026-03-22 01:20 | CDH | Clock drift corrected, 3 ms | TB |
| 2026-03-25 03:35 | PAY | Dark collect sequence nominal | JS |
| 2026-03-27 21:04 | ADCS | Momentum dump, 1.59 N m s | TB |
| 2026-04-01 17:55 | ADCS | Momentum dump, 1.77 N m s | JS |
| 2026-04-03 00:56 | CDH | Recorder bank 1 scrubbed | JS |
| 2026-04-08 04:28 | CDH | Recorder bank 2 scrubbed | JS |
| 2026-04-10 18:05 | PAY | OUTGAS-1 plan approved (FO-0611) | TB |
| 2026-04-11 14:44 | ADCS | Momentum dump, 0.3 N m s | KH |
| 2026-04-13 11:37 | ADCS | Gyro bias update 1.61 | JS |
| 2026-04-16 03:53 | PAY | Dark collect sequence nominal | KH |
| 2026-04-20 13:40 | PAY | Imaging suspended for OUTGAS-1 | TB |
| 2026-04-20 14:10 | TCS | OUTGAS-1 start. Window and FPA heaters to +25 C | TB |
| 2026-04-21 04:05 | COMM | Ground pass lost, station Svalbard. Data recovered next pass | TB |

… (49 more rows in the original file)

**Sheet: fpa\_temp**

| date | fpa\_mean\_C | fpa\_min\_C | fpa\_max\_C | elec\_box\_mean\_C |
|---|---|---|---|---|
| 2025-10-15 | -20 | -20.12 | -19.87 | 14.7 |
| 2025-10-16 | -19.99 | -20.1 | -19.87 | 14.5 |
| 2025-10-17 | -20 | -20.13 | -19.87 | 14.4 |
| 2025-10-18 | -19.99 | -20.1 | -19.88 | 14.7 |
| 2025-10-19 | -20 | -20.17 | -19.87 | 14.4 |
| 2025-10-20 | -20.01 | -20.13 | -19.88 | 14.6 |
| 2025-10-21 | -20.01 | -20.17 | -19.84 | 14.5 |
| 2025-10-22 | -20.01 | -20.13 | -19.88 | 14.5 |
| 2025-10-23 | -19.98 | -20.1 | -19.84 | 14.9 |
| 2025-10-24 | -19.99 | -20.09 | -19.84 | 14.9 |
| 2025-10-25 | -20 | -20.1 | -19.9 | 14.6 |
| 2025-10-26 | -20.01 | -20.11 | -19.9 | 15 |
| 2025-10-27 | -20 | -20.11 | -19.9 | 14.9 |
| 2025-10-28 | -20.01 | -20.1 | -19.9 | 15 |
| 2025-10-29 | -20 | -20.11 | -19.87 | 14.7 |
| 2025-10-30 | -19.99 | -20.1 | -19.86 | 14.8 |
| 2025-10-31 | -20 | -20.15 | -19.86 | 14.8 |
| 2025-11-01 | -19.99 | -20.16 | -19.88 | 15 |
| 2025-11-02 | -20 | -20.12 | -19.89 | 15.2 |
| 2025-11-03 | -20 | -20.11 | -19.85 | 15 |
| 2025-11-04 | -19.99 | -20.15 | -19.87 | 15.3 |
| 2025-11-05 | -20 | -20.12 | -19.89 | 15.2 |
| 2025-11-06 | -20 | -20.12 | -19.86 | 15.2 |
| 2025-11-07 | -20.01 | -20.18 | -19.9 | 15.1 |
| 2025-11-08 | -19.99 | -20.09 | -19.87 | 15.3 |
| 2025-11-09 | -19.99 | -20.09 | -19.88 | 15.3 |
| 2025-11-10 | -20.01 | -20.15 | -19.9 | 15.2 |
| 2025-11-11 | -20.01 | -20.16 | -19.83 | 15.1 |
| 2025-11-12 | -20.02 | -20.15 | -19.9 | 15.5 |
| 2025-11-13 | -20 | -20.15 | -19.89 | 15.9 |
| 2025-11-14 | -20 | -20.15 | -19.89 | 15.3 |
| 2025-11-15 | -20.02 | -20.15 | -19.86 | 15.4 |
| 2025-11-16 | -19.99 | -20.11 | -19.87 | 15.5 |
| 2025-11-17 | -19.99 | -20.13 | -19.87 | 15.4 |
| 2025-11-18 | -20.01 | -20.11 | -19.89 | 15.2 |
| 2025-11-19 | -20 | -20.13 | -19.87 | 15.7 |
| 2025-11-20 | -20 | -20.12 | -19.89 | 15.4 |
| 2025-11-21 | -19.99 | -20.12 | -19.88 | 15.1 |
| 2025-11-22 | -20 | -20.13 | -19.84 | 15.6 |
| 2025-11-23 | -20.01 | -20.16 | -19.89 | 15.8 |
| 2025-11-24 | -20 | -20.17 | -19.87 | 15.6 |
| 2025-11-25 | -20 | -20.11 | -19.86 | 15.7 |
| 2025-11-26 | -20.01 | -20.13 | -19.89 | 15.7 |
| 2025-11-27 | -19.99 | -20.14 | -19.87 | 15.8 |
| 2025-11-28 | -20 | -20.12 | -19.9 | 15.6 |
| 2025-11-29 | -20.01 | -20.12 | -19.88 | 15.7 |
| 2025-11-30 | -19.99 | -20.13 | -19.86 | 15.8 |
| 2025-12-01 | -20 | -20.14 | -19.87 | 15.5 |
| 2025-12-02 | -19.99 | -20.13 | -19.88 | 16 |
| 2025-12-03 | -20 | -20.11 | -19.89 | 16 |
| 2025-12-04 | -20 | -20.1 | -19.91 | 15.9 |
| 2025-12-05 | -19.99 | -20.11 | -19.89 | 15.9 |
| 2025-12-06 | -19.99 | -20.11 | -19.86 | 15.9 |
| 2025-12-07 | -19.99 | -20.11 | -19.86 | 16 |
| 2025-12-08 | -19.99 | -20.1 | -19.88 | 15.8 |
| 2025-12-09 | -20.01 | -20.14 | -19.87 | 16.1 |
| 2025-12-10 | -19.98 | -20.1 | -19.85 | 16.1 |
| 2025-12-11 | -19.99 | -20.11 | -19.86 | 16 |
| 2025-12-12 | -20 | -20.11 | -19.87 | 16 |

… (272 more rows in the original file)
