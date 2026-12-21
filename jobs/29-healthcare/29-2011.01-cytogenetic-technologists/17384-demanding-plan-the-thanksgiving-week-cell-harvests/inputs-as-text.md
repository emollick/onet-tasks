# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CG-SOP-014\_Culture\_timing\_and\_harvest\_rev9.docx

[Open the file](inputs/CG-SOP-014_Culture_timing_and_harvest_rev9.docx) · Word document, 39 KB

#### CG-SOP-014 Culture timing and harvest

Applies to all suspension and flask cultures in Cytogenetics. Slide making, banding and analysis are in CG-SOP-015 to 018.

##### 1 How time is counted

Culture age runs from set-up to the first spin of the harvest. Colcemid goes in before the first spin, and that time counts as part of the culture age. The harvest ends when the pellet is under the third change of fixative. Fixed pellets keep at -20 C, and slides can wait.

##### 2 Culture types and windows

| **Code** | **Culture**                             | **Target**    | **Window**    | **Notes**                                                                                               |
|----------|-----------------------------------------|---------------|---------------|---------------------------------------------------------------------------------------------------------|
| BM24     | Marrow, no mitogen                      | 24 h          | 18 to 30 h    |                                                                                                         |
| BM48     | Marrow, no mitogen                      | 48 h          | 42 to 54 h    |                                                                                                         |
| PB72     | Blood with PHA                          | 72 h          | 68 to 76 h    |                                                                                                         |
| CPG72    | Blood with CpG oligonucleotide and IL-2 | 72 h          | 68 to 80 h    | CpG goes in at set-up                                                                                   |
| DEB72    | Chromosome breakage, blood with PHA     | 72 h          | 68 to 76 h    | DEB goes in at 24 h (22 to 26 h). One tube with and one without DEB, for patient and for normal control |
| HR       | Blood with PHA, synchronized            | See section 3 | See section 3 | High resolution                                                                                         |
| SF       | Skin fibroblasts, T25 flask             | By growth     | By growth     | Read the flask, not the clock. Counts as one tube at harvest                                            |

A harvest outside its window is allowed when there is a reason and the director signs for it beforehand.

##### 3 High-resolution sequence (HR)

1.  Grow at least 48 h from set-up before methotrexate goes in, and no more than 80 h.

2.  Methotrexate block: 17 h (16 to 18 h).

3.  Wash and add thymidine to release.

4.  First spin 5 h after release (4 h 45 min to 5 h 30 min). Short colcemid goes in for the last part of this.

##### 4 Setting up

- Marrow is set up on the day it arrives.

- Heparin blood may be kept at room temperature and set up at any time up to 72 h after collection.

- Set-up can start about 15 min after the courier arrives.

- All tubes of one specimen do not have to be set up at the same time.

##### 5 Hand harvest

- The harvest hood takes one hand batch at a time, up to 8 tubes.

- A batch takes 2 h 15 min from first spin to the third change of fixative. The technologist stays with it throughout.

- Allow 45 min from opening the lab to the first spin of the day, for colcemid and warming KCl.

- One technologist does no more than two hand batches in a day.

- Colcemid, KCl and fixative settings for hand batches are on bench card CG-WI-031 at the hood. They do not need repeating on a harvest plan.

##### 6 Robot harvest

Held for HX-24 settings. To be added when the settings are approved (trial CG-VAL-26-03).

##### 7 Turnaround

| **Group**                  | **Final report within** |
|----------------------------|-------------------------|
| New acute leukemia         | 7 days of receipt       |
| Newborn blood              | 7 days of receipt       |
| Other marrow and CLL blood | 21 days of receipt      |
| Other blood, fibroblasts   | 28 days of receipt      |

##### Revision history

| **Rev** | **Date**    | **Change**                                                        |
|---------|-------------|-------------------------------------------------------------------|
| 9       | 3 Aug 2026  | Section 6 held for HX-24. Hand batch time corrected to 2 h 15 min |
| 8       | 12 Jan 2026 | DEB72 moved here from CG-SOP-022                                  |
| 7       | 9 Jun 2025  | CPG72 replaces TPA culture                                        |

## CG-VAL-26-03\_trial\_plan.docx

[Open the file](inputs/CG-VAL-26-03_trial_plan.docx) · Word document, 38 KB

#### CG-VAL-26-03 Trial plan, Corvane HX-24 harvester

Prepared by Sharon Garcia. Approved by Julia Rice, 31 August 2026.

##### Purpose

To find the colcemid time, KCl dwell and load size to use on the HX-24, and to see how it compares with hand harvest.

##### Specimens

Leftover clinical material and volunteer donor blood, all de-identified. Each culture is a separate specimen. Codes are those in CG-SOP-014. Yahara adds colcemid by hand at the incubator. The robot does everything from the first spin on. Final colcemid concentration is 0.05 µg/mL throughout. KCl is 0.075 M at 37 C.

##### What is measured

| **Field in results file** | **Meaning**                                                                 |
|---------------------------|-----------------------------------------------------------------------------|
| colcemid_min              | Minutes from adding colcemid to the first spin                              |
| kcl_dwell_min             | Robot: dwell time entered in the program. Hand: KCl time on the bench timer |
| rack_position             | Position in the robot rack, 1 to 24. Blank for hand                         |
| cells_x10e6_per_tube      | Cells inoculated, millions                                                  |
| mitotic_index_pct         | Mitotic cells per 100 nuclei                                                |
| analyzable_metaphases     | Count on two slides from that culture                                       |
| band_level                | Bands per haploid set, mean of five cells                                   |
| broken_metaphases_pct     | Metaphases with scattered or missing chromosomes                            |

##### Acceptance

Each culture is judged on its own, on all three measures. A way of working is accepted when at least 90% of its cultures pass.

| **Measure**           | **Marrow**  | **Blood**   |
|-----------------------|-------------|-------------|
| Analyzable metaphases | 20 or more  | 25 or more  |
| Band level            | 400 or more | 550 or more |
| Broken metaphases     | 15% or less | 15% or less |

##### After the trial

The supervisor proposes settings and limits to the director. Nothing goes on the robot for patients until the director has signed them.

## Culture\_list\_19Nov2026.xlsx

[Open the file](inputs/Culture_list_19Nov2026.xlsx) · Excel workbook, 11 KB

**Sheet: In incubator**

| Yahara Regional Blood Center - Cytogenetics     Incubator list printed Thu 19 Nov 2026 13:00 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Culture | Type | Age/sex | Referral | Set up | Incubator | Due | Who / note |
| CG26-2402A | PB72 | 12 M | Developmental delay | 2026-11-17 10:30 | Inc 1 | Fri 20 | Weekend list |
| CG26-2402B | PB72 | 12 M | Developmental delay | 2026-11-17 10:30 | Inc 2 | Fri 20 | Weekend list |
| CG26-2407A | PB72 | 30 F | Recurrent pregnancy loss | 2026-11-18 10:45 | Inc 1 | Sat 21 | Weekend list |
| CG26-2407B | PB72 | 30 F | Recurrent pregnancy loss | 2026-11-18 10:45 | Inc 2 | Sat 21 | Weekend list |
| CG26-2409A | CPG72 | 69 M | CLL | 2026-11-18 15:10 | Inc 1 | Sat 21 | Weekend list |
| CG26-2409B | CPG72 | 69 M | CLL | 2026-11-18 15:10 | Inc 2 | Sat 21 | Weekend list |
| CG26-2412B | BM48 | 66 F | MDS | 2026-11-18 11:05 | Inc 2 | Fri 20 | Weekend list |
| CG26-2414A | BM24 | 50 M | AML, day 28 | 2026-11-19 11:00 | Inc 1 | Fri 20 | Weekend list |
| CG26-2414B | BM48 | 50 M | AML, day 28 | 2026-11-19 11:00 | Inc 2 | Sat 21 | Weekend list |
| CG26-2291A | SF (T25 flask) | 19 F | Bone marrow failure, germline confirmation | 2026-11-05 14:00 | Inc 1 |   | See flask log |
| CG26-2291B | SF (T25 flask) | 19 F | Bone marrow failure, germline confirmation | 2026-11-05 14:00 | Inc 2 |   | See flask log |
| CG26-2318A | SF (T25 flask) | 44 M | del(7q) in marrow, germline confirmation | 2026-11-06 10:30 | Inc 1 |   | See flask log |
| CG26-2318B | SF (T25 flask) | 44 M | del(7q) in marrow, germline confirmation | 2026-11-06 10:30 | Inc 2 |   | See flask log |
| CG26-2276A | SF (T25 flask) | 8 M | RUNX1 family, germline confirmation | 2026-11-02 15:00 | Inc 1 |   | See flask log |
| CG26-2276B | SF (T25 flask) | 8 M | RUNX1 family, germline confirmation | 2026-11-02 15:00 | Inc 2 |   | See flask log |

**Sheet: Expected**

| Expected specimens, courier bookings Fri 20 - Wed 25 Nov. No courier Thu 26 - Sun 29. Next run Mon 30 Nov 10:00. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Culture letters run A, B, C in the order shown. Est. yield is from the CBC or the last specimen, 10^6 cells per tube after inoculation (marrow only). Blood: referring WBC, K/uL. |   |   |   |   |   |   |   |   |   |   |
| Accession | From | Specimen | Age/sex | Referral | Collected | Due in lab | Cultures booked | Tubes | Est. yield / WBC | Note |
| CG26-2417 | Sauk Bluffs Clinic, Baraboo | PB, Na-hep | 34 F | Recurrent pregnancy loss | 2026-11-19 15:40 | 2026-11-20 10:15 | A PB72, B PB72 | 2 | WBC 6.8 |   |
| CG26-2418 | Sauk Bluffs Clinic, Baraboo | PB, Na-hep | 36 M | Recurrent pregnancy loss, partner of previous | 2026-11-19 15:45 | 2026-11-20 10:15 | A PB72, B PB72 | 2 | WBC 7.1 |   |
| CG26-2419 | Kegonsa Children's Clinic, Madison | PB, Na-hep | 4 M | Global developmental delay | 2026-11-19 16:20 | 2026-11-20 10:15 | A PB72, B PB72 | 2 | WBC 8.0 | 2 mL only |
| CG26-2420 | Rock River Regional, Janesville | PB, Na-hep | 29 F | Primary ovarian insufficiency | 2026-11-20 09:30 | 2026-11-20 14:30 | A PB72, B PB72 | 2 | WBC 5.9 |   |
| CG26-2421 | Lake Waubesa Oncology, Monona | PB, Na-hep | 67 M | CLL, pre-treatment | 2026-11-20 08:50 | 2026-11-20 14:30 | A CPG72, B CPG72 | 2 | WBC 41 |   |
| CG26-2422 | Coulee Valley Hospital, La Crosse | PB, Na-hep | 31 M | Azoospermia | 2026-11-20 14:00 | 2026-11-21 09:15 | A PB72, B PB72 | 2 | WBC 6.2 |   |
| CG26-2423 | Coulee Valley Hospital, La Crosse | PB, Na-hep | 7 F | Short stature, r/o 45,X | 2026-11-20 14:10 | 2026-11-21 09:15 | A PB72, B PB72 | 2 | WBC 7.7 |   |
| CG26-2424 | Kegonsa Children's Clinic, Madison | PB, Na-hep | 2 M | Dysmorphic features | 2026-11-20 16:00 | 2026-11-21 09:15 | A PB72, B PB72 | 2 | WBC 9.4 |   |
| CG26-2425 | Kegonsa Children's Clinic, Madison | PB, Na-hep | 3 F | r/o subtle deletion 5q35; high resolution asked for | 2026-11-20 16:10 | 2026-11-21 09:15 | A HR, B HR, C PB72 | 3 | WBC 8.8 |   |
| CG26-2426 | St. Odile Medical Center, Madison | BM aspirate | 59 M | Anemia, r/o MDS | 2026-11-20 17:30 | 2026-11-21 09:15 | A BM24, B BM48 | 2 | 8.2 | 24 h tube goes on weekend list (Sun) |
| CG26-2427 | Sauk Bluffs Clinic, Baraboo | PB, Na-hep | 33 F | Recurrent pregnancy loss | 2026-11-23 07:50 | 2026-11-23 10:00 | A PB72, B PB72 | 2 | WBC 6.0 |   |
| CG26-2428 | Sauk Bluffs Clinic, Baraboo | PB, Na-hep | 35 M | Partner of previous | 2026-11-23 07:55 | 2026-11-23 10:00 | A PB72, B PB72 | 2 | WBC 5.5 |   |
| CG26-2429 | St. Odile Medical Center, Madison | BM aspirate | 46 F | New AML | 2026-11-23 08:20 | 2026-11-23 10:00 | A BM24, B BM24, C BM48 | 3 | 13.5 |   |
| CG26-2430 | Lake Waubesa Oncology, Monona | BM aspirate | 71 M | MDS, restaging | 2026-11-23 08:10 | 2026-11-23 10:00 | A BM24, B BM48 | 2 | 6.4 |   |
| CG26-2431 | Kegonsa Children's Clinic, Madison | PB, Na-hep | 6 M | Short stature, low platelets, r/o Fanconi anemia | 2026-11-23 08:30 | 2026-11-23 10:00 | A DEB72 no DEB, B DEB72 + DEB | 2 | WBC 3.1 |   |
| CG26-2432 | Yahara donor room | PB, Na-hep | adult donor | Normal control for DEB test above | 2026-11-23 09:15 | 2026-11-23 10:00 | A DEB72 no DEB, B DEB72 + DEB | 2 | WBC 6.6 | Terry collects from donor room |
| CG26-2433 | Kegonsa Children's Clinic, Madison | PB, Na-hep | 11 F | Learning disability | 2026-11-23 11:00 | 2026-11-23 14:30 | A PB72, B PB72 | 2 | WBC 7.2 |   |
| CG26-2434 | Rock River Regional, Janesville | PB, Na-hep | 28 M | Oligospermia | 2026-11-23 10:40 | 2026-11-23 14:30 | A PB72, B PB72 | 2 | WBC 6.9 |   |
| CG26-2435 | Rock River Regional, Janesville | PB, Na-hep | 40 F | Brother with balanced translocation | 2026-11-23 10:45 | 2026-11-23 14:30 | A PB72, B PB72 | 2 | WBC 5.7 |   |
| CG26-2436 | Lake Waubesa Oncology, Monona | PB, Na-hep | 72 F | CLL, progression | 2026-11-23 11:20 | 2026-11-23 14:30 | A CPG72, B CPG72 | 2 | WBC 88 |   |
| CG26-2437 | Rock River Regional, Janesville | PB, Na-hep | 64 M | CLL, new | 2026-11-23 11:05 | 2026-11-23 14:30 | A CPG72, B CPG72 | 2 | WBC 27 |   |
| CG26-2438 | Rock River Regional, Janesville | BM aspirate | 52 M | New CML, chronic phase | 2026-11-23 10:30 | 2026-11-23 14:30 | A BM24, B BM48 | 2 | 16 |   |
| CG26-2439 | St. Odile Medical Center, Madison | BM aspirate | 38 F | AML, day +100 after transplant | 2026-11-23 12:10 | 2026-11-23 14:30 | A BM24, B BM48 | 2 | 1.8 | Last specimen 1.6 |
| CG26-2440 | Kegonsa Children's Clinic, Madison | BM aspirate | 5 M | B-ALL, end of induction | 2026-11-23 12:00 | 2026-11-23 14:30 | A BM24, B BM24 | 2 | 6.5 |   |
| CG26-2441 | Sauk Bluffs Clinic, Baraboo | PB, Na-hep | 30 F | Recurrent pregnancy loss | 2026-11-24 07:45 | 2026-11-24 10:00 | A PB72, B PB72 | 2 | WBC 6.4 |   |
| CG26-2442 | Sauk Bluffs Clinic, Baraboo | PB, Na-hep | 32 M | Partner of previous | 2026-11-24 07:50 | 2026-11-24 10:00 | A PB72, B PB72 | 2 | WBC 7.0 |   |
| CG26-2443 | St. Odile Medical Center, Madison | BM aspirate | 63 M | New AML | 2026-11-24 08:15 | 2026-11-24 10:00 | A BM24, B BM24, C BM48 | 3 | 14.2 |   |
| CG26-2444 | St. Odile Medical Center, Madison | BM aspirate | 57 F | MPN, JAK2 positive | 2026-11-24 08:30 | 2026-11-24 10:00 | A BM24, B BM24, C BM48 | 3 | 9.8 |   |
| CG26-2445 | Lake Waubesa Oncology, Monona | BM aspirate | 74 F | MDS, new | 2026-11-24 08:00 | 2026-11-24 10:00 | A BM24, B BM24, C BM48 | 3 | 7.1 |   |
| CG26-2446 | Kegonsa Children's Clinic, Madison | PB, Na-hep | 9 M | Autism, developmental delay | 2026-11-24 11:10 | 2026-11-24 14:30 | A PB72, B PB72 | 2 | WBC 8.3 |   |
| CG26-2447 | Coulee Valley Hospital, La Crosse | PB, Na-hep | 27 M | Father of child with unbalanced karyotype | 2026-11-24 09:50 | 2026-11-24 14:30 | A PB72, B PB72 | 2 | WBC 6.1 |   |
| CG26-2448 | Coulee Valley Hospital, La Crosse | PB, Na-hep | 70 M | CLL, new | 2026-11-24 09:40 | 2026-11-24 14:30 | A CPG72, B CPG72 | 2 | WBC 35 |   |
| CG26-2449 | Coulee Valley Hospital, La Crosse | BM aspirate | 79 M | Pancytopenia, r/o MDS | 2026-11-24 09:30 | 2026-11-24 14:30 | A BM24, B BM48 | 2 | 2.2 | CBC WBC 1.0 |
| CG26-2450 | St. Odile Medical Center, Madison | BM aspirate | 22 M | B-ALL, relapse | 2026-11-24 11:45 | 2026-11-24 14:30 | A BM24, B BM24, C BM48 | 3 | 12 |   |
| CG26-2451 | Rock River Regional, Janesville | BM aspirate | 48 F | CML, 12 months on treatment | 2026-11-24 10:50 | 2026-11-24 14:30 | A BM24, B BM48 | 2 | 7.6 |   |
| CG26-2452 | Kegonsa Children's Clinic, Madison | BM aspirate | 4 F | New B-ALL | 2026-11-25 08:00 | 2026-11-25 10:00 | A BM24, B BM24, C BM48 | 3 | 15.5 |   |
| CG26-2453 | St. Odile Medical Center, Madison | BM aspirate | 41 F | Suspected APL | 2026-11-25 08:20 | 2026-11-25 10:00 | A BM24, B BM24, C BM48 | 3 | 2.6 | CBC WBC 1.3. See client services message |
| CG26-2454 | Lake Waubesa Oncology, Monona | BM aspirate | 76 M | MDS on azacitidine, cycle 6 | 2026-11-25 08:10 | 2026-11-25 10:00 | A BM24, B BM48 | 2 | 1.5 | Last specimen 1.9 |
| CG26-2455 | St. Odile Medical Center, Madison | PB, Na-hep | 1 day F | Newborn, r/o trisomy 18 | 2026-11-25 08:40 | 2026-11-25 10:00 | A PB72, B PB72 | 2 | WBC 14 | 1.5 mL |
| CG26-2456 | Sauk Bluffs Clinic, Baraboo | PB, Na-hep | 38 F | Recurrent pregnancy loss | 2026-11-25 08:00 | 2026-11-25 10:00 | A PB72, B PB72 | 2 | WBC 6.6 |   |
| CG26-2457 | Rock River Regional, Janesville | BM aspirate | 55 M | CML, 6 months on treatment | 2026-11-25 10:10 | 2026-11-25 12:45 | A BM24, B BM48 | 2 | 8.8 | See client services message |
| CG26-2458 | Rock River Regional, Janesville | BM aspirate | 68 F | New AML, WBC 60 | 2026-11-25 10:20 | 2026-11-25 12:45 | A BM24, B BM24, C BM48 | 3 | 16 |   |
| CG26-2459 | Rock River Regional, Janesville | PB, Na-hep | 33 M | Family study, rob(13;14) in sister | 2026-11-25 10:00 | 2026-11-25 12:45 | A PB72, B PB72 | 2 | WBC 7.5 |   |
| CG26-2460 | Lake Waubesa Oncology, Monona | PB, Na-hep | 61 F | CLL, new | 2026-11-25 10:30 | 2026-11-25 12:45 | A CPG72, B CPG72 | 2 | WBC 52 |   |

## Email\_Drummond\_trial\_summary.eml

[Open the file](inputs/Email_Drummond_trial_summary.eml) · email, 1 KB

```
From: Ethan Drummond <edrummond@yaharablood.org>
To: Sharon Garcia <sgarcia@yaharablood.org>
Cc: Yasmin Kelly <ykelly@yaharablood.org>
Date: Mon, 26 Oct 2026 11:12:00 -0500
Subject: HX-24 trial, my read

Sharon,

All 25 runs are in the results file. My quick read, marrow first:

- Robot and hand come out level. At 45 min colcemid the robot averaged 27 analyzable metaphases per culture (12 min KCl) and hand averaged 26.3. Both well over the 20 we need.
- 60 min colcemid gives the most to look at. 39 metaphases a culture against 27, and mitotic index 2.3% against 1.7%.
- The full rack (R16, 24 marrows) held up. It averaged 27.5 metaphases and 14.7% broken, inside the limit.
- Blood I have not worked through yet. Nothing in it went badly wrong on the robot.

So I would run marrow at 60 min, 12 min KCl, 24 to a rack, and stop doing marrow by hand. It would save us about a tech day a week.

I have not gone through it culture by culture. The file has a line for each one if you want to.

Ethan
```

## Email\_Rice\_holiday\_cover.eml

[Open the file](inputs/Email_Rice_holiday_cover.eml) · email, 1 KB

```
From: Julia Rice <jrice@yaharablood.org>
To: Sharon Garcia <sgarcia@yaharablood.org>
Date: Tue, 17 Nov 2026 15:06:00 -0600
Subject: RE: Thanksgiving call-in

Sharon,

Yes to one call-in on Thursday 26 November. Sven, 08:00 to 12:00, and one hand batch. I cannot get a second person or longer hours past HR.

I agreed to it for patients whose diagnosis or treatment could suffer if we waited until Friday. Please tell me which cultures you put in it and why. If there are places left after those, use them as you see fit.

Anything that has to be harvested outside its SOP window that week needs my signature first. Give me one list with the reason for each, and I will sign it Friday before I leave.

Julia Rice, MD, PhD
Laboratory Director, Cytogenetics

> On Tue, Nov 17, 2026 at 1:40 PM Sharon Garcia wrote:
> Julia, the building is closed Thursday and we have marrows booked right up to
> Wednesday noon. Can I have someone in on Thursday morning?
```

## Email\_Richards\_HX24\_service.eml

[Open the file](inputs/Email_Richards_HX24_service.eml) · email, 1 KB

```
From: Michael Richards <mrichards@yaharablood.org>
To: Sharon Garcia <sgarcia@yaharablood.org>
Date: Tue, 17 Nov 2026 09:48:00 -0600
Subject: HX-24 field action FA-1107, Tue 24 Nov

Sharon,

Corvane confirmed the visit for field action FA-1107 on our HX-24 (serial HX24-0382).

When: Tuesday 24 November, 09:00 to 13:00
Work: replace rotor hub and bearing, replace syringe pump 1 (KCl) and the aspirator seals, update firmware to 3.2
Work order: BME-26-0914

The engineer needs the instrument empty and rinsed when he arrives at 09:00. He leaves when his own mechanical checks are done, so you should have it back at 13:00. I signed us up for this date because the next opening in our area is 12 January and Corvane wants all units done by 31 December.

I will be on site all day if you need a hand moving anything.

Michael Richards
Biomedical Equipment
```

## Email\_Tesfaye\_client\_messages.eml

[Open the file](inputs/Email_Tesfaye_client_messages.eml) · email, 1 KB

```
From: Christina Tesfaye <ctesfaye@yaharablood.org>
To: Sharon Garcia <sgarcia@yaharablood.org>
Date: Wed, 18 Nov 2026 16:25:00 -0600
Subject: Two requests for Wednesday marrows

Hi Sharon,

Two calls today about marrows booked for Wednesday the 25th. I told both you would get back to them.

1. CG26-2453, St. Odile, 41 F, suspected APL. The hematology fellow asks that you skip the overnight culture and harvest it directly the same day, so there is a t(15;17) answer on Wednesday night before everyone leaves. She said "a direct prep will do, we only need the one translocation." They are sending 3 mL in heparin and a separate EDTA tube.

2. CG26-2457, Rock River Regional, 55 M, CML, 6 months on treatment. The clinic asks that this one be harvested on Thanksgiving so it is not delayed. He has a visit on Thursday 10 December and is anxious about the result. The nurse called twice.

Let me know what to tell them.

Christina Tesfaye
Client Services
```

## Flask\_log\_fibroblasts.csv

[Open the file](inputs/Flask_log_fibroblasts.csv) · CSV table, 1 KB

| date\_read\_0900 | flask | confluence\_pct | rounded\_cells\_per\_10x\_field | medium | read\_by |
|---|---|---|---|---|---|
| 2026-11-12 | CG26-2276A | 46 | 11 | fed | SC |
| 2026-11-12 | CG26-2276B | 44 | 12 | fed | SC |
| 2026-11-12 | CG26-2291A | 5 | 1 | fed | SC |
| 2026-11-12 | CG26-2291B | 4 | 0 | fed | SC |
| 2026-11-12 | CG26-2318A | 7 | 1 | fed | SC |
| 2026-11-12 | CG26-2318B | 7 | 0 | fed | SC |
| 2026-11-13 | CG26-2276A | 58 | 14 |   | TS |
| 2026-11-13 | CG26-2276B | 56 | 13 |   | TS |
| 2026-11-13 | CG26-2291A | 6 | 1 |   | TS |
| 2026-11-13 | CG26-2291B | 6 | 1 |   | TS |
| 2026-11-13 | CG26-2318A | 8 | 1 |   | TS |
| 2026-11-13 | CG26-2318B | 8 | 1 |   | TS |
| 2026-11-16 | CG26-2276A | 90 | 7 | fed | TS |
| 2026-11-16 | CG26-2276B | 90 | 6 | fed | TS |
| 2026-11-16 | CG26-2291A | 10 | 3 | fed | TS |
| 2026-11-16 | CG26-2291B | 10 | 2 | fed | TS |
| 2026-11-16 | CG26-2318A | 13 | 2 | fed | TS |
| 2026-11-16 | CG26-2318B | 13 | 1 | fed | TS |
| 2026-11-17 | CG26-2276A | 95 | 3 |   | TS |
| 2026-11-17 | CG26-2276B | 95 | 2 |   | TS |
| 2026-11-17 | CG26-2291A | 13 | 4 |   | TS |
| 2026-11-17 | CG26-2291B | 13 | 4 |   | TS |
| 2026-11-17 | CG26-2318A | 16 | 2 |   | TS |
| 2026-11-17 | CG26-2318B | 15 | 2 |   | TS |
| 2026-11-18 | CG26-2276A | 100 | 1 |   | SC |
| 2026-11-18 | CG26-2276B | 100 | 0 |   | SC |
| 2026-11-18 | CG26-2291A | 17 | 5 |   | SC |
| 2026-11-18 | CG26-2291B | 17 | 6 |   | SC |
| 2026-11-18 | CG26-2318A | 18 | 3 |   | SC |
| 2026-11-18 | CG26-2318B | 18 | 3 |   | SC |
| 2026-11-19 | CG26-2276A | 100 | 0 |   | TS |
| 2026-11-19 | CG26-2276B | 100 | 0 |   | TS |
| 2026-11-19 | CG26-2291A | 23 | 7 | fed | TS |
| 2026-11-19 | CG26-2291B | 22 | 6 | fed | TS |
| 2026-11-19 | CG26-2318A | 22 | 3 | fed | TS |
| 2026-11-19 | CG26-2318B | 21 | 3 | fed | TS |

## HX-24\_operator\_guide\_ch4.pdf

[Open the file](inputs/HX-24_operator_guide_ch4.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Corvane Instruments   HX-24 Operator Guide   P/N 60-0412 Rev F (firmware 3.1)
31
Chapter 4. Loads, programs and run time
4.1 Rack and load
The rack holds up to 24 conical tubes of 15 mL in one rotor. Load an even number of tubes, at least 4, starting from
position 1. If you have an odd number, make up the load with a water blank. The machine works on tubes one at a
time in position order for every aspirate and dispense step.
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
Figure 4-1. Rack, seen from the operator side. Fill from position 1 with no gaps.
One program applies to the whole load. Tubes of different specimen types may share a load if they can share its
program. Colcemid is added by the operator unless the optional drug arm is fitted.
4.2 Steps and times
Step
What happens
Time
Load
Operator loads, balances and confirms the rack map
15 min
Spin 1
200 g
8 min
Aspirate
Medium drawn off, 0.5 mL left over the pellet
20 s per tube
KCl
8 mL warm KCl dispensed with mixing
45 s per tube
Dwell
Starts when KCl has gone into the last tube
As programmed, 5 to 30 min
Spin 2
Starts when dwell ends. All tubes together
8 min
Fix 1
Aspirate, then fixative with mixing. Stand 20 min. Spin
20 s + 25 s per tube, then 20 min + 8
min
Fix 2
As above. Stand 10 min. Spin
20 s + 25 s per tube, then 10 min + 8
min
Fix 3
As above. Stand 10 min. Spin
20 s + 25 s per tube, then 10 min + 8
min
Unload
Operator removes the rack and caps tubes
10 min
The operator is needed for loading and unloading. In between, the machine may be left running, but a trained
operator must be in the building to answer alarms. A run cannot be paused between Spin 1 and the end of Fix 1.

--- page 2 of 2 ---
Corvane Instruments   HX-24 Operator Guide   P/N 60-0412 Rev F (firmware 3.1)
32
4.3 Between runs and at start of day
Self-test after power-on takes 20 min, once a day, before the first load. A rinse of 30 min must finish before the next
rack is loaded. The last rinse of the day runs unattended and shuts the machine down.
4.4 Programs
Slot
Name
KCl dwell
Fixative
Status as shipped
1
FACTORY BLOOD
15 min
3:1 methanol and acetic acid, 3 changes
Example only
2
FACTORY MARROW
15 min
3:1 methanol and acetic acid, 3 changes
Example only
3 to 12
User
5 to 30 min
3:1, 2 to 4 changes
Empty
Factory programs were written with loads of 6 tubes. Set your own times with your own specimens.
4.5 Cell number
The aspirator tip stops at a fixed height. Recovery in factory tests was above 90% from pellets of 1 to 20 × 106 cells
(K-562 cell line, 12 tubes).
4.6 Consumables per load
Item
Per tube
Dead volume per run
KCl 0.075 M
8 mL
60 mL
Fixative, 3:1, made fresh
3 × 8 mL
90 mL
Aspirator tips
1
0
4.7 Alarms during a run
Code
Meaning
Action
E11
Rotor out of balance
Check blank and fill levels. Restart from Load
E23
KCl temperature below 35 C
Wait for READY. Do not start Spin 1
E31
Aspirator pressure high
Clot or fat in tube. Skip the tube and finish it by hand
E40
Door opened
Close within 60 s or the run stops
```

## HX24\_trial\_results.csv

[Open the file](inputs/HX24_trial_results.csv) · CSV table, 16 KB

| run | date | method | operator | tubes\_in\_load | rack\_position | specimen | culture\_type | cells\_x10e6\_per\_tube | colcemid\_min | kcl\_dwell\_min | mitotic\_index\_pct | analyzable\_metaphases | band\_level | broken\_metaphases\_pct | comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | 2026-09-14 | HX-24 | A. Harris | 8 | 1 | V-001 | BM24 | 7.7 | 30 | 12 | 1.4 | 20 | 470 | 9.0 |   |
| R01 | 2026-09-14 | HX-24 | A. Harris | 8 | 2 | V-002 | BM48 | 6.7 | 30 | 12 | 1.3 | 18 | 465 | 7.3 |   |
| R01 | 2026-09-14 | HX-24 | A. Harris | 8 | 3 | V-003 | BM24 | 15.0 | 30 | 12 | 1.4 | 19 | 465 | 7.3 |   |
| R01 | 2026-09-14 | HX-24 | A. Harris | 8 | 4 | V-004 | BM48 | 8.3 | 30 | 12 | 1.1 | 18 | 450 | 8.2 |   |
| R01 | 2026-09-14 | HX-24 | A. Harris | 8 | 5 | V-005 | BM24 | 9.7 | 30 | 12 | 1.1 | 21 | 460 | 8.2 |   |
| R01 | 2026-09-14 | HX-24 | A. Harris | 8 | 6 | V-006 | BM48 | 8.1 | 30 | 12 | 1.1 | 21 | 465 | 7.2 |   |
| R01 | 2026-09-14 | HX-24 | A. Harris | 8 | 7 | V-007 | BM24 | 13.7 | 30 | 12 | 1.2 | 19 | 465 | 9.1 |   |
| R01 | 2026-09-14 | HX-24 | A. Harris | 8 | 8 | V-008 | BM48 | 14.8 | 30 | 12 | 1.0 | 20 | 465 | 6.3 |   |
| R02 | 2026-09-15 | HX-24 | Y. Kelly | 8 | 1 | V-009 | PB72 | 8.9 | 30 | 12 | 3.4 | 37 | 575 | 8.7 |   |
| R02 | 2026-09-15 | HX-24 | Y. Kelly | 8 | 2 | V-010 | PB72 | 5.6 | 30 | 12 | 3.3 | 36 | 585 | 6.8 |   |
| R02 | 2026-09-15 | HX-24 | Y. Kelly | 8 | 3 | V-011 | PB72 | 5.1 | 30 | 12 | 3.2 | 37 | 595 | 7.7 |   |
| R02 | 2026-09-15 | HX-24 | Y. Kelly | 8 | 4 | V-012 | PB72 | 6.1 | 30 | 12 | 3.5 | 37 | 585 | 9.2 |   |
| R02 | 2026-09-15 | HX-24 | Y. Kelly | 8 | 5 | V-013 | PB72 | 8.9 | 30 | 12 | 3.5 | 34 | 590 | 7.6 |   |
| R02 | 2026-09-15 | HX-24 | Y. Kelly | 8 | 6 | V-014 | PB72 | 6.0 | 30 | 12 | 3.3 | 33 | 590 | 8.6 |   |
| R02 | 2026-09-15 | HX-24 | Y. Kelly | 8 | 7 | V-015 | PB72 | 10.2 | 30 | 12 | 3.5 | 36 | 575 | 8.8 |   |
| R02 | 2026-09-15 | HX-24 | Y. Kelly | 8 | 8 | V-016 | PB72 | 6.4 | 30 | 12 | 3.3 | 42 | 590 | 6.9 |   |
| H01 | 2026-09-16 | Hand | S. Crabtree | 6 |   | V-017 | BM24 | 6.1 | 30 | 15 | 1.2 | 19 | 455 | 9.9 |   |
| H01 | 2026-09-16 | Hand | S. Crabtree | 6 |   | V-018 | BM48 | 1.3 | 30 | 15 | 1.0 | 17 | 460 | 8.1 |   |
| H01 | 2026-09-16 | Hand | S. Crabtree | 6 |   | V-019 | BM24 | 12.0 | 30 | 15 | 1.1 | 20 | 455 | 7.7 |   |
| H01 | 2026-09-16 | Hand | S. Crabtree | 6 |   | V-020 | BM48 | 10.6 | 30 | 15 | 1.1 | 22 | 470 | 9.4 |   |
| H01 | 2026-09-16 | Hand | S. Crabtree | 6 |   | V-021 | BM24 | 6.7 | 30 | 15 | 1.3 | 17 | 450 | 7.9 |   |
| H01 | 2026-09-16 | Hand | S. Crabtree | 6 |   | V-022 | BM48 | 7.3 | 30 | 15 | 1.2 | 20 | 450 | 9.8 |   |
| H02 | 2026-09-16 | Hand | E. Drummond | 6 |   | V-023 | PB72 | 6.6 | 30 | 15 | 3.3 | 38 | 590 | 8.2 |   |
| H02 | 2026-09-16 | Hand | E. Drummond | 6 |   | V-024 | PB72 | 10.1 | 30 | 15 | 3.4 | 34 | 585 | 7.1 |   |
| H02 | 2026-09-16 | Hand | E. Drummond | 6 |   | V-025 | PB72 | 7.8 | 30 | 15 | 3.3 | 34 | 590 | 9.0 |   |
| H02 | 2026-09-16 | Hand | E. Drummond | 6 |   | V-026 | PB72 | 7.6 | 30 | 15 | 3.4 | 34 | 590 | 4.9 |   |
| H02 | 2026-09-16 | Hand | E. Drummond | 6 |   | V-027 | PB72 | 10.8 | 30 | 15 | 3.4 | 32 | 580 | 8.2 |   |
| H02 | 2026-09-16 | Hand | E. Drummond | 6 |   | V-028 | PB72 | 10.7 | 30 | 15 | 3.4 | 35 | 595 | 6.9 |   |
| R03 | 2026-09-17 | HX-24 | A. Harris | 8 | 1 | V-029 | BM24 | 15.5 | 45 | 12 | 2.0 | 32 | 430 | 8.4 |   |
| R03 | 2026-09-17 | HX-24 | A. Harris | 8 | 2 | V-030 | BM48 | 9.2 | 45 | 12 | 1.7 | 30 | 430 | 9.4 |   |
| R03 | 2026-09-17 | HX-24 | A. Harris | 8 | 3 | V-031 | BM24 | 1.3 | 45 | 12 | 1.6 | 4 | 430 | 7.3 | small pellet |
| R03 | 2026-09-17 | HX-24 | A. Harris | 8 | 4 | V-032 | BM48 | 13.4 | 45 | 12 | 1.7 | 31 | 435 | 9.9 |   |
| R03 | 2026-09-17 | HX-24 | A. Harris | 8 | 5 | V-033 | BM24 | 5.7 | 45 | 12 | 1.4 | 26 | 435 | 8.2 |   |
| R03 | 2026-09-17 | HX-24 | A. Harris | 8 | 6 | V-034 | BM48 | 13.3 | 45 | 12 | 1.8 | 32 | 420 | 8.8 |   |
| R03 | 2026-09-17 | HX-24 | A. Harris | 8 | 7 | V-035 | BM24 | 7.1 | 45 | 12 | 1.8 | 34 | 420 | 7.6 |   |
| R03 | 2026-09-17 | HX-24 | A. Harris | 8 | 8 | V-036 | BM48 | 7.7 | 45 | 12 | 1.7 | 27 | 440 | 9.1 |   |
| R04 | 2026-09-18 | HX-24 | Y. Kelly | 8 | 1 | V-037 | PB72 | 9.4 | 15 | 12 | 2.3 | 15 | 610 | 8.2 |   |
| R04 | 2026-09-18 | HX-24 | Y. Kelly | 8 | 2 | V-038 | PB72 | 10.4 | 15 | 12 | 2.4 | 25 | 615 | 6.4 |   |
| R04 | 2026-09-18 | HX-24 | Y. Kelly | 8 | 3 | V-039 | PB72 | 6.6 | 15 | 12 | 1.9 | 16 | 600 | 7.7 |   |
| R04 | 2026-09-18 | HX-24 | Y. Kelly | 8 | 4 | V-040 | PB72 | 9.1 | 15 | 12 | 2.0 | 20 | 625 | 6.1 |   |
| R04 | 2026-09-18 | HX-24 | Y. Kelly | 8 | 5 | V-041 | PB72 | 5.8 | 15 | 12 | 1.7 | 16 | 625 | 5.5 |   |
| R04 | 2026-09-18 | HX-24 | Y. Kelly | 8 | 6 | V-042 | PB72 | 6.6 | 15 | 12 | 2.0 | 15 | 615 | 8.0 |   |
| R04 | 2026-09-18 | HX-24 | Y. Kelly | 8 | 7 | V-043 | PB72 | 8.7 | 15 | 12 | 2.0 | 19 | 620 | 5.2 |   |
| R04 | 2026-09-18 | HX-24 | Y. Kelly | 8 | 8 | V-044 | PB72 | 7.0 | 15 | 12 | 2.3 | 18 | 585 | 5.8 |   |
| R05 | 2026-09-21 | HX-24 | A. Harris | 8 | 1 | V-045 | BM24 | 5.9 | 45 | 8 | 1.5 | 31 | 435 | 9.6 |   |
| R05 | 2026-09-21 | HX-24 | A. Harris | 8 | 2 | V-046 | BM48 | 15.6 | 45 | 8 | 1.7 | 37 | 425 | 6.0 |   |
| R05 | 2026-09-21 | HX-24 | A. Harris | 8 | 3 | V-047 | BM24 | 6.4 | 45 | 8 | 1.6 | 31 | 435 | 8.9 |   |
| R05 | 2026-09-21 | HX-24 | A. Harris | 8 | 4 | V-048 | BM48 | 13.6 | 45 | 8 | 1.9 | 29 | 410 | 8.6 |   |
| R05 | 2026-09-21 | HX-24 | A. Harris | 8 | 5 | V-049 | BM24 | 7.0 | 45 | 8 | 1.8 | 25 | 425 | 7.5 |   |
| R05 | 2026-09-21 | HX-24 | A. Harris | 8 | 6 | V-050 | BM48 | 10.2 | 45 | 8 | 1.9 | 19 | 435 | 11.2 |   |
| R05 | 2026-09-21 | HX-24 | A. Harris | 8 | 7 | V-051 | BM24 | 8.0 | 45 | 8 | 1.8 | 15 | 435 | 7.7 |   |
| R05 | 2026-09-21 | HX-24 | A. Harris | 8 | 8 | V-052 | BM48 | 12.0 | 45 | 8 | 1.9 | 15 | 435 | 8.9 |   |
| R06 | 2026-09-22 | HX-24 | Y. Kelly | 8 | 1 | V-053 | PB72 | 6.0 | 45 | 12 | 4.0 | 49 | 550 | 9.4 |   |
| R06 | 2026-09-22 | HX-24 | Y. Kelly | 8 | 2 | V-054 | PB72 | 7.8 | 45 | 12 | 4.1 | 42 | 550 | 10.3 |   |
| R06 | 2026-09-22 | HX-24 | Y. Kelly | 8 | 3 | V-055 | PB72 | 11.0 | 45 | 12 | 4.2 | 44 | 565 | 7.7 |   |
| R06 | 2026-09-22 | HX-24 | Y. Kelly | 8 | 4 | V-056 | PB72 | 10.0 | 45 | 12 | 4.2 | 46 | 550 | 8.5 |   |
| R06 | 2026-09-22 | HX-24 | Y. Kelly | 8 | 5 | V-057 | PB72 | 9.4 | 45 | 12 | 4.1 | 44 | 540 | 7.3 |   |
| R06 | 2026-09-22 | HX-24 | Y. Kelly | 8 | 6 | V-058 | PB72 | 5.6 | 45 | 12 | 4.0 | 37 | 545 | 5.7 |   |
| R06 | 2026-09-22 | HX-24 | Y. Kelly | 8 | 7 | V-059 | PB72 | 10.9 | 45 | 12 | 4.2 | 47 | 550 | 6.2 |   |

… (165 more rows in the original file)

## Roster\_20-30Nov\_v3.xlsx

[Open the file](inputs/Roster_20-30Nov_v3.xlsx) · Excel workbook, 6 KB

**Sheet: 20-30 Nov**

| Cytogenetics roster, 20 to 30 November 2026   (v3, S. Garcia, 17 Nov) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Person | Fri 20 | Sat 21 | Sun 22 | Mon 23 | Tue 24 | Wed 25 | Thu 26<br>Thanksgiving | Fri 27 | Sat 28 | Sun 29 | Mon 30 |
| Yasmin Kelly | 07:00-15:30 | off | off | 08:30-17:00 | 07:00-15:30 | 07:00-15:00 | off | off | 08:00-12:00 | off | 07:00-15:30 |
| Alexis Harris | 07:00-15:30 | off | off | 07:00-15:30 | 08:30-17:00 | 07:00-15:00 | off | 07:00-13:00 | off | off | 08:30-17:00 |
| Ethan Drummond | 08:30-17:00 | 08:00-12:00 | off | 07:00-15:30 | 07:00-15:30 | 07:00-15:00 | off | 07:00-13:00 | off | off | 07:00-15:30 |
| Sven Crabtree | 07:00-15:30 | off | 08:00-12:00 | 07:00-15:30 | 07:00-15:30 | off | call-in 08:00-12:00 | off | off | off | 07:00-15:30 |
| Terry Stevens (lab asst) | 07:00-15:30 | off | off | 07:00-15:30 | 07:00-15:30 | 07:00-15:00 | off | off | off | off | 07:00-15:30 |
| Sharon Garcia | 07:00-15:30 | off | off | 07:00-15:30 | 07:00-15:30 | 07:00-12:00 | off | off | off | off | 07:00-15:30 |
| Lab hours: Mon and Tue 07:00-17:00. Wed 25 closes 15:00. Fri 27 07:00-13:00. Nobody is in the building outside these hours. |   |   |   |   |   |   |   |   |   |   |   |
| HX-24 sign-off: Yasmin and Alexis. Ethan has done 3 of 5 supervised loads. Sven not started. |   |   |   |   |   |   |   |   |   |   |   |
| Hand harvest: Yasmin, Alexis, Ethan, Sven. Set-up and feeding: everyone, including Terry. |   |   |   |   |   |   |   |   |   |   |   |
| Terry does most set-ups when in. Allow 15 min a specimen. |   |   |   |   |   |   |   |   |   |   |   |
| Sat 21 and Sun 22: the weekend tech has the weekend list to harvest by hand. There is room for up to six set-ups each day as well, no more harvests. |   |   |   |   |   |   |   |   |   |   |   |
| Mon to Wed: one person at a time on hand harvest, one looking after the robot. Everyone else is at the scopes or on set-up. |   |   |   |   |   |   |   |   |   |   |   |
