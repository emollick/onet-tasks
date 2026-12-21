# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DR8\_High\_Divide\_memo.docx

[Open the file](output/DR8_High_Divide_memo.docx) · Word document, 39 KB

**Memo**

**To:** Wanda Daniels **From:** Gabriel Yoshida **Date:** August 13, 2026

**Subject:** DR-8 for High Divide’s N417HD payload: can we say yes?

#### Short answer

**Not as asked. Yes if High Divide gives up two things,** with two tests still to pass before we can call it proven:

1.  Both IR cameras run at **75 Hz instead of 150 on the high grid.**

2.  RGB forward overlap drops from **80% to 60% on the low pass** (1.2 frames a second).

The hyperspectral scanner stays exactly as asked on both legs, and IR stays at 150 Hz on the low pass. What we cannot promise yet is drive temperature at altitude and the loss rate. Both can be tested before September 14.

#### Why it does not fit as asked

**High grid: the drives get too hot.** The recorder’s fan moves the same volume of air at any height, but at 16,500 ft that air is about half as dense and carries away less heat. On a safe-side estimate the hotter drive would head for 84 °C. It cuts its own write speed at 76 °C, about 12 minutes into the leg. The recorder would then lose about a quarter of the frames, from every sensor, for as long as the drive stayed slow. We saw this happen in the chamber on July 16. Only the most favorable assumption about thin air keeps the drive inside the limit, and then by 1 °C. High Divide’s cartridges have the same current drives, and the drive maker does not allow a return to the older, more tolerant setting.

**Low pass: the memory buffer gets too full.** Every 180 GB or so the drives pause for 7 to 10.5 seconds to tidy up, and incoming data waits in the buffer. At the rate asked for, the longest pause would fill it to 87%. The limit is 75%.

| **Data rate on disk, MB/s** | **As asked** | **Most the DR-8 can take** | **With the two changes** | **What sets the limit**     |
|-----------------------------|--------------|----------------------------|--------------------------|-----------------------------|
| High grid (leg 3)           | 1,368        | **978**                    | 935                      | Drive heat at 16,500 ft     |
| Low pass (leg 5)            | 1,651        | **1,458**                  | 1,408                    | Buffer during a drive pause |

**The other two offers are not worth asking for.** Dropping IR to 12-bit saves nothing, because the DR-8 stores 12-bit and 14-bit samples in the same 16-bit space. Switching the lidar off on the low pass saves only 64 MB/s and still leaves the buffer at 83%. We tried all 16 combinations, and these two changes are the smallest set that works. If the mosaic team objects to 60% overlap, 65% also fits, with almost nothing to spare.

#### Requirement by requirement

|      | **Requirement**                                         | **As asked**                                                                  | **With the two changes**                               |
|------|---------------------------------------------------------|-------------------------------------------------------------------------------|--------------------------------------------------------|
| R-01 | No record lost                                          | **Not met.** Frames lost on the high grid                                     | **Met by calculation**                                 |
| R-02 | Writes at least 1.20 x data rate                        | **Not met.** 0.74 on the high grid once the drive slows; 1.27 on the low pass | **Met by calculation.** 1.49 at worst                  |
| R-03 | Buffer never over 75%                                   | **Not met.** Fills on the high grid; 87% on the low pass                      | **Met by calculation.** 72%                            |
| R-04 | Hotter drive at most 71 °C                              | **Not met.** Heads for 84 °C on the high grid                                 | **Met by calculation.** 69 °C, untested at altitude    |
| R-05 | Sortie fills at most 90% of cartridge                   | **Met by calculation.** 86%                                                   | **Met by calculation.** 63%                            |
| R-06 | Cartridge lasts 320 sorties                             | **Met by calculation.** 70% of rated life                                     | **Met by calculation.** 52% of rated life              |
| R-07 | At most one loss per 100 hours, shown at 90% confidence | **Not shown.** The high grid would lose data every sortie                     | **Not shown.** No loss in 42.5 hours; about 230 needed |

#### What we cannot promise yet

- **Drive temperature at altitude.** Our chamber cannot lower the air pressure, so 69 °C is a calculation. It uses the least favorable assumption about thin air, but the margin is only 1.5 °C. It also uses bay temperatures from 2025, before the hyperspectral scanner was in the pod. If the scanner warms the pod by more than that, the margin is gone.

- **The loss rate.** July gave 42.5 hours in field-like conditions with no loss caused by the recorder. That supports one loss per 18 hours at worst, not one per 100. A single loss in the new testing would raise the total needed to 389 hours.

- **The real mix of frame sizes.** July used small frames only. One RGB frame is 70 times larger. We have allowed for that in the 72%, but have not run it.

#### Testing before September 14

| **Test**                                                                                                                            | **What it settles**                | **How long**                                                                | **When**                                                                     |
|-------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|-----------------------------------------------------------------------------|------------------------------------------------------------------------------|
| **Loss-rate soak.** Both recorders at 1,410 MB/s, with the chamber at 41 °C to bring the drives to about 69 °C                      | R-07                               | 200 recording hours: 100 on each recorder, just over 4 days round the clock | Aug 14 to 18. The chamber is taken on the 19th and 20th. Spare: Aug 21 to 31 |
| **Altitude chamber** (Santa Susana, Chatsworth). Both heavy legs at their pressure and bay temperature, plus the high grid as asked | R-04, and R-01 to R-03 in thin air | 2 days                                                                      | Week of Aug 24. They need a week’s notice, so book now                       |
| **Mixed-frame run.** Low-pass rate with full-size RGB frames                                                                        | R-03                               | Half a day                                                                  | Aug 21 to 31                                                                 |
| **Fill each new cartridge once.** New ones flatter the recorder for their first 5 TB                                                | A fair acceptance flight           | About 2 hours each, 4 cartridges                                            | Before Sept 11                                                               |

The soak dates assume both recorders fit in our chamber together. If the soak shows one loss, about 160 more hours would be needed, and those fit in the August 21 to 31 spare days. If the altitude test fails, nothing else on High Divide’s list helps the high grid, so the IR rate there would have to come down further.

#### To settle on Friday’s call

- **Tell the agency about both changes by August 21.** The altitude result will come later. If cooling turns out close to the best case, 150 Hz on the high grid might come back, but we should not hold that out.

- **Will High Divide count July’s 42.5 clean hours toward R-07?** If not, the soak grows from about 190 hours to 231 and runs past the 18th.

- **Can they send pod temperatures with the new scanner running,** and may we fill their four sealed cartridges once?

## DR8\_N417HD\_R01-R07\_workbook.xlsx

[Open the file](output/DR8_N417HD_R01-R07_workbook.xlsx) · Excel workbook, 45 KB

**Sheet: Answer**

| DR-8 on N417HD: R-01 to R-07 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| HDA-REC-014 Rev C against payload Rev 4. Verdicts and figures are formulas; the working is on the sheets named on the right. |   |   |   |   |   |   |
| As asked, no. With IR at 75 Hz on the high grid and RGB at 60% overlap on the low pass, yes by calculation for R-01 to R-06, with altitude cooling still to be tested. R-07 is not shown for either until more hours are run. |   |   |   |   |   |   |
| ID | Requirement | As asked | Figure found, worst leg | Our offer (B + C) | Figure found, worst leg | Basis, and the test that would confirm it |
| R-01 | No record lost because the recorder could not store it | Not met | Leg 3: drive slows after 12 min, about 26% of data lost. Leg 5: ring peaks at 87%, no loss | Met | No loss. Ring peaks at 72% on leg 5, 43% on leg 3 | Calculated from July stalls and heat. Confirm: altitude run at leg 3 and leg 5 conditions. Sheets Leg by leg, Heat |
| R-02 | Write rate at least 1.20 x data rate | Not met | Leg 3: 0.74x once slowed. Leg 5: 1.27x | Met | Leg 5: 1.49x. Leg 3: 2.24x | Write rate measured (R01, 2,094 MB/s); data rate calculated. Confirm: same altitude run |
| R-03 | Ring never over 75% | Not met | Leg 3: fills. Leg 5: 87% | Met | Leg 5: 72%. Leg 3: 43% | Calculated from the longest of 1,218 stalls. Confirm: run with real mix of frame sizes |
| R-04 | Hotter drive at least 5 C below slow-down | Not met | Leg 3: heads for 84.0 C, limit 70.9. Leg 5: 70.0 C | Met | Leg 3: 69.4 C, limit 70.9. Leg 5: 64.7 C | Calculated. Ground-level rise measured, altitude effect not. Confirm: altitude chamber |
| R-05 | Sortie fills no more than 90% of cartridge | Met | 12.26 TB, 86% full | Met | 9.05 TB, 63% full | Calculated. Confirm: space used after the first full sortie |
| R-06 | Two seasons, 320 sorties, within rated endurance | Met | 1,961 TB per drive, 70% of rating | Met | 1,448 TB per drive, 52% of rating | Calculated. Confirm: drive wear counter after the first 20 sorties, and the maker's statement on how the rating counts |
| R-07 | No more than one recorder loss event per 100 h, 90% confidence | Not shown | July shows no worse than one per 18 h. As asked, leg 3 would lose data every sortie | Not shown | No recorder loss in 42.5 h. Shows one per 18 h; need one per 100 | Test hours. Confirm: 188 more hours with no loss (plan 200). Sheet Loss rate |
| Most the recorder can take on the two heavy legs, MB/s on disk |   |   |   |   |   |   |
| Leg |   | Most | What sets it | As asked | Our offer | Working |
| 3 | High grid, 110 min at 16,500 ft | 978.479 | Drive B heat at altitude (ring alone: 1,458) | 1367.68 | 935.142 | Sheet Most it can take |
| 5 | Low pass, 24 min at 5,500 ft | 1457.86 | Ring at 75% in a stall (heat alone: 1,689) | 1651.01 | 1408.15 | Sheet Most it can take |
| Our offer: B = both IR cameras at 75 Hz instead of 150 on the high grid. C = RGB forward overlap 60% instead of 80% on the low pass (1.2 frames a second). Option A (12-bit IR) saves nothing on disk and D (lidar off) is neither needed nor enough. Sheet Options tries all 16 combinations. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue = typed in from a source document or the July database. Everything else in the workbook is a formula that traces back to here. |   |   |   |
| Recorder and drives | Value | Unit | Source |
| Ring buffer | 17179869184 | bytes | ICD-0082 s.1: 16 GiB |
| Usable cartridge space | 14,282,656,044,810.20 | bytes | ICD-0082 s.1: 12.99 TiB. Run R01 filled 14.28 TB, which agrees |
| Record header | 4096 | bytes | ICD-0082 s.3 |
| Record rounding block | 262144 | bytes | ICD-0082 s.3: every record is padded to the next 256 KiB |
| Write rate, cartridge in field state, stalls included | 2094.4 | MB/s | Run R01 after the fast region ran out (5.1 TB in). The 2,251 average over the whole fill includes the new-cartridge start. Runs on reused cartridges agree: an 8.6 s stall every 182 GB works out at 2,100 |
| Write rate once a drive has slowed on temperature | 1015.6 | MB/s | Run R08, average over the five logged loss events |
| Write rate during a stall | 250 | MB/s | Every run on a reused cartridge, 2 s samples (245 to 255) |
| Longest stall seen | 10.5 | s | Longest of 1,218 stalls timed in July (database table "stall"; typical 8.6 s). They come about every 180 GB written, at any rate or temperature |
| Temperature where the drive first slows (TMT1) | 349 | K | PCN-2614, firmware 2.1.4. Confirmed in SMART files. HD-01 to HD-04 have date codes 2618 and 2619, so they have this firmware and cannot go back |
| Rated write endurance per drive | 2800 | TB | PCN-2614: 2,800 TBW, JESD219 |
| Drives per cartridge | 2 |   | ICD-0082 s.1, striped |
| Requirement limits | Value | Unit | Source |
| R-02 write rate margin | 1.2 | x | HDA-REC-014 Rev C s.4 |
| R-03 ring occupancy | 0.75 | of ring | HDA-REC-014 Rev C s.4 |
| R-04 margin below slow-down | 5 | C | HDA-REC-014 Rev C s.4 |
| R-05 cartridge fill | 0.9 | of usable | HDA-REC-014 Rev C s.4 |
| R-06 sorties per cartridge | 320 | sorties | HDA-REC-014 Rev C s.4, two seasons of 160 |
| R-07 recording hours per loss event | 100 | hours | HDA-REC-014 Rev C s.4 |
| R-07 confidence | 0.9 |   | HDA-REC-014 Rev C s.4 |
| Standard sortie (payload and sortie workbook Rev 4) |   |   |   |
| Leg | Minutes | Press. alt ft (highest) | Bay air C (highest) |
| 1 Ramp, warm-up, cal | 15 | 700 | 41 |
| 2 Climb and transit out | 30 | 16500 | 38 |
| 3 High grid | 110 | 16500 | 32 |
| 4 Descend, reposition | 12 | 16500 | 31 |
| 5 Low pass | 24 | 5500 | 30 |
| 6 Transit home, taxi | 25 | 5500 | 34 |
| Legs that climb or descend are taken at their highest altitude, which is the hard case for cooling. |   |   |   |

**Sheet: Rates**

| What each sensor puts on disk |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| MB = 10^6 bytes. Record = header + samples, padded to the next 256 KiB block (ICD-0082 section 3). |   |   |   |   |   |   |   |   |
| Record size |   |   |   |   |   |   |   |   |
| Sensor | Samples per record | Bits | Bytes per sample stored | Header + samples | On disk, bytes | Padding blocks |   |   |
| IR camera (each of two) | 1310720 | 14 | 2 | 2625536 | 2883584 | 11 |   |   |
| Hyperspectral (per line) | 768000 | 16 | 2 | 1540096 | 1572864 | 6 |   |   |
| RGB (per frame) | 101082464 | 14 | 2 | 202169024 | 202375168 | 772 |   |   |
| IR camera at 12 bits (option A) | 1310720 | 12 | 2 | 2625536 | 2883584 | 11 |   |   |
| 12-bit samples are still stored in 16-bit words, so option A leaves the record exactly the same size. It saves nothing. |   |   |   |   |   |   |   |   |
| Lidar when on, MB/s | 64 | Measured on SN 0009 (Rev 4, Sensors) |   |   |   |   |   |   |
| Navigation, MB/s | 0.3 | Always on |   |   |   |   |   |   |
| What is given up (1 = yes) |   |   |   |   |   |   |   |   |
| Option | As asked | Our offer |   |   |   |   |   |   |
| A  IR cameras 14-bit to 12-bit, all legs | 0 | 0 |   |   |   |   |   |   |
| B  IR cameras at 75 Hz on the high grid | 0 | 1 |   |   |   |   |   |   |
| C  RGB overlap 80% to 60% on low pass, 1.2 fps | 0 | 1 |   |   |   |   |   |   |
| D  Lidar off on the low pass | 0 | 0 |   |   |   |   |   |   |
| As asked |   |   |   |   |   |   |   |   |
| Leg | IR Hz (each) | HSI lines/s | RGB fps | IR, both | HSI | RGB | Lidar + nav | Total MB/s on disk |
| 1 Ramp, warm-up, cal | 30 | 0 | 0 | 173.015 | 0 | 0 | 0.3 | 173.315 |
| 2 Climb and transit out | 30 | 0 | 0 | 173.015 | 0 | 0 | 0.3 | 173.315 |
| 3 High grid | 150 | 150 | 1 | 865.075 | 235.93 | 202.375 | 64.3 | 1367.68 |
| 4 Descend, reposition | 30 | 0 | 0 | 173.015 | 0 | 0 | 0.3 | 173.315 |
| 5 Low pass | 150 | 150 | 2.4 | 865.075 | 235.93 | 485.7 | 64.3 | 1651.01 |
| 6 Transit home, taxi | 30 | 0 | 0 | 173.015 | 0 | 0 | 0.3 | 173.315 |
| Our offer (options B and C) |   |   |   |   |   |   |   |   |
| Leg | IR Hz (each) | HSI lines/s | RGB fps | IR, both | HSI | RGB | Lidar + nav | Total MB/s on disk |
| 1 Ramp, warm-up, cal | 30 | 0 | 0 | 173.015 | 0 | 0 | 0.3 | 173.315 |
| 2 Climb and transit out | 30 | 0 | 0 | 173.015 | 0 | 0 | 0.3 | 173.315 |
| 3 High grid | 75 | 150 | 1 | 432.538 | 235.93 | 202.375 | 64.3 | 935.142 |
| 4 Descend, reposition | 30 | 0 | 0 | 173.015 | 0 | 0 | 0.3 | 173.315 |
| 5 Low pass | 150 | 150 | 1.2 | 865.075 | 235.93 | 242.85 | 64.3 | 1408.15 |
| 6 Transit home, taxi | 30 | 0 | 0 | 173.015 | 0 | 0 | 0.3 | 173.315 |

**Sheet: Heat**

| How hot drive B runs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Drive B sits behind drive A in the air stream, so it is the hotter one in every run. Rise = drive B minus chamber air (measured, not set point). |   |   |   |   |   |   |   |   |
| July steady state, last 15 minutes of each step |   |   |   |   |   |   |   |   |
| Run | Step | Rate MB/s | Chamber air C | Drive B C | Rise over air C | Fitted rise C | Difference C | Use |
| R02 | 1 | 999.98 | 25.165 | 46.176 | 21.011 | 21.0169 | -0.0059 | In the fit |
| R03 | 1 | 1200.02 | 35.284 | 59.887 | 24.603 | 24.6015 | 0.0015 | In the fit |
| R04 | 1 | 1400.02 | 35.317 | 63.399 | 28.082 | 28.1855 | -0.1035 | In the fit |
| R05 | 1 | 1399.99 | 38.439 | 66.652 | 28.213 | 28.185 | 0.028 | In the fit |
| R06 | 1 | 1200.03 | 45.078 | 69.744 | 24.666 | 24.6017 | 0.0643 | In the fit |
| R07 | 1 | 1399.99 | 50.013 | 78.19 | 28.177 | 28.1851 | -0.0081 | In the fit |
| R09 | 1 | 1500.02 | 35.222 | 65.189 | 29.967 | 29.9776 | -0.0106 | In the fit |
| R10 | 1 | 1199.99 | 25.203 | 49.831 | 24.628 | 24.601 | 0.027 | In the fit |
| R10 | 2 | 1200.01 | 40.222 | 64.814 | 24.591 | 24.6014 | -0.0104 | In the fit |
| R11 | 1 | 1399.98 | 45.101 | 73.323 | 28.222 | 28.1849 | 0.0371 | In the fit |
| R12 | 1 | 1000.01 | 35.183 | 56.171 | 20.987 | 21.0174 | -0.0304 | In the fit |
| R13 | 1 | 1499.97 | 25.308 | 55.298 | 29.99 | 29.9766 | 0.0134 | In the fit |
| R15 | 1 | 1500.06 | 45.101 | 75.096 | 29.995 | 29.9783 | 0.0167 | In the fit |
| R16 | 1 | 1399.99 | 30.236 | 58.403 | 28.166 | 28.1851 | -0.0191 | In the fit |
| R01 | 1 | 2102.97 | 25.288 | 65.953 | 40.665 | 40.7824 | -0.1174 | Check only: ring bypassed |
| R08 | 1 | 1399.99 | 49.042 | 74.46 | 25.418 | 28.1851 | -2.7671 | Check only: drive was slowing itself |
| R14 | 1 | 799.966 | 40.135 | 57.37 | 17.235 | 17.4326 | -0.1976 | Check only: 45 min steps, not quite settled |
| R14 | 2 | 999.98 | 40.065 | 61.106 | 21.041 | 21.0169 | 0.0241 | Check only: 45 min steps, not quite settled |
| R14 | 3 | 1200.02 | 40.103 | 64.711 | 24.608 | 24.6015 | 0.0065 | Check only: 45 min steps, not quite settled |
| R14 | 4 | 1399.99 | 40.131 | 68.255 | 28.124 | 28.185 | -0.061 | Check only: 45 min steps, not quite settled |
| Fit: rise at sea-level air pressure = fixed part + slope x rate |   |   |   |   |   |   |   |   |
| Fixed part, C |   | 3.0973 |   |   |   |   |   |   |
| Slope, C per MB/s |   | 0.0179 |   |   |   |   |   |   |
| Largest miss in the fit, C |   | 0.1035 |   |   |   |   |   |   |
| The rise depends on write rate and not on chamber temperature: 28.2 C at 1,400 MB/s with air at 30, 38, 45 and 50 C. A cartridge warms to within 5% of its final rise in about 24 minutes (time constant 8 minutes), so leg 3 (110 min) reaches its full temperature. Steady values are used on every leg, … |   |   |   |   |   |   |   |   |
| Altitude |   |   |   |   |   |   |   |   |
| The fan runs at a fixed speed, so it moves the same volume of air at any height, but thinner air carries less heat. The rise is scaled up by (1 / air pressure ratio)^n. n = 1 is the safe limit and is used throughout: all the heat leaves in proportion to the mass of air. Textbook values for finned … |   |   |   |   |   |   |   |   |
| n used |   | 1 | Change this and the whole workbook follows |   |   |   |   |   |
| Case |   | Rate MB/s | Bay air C | Pressure ratio | n = 1.0 (used) | n = 0.8 | n = 0.5 | Limit C |
| Leg 3, as asked |   | 1367.68 | 32 | 0.5311 | 83.9831 | 77.8027 | 69.882 | 70.85 |
| Leg 5, as asked |   | 1651.01 | 30 | 0.8166 | 70.0237 | 68.4343 | 66.1677 | 70.85 |
| Leg 3, our offer |   | 935.142 | 32 | 0.5311 | 69.3877 | 64.9425 | 59.2458 | 70.85 |
| Leg 5, our offer |   | 1408.15 | 30 | 0.8166 | 64.6944 | 63.3167 | 61.3519 | 70.85 |
| Reading this table: as asked, leg 3 passes only on the most favourable assumption, and then by 1 C. Our offer passes on all three. |   |   |   |   |   |   |   |   |

**Sheet: Leg by leg**

| R-01 to R-04, leg by leg |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worst point of each leg, cartridge in the state it reaches after normal field reuse. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As asked |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leg | Rate on disk MB/s | Bay air C | Pressure ratio | Rise at ground C | Rise at altitude C | Drive B C | Below slow-down by C | Drive slows? | Recorder can write MB/s | Write rate / data rate | Peak ring | R-01 | R-02 | R-03 | R-04 |
| 1 Ramp, warm-up, cal | 173.315 | 41 | 0.975 | 6.2031 | 6.3624 | 47.3624 | 28.4876 | No | 2094.4 | 12.0844 | 0 | Met | Met | Met | Met |
| 2 Climb and transit out | 173.315 | 38 | 0.5311 | 6.2031 | 11.6807 | 49.6807 | 26.1693 | No | 2094.4 | 12.0844 | 0 | Met | Met | Met | Met |
| 3 High grid | 1367.68 | 32 | 0.5311 | 27.606 | 51.9831 | 83.9831 | -8.1331 | Yes | 1015.6 | 0.7426 | 1 | Not met | Not met | Not met | Not met |
| 4 Descend, reposition | 173.315 | 31 | 0.5311 | 6.2031 | 11.6807 | 42.6807 | 33.1693 | No | 2094.4 | 12.0844 | 0 | Met | Met | Met | Met |
| 5 Low pass | 1651.01 | 30 | 0.8166 | 32.6832 | 40.0237 | 70.0237 | 5.8263 | No | 2094.4 | 1.2686 | 0.868 | Met | Met | Not met | Met |
| 6 Transit home, taxi | 173.315 | 34 | 0.8166 | 6.2031 | 7.5963 | 41.5963 | 34.2537 | No | 2094.4 | 12.0844 | 0 | Met | Met | Met | Met |
| Our offer: B (IR at 75 Hz on high grid) and C (RGB 60% overlap on low pass) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leg | Rate on disk MB/s | Bay air C | Pressure ratio | Rise at ground C | Rise at altitude C | Drive B C | Below slow-down by C | Drive slows? | Recorder can write MB/s | Write rate / data rate | Peak ring | R-01 | R-02 | R-03 | R-04 |
| 1 Ramp, warm-up, cal | 173.315 | 41 | 0.975 | 6.2031 | 6.3624 | 47.3624 | 28.4876 | No | 2094.4 | 12.0844 | 0 | Met | Met | Met | Met |
| 2 Climb and transit out | 173.315 | 38 | 0.5311 | 6.2031 | 11.6807 | 49.6807 | 26.1693 | No | 2094.4 | 12.0844 | 0 | Met | Met | Met | Met |
| 3 High grid | 935.142 | 32 | 0.5311 | 19.855 | 37.3877 | 69.3877 | 6.4623 | No | 2094.4 | 2.2397 | 0.4305 | Met | Met | Met | Met |
| 4 Descend, reposition | 173.315 | 31 | 0.5311 | 6.2031 | 11.6807 | 42.6807 | 33.1693 | No | 2094.4 | 12.0844 | 0 | Met | Met | Met | Met |
| 5 Low pass | 1408.15 | 30 | 0.8166 | 28.3314 | 34.6944 | 64.6944 | 11.1556 | No | 2094.4 | 1.4873 | 0.7196 | Met | Met | Met | Met |
| 6 Transit home, taxi | 173.315 | 34 | 0.8166 | 6.2031 | 7.5963 | 41.5963 | 34.2537 | No | 2094.4 | 12.0844 | 0 | Met | Met | Met | Met |
| Peak ring = \[(data rate - 250 MB/s) x longest stall + one whole RGB frame\] / ring size. A frame enters the ring all at once when its last byte arrives, so one is added (1.2% of the ring). 100% means the ring is full and frames from every sensor are being lost. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leg 3 as asked: once slowed, drive B would settle within a few tenths of a degree of the point where it recovers (next table). Whether it stays slow or comes and goes as in R08, frames would be lost for much of the rest of the leg. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leg 3 as asked, what happens once drive B slows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drive B at start of leg 3 (end of leg 2), C |   |   |   | 49.6807 |   |   |   |   |   |   |   |   |   |   |   |
| Drive B would head for, C |   |   |   | 83.9831 |   |   |   |   |   |   |   |   |   |   |   |
| Minutes until it slows (time constant 8 min) |   |   |   | 11.5142 |   |   |   |   |   |   |   |   |   |   |   |
| Drive B while slowed, C |   |   |   | 72.1026 |   |   |   |   |   |   |   |   |   |   |   |
| Must cool to this before it recovers, C |   |   |   | 71.85 |   |   |   |   |   |   |   |   |   |   |   |
| Share of data lost from then on |   |   |   | 0.2574 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Most it can take**

| The most the recorder can take on each heavy leg |   |   |   |
|---|---|---|---|
| MB/s on disk, with R-01 to R-04 all holding. |   |   |   |
|   | Leg 3 high grid | Leg 5 low pass | Working |
| Bay air, C | 32 | 30 | Highest reading for the leg, Rev 4 |
| Air pressure ratio | 0.5311 | 0.8166 | Standard atmosphere |
| Drive B may reach, C | 70.85 | 70.85 | 349 K less 5 C |
| Rise allowed at ground level, C | 20.6316 | 33.358 | (limit - bay air) x pressure ratio |
| Limit from heat (R-04) | 978.479 | 1688.66 | (rise allowed - fixed part) / slope, sheet Heat |
| Limit from the ring (R-03) | 1457.86 | 1457.86 | (75% of ring - one RGB frame) / longest stall + 250. Without the RGB frame allowance it is 1,477 |
| Limit from write rate (R-02) | 1745.33 | 1745.33 | Field-state write rate / 1.20 |
| MOST IT CAN TAKE | 978.479 | 1457.86 | Lowest of the three |
| What sets it | Heat | Ring |   |
| As asked | 1367.68 | 1651.01 | Sheet Rates |
| over (+) or under (-) | 389.201 | 193.145 |   |
| Our offer | 935.142 | 1408.15 | Sheet Rates |
| over (+) or under (-) | -43.3367 | -49.7047 |   |
| Highest bay air the offer can stand, C | 33.4623 | 36.1556 | Compare with the 32 C and 30 C used. Those are 2025 readings, before the hyperspectral scanner was in the pod |
| Longest stall the offer can ride out inside 75%, s | 18.5108 | 10.9506 | Longest seen: 10.5 s |
| Longest stall before frames are lost, s | 24.7795 | 14.6591 |   |
| RGB frame rate that would just fit on leg 5, fps |   | 1.4456 | With IR, hyperspectral and lidar as asked |
| which is a forward overlap of |   | 0.668 | Overlap = 1 - 0.2 x 2.4 / fps. If the mosaic team pushes back, there is room for about 65% |

**Sheet: Options**

| Every combination of what High Divide could give up |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = given up. Pass means R-01 to R-05 hold on both heavy legs. Heavy legs decide it: the four light legs run at 173 MB/s and pass easily. |   |   |   |   |   |   |   |   |   |   |   |   |
| Combination | A | B | C | D | Leg 3 MB/s | Leg 5 MB/s | Leg 3 drive B C | Leg 5 drive B C | Leg 5 peak ring | Leg 5 write / data | Things given up | Result |
| As asked | 0 | 0 | 0 | 0 | 1367.68 | 1651.01 | 83.9831 | 70.0237 | 0.868 | 1.2686 | 0 | Fail |
| A | 1 | 0 | 0 | 0 | 1367.68 | 1651.01 | 83.9831 | 70.0237 | 0.868 | 1.2686 | 1 | Fail |
| B | 0 | 1 | 0 | 0 | 935.142 | 1651.01 | 69.3877 | 70.0237 | 0.868 | 1.2686 | 1 | Fail |
| C | 0 | 0 | 1 | 0 | 1367.68 | 1408.15 | 83.9831 | 64.6944 | 0.7196 | 1.4873 | 1 | Fail |
| D | 0 | 0 | 0 | 1 | 1367.68 | 1587.01 | 83.9831 | 68.6193 | 0.8289 | 1.3197 | 1 | Fail |
| A + B | 1 | 1 | 0 | 0 | 935.142 | 1651.01 | 69.3877 | 70.0237 | 0.868 | 1.2686 | 2 | Fail |
| A + C | 1 | 0 | 1 | 0 | 1367.68 | 1408.15 | 83.9831 | 64.6944 | 0.7196 | 1.4873 | 2 | Fail |
| A + D | 1 | 0 | 0 | 1 | 1367.68 | 1587.01 | 83.9831 | 68.6193 | 0.8289 | 1.3197 | 2 | Fail |
| B + C | 0 | 1 | 1 | 0 | 935.142 | 1408.15 | 69.3877 | 64.6944 | 0.7196 | 1.4873 | 2 | Pass |
| B + D | 0 | 1 | 0 | 1 | 935.142 | 1587.01 | 69.3877 | 68.6193 | 0.8289 | 1.3197 | 2 | Fail |
| C + D | 0 | 0 | 1 | 1 | 1367.68 | 1344.15 | 83.9831 | 63.29 | 0.6805 | 1.5582 | 2 | Fail |
| A + B + C | 1 | 1 | 1 | 0 | 935.142 | 1408.15 | 69.3877 | 64.6944 | 0.7196 | 1.4873 | 3 | Pass |
| A + B + D | 1 | 1 | 0 | 1 | 935.142 | 1587.01 | 69.3877 | 68.6193 | 0.8289 | 1.3197 | 3 | Fail |
| A + C + D | 1 | 0 | 1 | 1 | 1367.68 | 1344.15 | 83.9831 | 63.29 | 0.6805 | 1.5582 | 3 | Fail |
| B + C + D | 0 | 1 | 1 | 1 | 935.142 | 1344.15 | 69.3877 | 63.29 | 0.6805 | 1.5582 | 3 | Pass |
| A + B + C + D | 1 | 1 | 1 | 1 | 935.142 | 1344.15 | 69.3877 | 63.29 | 0.6805 | 1.5582 | 4 | Pass |
| Fewest that pass: |   | 2 |   |   |   |   |   |   |   |   |   |   |
| B is the only option that touches the high grid in a useful way. On the low pass C is enough on its own and D is not. A changes nothing in any row. B + C is therefore the smallest set. |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns H and I show where drive B would settle if it did not slow first; red is over the 70.9 C limit. Red in column J is over 75%. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Space and life**

| R-05 cartridge space and R-06 drive life |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One standard sortie, recorder running from engine start to shutdown. |   |   |   |   |   |   |
| Leg | Minutes | As asked MB/s | Our offer MB/s | As asked TB | Our offer TB |   |
| 1 Ramp, warm-up, cal | 15 | 173.315 | 173.315 | 0.156 | 0.156 |   |
| 2 Climb and transit out | 30 | 173.315 | 173.315 | 0.312 | 0.312 |   |
| 3 High grid | 110 | 1367.68 | 935.142 | 9.0267 | 6.1719 |   |
| 4 Descend, reposition | 12 | 173.315 | 173.315 | 0.1248 | 0.1248 |   |
| 5 Low pass | 24 | 1651.01 | 1408.15 | 2.3774 | 2.0277 |   |
| 6 Transit home, taxi | 25 | 173.315 | 173.315 | 0.26 | 0.26 |   |
| Whole sortie | 216 |   |   | 12.2568 | 9.0524 |   |
| R-05 |   |   |   |   |   |   |
| Usable space, TB |   |   |   | 14.2827 | 14.2827 | 12.99 TiB = 14.28 TB. Both figures must be in the same unit |
| Filled by one sortie |   |   |   | 0.8582 | 0.6338 | Limit 90% |
| Verdict |   |   |   | Met | Met |   |
| R-06 |   |   |   |   |   |   |
| Written to each drive per sortie, TB |   |   |   | 6.1284 | 4.5262 | Two drives share the data equally |
| After 320 sorties, TB |   |   |   | 1961.1 | 1448.38 | The same cartridge flown every night of both seasons |
| Share of rated endurance |   |   |   | 0.7004 | 0.5173 | Limit 100% of 2,800 TB |
| Verdict |   |   |   | Met | Met |   |
| R-06 cross-check on what counts as a write |   |   |   |   |   |   |
| C4 drive A after R07: written by recorder, TB |   |   |   | 311.24 |   | SMART, data units written |
| C4 drive A after R07: written to flash, TB |   |   |   | 613.29 |   | SMART page 0xCA. On a reused cartridge the drive writes everything twice (2.00 in every such run; 1.02 in R04 on a new one) |
| Drive's own wear figure, % |   |   |   | 11 |   | SMART percentage used |
| Recorder writes as % of 2,800 TB |   |   |   | 0.1112 |   | Rounds down to the drive's own 11% |
| Flash writes as % of 2,800 TB |   |   |   | 0.219 |   | If the rating were on flash writes the drive would read 21%. It reads 11% |
| So the rating is compared with what the recorder writes, not with the doubled flash figure. That is how endurance ratings are normally quoted, and the drive's own wear counter agrees. Worth one line from Kettleman to confirm, because the doubled flash figure would use up the whole rating. |   |   |   |   |   |   |

**Sheet: Loss rate**

| R-07 loss rate |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Recorder-caused loss events per recording hour, 90% confidence. Hours are logged recording time. |   |   |   |   |   |   |   |   |
| Run | Source MB/s | Cart | Firmware | Logged hours | Recorder loss events | Other events | Counts? 1 = yes | Why |
| R01 | max | C1 | 2.1.4 | 1.762 | 0 | 0 | 0 | Ring bypassed |
| R02 | 1000 | C1 | 2.1.4 | 2.5 | 0 | 0 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature |
| R03 | 1200 | C1 | 2.1.4 | 3 | 0 | 0 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature |
| R04 | 1400 | C2 | 2.1.4 | 0.92 | 0 | 0 | 0 | New cartridge, never filled, so no stalls yet |
| R05 | 1400 | C1 | 2.1.4 | 3 | 0 | 0 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature |
| R06 | 1200 | C3 | 2.1.4 | 2 | 0 | 0 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature |
| R07 | 1400 | C4 | 2.0.9 | 2 | 0 | 0 | 0 | Drives on old firmware (slows at 355 K, not 349 K) |
| R08 | 1400 | C1 | 2.1.4 | 1.977 | 5 | 0 | 0 | Drive B slowed itself six times (SMART). Five loss events logged, a sixth slow-down under way at the end. Left out: hotter than the offer allows |
| R09 | 1500 | C2 | 2.1.4 | 3 | 0 | 0 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature |
| R10 | 1200 | C2 | 2.1.4 | 8 | 0 | 0 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature |
| R11 | 1400 | C3 | 2.1.4 | 3 | 0 | 0 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature |
| R12 | 1000 | C3 | 2.1.4 | 9 | 0 | 0 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature |
| R13 | 1500 | C1 | 2.1.4 | 3 | 0 | 1 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature. One event, 1,872 frames: source fiber knocked, link errors logged |
| R14 | 800-1400 | C2 | 2.1.4 | 3 | 0 | 0 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature |
| R15 | 1500 | C4 | 2.0.9 | 2 | 0 | 0 | 0 | Drives on old firmware (slows at 355 K, not 349 K) |
| R16 | 1400 | C3 | 2.1.4 | 3 | 0 | 1 | 1 | Field-like: reused cartridge, current firmware, below slow-down temperature. One break, about 4 min: breaker tripped, lab supply |
| All logged hours |   |   |   |   |   |   | 51.159 |   |
| Hours that count |   |   |   |   |   |   | 42.5 | Reused cartridge, current firmware, ring in use, drives below slow-down |
| Recorder loss events in them |   |   |   |   |   |   | 0 |   |
| Hours needed with no event |   |   |   |   |   |   | 230.258 | Chi-square, 90%: 2.303 x 100 h |
| Hours needed if one event turns up |   |   |   |   |   |   | 388.972 | 3.890 x 100 h |
| What July shows: one event per ... hours at worst |   |   |   |   |   |   | 18.4575 | Need 100 |
| Verdict, both payloads |   |   |   |   |   |   | Not shown |   |
| Further clean hours to run |   |   |   |   |   |   | 187.758 | If High Divide accepts the July hours. If not, all 231 h |
| days on two recorders round the clock |   |   |   |   |   |   | 3.9116 |   |
| Further hours in all if one event turns up |   |   |   |   |   |   | 346.472 |   |
| of the hours that count, on recorder software 3.1.7 |   |   |   |   |   |   | 10.5 | If only 3.2.0 hours are accepted, add these back: about 198 h to run. The plan allows 200 |
| If R08 is counted: hours / events |   |   |   |   |   |   | 44.5 / 5 | One event per this many hours at worst: |
| shown at 90% |   |   |   |   |   |   | 4.7955 | R08 is what happens to a payload that overheats the drives, so it is the warning for leg 3 as asked |

**Sheet: July runs**

| July runs at a glance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From dr8\_runs.db (view v\_run). Peak ring is rebuilt from the byte counters: the log drops rows whenever the ring is over about half full, so its own highest reading is always 50% or less. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | DR-8 | Cart | Source MB/s | Chamber air C | Hours | Written TB | Drive B max C | Highest ring in log | Peak ring rebuilt | Stalls | Longest stall s | Frames lost | Slow-down entries | Flash / recorder writes |
| R01 | 2026-07-13 | 0012 | C1 | max | 25.2216 | 1.7616 | 14.2777 | 75 | - | - | 51 | 10.182 | 0 | 0 | 2.0001 |
| R02 | 2026-07-13 | 0012 | C1 | 1000 | 25.1809 | 2.5 | 9 | 47 | 0.441 | 0.4579 | 49 | 10.4916 | 0 | 0 | 2 |
| R03 | 2026-07-14 | 0012 | C1 | 1200 | 35.2881 | 3 | 12.96 | 61 | 0.5 | 0.5586 | 71 | 10.099 | 0 | 0 | 1.9998 |
| R04 | 2026-07-14 | 0012 | C2 | 1400 | 35.3056 | 0.92 | 4.6369 | 65 | 0 | - | 0 | - | 0 | 0 | 1.0203 |
| R05 | 2026-07-15 | 0012 | C1 | 1400 | 38.4147 | 3 | 15.12 | 68 | 0.498 | 0.696 | 83 | 10.4232 | 0 | 0 | 2 |
| R06 | 2026-07-15 | 0015 | C3 | 1200 | 45.1041 | 2 | 8.64 | 71 | 0.491 | 0.5805 | 48 | 10.5042 | 0 | 0 | 1.9998 |
| R07 | 2026-07-16 | 0015 | C4 | 1400 | 50.0177 | 2 | 10.08 | 80 | 0.499 | 0.6831 | 55 | 10.2175 | 0 | 0 | 2 |
| R08 | 2026-07-16 | 0012 | C1 | 1400 | 49.0915 | 1.9772 | 8.8708 | 77 | 0.499 | 0.69 | 36 | 10.3019 | 376660 | 6 | 1.9999 |
| R09 | 2026-07-17 | 0012 | C2 | 1500 | 35.1971 | 3 | 16.2 | 66 | 0.499 | 0.7424 | 89 | 10.2069 | 0 | 0 | 1.9999 |
| R10 | 2026-07-17 | 0012 | C2 | 1200 | 32.5808 | 8 | 34.5601 | 66 | 0.5 | 0.5756 | 190 | 10.409 | 0 | 0 | 2 |
| R11 | 2026-07-20 | 0015 | C3 | 1400 | 45.1093 | 3 | 15.12 | 75 | 0.5 | 0.7032 | 83 | 10.4963 | 0 | 0 | 2 |
| R12 | 2026-07-20 | 0015 | C3 | 1000 | 35.2054 | 9 | 32.4001 | 58 | 0.423 | 0.4407 | 178 | 10.0997 | 0 | 0 | 2 |
| R13 | 2026-07-21 | 0012 | C1 | 1500 | 25.3077 | 3 | 16.1946 | 56 | 0.497 | 0.7492 | 90 | 10.3087 | 1872 | 0 | 2.0001 |
| R14 | 2026-07-22 | 0012 | C2 | 800-1400 | 40.0998 | 3 | 11.88 | 70 | 0.499 | 0.6634 | 64 | 10.4952 | 0 | 0 | 2 |
| R15 | 2026-07-22 | 0015 | C4 | 1500 | 45.1038 | 2 | 10.8 | 77 | 0.497 | 0.7498 | 59 | 10.2738 | 0 | 0 | 1.9999 |
| R16 | 2026-07-23 | 0015 | C3 | 1400 | 30.204 | 2.9999 | 15.12 | 60 | 0.5 | 0.6964 | 84 | 10.4068 | 0 | 0 | 1.9999 |
| Columns A to P are copied from the database, not recalculated here. Rebuilt peaks do not include the RGB frame allowance because the test source sent small frames only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Assumptions**

| Assumptions and open points |   |
|---|---|
| # | Assumption or open point |
| 1 | Rise at altitude uses the safe limit (n = 1) because the July chamber cannot do altitude. Sheet Heat shows the result for milder assumptions. |
| 2 | Bay air is the highest reading from the 28 flights of 2025. The hyperspectral scanner was not aboard then. If it warms the pod, leg 3 has 1.5 C to spare before R-04 is lost. |
| 3 | Field state means: filled at least once, cleared from the menu, never formatted. The recorder does not tell the drives which space is free, so stalls start at once. The sealed cartridges HD-01 to HD-04 are new and will look better than this for their first 5 TB. |
| 4 | Longest stall is the longest seen, not a guaranteed ceiling. Kettleman gives no figure for stalls. The offer has room for 10.9 s inside 75% and 14.7 s before any loss. |
| 5 | The low pass as asked (1,651 MB/s) has never been run. The test source stops at 1,500 MB/s. |
| 6 | All test frames were small (2.9 MB). RGB frames are 202 MB. One whole frame is allowed for in the ring figure, but the real mix has not been run. |
| 7 | Lidar is 64 MB/s as given in Rev 4. It is not recalculated. |
| 8 | R-01 to R-03 and R-05 are judged at the leg or sortie level. R-07 is judged on test hours, not on calculation. |
| 9 | Hours in R-07: R08 is left out because its drive temperature is above anything the offer allows. Sheet Loss rate shows the result with it in. |
| 10 | Recorder events in R-07 are counted as unbroken groups of log rows in which the dropped-frame count rose. Inside the long log gaps in R08 there may have been more than one break, so five is a minimum. |
| 11 | Writes past one full cartridge in R05, R09 to R13 and R16 (up to 34.6 TB) show that the test source reuses space. A soak can run on without stopping to clear. |

## dr8\_runs.db

[Open the file](output/dr8_runs.db) · SQLite database, 5.4 MB

**Table: source\_file** (51 rows)

| name | sha256 | loaded\_utc |
|---|---|---|
| DR8\_run\_sheet\_2026-07.xlsx | d48b3d139e067e51715841482d4b9ec4051dbf930d9412d77470206b596c6410 | 2026-12-12 04:12:22 |
| LOG\_0219.csv | 7400fe892188e7f8f6fd380efdd56009c7b8512b66faa69b19b37c0bb7cfcc9e | 2026-12-12 04:12:22 |
| LOG\_0220.csv | 9b5fa9272da535fb3592bd1ad56fa94cce98798db63f95725236825d3c37de6f | 2026-12-12 04:12:22 |
| LOG\_0222.csv | 1614320f2aa9130865e4016bf80bb3675faaafbc1657bfa36f5b6dadb2ebdb76 | 2026-12-12 04:12:22 |
| LOG\_0223.csv | cd8ac543cd429ce01fb16bceb7d2f2324725bd38c68d8828259324fc58f847c7 | 2026-12-12 04:12:22 |
| LOG\_0223\_2.csv | 951f4a8e1b053f1c1b37b5a969b1d0370bed2664d786b75b108a76ec6f4124c4 | 2026-12-12 04:12:22 |
| LOG\_0226.csv | e3b9cf81bd675147b53a39e5129cc57ece89f01577fd8c7cec0c522a3c181a0f | 2026-12-12 04:12:22 |
| LOG\_0227.csv | e540b3b554a7a5acd16aa01919eaf6b0f006f5fdc91a3f6f6f1ecc15bde61889 | 2026-12-12 04:12:22 |
| LOG\_0411.csv | 248a43a2c0438b43fd79dbc05db44e68c7ce08c7385339df45a09ee72d33ff05 | 2026-12-12 04:12:22 |
| LOG\_0412.csv | 26b8418761e40cc9c5fdd8363044d3e2fcd5ba871621584fb263f0233a78b76d | 2026-12-12 04:12:22 |
| LOG\_0413.csv | fc4fb780185e014a02256285fdfe9bd84de22b2c4034e782b69a3d4ea7e0b4ef | 2026-12-12 04:12:22 |
| LOG\_0414.csv | 166d99c34b06e5096270345cbb0173bd3e2970880694f0bd39e15079caf4d9ce | 2026-12-12 04:12:22 |
| LOG\_0416.csv | 8ef387ab7b6779548236519cb3128a0507fa3ab65891032bae03afed57158015 | 2026-12-12 04:12:22 |
| LOG\_0418.csv | cf33bd3f3547343b4127ffd76b4f56a57541e169a8c88bd2ac1bb177890b397c | 2026-12-12 04:12:22 |
| LOG\_0419.csv | 1038106115785f23bd444bc03f35f7b271acd8abe1c93e46e7d5625902b099d7 | 2026-12-12 04:12:22 |

… (36 more rows in the original file)

**Table: cartridge** (8 rows)

| cart | drive\_a\_sn | drive\_b\_sn | date\_code | owner | remarks |
|---|---|---|---|---|---|
| C1 | KS26150A0417 | KS26150A0422 | 2615 | Woodley lab | New for this campaign |
| C2 | KS26160A1103 | KS26160A1109 | 2616 | Woodley lab | New for this campaign |
| C3 | KS26160A1131 | KS26160A1140 | 2616 | Woodley lab | New for this campaign |
| C4 | KS25340A0088 | KS25340A0091 | 2534 | Woodley lab | Old engineering cart from 2025, seen a lot of use |
| HD-01 | KS26180B2207 | KS26180B2211 | 2618 | High Divide | Built and sealed 07/29, ships with the recorder |
| HD-02 | KS26180B2216 | KS26180B2220 | 2618 | High Divide | Built and sealed 07/29, ships with the recorder |
| HD-03 | KS26190B2225 | KS26190B2229 | 2619 | High Divide | Built and sealed 07/29, ships with the recorder |
| HD-04 | KS26190B2234 | KS26190B2238 | 2619 | High Divide | Built and sealed 07/29, ships with the recorder |

**Table: run** (16 rows)

| run\_id | date\_local | start\_utc\_ms | stop\_utc\_ms | recorder\_sn | cart | source\_mb\_s | chamber\_set\_c | hk\_logs | sheet\_notes | app\_version | counter\_unit\_bytes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | 2026-07-13 | 1783960800000 | 1783967100000 | 0012 | C1 | max | 25 | LOG\_0411.csv | Raw fill straight to the stripe, ring bypassed, as fast as it will go. Let it run to full. | 3.1.7 | 1024 |
| R02 | 2026-07-13 | 1783973100000 | 1783982100000 | 0012 | C1 | 1000 | 25 | LOG\_0412.csv |   | 3.1.7 | 1024 |
| R03 | 2026-07-14 | 1784045700000 | 1784056500000 | 0012 | C1 | 1200 | 35 | LOG\_0413.csv |   | 3.1.7 | 1024 |
| R04 | 2026-07-14 | 1784063400000 | 1784066700000 | 0012 | C2 | 1400 | 35 | LOG\_0414.csv | New cart out of the box. Short one, had to give the chamber back to production. Ring never moved. | 3.1.7 | 1024 |
| R05 | 2026-07-15 | 1784131500000 | 1784142300000 | 0012 | C1 | 1400 | 35 | LOG\_0416.csv |   | 3.1.7 | 1024 |
| R06 | 2026-07-15 | 1784149200000 | 1784156400000 | 0015 | C3 | 1200 | 45 | LOG\_0219.csv | Filled C3 end to end overnight before this. | 3.1.7 | 1024 |
| R07 | 2026-07-16 | 1784218200000 | 1784225400000 | 0015 | C4 | 1400 | 50 | LOG\_0220.csv | Good hot run. Not a hiccup. | 3.2.0 | 262144 |
| R08 | 2026-07-16 | 1784233800000 | 1784241000000 | 0012 | C1 | 1400 | 49 | LOG\_0418.csv | Kept hiccuping, lots of drops. Reseated C1 after. Suspect the cart latch. | 3.2.0 | 262144 |
| R09 | 2026-07-17 | 1784305200000 | 1784316000000 | 0012 | C2 | 1500 | 35 | LOG\_0419.csv | Filled C2 end to end this morning first. | 3.2.0 | 262144 |
| R10 | 2026-07-17 | 1784334600000 | 1784363400000 | 0012 | C2 | 1200 | 25 then 40 | LOG\_0420.csv | Over Friday night. Chamber steps up to 40 halfway. | 3.2.0 | 262144 |
| R11 | 2026-07-20 | 1784563200000 | 1784574000000 | 0015 | C3 | 1400 | 45 | LOG\_0222.csv |   | 3.2.0 | 262144 |
| R12 | 2026-07-20 | 1784595600000 | 1784628000000 | 0015 | C3 | 1000 | 35 | LOG\_0223.csv, LOG\_0223\_2.csv | Overnight. Export died partway so there are two files. | 3.2.0 | 262144 |
| R13 | 2026-07-21 | 1784654100000 | 1784664900000 | 0012 | C1 | 1500 | 25 | LOG\_0423.csv | Knocked the fiber on the source with my elbow a bit before noon. Plugged straight back in. | 3.2.0 | 262144 |
| R14 | 2026-07-22 | 1784736600000 | 1784747400000 | 0012 | C2 | 800-1400 | 40 | LOG\_0424.csv | Stepped 800/1000/1200/1400, 45 min each. | 3.2.0 | 262144 |
| R15 | 2026-07-22 | 1784754000000 | 1784761200000 | 0015 | C4 | 1500 | 45 | LOG\_0226.csv |   | 3.2.0 | 262144 |

… (1 more rows in the original file)

**Table: hk** (89,629 rows)

| run\_id | ts\_utc\_ms | boot | in\_bytes | out\_bytes | ring\_pct | drive\_a\_c | drive\_b\_c | drop\_frames | link\_err | log\_file |
|---|---|---|---|---|---|---|---|---|---|---|
| R01 | 1783960800117 | 41 | 259999744 | 259999744 | 0 | 29 | 30 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960802033 | 41 | 5199998976 | 5199998976 | 0 | 30 | 30 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960804026 | 41 | 10399998976 | 10399998976 | 0 | 31 | 30 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960806129 | 41 | 15859999744 | 15859999744 | 0 | 30 | 31 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960808110 | 41 | 21059999744 | 21059999744 | 0 | 30 | 31 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960810110 | 41 | 26259999744 | 26259999744 | 0 | 30 | 30 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960812118 | 41 | 31459999744 | 31459999744 | 0 | 30 | 31 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960814137 | 41 | 36659999744 | 36659999744 | 0 | 30 | 32 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960816127 | 41 | 41859999744 | 41859999744 | 0 | 31 | 32 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960818127 | 41 | 47059999744 | 47059999744 | 0 | 30 | 32 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960820037 | 41 | 51999998976 | 51999998976 | 0 | 31 | 32 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960822027 | 41 | 57199998976 | 57199998976 | 0 | 32 | 33 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960824015 | 41 | 62399998976 | 62399998976 | 0 | 32 | 32 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960826036 | 41 | 67599998976 | 67599998976 | 0 | 31 | 33 | 0 | 0 | LOG\_0411.csv |
| R01 | 1783960828005 | 41 | 72800000000 | 72800000000 | 0 | 31 | 32 | 0 | 0 | LOG\_0411.csv |

… (89,614 more rows in the original file)

**Table: chamber** (3,730 rows)

| ts\_utc\_ms | set\_c | actual\_c | comp\_pct | alarm |
|---|---|---|---|---|
| 1783959017000 | 25 | 23.9 | 36 |   |
| 1783959077000 | 25 | 24.3 | 39 |   |
| 1783959137000 | 25 | 23.9 | 37 |   |
| 1783959197000 | 25 | 24.1 | 37 |   |
| 1783959257000 | 25 | 24 | 38 |   |
| 1783959317000 | 25 | 24.3 | 43 |   |
| 1783959377000 | 25 | 24.4 | 39 |   |
| 1783959437000 | 25 | 24.2 | 46 |   |
| 1783959497000 | 25 | 24.2 | 41 |   |
| 1783959557000 | 25 | 24.5 | 33 |   |
| 1783959617000 | 25 | 24.5 | 34 |   |
| 1783959677000 | 25 | 24.7 | 36 |   |
| 1783959737000 | 25 | 24.8 | 29 |   |
| 1783959797000 | 25 | 24.7 | 33 |   |
| 1783959857000 | 25 | 24.9 | 28 |   |

… (3,715 more rows in the original file)

**Table: smart** (64 rows)

| run\_id | phase | position | captured\_utc\_ms | drive\_sn | firmware | temp\_k | percent\_used | host\_bytes\_written | nand\_bytes\_written | power\_cycles | unsafe\_shutdowns | media\_errors | tmt1\_k | tmt2\_k | mxtmt\_k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | pre | A | 1783960440000 | KS26150A0417 | 2.1.4 | 302 | 0 | 9999872000 | 19327352832 | 6 | 0 | 0 | 349 | 355 | 349 |
| R01 | pre | B | 1783960440000 | KS26150A0422 | 2.1.4 | 303 | 0 | 9999872000 | 19327352832 | 6 | 0 | 0 | 349 | 355 | 349 |
| R01 | post | A | 1783967340000 | KS26150A0417 | 2.1.4 | 331 | 0 | 7150019584000 | 14300093612032 | 6 | 0 | 0 | 349 | 355 | 349 |
| R01 | post | B | 1783967340000 | KS26150A0422 | 2.1.4 | 337 | 0 | 7150162944000 | 14300093612032 | 6 | 0 | 0 | 349 | 355 | 349 |
| R02 | pre | A | 1783972740000 | KS26150A0417 | 2.1.4 | 302 | 0 | 7150019584000 | 14300093612032 | 7 | 0 | 0 | 349 | 355 | 349 |
| R02 | pre | B | 1783972740000 | KS26150A0422 | 2.1.4 | 303 | 0 | 7150162944000 | 14300093612032 | 7 | 0 | 0 | 349 | 355 | 349 |
| R02 | post | A | 1783982340000 | KS26150A0417 | 2.1.4 | 314 | 0 | 11650019840000 | 23300197580800 | 7 | 0 | 0 | 349 | 355 | 349 |
| R02 | post | B | 1783982340000 | KS26150A0422 | 2.1.4 | 317 | 0 | 11650252800000 | 23300197580800 | 7 | 0 | 0 | 349 | 355 | 349 |
| R03 | pre | A | 1784045340000 | KS26150A0417 | 2.1.4 | 312 | 0 | 11650019840000 | 23300197580800 | 8 | 0 | 0 | 349 | 355 | 349 |
| R03 | pre | B | 1784045340000 | KS26150A0422 | 2.1.4 | 313 | 0 | 11650252800000 | 23300197580800 | 8 | 0 | 0 | 349 | 355 | 349 |
| R03 | post | A | 1784056740000 | KS26150A0417 | 2.1.4 | 327 | 0 | 18130019840000 | 36259187654656 | 8 | 0 | 0 | 349 | 355 | 349 |
| R03 | post | B | 1784056740000 | KS26150A0422 | 2.1.4 | 331 | 0 | 18130382336000 | 36259187654656 | 8 | 0 | 0 | 349 | 355 | 349 |
| R04 | pre | A | 1784063040000 | KS26160A1103 | 2.1.4 | 312 | 0 | 9999872000 | 19327352832 | 7 | 0 | 0 | 349 | 355 | 349 |
| R04 | pre | B | 1784063040000 | KS26160A1109 | 2.1.4 | 313 | 0 | 9999872000 | 19327352832 | 7 | 0 | 0 | 349 | 355 | 349 |
| R04 | post | A | 1784066940000 | KS26160A1103 | 2.1.4 | 330 | 0 | 2328469504000 | 2384780591104 | 7 | 0 | 0 | 349 | 355 | 349 |

… (49 more rows and more columns in the original file)

**Table: stall** (1,230 rows)

| run\_id | start\_utc\_ms | source\_mb\_s | duration\_s | peak\_ring\_pct | logged\_ring\_pct | longest\_log\_gap\_s | drive\_b\_c | kind |
|---|---|---|---|---|---|---|---|---|
| R01 | 1783962788120 | 2300 | 9.1045 |   |   | 2.023 | 73 | raw fill |
| R01 | 1783962872131 | 2300 | 8.1888 |   |   | 2.016 | 73 | raw fill |
| R01 | 1783962952107 | 2300 | 7.4112 |   |   | 2.009 | 72 | raw fill |
| R01 | 1783963038115 | 2300 | 6.9966 |   |   | 2.024 | 70 | raw fill |
| R01 | 1783963124109 | 2300 | 8.5325 |   |   | 2.027 | 70 | raw fill |
| R01 | 1783963212124 | 2300 | 9.109 |   |   | 2.022 | 69 | raw fill |
| R01 | 1783963300101 | 2300 | 9.909 |   |   | 2.024 | 69 | raw fill |
| R01 | 1783963390109 | 2300 | 8.3123 |   |   | 2.007 | 69 | raw fill |
| R01 | 1783963470134 | 2300 | 8.4708 |   |   | 2.004 | 68 | raw fill |
| R01 | 1783963560108 | 2300 | 9.1101 |   |   | 2.009 | 68 | raw fill |
| R01 | 1783963640118 | 2300 | 7.6213 |   |   | 2.014 | 67 | raw fill |
| R01 | 1783963726112 | 2300 | 9.0067 |   |   | 2.022 | 67 | raw fill |
| R01 | 1783963814116 | 2300 | 9.4202 |   |   | 2.028 | 66 | raw fill |
| R01 | 1783963894126 | 2300 | 9.6708 |   |   | 2.009 | 67 | raw fill |
| R01 | 1783963984136 | 2300 | 9.4753 |   |   | 2.039 | 66 | raw fill |

… (1,215 more rows in the original file)

**Table: loss\_event** (7 rows)

| run\_id | start\_utc\_ms | end\_utc\_ms | frames\_lost | link\_errors | drive\_b\_c | cause | recorder\_fault |
|---|---|---|---|---|---|---|---|
| R08 | 1784235132137 | 1784235688112 | 72920 | 0 | 76 | ring full, drive throttled on temperature | 1 |
| R08 | 1784236276133 | 1784236814107 | 71638 | 0 | 76 | ring full, drive throttled on temperature | 1 |
| R08 | 1784237388131 | 1784237952123 | 75409 | 0 | 76 | ring full, drive throttled on temperature | 1 |
| R08 | 1784238548105 | 1784239124007 | 77920 | 0 | 76 | ring full, drive throttled on temperature | 1 |
| R08 | 1784239728003 | 1784240314009 | 78773 | 0 | 76 | ring full, drive throttled on temperature | 1 |
| R13 | 1784660220013 | 1784660224027 | 1872 | 12 | 56 | input link (counted by the receiver) | 0 |
| R16 | 1784829020037 | 1784829272111 |   | 0 | 58 | recorder lost supply and restarted; see run notes | 0 |

**Table: run\_step** (20 rows)

| run\_id | step | start\_utc\_ms | minutes | chamber\_set\_c | rate\_mb\_s | inlet\_c | drive\_a\_c | drive\_b\_c | rise\_a\_c | rise\_b\_c |
|---|---|---|---|---|---|---|---|---|---|---|
| R01 | 1 | 1783960800117 | 105.698 | 25 | 2102.97 | 25.2883 | 59.4444 | 65.9533 | 34.1561 | 40.665 |
| R02 | 1 | 1783973100136 | 149.998 | 25 | 999.98 | 25.1651 | 42.8886 | 46.1759 | 17.7235 | 21.0108 |
| R03 | 1 | 1784045700123 | 179.998 | 35 | 1200.02 | 35.2838 | 55.9889 | 59.8867 | 20.7051 | 24.6029 |
| R04 | 1 | 1784063400105 | 55.2001 | 35 | 1400.02 | 35.3168 | 58.9446 | 63.3991 | 23.6278 | 28.0824 |
| R05 | 1 | 1784131500128 | 179.998 | 35 | 1399.99 | 38.4387 | 62.087 | 66.6522 | 23.6483 | 28.2135 |
| R06 | 1 | 1784149200117 | 119.998 | 45 | 1200.03 | 45.0784 | 65.8311 | 69.7444 | 20.7527 | 24.666 |
| R07 | 1 | 1784218200125 | 119.998 | 50 | 1399.99 | 50.0134 | 73.7392 | 78.1905 | 23.7258 | 28.177 |
| R08 | 1 | 1784233800116 | 118.632 | 49 | 1399.99 | 49.0415 | 70.4267 | 74.46 | 21.3851 | 25.4185 |
| R09 | 1 | 1784305200118 | 179.998 | 35 | 1500.02 | 35.222 | 60.4111 | 65.1894 | 25.1891 | 29.9674 |
| R10 | 1 | 1784334600103 | 240.265 | 25 | 1199.99 | 25.2034 | 45.8911 | 49.8311 | 20.6877 | 24.6277 |
| R10 | 2 | 1784349018025 | 239.702 | 40 | 1200.01 | 40.2223 | 60.8847 | 64.8137 | 20.6624 | 24.5914 |
| R11 | 1 | 1784563200106 | 179.999 | 45 | 1399.98 | 45.101 | 68.8215 | 73.3227 | 23.7205 | 28.2216 |
| R12 | 1 | 1784595600124 | 540 | 35 | 1000.01 | 35.1835 | 52.8492 | 56.1707 | 17.6657 | 20.9872 |
| R13 | 1 | 1784654100122 | 179.999 | 25 | 1499.97 | 25.3084 | 50.4988 | 55.2979 | 25.1904 | 29.9895 |
| R14 | 1 | 1784736600121 | 45.0003 | 40 | 799.966 | 40.1345 | 54.6526 | 57.3697 | 14.5181 | 17.2352 |

… (5 more rows in the original file)

**Table: run\_summary** (16 rows)

| run\_id | logged\_hours | host\_tb | mean\_rate\_mb\_s | rate\_after\_first\_stall\_mb\_s | inlet\_c | max\_drive\_a\_c | max\_drive\_b\_c | logged\_ring\_max\_pct | rebuilt\_ring\_peak\_pct | stalls | longest\_stall\_s | frames\_lost | link\_errors | reboots | firmware |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | 1.7616 | 14.2777 | 2251.33 | 2094.43 | 25.2216 | 67 | 75 | 0 |   | 51 | 10.182 | 0 | 0 | 0 | 2.1.4 |
| R02 | 2.5 | 9 | 1000.01 |   | 25.1809 | 44 | 47 | 44.1 | 45.7866 | 49 | 10.4916 | 0 | 0 | 0 | 2.1.4 |
| R03 | 3 | 12.96 | 1200.01 |   | 35.2881 | 57 | 61 | 50 | 55.8622 | 71 | 10.099 | 0 | 0 | 0 | 2.1.4 |
| R04 | 0.92 | 4.6369 | 1400.04 |   | 35.3056 | 60 | 65 | 0 |   | 0 |   | 0 | 0 | 0 | 2.1.4 |
| R05 | 3 | 15.12 | 1400.01 |   | 38.4147 | 63 | 68 | 49.8 | 69.605 | 83 | 10.4232 | 0 | 0 | 0 | 2.1.4 |
| R06 | 2 | 8.64 | 1200.02 |   | 45.1041 | 67 | 71 | 49.1 | 58.0486 | 48 | 10.5042 | 0 | 0 | 0 | 2.1.4 |
| R07 | 2 | 10.08 | 1400.02 |   | 50.0177 | 75 | 80 | 49.9 | 68.3107 | 55 | 10.2175 | 0 | 0 | 0 | 2.0.9 |
| R08 | 1.9772 | 8.8708 | 1246.27 |   | 49.0915 | 72 | 77 | 49.9 | 69.0047 | 36 | 10.3019 | 376660 | 0 | 0 | 2.1.4 |
| R09 | 3 | 16.2 | 1500.01 |   | 35.1971 | 61 | 66 | 49.9 | 74.2418 | 89 | 10.2069 | 0 | 0 | 0 | 2.1.4 |
| R10 | 8 | 34.5601 | 1200 |   | 32.5808 | 62 | 66 | 50 | 57.5606 | 190 | 10.409 | 0 | 0 | 0 | 2.1.4 |
| R11 | 3 | 15.12 | 1400.01 |   | 45.1093 | 70 | 75 | 50 | 70.3239 | 83 | 10.4963 | 0 | 0 | 0 | 2.1.4 |
| R12 | 9 | 32.4001 | 1000 |   | 35.2054 | 54 | 58 | 42.3 | 44.0732 | 178 | 10.0997 | 0 | 0 | 0 | 2.1.4 |
| R13 | 3 | 16.1946 | 1499.51 |   | 25.3077 | 52 | 56 | 49.7 | 74.9193 | 90 | 10.3087 | 1872 | 12 | 0 | 2.1.4 |
| R14 | 3 | 11.88 | 1100.01 |   | 40.0998 | 65 | 70 | 49.9 | 66.3425 | 64 | 10.4952 | 0 | 0 | 0 | 2.1.4 |
| R15 | 2 | 10.8 | 1500.03 |   | 45.1038 | 71 | 77 | 49.7 | 74.9757 | 59 | 10.2738 | 0 | 0 | 0 | 2.0.9 |

… (1 more rows and more columns in the original file)

## load\_dr8\_runs.py

[Open the file](output/load_dr8_runs.py) · Python code, 22 KB

```
#!/usr/bin/env python3
"""
load_dr8_runs.py - load DR-8 characterization runs into one SQLite database.

USE
    python load_dr8_runs.py --inputs FOLDER --db dr8_runs.db

FOLDER holds, under any file name that matches:
    *run_sheet*.xlsx        sheets "Runs" and "Cartridges", headers on the row that starts "Run" / "Cart"
    *.zip and/or *.csv      housekeeping logs (LOG_nnnn.csv), named in the run sheet's "HK log" column
    *.zip and/or *.json     SMART captures, named <Run>_pre.json and <Run>_post.json
    *chamber*.csv           TC-27 export

TO ADD RUNS LATER
    Keep numbering on from the last run (R17, R18 ...), put the new run sheet, logs, SMART files and
    chamber export in a folder and run the same command against the same .db. Existing runs stay put.
    Loading a run again replaces it. The script stops, and changes nothing, if a run number is reused
    for a different date, a log is missing, or a log header is not one it knows.

WHAT IT PUTS RIGHT ON THE WAY IN (each was wrong or different in the July raw files)
    * Byte counters: app 3.1.x logs in KiB, 3.2.0 in 256 KiB blocks. The unit is read from each log
      header and everything is stored in bytes.
    * Clocks: logs are UTC, the chamber is fixed at UTC-08:00, the run sheet and SMART files are Van
      Nuys wall clock (UTC-07:00 in July). All are stored as UTC milliseconds.
    * A run split over two overlapping export files is merged; repeated rows are dropped.
    * Counters restart at zero when the recorder reboots. Totals are added up boot by boot.
    * Ring peaks: housekeeping gives way to the data path, so rows go missing whenever the ring is more
      than about half full. ring_pct in the log is therefore NOT the peak. The peak is rebuilt from
      the byte counters either side of each stall (table "stall").

Needs Python 3.9+, pandas, numpy, openpyxl.
"""
import argparse, hashlib, io, json, re, sqlite3, sys, zipfile
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np, pandas as pd, openpyxl

LAB_TZ       = ZoneInfo("America/Los_Angeles")
RING_BYTES   = 16 * 2**30        # ICD-0082 section 1
CART_BYTES   = 12.99 * 2**40     # ICD-0082 section 1, 12.99 TiB
NVME_UNIT    = 512_000           # NVMe "data unit" = 1000 x 512 bytes
STALL_RATE   = 250e6             # bytes/s that still reach the drives in a stall (seen in every run)
DRAIN_RATE   = 2300e6            # bytes/s the drives take between stalls, once the fast region is used up
SETTLE_S     = 900               # steady temperatures are averaged over the last 15 min of each step

SCHEMA = """
CREATE TABLE IF NOT EXISTS source_file(
  name TEXT PRIMARY KEY, sha256 TEXT, loaded_utc TEXT);
CREATE TABLE IF NOT EXISTS cartridge(
  cart TEXT PRIMARY KEY, drive_a_sn TEXT, drive_b_sn TEXT, date_code TEXT, owner TEXT, remarks TEXT);
CREATE TABLE IF NOT EXISTS run(
  run_id TEXT PRIMARY KEY, date_local TEXT, start_utc_ms INTEGER, stop_utc_ms INTEGER, recorder_sn TEXT,
  cart TEXT REFERENCES cartridge(cart), source_mb_s TEXT, chamber_set_c TEXT, hk_logs TEXT, sheet_notes TEXT,
  app_version TEXT, counter_unit_bytes INTEGER);
CREATE TABLE IF NOT EXISTS hk(
  run_id TEXT REFERENCES run(run_id), ts_utc_ms INTEGER, boot INTEGER, in_bytes INTEGER, out_bytes INTEGER,
  ring_pct REAL, drive_a_c REAL, drive_b_c REAL, drop_frames INTEGER, link_err INTEGER, log_file TEXT,
  PRIMARY KEY(run_id, ts_utc_ms)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS chamber(
  ts_utc_ms INTEGER PRIMARY KEY, set_c REAL, actual_c REAL, comp_pct REAL, alarm TEXT);
CREATE TABLE IF NOT EXISTS smart(
  run_id TEXT REFERENCES run(run_id), phase TEXT, position TEXT, captured_utc_ms INTEGER, drive_sn TEXT,
  firmware TEXT, temp_k INTEGER, percent_used INTEGER, host_bytes_written INTEGER, nand_bytes_written INTEGER,
  power_cycles INTEGER, unsafe_shutdowns INTEGER, media_errors INTEGER, tmt1_k INTEGER, tmt2_k INTEGER,
  mxtmt_k INTEGER, tmt1_count INTEGER, tmt2_count INTEGER, tmt1_seconds INTEGER, tmt2_seconds INTEGER,
  PRIMARY KEY(run_id, phase, position));
-- worked out by this script from the tables above -------------------------------------------------------
CREATE TABLE IF NOT EXISTS stall(
  run_id TEXT REFERENCES run(run_id), start_utc_ms INTEGER, source_mb_s REAL, duration_s REAL,
  peak_ring_pct REAL, logged_ring_pct REAL, longest_log_gap_s REAL, drive_b_c REAL, kind TEXT,
  PRIMARY KEY(run_id, start_utc_ms));
CREATE TABLE IF NOT EXISTS loss_event(
  run_id TEXT REFERENCES run(run_id), start_utc_ms INTEGER, end_utc_ms INTEGER, frames_lost INTEGER,
  link_errors INTEGER, drive_b_c REAL, cause TEXT, recorder_fault INTEGER,
  PRIMARY KEY(run_id, start_utc_ms));
CREATE TABLE IF NOT EXISTS run_step(
  run_id TEXT REFERENCES run(run_id), step INTEGER, start_utc_ms INTEGER, minutes REAL, chamber_set_c REAL,
  rate_mb_s REAL, inlet_c REAL, drive_a_c REAL, drive_b_c REAL, rise_a_c REAL, rise_b_c REAL,
  PRIMARY KEY(run_id, step));
CREATE TABLE IF NOT EXISTS run_summary(
  run_id TEXT PRIMARY KEY REFERENCES run(run_id), logged_hours REAL, host_tb REAL, mean_rate_mb_s REAL,
  rate_after_first_stall_mb_s REAL, inlet_c REAL, max_drive_a_c REAL, max_drive_b_c REAL,
  logged_ring_max_pct REAL, rebuilt_ring_peak_pct REAL, stalls INTEGER, longest_stall_s REAL,
  frames_lost INTEGER, link_errors INTEGER, reboots INTEGER, firmware TEXT, tmt1_k INTEGER,
  throttle_entries INTEGER, throttle_seconds INTEGER, nand_per_host REAL, cart_state TEXT,
  recorder_loss_events INTEGER, counts_for_r07 INTEGER, why TEXT);
CREATE VIEW IF NOT EXISTS v_run AS
  SELECT r.run_id, r.date_local, r.recorder_sn, r.cart, r.source_mb_s, r.chamber_set_c, r.app_version,
         s.logged_hours, s.host_tb, s.mean_rate_mb_s, s.rate_after_first_stall_mb_s, s.inlet_c, s.max_drive_a_c,
         s.max_drive_b_c, s.logged_ring_max_pct, s.rebuilt_ring_peak_pct, s.stalls, s.longest_stall_s, s.frames_lost,
         s.link_errors, s.reboots, s.firmware, s.tmt1_k, s.throttle_entries, s.throttle_seconds, s.nand_per_host,
         s.cart_state, s.recorder_loss_events, s.counts_for_r07, s.why, r.sheet_notes FROM run r JOIN run_summary s USING(run_id);
CREATE VIEW IF NOT EXISTS v_hk AS
  SELECT h.*, datetime(h.ts_utc_ms/1000,'unixepoch') AS ts_utc,
         (SELECT c.actual_c FROM chamber c WHERE c.ts_utc_ms<=h.ts_utc_ms ORDER BY c.ts_utc_ms DESC LIMIT 1) AS inlet_c
  FROM hk h;
"""

class LoadError(Exception): pass

# ---------------------------------------------------------------- finding and reading files
def gather(folder):
    """{file name: bytes} for everything in the folder and in any zip inside it."""
    out = {}
    def put(name, data):
        if name in out and out[name] != data:
            raise LoadError(f"two different files are both called {name}")
        out[name] = data
    for p in sorted(Path(folder).rglob("*")):
        if not p.is_file(): continue
        if p.suffix.lower() == ".zip":
            with zipfile.ZipFile(p) as z:
                for i in z.infolist():
                    if not i.is_dir(): put(Path(i.filename).name, z.read(i))
        put(p.name, p.read_bytes())
    return out

def table(ws, first):
    rows = list(ws.iter_rows(values_only=True))
    h = next((i for i, r in enumerate(rows) if r and r[0] == first), None)
    if h is None: raise LoadError(f'no header row starting "{first}" on sheet {ws.title}')
    head = [str(c).strip() for c in rows[h] if c is not None]
    for r in rows[h + 1:]:
        if r[0] is None or not any(c is not None for c in r[1:]): break
        yield dict(zip(head, r))

def local_ms(date, hhmm):
    t = pd.Timestamp(f"{date} {hhmm}").tz_localize(LAB_TZ)
    return int(t.timestamp() * 1000)

def read_hk(name, data):
    lines = data.decode("utf-8-sig").splitlines()
    head = " ".join(l for l in lines[:5] if l.startswith("#"))
    m = re.search(r"units of (\d+) KiB", head); sn = re.search(r"unit SN (\d+)", head); app = re.search(r"app ([\d.]+)", head)
    if not (m and sn and app): raise LoadError(f"{name}: header does not give unit, serial number and app version")
    unit = int(m.group(1)) * 1024
    d = pd.read_csv(io.StringIO("\n".join(l for l in lines if not l.startswith("#"))))
    inc = [c for c in d if c.startswith("in_")]; outc = [c for c in d if c.startswith("out_")]
    if len(inc) != 1 or len(outc) != 1: raise LoadError(f"{name}: cannot find the in/out byte counters")
    expect = {1024: "kib", 262144: "blk"}.get(unit)
    if expect is None or not inc[0].endswith(expect): raise LoadError(f"{name}: header unit and column {inc[0]} disagree")
    d = d.rename(columns={inc[0]: "in_bytes", outc[0]: "out_bytes", "ts_ms": "ts", "tA": "a", "tB": "b",
                          "drop_frames": "drop", "ring_pct": "ring"})
    d["in_bytes"] *= unit; d["out_bytes"] *= unit; d["ring"] = d["ring"].abs(); d["log_file"] = name
    return d, unit, sn.group(1), app.group(1)

def read_chamber(name, data):
    txt = data.decode("utf-8-sig").splitlines()
    k = next(i for i, l in enumerate(txt) if l.startswith("Date,"))
    m = re.search(r"UTC([+-]\d\d):(\d\d)", " ".join(txt[:k]))
    if not m: raise LoadError(f"{name}: export header does not state the clock offset")
    off = int(m.group(1)) * 3600 + (1 if m.group(1)[0] == "+" else -1) * int(m.group(2)) * 60
    c = pd.read_csv(io.StringIO("\n".join(txt[k:])))
    t = pd.to_datetime(c["Date"] + " " + c["Time"], format="%m/%d/%Y %H:%M:%S")
    c["ts"] = ((t - pd.Timestamp("1970-01-01")).dt.total_seconds() - off).astype("int64") * 1000
    return c

def read_smart(run_id, phase, data):
    j = json.loads(data); d8, t8 = j["captured_local"].split(); rows = []
    for pos, d in zip("AB", j["drives"]):
        f = d["features"]["0x10_hctm"]
        rows.append((run_id, phase, pos, local_ms(d8, t8), d["serial_number"], d["firmware_rev"], d["temperature"],
            d["percent_used"], d["data_units_written"] * NVME_UNIT, d["vendor_0xca"]["nand_bytes_written_gib"] * 2**30,
            d["power_cycles"], d["unsafe_shutdowns"], d["media_errors"], f["tmt1"], f["tmt2"], d["id_ctrl"]["mxtmt"],
            d["thm_temp1_trans_count"], d["thm_temp2_trans_count"], d["thm_temp1_total_time"], d["thm_temp2_total_time"]))
    return j["recorder"], j["cartridge"], rows

# ---------------------------------------------------------------- working things out
def find_stalls(d, raw_fill, throttled_run, tmt1_k):
    """Each stall: the drives drop to about 250 MB/s for several seconds, then catch up at about 2,300.
    A drive slowed by heat takes about 1,035 MB/s instead; those spells are marked 'drive throttled'.
    With the ring in use, duration and peak come from two points: one while the ring is filling and one
    while it is draining.  No row has to be present at the peak itself."""
    t = d.ts.values / 1000; i = d.in_bytes.values.astype(float); o = d.out_bytes.values.astype(float)
    occ = i - o; boot = d.boot.values; n = len(d); ev = []; k = 1
    if raw_fill:                                    # ring bypassed: measure the shortfall in the write rate
        r = np.r_[np.nan, np.diff(o) / np.diff(t)]
        while k < n:
            if r[k] < 0.9 * DRAIN_RATE:
                j = k
                while j + 1 < n and r[j + 1] < 0.9 * DRAIN_RATE: j += 1
                dur = (DRAIN_RATE * (t[j] - t[k-1]) - (o[j] - o[k-1])) / (DRAIN_RATE - STALL_RATE)
                if dur > 2.5 and j < n - 1:
                    ev.append((k - 1, t[k-1], DRAIN_RATE / 1e6, dur, None, None, float(np.diff(t[k-1:j+1]).max()), d.b.values[k], "raw fill"))
                k = j + 1
            else: k += 1
        return ev
    while k < n:
        if boot[k] != boot[k-1] or not (occ[k] > 5e6 and occ[k-1] <= 5e6): k += 1; continue
        j = k
        while j < n and occ[j] > 5e6 and boot[j] == boot[k]: j += 1
        last = min(j, n - 1); src = np.median(np.diff(i[max(0, k-30):k+1]) / np.diff(t[max(0, k-30):k+1]))
        gap = float(np.diff(t[k-1:last+1]).max()); logged = float(d.ring.values[k:j].max())
        rates = np.diff(o[k-1:j]) / np.diff(t[k-1:j])
        slow = throttled_run and d.b.values[max(0,k-3):j].max() >= tmt1_k - 274 and (
            ((rates > 1000e6) & (rates < 1070e6)).sum() >= 3 or gap > 60)
        fall = [m for m in range(k + 1, j) if (o[m] - o[m-1]) / (t[m] - t[m-1]) > 0.96 * DRAIN_RATE]
        dur = peak = None; ts = t[k-1]
        if not slow and fall and t[k] - t[k-1] < 2.5:
            m = fall[0]; ts = t[k] - occ[k] / (src - STALL_RATE)
            dur = (occ[m] + (DRAIN_RATE - src) * (t[m] - ts)) / (DRAIN_RATE - STALL_RATE)
            peak = max((src - STALL_RATE) * dur / RING_BYTES * 100, logged)
        ev.append((k, ts, src / 1e6, dur, peak, logged, gap, d.b.values[k], "drive throttled" if slow else "normal"))
        k = j + 1
    return ev

def analyse(cur, run_id, d, ch, smart, source, sheet):
    src_txt = str(source); raw_fill = src_txt.strip().lower() == "max"
    pre = {r[2]: r for r in smart if r[1] == "pre"}; post = {r[2]: r for r in smart if r[1] == "post"}
    thr_n = max(post[p][16] - pre[p][16] for p in "AB"); thr_s = max(post[p][18] - pre[p][18] for p in "AB")
    host = sum(post[p][8] - pre[p][8] for p in "AB"); nand = sum(post[p][9] - pre[p][9] for p in "AB")
    d = d.reset_index(drop=True); ts = d.ts.values; dt = np.r_[0, np.diff(ts) / 1000]; same = np.r_[False, np.diff(d.boot.values) == 0]
    d["inlet"] = np.interp(ts, ch.ts.values, ch.PV_C.values); near = np.clip(np.searchsorted(ch.ts.values, ts, "right") - 1, 0, len(ch) - 1)
    d["set_c"] = ch.SP_C.values[near]
    if (np.abs(ch.ts.values[near] - ts) > 180_000).any(): raise LoadError(f"{run_id}: chamber export does not cover the whole run")
    hours = dt[same].sum() / 3600
    per_boot = d.groupby("boot"); tot_out = per_boot.out_bytes.max().sum()
    if abs(tot_out - host) > 0.01 * host: print(f"  warning {run_id}: log says {tot_out/1e12:.2f} TB written, drives say {host/1e12:.2f} TB")
    # stalls
    tmt = min(pre[p][13] for p in "AB"); ev = find_stalls(d, raw_fill, thr_n > 0, tmt)
    cur.executemany("INSERT INTO stall VALUES(?,?,?,?,?,?,?,?,?)", [(run_id, int(e[1] * 1000), e[2], e[3], e[4], e[5], e[6], float(e[7]), e[8]) for e in ev])
    durs = [e[3] for e in ev if e[3]]; peaks = [e[4] for e in ev if e[4]]
    # loss events: unbroken groups of rows in which drop_frames went up
    dd = np.r_[0, np.diff(d["drop"].values)]; dl = np.r_[0, np.diff(d.link_err.values)]; k = 1; rec_ev = 0
    while k < len(d):
        if same[k] and dd[k] > 0:
            j = k
            while j + 1 < len(d) and same[j+1] and dd[j+1] > 0: j += 1
            le = int(dl[k:j+1].sum()); fault = 0 if le else 1; rec_ev += fault
            cause = "input link (counted by the receiver)" if le else ("ring full, drive throttled on temperature" if thr_n else "ring full")
            cur.execute("INSERT INTO loss_event VALUES(?,?,?,?,?,?,?,?)", (run_id, int(ts[k-1]), int(ts[j]), int(dd[k:j+1].sum()), le, float(d.b[max(0,k-3):j+1].max()), cause, fault))
            k = j + 1
        elif not same[k]:
            cur.execute("INSERT INTO loss_event VALUES(?,?,?,?,?,?,?,?)", (run_id, int(ts[k-1]), int(ts[k]), None, 0, float(d.b[k-1]), "recorder lost supply and restarted; see run notes", 0)); k += 1
        else: k += 1
    # steps of constant chamber set point and source rate
    key = d.set_c.ne(d.set_c.shift()).cumsum()
    if re.fullmatch(r"\d+\s*-\s*\d+", src_txt):
        r = np.r_[np.nan, np.diff(d.in_bytes.values) / np.diff(ts) / 1e3]
        lev = pd.Series(r).rolling(31, center=True, min_periods=5).median().div(50).round().mul(50)
        key = key.astype(str) + "/" + lev.astype(str)
    grp = (key != key.shift()).cumsum(); no = 0
    for _, s in d.groupby(grp):
        if (s.ts.iloc[-1] - s.ts.iloc[0]) / 1000 < 1200: continue
        no += 1; e = s[s.ts >= s.ts.iloc[-1] - SETTLE_S * 1000]
        rate = (e.in_bytes.iloc[-1] - e.in_bytes.iloc[0]) / (e.ts.iloc[-1] - e.ts.iloc[0]) / 1e3
        cur.execute("INSERT INTO run_step VALUES(?,?,?,?,?,?,?,?,?,?,?)", (run_id, no, int(s.ts.iloc[0]), (s.ts.iloc[-1]-s.ts.iloc[0])/6e4, float(s.set_c.iloc[-1]), float(rate),
            float(e.inlet.mean()), float(e.a.mean()), float(e.b.mean()), float((e.a-e.inlet).mean()), float((e.b-e.inlet).mean())))
    # summary and whether the run's hours count as evidence for the loss rate
    fresh = sum(pre[p][8] for p in "AB") < 0.95 * CART_BYTES
    fw = "/".join(sorted({pre[p][5] for p in "AB"}))
    after = None
    if raw_fill and ev:
        a = ev[0][0]; after = (d.out_bytes.iloc[-1] - d.out_bytes[a]) / (ts[-1] - ts[a]) / 1e3
    why = ("ring bypassed" if raw_fill else "new cartridge, never filled, so no stalls yet" if fresh else
           "drives on old firmware (slows at 355 K, not 349 K)" if tmt > 349 else
           "drive reached its slow-down temperature; see R-07 for how this is treated" if thr_n else "field-like: reused cartridge, current firmware, below slow-down temperature")
    cur.execute("INSERT INTO run_summary VALUES(" + ",".join("?" * 24) + ")", (run_id, hours, tot_out / 1e12, tot_out / (hours * 3600) / 1e6, after,
        float(d.inlet.mean()), float(d.a.max()), float(d.b.max()), float(d.ring.max()), max(peaks, default=None), len(ev), max(durs, default=None),
        int(dd[same & (dd > 0)].sum()), int(dl[same & (dl > 0)].sum()), int(d.boot.nunique() - 1), fw, tmt, thr_n, thr_s, nand / host,
        "new" if fresh else "reused", rec_ev, int(why.startswith("field-like")), why))

# ---------------------------------------------------------------- main
def load(folder, db):
    files = gather(folder); con = sqlite3.connect(db); cur = con.cursor(); con.executescript(SCHEMA)
    sheets = [n for n in files if re.search(r"run_sheet.*\.xlsx$", n, re.I) and not n.startswith("~")]
    chambers = [n for n in files if re.search(r"chamber.*\.csv$", n, re.I)]
    if not sheets or not chambers: raise LoadError("need a *run_sheet*.xlsx and a *chamber*.csv in the folder")
    try:
        cur.execute("BEGIN"); used = set(sheets) | set(chambers)
        for n in chambers:
            c = read_chamber(n, files[n])
            cur.executemany("INSERT OR REPLACE INTO chamber VALUES(?,?,?,?,?)", [(int(a), b, e, f, None if pd.isna(g) else str(g)) for a, b, e, f, g in c[["ts","SP_C","PV_C","Comp_pct","Alarm"]].itertuples(index=False)])
        ch = pd.read_sql("SELECT ts_utc_ms ts, set_c SP_C, actual_c PV_C FROM chamber ORDER BY 1", con)
        for n in sheets:
            wb = openpyxl.load_workbook(io.BytesIO(files[n]), data_only=True)
            for r in table(wb["Cartridges"], "Cart"):
                cur.execute("INSERT OR REPLACE INTO cartridge VALUES(?,?,?,?,?,?)", tuple(None if v is None else str(v) for v in list(r.values())[:6]))
            for r in table(wb["Runs"], "Run"):
                rid = r["Run"]; date = pd.Timestamp(r["Date"]).strftime("%Y-%m-%d")
                old = cur.execute("SELECT date_local FROM run WHERE run_id=?", (rid,)).fetchone()
                if old and old[0] != date: raise LoadError(f"{rid} is already in the database with date {old[0]}. Number new runs on from the last one.")
                logs = [s.strip() for s in str(r["HK log"]).split(",")]
                need = logs + [f"{rid}_pre.json", f"{rid}_post.json"]; miss = [x for x in need if x not in files]
                if miss: raise LoadError(f"{rid}: missing {', '.join(miss)}")
                used |= set(need); parts = [read_hk(x, files[x]) for x in logs]; sn = str(r["DR-8 SN"]).zfill(4)
                if len({p[1:] for p in parts}) != 1 or parts[0][2] != sn: raise LoadError(f"{rid}: log header does not match run sheet (SN {sn})")
                d = pd.concat([p[0] for p in parts]).sort_values("ts", kind="stable"); allrows = len(d)
                vals = ["ts","boot","in_bytes","out_bytes","ring","a","b","drop","link_err"]
                d = d.drop_duplicates(vals)
                if d.ts.duplicated().any(): raise LoadError(f"{rid}: two different log rows carry the same time stamp")
                start = local_ms(date, r["Start"]); stop = local_ms(date, r["Stop"]); stop += 86_400_000 if stop < start else 0
                if abs(d.ts.iloc[0] - start) > 300_000: raise LoadError(f"{rid}: log starts {(d.ts.iloc[0]-start)/6e4:.0f} min from the run sheet time")
                for t in ("hk", "smart", "stall", "loss_event", "run_step", "run_summary", "run"): cur.execute(f"DELETE FROM {t} WHERE run_id=?", (rid,))
                cur.execute("INSERT INTO run VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", (rid, date, start, stop, sn, r["Cart"], str(r["Source MB/s"]), str(r["Chamber set C"]), ", ".join(logs), r.get("Notes"), parts[0][3], parts[0][1]))
                cur.executemany("INSERT INTO hk VALUES(?,?,?,?,?,?,?,?,?,?,?)", [(rid, *(v.item() if hasattr(v, "item") else v for v in x)) for x in d[vals + ["log_file"]].itertuples(index=False)])
                smart = []
                for ph in ("pre", "post"):
                    s_sn, s_cart, rows = read_smart(rid, ph, files[f"{rid}_{ph}.json"])
                    if (s_sn, s_cart) != (sn, r["Cart"]): raise LoadError(f"{rid}_{ph}.json is for recorder {s_sn} / {s_cart}, run sheet says {sn} / {r['Cart']}")
                    smart += rows
                want = cur.execute("SELECT drive_a_sn, drive_b_sn FROM cartridge WHERE cart=?", (r["Cart"],)).fetchone()
                if want != (smart[0][4], smart[1][4]): raise LoadError(f"{rid}: drive serial numbers do not match cartridge {r['Cart']}")
                cur.executemany("INSERT INTO smart VALUES(" + ",".join("?" * 20) + ")", smart)
                analyse(cur, rid, d, ch, smart, r["Source MB/s"], r)
                print(f"  {rid}: {len(d)} rows" + (f" ({allrows-len(d)} repeated rows dropped)" if allrows > len(d) else ""))
        now = pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d %H:%M:%S")
        cur.executemany("INSERT OR REPLACE INTO source_file VALUES(?,?,?)", [(n, hashlib.sha256(files[n]).hexdigest(), now) for n in sorted(used)])
        con.commit()
    except Exception: con.rollback(); raise
    finally: con.close()

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Load DR-8 runs into SQLite. See the notes at the top of this file.")
    ap.add_argument("--inputs", required=True, help="folder with run sheet, logs, SMART files and chamber export")
    ap.add_argument("--db", default="dr8_runs.db"); a = ap.parse_args()
    try: load(a.inputs, a.db)
    except LoadError as e: sys.exit(f"Nothing loaded. {e}")
```
