# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## as\_built\_storage.txt

[Open the file](inputs/as_built_storage.txt) · text, 6 KB

```
QUIVER RIVER COMPRESS & WAREHOUSE CO. - AS-BUILT NOTES, STORAGE SIDE
kept by V. Bennett, last touched 2026-07-08

------------------------------------------------------------------
drew-pve1 / drew-pve2 / drew-pve3     (bale system cluster)
------------------------------------------------------------------
Dell PowerEdge R640, 2 x Xeon Silver 4214R, 384 GB each
Front bays     8 x 2.5 in hot-swap, SAS/SATA backplane. No NVMe backplane.
Controller     HBA330 Mini, 12 Gb SAS, straight pass-through
Boot           BOSS card, 2 x M.2 mirrored (not touched by this job)
Carriers       8 full sets per node on hand
Network        2 x 25 GbE for Ceph, 2 x 10 GbE for everything else
Software       Proxmox VE 8.4, Ceph 19.2 Squid
OSDs today     4 x Crucial MX500 1 TB (CT1000MX500SSD1) per node, all bought Jan 2025.
               osd.10 swapped 11/19/25, osd.2 swapped 2/4/26, like for like. All 12 come out.

root@drew-pve1:~# ceph osd pool ls detail
pool 1 '.mgr' replicated size 3 min_size 2 crush_rule 0 object_hash rjenkins pg_num 1 autoscale_mode on
pool 2 'vmdata' replicated size 3 min_size 2 crush_rule 0 object_hash rjenkins pg_num 256 autoscale_mode warn application rbd

root@drew-pve1:~# ceph osd crush rule dump replicated_rule | grep -A3 chooseleaf
            "op": "chooseleaf_firstn",
            "num": 0,
            "type": "host"

root@drew-pve1:~# ceph osd dump | grep ratio
full_ratio 0.95
backfillfull_ratio 0.9
nearfull_ratio 0.85

root@drew-pve1:~# ceph osd df tree        (2026-07-08 06:40)
ID  CLASS  WEIGHT    REWEIGHT  SIZE     RAW USE  AVAIL    %USE   PGS  STATUS  TYPE NAME
-1         10.91619         -   11 TiB  8.1 TiB  2.8 TiB  74.51    -          root default
-3          3.63873         -  3.6 TiB  2.7 TiB  950 GiB  74.51    -              host drew-pve1
 0    ssd   0.90968   1.00000  931 GiB  669 GiB  263 GiB  71.80   62      up          osd.0
 1    ssd   0.90968   1.00000  931 GiB  689 GiB  243 GiB  73.94   64      up          osd.1
 2    ssd   0.90968   1.00000  931 GiB  707 GiB  224 GiB  75.91   65      up          osd.2
 3    ssd   0.90968   1.00000  931 GiB  711 GiB  220 GiB  76.35   66      up          osd.3
-5          3.63873         -  3.6 TiB  2.7 TiB  950 GiB  74.51    -              host drew-pve2
 4    ssd   0.90968   1.00000  931 GiB  709 GiB  223 GiB  76.08   66      up          osd.4
 5    ssd   0.90968   1.00000  931 GiB  689 GiB  242 GiB  73.99   64      up          osd.5
 6    ssd   0.90968   1.00000  931 GiB  694 GiB  237 GiB  74.51   64      up          osd.6
 7    ssd   0.90968   1.00000  931 GiB  684 GiB  247 GiB  73.44   63      up          osd.7
-7          3.63873         -  3.6 TiB  2.7 TiB  950 GiB  74.51    -              host drew-pve3
 8    ssd   0.90968   1.00000  931 GiB  674 GiB  258 GiB  72.33   62      up          osd.8
 9    ssd   0.90968   1.00000  931 GiB  688 GiB  243 GiB  73.91   64      up          osd.9
10    ssd   0.90968   1.00000  931 GiB  713 GiB  219 GiB  76.54   66      up          osd.10
11    ssd   0.90968   1.00000  931 GiB  701 GiB  231 GiB  75.24   65      up          osd.11

smartctl, attribute 202 Percent_Lifetime_Remain, 2026-07-08:
  drew-pve1   osd.0  16%   osd.1  15%   osd.2  58%   osd.3  17%
  drew-pve2   osd.4  14%   osd.5  16%   osd.6  17%   osd.7  13%
  drew-pve3   osd.8  16%   osd.9  15%   osd.10  42%   osd.11  18%

saved from the bad week:
root@drew-pve2:~# ceph osd perf            (2025-11-12 14:20)
osd  commit_latency(ms)  apply_latency(ms)
  0                  79                 79
  1                  94                 94
  2                  62                 62
  3                  94                 94
  4                  80                 80
  5                  61                 61
  6                  44                 44
  7                  44                 44
  8                  49                 49
  9                  37                 37
 10                  41                 41
 11                  42                 42

drew-pve2 that minute: CPU 31% busy, iowait 22%, 25 GbE ports under 2 Gb/s, no ECC or link errors.
fio on the same cluster in June with nothing running: 71k IOPS random write, QD32. So it is not always slow.

------------------------------------------------------------------
drew-bk1     (backup server)
------------------------------------------------------------------
Supermicro tower, Xeon E-2236, 64 GB ECC
Bays           8 x 3.5 in hot-swap
Controller     LSI 9300-8i in IT mode
Pool           ZFS. Old pool is 8 x 4 TB from 2017, two already failed. Disks all come out; new pool from scratch.
Network        10 GbE

------------------------------------------------------------------
drew-nvr1    (camera recorder)
------------------------------------------------------------------
Asus board, Core i5, Debian 10
Bays           6 x 3.5 in plus one spare hot-swap sled (sled is not part of the array)
Controller     SATA ports on the motherboard, no add-in card, no free slot
Array          Linux md. Old disks come out. One array across however many bays are filled.
Recorder       starts deleting the oldest video when the array is 95% full

------------------------------------------------------------------
EB-01 .. EB-08   (edge boxes)
------------------------------------------------------------------
Fanless Atom box in a steel cabinet with the switch and power supply
Storage        one 2.5 in SATA bay, 7 mm
UPS            none. They go down when the building does.
Temperature    cabinet air is logged hourly (DS18B20 probe clipped to the DIN rail, read by the box).
               Drive case runs 18 C over cabinet air at our normal load. Checked with a thermocouple on
               EB-01 and EB-06, March 2026, came out the same on both.

Vault copies   USB 3 dock, one SATA drive at a time, on drew-bk1
```

## cabinet\_temps\_june2026.csv

[Open the file](inputs/cabinet_temps_june2026.csv) · CSV table, 208 KB

| timestamp | box | probe | cabinet\_air\_C |
|---|---|---|---|
| 2026-06-01 00:00 | EB-01 | DS18B20 | 23.5 |
| 2026-06-01 00:00 | EB-02 | DS18B20 | 23.9 |
| 2026-06-01 00:00 | EB-03 | DS18B20 | 23.6 |
| 2026-06-01 00:00 | EB-04 | DS18B20 | 37.2 |
| 2026-06-01 00:00 | EB-05 | DS18B20 | 40.7 |
| 2026-06-01 00:00 | EB-06 | DS18B20 | 42.7 |
| 2026-06-01 00:00 | EB-07 | DS18B20 | 39.7 |
| 2026-06-01 00:00 | EB-08 | DS18B20 | 25.0 |
| 2026-06-01 01:00 | EB-01 | DS18B20 | 22.8 |
| 2026-06-01 01:00 | EB-02 | DS18B20 | 24.3 |
| 2026-06-01 01:00 | EB-03 | DS18B20 | 23.8 |
| 2026-06-01 01:00 | EB-04 | DS18B20 | 35.3 |
| 2026-06-01 01:00 | EB-05 | DS18B20 | 39.5 |
| 2026-06-01 01:00 | EB-06 | DS18B20 | 41.7 |
| 2026-06-01 01:00 | EB-07 | DS18B20 | 38.4 |
| 2026-06-01 01:00 | EB-08 | DS18B20 | 24.6 |
| 2026-06-01 02:00 | EB-01 | DS18B20 | 23.0 |
| 2026-06-01 02:00 | EB-02 | DS18B20 | 23.8 |
| 2026-06-01 02:00 | EB-03 | DS18B20 | 22.5 |
| 2026-06-01 02:00 | EB-04 | DS18B20 | 34.9 |
| 2026-06-01 02:00 | EB-05 | DS18B20 | 39.2 |
| 2026-06-01 02:00 | EB-06 | DS18B20 | 40.9 |
| 2026-06-01 02:00 | EB-07 | DS18B20 | 37.5 |
| 2026-06-01 02:00 | EB-08 | DS18B20 | 23.6 |
| 2026-06-01 03:00 | EB-01 | DS18B20 | 22.3 |
| 2026-06-01 03:00 | EB-02 | DS18B20 | 23.1 |
| 2026-06-01 03:00 | EB-03 | DS18B20 | 23.0 |
| 2026-06-01 03:00 | EB-04 | DS18B20 | 34.2 |
| 2026-06-01 03:00 | EB-05 | DS18B20 | 38.5 |
| 2026-06-01 03:00 | EB-06 | DS18B20 | 40.0 |
| 2026-06-01 03:00 | EB-07 | DS18B20 | 37.5 |
| 2026-06-01 03:00 | EB-08 | DS18B20 | 23.2 |
| 2026-06-01 04:00 | EB-01 | DS18B20 | 22.2 |
| 2026-06-01 04:00 | EB-02 | DS18B20 | 23.4 |
| 2026-06-01 04:00 | EB-03 | DS18B20 | 22.3 |
| 2026-06-01 04:00 | EB-04 | DS18B20 | 34.7 |
| 2026-06-01 04:00 | EB-05 | DS18B20 | 38.1 |
| 2026-06-01 04:00 | EB-06 | DS18B20 | 40.0 |
| 2026-06-01 04:00 | EB-07 | DS18B20 | 37.6 |
| 2026-06-01 04:00 | EB-08 | DS18B20 | 23.8 |
| 2026-06-01 05:00 | EB-01 | DS18B20 | 23.1 |
| 2026-06-01 05:00 | EB-02 | DS18B20 | 23.0 |
| 2026-06-01 05:00 | EB-03 | DS18B20 | 23.2 |
| 2026-06-01 05:00 | EB-04 | DS18B20 | 35.0 |
| 2026-06-01 05:00 | EB-05 | DS18B20 | 39.4 |
| 2026-06-01 05:00 | EB-06 | DS18B20 | 40.4 |
| 2026-06-01 05:00 | EB-07 | DS18B20 | 37.5 |
| 2026-06-01 05:00 | EB-08 | DS18B20 | 24.0 |
| 2026-06-01 06:00 | EB-01 | DS18B20 | 23.1 |
| 2026-06-01 06:00 | EB-02 | DS18B20 | 23.8 |
| 2026-06-01 06:00 | EB-03 | DS18B20 | 23.5 |
| 2026-06-01 06:00 | EB-04 | DS18B20 | 36.3 |
| 2026-06-01 06:00 | EB-05 | DS18B20 | 39.9 |
| 2026-06-01 06:00 | EB-06 | DS18B20 | 41.4 |
| 2026-06-01 06:00 | EB-07 | DS18B20 | 39.1 |
| 2026-06-01 06:00 | EB-08 | DS18B20 | 24.6 |
| 2026-06-01 07:00 | EB-01 | DS18B20 | 23.3 |
| 2026-06-01 07:00 | EB-02 | DS18B20 | 24.0 |
| 2026-06-01 07:00 | EB-03 | DS18B20 | 23.7 |

… (5,701 more rows in the original file)

## camera\_list.xlsx

[Open the file](inputs/camera_list.xlsx) · Excel workbook, 6 KB

**Sheet: Cameras**

| Cam | Where | Resolution | Codec | Avg Mbps, June 2026 (24 h) | Avg Mbps, Nov 2025 (24 h) | Keep (days) | Note |
|---|---|---|---|---|---|---|---|
| C01 | Truck scale East, plate | 5 MP | H.265 | 3 | 4.7 | 60 |   |
| C02 | Truck scale East, deck | 4 MP | H.265 | 2.3 | 3.8 | 60 |   |
| C03 | Truck scale West, plate | 5 MP | H.265 | 2.9 | 4.6 | 60 |   |
| C04 | Truck scale West, deck | 4 MP | H.265 | 2.4 | 3.7 | 60 |   |
| C05 | Main gate, in | 4 MP | H.265 | 1.9 | 3.2 | 35 |   |
| C06 | Main gate, out | 4 MP | H.265 | 1.8 | 2.9 | 35 |   |
| C07 | Yard NW mast | 8 MP | H.265 | 2.8 | 4.3 | 35 |   |
| C08 | Yard NE mast | 8 MP | H.265 | 2.8 | 4.1 | 35 |   |
| C09 | Yard South mast | 8 MP | H.265 | 2.9 | 4.5 | 35 |   |
| C10 | Press floor 1 | 4 MP | H.265 | 0.8 | 3.2 | 35 | press idle in summer |
| C11 | Press floor 2 | 4 MP | H.265 | 0.7 | 3.2 | 35 | press idle in summer |
| C12 | Press floor mezzanine | 4 MP | H.265 | 0.7 | 2.9 | 35 | press idle in summer |
| C13 | Whse A north door | 2 MP | H.264 | 1.3 | 2 | 35 | old Axis, no H.265 |
| C14 | Whse A south door | 2 MP | H.264 | 1.2 | 1.9 | 35 | old Axis, no H.265 |
| C15 | Whse B north door | 2 MP | H.265 | 0.8 | 1.4 | 35 |   |
| C16 | Whse B south door | 2 MP | H.265 | 0.7 | 1.3 | 35 |   |
| C17 | Whse C dock | 4 MP | H.265 | 1.2 | 2.3 | 35 |   |
| C18 | Whse D dock | 4 MP | H.265 | 1.2 | 2.2 | 35 |   |
| C19 | Rail spur | 4 MP | H.265 | 1 | 1.6 | 35 |   |
| C20 | Fuel island | 2 MP | H.265 | 0.7 | 0.9 | 35 |   |
| C21 | Parts cage | 2 MP | H.265 | 0.4 | 0.4 | 35 |   |
| C22 | Front office | 2 MP | H.265 | 0.4 | 0.5 | 35 |   |
| C23 | Sample room (goes in Aug 2026) | 4 MP | H.265 |   | 1.8 | 35 | estimate from C17/C18 type |
| C24 | Whse E dock (goes in Aug 2026) | 4 MP | H.265 |   | 2.3 | 35 | estimate from C17/C18 type |
| Averages are off the recorder, all hours of the day, all cameras record around the clock. Scale cameras are 60 days because of weight disputes; everything else is 35 per the warehouse bond. |   |   |   |   |   |   |   |

## chickasaw\_bluff\_quote\_Q-48213.pdf

[Open the file](inputs/chickasaw_bluff_quote_Q-48213.pdf) · PDF, 3 KB

```
Chickasaw Bluff Data Supply
2280 Lamar Ave., Memphis, TN  |  Quote Q-48213  |  July 13, 2026  |  Good through July 31, 2026
To: Luz Howard, Purchasing, Quiver River Compress & Warehouse Co., Drew, MS
From: Mason Berry, account rep
Line
Item
Maker part no.
Each
Stock / lead time
1
Samsung PM893 1.92 TB SATA SSD, 2.5 in
MZ7L31T9HBLT-00A07
$560
6 in Memphis. After
those, 9 to 11 weeks
2
Samsung PM893 3.84 TB SATA SSD, 2.5 in
MZ7L33T8HBLT-00A07
$1,040
None. 10 to 12 weeks
3
Industrial 480 GB SATA SSD, 2.5 in, 7 mm,
wide temperature
DSI-25W-480T
$212
2 weeks
4
Toshiba MG07 12 TB SATA, 3.5 in
MG07ACA12TE
$279
In stock
5
Seagate Exos X18 16 TB SATA, 3.5 in
ST16000NM000J
$349
In stock
6
WD Red Plus 8 TB SATA, 3.5 in
WD80EFPX
$239
In stock
7
Seagate BarraCuda 8 TB SATA, 3.5 in
ST8000DM004
$154
In stock, plenty
8
WD Purple 8 TB SATA, 3.5 in
WD85PURZ
$225
In stock
All new, full maker warranty. Freight to Drew is $85 flat for the order, not taxed. Mississippi sales tax of 7% is added on
merchandise. Stock is as of this morning and is not held without a purchase order. SSD prices are moving every week
this year, so please do not sit on this one.
```

## drive\_spec\_notes.pdf

[Open the file](inputs/drive_spec_notes.pdf) · PDF, 4 KB

```
Drive spec notes
Copied off the makers’ data sheets by Luz Howard, July 10 to 13, 2026, for everything in the Greenwood room and on the Memphis quote. Capacities are decimal,
as sold. A dash or “nothing on the sheet” means the maker’s sheet does not say.
Model
Type
Speed, from the sheet
Write rating
Operating
temp (case)
Power-loss
protection
Other
Samsung PM883 1.92 TB
SATA SSD, TLC
550/520 MB/s seq; 98k/28k IOPS
4K QD32
2,733 TB
0 to 70 C
Yes, capacitors
2 million h MTBF
Intel DC S3710 800 GB
SATA SSD, HET
MLC
550/460 MB/s; 85k/39k
16,900 TB
0 to 70 C
Yes, capacitors,
self-tested
2015 product, 7 mm
Intel DC S3510 480 GB
SATA SSD, MLC
500/440 MB/s; 68k/15.1k
275 TB
0 to 70 C
Yes, capacitors,
self-tested
7 mm
NetApp X357A 3.84 TB (is a
Samsung PM1633a)
SAS 12 Gb SSD, TLC
1,200/900 MB/s; 195k/31k
1 drive write a day, 5
yr (7,008 TB)
0 to 70 C
Yes, capacitors
15 mm. Dual port
Samsung 870 QVO 4 TB
SATA SSD, QLC
560/530 MB/s; 98k/88k. Falls to 160
MB/s after the fast area (up to 78
GB) is used
1,440 TB
0 to 70 C
Nothing on the
sheet
3 yr warranty
Samsung PM893 1.92 TB
SATA SSD, TLC
550/520 MB/s; 98k/30k
3,504 TB
0 to 70 C
Yes, capacitors
5 yr warranty
DSI-25W-480T 480 GB
SATA SSD, TLC
540/480 MB/s; 80k/45k
1,400 TB
-40 to 85 C
Yes, capacitors
7 mm, 3 yr warranty
Seagate Exos X16 16 TB
SATA HDD, 7200
261 MB/s
550 TB a year
5 to 60 C
-
24x7, 5 yr warranty from
new
Seagate Exos X18 16 TB
SATA HDD, 7200
270 MB/s
550 TB a year
5 to 60 C
-
24x7, 5 yr
Toshiba MG07 12 TB
SATA HDD, 7200
242 MB/s
550 TB a year
5 to 60 C
-
24x7, 5 yr
WD Purple 8 TB
(WD80PURZ, WD85PURZ)
SATA HDD, 5400
class
up to 194 MB/s
180 TB a year
0 to 65 C
-
24x7, camera recorders,
up to 64 cameras, 3 yr
WD Red 6 TB (WD60EFAX)
SATA HDD, 5400
class, 256 MB cache
180 MB/s
180 TB a year
0 to 65 C
-
“For NAS systems with
up to 8 bays”, 3 yr
WD Red Plus 8 TB
(WD80EFPX)
SATA HDD, 5640,
256 MB cache
215 MB/s
180 TB a year
0 to 65 C
-
NAS, up to 8 bays, 3 yr
Seagate BarraCuda 8 TB
(ST8000DM004)
SATA HDD, 5400
class, 256 MB cache
190 MB/s
55 TB a year
0 to 60 C
-
Desktop, 2,400 h a year,
2 yr
```

## node\_disk\_writes\_jul25-jun26.csv

[Open the file](inputs/node_disk_writes_jul25-jun26.csv) · CSV table, 61 KB

| # source: sysstat on each Proxmox node, sd\[a-d\] = the four OSD disks in that node. wr = GiB written to the device that day. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # w\_per\_s = daily average across the four; w\_await\_ms = daily average |   |   |   |   |   |   |   |   |
| date | node | sda\_wr\_GiB | sdb\_wr\_GiB | sdc\_wr\_GiB | sdd\_wr\_GiB | w\_per\_s | w\_await\_ms | note |
| 2025-07-01 | drew-pve1 | 269.3 | 291.3 | 282.4 | 290.3 | 1101 | 8.7 |   |
| 2025-07-01 | drew-pve2 | 279.4 | 267.3 | 273.1 | 302.5 | 961 | 8.7 |   |
| 2025-07-01 | drew-pve3 | 292.4 | 292.2 | 279.3 | 285.7 | 1001 | 7.9 |   |
| 2025-07-02 | drew-pve1 | 289.3 | 284.8 | 293.7 | 271.1 | 1152 | 8.3 |   |
| 2025-07-02 | drew-pve2 | 278.7 | 277.2 | 299.1 | 287.0 | 987 | 8.8 |   |
| 2025-07-02 | drew-pve3 | 278.1 | 288.3 | 290.7 | 271.1 | 948 | 8.2 |   |
| 2025-07-03 | drew-pve1 | 271.9 | 268.2 | 268.2 | 276.9 | 1063 | 8.5 |   |
| 2025-07-03 | drew-pve2 | 257.3 | 292.1 | 270.1 | 281.9 | 1105 | 8.2 |   |
| 2025-07-03 | drew-pve3 | 291.8 | 276.0 | 269.8 | 292.4 | 1088 | 8.6 |   |
| 2025-07-04 | drew-pve1 | 317.1 | 294.3 | 296.4 | 272.5 | 998 | 8.3 |   |
| 2025-07-04 | drew-pve2 | 312.1 | 296.9 | 295.0 | 288.0 | 1017 | 7.8 |   |
| 2025-07-04 | drew-pve3 | 299.9 | 296.4 | 313.2 | 288.3 | 1008 | 8.1 |   |
| 2025-07-05 | drew-pve1 | 241.9 | 223.8 | 235.3 | 231.8 | 850 | 8.8 |   |
| 2025-07-05 | drew-pve2 | 230.8 | 241.6 | 239.2 | 231.9 | 895 | 8.4 |   |
| 2025-07-05 | drew-pve3 | 242.3 | 242.0 | 225.6 | 227.4 | 788 | 8.3 |   |
| 2025-07-06 | drew-pve1 | 194.4 | 214.5 | 202.4 | 191.5 | 721 | 8.0 |   |
| 2025-07-06 | drew-pve2 | 213.3 | 198.5 | 206.9 | 200.3 | 713 | 8.2 |   |
| 2025-07-06 | drew-pve3 | 200.6 | 194.7 | 200.1 | 199.5 | 779 | 8.4 |   |
| 2025-07-07 | drew-pve1 | 232.3 | 258.0 | 256.1 | 250.3 | 1006 | 8.2 |   |
| 2025-07-07 | drew-pve2 | 260.3 | 246.8 | 259.1 | 234.9 | 941 | 8.4 |   |
| 2025-07-07 | drew-pve3 | 262.5 | 240.5 | 255.0 | 248.4 | 884 | 8.0 |   |
| 2025-07-08 | drew-pve1 | 294.5 | 282.4 | 288.2 | 291.6 | 981 | 8.0 |   |
| 2025-07-08 | drew-pve2 | 274.5 | 276.0 | 282.5 | 306.3 | 1140 | 8.0 |   |
| 2025-07-08 | drew-pve3 | 292.7 | 278.1 | 284.0 | 274.0 | 1100 | 8.0 |   |
| 2025-07-09 | drew-pve1 | 271.3 | 295.1 | 286.2 | 289.9 | 1037 | 8.2 |   |
| 2025-07-09 | drew-pve2 | 255.2 | 303.9 | 299.7 | 301.3 | 966 | 7.8 |   |
| 2025-07-09 | drew-pve3 | 293.7 | 287.1 | 273.6 | 294.9 | 1055 | 8.5 |   |
| 2025-07-10 | drew-pve1 | 304.9 | 314.1 | 306.0 | 322.2 | 1131 | 8.6 |   |
| 2025-07-10 | drew-pve2 | 305.6 | 297.4 | 318.0 | 316.9 | 1250 | 8.0 |   |
| 2025-07-10 | drew-pve3 | 310.6 | 308.1 | 299.1 | 307.4 | 1027 | 8.4 |   |
| 2025-07-11 | drew-pve1 | 298.6 | 299.1 | 304.4 | 304.7 | 1224 | 8.6 |   |
| 2025-07-11 | drew-pve2 | 307.3 | 293.9 | 312.4 | 288.1 | 1198 | 8.6 |   |
| 2025-07-11 | drew-pve3 | 330.0 | 275.4 | 307.7 | 305.0 | 1068 | 7.9 |   |
| 2025-07-12 | drew-pve1 | 214.1 | 233.4 | 241.6 | 215.2 | 884 | 8.3 |   |
| 2025-07-12 | drew-pve2 | 222.1 | 226.1 | 228.8 | 204.7 | 755 | 8.7 |   |
| 2025-07-12 | drew-pve3 | 228.1 | 220.6 | 231.7 | 222.4 | 821 | 8.4 |   |
| 2025-07-13 | drew-pve1 | 210.6 | 204.1 | 190.5 | 204.8 | 695 | 8.0 |   |
| 2025-07-13 | drew-pve2 | 217.2 | 198.5 | 201.4 | 209.0 | 760 | 8.4 |   |
| 2025-07-13 | drew-pve3 | 204.9 | 205.4 | 207.6 | 206.5 | 848 | 8.5 |   |
| 2025-07-14 | drew-pve1 | 324.0 | 310.5 | 318.2 | 316.0 | 1223 | 8.1 |   |
| 2025-07-14 | drew-pve2 | 310.7 | 305.7 | 315.5 | 322.9 | 1206 | 8.3 |   |
| 2025-07-14 | drew-pve3 | 304.0 | 318.0 | 313.3 | 310.4 | 1100 | 8.1 |   |
| 2025-07-15 | drew-pve1 | 285.8 | 295.8 | 290.6 | 280.0 | 1137 | 7.9 |   |
| 2025-07-15 | drew-pve2 | 297.9 | 295.5 | 271.8 | 296.2 | 1024 | 8.1 |   |
| 2025-07-15 | drew-pve3 | 311.0 | 300.7 | 278.0 | 277.0 | 988 | 8.3 |   |
| 2025-07-16 | drew-pve1 | 274.6 | 300.7 | 302.7 | 286.2 | 1174 | 8.0 |   |
| 2025-07-16 | drew-pve2 | 275.7 | 294.9 | 298.1 | 294.6 | 1027 | 8.4 |   |
| 2025-07-16 | drew-pve3 | 285.4 | 284.3 | 298.5 | 298.3 | 1176 | 8.3 |   |
| 2025-07-17 | drew-pve1 | 269.6 | 272.7 | 287.0 | 248.2 | 1020 | 8.3 |   |
| 2025-07-17 | drew-pve2 | 281.4 | 268.2 | 259.9 | 273.3 | 996 | 8.7 |   |
| 2025-07-17 | drew-pve3 | 261.2 | 301.1 | 259.9 | 255.5 | 1066 | 8.7 |   |
| 2025-07-18 | drew-pve1 | 292.5 | 302.2 | 273.9 | 276.0 | 1117 | 8.0 |   |
| 2025-07-18 | drew-pve2 | 272.5 | 306.1 | 289.4 | 293.4 | 1105 | 8.2 |   |
| 2025-07-18 | drew-pve3 | 290.2 | 268.7 | 280.7 | 292.3 | 1093 | 8.1 |   |
| 2025-07-19 | drew-pve1 | 230.5 | 216.2 | 209.0 | 233.5 | 788 | 8.2 |   |
| 2025-07-19 | drew-pve2 | 230.3 | 220.7 | 213.6 | 229.4 | 785 | 8.7 |   |
| 2025-07-19 | drew-pve3 | 227.4 | 212.9 | 227.6 | 215.1 | 880 | 7.8 |   |

… (1,035 more rows in the original file)

## sidon\_drive\_inventory.xlsx

[Open the file](inputs/sidon_drive_inventory.xlsx) · Excel workbook, 9 KB

**Sheet: Pulls**

| Sidon Grain &amp; Logistics room, Greenwood - what is in each lot |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| J. Vandenberg 7/10/26. Blue tape tag on every drive. SMART for all of them is in the dump file. |   |   |   |   |   |   |   |   |
| Tag | Lot | Make | Model | Part / model no. | Serial | Size | Type | My call |
| 1-01 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N180322 | 1.92 TB | SATA SSD 2.5" | ok |
| 1-02 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N283823 | 1.92 TB | SATA SSD 2.5" | ok, PASSED |
| 1-03 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N111957 | 1.92 TB | SATA SSD 2.5" | ok |
| 1-04 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N958318 | 1.92 TB | SATA SSD 2.5" | like new, lowest hours of the bunch - use first |
| 1-05 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N948579 | 1.92 TB | SATA SSD 2.5" | 2,318 errors logged - BAD, pull |
| 1-06 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N596767 | 1.92 TB | SATA SSD 2.5" | ok, under half its rated writes |
| 1-07 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N573979 | 1.92 TB | SATA SSD 2.5" | ok |
| 1-08 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N439487 | 1.92 TB | SATA SSD 2.5" | ok |
| 1-09 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N215798 | 1.92 TB | SATA SSD 2.5" | ok |
| 1-10 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N224142 | 1.92 TB | SATA SSD 2.5" | ok, PASSED |
| 1-11 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N567493 | 1.92 TB | SATA SSD 2.5" | ok |
| 1-12 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N883647 | 1.92 TB | SATA SSD 2.5" | ok, under half its rated writes |
| 1-13 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N191897 | 1.92 TB | SATA SSD 2.5" | ok |
| 1-14 | 1 | Samsung | PM883 | MZ7LH1T9HMLT-00005 | S4WANX0N259252 | 1.92 TB | SATA SSD 2.5" | ok, PASSED |
| 1-15 | 1 | Intel | DC S3710 | INTEL SSDSC2BA800G4 | BTHV112648800OGN | 800 GB | SATA SSD 2.5" | old (2016) - junk? |
| 1-16 | 1 | Intel | DC S3710 | INTEL SSDSC2BA800G4 | BTHV846520800OGN | 800 GB | SATA SSD 2.5" | old (2016) - junk? |
| 1-17 | 1 | Intel | DC S3710 | INTEL SSDSC2BA800G4 | BTHV860639800OGN | 800 GB | SATA SSD 2.5" | SMART fail |
| 1-18 | 1 | Intel | DC S3710 | INTEL SSDSC2BA800G4 | BTHV672512800OGN | 800 GB | SATA SSD 2.5" | old (2016) - junk? |
| 1-19 | 1 | Intel | DC S3710 | INTEL SSDSC2BA800G4 | BTHV009131800OGN | 800 GB | SATA SSD 2.5" | SMART fail |
| 1-20 | 1 | Intel | DC S3710 | INTEL SSDSC2BA800G4 | BTHV901220800OGN | 800 GB | SATA SSD 2.5" | old (2016) - junk? |
| 1-21 | 1 | Intel | DC S3510 | INTEL SSDSC2BB480G6 | BTWA511931480GGN | 480 GB | SATA SSD 2.5" | small, slow |
| 1-22 | 1 | Intel | DC S3510 | INTEL SSDSC2BB480G6 | BTWA043628480GGN | 480 GB | SATA SSD 2.5" | small, slow |
| 1-23 | 1 | Intel | DC S3510 | INTEL SSDSC2BB480G6 | BTWA977656480GGN | 480 GB | SATA SSD 2.5" | small, slow |
| 1-24 | 1 | Intel | DC S3510 | INTEL SSDSC2BB480G6 | BTWA013597480GGN | 480 GB | SATA SSD 2.5" | small, slow |
| 1-25 | 1 | Intel | DC S3510 | INTEL SSDSC2BB480G6 | BTWA152683480GGN | 480 GB | SATA SSD 2.5" | small, slow |
| 1-26 | 1 | Intel | DC S3510 | INTEL SSDSC2BB480G6 | BTWA121549480GGN | 480 GB | SATA SSD 2.5" | small, slow |
| 2-01 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J585818 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-02 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J740445 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-03 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J928199 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-04 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J988898 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-05 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J207738 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-06 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J190216 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-07 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J141486 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-08 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J295069 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-09 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J449279 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-10 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J342895 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-11 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J348568 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 2-12 | 2 | NetApp | X357A (shelf pull) | X357\_S163A3T8ATE | S2LANX0J571509 | 3.84 TB on label | SAS SSD 2.5" | DEAD - no /dev entry, shows 0 bytes |
| 3-01 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R104552 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-02 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R818915 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-03 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R486367 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-04 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R522165 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-05 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R162832 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-06 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R769859 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-07 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R165172 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-08 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R149632 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-09 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R565008 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-10 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R729614 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-11 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R105681 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 3-12 | 3 | Samsung | 870 QVO | MZ-77Q4T0B | S5STNF0R191356 | 4 TB | SATA SSD 2.5" | LIKE NEW - best of the lot |
| 4-01 | 4 | Seagate | Exos X16 | ST16000NM001G | ZL2MDAMX | 16 TB | SATA HDD 3.5" | open box, basically new |
| 4-02 | 4 | Seagate | Exos X16 | ST16000NM001G | ZL201NJS | 16 TB | SATA HDD 3.5" | open box, basically new |
| 4-03 | 4 | Seagate | Exos X16 | ST16000NM001G | ZL20N6L1 | 16 TB | SATA HDD 3.5" | open box, basically new |
| 4-04 | 4 | Seagate | Exos X16 | ST16000NM001G | ZL204WVA | 16 TB | SATA HDD 3.5" | open box, basically new |
| 4-05 | 4 | Seagate | Exos X16 | ST16000NM001G | ZL29VDYC | 16 TB | SATA HDD 3.5" | open box, basically new |
| 4-06 | 4 | Seagate | Exos X16 | ST16000NM001G | ZL2HS6KK | 16 TB | SATA HDD 3.5" | open box, basically new |
| 4-07 | 4 | Seagate | Exos X16 | ST16000NM001G | ZL20VTDX | 16 TB | SATA HDD 3.5" | open box, basically new |

… (17 more rows in the original file)

## smart\_dump\_all\_lots.txt

[Open the file](inputs/smart_dump_all_lots.txt) · text, 241 KB

```
# Sidon Grain & Logistics server room pulls, Greenwood. Dumped July 7-10 2026, J. Vandenberg
# All done in Greenwood. Lots 1, 3, 4 on our spare R640 that I hauled over (HBA330), smartctl 7.4:
#     smartctl -i -g security -H -A -l error -l selftest /dev/sdX      (Seagates also: -l farm)
# Lot 2 same box, through /dev/sgN because they never got a /dev/sdX:   smartctl -a /dev/sgN
# Lot 5 on the old Debian 10 field box with the 3.5 sled, smartctl 6.6:  same options as Lot 1
# Tag = lot number, dash, piece number. Same tag is on the blue tape on the drive.

######## TAG 1-01   /dev/sdb   ########
smartctl 7.4 2023-08-01 r5530 [x86_64-linux-6.8.12-11-pve] (local build)
Copyright (C) 2002-23, Bruce Allen, Christian Franke, www.smartmontools.org

=== START OF INFORMATION SECTION ===
Model Family:     Samsung based SSDs
Device Model:     SAMSUNG MZ7LH1T9HMLT-00005
Serial Number:    S4WANX0N180322
LU WWN Device Id: 5 002538 ed65130a3
Firmware Version: HXT7904Q
User Capacity:    1,920,383,410,176 bytes [1.92 TB]
Sector Sizes:     512 bytes logical, 4096 bytes physical
Rotation Rate:    Solid State Device
Form Factor:      2.5 inches
TRIM Command:     Available, deterministic, zeroed
Device is:        In smartctl database 7.3/5528
ATA Version is:   ACS-4 T13/BSR INCITS 529 revision 5
SATA Version is:  SATA 3.2, 6.0 Gb/s (current: 6.0 Gb/s)
Local Time is:    Tue Jul  7 08:18:31 2026 CDT
SMART support is: Available - device has SMART capability.
SMART support is: Enabled
ATA Security is:  Disabled, NOT FROZEN [SEC1]

=== START OF READ SMART DATA SECTION ===
SMART overall-health self-assessment test result: PASSED

SMART Attributes Data Structure revision number: 1
Vendor Specific SMART Attributes with Thresholds:
ID# ATTRIBUTE_NAME          FLAG     VALUE WORST THRESH TYPE      UPDATED  WHEN_FAILED RAW_VALUE
  5 Reallocated_Sector_Ct   0x0033   100   100   010    Pre-fail  Always   -           0
  9 Power_On_Hours          0x0032   062   062   000    Old_age   Always   -           33110
 12 Power_Cycle_Count       0x0032   099   099   000    Old_age   Always   -           46
177 Wear_Leveling_Count     0x0013   078   078   005    Pre-fail  Always   -           635
179 Used_Rsvd_Blk_Cnt_Tot   0x0013   100   100   010    Pre-fail  Always   -           0
180 Unused_Rsvd_Blk_Cnt_Tot 0x0013   100   100   010    Pre-fail  Always   -           9216
181 Program_Fail_Cnt_Total  0x0032   100   100   010    Old_age   Always   -           0
182 Erase_Fail_Count_Total  0x0032   100   100   010    Old_age   Always   -           0
183 Runtime_Bad_Block       0x0013   100   100   010    Pre-fail  Always   -           0
184 End-to-End_Error        0x0033   100   100   097    Pre-fail  Always   -           0
187 Uncorrectable_Error_Cnt 0x0032   100   100   000    Old_age   Always   -           0
190 Airflow_Temperature_Cel 0x0032   070   052   000    Old_age   Always   -           30
194 Temperature_Celsius     0x0022   070   052   000    Old_age   Always   -           30 (Min/Max 18/48)
195 ECC_Error_Rate          0x001a   200   200   000    Old_age   Always   -           0
197 Current_Pending_Sector  0x0032   100   100   000    Old_age   Always   -           0
199 CRC_Error_Count         0x003e   100   100   000    Old_age   Always   -           0
202 Exception_Mode_Status   0x0033   100   100   010    Pre-fail  Always   -           0
235 POR_Recovery_Count      0x0012   099   099   000    Old_age   Always   -           41
241 Total_LBAs_Written      0x0032   099   099   000    Old_age   Always   -           1193541662089
242 Total_LBAs_Read         0x0032   099   099   000    Old_age   Always   -           1655820944676
243 SATA_Downshift_Ct       0x0032   100   100   000    Old_age   Always   -           0
244 Thermal_Throttle_St     0x0032   100   100   000    Old_age   Always   -           0
245 Timed_Workld_Media_Wear 0x0032   100   100   000    Old_age   Always   -           65535
246 Timed_Workld_RdWr_Ratio 0x0032   100   100   000    Old_age   Always   -           65535
247 Timed_Workld_Timer      0x0032   100   100   000    Old_age   Always   -           65535
251 NAND_Writes             0x0032   100   100   000    Old_age   Always   -           2373085607528

SMART Error Log Version: 1
No Errors Logged

SMART Self-test log structure revision number 1
Num  Test_Description    Status                  Remaining  LifeTime(hours)  LBA_of_first_error
# 1  Short offline       Completed without error       00%     33110         -


######## TAG 1-02   /dev/sdb   ########
smartctl 7.4 2023-08-01 r5530 [x86_64-linux-6.8.12-11-pve] (local build)
Copyright (C) 2002-23, Bruce Allen, Christian Franke, www.smartmontools.org

=== START OF INFORMATION SECTION ===
Model Family:     Samsung based SSDs
Device Model:     SAMSUNG MZ7LH1T9HMLT-00005
Serial Number:    S4WANX0N283823
LU WWN Device Id: 5 002538 e5513f133
Firmware Version: HXT7904Q
User Capacity:    1,920,383,410,176 bytes [1.92 TB]
Sector Sizes:     512 bytes logical, 4096 bytes physical
Rotation Rate:    Solid State Device
Form Factor:      2.5 inches
TRIM Command:     Available, deterministic, zeroed
Device is:        In smartctl database 7.3/5528
ATA Version is:   ACS-4 T13/BSR INCITS 529 revision 5
SATA Version is:  SATA 3.2, 6.0 Gb/s (current: 6.0 Gb/s)
Local Time is:    Tue Jul  7 08:20:12 2026 CDT
SMART support is: Available - device has SMART capability.
SMART support is: Enabled
ATA Security is:  Disabled, NOT FROZEN [SEC1]

=== START OF READ SMART DATA SECTION ===
SMART overall-health self-assessment test result: PASSED

SMART Attributes Data Structure revision number: 1
Vendor Specific SMART Attributes with Thresholds:
ID# ATTRIBUTE_NAME          FLAG     VALUE WORST THRESH TYPE      UPDATED  WHEN_FAILED RAW_VALUE
  5 Reallocated_Sector_Ct   0x0033   100   100   010    Pre-fail  Always   -           0
  9 Power_On_Hours          0x0032   039   039   000    Old_age   Always   -           52764
 12 Power_Cycle_Count       0x0032   099   099   000    Old_age   Always   -           57
177 Wear_Leveling_Count     0x0013   009   009   005    Pre-fail  Always   -           2598
179 Used_Rsvd_Blk_Cnt_Tot   0x0013   100   100   010    Pre-fail  Always   -           0
180 Unused_Rsvd_Blk_Cnt_Tot 0x0013   100   100   010    Pre-fail  Always   -           9216
181 Program_Fail_Cnt_Total  0x0032   100   100   010    Old_age   Always   -           0
182 Erase_Fail_Count_Total  0x0032   100   100   010    Old_age   Always   -           0
183 Runtime_Bad_Block       0x0013   100   100   010    Pre-fail  Always   -           0
184 End-to-End_Error        0x0033   100   100   097    Pre-fail  Always   -           0
187 Uncorrectable_Error_Cnt 0x0032   100   100   000    Old_age   Always   -           0
190 Airflow_Temperature_Cel 0x0032   067   052   000    Old_age   Always   -           33
194 Temperature_Celsius     0x0022   067   052   000    Old_age   Always   -           33 (Min/Max 18/48)
195 ECC_Error_Rate          0x001a   200   200   000    Old_age   Always   -           0
197 Current_Pending_Sector  0x0032   100   100   000    Old_age   Always   -           0
199 CRC_Error_Count         0x003e   100   100   000    Old_age   Always   -           0
202 Exception_Mode_Status   0x0033   100   100   010    Pre-fail  Always   -           0
235 POR_Recovery_Count      0x0012   099   099   000    Old_age   Always   -           38
241 Total_LBAs_Written      0x0032   099   099   000    Old_age   Always   -           4626961733896
242 Total_LBAs_Read         0x0032   099   099   000    Old_age   Always   -           8215721044441
243 SATA_Downshift_Ct       0x0032   100   100   000    Old_age   Always   -           0
244 Thermal_Throttle_St     0x0032   100   100   000    Old_age   Always   -           0
245 Timed_Workld_Media_Wear 0x0032   100   100   000    Old_age   Always   -           65535
246 Timed_Workld_RdWr_Ratio 0x0032   100   100   000    Old_age   Always   -           65535
247 Timed_Workld_Timer      0x0032   100   100   000    Old_age   Always   -           65535
251 NAND_Writes             0x0032   100   100   000    Old_age   Always   -           9778079190080

SMART Error Log Version: 1
No Errors Logged

SMART Self-test log structure revision number 1
Num  Test_Description    Status                  Remaining  LifeTime(hours)  LBA_of_first_error
# 1  Short offline       Completed without error       00%     52764         -


######## TAG 1-03   /dev/sdb   ########
smartctl 7.4 2023-08-01 r5530 [x86_64-linux-6.8.12-11-pve] (local build)
Copyright (C) 2002-23, Bruce Allen, Christian Franke, www.smartmontools.org

=== START OF INFORMATION SECTION ===
Model Family:     Samsung based SSDs
Device Model:     SAMSUNG MZ7LH1T9HMLT-00005
Serial Number:    S4WANX0N111957
LU WWN Device Id: 5 002538 ee8981726
Firmware Version: HXT7904Q
User Capacity:    1,920,383,410,176 bytes [1.92 TB]
Sector Sizes:     512 bytes logical, 4096 bytes physical
Rotation Rate:    Solid State Device
Form Factor:      2.5 inches
TRIM Command:     Available, deterministic, zeroed
Device is:        In smartctl database 7.3/5528
ATA Version is:   ACS-4 T13/BSR INCITS 529 revision 5
SATA Version is:  SATA 3.2, 6.0 Gb/s (current: 6.0 Gb/s)
Local Time is:    Tue Jul  7 08:26:28 2026 CDT
SMART support is: Available - device has SMART capability.
SMART support is: Enabled
ATA Security is:  Disabled, NOT FROZEN [SEC1]

=== START OF READ SMART DATA SECTION ===
SMART overall-health self-assessment test result: PASSED

SMART Attributes Data Structure revision number: 1
Vendor Specific SMART Attributes with Thresholds:
ID# ATTRIBUTE_NAME          FLAG     VALUE WORST THRESH TYPE      UPDATED  WHEN_FAILED RAW_VALUE
  5 Reallocated_Sector_Ct   0x0033   100   100   010    Pre-fail  Always   -           0
  9 Power_On_Hours          0x0032   062   062   000    Old_age   Always   -           33127
 12 Power_Cycle_Count       0x0032   099   099   000    Old_age   Always   -           44
177 Wear_Leveling_Count     0x0013   069   069   005    Pre-fail  Always   -           884
179 Used_Rsvd_Blk_Cnt_Tot   0x0013   100   100   010    Pre-fail  Always   -           0
180 Unused_Rsvd_Blk_Cnt_Tot 0x0013   100   100   010    Pre-fail  Always   -           9216
181 Program_Fail_Cnt_Total  0x0032   100   100   010    Old_age   Always   -           0
182 Erase_Fail_Count_Total  0x0032   100   100   010    Old_age   Always   -           0
183 Runtime_Bad_Block       0x0013   100   100   010    Pre-fail  Always   -           0
184 End-to-End_Error        0x0033   100   100   097    Pre-fail  Always   -           0
187 Uncorrectable_Error_Cnt 0x0032   100   100   000    Old_age   Always   -           0
190 Airflow_Temperature_Cel 0x0032   068   052   000    Old_age   Always   -           32
194 Temperature_Celsius     0x0022   068   052   000    Old_age   Always   -           32 (Min/Max 18/48)
195 ECC_Error_Rate          0x001a   200   200   000    Old_age   Always   -           0
197 Current_Pending_Sector  0x0032   100   100   000    Old_age   Always   -           0
199 CRC_Error_Count         0x003e   100   100   000    Old_age   Always   -           0
202 Exception_Mode_Status   0x0033   100   100   010    Pre-fail  Always   -           0
235 POR_Recovery_Count      0x0012   099   099   000    Old_age   Always   -           41
241 Total_LBAs_Written      0x0032   099   099   000    Old_age   Always   -           1755594027898
242 Total_LBAs_Read         0x0032   099   099   000    Old_age   Always   -           4018518341379
243 SATA_Downshift_Ct       0x0032   100   100   000    Old_age   Always   -           0
244 Thermal_Throttle_St     0x0032   100   100   000    Old_age   Always   -           0
245 Timed_Workld_Media_Wear 0x0032   100   100   000    Old_age   Always   -           65535
246 Timed_Workld_RdWr_Ratio 0x0032   100   100   000    Old_age   Always   -           65535
247 Timed_Workld_Timer      0x0032   100   100   000    Old_age   Always   -           65535
251 NAND_Writes             0x0032   100   100   000    Old_age   Always   -           3325400815054

SMART Error Log Version: 1
No Errors Logged

SMART Self-test log structure revision number 1
Num  Test_Description    Status                  Remaining  LifeTime(hours)  LBA_of_first_error
# 1  Short offline       Completed without error       00%     33127         -


######## TAG 1-04   /dev/sdb   ########
smartctl 7.4 2023-08-01 r5530 [x86_64-linux-6.8.12-11-pve] (local build)
Copyright (C) 2002-23, Bruce Allen, Christian Franke, www.smartmontools.org

=== START OF INFORMATION SECTION ===
Model Family:     Samsung based SSDs
Device Model:     SAMSUNG MZ7LH1T9HMLT-00005
Serial Number:    S4WANX0N958318
LU WWN Device Id: 5 002538 e551ae316
Firmware Version: HXT7904Q
User Capacity:    1,920,383,410,176 bytes [1.92 TB]
Sector Sizes:     512 bytes logical, 4096 bytes physical
Rotation Rate:    Solid State Device
Form Factor:      2.5 inches
TRIM Command:     Available, deterministic, zeroed
Device is:        In smartctl database 7.3/5528
ATA Version is:   ACS-4 T13/BSR INCITS 529 revision 5
SATA Version is:  SATA 3.2, 6.0 Gb/s (current: 6.0 Gb/s)
Local Time is:    Tue Jul  7 08:28:39 2026 CDT
SMART support is: Available - device has SMART capability.
SMART support is: Enabled
ATA Security is:  ENABLED, PW level HIGH, **LOCKED** [SEC4]

=== START OF READ SMART DATA SECTION ===
SMART overall-health self-assessment test result: PASSED

SMART Attributes Data Structure revision number: 1
Vendor Specific SMART Attributes with Thresholds:
ID# ATTRIBUTE_NAME          FLAG     VALUE WORST THRESH TYPE      UPDATED  WHEN_FAILED RAW_VALUE
  5 Reallocated_Sector_Ct   0x0033   100   100   010    Pre-fail  Always   -           0
  9 Power_On_Hours          0x0032   093   093   000    Old_age   Always   -           6120
 12 Power_Cycle_Count       0x0032   099   099   000    Old_age   Always   -           32
177 Wear_Leveling_Count     0x0013   096   096   005    Pre-fail  Always   -           122
179 Used_Rsvd_Blk_Cnt_Tot   0x0013   100   100   010    Pre-fail  Always   -           0
180 Unused_Rsvd_Blk_Cnt_Tot 0x0013   100   100   010    Pre-fail  Always   -           9216
181 Program_Fail_Cnt_Total  0x0032   100   100   010    Old_age   Always   -           0
182 Erase_Fail_Count_Total  0x0032   100   100   010    Old_age   Always   -           0
183 Runtime_Bad_Block       0x0013   100   100   010    Pre-fail  Always   -           0
184 End-to-End_Error        0x0033   100   100   097    Pre-fail  Always   -           0
187 Uncorrectable_Error_Cnt 0x0032   100   100   000    Old_age   Always   -           0
190 Airflow_Temperature_Cel 0x0032   072   052   000    Old_age   Always   -           28
194 Temperature_Celsius     0x0022   072   052   000    Old_age   Always   -           28 (Min/Max 18/48)
195 ECC_Error_Rate          0x001a   200   200   000    Old_age   Always   -           0
197 Current_Pending_Sector  0x0032   100   100   000    Old_age   Always   -           0
199 CRC_Error_Count         0x003e   100   100   000    Old_age   Always   -           0
202 Exception_Mode_Status   0x0033   100   100   010    Pre-fail  Always   -           0
235 POR_Recovery_Count      0x0012   099   099   000    Old_age   Always   -           28
241 Total_LBAs_Written      0x0032   099   099   000    Old_age   Always   -           291315704615
242 Total_LBAs_Read         0x0032   099   099   000    Old_age   Always   -           506382194238
243 SATA_Downshift_Ct       0x0032   100   100   000    Old_age   Always   -           0
244 Thermal_Throttle_St     0x0032   100   100   000    Old_age   Always   -           0
245 Timed_Workld_Media_Wear 0x0032   100   100   000    Old_age   Always   -           65535
246 Timed_Workld_RdWr_Ratio 0x0032   100   100   000    Old_age   Always   -           65535
247 Timed_Workld_Timer      0x0032   100   100   000    Old_age   Always   -           65535
251 NAND_Writes             0x0032   100   100   000    Old_age   Always   -           459226609134

SMART Error Log Version: 1
No Errors Logged

SMART Self-test log structure revision number 1
Num  Test_Description    Status                  Remaining  LifeTime(hours)  LBA_of_first_error
# 1  Short offline       Completed without error       00%      6120         -


######## TAG 1-05   /dev/sdb   ########
smartctl 7.4 2023-08-01 r5530 [x86_64-linux-6.8.12-11-pve] (local build)
Copyright (C) 2002-23, Bruce Allen, Christian Franke, www.smartmontools.org

=== START OF INFORMATION SECTION ===
Model Family:     Samsung based SSDs
Device Model:     SAMSUNG MZ7LH1T9HMLT-00005
Serial Number:    S4WANX0N948579
LU WWN Device Id: 5 002538 e138b646f
Firmware Version: HXT7904Q
User Capacity:    1,920,383,410,176 bytes [1.92 TB]
Sector Sizes:     512 bytes logical, 4096 bytes physical
Rotation Rate:    Solid State Device
Form Factor:      2.5 inches
TRIM Command:     Available, deterministic, zeroed
Device is:        In smartctl database 7.3/5528
ATA Version is:   ACS-4 T13/BSR INCITS 529 revision 5
SATA Version is:  SATA 3.2, 6.0 Gb/s (current: 6.0 Gb/s)
Local Time is:    Tue Jul  7 08:32:49 2026 CDT
SMART support is: Available - device has SMART capability.
SMART support is: Enabled
ATA Security is:  Disabled, NOT FROZEN [SEC1]

=== START OF READ SMART DATA SECTION ===
SMART overall-health self-assessment test result: PASSED

SMART Attributes Data Structure revision number: 1
Vendor Specific SMART Attributes with Thresholds:
ID# ATTRIBUTE_NAME          FLAG     VALUE WORST THRESH TYPE      UPDATED  WHEN_FAILED RAW_VALUE
  5 Reallocated_Sector_Ct   0x0033   100   100   010    Pre-fail  Always   -           0
  9 Power_On_Hours          0x0032   062   062   000    Old_age   Always   -           33098
 12 Power_Cycle_Count       0x0032   099   099   000    Old_age   Always   -           52
177 Wear_Leveling_Count     0x0013   074   074   005    Pre-fail  Always   -           742
179 Used_Rsvd_Blk_Cnt_Tot   0x0013   100   100   010    Pre-fail  Always   -           0
180 Unused_Rsvd_Blk_Cnt_Tot 0x0013   100   100   010    Pre-fail  Always   -           9216
181 Program_Fail_Cnt_Total  0x0032   100   100   010    Old_age   Always   -           0
182 Erase_Fail_Count_Total  0x0032   100   100   010    Old_age   Always   -           0
183 Runtime_Bad_Block       0x0013   100   100   010    Pre-fail  Always   -           0
184 End-to-End_Error        0x0033   100   100   097    Pre-fail  Always   -           0
187 Uncorrectable_Error_Cnt 0x0032   100   100   000    Old_age   Always   -           0
190 Airflow_Temperature_Cel 0x0032   067   052   000    Old_age   Always   -           33
194 Temperature_Celsius     0x0022   067   052   000    Old_age   Always   -           33 (Min/Max 18/48)
195 ECC_Error_Rate          0x001a   200   200   000    Old_age   Always   -           0
197 Current_Pending_Sector  0x0032   100   100   000    Old_age   Always   -           0
199 CRC_Error_Count         0x003e   099   099   000    Old_age   Always   -           2318
202 Exception_Mode_Status   0x0033   100   100   010    Pre-fail  Always   -           0
235 POR_Recovery_Count      0x0012   099   099   000    Old_age   Always   -           42
241 Total_LBAs_Written      0x0032   099   099   000    Old_age   Always   -           1386716311275
242 Total_LBAs_Read         0x0032   099   099   000    Old_age   Always   -           3381728381867
243 SATA_Downshift_Ct       0x0032   100   100   000    Old_age   Always   -           0
244 Thermal_Throttle_St     0x0032   100   100   000    Old_age   Always   -           0
245 Timed_Workld_Media_Wear 0x0032   100   100   000    Old_age   Always   -           65535
246 Timed_Workld_RdWr_Ratio 0x0032   100   100   000    Old_age   Always   -           65535
247 Timed_Workld_Timer      0x0032   100   100   000    Old_age   Always   -           65535
251 NAND_Writes             0x0032   100   100   000    Old_age   Always   -           2781609984797

SMART Error Log Version: 1
No Errors Logged


… (the rest is in the original file)
```

## ssd\_bench\_notes.txt

[Open the file](inputs/ssd_bench_notes.txt) · text, 4 KB

```
SSD bench, Lots 1 and 3, one good drive of each kind. J. Vandenberg 7/9/26
Our spare R640 (HBA330) hauled over to Greenwood, Proxmox 8.4 live. Drive blank-erased before each run.

fio --name=w --filename=/dev/sdb --rw=randwrite --bs=4k --iodepth=32 --numjobs=4 --ioengine=libaio --direct=1 --size=4G --runtime=30 --time_based --group_reporting
fio --name=r --filename=/dev/sdb --rw=randread  (same otherwise)
fio --name=s --filename=/dev/sdb --rw=write --bs=1M --iodepth=8 --ioengine=libaio --direct=1 --size=20G

tag    drive                    rand write IOPS   avg lat    rand read IOPS   seq write
-----  -----------------------  ---------------   -------    --------------   ---------
3-01   Samsung 870 QVO 4TB               86,900   1.47 ms            96,800    528 MB/s
1-01   Samsung PM883 1.92TB              29,400   4.35 ms            97,100    519 MB/s
1-15   Intel S3710 800GB                 40,200   3.18 ms            84,300    457 MB/s
1-21   Intel S3510 480GB                 15,700   8.15 ms            67,500    438 MB/s

QVO wins by a mile on writes.

Lot 2 (NetApp): could not test. Nothing to point fio at. Plugged all 12 in, same thing for every one:

[4021.118000] scsi 0:0:4:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4021.124100] sd 0:0:4:0: [sdc] Unsupported sector size 520.
[4021.126300] sd 0:0:4:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4021.129200] sd 0:0:4:0: [sdc] Attached SCSI disk
[4021.852000] scsi 0:0:5:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4021.858100] sd 0:0:5:0: [sdc] Unsupported sector size 520.
[4021.860300] sd 0:0:5:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4021.863200] sd 0:0:5:0: [sdc] Attached SCSI disk
[4022.586000] scsi 0:0:6:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4022.592100] sd 0:0:6:0: [sdc] Unsupported sector size 520.
[4022.594300] sd 0:0:6:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4022.597200] sd 0:0:6:0: [sdc] Attached SCSI disk
[4023.320000] scsi 0:0:7:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4023.326100] sd 0:0:7:0: [sdc] Unsupported sector size 520.
[4023.328300] sd 0:0:7:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4023.331200] sd 0:0:7:0: [sdc] Attached SCSI disk
[4024.054000] scsi 0:0:8:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4024.060100] sd 0:0:8:0: [sdc] Unsupported sector size 520.
[4024.062300] sd 0:0:8:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4024.065200] sd 0:0:8:0: [sdc] Attached SCSI disk
[4024.788000] scsi 0:0:9:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4024.794100] sd 0:0:9:0: [sdc] Unsupported sector size 520.
[4024.796300] sd 0:0:9:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4024.799200] sd 0:0:9:0: [sdc] Attached SCSI disk
[4025.522000] scsi 0:0:10:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4025.528100] sd 0:0:10:0: [sdc] Unsupported sector size 520.
[4025.530300] sd 0:0:10:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4025.533200] sd 0:0:10:0: [sdc] Attached SCSI disk
[4026.256000] scsi 0:0:11:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4026.262100] sd 0:0:11:0: [sdc] Unsupported sector size 520.
[4026.264300] sd 0:0:11:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4026.267200] sd 0:0:11:0: [sdc] Attached SCSI disk
[4026.990000] scsi 0:0:12:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4026.996100] sd 0:0:12:0: [sdc] Unsupported sector size 520.
[4026.998300] sd 0:0:12:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4027.001200] sd 0:0:12:0: [sdc] Attached SCSI disk
[4027.724000] scsi 0:0:13:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4027.730100] sd 0:0:13:0: [sdc] Unsupported sector size 520.
[4027.732300] sd 0:0:13:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4027.735200] sd 0:0:13:0: [sdc] Attached SCSI disk
[4028.458000] scsi 0:0:14:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4028.464100] sd 0:0:14:0: [sdc] Unsupported sector size 520.
[4028.466300] sd 0:0:14:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4028.469200] sd 0:0:14:0: [sdc] Attached SCSI disk
[4029.192000] scsi 0:0:15:0: Direct-Access     NETAPP   X357_S163A3T8ATE NA53 PQ: 0 ANSI: 6
[4029.198100] sd 0:0:15:0: [sdc] Unsupported sector size 520.
[4029.200300] sd 0:0:15:0: [sdc] 0 512-byte logical blocks: (0 B/0 B)
[4029.203200] sd 0:0:15:0: [sdc] Attached SCSI disk

lsblk shows 0B. Windows Disk Management does not show them. Put them down as dead.
```

## system\_purposes\_SYS-26-014.docx

[Open the file](inputs/system_purposes_SYS-26-014.docx) · Word document, 38 KB

#### What each system has to do

Quiver River Compress & Warehouse Co., Drew, Mississippi  
Angela Jenkins (warehouse operations) and Priya Shaw (office), agreed with Vikram 7/9/2026. Ref: SYS-26-014

Everything below has to carry us to June 30, 2030, when the server leases and the BaleTrak contract both come up. That is four seasons: fall 2026 through fall 2029. New storage goes into service August 28, before the first modules come in.

Last season we received 212,000 bales. The new contract with the two Tutwiler gins adds about 38,000 from this fall on. Season work on the bale system goes up with the bale count.

##### 1. Bale system cluster (drew-pve1, 2, 3)

BaleTrak SQL Server, the electronic warehouse receipt (EWR) interface, EDI, the handheld gateway, domain controllers.

| Data to hold (one copy, before Ceph makes its three)       | TiB  |
|------------------------------------------------------------|------|
| On the cluster today                                       | 2.71 |
| Bale photo and paper-ticket archive, moving over from FS01 | 1.68 |
| Growth, each year from now to June 2030                    | 0.50 |

- Has to ride out losing any one drive, or any one node, by itself. Ceph should finish healing after a dead drive without anyone driving in, and no node should end up past the near-full warning when it does.

- SQL transaction log writes averaged 38 ms in the second week of November. The handhelds time out when that happens and the trucks back up on 49. The BaleTrak people want 5 ms or better, all day, in season.

- We lose power here. A committed bale receipt has to still be there when the lights come back.

- FS01 is out of support but still running. It can sit where it is a while longer if it must.

##### 2. Backup server (drew-bk1)

- 31 TiB of backups stored by June 2030. Keep the ZFS pool at or below 80% full.

- Has to survive any two drives failing. It is the only copy on site.

- Nightly incrementals, a synthetic full every weekend, a scrub every month.

##### 3. Camera recorder (drew-nvr1)

- All cameras on Luis’s list, including the two going in this August, for the days shown on the list, at harvest bit rates.

- Has to survive any two drives failing. If it is down more than a day the bond people want a letter.

##### 4. Edge boxes (EB-01 to EB-08)

- Each holds scans and scale tickets when the network drops, and sends them on later. If power goes, what has been scanned must not be lost.

- 240 GB or bigger. They write about 24 GB a day.

| Box   | Where it is                    |
|-------|--------------------------------|
| EB-01 | Dispatch office                |
| EB-02 | Gin receiving office           |
| EB-03 | Truck scale East, scale house  |
| EB-04 | Truck scale West, driver kiosk |
| EB-05 | Press floor 1                  |
| EB-06 | Press floor 2                  |
| EB-07 | Press floor, strapping line    |
| EB-08 | Warehouse C dock office        |

The three on the press floor are the hot ones.

##### 5. Vault copies

- One single disk a week goes to the bank box in Ruleville. Four disks rotate. A fifth holds the end-of-season copy and stays in the box, unplugged, for 18 months before it is used again.

- Each disk is wiped and gets one full export written straight through in a USB dock. Biggest export through 2030 will be about 4.7 TB. It starts at 6 pm Friday and has to be done by 5 am Monday.

##### For all of them

- One tested cold spare on the shelf in Drew for every drive model we put in service.

## yazoo\_basin\_lot\_sheet.pdf

[Open the file](inputs/yazoo_basin_lot_sheet.pdf) · PDF, 4 KB

```
Yazoo Basin Asset Recovery
611 Carrollton Ave., Greenwood, MS  |  Sale 2026-31: Sidon Grain & Logistics, computer room  |  Sheet dated July 6,
2026
Storage lots
Lot
What is in it
Pieces
Our description
Price
1
SATA solid state, 2.5 in: 14 Samsung PM883
1.92 TB, 6 Intel S3710 800 GB, 6 Intel S3510
480 GB
26
Pulled from working servers, used
$3,400
2
NetApp shelf solid state, 2.5 in SAS, 3.84 TB
on the label
12
From a storage shelf. Would not come
up on our PC. Untested
$900
3
Samsung 870 QVO 4 TB SATA, 2.5 in
12
Nearly new, bought late 2025 for a
project that never ran
$3,900
4
Seagate Exos X16 16 TB SATA, 3.5 in
8
Open box, like new, under 60 hours
each
$1,900
5
8 WD Purple 8 TB and 8 WD Red 6 TB, SATA,
3.5 in
16
Used, from camera recorder and office
NAS
$1,150
All
Whole room, Lots 1 to 5 together
74
One price, one buyer
$9,900
Terms
1. Prices are fixed. Lots are sold whole; no picking pieces out of a lot.
2. Prices do not include the 10% buyer’s premium. Mississippi sales tax of 7% is charged on the price plus the
premium.
3. Quiver River Compress has first call on all storage lots until 12:00 noon, Friday, July 24, 2026. We need the lot
numbers in writing. After that they go to the general sale.
4. Everything is sold as it sits. No returns and no warranty, stated or implied.
5. Inspection is Monday, July 20 through Thursday, July 23, 8 am to 4 pm, at the Carrollton Ave. address. Bring your
own machine. You may connect, test or wipe any piece while you are here. You break it, you bought it.
6. Pay by company check within five days of your notice. Pick up by July 31. We do not ship.
7. Sidon has signed off on release of the equipment. We have not erased anything and do not certify that any piece
has been erased.
Bruce Holmes, sale manager
```
