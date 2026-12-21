# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## General\_Order\_26-09.pdf

[Open the file](inputs/General_Order_26-09.pdf) · PDF, 4 KB

```
GO 26-09    Page 1
BEARTOOTH NORTHERN RAILWAY COMPANY
System General Order No. 26-09
Billings, Montana, September 1, 2026
Effective 0001 Mountain Time, Thursday, October 1, 2026
To: All train, engine and yard employees, train dispatchers, and operating officers
The General Code and Signal Rules in effect are changed as follows. Employees must have this order
with them on duty until the changes are in the rule book.
Item 1. Rule 1.31, Restricted Speed
The maximum is lowered. The last sentence of the rule now reads:
Movement must not exceed 15 MPH until the leading wheels reach the next governing signal or
the end of the restricted limits.
Former maximum: 20 MPH. The requirement to stop within half the range of vision is not changed.
Item 2. Rule 9.1.6, Advance Approach
Former
New
Two-head mast, upper
Yellow
Flashing yellow
Two-head mast, lower
Yellow
Dark
Indication
Proceed prepared to stop at second signal
No change
The flash rate is 60 per minute, lighted half the time. A lower head that is dark with the upper head
flashing yellow is not an imperfectly displayed signal.
Exception. Item 2 does not apply on the Judith Gap Subdivision or the Fromberg Subdivision.
Signals there have not been converted, and Advance Approach continues to be displayed as yellow
over yellow. A further order will be issued when conversion is complete, expected by January 29,
2027.
Item 3. Rule 15.2, Track Bulletins
Track bulletins may be delivered to a company tablet. A printed copy is not required when the tablet
copy has been acknowledged by each crew member.
Item 4. Timetable No. 11, Station Pages
Laurel Subdivision. Yard limits are extended from MP 14.2 to MP 15.6. Yard limit signs will be
moved by October 1.
Item 5. Application
Except as stated in Item 2, this order applies on all subdivisions. Training material that shows a
former requirement must not be used on or after the effective date in territory where this order
applies.
Graciela Dominguez
General Superintendent, Transportation
Issued through Operating Practices, J. Jackson, Manager of Rules
```

## OPTM-CMP-007\_config\_mgmt\_plan\_revD.docx

[Open the file](inputs/OPTM-CMP-007_config_mgmt_plan_revD.docx) · Word document, 40 KB

**Configuration Management Plan**

Animation Library and Training Modules

| Document | OPTM-CMP-007 Rev D, March 2, 2026      |
|----------|----------------------------------------|
| Owner    | Walter Fontenot, Release and Pipeline  |
| Approved | Debra Medina, Director, Training Media |
| Replaces | Rev C, May 19, 2025                    |

#### 1. What this covers

Training Media builds the animated modules that train and requalify about 4,100 train, engine and yard employees. This plan covers everything that goes into a module: library assets, shot files, caches, renders, comps, the software they are built with, and the color configuration. It does not cover narration recording or the LMS.

#### 2. What we control

| **Type**      | **Name**                                                  | **Where it lives**                 |
|---------------|-----------------------------------------------------------|------------------------------------|
| Library asset | sig_mast_2hd, loco_btn4400, hdri_day_clear                | //optm/library/\<type\>/\<item\>/  |
| Shot file     | cam\_, lgt\_, anim\_ plus the shot, as anim_YRD-120_sh040 | //optm/shots/\<type\>/\<item\>/    |
| Cache         | cfx\_ for cloth, fx\_ for effects, plus the shot          | //optm/shots/\<type\>/\<item\>/    |
| Render        | Shot and r number, YRD-120/sh040 r003                     | Render volume                      |
| Comp          | Shot and c number, YRD-120/sh040 c002                     | Render volume, script in the depot |
| Package       | arnold, nuke, btn_ocio and the rest                       | Package server                     |

Shots are numbered by the module they were made for. A module can use a shot from another module. The cut list says which.

#### 3. Publishing and references

3.1 Publishing puts a new version of an item in the depot: v001, v002 and so on. A published version is never changed. If it is wrong, publish the next one.

3.2 A shot refers to each item either by version or by the word latest. Latest is worked out when the render job is submitted, and picks the highest version published at that moment. The export called shot_references shows what is written in the scene file that made the approved render. It does not show what latest turned into.

3.3 Render and comp numbers are never reused, including numbers that were rejected or never reviewed.

3.4 The depot keeps every revision of a file. Revision \#1 is the first submit of that path. The publish log export is in UTC.

#### 4. Renders, color and comps

4.1 Shots are lit and rendered in ACEScg and written as multilayer half float EXR. The view transform is applied in the comp on output.

4.2 The lenses on signal heads are visible mesh lights. When a lamp is put in a light group the group gets its own layer, named RGBA\_ and the group. RGBA is the sum of RGBA_default and the named groups, with surfaces and atmosphere both included. Artists set the groups shot by shot, and not every shot has them. The farm log lists the layers each job wrote.

4.3 Texture maps are tagged with a color space by the file rules in btn_ocio when a render job starts. We do not store converted textures. A handful of older maps carry a tag of their own.

4.4 Fog in SIG-220 is a cached density field read by the fog_profile volume shader. Cloth is simulated for each shot from the animated body. Cloth and effects sims run frame after frame on one node.

#### 5. Changes

5.1 Every change to a release goes on a change request (CR). The board classes it, decides it, and records the decision. The requester's class and estimate are a starting point only.

| **Class** | **What it is**                                                                                                                                                                                              | **Who has to sign**                                      |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| I         | Changes what an employee is taught. An aspect or indication, an instrument reading, a rule or its wording, how someone stands, moves or holds on, or how a protective device behaves, including its timing. | Rules (J. Jackson) or Safety (K. Little), then the board |
| II        | Everything else. Looks, story, software, housekeeping.                                                                                                                                                      | The board                                                |

5.2 Class I changes needed by a rule's effective date go in ahead of anything else.

5.3 Class II changes go in order of the board's priority, highest first (1 is highest). Each goes into the release whole or not at all. If one does not fit the time left, it moves to the next release and the next one down is considered.

5.4 Work already approved in dailies is not reopened except by a CR. A shot that is re-rendered for one CR should come back changed only by the CRs the board approved for it.

#### 6. Baselines

6.1 A baseline is the exact set of versions that makes a release. Someone two years from now must be able to load it and get the same pictures.

6.2 A release is built on one package set. 26.4 opened on the package set of 26.3. The board can grant a written variance for a single shot.

6.3 A render or comp goes in a release only if dailies approved it.

6.4 The board is Debra Medina (chair), Julie Jackson, Kimberly Little, Walter Fontenot and Leilani Davis. Graciela Dominguez receives its minutes.

#### 7. The lock file

The loader reads one JSON file for each release. The lock for 26.3 is a working example.

| **Key**                 | **What it holds**                                                                                                                                                                                    |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| release, status, locked | Status is draft, candidate or released. Released means every render and comp in the file has been approved. Locked is the time it was released, or null.                                             |
| packages                | One version for each package.                                                                                                                                                                        |
| assets                  | The pin for each library item, used by every shot unless an override says otherwise.                                                                                                                 |
| shots                   | For each shot, the render and comp. Shot files and caches can be pinned here under items.                                                                                                            |
| modules                 | For each module, its shots in cut order.                                                                                                                                                             |
| overrides               | A list. Each has a scope, and any of assets, packages, render, comp or items. Scope is a shot, as EQP-115/sh070, or a shot as used in one module, as EQP-115:HAZ-110/sh020. The narrower scope wins. |

A pin is a version, such as v004, or a version and depot revision, such as v004#1. With no revision given the loader takes the newest revision of that file.

#### 8. Revision history

| **Rev** | **Date**      | **Change**                                         |
|---------|---------------|----------------------------------------------------|
| B       | June 3, 2024  | Light group layers described                       |
| C       | May 19, 2025  | Moved from lead sign-off to a change board         |
| D       | March 2, 2026 | Lock file overrides added, color section rewritten |

## btn\_ocio\_2.3.0\_to\_2.4.0.diff

[Open the file](inputs/btn_ocio_2.3.0_to_2.4.0.diff) · DIFF file, 2 KB

```
--- a/btn_ocio/config.ocio	2026-02-11 17:02
+++ b/btn_ocio/config.ocio	2026-08-24 15:40
@@ -1,9 +1,9 @@
 ocio_profile_version: 2.3
 
-name: btn_ocio-2.3.0
+name: btn_ocio-2.4.0
 description: Beartooth Northern Training Media. ACES 1.3 SDR, Rec.709 delivery.
 environment: {}
 search_path: luts
 strictparsing: true
 luma: [0.2126, 0.7152, 0.0722]
 
@@ -20,24 +20,27 @@
   scene_linear: ACEScg
   texture_paint: sRGB - Texture
 
 file_rules:
   - !<Rule> {name: Normals, pattern: "*_nrm*", extension: "*", colorspace: Raw}
   - !<Rule> {name: Roughness, pattern: "*_rgh*", extension: "*", colorspace: Raw}
+  - !<Rule> {name: Height, pattern: "*_hgt*", extension: "*", colorspace: Raw}
   - !<Rule> {name: Displacement, pattern: "*_dsp*", extension: "*", colorspace: Raw}
   - !<Rule> {name: HDRI, pattern: "*", extension: hdr, colorspace: Linear Rec.709 (sRGB)}
   - !<Rule> {name: OpenEXR, pattern: "*", extension: exr, colorspace: ACEScg}
-  - !<Rule> {name: Default, colorspace: sRGB - Texture}
+  - !<Rule> {name: Default, colorspace: ACEScg}
 
 displays:
   Rec.1886 Rec.709 - Display:
     - !<View> {name: ACES 1.0 - SDR Video, view_transform: ACES 1.0 - SDR Video, display_colorspace: Rec.1886 Rec.709 - Display}
     - !<View> {name: Un-tone-mapped, view_transform: Un-tone-mapped, display_colorspace: Rec.1886 Rec.709 - Display}
     - !<View> {name: Raw, colorspace: Raw}
+  Crew Tablet - Display:
+    - !<View> {name: ACES 1.0 - SDR Video, view_transform: ACES 1.0 - SDR Video, display_colorspace: sRGB - Display}
 
-active_displays: [Rec.1886 Rec.709 - Display]
+active_displays: [Rec.1886 Rec.709 - Display, Crew Tablet - Display]
 active_views: [ACES 1.0 - SDR Video, Un-tone-mapped, Raw]
 inactive_colorspaces: [CIE-XYZ-D65]
 
 default_view_transform: Un-tone-mapped
 
 view_transforms:
@@ -55,6 +58,11 @@
     isdata: false
 
   - !<ColorSpace>
     name: Rec.1886 Rec.709 - Display
     isdata: false
     from_display_reference: !<BuiltinTransform> {style: DISPLAY - CIE-XYZ-D65_to_REC.1886-REC.709}
+
+  - !<ColorSpace>
+    name: sRGB - Display
+    isdata: false
+    from_display_reference: !<BuiltinTransform> {style: DISPLAY - CIE-XYZ-D65_to_sRGB}
```

## change\_requests\_26-4.xlsx

[Open the file](inputs/change_requests_26-4.xlsx) · Excel workbook, 9 KB

**Sheet: Register**

| Change requests open for Release 26.4 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| As filed. Priority is the board's ranking of Class II requests, set September 10. |   |   |   |   |   |   |   |   |   |
| CR | Raised | By | Title | Class as filed | Class II priority | Items or shots | Requester's estimate | Request | Board decision |
| CR-118 | 2026-09-08 | Leilani Davis | Advance Approach aspect per GO 26-09 | I | - | 13 shots: SIG-101 sh030 sh050 sh080; SIG-140 sh030 sh040 sh060 sh090 sh110; SIG-220 sh020 sh050 sh060 sh100 sh130 | Re-render all 13 | Advance Approach changes to a flashing yellow on October 1. The library mast is done: sig\_mast\_2hd v009 went up 9/10 with the new aspect table, and everything that references latest will pick it up at its next render. Flash is 60 a minute, half on, half off. Other aspects on the mast are the same … |   |
| CR-121 | 2026-08-25 | Gloria Santos | btn\_ocio 2.4.0, crew tablet view | II | 7 | Color package | None. Display only | Adds a view for the crew tablets so dailies on a tablet match the monitors. Also cleaned up a couple of things that threw warnings on load. Nothing existing changes and there is no render impact. Diff is in the folder. The web player already runs on the tablets, so this is for our own reviews. |   |
| CR-123 | 2026-08-20 | Leilani Davis | 2027 livery on BTN 4400 class | II | 9 | loco\_btn4400 v022, every shot with a 4400 outside | 4,300 node-hours | Corporate Communications would like the new herald on screen. v022 is published. Understand it is a lot of shots. First repainted units leave the Havre shop in February. |   |
| CR-124 | 2026-09-01 | Kimberly Little | Conductor vest collar pops through jaw | II | 1 | conductor\_m v015, every shot with conductor\_m (THB-110 and YRD-120) | 13 shots, 1,435 node-hours plus cloth | The collar punches through the chin whenever he looks down, and crews laugh at it in class. v015 adds a corrective shape at the collar. The vest is cloth, driven off the body. |   |
| CR-126 | 2026-08-31 | Walter Fontenot | Arnold 7.4.2.0 to 7.4.4.0 | II | 8 | Render package | Test results on next tab | 7.4.4.0 clears the fireflies we get in fog. I ran a few SIG-220 frames and one yard shot on it in td\_test. See the test tab for how it compares. |   |
| CR-127 | 2026-09-02 | Leilani Davis | Longer tails, THB-230 sh040 and sh070 | II | 4 | THB-230 sh040, THB-230 sh070 | 2 full re-renders, about 170 node-hours | Narration runs long after the re-record. sh040 needs 6 more frames on the tail and sh070 needs 20 more. Animation already runs past the end on both. No cloth or effects in either shot. |   |
| CR-129 | 2026-09-04 | Kimberly Little | Conductor getting off moving equipment | I | - | YRD-120 sh040 sh050 sh090 | 3 shots | sh040 and sh090 show him stepping off while the car is still rolling, and in sh050 he lets go of the ladder with one hand to use the radio. Safety Rule S-13.4: stop before getting off, and three points of contact on the ladder. Maria Huang's corrected animation is published and on hold for the … |   |
| CR-130 | 2026-09-03 | Leilani Davis | Tighten XNG-105 sh030 | II | 5 | XNG-105 sh030 | 1 shot, 290 node-hours | The take drags. Cosmetic retime only. Flashers stay at f1049. Gates start down at f1097 instead of f1121 and are horizontal at f1361 instead of f1385. Nose of the train reaches the crossing at f1457 instead of f1553. Same camera, one take, no cuts. |   |
| CR-131 | 2026-09-09 | Glenda Gray | Clear superseded library versions | II | 10 | //optm/library, all items | None. Frees 2.1 TB | Storage is at 91 percent. Propose obliterating every library version that is not the newest one for its item. Shot folders are left alone. Would like to run it the weekend after the board. |   |
| CR-132 | 2026-08-28 | Julie Jackson | Fog too heavy to read the signal at distance | II | 2 | SIG-220 sh010 sh020 sh030 sh040 sh050 sh060 sh100 sh110 sh120 sh130 | 10 fog re-sims at about 30 hours each, then 1,249 node-hours | From the back of a classroom nobody can pick out the mast. Bring the fog down by about a third in every fog shot. Soo-ah says the density multiplier on the fog\_profile volume shader goes from 1.0 to 0.7. Movement of the fog is fine as it is. |   |
| CR-133 | 2026-09-10 | Soo-ah Walker | Misspelled supers | II | 6 | SIG-101 sh020, SIG-140 sh020, THB-110 sh110 | Comp only | Supers read ADVANCE APROACH in SIG-101 sh020 and SIG-140 sh020, and 20 PSI REDUCITON in THB-110 sh110. Text is in the comp. |   |
| CR-135 | 2026-08-27 | Julie Jackson | Snow blows the wrong way | II | 3 | SIG-220 sh070 sh080 sh090 sh140 | 4 snow sims, 509 node-hours | Wind is left to right in sh070 and right to left in the other three. Pick one direction, and match the drifts on the ground. |   |
| CR-136 | 2026-08-31 | Walter Fontenot | Brake pipe gauge reads 110 psi | I | - | loco\_btn4400\_cab | Done | Every version of the cab through v012 as first published has the brake pipe gauge sitting at 110 psi in release. Ours are freight trains and it should be 90. R. Pruitt fixed it on 8/28 and it is live on v012. Raised after the fact so the board has it on record. |   |

**Sheet: CR-126 test**

| Arnold 7.4.4.0 against 7.4.2.0 |   |   |   |   |   |
|---|---|---|---|---|---|
| W. Fontenot, August 28. Same scene files, same seeds. |   |   |   |   |   |
| Shot | Frame | Fireflies 7.4.2.0 | Fireflies 7.4.4.0 | Mean luminance change | Note |
| SIG-220/sh050 | 1060 | 41 | 2 | +1.9% | Fog slightly brighter around the lamp |
| SIG-220/sh050 | 1110 | 38 | 3 | +1.8% |   |
| SIG-220/sh060 | 1075 | 66 | 4 | +2.4% | Headlight bloom wider |
| SIG-220/sh060 | 1140 | 59 | 1 | +2.2% |   |
| YRD-120/sh110 | 1030 | 0 | 0 | 0.0% | No fog. Grain pattern differs, not visible in motion |
| YRD-120/sh110 | 1200 | 1 | 0 | +0.1% |   |

## dailies\_approvals.xlsx

[Open the file](inputs/dailies_approvals.xlsx) · Excel workbook, 14 KB

**Sheet: Dailies**

| Dailies log, Release 26.4 |   |   |   |   |   |
|---|---|---|---|---|---|
| Kept by L. Davis. JJ = Rules, KL = Safety |   |   |   |   |   |
| Shot | Render | Reviewed | Decision | By | Note |
| SIG-101/sh100 | r001 | 2026-04-30 | Revise | JJ | cam bump f1060 |
| XNG-105/sh030 | r001 | 2026-04-30 | Revise | JJ | ballast tiling |
| THB-110/sh110 | r001 | 2026-05-05 | Revise | JJ | cam bump f1060 |
| XNG-105/sh030 | r002 | 2026-05-07 | Revise | JJ | wheel slip |
| SIG-140/sh070 | r001 | 2026-05-11 | Revise | JJ | too dark under hopper |
| THB-110/sh110 | r002 | 2026-05-13 | Revise | JJ | hopper stencils backwards |
| SIG-101/sh100 | r002 | 2026-05-15 | Revise | JJ | reflections swimming |
| THB-230/sh010 | r001 | 2026-05-18 | Revise | JJ | hopper stencils backwards |
| SIG-140/sh070 | r002 | 2026-05-20 | Revise | JJ | slow the pan |
| XNG-105/sh030 | r003 | 2026-05-21 | Approved | JJ | ok |
| SIG-101/sh100 | r003 | 2026-05-25 | Approved | JJ | ok |
| SIG-140/sh070 | r003 | 2026-05-25 | Revise | JJ | reflections swimming |
| THB-110/sh110 | r003 | 2026-05-25 | Approved | JJ | fine by me |
| THB-230/sh110 | r001 | 2026-05-28 | Revise | JJ | slow the pan |
| THB-230/sh160 | r001 | 2026-05-28 | Revise | JJ | hopper stencils backwards |
| YRD-120/sh080 | r001 | 2026-05-28 | Revise | KL | slow the pan |
| THB-110/sh020 | r001 | 2026-06-01 | Revise | JJ | cam bump f1060 |
| THB-110/sh090 | r001 | 2026-06-01 | Revise | JJ | hopper stencils backwards |
| THB-110/sh140 | r001 | 2026-06-01 | Revise | JJ | grade it back |
| THB-230/sh010 | r002 | 2026-06-01 | Revise | JJ | super too low |
| YRD-120/sh130 | r001 | 2026-06-02 | Revise | KL | slow the pan |
| XNG-105/sh100 | r001 | 2026-06-03 | Revise | JJ | too dark under hopper |
| YRD-120/sh080 | r002 | 2026-06-03 | Revise | KL | super too low |
| THB-230/sh100 | r001 | 2026-06-04 | Revise | JJ | ballast tiling |
| THB-110/sh080 | r001 | 2026-06-05 | Revise | JJ | hopper stencils backwards |
| SIG-140/sh070 | r004 | 2026-06-08 | Approved | JJ | good |
| SIG-140/sh100 | r001 | 2026-06-08 | Revise | JJ | too dark under hopper |
| THB-230/sh010 | r003 | 2026-06-08 | Revise | JJ | wheel slip |
| XNG-105/sh050 | r001 | 2026-06-08 | Revise | JJ | slow the pan |
| YRD-120/sh010 | r001 | 2026-06-08 | Revise | KL | train too clean |
| SIG-140/sh050 | r001 | 2026-06-09 | Revise | JJ | super too low |
| THB-230/sh160 | r002 | 2026-06-09 | Revise | JJ | wheel slip |
| SIG-140/sh060 | r001 | 2026-06-10 | Revise | JJ | reflections swimming |
| THB-110/sh010 | r001 | 2026-06-11 | Revise | JJ | super too low |
| THB-230/sh110 | r002 | 2026-06-11 | Approved | JJ | fine by me |
| THB-230/sh140 | r001 | 2026-06-11 | Revise | JJ | too dark under hopper |
| XNG-105/sh090 | r001 | 2026-06-11 | Revise | JJ | slow the pan |
| XNG-105/sh100 | r002 | 2026-06-11 | Approved | JJ | go |
| YRD-120/sh010 | r002 | 2026-06-11 | Revise | KL | too dark under hopper |
| SIG-140/sh080 | r001 | 2026-06-12 | Revise | JJ | train too clean |
| THB-110/sh090 | r002 | 2026-06-12 | Revise | JJ | horizon crooked |
| THB-110/sh140 | r002 | 2026-06-12 | Approved | JJ |   |
| SIG-101/sh050 | r001 | 2026-06-15 | Revise | JJ | reflections swimming |
| THB-110/sh020 | r002 | 2026-06-15 | Approved | JJ | go |
| THB-110/sh080 | r002 | 2026-06-15 | Approved | JJ |   |
| XNG-105/sh020 | r001 | 2026-06-15 | Revise | JJ | super too low |
| THB-230/sh010 | r004 | 2026-06-16 | Approved | JJ |   |
| SIG-101/sh080 | r001 | 2026-06-17 | Revise | JJ | ballast tiling |
| SIG-140/sh050 | r002 | 2026-06-17 | Revise | JJ | horizon crooked |
| XNG-105/sh010 | r001 | 2026-06-17 | Revise | JJ | horizon crooked |
| YRD-120/sh130 | r002 | 2026-06-17 | Revise | KL | horizon crooked |
| SIG-101/sh050 | r002 | 2026-06-18 | Approved | JJ | fine by me |
| SIG-140/sh100 | r002 | 2026-06-18 | Approved | JJ | final |
| SIG-220/sh100 | r001 | 2026-06-18 | Revise | JJ | super too low |
| THB-230/sh060 | r001 | 2026-06-18 | Revise | JJ | ballast tiling |
| YRD-120/sh040 | r001 | 2026-06-18 | Revise | KL | wheel slip |
| SIG-140/sh080 | r002 | 2026-06-19 | Revise | JJ | reflections swimming |

… (237 more rows in the original file)

## farm\_log.csv

[Open the file](inputs/farm_log.csv) · CSV table, 62 KB

| job | shot | task | out\_version | frame\_start | frame\_end | submitted | finished | env | arnold | aovs | nodes | node\_hours | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418211 | XNG-105/sh030 | render | r001 | 1001 | 1616 | 04/27/2026 15:09 | 04/28/2026 04:53 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 25 | 283.5 | COMPLETE |
| 418223 | SIG-101/sh100 | render | r001 | 1001 | 1142 | 04/28/2026 18:06 | 04/28/2026 23:25 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sig | 17 | 66.5 | COMPLETE |
| 418232 | THB-110/sh110 | render | r001 | 1001 | 1132 | 05/04/2026 13:29 | 05/04/2026 17:24 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 15 | 42.4 | FAILED |
| 418247 | THB-110/sh110 | render | r001 | 1001 | 1132 | 05/04/2026 15:29 | 05/04/2026 19:32 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 24 | 74.6 | COMPLETE |
| 418260 | XNG-105/sh030 | render | r002 | 1001 | 1616 | 05/06/2026 14:50 | 05/07/2026 00:51 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 28 | 236.2 | COMPLETE |
| 418272 | SIG-140/sh070 | render | r001 | 1001 | 1152 | 05/07/2026 09:34 | 05/07/2026 13:51 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sig | 23 | 77.5 | COMPLETE |
| 418291 | THB-110/sh110 | render | r002 | 1001 | 1132 | 05/11/2026 18:20 | 05/11/2026 21:28 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 27 | 75.9 | COMPLETE |
| 418309 | SIG-101/sh100 | render | r002 | 1001 | 1142 | 05/14/2026 09:04 | 05/14/2026 15:17 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sig | 15 | 73.1 | COMPLETE |
| 418311 | THB-230/sh010 | render | r001 | 1001 | 1246 | 05/15/2026 18:50 | 05/15/2026 23:09 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 27 | 92.4 | COMPLETE |
| 418348 | XNG-105/sh030 | render | r003 | 1001 | 1616 | 05/18/2026 08:36 | 05/18/2026 19:35 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 28 | 275.8 | COMPLETE |
| 418360 | SIG-140/sh070 | render | r002 | 1001 | 1152 | 05/18/2026 12:45 | 05/18/2026 18:34 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sig | 16 | 72.1 | COMPLETE |
| 418391 | THB-110/sh110 | render | r003 | 1001 | 1132 | 05/21/2026 11:41 | 05/21/2026 14:56 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 25 | 74.7 | COMPLETE |
| 418392 | SIG-101/sh100 | render | r003 | 1001 | 1142 | 05/21/2026 17:01 | 05/21/2026 18:14 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sig | 15 | 9.2 | FAILED |
| 418425 | SIG-101/sh100 | render | r003 | 1001 | 1142 | 05/21/2026 18:24 | 05/21/2026 22:16 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sig | 24 | 68.1 | COMPLETE |
| 418460 | SIG-140/sh070 | render | r003 | 1001 | 1152 | 05/22/2026 15:14 | 05/22/2026 21:51 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sig | 15 | 77.0 | COMPLETE |
| 418480 | YRD-120/sh080 | render | r001 | 1001 | 1184 | 05/25/2026 11:42 | 05/25/2026 23:13 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 11 | 101.0 | COMPLETE |
| 418508 | THB-230/sh110 | render | r001 | 1001 | 1196 | 05/25/2026 18:13 | 05/26/2026 01:16 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 16 | 92.0 | COMPLETE |
| 418528 | THB-230/sh160 | render | r001 | 1001 | 1182 | 05/26/2026 10:24 | 05/26/2026 18:29 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 13 | 92.3 | COMPLETE |
| 418564 | THB-110/sh140 | render | r001 | 1001 | 1114 | 05/28/2026 18:03 | 05/28/2026 20:30 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_key | 30 | 59.3 | COMPLETE |
| 418568 | THB-110/sh090 | render | r001 | 1001 | 1190 | 05/29/2026 13:03 | 05/29/2026 20:26 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 20 | 125.3 | COMPLETE |
| 418597 | THB-110/sh020 | render | r001 | 1001 | 1184 | 05/29/2026 14:52 | 05/29/2026 17:06 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 20 | 24.9 | FAILED |
| 418633 | THB-230/sh010 | render | r002 | 1001 | 1246 | 05/29/2026 15:44 | 05/29/2026 21:45 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 22 | 116.9 | COMPLETE |
| 418635 | THB-110/sh020 | render | r001 | 1001 | 1184 | 05/29/2026 16:52 | 05/29/2026 19:49 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 29 | 55.0 | COMPLETE |
| 418645 | YRD-120/sh080 | render | r002 | 1001 | 1184 | 06/01/2026 12:56 | 06/01/2026 21:14 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 17 | 112.4 | COMPLETE |
| 418668 | YRD-120/sh130 | render | r001 | 1001 | 1184 | 06/01/2026 17:42 | 06/02/2026 00:21 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 17 | 107.5 | COMPLETE |
| 418669 | XNG-105/sh100 | render | r001 | 1001 | 1192 | 06/02/2026 11:55 | 06/02/2026 16:09 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 29 | 96.8 | COMPLETE |
| 418695 | THB-230/sh100 | render | r001 | 1001 | 1240 | 06/03/2026 09:18 | 06/03/2026 15:41 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_key | 17 | 102.6 | COMPLETE |
| 418703 | THB-110/sh080 | cfx | v004 | 977 | 1156 | 06/04/2026 05:27 | 06/04/2026 11:33 | prod\_26.3 |   |   | 1 | 6.1 | COMPLETE |
| 418715 | SIG-140/sh100 | render | r001 | 1001 | 1130 | 06/04/2026 10:39 | 06/04/2026 17:49 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 11 | 69.1 | COMPLETE |
| 418738 | YRD-120/sh010 | render | r001 | 1001 | 1240 | 06/04/2026 13:56 | 06/04/2026 23:49 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_key | 15 | 125.1 | COMPLETE |
| 418761 | THB-230/sh010 | render | r003 | 1001 | 1246 | 06/04/2026 15:29 | 06/04/2026 20:27 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 25 | 105.4 | COMPLETE |
| 418768 | THB-110/sh080 | render | r001 | 1001 | 1156 | 06/04/2026 16:06 | 06/04/2026 20:22 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_key | 28 | 94.8 | COMPLETE |
| 418804 | SIG-140/sh070 | render | r004 | 1001 | 1059 | 06/04/2026 18:35 | 06/04/2026 20:00 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sig | 29 | 32.3 | COMPLETE |
| 418826 | SIG-140/sh070 | render | r004 | 1060 | 1152 | 06/04/2026 18:39 | 06/04/2026 20:57 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sig | 29 | 50.9 | COMPLETE |
| 418836 | XNG-105/sh050 | render | r001 | 1001 | 1218 | 06/05/2026 17:20 | 06/06/2026 00:05 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 15 | 84.0 | COMPLETE |
| 418857 | THB-110/sh010 | render | r001 | 1001 | 1118 | 06/08/2026 11:06 | 06/08/2026 15:37 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 16 | 59.3 | COMPLETE |
| 418861 | THB-230/sh160 | render | r002 | 1001 | 1182 | 06/08/2026 11:59 | 06/08/2026 16:59 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 21 | 98.6 | COMPLETE |
| 418881 | SIG-140/sh060 | render | r001 | 1001 | 1238 | 06/08/2026 12:25 | 06/09/2026 01:46 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sigUpper;RGBA\_sigLower | 12 | 128.1 | COMPLETE |
| 418908 | XNG-105/sh100 | render | r002 | 1001 | 1192 | 06/08/2026 15:56 | 06/08/2026 19:53 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 27 | 96.2 | COMPLETE |
| 418915 | SIG-140/sh050 | render | r001 | 1001 | 1118 | 06/08/2026 16:40 | 06/08/2026 22:13 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 12 | 58.7 | COMPLETE |
| 418921 | THB-230/sh140 | render | r001 | 1001 | 1130 | 06/09/2026 09:51 | 06/09/2026 12:58 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 22 | 62.7 | COMPLETE |
| 418923 | XNG-105/sh090 | render | r001 | 1001 | 1150 | 06/09/2026 13:27 | 06/09/2026 16:43 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 19 | 43.4 | FAILED |
| 418952 | XNG-105/sh090 | render | r001 | 1001 | 1150 | 06/09/2026 15:27 | 06/09/2026 21:28 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 17 | 78.9 | COMPLETE |
| 418978 | THB-110/sh080 | cfx | v005 | 977 | 1156 | 06/10/2026 06:48 | 06/10/2026 14:48 | prod\_26.3 |   |   | 1 | 8.0 | COMPLETE |
| 418983 | SIG-101/sh050 | render | r001 | 1001 | 1194 | 06/10/2026 13:52 | 06/10/2026 21:39 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_sigUpper;RGBA\_sigLower | 12 | 79.4 | COMPLETE |
| 419010 | SIG-140/sh080 | render | r001 | 1001 | 1114 | 06/10/2026 14:16 | 06/10/2026 16:58 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 28 | 54.2 | COMPLETE |
| 419031 | THB-230/sh110 | render | r002 | 1001 | 1142 | 06/10/2026 14:55 | 06/10/2026 22:05 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 13 | 80.1 | COMPLETE |
| 419039 | THB-230/sh110 | render | r002 | 1143 | 1196 | 06/10/2026 14:56 | 06/10/2026 17:29 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 15 | 30.5 | COMPLETE |
| 419054 | YRD-120/sh010 | render | r002 | 1001 | 1240 | 06/10/2026 16:20 | 06/11/2026 01:21 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_key | 17 | 139.6 | COMPLETE |
| 419063 | SIG-220/sh100 | fx | v004 | 881 | 1132 | 06/11/2026 11:21 | 06/12/2026 14:03 | prod\_26.3 |   |   | 1 | 26.7 | COMPLETE |
| 419064 | THB-110/sh090 | render | r002 | 1001 | 1190 | 06/11/2026 11:21 | 06/11/2026 23:18 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 11 | 109.2 | COMPLETE |
| 419099 | THB-110/sh140 | render | r002 | 1001 | 1053 | 06/11/2026 16:57 | 06/11/2026 20:41 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_key | 12 | 33.2 | COMPLETE |
| 419101 | THB-110/sh140 | render | r002 | 1054 | 1114 | 06/11/2026 16:58 | 06/11/2026 19:02 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_key | 22 | 38.2 | COMPLETE |
| 419111 | THB-110/sh020 | render | r002 | 1001 | 1184 | 06/11/2026 17:20 | 06/11/2026 20:37 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 23 | 68.1 | COMPLETE |
| 419121 | XNG-105/sh020 | render | r001 | 1001 | 1232 | 06/12/2026 16:31 | 06/12/2026 23:16 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 18 | 108.5 | COMPLETE |
| 419148 | THB-110/sh080 | render | r002 | 1001 | 1081 | 06/12/2026 17:07 | 06/12/2026 20:18 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_key | 22 | 53.1 | COMPLETE |
| 419176 | THB-110/sh080 | render | r002 | 1082 | 1156 | 06/12/2026 17:08 | 06/12/2026 22:03 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object;RGBA\_default;RGBA\_key | 12 | 49.1 | COMPLETE |
| 419196 | YRD-120/sh130 | cfx | v001 | 977 | 1184 | 06/15/2026 00:16 | 06/15/2026 09:10 | prod\_26.3 |   |   | 1 | 8.9 | COMPLETE |
| 419233 | XNG-105/sh010 | render | r001 | 1001 | 1140 | 06/15/2026 09:21 | 06/15/2026 14:35 | prod\_26.3 | 7.4.2.0 | RGBA;N;Z;motionvector;crypto\_object | 13 | 60.5 | COMPLETE |

… (349 more rows in the original file)

## farm\_window.eml

[Open the file](inputs/farm_window.eml) · email, 2 KB

```
From: Glenda Gray <glenda.gray@beartoothnorthern.com>
To: Walter Fontenot <walter.fontenot@beartoothnorthern.com>
Cc: Debra Medina <debra.medina@beartoothnorthern.com>
Date: Mon, 14 Sep 2026 15:12:40 -0600
Subject: RE: Farm for 26.4

Walter,

Here is what I can give you. All times Mountain. Your window opens Friday
September 18 at 18:00 and closes Thursday September 24 at 12:00. Julie needs
Thursday afternoon and Friday to look at everything, and Graciela wants it in
the LMS Monday the 28th.

Render nodes for Training Media:

  Fri 9/18 18:00 - Sun 9/20 06:00    48 nodes
  Sun 9/20 06:00 - Sun 9/20 14:00    none, power work in the server room
  Sun 9/20 14:00 - Mon 9/21 08:00    48 nodes
  Mon, Tue, Wed  08:00 - 20:00       40 nodes
  Mon, Tue, Wed  20:00 - 08:00       25 nodes, Track Geometry has the rest
  Thu 9/24 08:00 - 12:00             40 nodes

You have 34 Arnold seats and one node takes one seat. I asked about more and
Purchasing says not before January. Please do not book more than 85 percent of
the hours. We lose about that much to crashes and requeues.

For a re-render, use what the approved job burned. It has been within a few
percent every time.

The 4 FX nodes are separate and are yours for the same window, except the power
work. One sim per node. They do not use Arnold seats. Anything still running
Sunday at 06:00 gets killed, and the sims do not checkpoint.

Re-comps with the same script on new plates run unattended on the spare CPU
boxes, so leave those out. Comps where somebody has to change the script are
Soo-ah and Gloria. They can do two each a day, Friday, Monday, Tuesday and
Wednesday.

The farm log export is in Mountain time, same as always.

Glenda Gray
Systems and Storage, Operations Center, Billings
```

## lock\_26.3.json

[Open the file](inputs/lock_26.3.json) · JSON data, 4 KB

```
{
 "release": "26.3",
 "status": "released",
 "locked": "2026-05-15T16:00:00-06:00",
 "packages": {
  "maya": "2026.3",
  "mtoa": "5.5.2",
  "arnold": "7.4.2.0",
  "houdini": "21.0.440",
  "nuke": "16.0v5",
  "python": "3.11.9",
  "btn_ocio": "2.3.0",
  "btn_pipeline": "4.11.2"
 },
 "assets": {
  "env_laurel_yard": "v009",
  "env_rimrock_grade": "v005",
  "terr_rimrock_hi": "v003",
  "veg_sagebrush": "v004",
  "veg_bunchgrass": "v012",
  "gnd_ballast_set": "v005",
  "hdri_day_clear": "v009",
  "hdri_overcast": "v006",
  "trk_rail136_kit": "v011",
  "trk_turnout_no11": "v008",
  "trk_tie_concrete": "v005",
  "prop_switch_stand": "v003",
  "prop_derail_hb": "v007",
  "prop_eot_device": "v002",
  "prop_lantern": "v003",
  "loco_btn4400": "v019",
  "car_tank_117": "v005",
  "car_boxcar_60": "v006",
  "car_gondola": "v007",
  "truck_100t": "v004",
  "engineer_f": "v005",
  "mtl_library": "v009",
  "hud_lowerthird": "v004"
 },
 "shots": {
  "HAZ-110/sh010": {
   "render": "r005",
   "comp": "c006"
  },
  "HAZ-110/sh020": {
   "render": "r004",
   "comp": "c004"
  },
  "HAZ-110/sh030": {
   "render": "r003",
   "comp": "c003"
  },
  "HAZ-110/sh040": {
   "render": "r002",
   "comp": "c004"
  },
  "HAZ-110/sh050": {
   "render": "r005",
   "comp": "c006"
  },
  "HAZ-110/sh060": {
   "render": "r002",
   "comp": "c004"
  },
  "HAZ-110/sh070": {
   "render": "r002",
   "comp": "c007"
  },
  "HAZ-110/sh080": {
   "render": "r005",
   "comp": "c003"
  },
  "HAZ-110/sh090": {
   "render": "r005",
   "comp": "c007"
  },
  "HAZ-110/sh100": {
   "render": "r005",
   "comp": "c003"
  },
  "HAZ-110/sh110": {
   "render": "r003",
   "comp": "c003"
  },
  "SWT-105/sh010": {
   "render": "r002",
   "comp": "c002"
  },
  "SWT-105/sh020": {
   "render": "r003",
   "comp": "c006"
  },
  "SWT-105/sh030": {
   "render": "r002",
   "comp": "c007"
  },
  "SWT-105/sh040": {
   "render": "r005",
   "comp": "c007"
  },
  "SWT-105/sh050": {
   "render": "r002",
   "comp": "c004"
  },
  "SWT-105/sh060": {
   "render": "r003",
   "comp": "c007"
  },
  "SWT-105/sh070": {
   "render": "r003",
   "comp": "c007"
  },
  "SWT-105/sh080": {
   "render": "r005",
   "comp": "c002"
  },
  "SWT-105/sh090": {
   "render": "r004",
   "comp": "c003"
  },
  "EQP-115/sh010": {
   "render": "r005",
   "comp": "c004"
  },
  "EQP-115/sh020": {
   "render": "r004",
   "comp": "c002"
  },
  "EQP-115/sh030": {
   "render": "r003",
   "comp": "c007"
  },
  "EQP-115/sh040": {
   "render": "r002",
   "comp": "c005"
  },
  "EQP-115/sh050": {
   "render": "r002",
   "comp": "c005"
  },
  "EQP-115/sh060": {
   "render": "r005",
   "comp": "c003"
  },
  "EQP-115/sh070": {
   "render": "r002",
   "comp": "c003"
  },
  "EQP-115/sh080": {
   "render": "r005",
   "comp": "c007"
  },
  "EQP-115/sh090": {
   "render": "r002",
   "comp": "c006"
  },
  "EQP-115/sh100": {
   "render": "r002",
   "comp": "c002"
  },
  "EQP-115/sh110": {
   "render": "r003",
   "comp": "c003"
  },
  "EQP-115/sh120": {
   "render": "r004",
   "comp": "c002"
  }
 },
 "modules": {
  "HAZ-110": [
   "HAZ-110/sh010",
   "HAZ-110/sh020",
   "HAZ-110/sh030",
   "HAZ-110/sh040",
   "HAZ-110/sh050",
   "HAZ-110/sh060",
   "HAZ-110/sh070",
   "HAZ-110/sh080",
   "HAZ-110/sh090",
   "HAZ-110/sh100",
   "HAZ-110/sh110"
  ],
  "SWT-105": [
   "SWT-105/sh010",
   "SWT-105/sh020",
   "SWT-105/sh030",
   "SWT-105/sh040",
   "SWT-105/sh050",
   "SWT-105/sh060",
   "SWT-105/sh070",
   "SWT-105/sh080",
   "SWT-105/sh090"
  ],
  "EQP-115": [
   "EQP-115/sh010",
   "EQP-115/sh020",
   "EQP-115/sh030",
   "EQP-115/sh040",
   "EQP-115/sh050",
   "EQP-115/sh060",
   "EQP-115/sh070",
   "EQP-115/sh080",
   "EQP-115/sh090",
   "EQP-115/sh100",
   "EQP-115/sh110",
   "EQP-115/sh120"
  ]
 },
 "overrides": [
  {
   "scope": "EQP-115/sh070",
   "assets": {
    "truck_100t": "v003"
   }
  }
 ]
}
```

## publish\_log.csv

[Open the file](inputs/publish_log.csv) · CSV table, 238 KB

| change | published\_utc | item | type | version | depot\_path | depot\_rev | md5 | bytes | user | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 88212 | 2025-09-16T18:00Z | hdri\_dusk\_rimrock | hdri | v001 | //optm/library/hdri/hdri\_dusk\_rimrock/hdri\_dusk\_rimrock\_v001.exr | #1 | f7882b4d2941e12e22be1ef52ec9ac91 | 300962337 | gsantos | first publish |
| 88215 | 2025-09-19T17:45Z | flagger\_m | rig | v001 | //optm/library/rig/flagger\_m/flagger\_m\_v001.ma | #1 | 4d73a1458653e5e61e8c0961f55d3465 | 230588587 | mhuang | shoulder weights |
| 88218 | 2025-09-22T14:52Z | env\_main\_prairie | env | v002 | //optm/library/env/env\_main\_prairie/env\_main\_prairie\_v002.usd | #1 | 60a61eb0bee47041696df218e21e9faa | 764252794 | ldavis | lod1 rebuild |
| 88249 | 2025-09-22T17:00Z | trk\_tie\_concrete | prop | v001 | //optm/library/prop/trk\_tie\_concrete/trk\_tie\_concrete\_v001.usd | #1 | da6eeb151f06bd229178595c6dd688da | 533476243 | rpruitt | number plate text |
| 88266 | 2025-09-22T17:40Z | car\_boxcar\_60 | veh | v004 | //optm/library/veh/car\_boxcar\_60/car\_boxcar\_60\_v004.usd | #1 | 6256836a891d2a3e6c73e8c714a285fe | 229767029 | rpruitt | truck springs |
| 88289 | 2025-09-24T17:21Z | env\_crossing\_cr9 | env | v002 | //optm/library/env/env\_crossing\_cr9/env\_crossing\_cr9\_v002.usd | #1 | aa6bd7f799684d4ea32fd87d70d143dc | 601240914 | tkolstad | moved bungalow off ROW line |
| 88317 | 2025-09-26T15:28Z | veg\_bunchgrass | veg | v004 | //optm/library/veg/veg\_bunchgrass/veg\_bunchgrass\_v004.usd | #1 | b4a0e65b5bcaa5d14737c7783ff23f2d | 395450892 | tkolstad | lod tweak |
| 88354 | 2025-09-29T17:07Z | prop\_mile\_post | prop | v002 | //optm/library/prop/prop\_mile\_post/prop\_mile\_post\_v002.usd | #1 | 00b7033b8d7a66c747b4539d0a12ec8a | 72928160 | bwhiteman | number plate text |
| 88366 | 2025-10-03T14:20Z | prop\_crossing\_gate | prop | v002 | //optm/library/prop/prop\_crossing\_gate/prop\_crossing\_gate\_v002.usd | #1 | 794535b18a23beae9feac781a6ed213e | 386472951 | bwhiteman | decals |
| 88410 | 2025-10-06T15:06Z | sig\_dwarf\_lh | sig | v002 | //optm/library/sig/sig\_dwarf\_lh/sig\_dwarf\_lh\_v002.usd | #1 | 0021ea0ea491c10dfe57d66055b31a79 | 449456038 | bwhiteman | lens mesh lights split upper / lower |
| 88433 | 2025-10-06T15:35Z | car\_tank\_117 | veh | v003 | //optm/library/veh/car\_tank\_117/car\_tank\_117\_v003.usd | #1 | 17f01eb1bb044759221ba396b7b7f9f4 | 421921875 | rpruitt | coupler height 34.5 |
| 88449 | 2025-10-07T17:40Z | gnd\_ballast\_set | veg | v003 | //optm/library/veg/gnd\_ballast\_set/gnd\_ballast\_set\_v003.usd | #1 | 6e8deb5b4645669902fa2161a3596e31 | 771725993 | tkolstad | lod tweak |
| 88493 | 2025-10-07T19:56Z | trk\_rail136\_kit | prop | v005 | //optm/library/prop/trk\_rail136\_kit/trk\_rail136\_kit\_v005.usd | #1 | 5eb336a251e4e2aaf9dd0b922f8db411 | 338341549 | rpruitt | pivot fix |
| 88525 | 2025-10-09T22:40Z | env\_laurel\_yard | env | v004 | //optm/library/env/env\_laurel\_yard/env\_laurel\_yard\_v004.usd | #1 | 38addca0f88db61582456546a7959af9 | 863776718 | tkolstad | moved bungalow off ROW line |
| 88552 | 2025-10-10T14:31Z | env\_laurel\_yard | env | v005 | //optm/library/env/env\_laurel\_yard/env\_laurel\_yard\_v005.usd | #1 | 3d65e3b4a92dbd33c4402c9696ddea4c | 266682911 | tkolstad | moved bungalow off ROW line |
| 88588 | 2025-10-10T16:57Z | car\_boxcar\_60 | veh | v005 | //optm/library/veh/car\_boxcar\_60/car\_boxcar\_60\_v005.usd | #1 | 5e35fbd0dbbdb914ff57f50822c2f99f | 23478702 | rpruitt | handrail gauge |
| 88606 | 2025-10-13T22:11Z | engineer\_f | rig | v003 | //optm/library/rig/engineer\_f/engineer\_f\_v003.ma | #1 | 000d32bc7b033f7989f7a338f592a12b | 872823768 | mhuang | shoulder weights |
| 88642 | 2025-10-14T17:20Z | sig\_mast\_2hd | sig | v005 | //optm/library/sig/sig\_mast\_2hd/sig\_mast\_2hd\_v005.usd | #1 | 9a80185818d25e3b5f0f20a8ff692859 | 336050105 | bwhiteman | ladder rungs |
| 88682 | 2025-10-14T22:07Z | prop\_mile\_post | prop | v003 | //optm/library/prop/prop\_mile\_post/prop\_mile\_post\_v003.usd | #1 | 60152430e90d942b70e449a5143f8328 | 391811464 | bwhiteman | decals |
| 88693 | 2025-10-15T14:50Z | veg\_bunchgrass | veg | v005 | //optm/library/veg/veg\_bunchgrass/veg\_bunchgrass\_v005.usd | #1 | 5eddb9363cbc26a47fc77a5de3dbff57 | 592083640 | tkolstad | scatter density down |
| 88736 | 2025-10-20T20:05Z | prop\_crossing\_gate | prop | v003 | //optm/library/prop/prop\_crossing\_gate/prop\_crossing\_gate\_v003.usd | #1 | cfdb860ee8c9c4aa0f2234356b2805c4 | 465784074 | bwhiteman | rust pass |
| 88738 | 2025-10-20T20:25Z | gnd\_ballast\_set | veg | v004 | //optm/library/veg/gnd\_ballast\_set/gnd\_ballast\_set\_v004.usd | #1 | 6d52bd94c457e7fc96e4c1ad6cc8e84e | 785123350 | tkolstad | fall color |
| 88750 | 2025-10-20T20:51Z | env\_main\_prairie | env | v003 | //optm/library/env/env\_main\_prairie/env\_main\_prairie\_v003.usd | #1 | f6a26ac21a668e0e1d9f89100fc40b90 | 606398588 | ldavis | set dress pass |
| 88760 | 2025-10-20T22:59Z | env\_laurel\_yard | env | v006 | //optm/library/env/env\_laurel\_yard/env\_laurel\_yard\_v006.usd | #1 | 68554e860a2d176fb97973b6c6a56834 | 291752691 | tkolstad | culvert added |
| 88766 | 2025-10-21T16:20Z | gobo\_clouds | hdri | v002 | //optm/library/hdri/gobo\_clouds/gobo\_clouds\_v002.exr | #1 | 1dec3bcb11132d89047846c767d8b98b | 797920552 | tkolstad | re-stitched, tripod gone |
| 88769 | 2025-10-21T23:01Z | terr\_prairie\_base | env | v003 | //optm/library/env/terr\_prairie\_base/terr\_prairie\_base\_v003.usd | #1 | da6acf2160feebff51b245e23ae0241f | 147305001 | ldavis | fence line per photo ref |
| 88784 | 2025-10-23T21:08Z | trk\_turnout\_no11 | prop | v005 | //optm/library/prop/trk\_turnout\_no11/trk\_turnout\_no11\_v005.usd | #1 | 98ad39144902457ad736510cb33f5093 | 843309265 | rpruitt | rust pass |
| 88796 | 2025-10-24T19:16Z | hdri\_day\_clear | hdri | v003 | //optm/library/hdri/hdri\_day\_clear/hdri\_day\_clear\_v003.exr | #1 | 24389ded2990279f11d7e8dbe7dc9c1c | 777872715 | tkolstad | exposure matched to day set |
| 88802 | 2025-10-27T16:47Z | env\_main\_prairie | env | v004 | //optm/library/env/env\_main\_prairie/env\_main\_prairie\_v004.usd | #1 | 2477213df60efdf41f64e885a1455261 | 79087193 | ldavis | fence line per photo ref |
| 88842 | 2025-10-27T23:27Z | env\_rimrock\_grade | env | v001 | //optm/library/env/env\_rimrock\_grade/env\_rimrock\_grade\_v001.usd | #1 | 05c48f66c28cc9fe2a5400aeff6d9a00 | 150749473 | tkolstad | lod1 rebuild |
| 88843 | 2025-10-27T23:46Z | veg\_cottonwood | veg | v004 | //optm/library/veg/veg\_cottonwood/veg\_cottonwood\_v004.usd | #1 | d2fb9b8615e28c3bc165c98f66735ae7 | 475355888 | tkolstad | scatter density down |
| 88860 | 2025-10-29T21:32Z | env\_crossing\_cr9 | env | v003 | //optm/library/env/env\_crossing\_cr9/env\_crossing\_cr9\_v003.usd | #1 | c0a595ed9b61cd705cb05d99b8fb714f | 381573454 | ldavis | lod1 rebuild |
| 88897 | 2025-10-30T17:01Z | env\_rimrock\_grade | env | v002 | //optm/library/env/env\_rimrock\_grade/env\_rimrock\_grade\_v002.usd | #1 | ff643de81955afd5c8ba598aadb15f11 | 833400062 | tkolstad | set dress pass |
| 88908 | 2025-10-30T18:25Z | flagger\_m | rig | v002 | //optm/library/rig/flagger\_m/flagger\_m\_v002.ma | #1 | bc86b0e4a9c744c1ed7d59be16c4a5c8 | 435708965 | mhuang | boot geo |
| 88944 | 2025-10-30T19:11Z | truck\_100t | veh | v001 | //optm/library/veh/truck\_100t/truck\_100t\_v001.usd | #1 | 1c6ba5b29c6af62945afc125ca2803f7 | 479548108 | rpruitt | air hose |
| 88950 | 2025-10-31T21:39Z | prop\_derail\_hb | prop | v004 | //optm/library/prop/prop\_derail\_hb/prop\_derail\_hb\_v004.usd | #1 | fbd7ba9d74a5f948635c2fd8edb4d405 | 877633680 | rpruitt | bevels |
| 88987 | 2025-11-03T14:39Z | env\_main\_prairie | env | v005 | //optm/library/env/env\_main\_prairie/env\_main\_prairie\_v005.usd | #1 | 0db14abda088cb9351f1797baff86bc1 | 789061918 | ldavis | culvert added |
| 89027 | 2025-11-03T15:41Z | trk\_tie\_concrete | prop | v002 | //optm/library/prop/trk\_tie\_concrete/trk\_tie\_concrete\_v002.usd | #1 | 3a5539d8735292c415462ded7cd21956 | 275427971 | rpruitt | bevels |
| 89028 | 2025-11-03T17:04Z | hdri\_day\_clear | hdri | v004 | //optm/library/hdri/hdri\_day\_clear/hdri\_day\_clear\_v004.exr | #1 | 191718dc40807e26a4d220340f11f25c | 724361483 | gsantos | re-stitched, tripod gone |
| 89052 | 2025-11-04T16:30Z | loco\_btn4400 | veh | v017 | //optm/library/veh/loco\_btn4400/loco\_btn4400\_v017.usd | #1 | ce995d4d20c72453bd83ffd2a465c61c | 718384315 | rpruitt | coupler height 34.5 |
| 89056 | 2025-11-04T19:27Z | hdri\_day\_clear | hdri | v005 | //optm/library/hdri/hdri\_day\_clear/hdri\_day\_clear\_v005.exr | #1 | 1489c0c6ccd6f1b88080125bc216cbdd | 634678562 | tkolstad | exposure matched to day set |
| 89064 | 2025-11-10T15:21Z | veh\_pickup\_hirail | veh | v003 | //optm/library/veh/veh\_pickup\_hirail/veh\_pickup\_hirail\_v003.usd | #1 | c9570593a719e0b60eec7f5a9bdb3db0 | 418396177 | rpruitt | coupler height 34.5 |
| 89103 | 2025-11-10T18:55Z | env\_judith\_gap | env | v005 | //optm/library/env/env\_judith\_gap/env\_judith\_gap\_v005.usd | #1 | 8987992544c2e80e4010ded8362df7c3 | 522990498 | tkolstad | fence line per photo ref |
| 89113 | 2025-11-10T21:40Z | prop\_eot\_device | prop | v001 | //optm/library/prop/prop\_eot\_device/prop\_eot\_device\_v001.usd | #1 | ecbbff5038bedea73138ff95d4096620 | 698025937 | rpruitt | number plate text |
| 89155 | 2025-11-17T18:09Z | mtl\_library | mtl | v005 | //optm/library/mtl/mtl\_library/mtl\_library\_v005.usd | #1 | f2c3e1b0e273b4911585fb9c4646563d | 488061744 | gsantos | retired 4 unused |
| 89174 | 2025-11-18T17:13Z | conductor\_m | rig | v011 | //optm/library/rig/conductor\_m/conductor\_m\_v011.ma | #1 | ee4677be2d4beed9a0712f4d7ca535d0 | 32584010 | mhuang | boot geo |
| 89190 | 2025-11-19T20:10Z | prop\_lantern | prop | v001 | //optm/library/prop/prop\_lantern/prop\_lantern\_v001.usd | #1 | d9b851b31b9917be178dce3dc217ab47 | 782466305 | rpruitt | bevels |
| 89234 | 2025-11-19T21:22Z | hdri\_day\_clear | hdri | v006 | //optm/library/hdri/hdri\_day\_clear/hdri\_day\_clear\_v006.exr | #1 | 67bbff30588d8513bea120230938328f | 257674688 | gsantos | re-stitched, tripod gone |
| 89275 | 2025-11-21T23:52Z | veg\_cottonwood | veg | v005 | //optm/library/veg/veg\_cottonwood/veg\_cottonwood\_v005.usd | #1 | 03e48cef2757edd40baa0caf812b5835 | 219857734 | tkolstad | lod tweak |
| 89316 | 2025-11-24T15:54Z | veg\_bunchgrass | veg | v006 | //optm/library/veg/veg\_bunchgrass/veg\_bunchgrass\_v006.usd | #1 | 1d0bb1d2ed74980111a603530e174e63 | 768325826 | tkolstad | scatter density down |
| 89342 | 2025-11-26T14:08Z | terr\_rimrock\_hi | env | v002 | //optm/library/env/terr\_rimrock\_hi/terr\_rimrock\_hi\_v002.usd | #1 | ec45acc7e0d3cca9c5e68c4bca58f4b1 | 484430235 | ldavis | moved bungalow off ROW line |
| 89364 | 2025-12-01T14:28Z | env\_siding\_std | env | v001 | //optm/library/env/env\_siding\_std/env\_siding\_std\_v001.usd | #1 | 16bbe300301383abac1dc25c6a2ce72f | 265533187 | tkolstad | set dress pass |
| 89394 | 2025-12-01T17:46Z | veg\_cottonwood | veg | v006 | //optm/library/veg/veg\_cottonwood/veg\_cottonwood\_v006.usd | #1 | db035aaa0997b3c354453160afb619de | 109017194 | tkolstad | scatter density down |
| 89431 | 2025-12-01T17:48Z | trk\_tie\_concrete | prop | v004 | //optm/library/prop/trk\_tie\_concrete/trk\_tie\_concrete\_v004.usd | #1 | 2d417e73216d5bc456498c8524555816 | 80774955 | bwhiteman | scale corrected to drawing |
| 89439 | 2025-12-01T18:00Z | loco\_btn4400\_cab | cab | v009 | //optm/library/cab/loco\_btn4400\_cab/loco\_btn4400\_cab\_v009.usd | #1 | 6dcb35a26ab008173447004f1a23fe41 | 590816345 | rpruitt | console wear |
| 89478 | 2025-12-01T20:45Z | car\_gondola | veh | v001 | //optm/library/veh/car\_gondola/car\_gondola\_v001.usd | #1 | 0f003053b110df89f651e5f19e0d367a | 513822161 | rpruitt | truck springs |
| 89518 | 2025-12-01T21:35Z | trk\_tie\_concrete | prop | v003 | //optm/library/prop/trk\_tie\_concrete/trk\_tie\_concrete\_v003.usd | #1 | 6341fc2a202a6f047d47106d63288898 | 811287339 | bwhiteman | scale corrected to drawing |
| 89525 | 2025-12-01T23:45Z | sig\_dwarf\_lh | sig | v003 | //optm/library/sig/sig\_dwarf\_lh/sig\_dwarf\_lh\_v003.usd | #1 | ca63d941dc87a779bf95b73e07b7b235 | 90389278 | bwhiteman | ladder rungs |
| 89552 | 2025-12-04T21:00Z | car\_covhopper | veh | v004 | //optm/library/veh/car\_covhopper/car\_covhopper\_v004.usd | #1 | 13e55d346af8413e44067f2ceeecf41b | 254455273 | rpruitt | air hose |

… (1,284 more rows in the original file)

## shot\_list\_26-4.xlsx

[Open the file](inputs/shot_list_26-4.xlsx) · Excel workbook, 14 KB

**Sheet: Shots**

| Shot list, Release 26.4 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 24 fps. Cut in and out are the edit. Renders carry 8 frames either side. |   |   |   |   |   |   |
| Shot | Description | Aspects shown | Cut in | Cut out | Frames | Approved comp |
| SIG-101/sh010 | Title move over Laurel yard throat, dusk. Super: rule title |   | 1009 | 1122 | 114 | c002 |
| SIG-101/sh020 | Two-head mast, Clear, static lock-off. Super: ADVANCE APROACH (lead-in) | Clear | 1009 | 1130 | 122 | c005 |
| SIG-101/sh030 | Two-head mast, train approaching camera left | Advance Approach | 1009 | 1234 | 226 | c003 |
| SIG-101/sh040 | Two-head mast, Approach | Approach | 1009 | 1112 | 104 | c005 |
| SIG-101/sh050 | Engineer-side wayside angle, mast fills right third | Advance Approach | 1009 | 1186 | 178 | c004 |
| SIG-101/sh060 | Dwarf signal, Restricting, siding switch | Restricting | 1009 | 1230 | 222 | c003 |
| SIG-101/sh070 | Two-head mast, Diverging Clear, turnout ahead | Diverging Clear | 1009 | 1136 | 128 | c003 |
| SIG-101/sh080 | Aspect to aspect progression, three blocks seen end on | Advance Approach; Approach; Stop | 1009 | 1228 | 220 | c006 |
| SIG-101/sh090 | Two-head mast, Stop, train stopped short | Stop | 1009 | 1140 | 132 | c005 |
| SIG-101/sh100 | Diverging Approach, crossover in foreground | Diverging Approach | 1009 | 1134 | 126 | c003 |
| SIG-101/sh110 | Number plate close up, permissive signal | Stop and Proceed | 1009 | 1150 | 142 | c006 |
| SIG-101/sh120 | Recap. Wide, train passes mast and continues | Advance Approach | 1009 | 1134 | 126 | c003 |
| SIG-101/sh130 | Recap. Wide, train stopped at absolute signal | Stop | 1009 | 1174 | 166 | c006 |
| SIG-101/sh140 | End card over empty main track, dusk |   | 1009 | 1108 | 100 | c005 |
| SIG-140/sh010 | POV through windshield, console below frame | Approach | 1009 | 1214 | 206 | c002 |
| SIG-140/sh020 | Map graphic over terrain, three blocks. Super: ADVANCE APROACH |   | 1009 | 1114 | 106 | c006 |
| SIG-140/sh030 | Mast at MP 41.7, train enters from right | Advance Approach | 1009 | 1226 | 218 | c002 |
| SIG-140/sh040 | Reverse of sh030 from fireman side, dusk | Advance Approach | 1009 | 1184 | 176 | c005 |
| SIG-140/sh050 | Train begins braking, truck level |   | 1009 | 1110 | 102 | c002 |
| SIG-140/sh060 | Mast on curve, aspect comes into view late | Advance Approach | 1009 | 1230 | 222 | c005 |
| SIG-140/sh070 | Next signal, Approach, train slowing | Approach | 1009 | 1144 | 136 | c004 |
| SIG-140/sh080 | Aerial, train length against block length |   | 1009 | 1106 | 98 | c005 |
| SIG-140/sh090 | Low angle beneath mast, ladder and heads | Advance Approach | 1009 | 1110 | 102 | c006 |
| SIG-140/sh100 | Train creeps past dwarf. Super: RESTRICTED SPEED - NOT EXCEEDING 20 MPH | Restricting | 1009 | 1122 | 114 | c002 |
| SIG-140/sh110 | Long lens, two signals stacked, heat shimmer | Advance Approach; Approach | 1009 | 1108 | 100 | c002 |
| SIG-140/sh120 | Train stopped short of absolute signal | Stop | 1009 | 1212 | 204 | c006 |
| SIG-220/sh010 | Fog, empty main, title |   | 1009 | 1132 | 124 | c005 |
| SIG-220/sh020 | Fog, mast emerges at 600 ft | Advance Approach | 1009 | 1146 | 138 | c006 |
| SIG-220/sh030 | Fog, POV through windshield, console below frame | Approach | 1009 | 1204 | 196 | c004 |
| SIG-220/sh040 | Fog, train headlight bloom toward camera |   | 1009 | 1178 | 170 | c005 |
| SIG-220/sh050 | Fog, mast from ballast level | Advance Approach | 1009 | 1200 | 192 | c003 |
| SIG-220/sh060 | Fog, train passes mast, headlight through both heads | Advance Approach | 1009 | 1200 | 192 | c003 |
| SIG-220/sh070 | Blowing snow, wide, train right to left |   | 1009 | 1206 | 198 | c006 |
| SIG-220/sh080 | Blowing snow, snow packed in lower hood | Approach (lower head obscured) | 1009 | 1116 | 108 | c002 |
| SIG-220/sh090 | Blowing snow, switch stand and points |   | 1009 | 1104 | 96 | c003 |
| SIG-220/sh100 | Fog, dusk, mast and bungalow | Advance Approach | 1009 | 1124 | 116 | c006 |
| SIG-220/sh110 | Fog, dark signal, treat as Stop | Dark | 1009 | 1234 | 226 | c006 |
| SIG-220/sh120 | Fog, train stopped, headlight dimmed | Stop | 1009 | 1200 | 192 | c003 |
| SIG-220/sh130 | Fog, recap, mast in mid distance | Advance Approach | 1009 | 1188 | 180 | c006 |
| SIG-220/sh140 | Blowing snow, end card |   | 1009 | 1156 | 148 | c005 |
| THB-110/sh010 | Exterior, consist standing in yard, title |   | 1009 | 1110 | 102 | c006 |
| THB-110/sh020 | Cab, automatic brake handle to release, gauges readable |   | 1009 | 1176 | 168 | c003 |
| THB-110/sh030 | Conductor walks to rear car, EOT in hand |   | 1009 | 1218 | 210 | c004 |
| THB-110/sh040 | Conductor opens angle cock, close |   | 1009 | 1196 | 188 | c002 |
| THB-110/sh050 | Cab, conductor reads gauge aloud to engineer, gauges readable |   | 1009 | 1164 | 156 | c006 |
| THB-110/sh060 | Schematic, brake pipe charging front to rear |   | 1009 | 1150 | 142 | c003 |
| THB-110/sh070 | Cab, reduction made, gauges readable |   | 1009 | 1184 | 176 | c002 |
| THB-110/sh080 | Conductor observes piston travel, car 1 |   | 1009 | 1148 | 140 | c004 |
| THB-110/sh090 | Conductor observes piston travel, rear car |   | 1009 | 1182 | 174 | c002 |
| THB-110/sh100 | Cab, leakage test, gauges readable |   | 1009 | 1240 | 232 | c003 |
| THB-110/sh110 | Schematic, 20 psi reduction |   | 1009 | 1124 | 116 | c004 |
| THB-110/sh120 | Brake shoe contact, macro |   | 1009 | 1106 | 98 | c004 |
| THB-110/sh130 | Exterior, train releases and departs |   | 1009 | 1240 | 232 | c002 |
| THB-110/sh140 | End card over consist |   | 1009 | 1106 | 98 | c003 |
| THB-230/sh010 | Wide, foot of grade, title |   | 1009 | 1238 | 230 | c002 |
| THB-230/sh020 | Grade profile graphic over terrain |   | 1009 | 1196 | 188 | c002 |
| THB-230/sh030 | Cab, dynamic brake set up, gauges readable |   | 1009 | 1192 | 184 | c002 |

… (45 more rows in the original file)

**Sheet: Cuts**

| Module cuts, Release 26.4 |   |   |   |   |
|---|---|---|---|---|
| Edit order as delivered to the LMS. |   |   |   |   |
| Module | Title | Order | Shot | Frames |
| SIG-101 | Signal Aspects and Indications | 1 | SIG-101/sh010 | 114 |
| SIG-101 | Signal Aspects and Indications | 2 | SIG-101/sh020 | 122 |
| SIG-101 | Signal Aspects and Indications | 3 | SIG-101/sh030 | 226 |
| SIG-101 | Signal Aspects and Indications | 4 | SIG-101/sh040 | 104 |
| SIG-101 | Signal Aspects and Indications | 5 | SIG-101/sh050 | 178 |
| SIG-101 | Signal Aspects and Indications | 6 | SIG-101/sh060 | 222 |
| SIG-101 | Signal Aspects and Indications | 7 | SIG-101/sh070 | 128 |
| SIG-101 | Signal Aspects and Indications | 8 | SIG-101/sh080 | 220 |
| SIG-101 | Signal Aspects and Indications | 9 | SIG-101/sh090 | 132 |
| SIG-101 | Signal Aspects and Indications | 10 | SIG-101/sh100 | 126 |
| SIG-101 | Signal Aspects and Indications | 11 | SIG-101/sh110 | 142 |
| SIG-101 | Signal Aspects and Indications | 12 | SIG-101/sh120 | 126 |
| SIG-101 | Signal Aspects and Indications | 13 | SIG-101/sh130 | 166 |
| SIG-101 | Signal Aspects and Indications | 14 | SIG-101/sh140 | 100 |
| SIG-140 | Approaching Restrictive Signals | 1 | SIG-140/sh010 | 206 |
| SIG-140 | Approaching Restrictive Signals | 2 | SIG-140/sh020 | 106 |
| SIG-140 | Approaching Restrictive Signals | 3 | SIG-140/sh030 | 218 |
| SIG-140 | Approaching Restrictive Signals | 4 | SIG-140/sh040 | 176 |
| SIG-140 | Approaching Restrictive Signals | 5 | SIG-140/sh050 | 102 |
| SIG-140 | Approaching Restrictive Signals | 6 | SIG-140/sh060 | 222 |
| SIG-140 | Approaching Restrictive Signals | 7 | SIG-140/sh070 | 136 |
| SIG-140 | Approaching Restrictive Signals | 8 | SIG-140/sh080 | 98 |
| SIG-140 | Approaching Restrictive Signals | 9 | SIG-140/sh090 | 102 |
| SIG-140 | Approaching Restrictive Signals | 10 | SIG-140/sh100 | 114 |
| SIG-140 | Approaching Restrictive Signals | 11 | SIG-140/sh110 | 100 |
| SIG-140 | Approaching Restrictive Signals | 12 | SIG-140/sh120 | 204 |
| SIG-220 | Signals in Fog and Snow | 1 | SIG-220/sh010 | 124 |
| SIG-220 | Signals in Fog and Snow | 2 | SIG-220/sh020 | 138 |
| SIG-220 | Signals in Fog and Snow | 3 | SIG-220/sh030 | 196 |
| SIG-220 | Signals in Fog and Snow | 4 | SIG-220/sh040 | 170 |
| SIG-220 | Signals in Fog and Snow | 5 | SIG-220/sh050 | 192 |
| SIG-220 | Signals in Fog and Snow | 6 | SIG-220/sh060 | 192 |
| SIG-220 | Signals in Fog and Snow | 7 | SIG-220/sh070 | 198 |
| SIG-220 | Signals in Fog and Snow | 8 | SIG-220/sh080 | 108 |
| SIG-220 | Signals in Fog and Snow | 9 | SIG-220/sh090 | 96 |
| SIG-220 | Signals in Fog and Snow | 10 | SIG-220/sh100 | 116 |
| SIG-220 | Signals in Fog and Snow | 11 | SIG-220/sh110 | 226 |
| SIG-220 | Signals in Fog and Snow | 12 | SIG-220/sh120 | 192 |
| SIG-220 | Signals in Fog and Snow | 13 | SIG-220/sh130 | 180 |
| SIG-220 | Signals in Fog and Snow | 14 | SIG-220/sh140 | 148 |
| THB-110 | Air Brake Tests | 1 | THB-110/sh010 | 102 |
| THB-110 | Air Brake Tests | 2 | THB-110/sh020 | 168 |
| THB-110 | Air Brake Tests | 3 | THB-110/sh030 | 210 |
| THB-110 | Air Brake Tests | 4 | THB-110/sh040 | 188 |
| THB-110 | Air Brake Tests | 5 | THB-110/sh050 | 156 |
| THB-110 | Air Brake Tests | 6 | THB-110/sh060 | 142 |
| THB-110 | Air Brake Tests | 7 | THB-110/sh070 | 176 |
| THB-110 | Air Brake Tests | 8 | THB-110/sh080 | 140 |
| THB-110 | Air Brake Tests | 9 | THB-110/sh090 | 174 |
| THB-110 | Air Brake Tests | 10 | THB-110/sh100 | 232 |
| THB-110 | Air Brake Tests | 11 | THB-110/sh110 | 116 |
| THB-110 | Air Brake Tests | 12 | THB-110/sh120 | 98 |
| THB-110 | Air Brake Tests | 13 | THB-110/sh130 | 232 |
| THB-110 | Air Brake Tests | 14 | THB-110/sh140 | 98 |
| THB-230 | Train Handling on Heavy Grade | 1 | THB-230/sh010 | 230 |
| THB-230 | Train Handling on Heavy Grade | 2 | THB-230/sh020 | 188 |
| THB-230 | Train Handling on Heavy Grade | 3 | THB-230/sh030 | 184 |

… (47 more rows in the original file)

## shot\_references.csv

[Open the file](inputs/shot_references.csv) · CSV table, 64 KB

| shot | item | type | ref |
|---|---|---|---|
| SIG-101/sh010 | env\_main\_prairie | env | v009 |
| SIG-101/sh010 | terr\_prairie\_base | env | latest |
| SIG-101/sh010 | trk\_rail136\_kit | prop | v012 |
| SIG-101/sh010 | gnd\_ballast\_set | veg | latest |
| SIG-101/sh010 | trk\_tie\_concrete | prop | v009 |
| SIG-101/sh010 | hdri\_dusk\_rimrock | hdri | latest |
| SIG-101/sh010 | loco\_btn4400 | veh | latest |
| SIG-101/sh010 | truck\_100t | veh | latest |
| SIG-101/sh010 | engineer\_f | rig | v005 |
| SIG-101/sh010 | car\_boxcar\_60 | veh | latest |
| SIG-101/sh010 | car\_covhopper | veh | latest |
| SIG-101/sh010 | veg\_cottonwood | veg | latest |
| SIG-101/sh010 | veg\_bunchgrass | veg | latest |
| SIG-101/sh010 | mtl\_library | mtl | v011 |
| SIG-101/sh010 | hud\_lowerthird | gfx | v004 |
| SIG-101/sh010 | cam\_SIG-101\_sh010 | cam | v003 |
| SIG-101/sh010 | lgt\_SIG-101\_sh010 | lgt | v002 |
| SIG-101/sh010 | anim\_SIG-101\_sh010 | anim | v004 |
| SIG-101/sh020 | env\_main\_prairie | env | latest |
| SIG-101/sh020 | terr\_prairie\_base | env | latest |
| SIG-101/sh020 | trk\_rail136\_kit | prop | v010 |
| SIG-101/sh020 | gnd\_ballast\_set | veg | latest |
| SIG-101/sh020 | trk\_tie\_concrete | prop | latest |
| SIG-101/sh020 | hdri\_day\_clear | hdri | latest |
| SIG-101/sh020 | sig\_mast\_2hd | sig | v008 |
| SIG-101/sh020 | prop\_mile\_post | prop | v009 |
| SIG-101/sh020 | veg\_bunchgrass | veg | latest |
| SIG-101/sh020 | veg\_cottonwood | veg | v009 |
| SIG-101/sh020 | mtl\_library | mtl | latest |
| SIG-101/sh020 | hud\_lowerthird | gfx | latest |
| SIG-101/sh020 | cam\_SIG-101\_sh020 | cam | v005 |
| SIG-101/sh020 | lgt\_SIG-101\_sh020 | lgt | v004 |
| SIG-101/sh030 | env\_main\_prairie | env | v006 |
| SIG-101/sh030 | terr\_prairie\_base | env | v007 |
| SIG-101/sh030 | trk\_rail136\_kit | prop | latest |
| SIG-101/sh030 | gnd\_ballast\_set | veg | v006 |
| SIG-101/sh030 | trk\_tie\_concrete | prop | v006 |
| SIG-101/sh030 | hdri\_day\_clear | hdri | latest |
| SIG-101/sh030 | sig\_mast\_2hd | sig | v008 |
| SIG-101/sh030 | prop\_mile\_post | prop | latest |
| SIG-101/sh030 | prop\_signal\_bungalow | prop | latest |
| SIG-101/sh030 | loco\_btn4400 | veh | latest |
| SIG-101/sh030 | truck\_100t | veh | latest |
| SIG-101/sh030 | engineer\_f | rig | v005 |
| SIG-101/sh030 | car\_covhopper | veh | v010 |
| SIG-101/sh030 | car\_tank\_117 | veh | latest |
| SIG-101/sh030 | veg\_sagebrush | veg | v004 |
| SIG-101/sh030 | veg\_cottonwood | veg | v008 |
| SIG-101/sh030 | mtl\_library | mtl | v009 |
| SIG-101/sh030 | cam\_SIG-101\_sh030 | cam | v005 |
| SIG-101/sh030 | lgt\_SIG-101\_sh030 | lgt | v002 |
| SIG-101/sh030 | anim\_SIG-101\_sh030 | anim | v002 |
| SIG-101/sh040 | env\_main\_prairie | env | v007 |
| SIG-101/sh040 | terr\_prairie\_base | env | latest |
| SIG-101/sh040 | trk\_rail136\_kit | prop | v010 |
| SIG-101/sh040 | gnd\_ballast\_set | veg | latest |
| SIG-101/sh040 | trk\_tie\_concrete | prop | latest |
| SIG-101/sh040 | hdri\_day\_clear | hdri | latest |
| SIG-101/sh040 | sig\_mast\_2hd | sig | latest |

… (1,532 more rows in the original file)

## storage\_purge\_notice.eml

[Open the file](inputs/storage_purge_notice.eml) · email, 1 KB

```
From: Glenda Gray <glenda.gray@beartoothnorthern.com>
To: OPTM All <optm-all@beartoothnorthern.com>
Date: Tue, 08 Sep 2026 08:31:05 -0600
Subject: Render storage cleanup done

All,

The quarterly cleanup on the render volume ran Saturday.

For any render approved on or before June 30, we kept the RGBA channel only, full
frame range, and dropped the other layers. Renders approved after that were not
touched. Unapproved renders older than 90 days are gone.

SIG-101 was on Walter's hold list, so nothing in SIG-101 was touched.

That got us 6.8 TB. There is no tape copy of the dropped layers.

We are still at 91 percent on the depot side. I have a request in to the board
about that.

Glenda Gray
Systems and Storage, Operations Center, Billings
```
