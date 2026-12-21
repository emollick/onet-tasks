# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Lab\_PC\_refresh\_FY27\_recommendation.docx

[Open the file](output/Lab_PC_refresh_FY27_recommendation.docx) · Word document, 44 KB

**To:** Kathryn Weber, Test Center  
**From:** Lab Computing Hardware  
**Date:** October 2026  
**For:** Capital meeting, November 4, 2026

#### What we are asking for

Please ask the meeting to approve **\$67,149** to replace all 14 lab PCs. The figure is FY27 catalog pricing with freight included, before sales tax. Each station gets the lowest-cost setup in the catalog that will do its job for five years.

Two of the PCs have to be ordered by **Monday, November 9**, three working days after the meeting: the sound chamber PC and the analyst PC ANL‑3. If approval slips, their swap dates slip with it.

There are also two add-ons, **not in the total**, that need their own decision. We recommend cellular modems for the field laptops (\$810). A spare drive for the compressor stand (\$1,640) is worth considering. Both are explained under "Add-ons to decide separately."

| **Group**            | **Lab lead**     | **What they get**                                         | **Cost**     | **Order by**                |
|----------------------|------------------|-----------------------------------------------------------|--------------|-----------------------------|
| **Psych rooms**      | Ingrid Hawkins   | 2 compact desktops with battery backup                    | \$3,546      | Dec 7 and Dec 21, 2026      |
| **Sound chamber**    | Elijah Rose      | 1 tower with a 16 GB graphics card, new display           | \$4,403      | Nov 9, 2026                 |
| **Compressor stand** | Floyd Kim        | 1 workstation with two mirrored drives and battery backup | \$11,455     | Nov 23, 2026                |
| **Life-test cells**  | James Graham     | 2 sealed, fanless industrial PCs with battery backup      | \$6,410      | Dec 7, 2026 and Jan 4, 2027 |
| **Airflow lab**      | Lauren Lindqvist | 1 tower with fast drives and a 20 GB graphics card        | \$5,820      | Dec 7, 2026                 |
| **Motor dyno**       | Jesse Boudreaux  | 1 industrial rack PC that takes the old cards             | \$3,690      | Nov 16, 2026                |
| **Analysts**         | Victoria White   | 2 towers and 1 workstation, six new displays              | \$17,815     | Nov 9 and Nov 30, 2026      |
| **Field crew**       | Victoria White   | 3 fully rugged laptops, each with a second battery        | \$14,010     | Feb 15, 2027                |
| **Total**            |                  | **14 PCs**                                                | **\$67,149** |                             |

#### How we sized them

We used the intake forms, Billy Myers's walk-through of the labs, and two weeks of monitoring from September. The margins come from our sizing guide, LC-014: 25 percent extra memory and storage, drives half again as fast as the incoming data, and a temperature rating at least 5 C (9 F) above the hottest reading where the PC sits. The numbers for every station are in the workbook that goes with this memo.

Four terms come up below:

- **Data drive:** a drive for test data only, separate from the one Windows runs on.

- **Mirrored drives:** two drives that each hold a full copy. If one fails, nothing is lost. We use them where a run cannot be repeated or lasts more than three days.

- **Striped drives:** two drives working as one, for more speed and space. If one fails, the data on both is lost, so we only use them where a run is easy to repeat.

- **Battery backup:** a unit that carries the PC through a short power cut and gives it time to shut down cleanly in a long one. It will not carry a test through a long outage.

#### Group by group

##### Psych rooms (PSY‑1, PSY‑2): Ingrid Hawkins

[TABLE]

**What they get.** Two small desktops (Corvane C110), each with a 1 TB data drive, a battery backup, two built-in connections for the Modbus loops, and a separate network port for the data acquisition (DAQ) chassis. The 24-inch displays stay.

**Why.** The overnight dropouts come from the USB serial adapters. The new PCs do without them: both loops plug into a card inside the PC. Tests run up to 36 hours with nobody there, and breaker work next door has forced restarts twice since spring, so each PC needs battery backup. The DAQ chassis should plug into it too, or a power bump will still end the test.

**What Ingrid asked for.** "Something that never hiccups." This fixes the two causes we know about. The case is also small, so it frees up the knee room under the desk.

##### Sound chamber (SND‑1): Elijah Rose

| Cost        | Order by        | Swap starts      |
|-------------|-----------------|------------------|
| **\$4,403** | **Nov 9, 2026** | **Dec 21, 2026** |

**What they get.** A tower desktop (Corvane T210) with 64 GB of memory, a 16 GB graphics card, two striped 4 TB data drives, a private network port for the front ends and one 27-inch display.

**Why.** Source maps take 45 minutes because ArrayVue no longer supports the old graphics card, so the processor does all the work. It averages about 89 percent busy through the working day. The new card takes that work over. We have not timed a map on it, so we are not promising a figure. Three weeks of runs comes to 5.6 TB. The old drive holds about a week and a half, and the new pair holds three weeks with room to spare. Runs take 20 minutes and can be repeated the same day, so there is no battery backup.

**Not included: room for a 128-microphone array.** The array is not in the FY27 or FY28 plan and has no funding, and we size for funded work. The new card handles maps of up to 96 channels, and today's array uses 64. If the bigger array is funded, this PC can take the larger card it needs (\$2,490 today), but it could not hold three weeks of that data. Storage would have to be planned again.

##### Compressor stand (CMP‑1): Floyd Kim

| Cost         | Order by         | Swap starts     |
|--------------|------------------|-----------------|
| **\$11,455** | **Nov 23, 2026** | **Feb 1, 2027** |

**What they get.** A workstation (Corvane W410) with 128 GB of error-correcting memory, two mirrored 7.68 TB heavy-duty drives, a basic display card (this model has no graphics built in) and a large battery backup. The host card for the PXIe chassis moves over, and the two displays stay.

**Why.** The compressor is scrap after the run, so a lost file is a lost test. Mirrored drives mean one drive can fail without losing the run. The stand also writes 8.3 TB a week, about 2,070 TB in five years. The two drives that died were rated for about 600 TB, which is a year and a half at this pace. The new ones are each rated for 14,000 TB.

This is the most expensive PC on the list because it is the only one in the catalog that takes drives this large and durable, mirrored, and also has the right slot for the host card. It can use the 10-gigabit network drop Facilities put in the booth in August. Copying a run to the server should take about half an hour instead of most of an evening, provided the server side runs at the same speed. We need to check that before the swap.

**What Floyd asked for.** "Never lose a run again." This covers a failed drive and a short power cut. It does not cover a deleted file or damage to the booth, so keep checking the server copy before clearing a run.

##### Life-test cells (LIF‑1, LIF‑2): James Graham

[TABLE]

**What they get.** Two sealed industrial PCs with no fan (Stahlmann FX-150), each with two mirrored 480 GB data drives and a small battery module. Everything mounts in the existing cabinet and runs from its 24-volt supply.

**Why.** The cabinet reached 52 C (126 F) on August 19. With our margin the PC has to be rated for 57 C, and this one is rated for 60 C. With no fan and no filter, the PC itself has nothing to plug up. It also has four built-in serial ports, so all four Modbus loops come into the PC and nobody has to read two of them by hand at shift change. Runs last 90 days and cannot be repeated, so the drives are mirrored and the battery module covers short power cuts.

**Not included: cheap desktops replaced every year.** The catalog desktop is rated for 35 C, which is 17 C below what that cabinet reached. It also has too few slots for four serial loops and a separate DAQ port. One a year for five years would cost \$5,225 per cell before any add-ons, against \$3,205 for this PC. And last summer's heat shutdown cost 61 days of a 90-day run.

Please keep cleaning the cabinet's own fan filter. The PC no longer depends on it, but a plugged filter makes the whole cabinet hotter.

##### Airflow lab (AIR‑1): Lauren Lindqvist

| Cost        | Order by        | Swap starts      |
|-------------|-----------------|------------------|
| **\$5,820** | **Dec 7, 2026** | **Jan 25, 2027** |

**What they get.** A tower desktop (Corvane T210) with 128 GB of memory, a 20 GB graphics card, a 10-gigabit network port for each camera and two striped 4 TB data drives. The two 27-inch displays stay.

**Why.** At 480 frames a second, the two cameras send 1,991 MB every second. With our margin the drives have to keep up with 2,986 MB/s, and this pair sustains 3,400. The old drives are what hold the lab at 240 now. Processing also needs more memory: the old PC has 64 GB and the work peaked at 84. A recording can be repeated within the hour, so striped drives and no battery backup are fine here.

**Not included: a Xeon workstation like Floyd's.** It would do the job, but built to the same need it costs \$10,640, which is \$4,820 more. The software asks for 16 processor cores and this tower has 20. Floyd has the workstation because his stand needs large mirrored drives. This lab does not.

##### Motor dyno (DYN‑1): Jesse Boudreaux

| Cost        | Order by         | Swap starts      |
|-------------|------------------|------------------|
| **\$3,690** | **Nov 16, 2026** | **Jan 11, 2027** |

**What they get.** An industrial PC (Stahlmann IPC-320) for the existing rack, with a 960 GB data drive. The torque and encoder cards and the 24-inch display carry over.

**Why.** This is the only PC in the catalog with slots for the two old cards, and it has exactly two. It has both serial ports the dyno needs and comes with the version of Windows the card driver was tested on. It is rated for 50 C, and the warm aisle reached 38 C. It fits the open rack space. Runs take two hours and can be repeated the same day, so one drive and no battery backup will do.

**What Jesse asked for.** Keep the cards working until the dyno rebuild in FY29. This does that, and the PC can be reused elsewhere afterward. It does not protect against a card failing, and their maker is gone.

##### Analysts (ANL‑1, ANL‑2, ANL‑3): Victoria White

[TABLE]

**What they get.** ANL‑1 and ANL‑2 get tower desktops (Corvane T210) with 128 GB of memory. ANL‑3 gets a workstation (Corvane W410) with 256 GB of error-correcting memory. Each desk gets a 4 TB drive for working files and two 27-inch displays.

**Why.** Everything crawls with two big files open because the PCs run out of memory and fall back on the disk. ANL‑1 and ANL‑2 have 64 GB and ANL‑1 reached 97. ANL‑3 also runs the modal correlation. It has 128 GB and reached 171, so with our margin it needs 214. The towers stop at 128, so ANL‑3 has to be the workstation.

**Not included: big graphics cards.** They would not make this work faster. MATLAB only uses one when a script is written for it, and a search of the script library found none. ModalCor does not use one either. In two weeks of monitoring, graphics use never averaged more than 1.4 percent in any hour. A 20 GB card would add \$1,480 a desk with no benefit. ANL‑3 does get a \$175 card, only because that model needs one to run its displays.

##### Field crew (FLD‑1, FLD‑2, FLD‑3): Victoria White

[TABLE]

**What they get.** Three fully rugged 14-inch laptops (Tuffline 14 Pro), each with a second battery and a USB adapter for the unit controller.

**Why.** The screen is four times as bright as the catalog's office laptop, and it works with gloves on. The laptop is sealed against rain. One battery lasts six hours at full brightness and the crew needs eight, so each laptop gets a second, which can be swapped while it runs. The roof reached 46 C (115 F), so the laptop has to be rated for 51 C. This one is rated for 60. The cheaper semi-rugged model (\$2,610) stops at 45 C, and its built-in battery lasts seven hours.

**Not in the total: sending data home from the roof.** We think it is worth having and have priced it below as an add-on. The crew can do the job without it, so under our rules it stays out of the total.

#### Add-ons to decide separately

| **Add-on**                                        | **Cost** | **Our view**                                                                                                                                                                                             | **Decide by** |
|---------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| **Cellular modems for the three field laptops**   | \$810    | Recommended. A day's data, about 7.4 GB, gets to the design team the same day. They are fitted at the factory, so they have to be ordered with the laptops. A data plan is extra and is not priced here. | Feb 15, 2027  |
| **One spare data drive for the compressor stand** | \$1,640  | Worth considering. These drives take eight weeks to arrive. If one fails, a spare means the stand is not running on a single copy while it waits.                                                        | Nov 23, 2026  |

#### When the orders go out

These are the last safe dates. Each one is the first day of the swap, less the longest delivery time among the parts, less two weeks to set up and test the PC. Ordering earlier is fine. Catalog prices hold through March 31, 2027, so every order is covered.

| **Order by**          | **Stations**        | **Amount**   | **Longest delivery**                           |
|-----------------------|---------------------|--------------|------------------------------------------------|
| **Mon, Nov 9, 2026**  | SND‑1, ANL‑3        | \$14,138     | SND‑1: 4 weeks. ANL‑3: 7 weeks                 |
| **Mon, Nov 16, 2026** | DYN‑1               | \$3,690      | 6 weeks                                        |
| **Mon, Nov 23, 2026** | CMP‑1               | \$11,455     | 8 weeks                                        |
| **Mon, Nov 30, 2026** | ANL‑1, ANL‑2        | \$8,080      | 4 weeks                                        |
| **Mon, Dec 7, 2026**  | PSY‑1, LIF‑1, AIR‑1 | \$10,798     | PSY‑1: 2 weeks. LIF‑1: 8 weeks. AIR‑1: 5 weeks |
| **Mon, Dec 21, 2026** | PSY‑2               | \$1,773      | 2 weeks                                        |
| **Mon, Jan 4, 2027**  | LIF‑2               | \$3,205      | 8 weeks                                        |
| **Mon, Feb 15, 2027** | FLD‑1, FLD‑2, FLD‑3 | \$14,010     | 5 weeks                                        |
| **Total**             | **14 PCs**          | **\$67,149** |                                                |

#### What to check before ordering

None of these should change the total, but each needs an answer from the lab or Facilities.

- **Life-test cells, by Dec 7:** that the cabinet's 24-volt supply has capacity to spare for the new PC and its battery module, and that the module fits on the rail.

- **Psych rooms, by Dec 7:** that the DAQ chassis and the PC together stay under the battery backup's 500-watt limit.

- **Compressor stand, before the swap:** that the server end of the new network drop runs at 10 gigabits.

- **Field crew, by Feb 15:** that the laptop has the two USB ports the crew needs. The catalog does not say.

Sales tax, network cables and disposal of the old PCs are not in the catalog and not in the total.

## Lab\_PC\_refresh\_FY27\_sizing\_and\_parts.xlsx

[Open the file](output/Lab_PC_refresh_FY27_sizing_and_parts.xlsx) · Excel workbook, 55 KB

**Sheet: Summary**

| Lab PC refresh, FY27: summary |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 14 PCs across eight groups, priced from the FY27 catalog. US dollars before sales tax, freight included. |   |   |   |   |   |   |   |   |
| Order by = first day of the swap window, less the longest lead time in the station's parts list, less 2 weeks for imaging and burn-in (LC-014 section 5). |   |   |   |   |   |   |   |   |
| Station | Group | Contact | What it gets | Cost | Swap starts | Longest lead, weeks | Order by | Sizing checks |
| PSY-1 | Psych rooms | Ingrid Hawkins | Compact desktop, 16 GB, 1 TB data drive, network card, 2-port serial card, UPS | 1773 | 2027-01-04 | 2 | 2026-12-07 | OK |
| PSY-2 | Psych rooms | Ingrid Hawkins | Compact desktop, 16 GB, 1 TB data drive, network card, 2-port serial card, UPS | 1773 | 2027-01-18 | 2 | 2026-12-21 | OK |
| SND-1 | Sound chamber | Elijah Rose | Tower, 64 GB, 16 GB graphics card, 8 TB striped data drives, network card, 27 in display | 4403 | 2026-12-21 | 4 | 2026-11-09 | OK |
| CMP-1 | Compressor stand | Floyd Kim | Xeon workstation, 128 GB ECC, 2 x 7.68 TB mirrored, display card, UPS | 11455 | 2027-02-01 | 8 | 2026-11-23 | OK |
| LIF-1 | Life-test cells | James Graham | Fanless industrial PC, 16 GB, 2 x 480 GB mirrored, 24 VDC buffer module | 3205 | 2027-02-15 | 8 | 2026-12-07 | OK |
| LIF-2 | Life-test cells | James Graham | Fanless industrial PC, 16 GB, 2 x 480 GB mirrored, 24 VDC buffer module | 3205 | 2027-03-15 | 8 | 2027-01-04 | OK |
| AIR-1 | Airflow lab | Lauren Lindqvist | Tower, 128 GB, 20 GB graphics card, 8 TB striped data drives, two 10 Gb/s camera ports | 5820 | 2027-01-25 | 5 | 2026-12-07 | OK |
| DYN-1 | Motor dyno | Jesse Boudreaux | Rack industrial PC with PCI slots, 16 GB, 960 GB data drive | 3690 | 2027-01-11 | 6 | 2026-11-16 | OK |
| ANL-1 | Analysts | Victoria White | Tower, 128 GB, 4 TB working drive, two 27 in displays | 4040 | 2027-01-11 | 4 | 2026-11-30 | OK |
| ANL-2 | Analysts | Victoria White | Tower, 128 GB, 4 TB working drive, two 27 in displays | 4040 | 2027-01-11 | 4 | 2026-11-30 | OK |
| ANL-3 | Analysts | Victoria White | Xeon workstation, 256 GB ECC, 4 TB working drive, display card, two 27 in displays | 9735 | 2027-01-11 | 7 | 2026-11-09 | OK |
| FLD-1 | Field crew | Victoria White | Fully rugged laptop, 16 GB, second battery, RS-485 adapter | 4670 | 2027-04-05 | 5 | 2027-02-15 | OK |
| FLD-2 | Field crew | Victoria White | Fully rugged laptop, 16 GB, second battery, RS-485 adapter | 4670 | 2027-04-05 | 5 | 2027-02-15 | OK |
| FLD-3 | Field crew | Victoria White | Fully rugged laptop, 16 GB, second battery, RS-485 adapter | 4670 | 2027-04-05 | 5 | 2027-02-15 | OK |
| Total |   |   |   | 67149 |   |   |   |   |
|   | Group | Number of PCs | Stations | Cost |   |   |   |   |
|   | Psych rooms | 2 | PSY-1, PSY-2 | 3546 |   |   |   |   |
|   | Sound chamber | 1 | SND-1 | 4403 |   |   |   |   |
|   | Compressor stand | 1 | CMP-1 | 11455 |   |   |   |   |
|   | Life-test cells | 2 | LIF-1, LIF-2 | 6410 |   |   |   |   |
|   | Airflow lab | 1 | AIR-1 | 5820 |   |   |   |   |
|   | Motor dyno | 1 | DYN-1 | 3690 |   |   |   |   |
|   | Analysts | 3 | ANL-1, ANL-2, ANL-3 | 17815 |   |   |   |   |
|   | Field crew | 3 | FLD-1, FLD-2, FLD-3 | 14010 |   |   |   |   |
|   | Total | 14 |   | 67149 |   |   |   |   |
| Add-ons are on the Options tab and are not in these totals. Orders by date groups the same parts by order-by date. |   |   |   |   |   |   |   |   |

**Sheet: Parts list**

| Parts list by station |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Supplier: Mockingbird Systems Supply, Richardson, TX. Blanket agreement FHCS-BA-2207. Catalog FY27, prices hold through March 31, 2027. |   |   |   |   |   |   |   |   |   |   |   |   |
| US dollars before sales tax. Freight to the Dallas test center is included. Use one order-by date for all of a station's parts. |   |   |   |   |   |   |   |   |   |   |   |   |
| Total, all stations |   |   |   |   |   |   |   | 67149 |   |   |   |   |
| Line | Station | Group | Cat. no. | Category | Description | Qty | Unit price | Extended | Lead, weeks | Order by | For swap starting | Note |
| 1 | PSY-1 | Psych rooms | FHD-110 | Base unit | Corvane C110 compact desktop, Core i5-14500, 14C (6P+8E), to 5.0 GHz, 16 GB DDR5 | 1 | 1045 | 1045 | 2 | 2026-12-07 | 2027-01-04 | Base unit |
| 2 | PSY-1 | Psych rooms | SSD-M1 | Drive | 1 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 1 | 135 | 135 | 2 | 2026-12-07 | 2027-01-04 | Data drive. Fit in the open M.2 position |
| 3 | PSY-1 | Psych rooms | NIC-1 | Network card | 1-port 2.5GbE, Intel I226 | 1 | 68 | 68 | 2 | 2026-12-07 | 2027-01-04 | Second network port, for the DAQ chassis |
| 4 | PSY-1 | Psych rooms | SER-2 | Serial card | 2-port RS-422/485, isolated 2.5 kV | 1 | 215 | 215 | 2 | 2026-12-07 | 2027-01-04 | Two RS-485 Modbus loops |
| 5 | PSY-1 | Psych rooms | UPS-750 | UPS | 750 VA / 500 W line-interactive, tower | 1 | 310 | 310 | 2 | 2026-12-07 | 2027-01-04 |   |
| 6 | PSY-2 | Psych rooms | FHD-110 | Base unit | Corvane C110 compact desktop, Core i5-14500, 14C (6P+8E), to 5.0 GHz, 16 GB DDR5 | 1 | 1045 | 1045 | 2 | 2026-12-21 | 2027-01-18 | Base unit |
| 7 | PSY-2 | Psych rooms | SSD-M1 | Drive | 1 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 1 | 135 | 135 | 2 | 2026-12-21 | 2027-01-18 | Data drive. Fit in the open M.2 position |
| 8 | PSY-2 | Psych rooms | NIC-1 | Network card | 1-port 2.5GbE, Intel I226 | 1 | 68 | 68 | 2 | 2026-12-21 | 2027-01-18 | Second network port, for the DAQ chassis |
| 9 | PSY-2 | Psych rooms | SER-2 | Serial card | 2-port RS-422/485, isolated 2.5 kV | 1 | 215 | 215 | 2 | 2026-12-21 | 2027-01-18 | Two RS-485 Modbus loops |
| 10 | PSY-2 | Psych rooms | UPS-750 | UPS | 750 VA / 500 W line-interactive, tower | 1 | 310 | 310 | 2 | 2026-12-21 | 2027-01-18 |   |
| 11 | SND-1 | Sound chamber | FHD-210 | Base unit | Corvane T210 tower desktop, Core i7-14700, 20C (8P+12E), to 5.4 GHz, 32 GB DDR5 | 1 | 1890 | 1890 | 3 | 2026-11-09 | 2026-12-21 | Base unit |
| 12 | SND-1 | Sound chamber | MEM-T64 | Memory | 64 GB total (replaces standard 32 GB), DDR5-5600 UDIMM, 2 x 32, for FHD-210 | 1 | 430 | 430 | 2 | 2026-11-09 | 2026-12-21 | In place of the standard 32 GB |
| 13 | SND-1 | Sound chamber | SSD-M4 | Drive | 4 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 2 | 480 | 960 | 4 | 2026-11-09 | 2026-12-21 | Data drives, striped (RAID 0) |
| 14 | SND-1 | Sound chamber | GPU-16 | Graphics card | NVIDIA RTX 2000 Ada, 16 GB | 1 | 760 | 760 | 3 | 2026-11-09 | 2026-12-21 | Source maps |
| 15 | SND-1 | Sound chamber | NIC-1 | Network card | 1-port 2.5GbE, Intel I226 | 1 | 68 | 68 | 2 | 2026-11-09 | 2026-12-21 | Private port for the front ends |
| 16 | SND-1 | Sound chamber | MON-27 | Display | 27 in 2560 x 1440 IPS | 1 | 295 | 295 | 1 | 2026-11-09 | 2026-12-21 | Replaces the failing 24 in |
| 17 | CMP-1 | Compressor stand | FHW-410 | Base unit | Corvane W410 workstation tower, Xeon w5-2465X, 16C/32T, to 4.7 GHz, 64 GB DDR5 ECC | 1 | 6150 | 6150 | 6 | 2026-11-23 | 2027-02-01 | Base unit |
| 18 | CMP-1 | Compressor stand | MEM-W128 | Memory | 128 GB total (replaces standard 64 GB), DDR5-4800 ECC RDIMM, 4 x 32, for FHW-410 | 1 | 960 | 960 | 5 | 2026-11-23 | 2027-02-01 | In place of the standard 64 GB |
| 19 | CMP-1 | Compressor stand | SSD-U7 | Drive | 7.68 TB TLC NVMe, enterprise 1 DWPD, U.2 15 mm Gen4 x4 | 2 | 1640 | 3280 | 8 | 2026-11-23 | 2027-02-01 | Data drives, mirrored (RAID 1), in the U.2 front bay |
| 20 | CMP-1 | Compressor stand | GPU-04 | Graphics card | NVIDIA RTX A400, 4 GB | 1 | 175 | 175 | 2 | 2026-11-23 | 2027-02-01 | Display card. This base unit has no graphics of its own |
| 21 | CMP-1 | Compressor stand | UPS-1500 | UPS | 1500 VA / 1350 W online, tower | 1 | 890 | 890 | 3 | 2026-11-23 | 2027-02-01 |   |
| 22 | LIF-1 | Life-test cells | FHR-150 | Base unit | Stahlmann FX-150 fanless box PC, wide temp, Core i7-12700TE, 12C (8P+4E), to 4.6 GHz, 16 GB DDR4 wide-temp | 1 | 2490 | 2490 | 8 | 2026-12-07 | 2027-02-15 | Base unit. DIN rail mount, 24 VDC |
| 23 | LIF-1 | Life-test cells | SSD-S480 | Drive | 0.48 TB TLC SATA, industrial, power-loss protected, 2.5 in SATA 6 Gb/s | 2 | 185 | 370 | 3 | 2026-12-07 | 2027-02-15 | Data drives, mirrored (RAID 1) |
| 24 | LIF-1 | Life-test cells | UPS-DC | UPS | 24 VDC buffer module, 10 A, DIN rail | 1 | 345 | 345 | 4 | 2026-12-07 | 2027-02-15 | DIN rail mount |
| 25 | LIF-2 | Life-test cells | FHR-150 | Base unit | Stahlmann FX-150 fanless box PC, wide temp, Core i7-12700TE, 12C (8P+4E), to 4.6 GHz, 16 GB DDR4 wide-temp | 1 | 2490 | 2490 | 8 | 2027-01-04 | 2027-03-15 | Base unit. DIN rail mount, 24 VDC |
| 26 | LIF-2 | Life-test cells | SSD-S480 | Drive | 0.48 TB TLC SATA, industrial, power-loss protected, 2.5 in SATA 6 Gb/s | 2 | 185 | 370 | 3 | 2027-01-04 | 2027-03-15 | Data drives, mirrored (RAID 1) |
| 27 | LIF-2 | Life-test cells | UPS-DC | UPS | 24 VDC buffer module, 10 A, DIN rail | 1 | 345 | 345 | 4 | 2027-01-04 | 2027-03-15 | DIN rail mount |
| 28 | AIR-1 | Airflow lab | FHD-210 | Base unit | Corvane T210 tower desktop, Core i7-14700, 20C (8P+12E), to 5.4 GHz, 32 GB DDR5 | 1 | 1890 | 1890 | 3 | 2026-12-07 | 2027-01-25 | Base unit |
| 29 | AIR-1 | Airflow lab | MEM-T128 | Memory | 128 GB total (replaces standard 32 GB), DDR5 UDIMM, 4 x 32, runs at 3600, for FHD-210 | 1 | 1080 | 1080 | 4 | 2026-12-07 | 2027-01-25 | In place of the standard 32 GB |
| 30 | AIR-1 | Airflow lab | SSD-M4 | Drive | 4 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 2 | 480 | 960 | 4 | 2026-12-07 | 2027-01-25 | Data drives, striped (RAID 0) |
| 31 | AIR-1 | Airflow lab | GPU-20 | Graphics card | NVIDIA RTX 4000 Ada, 20 GB | 1 | 1480 | 1480 | 5 | 2026-12-07 | 2027-01-25 | Image processing |
| 32 | AIR-1 | Airflow lab | NIC-10 | Network card | 2-port 10GBASE-T, Intel X550 | 1 | 410 | 410 | 3 | 2026-12-07 | 2027-01-25 | One 10 Gb/s port per camera |
| 33 | DYN-1 | Motor dyno | FHI-320 | Base unit | Stahlmann IPC-320 4U rack industrial PC, Core i7-12700E, 12C (8P+4E), to 4.8 GHz, 16 GB DDR4 | 1 | 3380 | 3380 | 6 | 2026-11-16 | 2027-01-11 | Base unit. 19 in rack, 4U |
| 34 | DYN-1 | Motor dyno | SSD-S960 | Drive | 0.96 TB TLC SATA, industrial, power-loss protected, 2.5 in SATA 6 Gb/s | 1 | 310 | 310 | 3 | 2026-11-16 | 2027-01-11 | Data drive |
| 35 | ANL-1 | Analysts | FHD-210 | Base unit | Corvane T210 tower desktop, Core i7-14700, 20C (8P+12E), to 5.4 GHz, 32 GB DDR5 | 1 | 1890 | 1890 | 3 | 2026-11-30 | 2027-01-11 | Base unit |
| 36 | ANL-1 | Analysts | MEM-T128 | Memory | 128 GB total (replaces standard 32 GB), DDR5 UDIMM, 4 x 32, runs at 3600, for FHD-210 | 1 | 1080 | 1080 | 4 | 2026-11-30 | 2027-01-11 | In place of the standard 32 GB |
| 37 | ANL-1 | Analysts | SSD-M4 | Drive | 4 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 1 | 480 | 480 | 4 | 2026-11-30 | 2027-01-11 | Working-data drive |
| 38 | ANL-1 | Analysts | MON-27 | Display | 27 in 2560 x 1440 IPS | 2 | 295 | 590 | 1 | 2026-11-30 | 2027-01-11 |   |
| 39 | ANL-2 | Analysts | FHD-210 | Base unit | Corvane T210 tower desktop, Core i7-14700, 20C (8P+12E), to 5.4 GHz, 32 GB DDR5 | 1 | 1890 | 1890 | 3 | 2026-11-30 | 2027-01-11 | Base unit |
| 40 | ANL-2 | Analysts | MEM-T128 | Memory | 128 GB total (replaces standard 32 GB), DDR5 UDIMM, 4 x 32, runs at 3600, for FHD-210 | 1 | 1080 | 1080 | 4 | 2026-11-30 | 2027-01-11 | In place of the standard 32 GB |
| 41 | ANL-2 | Analysts | SSD-M4 | Drive | 4 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 1 | 480 | 480 | 4 | 2026-11-30 | 2027-01-11 | Working-data drive |
| 42 | ANL-2 | Analysts | MON-27 | Display | 27 in 2560 x 1440 IPS | 2 | 295 | 590 | 1 | 2026-11-30 | 2027-01-11 |   |
| 43 | ANL-3 | Analysts | FHW-410 | Base unit | Corvane W410 workstation tower, Xeon w5-2465X, 16C/32T, to 4.7 GHz, 64 GB DDR5 ECC | 1 | 6150 | 6150 | 6 | 2026-11-09 | 2027-01-11 | Base unit |
| 44 | ANL-3 | Analysts | MEM-W256 | Memory | 256 GB total (replaces standard 64 GB), DDR5-4800 ECC RDIMM, 4 x 64, for FHW-410 | 1 | 2340 | 2340 | 7 | 2026-11-09 | 2027-01-11 | In place of the standard 64 GB |
| 45 | ANL-3 | Analysts | SSD-M4 | Drive | 4 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 1 | 480 | 480 | 4 | 2026-11-09 | 2027-01-11 | Working-data drive, in an open M.2 position |
| 46 | ANL-3 | Analysts | GPU-04 | Graphics card | NVIDIA RTX A400, 4 GB | 1 | 175 | 175 | 2 | 2026-11-09 | 2027-01-11 | Display card. This base unit has no graphics of its own |
| 47 | ANL-3 | Analysts | MON-27 | Display | 27 in 2560 x 1440 IPS | 2 | 295 | 590 | 1 | 2026-11-09 | 2027-01-11 |   |
| 48 | FLD-1 | Field crew | FHL-500 | Base unit | Tuffline 14 Pro fully rugged laptop, 14 in, Core Ultra 7 165U, 12C, to 4.9 GHz, 16 GB | 1 | 4420 | 4420 | 5 | 2027-02-15 | 2027-04-05 | Base unit |
| 49 | FLD-1 | Field crew | BAT-500 | Laptop accessory | Second hot-swap battery for FHL-500 | 1 | 165 | 165 | 2 | 2027-02-15 | 2027-04-05 | Second battery, for 8 h at full brightness |
| 50 | FLD-1 | Field crew | SER-U | Serial adapter | USB to RS-485 adapter, isolated, 6 ft | 1 | 85 | 85 | 1 | 2027-02-15 | 2027-04-05 | RS-485 Modbus loop, attended use |
| 51 | FLD-2 | Field crew | FHL-500 | Base unit | Tuffline 14 Pro fully rugged laptop, 14 in, Core Ultra 7 165U, 12C, to 4.9 GHz, 16 GB | 1 | 4420 | 4420 | 5 | 2027-02-15 | 2027-04-05 | Base unit |
| 52 | FLD-2 | Field crew | BAT-500 | Laptop accessory | Second hot-swap battery for FHL-500 | 1 | 165 | 165 | 2 | 2027-02-15 | 2027-04-05 | Second battery, for 8 h at full brightness |
| 53 | FLD-2 | Field crew | SER-U | Serial adapter | USB to RS-485 adapter, isolated, 6 ft | 1 | 85 | 85 | 1 | 2027-02-15 | 2027-04-05 | RS-485 Modbus loop, attended use |
| 54 | FLD-3 | Field crew | FHL-500 | Base unit | Tuffline 14 Pro fully rugged laptop, 14 in, Core Ultra 7 165U, 12C, to 4.9 GHz, 16 GB | 1 | 4420 | 4420 | 5 | 2027-02-15 | 2027-04-05 | Base unit |
| 55 | FLD-3 | Field crew | BAT-500 | Laptop accessory | Second hot-swap battery for FHL-500 | 1 | 165 | 165 | 2 | 2027-02-15 | 2027-04-05 | Second battery, for 8 h at full brightness |

… (1 more rows in the original file)

**Sheet: Orders by date**

| Orders by date |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The Parts list regrouped so each order-by date can go out as one order. Quantities are summed from the Parts list. |   |   |   |   |   |   |   |
| Supplier: Mockingbird Systems Supply. Blanket agreement FHCS-BA-2207. Order earlier if you like. These are the latest dates. |   |   |   |   |   |   |   |
| Order by | Stations | Cat. no. | Description | Qty | Unit price | Extended | Lead, weeks |
| 2026-11-09 | SND-1 | FHD-210 | Corvane T210 tower desktop, Core i7-14700, 20C (8P+12E), to 5.4 GHz, 32 GB DDR5 | 1 | 1890 | 1890 | 3 |
| 2026-11-09 | SND-1 | MEM-T64 | 64 GB total (replaces standard 32 GB), DDR5-5600 UDIMM, 2 x 32, for FHD-210 | 1 | 430 | 430 | 2 |
| 2026-11-09 | SND-1, ANL-3 | SSD-M4 | 4 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 3 | 480 | 1440 | 4 |
| 2026-11-09 | SND-1 | GPU-16 | NVIDIA RTX 2000 Ada, 16 GB | 1 | 760 | 760 | 3 |
| 2026-11-09 | SND-1 | NIC-1 | 1-port 2.5GbE, Intel I226 | 1 | 68 | 68 | 2 |
| 2026-11-09 | SND-1, ANL-3 | MON-27 | 27 in 2560 x 1440 IPS | 3 | 295 | 885 | 1 |
| 2026-11-09 | ANL-3 | FHW-410 | Corvane W410 workstation tower, Xeon w5-2465X, 16C/32T, to 4.7 GHz, 64 GB DDR5 ECC | 1 | 6150 | 6150 | 6 |
| 2026-11-09 | ANL-3 | MEM-W256 | 256 GB total (replaces standard 64 GB), DDR5-4800 ECC RDIMM, 4 x 64, for FHW-410 | 1 | 2340 | 2340 | 7 |
| 2026-11-09 | ANL-3 | GPU-04 | NVIDIA RTX A400, 4 GB | 1 | 175 | 175 | 2 |
| 2026-11-09 |   |   | Order total |   |   | 14138 |   |
| 2026-11-16 | DYN-1 | FHI-320 | Stahlmann IPC-320 4U rack industrial PC, Core i7-12700E, 12C (8P+4E), to 4.8 GHz, 16 GB DDR4 | 1 | 3380 | 3380 | 6 |
| 2026-11-16 | DYN-1 | SSD-S960 | 0.96 TB TLC SATA, industrial, power-loss protected, 2.5 in SATA 6 Gb/s | 1 | 310 | 310 | 3 |
| 2026-11-16 |   |   | Order total |   |   | 3690 |   |
| 2026-11-23 | CMP-1 | FHW-410 | Corvane W410 workstation tower, Xeon w5-2465X, 16C/32T, to 4.7 GHz, 64 GB DDR5 ECC | 1 | 6150 | 6150 | 6 |
| 2026-11-23 | CMP-1 | MEM-W128 | 128 GB total (replaces standard 64 GB), DDR5-4800 ECC RDIMM, 4 x 32, for FHW-410 | 1 | 960 | 960 | 5 |
| 2026-11-23 | CMP-1 | SSD-U7 | 7.68 TB TLC NVMe, enterprise 1 DWPD, U.2 15 mm Gen4 x4 | 2 | 1640 | 3280 | 8 |
| 2026-11-23 | CMP-1 | GPU-04 | NVIDIA RTX A400, 4 GB | 1 | 175 | 175 | 2 |
| 2026-11-23 | CMP-1 | UPS-1500 | 1500 VA / 1350 W online, tower | 1 | 890 | 890 | 3 |
| 2026-11-23 |   |   | Order total |   |   | 11455 |   |
| 2026-11-30 | ANL-1, ANL-2 | FHD-210 | Corvane T210 tower desktop, Core i7-14700, 20C (8P+12E), to 5.4 GHz, 32 GB DDR5 | 2 | 1890 | 3780 | 3 |
| 2026-11-30 | ANL-1, ANL-2 | MEM-T128 | 128 GB total (replaces standard 32 GB), DDR5 UDIMM, 4 x 32, runs at 3600, for FHD-210 | 2 | 1080 | 2160 | 4 |
| 2026-11-30 | ANL-1, ANL-2 | SSD-M4 | 4 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 2 | 480 | 960 | 4 |
| 2026-11-30 | ANL-1, ANL-2 | MON-27 | 27 in 2560 x 1440 IPS | 4 | 295 | 1180 | 1 |
| 2026-11-30 |   |   | Order total |   |   | 8080 |   |
| 2026-12-07 | PSY-1 | FHD-110 | Corvane C110 compact desktop, Core i5-14500, 14C (6P+8E), to 5.0 GHz, 16 GB DDR5 | 1 | 1045 | 1045 | 2 |
| 2026-12-07 | PSY-1 | SSD-M1 | 1 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 1 | 135 | 135 | 2 |
| 2026-12-07 | PSY-1 | NIC-1 | 1-port 2.5GbE, Intel I226 | 1 | 68 | 68 | 2 |
| 2026-12-07 | PSY-1 | SER-2 | 2-port RS-422/485, isolated 2.5 kV | 1 | 215 | 215 | 2 |
| 2026-12-07 | PSY-1 | UPS-750 | 750 VA / 500 W line-interactive, tower | 1 | 310 | 310 | 2 |
| 2026-12-07 | LIF-1 | FHR-150 | Stahlmann FX-150 fanless box PC, wide temp, Core i7-12700TE, 12C (8P+4E), to 4.6 GHz, 16 GB DDR4 wide-temp | 1 | 2490 | 2490 | 8 |
| 2026-12-07 | LIF-1 | SSD-S480 | 0.48 TB TLC SATA, industrial, power-loss protected, 2.5 in SATA 6 Gb/s | 2 | 185 | 370 | 3 |
| 2026-12-07 | LIF-1 | UPS-DC | 24 VDC buffer module, 10 A, DIN rail | 1 | 345 | 345 | 4 |
| 2026-12-07 | AIR-1 | FHD-210 | Corvane T210 tower desktop, Core i7-14700, 20C (8P+12E), to 5.4 GHz, 32 GB DDR5 | 1 | 1890 | 1890 | 3 |
| 2026-12-07 | AIR-1 | MEM-T128 | 128 GB total (replaces standard 32 GB), DDR5 UDIMM, 4 x 32, runs at 3600, for FHD-210 | 1 | 1080 | 1080 | 4 |
| 2026-12-07 | AIR-1 | SSD-M4 | 4 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 2 | 480 | 960 | 4 |
| 2026-12-07 | AIR-1 | GPU-20 | NVIDIA RTX 4000 Ada, 20 GB | 1 | 1480 | 1480 | 5 |
| 2026-12-07 | AIR-1 | NIC-10 | 2-port 10GBASE-T, Intel X550 | 1 | 410 | 410 | 3 |
| 2026-12-07 |   |   | Order total |   |   | 10798 |   |
| 2026-12-21 | PSY-2 | FHD-110 | Corvane C110 compact desktop, Core i5-14500, 14C (6P+8E), to 5.0 GHz, 16 GB DDR5 | 1 | 1045 | 1045 | 2 |
| 2026-12-21 | PSY-2 | SSD-M1 | 1 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 1 | 135 | 135 | 2 |
| 2026-12-21 | PSY-2 | NIC-1 | 1-port 2.5GbE, Intel I226 | 1 | 68 | 68 | 2 |
| 2026-12-21 | PSY-2 | SER-2 | 2-port RS-422/485, isolated 2.5 kV | 1 | 215 | 215 | 2 |
| 2026-12-21 | PSY-2 | UPS-750 | 750 VA / 500 W line-interactive, tower | 1 | 310 | 310 | 2 |
| 2026-12-21 |   |   | Order total |   |   | 1773 |   |
| 2027-01-04 | LIF-2 | FHR-150 | Stahlmann FX-150 fanless box PC, wide temp, Core i7-12700TE, 12C (8P+4E), to 4.6 GHz, 16 GB DDR4 wide-temp | 1 | 2490 | 2490 | 8 |
| 2027-01-04 | LIF-2 | SSD-S480 | 0.48 TB TLC SATA, industrial, power-loss protected, 2.5 in SATA 6 Gb/s | 2 | 185 | 370 | 3 |
| 2027-01-04 | LIF-2 | UPS-DC | 24 VDC buffer module, 10 A, DIN rail | 1 | 345 | 345 | 4 |
| 2027-01-04 |   |   | Order total |   |   | 3205 |   |
| 2027-02-15 | FLD-1, FLD-2, FLD-3 | FHL-500 | Tuffline 14 Pro fully rugged laptop, 14 in, Core Ultra 7 165U, 12C, to 4.9 GHz, 16 GB | 3 | 4420 | 13260 | 5 |
| 2027-02-15 | FLD-1, FLD-2, FLD-3 | BAT-500 | Second hot-swap battery for FHL-500 | 3 | 165 | 495 | 2 |
| 2027-02-15 | FLD-1, FLD-2, FLD-3 | SER-U | USB to RS-485 adapter, isolated, 6 ft | 3 | 85 | 255 | 1 |
| 2027-02-15 |   |   | Order total |   |   | 14010 |   |
|   |   |   | All orders |   |   | 67149 |   |
|   |   |   | Difference from the Parts list (should be zero) |   |   | 0 |   |

**Sheet: Sizing**

| Sizing by station |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Margins from LC-014 Rev D. Blue figures are inputs from the intake form, the log, the software list or the catalog. Black figures are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MB, GB and TB are decimal. A station passes when every check row reads OK. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Unit | PSY-1 | PSY-2 | SND-1 | CMP-1 | LIF-1 | LIF-2 | AIR-1 | DYN-1 | ANL-1 | ANL-2 | ANL-3 | FLD-1 | FLD-2 | FLD-3 |
| What the station does |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Main software |   | PsychroTest 6.2 | PsychroTest 6.2 | ArrayVue 5.3 | StreamDAQ HS 4.1 | LifeTrack 3.8 | LifeTrack 3.8 | FlowField PIV 7.2 | DynoMate 3.9 | MATLAB R2026a | MATLAB R2026a | MATLAB R2026a, ModalCor 11 | FieldLogger 2.6 | FieldLogger 2.6 | FieldLogger 2.6 |
| Channels (AIR: cameras) |   | 312 | 312 | 76 | 48 | 120 | 120 | 2 | 16 | n/a | n/a | n/a | 32 | 32 | 32 |
| Samples per second, each (AIR: frames) | 1/s | 1 | 1 | 102400 | 1000000 | 10 | 10 | 480 | 50000 | n/a | n/a | n/a | 2000 | 2000 | 2000 |
| Bytes per sample (AIR: per frame) | bytes | 8 | 8 | 4 | 2 | 8 | 8 | 2073600 | 2 | n/a | n/a | n/a | 4 | 4 | 4 |
| Length of one run | h | 36 | 36 | 0.3333 | 6 | 2160 | 2160 | 0.025 | 2 | 3 | 3 | 3 | 8 | 8 | 8 |
| Runs per week |   | 2 | 2 | 50 | 4 | 0.0778 | 0.0778 | 30 | 15 | n/a | n/a | n/a | 5 | 5 | 5 |
| Weeks a year |   | 50 | 50 | 50 | 50 | 52.1429 | 52.1429 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 |
| Runs that have to stay on the PC |   | 100 | 100 | 150 | 2 | 2 | 2 | 30 | 60 | n/a | n/a | n/a | 15 | 15 | 15 |
| Can a lost run be repeated? |   | Yes | Yes | Yes | No | No | No | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Is someone there during a run? |   | No | No | Yes | Yes, mostly | No | No | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total incoming data rate | MB/s | 0.0025 | 0.0025 | 31.1296 | 96 | 0.0096 | 0.0096 | 1990.66 | 1.6 | n/a | n/a | n/a | 0.256 | 0.256 | 0.256 |
| Data per run | GB | 0.3235 | 0.3235 | 37.3555 | 2073.6 | 74.6496 | 74.6496 | 179.159 | 11.52 | n/a | n/a | n/a | 7.3728 | 7.3728 | 7.3728 |
| Data per week | TB | 0.0006 | 0.0006 | 1.8678 | 8.2944 | 0.0058 | 0.0058 | 5.3748 | 0.1728 | n/a | n/a | n/a | 0.0369 | 0.0369 | 0.0369 |
| Data that has to stay on the PC | TB | 0.0323 | 0.0323 | 5.6033 | 4.1472 | 0.1493 | 0.1493 | 5.3748 | 0.6912 | 2.8 | 2.8 | 2.8 | 0.1106 | 0.1106 | 0.1106 |
| Data written in 5 years | TB | 0.1617 | 0.1617 | 466.944 | 2073.6 | 1.5137 | 1.5137 | 1343.69 | 43.2 | 586.5 | 633.25 | 692.25 | 9.216 | 9.216 | 9.216 |
| Cross-check: log scaled to 5 years | TB | 13.25 | 12.75 | 543.25 | 2091.38 | 6.3875 | 6.3875 | 712.5 | 52.625 | 586.5 | 633.25 | 692.25 | not logged | not logged | not logged |
| Memory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest committed memory in the log | GB | 11.2 | 10.7 | 44.6 | 57.3 | 8.9 | 9.4 | 83.9 | 9.8 | 97.4 | 88.6 | 171.2 | not logged | not logged | not logged |
| 1.25 x that | GB | 14 | 13.375 | 55.75 | 71.625 | 11.125 | 11.75 | 104.875 | 12.25 | 121.75 | 110.75 | 214 | n/a | n/a | n/a |
| Software recommends | GB | 16 | 16 | 64 | 64 | 16 | 16 | 128 | 16 | to suit data | to suit data | 128 | 16 | 16 | 16 |
| Need | GB | 16 | 16 | 64 | 71.625 | 16 | 16 | 128 | 16 | 121.75 | 110.75 | 214 | 16 | 16 | 16 |
| Fitted | GB | 16 | 16 | 64 | 128 | 16 | 16 | 128 | 16 | 128 | 128 | 256 | 16 | 16 | 16 |
| Check |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Processor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Processor |   | Core i5-14500 | Core i5-14500 | Core i7-14700 | Xeon w5-2465X | Core i7-12700TE | Core i7-12700TE | Core i7-14700 | Core i7-12700E | Core i7-14700 | Core i7-14700 | Xeon w5-2465X | Core Ultra 7 165U | Core Ultra 7 165U | Core Ultra 7 165U |
| Software recommends | cores | 6 | 6 | 12 | 12 | 4 | 4 | 16 | 4 | 8 | 8 | 12 | 4 | 4 | 4 |
| Fitted | cores | 14 | 14 | 20 | 16 | 12 | 12 | 20 | 12 | 20 | 20 | 16 | 12 | 12 | 12 |
| CPU in the log, 95th percentile | % | 39.9 | 39.5 | 95.2 | 55 | 26.6 | 26.5 | 87 | 60 | 60.1 | 60 | 77.6 | not logged | not logged | not logged |
| If above 70%, what loads it and what fixes it |   | below 70% | below 70% | Source maps run on the CPU because the old card is unsupported. A supported RTX card takes them over. | below 70% | below 70% | below 70% | Batch processing on 8 cores with 64 GB, often over its memory. 20 cores and 128 GB. | below 70% | below 70% | below 70% | ModalCor on 8 cores, over 128 GB at peak. 16 cores and 256 GB. | not logged | not logged | not logged |
| Check |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Graphics |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Graphics memory needed | GB | none | none | 16 | display only | none | none | 20 | none | none | none | display only | none | none | none |
| Fitted |   | built in | built in | GPU-16 | GPU-04 | built in | built in | GPU-20 | built in | built in | built in | GPU-04 | built in | built in | built in |
| Graphics memory fitted | GB | n/a | n/a | 16 | 4 | n/a | n/a | 20 | n/a | n/a | n/a | 4 | n/a | n/a | n/a |
| Check |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Data drives |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drive |   | SSD-M1 | SSD-M1 | SSD-M4 | SSD-U7 | SSD-S480 | SSD-S480 | SSD-M4 | SSD-S960 | SSD-M4 | SSD-M4 | SSD-M4 | built in, 512 GB | built in, 512 GB | built in, 512 GB |
| Number fitted |   | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Arrangement |   | Single | Single | Stripe | Mirror | Mirror | Mirror | Stripe | Single | Single | Single | Single | Single | Single | Single |
| Mirror needed? |   | No | No | No | Yes | Yes | Yes | No | No | No | No | No | No | No | No |
| Sustained write needed | MB/s | 0.0037 | 0.0037 | 46.6944 | 144 | 0.0144 | 0.0144 | 2985.98 | 2.4 | n/a | n/a | n/a | 0.384 | 0.384 | 0.384 |
| Sustained write fitted | MB/s | 900 | 900 | 3400 | 5500 | 420 | 420 | 3400 | 450 | 1700 | 1700 | 1700 | not listed | not listed | not listed |
| Usable space needed | TB | 0.0404 | 0.0404 | 7.0042 | 5.184 | 0.1866 | 0.1866 | 6.7185 | 0.864 | 3.5 | 3.5 | 3.5 | 0.1382 | 0.1382 | 0.1382 |
| Usable space fitted | TB | 1 | 1 | 8 | 7.68 | 0.48 | 0.48 | 8 | 0.96 | 4 | 4 | 4 | 0.412 | 0.412 | 0.412 |
| How full with one more run being recorded | % | 0.0327 | 0.0327 | 0.7051 | 0.81 | 0.4666 | 0.4666 | 0.6942 | 0.732 | n/a | n/a | n/a | 0.2863 | 0.2863 | 0.2863 |
| Rated TBW needed, each set | TB | 0.2022 | 0.2022 | 583.68 | 2592 | 1.8922 | 1.8922 | 1679.62 | 54 | 733.125 | 791.562 | 865.312 | 11.52 | 11.52 | 11.52 |
| Rated TBW fitted | TB | 600 | 600 | 4800 | 14000 | 870 | 870 | 4800 | 1750 | 2400 | 2400 | 2400 | not listed | not listed | not listed |
| Check |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Power protection |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| UPS needed? |   | Yes | Yes | No | Yes | Yes | Yes | No | No | No | No | No | excepted | excepted | excepted |
| UPS fitted |   | UPS-750 | UPS-750 | none | UPS-1500 | UPS-DC | UPS-DC | none | none | none | none | none | none | none | none |
| Battery hours needed, full brightness | h | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 8 | 8 | 8 |
| Battery hours fitted | h | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 12 | 12 | 12 |
| Check |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |

… (17 more rows and more columns in the original file)

**Sheet: Slots and ports**

| Slots and ports: what plugs in where |   |   |   |   |   |
|---|---|---|---|---|---|
| Every card checked against the electrical width of its slot, and all the cards together. Cards that move over are not bought again but take a slot. |   |   |   |   |   |
| Station | Card | Buy or move | Goes in | Card needs | How the rest connects |
| PSY-1, PSY-2 | SER-2 serial card | Buy | x16 low-profile slot (Gen4 x16) | x1 Gen2, low-profile bracket | Two RS-485 Modbus loops |
| PSY-1, PSY-2 | NIC-1 network card | Buy | x1 low-profile slot (Gen3) | x1 Gen3, low-profile bracket | DAQ chassis on the card, plant network on the built-in 1GbE. Both slots used |
| SND-1 | GPU-16 graphics card | Buy | Slot 1: x16, Gen5, double-width clear | x16 connector, x8 link, double-width | Takes the space of two slots. The display runs from the card or the built-in outputs |
| SND-1 | NIC-1 network card | Buy | Slot 3: x1 Gen3 | x1 Gen3 | Front ends on the card, plant network on the built-in 2.5GbE. Slot 2 stays free |
| CMP-1 | PXIe host card | Moves over | x8 slot (Gen4 x8) | x8 Gen3 electrical, half length | Must not go in a slot wired x4: it stalled there on the bench |
| CMP-1 | GPU-04 graphics card | Buy | First x16 slot | x16 connector, x8 link | Two existing 24 in displays. Plant network on the built-in 10GBASE-T, to the new 10-gig drop. 1GbE port and two x16 slots free |
| LIF-1, LIF-2 | No cards |   | One x4 slot, empty |   | DAQ chassis and plant network on two of four built-in 2.5GbE ports. Four Modbus loops on the four built-in isolated serial ports |
| AIR-1 | GPU-20 graphics card | Buy | Slot 1: x16, Gen5 | x16, single-width, 130 W | Two existing 27 in displays |
| AIR-1 | NIC-10 network card | Buy | Slot 2: x16 connector, wired Gen4 x4 | x4 Gen3 electrical | One port per camera, jumbo frames on. The card needs x4 and the slot is wired x4. Plant network on the built-in 2.5GbE |
| DYN-1 | Torque card | Moves over | PCI slot 1: 32-bit, 5 V, full length | 32-bit PCI, 5 V, full length |   |
| DYN-1 | Encoder card | Moves over | PCI slot 2: 32-bit, 5 V, full length | 32-bit PCI, 5 V, full length | Both PCI slots used. Power analyzer and brake controller on the two built-in serial ports set to RS-232. USB DAQ on USB. PC is 4U, 17.7 in deep, in a 5U, 24 in space |
| ANL-1, ANL-2 | No cards |   |   |   | Two 27 in displays on the built-in graphics (3 outputs). Plant network on the built-in 2.5GbE |
| ANL-3 | GPU-04 graphics card | Buy | First x16 slot | x16 connector, x8 link | Two 27 in displays. Plant network on a built-in port |
| FLD-1, -2, -3 | SER-U adapter | Buy | USB-A | USB-A | Attended use. USB DAQ takes a USB 3 port. The catalog does not list the USB ports on the FHL-500: confirm it has two USB-A ports, one of them USB 3 |

**Sheet: Log summary**

| What the performance log shows |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Monitoring log, September 14 to 27, 2026, one line per station per hour. The field laptops are not on the monitoring. |   |   |   |   |   |   |   |   |   |   |
| Two hours are missing for every station on September 20 (02:00 and 03:00). DYN-1 has no lines for the weekends, so it was probably switched off. |   |   |   |   |   |   |   |   |   |   |
| Station | Hours logged | CPU, 95th percentile of hourly average, % | Hours above 70% CPU | Highest committed memory, GB | Memory fitted now, GB | Hours over fitted memory | Written to data drive in 2 weeks, TB | Highest hourly write, MB/s | Highest hourly graphics use, % | Lowest free data space, GB |
| PSY-1 | 334 | 39.9 | 0 | 11.2 | 16 | 0 | 0.106 | 0.2 | 0 | 291 |
| PSY-2 | 334 | 39.5 | 0 | 10.7 | 16 | 0 | 0.102 | 0.2 | 0 | 305 |
| SND-1 | 334 | 95.2 | 110 | 44.6 | 32 | 110 | 4.346 | 20.95 | 0 | 142 |
| CMP-1 | 334 | 55 | 0 | 57.3 | 64 | 0 | 16.731 | 96.59 | 0 | 1746 |
| LIF-1 | 334 | 26.6 | 0 | 8.9 | 16 | 0 | 0.049 | 0.06 | 0 | 730 |
| LIF-2 | 334 | 26.5 | 0 | 9.4 | 16 | 0 | 0.049 | 0.06 | 0 | 706 |
| AIR-1 | 334 | 87 | 58 | 83.9 | 64 | 77 | 5.7 | 25.61 | 96.3 | 912 |
| DYN-1 | 240 | 60 | 0 | 9.8 | 8 | 60 | 0.421 | 1.66 | 0 | 64 |
| ANL-1 | 334 | 60.1 | 3 | 97.4 | 64 | 75 | 4.692 | 23.78 | 1.4 | 388 |
| ANL-2 | 334 | 60 | 1 | 88.6 | 64 | 68 | 5.066 | 23.63 | 1.4 | 512 |
| ANL-3 | 334 | 77.6 | 36 | 171.2 | 128 | 65 | 5.538 | 23.87 | 1.4 | 297 |
| The 95th percentile covers every logged hour, nights included. It is the linear-interpolation percentile (Excel PERCENTILE.INC). |   |   |   |   |   |   |   |   |   |   |
| SND-1 and AIR-1 write in bursts, so an hourly average understates the rate while recording. The Sizing tab uses the rate worked out from the intake form. |   |   |   |   |   |   |   |   |   |   |
| AIR-1 was logged at 240 frames/s. Its disk numbers are about half of what it needs at 480. Its memory number stands, because memory depends on the batch size. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Alternatives**

| Cheaper or requested builds that were ruled out |   |   |   |   |
|---|---|---|---|---|
| The costs use catalog prices. Each one covers one PC and includes the parts it would need. |   |   |   |   |
| Station | Build | Cost, each | Recommended, each | Why not |
| PSY | FX-80 mini PC, with SSD-S480 and UPS-750 | 1675 | 1773 | Has the ports, but its N97 is an N-series processor. PsychroTest does not support those, and it has 4 cores where 6 are recommended. |
| SND | Same PC with GPU-24, for a 128-mic array | 6133 | 4403 | The array is not funded or in the FY27 or FY28 plan. Three weeks of 140 channels would also need about 12.9 TB with margin, more than this tower holds. |
| CMP | T210 tower, MEM-T128, 2 x SSD-M4 mirrored, NIC-10, UPS-1500 | 5230 | 11455 | The mirror holds 4 TB against 5.18 needed. Each drive is rated 2,400 TB of writes against 2,592 needed. No ECC memory. |
| CMP | As recommended, with UPS-750 | 10875 | 11455 | Our estimate is 450 to 500 W for the PC and two displays under load, right at the 500 W limit of the UPS-750. |
| LIF | C110 desktop, one a year for 5 years (PC only) | 5225 | 3205 | Rated to 35 C against 57 needed. Two slots cannot take two 2-port serial cards and a network card. Fans pull in the dust. |
| LIF | FX-80 mini PC, or IPC-320 rack PC | not priced | 3205 | Both are rated to 50 C against 57 needed. The FX-80 has two serial ports of the four needed. The IPC-320 is 17.7 in deep and the cabinet is 10. |
| AIR | W410 Xeon workstation, MEM-W128, SSD-U7, GPU-20, NIC-10 | 10640 | 5820 | Requested. It would do the job, but the T210 meets every need for less. |
| AIR | Recommended build with 2 x SSD-M2 striped | 5350 | 5820 | Fast enough (3,000 MB/s against 2,986), but holds 4 TB against 6.72 needed. |
| DYN | Any other base unit | not priced | 3690 | Only the IPC-320 has PCI slots. SSD-S480 is too small: 864 GB needed. |
| ANL-1, -2 | C110 desktop | not priced | 4040 | Takes 64 GB at most, against 121.8 needed. |
| ANL-3 | T210 tower | not priced | 9735 | Takes 128 GB at most, against 214 needed. |
| ANL | A 20 GB graphics card (GPU-20) in each PC | 5520 | 4040 | Requested. No script in the library uses gpuArray and ModalCor does not use a card. Highest graphics use in the log is 1.4%. Cost shown is for ANL-1. |
| FLD | Tuffline 14 Lite, with SER-U | 2695 | 4670 | Rated to 45 C against 51 needed. 7 h fixed battery at full brightness against 8. 500 nit screen, IP53. |
| FLD | B200 office laptop | not priced | 4670 | Rated to 35 C, 300 nit screen, no weather protection. Same kind as the ones they carry now. |

**Sheet: Options**

| Options, priced separately |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Not in the total and not in the Parts list. Each one needs its own yes. |   |   |   |   |   |   |   |   |   |   |
| Option | For | Cat. no. | Description | Qty | Unit price | Extended | Lead, weeks | Decide by | Recommended? | Why |
| Cellular modems | FLD-1, -2, -3 | LTE-500 | 4G/5G modem for FHL-500 or FHL-300 | 3 | 270 | 810 | 0 | 2027-02-15 | Yes | Sends the day's 7.4 GB home from the roof. Factory fitted, so it has to be on the same order as the laptops. A data plan is extra and not in the catalog. |
| Spare data drive | CMP-1 | SSD-U7 | 7.68 TB TLC NVMe, enterprise 1 DWPD, U.2 15 mm Gen4 x4 | 1 | 1640 | 1640 | 8 | 2026-11-23 | Worth considering | These drives take 8 weeks to arrive. If one fails, a spare on the shelf restores the mirror the same day. |

**Sheet: Assumptions**

| Assumptions, and what to confirm before ordering |   |   |   |
|---|---|---|---|
| Station | Kind | What | When |
| All | Assumed | Prices exclude sales tax. Data plans, patch cables, imaging labor and disposal of the old PCs are not priced: none is in the catalog. |   |
| PSY | Assumed | 12 months of data is 100 runs per room (2 a week, 50 weeks). |   |
| PSY | Confirm | The DAQ chassis and the instrument network switch, if any, plug into the new UPS too. Otherwise a power bump still ends the test. Check that their load and the PC's stay under 500 W. | Before PSY-1 order |
| SND | Assumed | Source maps use the 64 array channels only. The 12 single channels are recorded with the array but not mapped. |   |
| SND, AIR | Assumed | Striped drives: if one drive fails, everything on the pair is gone. LC-014 allows this because these runs can be repeated the same day. |   |
| CMP | Assumed | "The last 2 runs" means two complete runs. With a third one being recorded the drives are 81% full, so it fits, but clear the oldest run before starting a fourth. |   |
| CMP | Assumed | The PC and two displays draw 450 to 500 W under load. This is our estimate. The chassis stays on its own UPS. |   |
| CMP | Confirm | The test server end of the new link runs at 10 Gb/s. If it does not, the copy stays limited by the server. | Before the swap |
| LIF | Assumed | These cells run all year, so drive life uses 52 weeks rather than 50. Two complete runs are kept while a third records. |   |
| LIF | Confirm | The cabinet's 24 VDC supply has spare capacity for the PC (allow 60 W) plus recharging the buffer module, and the buffer module fits on the DIN rail. Put the DAQ chassis behind the buffer module too if it runs on 24 V. | Before LIF-1 order |
| AIR | Assumed | Camera link load is pixel data only: 79.6% of 10 Gb/s. Packet overhead with jumbo frames adds 1 to 2%, still under 90%. |   |
| AIR | Watch | The PC is rated to 35 C and needs 34. It passes with 1 C to spare. If the lab runs hotter next summer, move the PC before anything else. |   |
| DYN | Assumed | The rack rails and the 24 in display on the arm stay. The torque and encoder cards and the USB DAQ move over. |   |
| ANL | Assumed | Data written in 5 years comes from the log, because there is no instrument feeding these PCs. |   |
| FLD | Assumed | No log for these laptops. Memory follows the software's 16 GB. Adapters are bought new because the form does not say any exist. |   |
| FLD | Assumed | The catalog gives no write speed or TBW for the built-in laptop drive. The need is tiny: 0.4 MB/s and 11.5 TB over 5 years. |   |
| FLD | Confirm | The FHL-500 has two USB-A ports, one of them USB 3, for the DAQ and the RS-485 adapter. | Before FLD order |

**Sheet: Catalog data**

| Catalog data used by this workbook |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied from Lab PC Catalog, FY27, issued October 1, 2026. The other tabs look up prices, lead times and ratings here. |   |   |   |   |   |   |   |   |   |   |
| Cat. no. | Category | Description | Lead, weeks | Price, each | Max operating temp, C | Cores | Memory, GB | Capacity, TB | Sustained write, MB/s | Rated TBW |
| FHD-110 | Base unit | Corvane C110 compact desktop, Core i5-14500, 14C (6P+8E), to 5.0 GHz, 16 GB DDR5 | 2 | 1045 | 35 | 14 | 16 |   |   |   |
| FHD-210 | Base unit | Corvane T210 tower desktop, Core i7-14700, 20C (8P+12E), to 5.4 GHz, 32 GB DDR5 | 3 | 1890 | 35 | 20 | 32 |   |   |   |
| FHW-410 | Base unit | Corvane W410 workstation tower, Xeon w5-2465X, 16C/32T, to 4.7 GHz, 64 GB DDR5 ECC | 6 | 6150 | 35 | 16 | 64 |   |   |   |
| FHI-320 | Base unit | Stahlmann IPC-320 4U rack industrial PC, Core i7-12700E, 12C (8P+4E), to 4.8 GHz, 16 GB DDR4 | 6 | 3380 | 50 | 12 | 16 |   |   |   |
| FHR-150 | Base unit | Stahlmann FX-150 fanless box PC, wide temp, Core i7-12700TE, 12C (8P+4E), to 4.6 GHz, 16 GB DDR4 wide-temp | 8 | 2490 | 60 | 12 | 16 |   |   |   |
| FHR-80 | Base unit | Stahlmann FX-80 fanless mini PC, Processor N97, 4C, to 3.6 GHz, 8 GB DDR5 | 4 | 1180 | 50 | 4 | 8 |   |   |   |
| FHL-500 | Base unit | Tuffline 14 Pro fully rugged laptop, 14 in, Core Ultra 7 165U, 12C, to 4.9 GHz, 16 GB | 5 | 4420 | 60 | 12 | 16 |   |   |   |
| FHL-300 | Base unit | Tuffline 14 Lite semi-rugged laptop, 14 in, Core Ultra 5 135U, 12C, to 4.4 GHz, 16 GB | 3 | 2610 | 45 | 12 | 16 |   |   |   |
| FHL-200 | Base unit | Corvane B200 office laptop, 14 in, Core Ultra 5 125U, 12C, to 4.3 GHz, 16 GB | 2 | 1420 | 35 | 12 | 16 |   |   |   |
| MEM-C32 | Memory | 32 GB total (replaces standard 16 GB), DDR5-4800 UDIMM, for FHD-110 | 2 | 235 |   |   | 32 |   |   |   |
| MEM-C64 | Memory | 64 GB total (replaces standard 16 GB), DDR5-4800 UDIMM, for FHD-110 | 2 | 510 |   |   | 64 |   |   |   |
| MEM-T64 | Memory | 64 GB total (replaces standard 32 GB), DDR5-5600 UDIMM, 2 x 32, for FHD-210 | 2 | 430 |   |   | 64 |   |   |   |
| MEM-T128 | Memory | 128 GB total (replaces standard 32 GB), DDR5 UDIMM, 4 x 32, runs at 3600, for FHD-210 | 4 | 1080 |   |   | 128 |   |   |   |
| MEM-W128 | Memory | 128 GB total (replaces standard 64 GB), DDR5-4800 ECC RDIMM, 4 x 32, for FHW-410 | 5 | 960 |   |   | 128 |   |   |   |
| MEM-W256 | Memory | 256 GB total (replaces standard 64 GB), DDR5-4800 ECC RDIMM, 4 x 64, for FHW-410 | 7 | 2340 |   |   | 256 |   |   |   |
| MEM-W512 | Memory | 512 GB total (replaces standard 64 GB), DDR5-4800 ECC RDIMM, 8 x 64, for FHW-410 | 7 | 5280 |   |   | 512 |   |   |   |
| MEM-I32 | Memory | 32 GB total (replaces standard 16 GB), DDR4-3200 UDIMM, for FHI-320 | 3 | 190 |   |   | 32 |   |   |   |
| MEM-I64 | Memory | 64 GB total (replaces standard 16 GB), DDR4-3200 UDIMM, for FHI-320 | 3 | 395 |   |   | 64 |   |   |   |
| MEM-R32 | Memory | 32 GB total (replaces standard 16 GB), DDR4-3200 SO-DIMM, wide-temp, for FHR-150 | 4 | 260 |   |   | 32 |   |   |   |
| MEM-L32 | Memory | 32 GB total (factory option), LPDDR5, for FHL-500, FHL-300 | 0 | 290 |   |   | 32 |   |   |   |
| SSD-M1 | Drive | 1 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 2 | 135 | 70 |   |   | 1 | 900 | 600 |
| SSD-M2 | Drive | 2 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 3 | 245 | 70 |   |   | 2 | 1500 | 1200 |
| SSD-M4 | Drive | 4 TB TLC NVMe, client, M.2 2280 Gen4 x4 | 4 | 480 | 70 |   |   | 4 | 1700 | 2400 |
| SSD-U3 | Drive | 3.84 TB TLC NVMe, enterprise 1 DWPD, U.2 15 mm Gen4 x4 | 6 | 870 | 70 |   |   | 3.84 | 4000 | 7000 |
| SSD-U7 | Drive | 7.68 TB TLC NVMe, enterprise 1 DWPD, U.2 15 mm Gen4 x4 | 8 | 1640 | 70 |   |   | 7.68 | 5500 | 14000 |
| SSD-U15 | Drive | 15.36 TB TLC NVMe, enterprise 1 DWPD, U.2 15 mm Gen4 x4 | 10 | 3190 | 70 |   |   | 15.36 | 5500 | 28000 |
| SSD-S480 | Drive | 0.48 TB TLC SATA, industrial, power-loss protected, 2.5 in SATA 6 Gb/s | 3 | 185 | 85 |   |   | 0.48 | 420 | 870 |
| SSD-S960 | Drive | 0.96 TB TLC SATA, industrial, power-loss protected, 2.5 in SATA 6 Gb/s | 3 | 310 | 85 |   |   | 0.96 | 450 | 1750 |
| SSD-S1920 | Drive | 1.92 TB TLC SATA, industrial, power-loss protected, 2.5 in SATA 6 Gb/s | 4 | 565 | 85 |   |   | 1.92 | 450 | 3500 |
| GPU-04 | Graphics card | NVIDIA RTX A400, 4 GB | 2 | 175 |   |   | 4 |   |   |   |
| GPU-16 | Graphics card | NVIDIA RTX 2000 Ada, 16 GB | 3 | 760 |   |   | 16 |   |   |   |
| GPU-20 | Graphics card | NVIDIA RTX 4000 Ada, 20 GB | 5 | 1480 |   |   | 20 |   |   |   |
| GPU-24 | Graphics card | NVIDIA RTX 4500 Ada, 24 GB | 5 | 2490 |   |   | 24 |   |   |   |
| GPU-32 | Graphics card | NVIDIA RTX 5000 Ada, 32 GB | 6 | 4350 |   |   | 32 |   |   |   |
| NIC-1 | Network card | 1-port 2.5GbE, Intel I226 | 2 | 68 |   |   |   |   |   |   |
| NIC-4 | Network card | 4-port 1GbE, Intel I350 | 2 | 235 |   |   |   |   |   |   |
| NIC-10 | Network card | 2-port 10GBASE-T, Intel X550 | 3 | 410 |   |   |   |   |   |   |
| SER-2 | Serial card | 2-port RS-422/485, isolated 2.5 kV | 2 | 215 |   |   |   |   |   |   |
| SER-U | Serial adapter | USB to RS-485 adapter, isolated, 6 ft | 1 | 85 |   |   |   |   |   |   |
| UPS-750 | UPS | 750 VA / 500 W line-interactive, tower | 2 | 310 | 40 |   |   |   |   |   |
| UPS-1500 | UPS | 1500 VA / 1350 W online, tower | 3 | 890 | 40 |   |   |   |   |   |
| UPS-DC | UPS | 24 VDC buffer module, 10 A, DIN rail | 4 | 345 | 60 |   |   |   |   |   |
| MON-24 | Display | 24 in 1920 x 1200 IPS | 1 | 185 |   |   |   |   |   |   |
| MON-27 | Display | 27 in 2560 x 1440 IPS | 1 | 295 |   |   |   |   |   |   |
| PNL-15 | Display | 15 in industrial touch panel, 0 to 50 C | 6 | 920 | 50 |   |   |   |   |   |
| BAT-500 | Laptop accessory | Second hot-swap battery for FHL-500 | 2 | 165 |   |   |   |   |   |   |
| LTE-500 | Laptop accessory | 4G/5G modem for FHL-500 or FHL-300 | 0 | 270 |   |   |   |   |   |   |
