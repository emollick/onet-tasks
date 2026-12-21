# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Assay\_register\_2026-02-11.xlsx

[Open the file](inputs/Assay_register_2026-02-11.xlsx) · Excel workbook, 7 KB

**Sheet: register**

| Assay register, SOP-MOL-009 attachment B. Updated 11 Feb 2026 (N. Moore) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| assay\_id | target\_common | target\_scientific | gene | amplicon\_bp | status | in\_use\_from | in\_use\_to | LOD\_copies\_rxn | LOQ\_copies\_rxn | tested\_against | result | comment |
| CDAR-v1 | Candy darter | Etheostoma osburni | cytb | 131 | current | 2022-05-01 |   | 2.5 | 10 | E. variatum (12 fish, Ohio drainage), E. caeruleum, E. blennioides, E. flabellare, E. zonale | none amplified | Reference tissue: 14 fish, upper Greenbrier |
| VDAR-v1 | Variegate darter | Etheostoma variatum | cytb | 118 | current | 2022-05-01 |   | 3 | 10 | E. osburni (14 fish, upper Greenbrier), E. caeruleum, E. blennioides | none amplified | Reference tissue: 12 fish, Ohio drainage |
| DDAR-v1 | Diamond darter | Crystallaria cincotta | cytb | 104 | current | 2023-03-15 |   | 3 | 12 | Ammocrypta pellucida, Percina caprodes, P. macrocephala | none amplified |   |
| HELL-v1 | Eastern hellbender | Cryptobranchus alleganiensis | cytb | 149 | retired | 2019-08-01 | 2022-12-31 | 6 | 20 | Necturus maculosus | none amplified | Replaced for sensitivity |
| HELL-v2 | Eastern hellbender | Cryptobranchus alleganiensis | cytb | 97 | current | 2023-01-01 |   | 3 | 10 | Necturus maculosus, Desmognathus spp. | none amplified |   |
| CLUB-v1 | Clubshell | Pleurobema clava | ND1 | 122 | current | 2023-04-01 |   | 4 | 12 | P. sintoxia, P. cordatum, Fusconaia flava, Eurynia dilatata | none amplified |   |
| RAYB-v1 | Rayed bean | Paetulunio fabalis | ND1 | 139 | retired | 2023-04-01 | 2025-12-31 | 4 | 12 | Villosa iris, Lampsilis fasciola, Epioblasma triquetra | V. iris amplifies (Cq 31 to 34 at 1,000 copies). Others none | V. iris problem found Nov 2025. Stored extracts with a v1 positive to be re-tested on v2 as time allows |
| RAYB-v2 | Rayed bean | Paetulunio fabalis | ND1 | 108 | current | 2026-01-12 |   | 3 | 10 | Villosa iris (9 animals, Elk and Little Kanawha), L. fasciola, E. triquetra | none amplified |   |
| SNUF-v1 | Snuffbox | Epioblasma triquetra | ND1 | 115 | current | 2023-04-01 |   | 3 | 10 | E. rangiana, Lampsilis fasciola, Villosa iris | none amplified |   |
| BRTR-v1 | Brook trout | Salvelinus fontinalis | cytb | 90 | current | 2021-02-01 |   | 2 | 10 | Salmo trutta, Oncorhynchus mykiss | none amplified |   |
| RUST-v1 | Rusty crayfish | Faxonius rusticus | COI | 128 | current | 2022-06-01 |   | 3 | 10 | F. virilis, F. obscurus, Cambarus robustus, C. elkensis | none amplified | Older records say Orconectes rusticus |
| ZEBR-v1 | Zebra mussel | Dreissena polymorpha | COI | 111 | current | 2021-06-01 |   | 3 | 10 | D. bugensis, Corbicula fluminea | none amplified |   |
| LOD = lowest standard at which 95 % of wells amplify. LOQ = lowest standard with a coefficient of variation of 35 % or less. |   |   |   |   |   |   |   |   |   |   |   |   |

## Build\_notes\_results\_screens.txt

[Open the file](inputs/Build_notes_results_screens.txt) · text, 2 KB

```
RiffleBase client - results screens - build notes
B. Burke, 6 May 2026

WHERE IT RUNS
  Desktop client (Qt). Field tablets and office laptops, same build.
  Tablet is the small one: 1280 x 800, landscape, 100 % scaling.
  Frame takes: title bar 40, nav rail 72 wide, status line 40.
  Left for a screen: 1208 x 720. Anything past that scrolls vertically.
  No sideways scrolling, it fights the swipe gesture.
  Anything you tap: 56 x 56 minimum (Patrick's gloves).
  Text 14 px minimum. Font is Segoe UI, or whatever is closest on your side.
  Tablets have no signal half the time. Hover does not exist on a tablet.

PRINTOUT
  Letter, landscape, from the client. Office copier is black and white.

CLIENT LOGIN
  Same program, role = CLIENT. Today the full rows go down to the client
  machine and the widget hides columns. Role can also filter the export.
  Their laptops are whatever they are. Assume the same 1208 x 720.

DATA
  Everything in the export is available to every screen. I can add computed
  fields, but tell me the rule in terms of the real table and field names.
  Assay register and SOP windows can be loaded as lookup tables.
  Nightly qc_flag job is ours, I can change or drop it.

DAYS (estimates, include testing)
  A  Status logic, one function that feeds everything below    3.0
  B  Project grid                                              3.0
  C  Crossing page                                             2.5
  D  Evidence panel ("how do we know")                         2.0
  E  Agency printout                                           1.5
  F  Client view, rolled up on the server by role              2.5
     (reskin of what is there, hiding in the widget: 0.5)
  G  Excel export carrying the status in words                 1.0
  H  Map tab                                                   5.0
  I  Go / no-go light                                          0.5
  J  Saved filters                                             1.5
  K  Trend chart                                               2.0
  L  Email alerts                                              2.0
  M  Offline copy on the tablet                                3.0

  B to G all need A.
  Budget: 16.0 days. Freeze is Friday 12 June. Next window is January.
```

## Current\_screen\_1\_project\_grid.png

[Open the file](inputs/Current_screen_1_project_grid.png) · picture, 193 KB

Picture, 1280 x 800 pixels (193 KB).

## Current\_screen\_2\_crossing\_page.png

[Open the file](inputs/Current_screen_2_crossing_page.png) · picture, 172 KB

Picture, 1280 x 800 pixels (172 KB).

## Current\_screen\_3\_client\_login.png

[Open the file](inputs/Current_screen_3_client_login.png) · picture, 156 KB

Picture, 1280 x 800 pixels (156 KB).

## Heritage\_data\_agreement\_CAHDC\_2024-031.pdf

[Open the file](inputs/Heritage_data_agreement_CAHDC_2024-031.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
CAHDC Data Use Agreement 2024-031
Page 1
Data Use Agreement No. 2024-031
Between the Central Appalachian Heritage Data Cooperative ("the Cooperative") and Marrowbone Ecological
Consultants, Inc., Charleston, West Virginia ("the Licensee"). Effective 1 July 2024. Renews each year unless ended
in writing.
1. Purpose
The Cooperative holds location records for rare aquatic animals contributed by member states and surveyors. The
Licensee uses them to plan surveys and adds its own results in return. Collecting, moving and disturbance of these
animals is a continuing problem, and so access to locations is limited.
2. Meaning of words
2.1 Occurrence Information means information in any form from which a person could learn or work out that a
Schedule A species is present at a place. It includes records supplied by the Cooperative and results the Licensee
produces itself, by any method, including DNA recovered from water.
2.2 Authorized User means an employee of the Licensee named in the Licensee's user list, or a person who has
countersigned Form C and whose form the Cooperative has accepted.
2.3 Review Agency means a state or federal agency reviewing a permit or consultation for the project concerned.
3. What the Licensee may do
3.1 Use Occurrence Information in its own work without limit as to detail.
3.2 Give Occurrence Information at full detail to a Review Agency, if every page carries the legend in section 6.
3.3 Give Occurrence Information to anyone else only in a form that does not let the reader place the species more
closely than the ten-digit watershed (HUC-10).
4. Clients
4.1 A client of the Licensee is not an Authorized User because it paid for the survey or owns the right-of-way. Clause
3.3 applies to it until Form C is accepted.
4.2 Species not on Schedule A may be reported to clients at any detail.
5. Systems
5.1 Where Occurrence Information is kept in a database, the limits in section 3 apply to screens, exports, printouts,
alerts and file names.
5.2 The Licensee will tell the Cooperative within five working days of any disclosure outside this agreement. The
Cooperative may suspend access while it looks into it.
6. Legend
"CONTAINS SENSITIVE SPECIES LOCATIONS. Released for agency review only under CAHDC Agreement
2024-031. Do not copy, post or release."
7. Term and end
Either party may end this agreement on thirty days' notice. Sections 3 to 5 continue for information already received.

--- page 2 of 2 ---
CAHDC Data Use Agreement 2024-031
Page 2
Schedule A (as revised 15 January 2026)
Common name
Scientific name
Also filed under
Candy darter
Etheostoma osburni
Diamond darter
Crystallaria cincotta
Crystallaria asprella (older records)
Eastern hellbender
Cryptobranchus alleganiensis
Clubshell
Pleurobema clava
Rayed bean
Paetulunio fabalis
Villosa fabalis
Snuffbox
Epioblasma triquetra
Northern riffleshell
Epioblasma rangiana
Epioblasma torulosa rangiana
Pink mucket
Lampsilis abrupta
Signed for the Cooperative: on file        Signed for the Licensee: J. Petrov, QA Manager, 24 June 2024
```

## RE\_RiffleBase\_results\_screens.eml

[Open the file](inputs/RE_RiffleBase_results_screens.eml) · email, 2 KB

```
From: Brian Burke <bburke@marrowbone-eco.com>
To: Donna Marquez <dmarquez@marrowbone-eco.com>
Cc: David Clark <dclark@marrowbone-eco.com>, Judith Petrov <jpetrov@marrowbone-eco.com>, Nicholas Moore <nmoore@marrowbone-eco.com>
Date: Wed, 06 May 2026 16:42:10 -0400
Subject: Re: RiffleBase results screens

Donna,

Build notes attached with sizes and days. Short version: 16 working days before
the freeze and that is all of them, I'm on the LIMS upgrade after that. One
layout per screen. I can't do a tablet version and an office version.

The client login should be the easy one. It's the same grid with the
coordinates off, and it already swaps Schedule A positives for "withheld".
Reskin and done, unless somebody tells me different.

Dump for the Cutlip job is from this morning. It comes straight off the
tables, not from the export button people use.

Brian

> From: Judith Petrov
> Sent: Wednesday, May 6, 2026 2:15 PM
>
> From the QA side: if a bottle has a QC failure I do not want a result shown
> for it. Not greyed, not in a tooltip. One qc_flag, one rule, nothing to
> argue about. After February I would rather show too little than too much.
>
> Also, Cutlip has not returned Form C. Until they do they are an ordinary
> client under the heritage agreement.
>
> Judith

>> From: David Clark
>> Sent: Wednesday, May 6, 2026 11:50 AM
>>
>> Great, about time! My list:
>>
>> 1. Map on the front page. I know, I know. But the June kickoff.
>> 2. Green / red light per crossing, GO or NO-GO, so I can answer Chris on
>>    the phone. Brian says it's half a day.
>> 3. All 22 crossings on one screen, full names, no scrolling.
>> 4. Keep it red for found, green for not found. Everybody's used to it.
>>
>> Chris's contractor wants to mobilize on whatever's clear in June, so
>> sooner is better.
>>
>> David

>>> From: Nicholas Moore
>>> Sent: Wednesday, May 6, 2026 9:20 AM
>>>
>>> Lab would like the whole trail for a result in one place. Bottles, runs,
>>> blanks, plate. I can live without trend charts.
>>>
>>> Nick
```

## RiffleBase\_export\_CGT-1804\_2026-05-06.xlsx

[Open the file](inputs/RiffleBase_export_CGT-1804_2026-05-06.xlsx) · Excel workbook, 63 KB

**Sheet: crossing**

| crossing\_id | crossing\_name | stream | milepost | county | huc10 | huc10\_name | lat | lon | targets\_requested | access\_note |
|---|---|---|---|---|---|---|---|---|---|---|
| X-01 | Buffalo Creek, CR 11/2 ford | Buffalo Creek | 4.12 | Clay | 0505000706 | Buffalo Creek | 38.4481 | -81.0517 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR |   |
| X-02 | Lilly Fork, gas well road | Lilly Fork | 6.87 | Clay | 0505000706 | Buffalo Creek | 38.4302 | -80.9975 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR | road out in April |
| X-03 | Robinson Fork | Robinson Fork | 8.05 | Clay | 0505000706 | Buffalo Creek | 38.4377 | -80.9712 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR | access refused until Mar 2026 |
| X-04 | Strange Creek, below church | Strange Creek | 11.6 | Clay | 0505000705 | Strange Creek-Elk River | 38.5588 | -80.8946 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR |   |
| X-05 | Elk River mainstem | Elk River | 12.94 | Braxton | 0505000705 | Strange Creek-Elk River | 38.5731 | -80.8713 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR |   |
| X-06 | Duck Creek | Duck Creek | 13.71 | Braxton | 0505000705 | Strange Creek-Elk River | 38.579 | -80.8522 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR | road out in April |
| X-07 | Big Run at the old tipple | Big Run | 15.26 | Braxton | 0505000705 | Strange Creek-Elk River | 38.5702 | -80.8301 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR |   |
| X-08 | Little Otter Creek | Little Otter Creek | 16.9 | Braxton | 0505000705 | Strange Creek-Elk River | 38.5645 | -80.8044 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR |   |
| X-09 | Birch River, CR 1 bridge | Birch River | 20.33 | Braxton | 0505000704 | Birch River | 38.5277 | -80.7719 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR |   |
| X-10 | Little Birch River | Little Birch River | 21.48 | Braxton | 0505000704 | Birch River | 38.5194 | -80.748 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR |   |
| X-11 | Anthony Creek | Anthony Creek | 23.02 | Nicholas | 0505000704 | Birch River | 38.491 | -80.7614 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR, BRTR |   |
| X-12 | Skyles Creek, upper | Skyles Creek | 24.77 | Nicholas | 0505000704 | Birch River | 38.4655 | -80.7702 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR, BRTR | not scheduled spring |
| X-13 | Powell Creek | Powell Creek | 25.91 | Nicholas | 0505000704 | Birch River | 38.4489 | -80.783 | DDAR, HELL, CLUB, RAYB, SNUF, RUST, ZEBR | access refused until Mar 2026 |
| X-14 | Muddlety Creek, Rt 19 pull-off | Muddlety Creek | 31.15 | Nicholas | 0505000508 | Muddlety Creek-Gauley River | 38.3712 | -80.8391 | CDAR, VDAR, HELL, BRTR, RUST |   |
| X-15 | McMillion Creek | McMillion Creek | 32.4 | Nicholas | 0505000508 | Muddlety Creek-Gauley River | 38.3526 | -80.8207 | CDAR, VDAR, HELL, BRTR, RUST | high water 13 Apr, skipped |
| X-16 | Gauley River, lower bar | Gauley River | 35.08 | Nicholas | 0505000508 | Muddlety Creek-Gauley River | 38.3003 | -80.8118 | CDAR, VDAR, HELL, BRTR, RUST |   |
| X-17 | Enoch Branch | Enoch Branch | 35.66 | Nicholas | 0505000508 | Muddlety Creek-Gauley River | 38.2931 | -80.8052 | CDAR, VDAR, HELL, BRTR, RUST |   |
| X-18 | Hominy Creek, CR 20/4 | Hominy Creek | 39.27 | Nicholas | 0505000507 | Hominy Creek | 38.2219 | -80.7546 | CDAR, VDAR, HELL, BRTR, RUST |   |
| X-19 | Grassy Creek | Grassy Creek | 41.03 | Nicholas | 0505000507 | Hominy Creek | 38.2017 | -80.7262 | CDAR, VDAR, HELL, BRTR, RUST |   |
| X-20 | Deer Creek, landowner gate | Deer Creek | 42.55 | Nicholas | 0505000507 | Hominy Creek | 38.1944 | -80.7011 | CDAR, VDAR, HELL, BRTR, RUST | gate code from landowner; no access fall 2025 |
| X-21 | Brushy Meadow Creek | Brushy Meadow Creek | 43.9 | Nicholas | 0505000507 | Hominy Creek | 38.1893 | -80.679 | CDAR, VDAR, HELL, BRTR, RUST | landowner withdrew access Feb 2026, renegotiating |
| X-22 | Cherry River, below Fenwick | Cherry River | 49.36 | Nicholas | 0505000505 | Cherry River | 38.2262 | -80.5871 | CDAR, VDAR, HELL, BRTR, RUST |   |

**Sheet: visit**

| visit\_id | crossing\_id | visit\_date | trip\_id | crew | time\_on\_site | water\_temp\_c | turbidity\_ntu | visit\_note |
|---|---|---|---|---|---|---|---|---|
| V-01-250915 | X-01 | 2025-09-15 | T-250915-A | P. Rice / seasonal | 09:20 | 21.6 | 7.5 |   |
| V-02-250915 | X-02 | 2025-09-15 | T-250915-A | P. Rice / seasonal | 11:05 | 18.4 | 7.3 |   |
| V-04-250915 | X-04 | 2025-09-15 | T-250915-B | W. Whitfield / seasonal | 08:05 | 17.6 | 4.9 |   |
| V-05-250915 | X-05 | 2025-09-15 | T-250915-B | W. Whitfield / seasonal | 10:20 | 18.4 | 8.3 |   |
| V-06-250916 | X-06 | 2025-09-16 | T-250916-A | P. Rice / seasonal | 08:20 | 19.9 | 34.2 | tea-colored, lot of leaf pack |
| V-07-250916 | X-07 | 2025-09-16 | T-250916-A | P. Rice / seasonal | 10:05 | 21.4 | 4.1 |   |
| V-08-250916 | X-08 | 2025-09-16 | T-250916-B | W. Whitfield / seasonal | 09:25 | 19.3 | 3.6 |   |
| V-09-250916 | X-09 | 2025-09-16 | T-250916-B | W. Whitfield / seasonal | 11:40 | 19.9 | 4.4 |   |
| V-14-250917 | X-14 | 2025-09-17 | T-250917-A | P. Rice / seasonal | 08:25 | 18.6 | 3.9 |   |
| V-15-250917 | X-15 | 2025-09-17 | T-250917-A | P. Rice / seasonal | 11:40 | 17.5 | 6.8 |   |
| V-10-250917 | X-10 | 2025-09-17 | T-250917-B | W. Whitfield / seasonal | 08:10 | 18.2 | 5.7 |   |
| V-11-250917 | X-11 | 2025-09-17 | T-250917-B | W. Whitfield / seasonal | 11:10 | 20.7 | 4.1 |   |
| V-12-250917 | X-12 | 2025-09-17 | T-250917-B | W. Whitfield / seasonal | 13:25 | 21.2 | 54.4 | silty, road work upstream |
| V-16-250918 | X-16 | 2025-09-18 | T-250918-A | P. Rice / seasonal | 09:25 | 19 | 4.8 |   |
| V-17-250918 | X-17 | 2025-09-18 | T-250918-A | P. Rice / seasonal | 11:25 | 18.2 | 6 |   |
| V-18-250918 | X-18 | 2025-09-18 | T-250918-B | W. Whitfield / seasonal | 09:25 | 20.6 | 2.2 |   |
| V-19-250918 | X-19 | 2025-09-18 | T-250918-B | W. Whitfield / seasonal | 11:05 | 21.5 | 8.3 | bottle A broke in cooler |
| V-21-250919 | X-21 | 2025-09-19 | T-250919-A | P. Rice / seasonal | 09:25 | 19.8 | 58.7 | high and brown |
| V-22-250919 | X-22 | 2025-09-19 | T-250919-A | P. Rice / seasonal | 10:10 | 21.2 | 5.8 |   |
| V-14-260413 | X-14 | 2026-04-13 | T-260413-A | P. Rice / seasonal | 09:10 | 12.1 | 6.4 |   |
| V-16-260413 | X-16 | 2026-04-13 | T-260413-A | P. Rice / seasonal | 11:10 | 9.5 | 4.1 | WW: ran into TU volunteers, want results |
| V-17-260413 | X-17 | 2026-04-13 | T-260413-B | W. Whitfield / seasonal | 08:25 | 12.3 | 5 |   |
| V-03-260414 | X-03 | 2026-04-14 | T-260414-A | P. Rice / seasonal | 08:20 | 10.8 | 3.9 |   |
| V-04-260414 | X-04 | 2026-04-14 | T-260414-A | P. Rice / seasonal | 10:05 | 9 | 3.9 |   |
| V-18-260414 | X-18 | 2026-04-14 | T-260414-B | W. Whitfield / seasonal | 09:05 | 10.8 | 2.3 | B and C went in second cooler |
| V-19-260414 | X-19 | 2026-04-14 | T-260414-B | W. Whitfield / seasonal | 10:25 | 8.8 | 6.7 |   |
| V-01-260415 | X-01 | 2026-04-15 | T-260415-A | P. Rice / seasonal | 08:10 | 12.4 | 7.7 |   |
| V-05-260415 | X-05 | 2026-04-15 | T-260415-A | P. Rice / seasonal | 11:40 | 8.7 | 7.2 |   |
| V-20-260415 | X-20 | 2026-04-15 | T-260415-B | W. Whitfield / seasonal | 09:05 | 10.3 | 6 |   |
| V-22-260415 | X-22 | 2026-04-15 | T-260415-B | W. Whitfield / seasonal | 10:20 | 11.3 | 7.3 |   |
| V-07-260416 | X-07 | 2026-04-16 | T-260416-A | P. Rice / seasonal | 08:40 | 12 | 2.5 |   |
| V-08-260416 | X-08 | 2026-04-16 | T-260416-A | P. Rice / seasonal | 10:25 | 9.5 | 2.6 |   |
| V-09-260416 | X-09 | 2026-04-16 | T-260416-A | P. Rice / seasonal | 12:10 | 8.8 | 6.8 |   |
| V-10-260416 | X-10 | 2026-04-16 | T-260416-B | W. Whitfield / seasonal | 09:40 | 12.7 | 3.3 |   |
| V-11-260416 | X-11 | 2026-04-16 | T-260416-B | W. Whitfield / seasonal | 10:40 | 8.7 | 4.4 |   |
| V-13-260417 | X-13 | 2026-04-17 | T-260417-A | P. Rice / seasonal | 09:50 | 10 | 2.2 |   |

**Sheet: sample**

| sample\_id | visit\_id | trip\_id | sample\_type | bottle | volume\_l | extraction\_batch | extraction\_date | qc\_flag | lab\_note |
|---|---|---|---|---|---|---|---|---|---|
| 1804-X01-250915-A | V-01-250915 | T-250915-A | WATER | A | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X01-250915-B | V-01-250915 | T-250915-A | WATER | B | 1 | EX-2509-01 | 2025-09-23 | FAIL |   |
| 1804-X01-250915-C | V-01-250915 | T-250915-A | WATER | C | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X02-250915-A | V-02-250915 | T-250915-A | WATER | A | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X02-250915-B | V-02-250915 | T-250915-A | WATER | B | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X02-250915-C | V-02-250915 | T-250915-A | WATER | C | 0.95 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-FB-250915-A |   | T-250915-A | FIELD\_BLANK |   | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X04-250915-A | V-04-250915 | T-250915-B | WATER | A | 0.9 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X04-250915-B | V-04-250915 | T-250915-B | WATER | B | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X04-250915-C | V-04-250915 | T-250915-B | WATER | C | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X05-250915-A | V-05-250915 | T-250915-B | WATER | A | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X05-250915-B | V-05-250915 | T-250915-B | WATER | B | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X05-250915-C | V-05-250915 | T-250915-B | WATER | C | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-FB-250915-B |   | T-250915-B | FIELD\_BLANK |   | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X06-250916-A | V-06-250916 | T-250916-A | WATER | A | 1 | EX-2509-01 | 2025-09-23 | FAIL |   |
| 1804-X06-250916-B | V-06-250916 | T-250916-A | WATER | B | 0.8 | EX-2509-01 | 2025-09-23 | FAIL |   |
| 1804-X06-250916-C | V-06-250916 | T-250916-A | WATER | C | 0.95 | EX-2509-01 | 2025-09-23 | FAIL |   |
| 1804-X07-250916-A | V-07-250916 | T-250916-A | WATER | A | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X07-250916-B | V-07-250916 | T-250916-A | WATER | B | 0.7 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X07-250916-C | V-07-250916 | T-250916-A | WATER | C | 0.9 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-FB-250916-A |   | T-250916-A | FIELD\_BLANK |   | 1 | EX-2509-01 | 2025-09-23 | PASS |   |
| 1804-X08-250916-A | V-08-250916 | T-250916-B | WATER | A | 1 | EX-2509-02 | 2025-09-24 | PASS |   |
| 1804-X08-250916-B | V-08-250916 | T-250916-B | WATER | B | 1 | EX-2509-02 | 2025-09-24 | PASS |   |
| 1804-X08-250916-C | V-08-250916 | T-250916-B | WATER | C | 1 | EX-2509-02 | 2025-09-24 | PASS |   |
| 1804-X09-250916-A | V-09-250916 | T-250916-B | WATER | A | 0.85 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-X09-250916-B | V-09-250916 | T-250916-B | WATER | B | 0.9 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-X09-250916-C | V-09-250916 | T-250916-B | WATER | C | 1 | EX-2509-02 | 2025-09-24 | PASS |   |
| 1804-FB-250916-B |   | T-250916-B | FIELD\_BLANK |   | 1 | EX-2509-02 | 2025-09-24 | PASS |   |
| 1804-X14-250917-A | V-14-250917 | T-250917-A | WATER | A | 1 | EX-2509-02 | 2025-09-24 | PASS |   |
| 1804-X14-250917-B | V-14-250917 | T-250917-A | WATER | B | 1 | EX-2509-02 | 2025-09-24 | PASS |   |
| 1804-X14-250917-C | V-14-250917 | T-250917-A | WATER | C | 1 | EX-2509-02 | 2025-09-24 | PASS |   |
| 1804-X15-250917-A | V-15-250917 | T-250917-A | WATER | A | 0.75 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X15-250917-B | V-15-250917 | T-250917-A | WATER | B | 1 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X15-250917-C | V-15-250917 | T-250917-A | WATER | C | 0.7 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-FB-250917-A |   | T-250917-A | FIELD\_BLANK |   | 1 | EX-2509-02 | 2025-09-24 | PASS |   |
| 1804-X10-250917-A | V-10-250917 | T-250917-B | WATER | A | 0.7 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-X10-250917-B | V-10-250917 | T-250917-B | WATER | B | 1 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-X10-250917-C | V-10-250917 | T-250917-B | WATER | C | 1 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-X11-250917-A | V-11-250917 | T-250917-B | WATER | A | 1 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-X11-250917-B | V-11-250917 | T-250917-B | WATER | B | 1 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-X11-250917-C | V-11-250917 | T-250917-B | WATER | C | 0.8 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-X12-250917-A | V-12-250917 | T-250917-B | WATER | A | 0.8 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-X12-250917-B | V-12-250917 | T-250917-B | WATER | B | 0.35 | EX-2509-02 | 2025-09-24 | FAIL | filter clogged, gave up at 350 mL |
| 1804-X12-250917-C | V-12-250917 | T-250917-B | WATER | C | 0.75 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-FB-250917-B |   | T-250917-B | FIELD\_BLANK |   | 1 | EX-2509-02 | 2025-09-24 | FAIL |   |
| 1804-X16-250918-A | V-16-250918 | T-250918-A | WATER | A | 0.75 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X16-250918-B | V-16-250918 | T-250918-A | WATER | B | 1 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X16-250918-C | V-16-250918 | T-250918-A | WATER | C | 0.95 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X17-250918-A | V-17-250918 | T-250918-A | WATER | A | 0.75 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X17-250918-B | V-17-250918 | T-250918-A | WATER | B | 1 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X17-250918-C | V-17-250918 | T-250918-A | WATER | C | 0.7 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-FB-250918-A |   | T-250918-A | FIELD\_BLANK |   | 1 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X18-250918-A | V-18-250918 | T-250918-B | WATER | A | 1 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X18-250918-B | V-18-250918 | T-250918-B | WATER | B | 0.95 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X18-250918-C | V-18-250918 | T-250918-B | WATER | C | 1 | EX-2509-03 | 2025-09-26 | FAIL |   |
| 1804-X19-250918-A | V-19-250918 | T-250918-B | WATER | A |   |   |   | FAIL | BROKEN IN TRANSIT - not extracted |
| 1804-X19-250918-B | V-19-250918 | T-250918-B | WATER | B | 1 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-X19-250918-C | V-19-250918 | T-250918-B | WATER | C | 1 | EX-2509-03 | 2025-09-26 | PASS |   |
| 1804-FB-250918-B |   | T-250918-B | FIELD\_BLANK |   | 1 | EX-2509-03 | 2025-09-26 | PASS |   |

… (73 more rows in the original file)

**Sheet: qpcr\_result**

| result\_id | sample\_id | assay\_id | plate\_id | run\_reason | dilution | wells | wells\_pos | mean\_copies\_rxn | mean\_cq\_pos | ipc\_cq | run\_status | analyst\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 70411 | 1804-FB-250915-A | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 27.96 | COMPLETE |   |
| 70412 | 1804-FB-250915-B | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 27.97 | COMPLETE |   |
| 70413 | 1804-FB-250916-A | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 27.93 | COMPLETE |   |
| 70414 | 1804-X01-250915-A | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.47 | COMPLETE |   |
| 70415 | 1804-X01-250915-B | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 32.49 | COMPLETE |   |
| 70416 | 1804-X01-250915-C | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.21 | COMPLETE |   |
| 70417 | 1804-X02-250915-A | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 27.85 | COMPLETE |   |
| 70418 | 1804-X02-250915-B | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.57 | COMPLETE |   |
| 70419 | 1804-X02-250915-C | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 27.98 | COMPLETE |   |
| 70420 | 1804-X04-250915-A | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 27.91 | COMPLETE |   |
| 70421 | 1804-X04-250915-B | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.64 | COMPLETE |   |
| 70422 | 1804-X04-250915-C | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.04 | COMPLETE |   |
| 70423 | 1804-X05-250915-A | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.82 | COMPLETE |   |
| 70424 | 1804-X05-250915-B | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 29.03 | COMPLETE |   |
| 70425 | 1804-X05-250915-C | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.28 | COMPLETE |   |
| 70426 | 1804-X06-250916-A | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 31.02 | COMPLETE |   |
| 70427 | 1804-X06-250916-B | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 31.42 | COMPLETE |   |
| 70428 | 1804-X06-250916-C | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 32.84 | COMPLETE |   |
| 70429 | 1804-X07-250916-A | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.38 | COMPLETE |   |
| 70430 | 1804-X07-250916-B | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.64 | COMPLETE |   |
| 70431 | 1804-X07-250916-C | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.07 | COMPLETE |   |
| 70432 | EX-2509-01-EB | HELL-v2 | Q250926-002 | INITIAL | 1 | 8 | 0 | 0 |   | 28.14 | COMPLETE |   |
| 70433 | 1804-FB-250915-A | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.05 | COMPLETE |   |
| 70434 | 1804-FB-250915-B | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.26 | COMPLETE |   |
| 70435 | 1804-FB-250916-A | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.32 | COMPLETE |   |
| 70436 | 1804-X01-250915-A | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.59 | COMPLETE |   |
| 70437 | 1804-X01-250915-B | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 32.16 | COMPLETE |   |
| 70438 | 1804-X01-250915-C | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 29.05 | COMPLETE |   |
| 70439 | 1804-X02-250915-A | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 29.23 | COMPLETE |   |
| 70440 | 1804-X02-250915-B | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.14 | COMPLETE |   |
| 70441 | 1804-X02-250915-C | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.87 | COMPLETE |   |
| 70442 | 1804-X04-250915-A | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 27.97 | COMPLETE |   |
| 70443 | 1804-X04-250915-B | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 1 | 0.6 | 35.47 | 28.23 | COMPLETE |   |
| 70444 | 1804-X04-250915-C | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.92 | COMPLETE |   |
| 70445 | 1804-X05-250915-A | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 6 | 16.2 | 33.26 | 28.29 | COMPLETE |   |
| 70446 | 1804-X05-250915-B | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.63 | COMPLETE |   |
| 70447 | 1804-X05-250915-C | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 5 | 12.8 | 33.11 | 27.99 | COMPLETE |   |
| 70448 | 1804-X06-250916-A | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 4 | 6.3 | 33.89 | 31.09 | COMPLETE |   |
| 70449 | 1804-X06-250916-B | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 31.86 | COMPLETE |   |
| 70450 | 1804-X06-250916-C | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 33.68 | COMPLETE |   |
| 70451 | 1804-X07-250916-A | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 29.08 | COMPLETE |   |
| 70452 | 1804-X07-250916-B | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.79 | COMPLETE |   |
| 70453 | 1804-X07-250916-C | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.34 | COMPLETE |   |
| 70454 | EX-2509-01-EB | CLUB-v1 | Q250926-003 | INITIAL | 1 | 8 | 0 | 0 |   | 28.1 | COMPLETE |   |
| 70455 | 1804-FB-250915-A | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 27.67 | COMPLETE |   |
| 70456 | 1804-FB-250915-B | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 27.65 | COMPLETE |   |
| 70457 | 1804-FB-250916-A | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 28.11 | COMPLETE |   |
| 70458 | 1804-X01-250915-A | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 28.14 | COMPLETE |   |
| 70459 | 1804-X01-250915-B | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 31.81 | COMPLETE |   |
| 70460 | 1804-X01-250915-C | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 28.18 | COMPLETE |   |
| 70461 | 1804-X02-250915-A | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 27.96 | COMPLETE |   |
| 70462 | 1804-X02-250915-B | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 28.64 | COMPLETE |   |
| 70463 | 1804-X02-250915-C | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 28.53 | COMPLETE |   |
| 70464 | 1804-X04-250915-A | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 27.33 | COMPLETE |   |
| 70465 | 1804-X04-250915-B | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 27.68 | COMPLETE |   |
| 70466 | 1804-X04-250915-C | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 28.21 | COMPLETE |   |
| 70467 | 1804-X05-250915-A | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 27.48 | COMPLETE |   |
| 70468 | 1804-X05-250915-B | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 5 | 11.4 | 33.54 | 27.41 | COMPLETE |   |
| 70469 | 1804-X05-250915-C | SNUF-v1 | Q250926-005 | INITIAL | 1 | 8 | 0 | 0 |   | 27.52 | COMPLETE |   |

… (820 more rows in the original file)

**Sheet: plate**

| plate\_id | run\_date | assay\_id | instrument | std\_slope | std\_r2 | efficiency\_pct | ntc\_wells | ntc\_wells\_pos | ntc\_ipc\_cq\_mean | status |
|---|---|---|---|---|---|---|---|---|---|---|
| Q250926-002 | 2025-09-26 | HELL-v2 | QS7-1 | -3.393 | 0.9931 | 97.1 | 8 | 0 | 28.04 | COMPLETE |
| Q250926-003 | 2025-09-26 | CLUB-v1 | QS7-2 | -3.344 | 0.9948 | 99.1 | 8 | 0 | 28.23 | COMPLETE |
| Q250926-005 | 2025-09-26 | SNUF-v1 | QS7-1 | -3.448 | 0.9944 | 95 | 8 | 0 | 27.72 | COMPLETE |
| Q250927-004 | 2025-09-27 | RAYB-v1 | QS7-1 | -3.295 | 0.9977 | 101.1 | 8 | 0 | 28.45 | COMPLETE |
| Q250927-006 | 2025-09-27 | RUST-v1 | QS7-1 | -3.298 | 0.9944 | 101 | 8 | 0 | 27.86 | COMPLETE |
| Q250927-018 | 2025-09-27 | HELL-v2 | QS7-1 | -3.357 | 0.996 | 98.5 | 8 | 0 | 28.46 | COMPLETE |
| Q250927-019 | 2025-09-27 | CLUB-v1 | QS7-2 | -3.309 | 0.9917 | 100.6 | 8 | 0 | 28.05 | COMPLETE |
| Q250927-021 | 2025-09-27 | SNUF-v1 | QS7-1 | -3.419 | 0.9959 | 96.1 | 8 | 0 | 28.19 | COMPLETE |
| Q250928-001 | 2025-09-28 | DDAR-v1 | QS7-1 | -3.385 | 0.9951 | 97.5 | 8 | 0 | 28.01 | COMPLETE |
| Q250928-020 | 2025-09-28 | RAYB-v1 | QS7-1 | -3.431 | 0.9926 | 95.7 | 8 | 0 | 27.61 | COMPLETE |
| Q250928-023 | 2025-09-28 | RUST-v1 | QS7-1 | -3.337 | 0.9957 | 99.4 | 8 | 0 | 27.78 | COMPLETE |
| Q250928-025 | 2025-09-28 | CDAR-v1 | QS7-2 | -3.329 | 0.9971 | 99.7 | 8 | 0 | 28.49 | COMPLETE |
| Q250929-007 | 2025-09-29 | ZEBR-v1 | QS7-2 | -3.4 | 0.9957 | 96.8 | 8 | 0 | 28.38 | COMPLETE |
| Q250929-017 | 2025-09-29 | DDAR-v1 | QS7-1 | -3.4 | 0.9945 | 96.8 | 8 | 0 | 28.46 | COMPLETE |
| Q250929-026 | 2025-09-29 | VDAR-v1 | QS7-2 | -3.447 | 0.9932 | 95 | 8 | 0 | 27.63 | COMPLETE |
| Q250929-027 | 2025-09-29 | BRTR-v1 | QS7-1 | -3.435 | 0.9986 | 95.5 | 8 | 0 | 27.62 | COMPLETE |
| Q250929-030 | 2025-09-29 | HELL-v2 | QS7-1 | -3.381 | 0.9944 | 97.6 | 8 | 0 | 27.68 | COMPLETE |
| Q250930-024 | 2025-09-30 | ZEBR-v1 | QS7-1 | -3.4 | 0.9957 | 96.9 | 8 | 0 | 28.32 | COMPLETE |
| Q250930-028 | 2025-09-30 | CDAR-v1 | QS7-1 | -3.37 | 0.993 | 98 | 8 | 0 | 27.81 | COMPLETE |
| Q250930-032 | 2025-09-30 | RUST-v1 | QS7-1 | -3.43 | 0.9928 | 95.7 | 8 | 0 | 27.83 | COMPLETE |
| Q251001-029 | 2025-10-01 | VDAR-v1 | QS7-1 | -3.446 | 0.9948 | 95.1 | 8 | 0 | 27.69 | COMPLETE |
| Q251001-031 | 2025-10-01 | BRTR-v1 | QS7-1 | -3.295 | 0.9985 | 101.1 | 8 | 0 | 28.32 | COMPLETE |
| Q251007-011 | 2025-10-07 | HELL-v2 | QS7-1 | -3.292 | 0.9942 | 101.3 | 8 | 0 | 28.49 | COMPLETE |
| Q251007-012 | 2025-10-07 | RAYB-v1 | QS7-1 | -3.396 | 0.9943 | 97 | 8 | 0 | 27.82 | COMPLETE |
| Q251007-013 | 2025-10-07 | SNUF-v1 | QS7-1 | -3.407 | 0.9933 | 96.6 | 8 | 0 | 27.84 | COMPLETE |
| Q251007-016 | 2025-10-07 | CLUB-v1 | QS7-2 | -3.414 | 0.9915 | 96.3 | 8 | 0 | 28.11 | COMPLETE |
| Q251008-010 | 2025-10-08 | DDAR-v1 | QS7-1 | -3.443 | 0.9923 | 95.2 | 8 | 0 | 28.26 | COMPLETE |
| Q251008-014 | 2025-10-08 | RUST-v1 | QS7-2 | -3.378 | 0.9961 | 97.7 | 8 | 0 | 28.23 | COMPLETE |
| Q251009-008 | 2025-10-09 | CLUB-v1 | QS7-1 | -3.348 | 0.9985 | 98.9 | 8 | 0 | 27.74 | COMPLETE |
| Q251009-015 | 2025-10-09 | ZEBR-v1 | QS7-1 | -3.319 | 0.9938 | 100.1 | 8 | 0 | 27.76 | COMPLETE |
| Q251009-022 | 2025-10-09 | SNUF-v1 | QS7-1 | -3.379 | 0.9965 | 97.7 | 8 | 0 | 28.37 | COMPLETE |
| Q260211-009 | 2026-02-11 | RAYB-v2 | QS7-2 | -3.318 | 0.994 | 100.2 | 8 | 0 | 27.72 | COMPLETE |
| Q260423-035 | 2026-04-23 | HELL-v2 | QS7-1 | -3.402 | 0.9947 | 96.8 | 8 | 0 | 27.88 | COMPLETE |
| Q260423-045 | 2026-04-23 | CLUB-v1 | QS7-1 | -3.384 | 0.9959 | 97.5 | 8 | 0 | 28.37 | COMPLETE |
| Q260423-047 | 2026-04-23 | SNUF-v1 | QS7-1 | -3.344 | 0.9937 | 99.1 | 8 | 0 | 27.63 | COMPLETE |
| Q260424-033 | 2026-04-24 | CDAR-v1 | QS7-1 | -3.313 | 0.9947 | 100.4 | 8 | 0 | 27.86 | COMPLETE |
| Q260424-037 | 2026-04-24 | RUST-v1 | QS7-2 | -3.321 | 0.9954 | 100 | 8 | 0 | 27.83 | COMPLETE |
| Q260424-041 | 2026-04-24 | HELL-v2 | QS7-1 | -3.306 | 0.993 | 100.7 | 8 | 0 | 28.34 | COMPLETE |
| Q260424-046 | 2026-04-24 | RAYB-v2 | QS7-2 | -3.404 | 0.9956 | 96.7 | 8 | 0 | 28.1 | COMPLETE |
| Q260424-050 | 2026-04-24 | CLUB-v1 | QS7-1 | -3.427 | 0.9927 | 95.8 | 8 | 0 | 28.46 | COMPLETE |
| Q260424-052 | 2026-04-24 | SNUF-v1 | QS7-1 | -3.343 | 0.9986 | 99.1 | 8 | 0 | 27.99 | COMPLETE |
| Q260425-034 | 2026-04-25 | VDAR-v1 | QS7-2 | -3.35 | 0.9969 | 98.8 | 8 | 0 | 27.86 | COMPLETE |
| Q260425-036 | 2026-04-25 | BRTR-v1 | QS7-2 | -3.296 | 0.9969 | 101.1 | 8 | 1 | 27.96 | COMPLETE |
| Q260425-039 | 2026-04-25 | CDAR-v1 | QS7-1 | -3.299 | 0.9988 | 101 | 8 | 0 | 27.66 | COMPLETE |
| Q260425-043 | 2026-04-25 | RUST-v1 | QS7-1 | -3.311 | 0.9974 | 100.4 | 8 | 0 | 28.38 | COMPLETE |
| Q260425-044 | 2026-04-25 | DDAR-v1 | QS7-2 | -3.317 | 0.9937 | 100.2 | 8 | 0 | 28.06 | COMPLETE |
| Q260425-051 | 2026-04-25 | RAYB-v2 | QS7-1 | -3.407 | 0.9953 | 96.5 | 8 | 0 | 27.76 | COMPLETE |
| Q260426-040 | 2026-04-26 | VDAR-v1 | QS7-1 | -3.401 | 0.9949 | 96.8 | 8 | 0 | 27.61 | COMPLETE |
| Q260426-042 | 2026-04-26 | BRTR-v1 | QS7-1 | -3.441 | 0.9967 | 95.3 | 8 | 0 | 28.43 | COMPLETE |
| Q260426-048 | 2026-04-26 | ZEBR-v1 | QS7-1 | -3.409 | 0.9951 | 96.5 | 8 | 0 | 28.22 | COMPLETE |
| Q260426-049 | 2026-04-26 | DDAR-v1 | QS7-1 | -3.382 | 0.994 | 97.6 | 8 | 0 | 27.71 | COMPLETE |
| Q260426-061 | 2026-04-26 | HELL-v2 | QS7-2 | -3.303 | 0.9989 | 100.8 | 8 | 0 | 28.14 | COMPLETE |
| Q260426-065 | 2026-04-26 | CLUB-v1 | QS7-2 | -3.391 | 0.9912 | 97.2 | 8 | 0 | 27.73 | COMPLETE |
| Q260426-067 | 2026-04-26 | SNUF-v1 | QS7-1 | -3.327 | 0.9969 | 99.8 | 8 | 0 | 28.35 | COMPLETE |
| Q260427-053 | 2026-04-27 | ZEBR-v1 | QS7-1 | -3.397 | 0.9962 | 97 | 8 | 0 | 27.81 | COMPLETE |
| Q260427-059 | 2026-04-27 | CDAR-v1 | QS7-2 | -3.306 | 0.9947 | 100.7 | 8 | 0 | 27.62 | COMPLETE |
| Q260427-063 | 2026-04-27 | RUST-v1 | QS7-1 | -3.364 | 0.9928 | 98.3 | 8 | 0 | 28.02 | COMPLETE |
| Q260427-066 | 2026-04-27 | RAYB-v2 | QS7-2 | -3.328 | 0.9935 | 99.8 | 8 | 0 | 28.15 | COMPLETE |
| Q260428-060 | 2026-04-28 | VDAR-v1 | QS7-1 | -3.422 | 0.9946 | 96 | 8 | 0 | 27.83 | COMPLETE |

… (9 more rows in the original file)

**Sheet: field\_notes**

| table | field | what it is |
|---|---|---|
| crossing | huc10 / huc10\_name | 10-digit watershed the crossing sits in |
| crossing | targets\_requested | targets on the work order for that crossing. Anything else was never run there |
| visit | trip\_id | one crew, one day. One field blank per trip |
| sample | bottle | A, B, C per visit. Blanks have none |
| sample | volume\_l | litres actually pulled through the filter |
| sample | qc\_flag | set by the nightly job: FAIL if any QC criterion failed on any target for that bottle, its trip blank, its extraction blank or any plate it was on. Drives the grey INVALID on the crossing page. Same flag feeds the grid |
| qpcr\_result | assay\_id | target code + assay version, see assay register |
| qpcr\_result | run\_reason | INITIAL, DILUTION (inhibited extract), LOW-REPEAT (same extract, 8 more wells), NTC-REPEAT (new plate), V2-RETEST (stored extract, new assay) |
| qpcr\_result | dilution | 1 = neat, 5 = extract diluted 1:5 before loading |
| qpcr\_result | wells / wells\_pos | wells run / wells that amplified. Empty wells\_pos = plate has not run |
| qpcr\_result | mean\_copies\_rxn | copies per reaction as read off the plate, mean of all 8 wells, wells that did not amplify counted as 0. Not corrected for dilution, volume or anything else |
| qpcr\_result | mean\_cq\_pos | mean Cq of the wells that amplified |
| qpcr\_result | ipc\_cq | mean Cq of the internal positive control in that sample's wells |
| plate | ntc\_wells\_pos | no-template control wells that amplified |
| plate | ntc\_ipc\_cq\_mean | IPC Cq in the no-template wells; the reference for inhibition |
| (screen) | grid cell today | latest visit only. NEG if no amplified wells in the PASS bottles (nothing found = 0), POS if any, INV if every bottle is FAIL |

## RiffleBase\_tickets\_2025-10\_to\_2026-05.csv

[Open the file](inputs/RiffleBase_tickets_2025-10_to_2026-05.csv) · CSV table, 4 KB

| ticket | opened | user | role | area | text | status |
|---|---|---|---|---|---|---|
| RB-612 | 2025-10-02 | Whitfield | biologist | grid | Grid only shows the last visit. We had hellbender at two Meadow River crossings in Sept and now they say NEG because someone went back in October for trout | open |
| RB-614 | 2025-10-06 | temp03 | field | login | Locked out again | closed |
| RB-616 | 2025-10-09 | Thibodeaux | permits | export | Export of job with 30+ crossings times out | closed |
| RB-618 | 2025-10-14 | Clark | PM | grid | Can we get a map | open |
| RB-624 | 2025-10-15 | Moore | lab | plate | Plate tab sorts run date as text | closed |
| RB-626 | 2025-10-20 | Clark | PM | grid | Map of crossings on front page please | duplicate |
| RB-628 | 2025-10-27 | Rice | field | crossing | Back button logs me out on tablet | closed |
| RB-630 | 2025-11-03 | Petrov | QA | crossing | A failed bottle still shows its number in small grey type under INVALID. Please remove | open |
| RB-636 | 2025-11-05 | Moore | lab | assay | RAYB-v1 picks up rainbow mussel. Need a way to mark old v1 positives on screen. Re-testing what we can in Feb | open |
| RB-638 | 2025-11-12 | Clark | PM | grid | Map. Other firms have one | duplicate |
| RB-640 | 2025-11-18 | Whitfield | biologist | crossing | Copies column has no units | open |
| RB-642 | 2025-11-19 | Thibodeaux | permits | export | Export has no column that says why something is INV | open |
| RB-648 | 2025-12-01 | temp07 | field | login | New tablet needs certificate | closed |
| RB-650 | 2025-12-04 | Rice | field | grid | Cells too small for gloves, also cold | open |
| RB-652 | 2025-12-10 | Thibodeaux | permits | print | Print to PDF cuts off last three columns on letter paper | open |
| RB-654 | 2025-12-11 | Thibodeaux | permits | print | Same print, colors go to two identical greys on the office copier | open |
| RB-660 | 2026-01-07 | Clark | PM | grid | Map (see above) | duplicate |
| RB-662 | 2026-01-08 | Marquez | lab | reports | Please pin assay version on anything that leaves the building, see SOP rev 6 | open |
| RB-664 | 2026-01-15 | Moore | lab | plate | Standard curve plot would be nice on plate tab | open |
| RB-666 | 2026-01-16 | Petrov | QA | client | Client login: Schedule A of agreement 2024-031 was revised yesterday, please check our list against it. (Brian: rayed bean was under its old name, fixed) | closed |
| RB-672 | 2026-01-21 | Whitfield | biologist | grid | Why does the grid say NEG for snuffbox on a Gauley job? There are none above the falls and we did not run it | open |
| RB-674 | 2026-01-26 | Petrov | QA | client | Form C for Cutlip sent to their counsel | open |
| RB-676 | 2026-02-03 | Moore | lab | sample | Scanner adds a space to bottle labels | closed |
| RB-678 | 2026-02-12 | Moore | lab | assay | v2 re-test plate for rayed bean done for X-05 and X-07 bottles. X-02 extract is on the list, not found yet | open |
| RB-684 | 2026-02-19 | Petrov | QA | reports | Near miss NM-26-03. Draft BA said snuffbox absent, three bottles inhibited. Source was the Excel export | open |
| RB-686 | 2026-02-20 | Thibodeaux | permits | export | Following NM-26-03: can the export say in words what the result is | open |
| RB-688 | 2026-02-24 | Clark | PM | grid | Simple go / no-go light per crossing for client calls | open |
| RB-690 | 2026-03-02 | temp03 | field | login | Locked out | closed |
| RB-696 | 2026-03-04 | Rice | field | crossing | Show sampling windows somewhere a human can see them | open |
| RB-698 | 2026-03-11 | Moore | lab | email | Email me when a plate finishes | open |
| RB-700 | 2026-03-12 | Whitfield | biologist | trend | Line chart by year for a crossing | open |
| RB-702 | 2026-03-19 | Clark | PM | grid | Want all crossings on one screen without scrolling | open |
| RB-708 | 2026-03-30 | Rice | field | offline | Screen goes blank with no signal. Took a photo of it in the truck instead | open |
| RB-710 | 2026-04-01 | Clark | PM | map | Map status? | duplicate |
| RB-712 | 2026-04-08 | Thibodeaux | permits | grid | Save my filters | open |
| RB-714 | 2026-04-13 | Moore | lab | sample | Trip 260414-B came in two coolers. X-18 A went into batch EX-2604-01, B and C into 02 | closed |
| RB-720 | 2026-04-22 | Moore | lab | queue | Diamond darter plate for batch EX-2604-03 bumped, instrument down. Grid shows those crossings as NEG already, that will confuse people | open |
| RB-722 | 2026-04-27 | Petrov | QA | blank | Extraction blank EX-2604-02 amplified for candy darter, 3 of 8 wells. NCR-26-011 opened | open |
| RB-724 | 2026-04-28 | Moore | lab | blank | Brook trout NTC hit on the EX-2604-01 plate. X-16 A and C re-run tomorrow, X-14 A to follow | open |
| RB-726 | 2026-04-30 | Petrov | QA | client | Cutlip counsel still has Form C, no date | open |
| RB-732 | 2026-05-04 | Moore | lab | queue | Diamond darter plate rescheduled for Fri 8 May | open |
| RB-734 | 2026-05-05 | Clark | PM | grid | Map for the June kickoff? | duplicate |

## SOP-MOL-014\_rev6\_eDNA\_qPCR\_QA\_and\_reporting.pdf

[Open the file](inputs/SOP-MOL-014_rev6_eDNA_qPCR_QA_and_reporting.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
SOP-MOL-014 rev 6  |  effective 2 Feb 2026  |  uncontrolled when printed
Page 1
SOP-MOL-014   Stream eDNA by qPCR: quality checks and reporting
Marrowbone Ecological Consultants, Inc., Molecular Laboratory, Charleston, WV
Revision 6, effective 2 February 2026. Owner: N. Moore. QA approval: J. Petrov.
Replaces revision 5 (March 2024). Applies to all open projects, including samples collected before the effective date.
1. Scope
Single-species qPCR on stream water filtered in the field. Covers everything from bottle receipt to the result that leaves
the building. Metabarcoding is in SOP-MOL-021. Assay design and validation are in SOP-MOL-009 and the assay
register.
2. Terms
Bottle: one filtered water sample. Visit: one crossing on one day, three bottles. Trip: one crew on one day, one or
more visits. Target: the species an assay is for. Run: one bottle, one assay, eight wells. IPC: internal positive control,
a synthetic template spiked at a fixed amount into every well. NTC: no-template control.
3. Field collection
3.1 Three 1 L grab samples per visit, taken across the riffle head, each filtered through its own 1.5 µm glass fiber filter.
Record the volume that actually went through.
3.2 When a filter clogs, stop and record the volume. A bottle under 0.5 L does not give the method its stated sensitivity.
3.3 One field blank per trip: 1 L of distilled water carried in the truck, opened at the first crossing and filtered with the
same gear.
4. Extraction and set-up
4.1 Cut each filter in half. Extract one half. Fold the other half into a labelled tube and store at -80 °C. Stored halves
may be extracted later and keep their original bottle number.
4.2 Elute in 100 µL. Load 4 µL of eluate per well.
4.3 One extraction blank per batch, carried through extraction and then run on every assay the batch is run on.
4.4 Eight wells per bottle per assay. Eight NTC wells and a five-point standard curve per plate. Accept the plate if the
slope is between -3.1 and -3.6 and R² is 0.985 or better.
5. What counts as a detection, and what counts as a non-detect
5.1 Detection, bottle. Three or more of eight wells amplify, and the bottle is not tied to a contaminated control for that
assay (section 7).
5.2 Low-level signal, bottle. One or two of eight wells amplify. Run eight more wells from the same extract. If three or
more of the sixteen amplify, it is a detection. If not, it is an unconfirmed signal. It stays open until QA closes it in writing.
A later non-detect at the same crossing does not close it.
5.3 Valid non-detect, bottle. None of the wells amplify, the IPC passes (section 6) and the bottle meets 3.2.
5.4 Visit. One bottle with a detection makes the visit a detection. A visit is a non-detect only when all three bottles are
valid non-detects and the visit fell inside the target's sampling window (section 8). The design power in the study plan
assumes three bottles.
5.5 Crossing. A detection on any visit stands for the life of the project. With no detection and no open signal, one
non-detect visit is enough to report the crossing as a non-detect.
6. Inhibition
6.1 Compare the bottle's IPC Cq with the mean IPC Cq of the NTC wells on the same plate. A delay of 2.0 cycles or
more is inhibition.

--- page 2 of 2 ---
SOP-MOL-014 rev 6  |  effective 2 Feb 2026  |  uncontrolled when printed
Page 2
6.2 Dilute the extract 1:5 and run again. A run that passes takes the place of the run it repeats. If the diluted run is still
inhibited, the bottle cannot give a non-detect.
6.3 Leaf tannins, coal fines and road silt are the usual causes here. Expect it after rain and at leaf fall.
7. Contaminated controls
7.1 Any amplification in a field blank, an extraction blank or an NTC is contamination for that assay.
Control
Tied to
What puts it right
Field blank
Every bottle on the trip
Re-collect. A clean visit inside the window takes the place of
the affected one
Extraction blank
Every bottle in the extraction batch
Extract the stored half-filters in a new batch, or re-collect as
above
NTC
Every bottle on the plate
Run the extracts again on a new plate. The new run takes
the place of the old
7.2 A positive tied to a contaminated control is not reportable as a detection. It stays open until put right. Tell QA the
same day.
8. Sampling windows
Outside these dates the animals shed too little DNA, or are not where we sample, for an empty result to mean much.
Dates are inclusive.
Target
Window
Candy darter, variegate darter, diamond darter
15 March to 30 June
Eastern hellbender
15 August to 15 October
Clubshell, rayed bean, snuffbox
15 April to 15 October
Brook trout
All year
Rusty crayfish
1 April to 31 October
Zebra mussel
1 June to 15 October
9. Amounts
9.1 Amounts that leave the lab are copies per litre of stream water. The database stores copies per reaction.
9.2 LOD and LOQ for each assay version are in the assay register, in copies per reaction.
9.3 Amounts are for comparing places and dates on the same assay. They are not animal counts.
10. Records
Plate files are kept ten years. Corrections are made by a new run, never by editing a result. Anything leaving the lab
shows the assay version and the date of the data.
Revision history
Rev
Date
Change
4
Nov 2022
IPC added to every well
5
Mar 2024
Low-level rule (5.2) added
6
2 Feb 2026
Half-filter storage, visit rule needs three bottles, windows moved here from the study plans
```

## Usability\_sessions\_Mar-Apr\_2026.docx

[Open the file](inputs/Usability_sessions_Mar-Apr_2026.docx) · Word document, 38 KB

#### RiffleBase usability sessions, March and April 2026

Six people, about 40 minutes each, sitting with them while they did real work on real jobs. Notes typed up the same day. Times are from the screen recording.

##### 1. Walter Whitfield, senior aquatic biologist. 18 March, office laptop

Task: which of the Elk side crossings have mussels on them. 6 min 40 s. Got two right, missed one.

Walter is red-green color-blind ("the common kind"). On the grid POS and NEG are the same brown to him and he reads the letters. Says the field sheet his crew prints is worse because the letters are tiny.

For him a detection is good news. "Why is it red? We found the thing."

Wanted to know how much DNA and not just yes or no, so he can compare with the 2023 Elk numbers, which were per litre. Opened two crossing pages from last summer's Elk job, saw 41.2 on one and 17.8 on the other in the copies column, and started comparing the crossings with them. The bottles had different volumes and one was a dilution run. He did not notice, and nothing on the page says so.

On the Gauley side, unprompted: "The darters at Hominy are a mess. Half of what we had in the seine in '24 looked like crosses between candy and variegate. Grassy Creek the same. You see good-looking candies further up the Cherry." He would like to see the two darters next to each other on the grid for that reason.

Never opens the plate tab.

##### 2. Patrick Rice, field crew lead. 24 March, tablet, on the bank of Davis Creek

Task: what is left to do at a crossing. Gave up after 4 min and phoned the lab.

Wears neoprene gloves until May. Mis-tapped the row above or below 9 times out of 22. We tried paper cut-outs on the glass. He got them every time at 56 px square, most of the time at 48, and not at 40.

Bright overcast. Light grey text on white could not be read. Dark text on white was fine.

"I don't care about a Cq. Tell me if I have to go back, how many bottles, and before when. Last spring nobody told me the darter window was closing and we ate it."

Reads crossing names, not numbers. Thinks of them as places.

##### 3. Thuy Thibodeaux, permit writer. 26 March, office laptop

Task: fill the results table for a biological assessment. 31 min for nine crossings.

Does not trust the grid, so she uses the Excel export button and rebuilds the table by hand. The button writes 0 in wells_pos for anything that did not amplify and also 0 where there is nothing to show. The colors and INV do not come through. All of her report tables start from this export. So do those of the other two permit writers.

This is how the February draft went wrong. The draft said snuffbox was "absent" at a Little Kanawha crossing where all three bottles were inhibited. Judith caught it at final review, one day before it went out.

The agency reviewers print everything on a black and white copier and fax pages to the field office. One of them asked her last year what "NEG" was relative to.

Wants on the printout: sample dates, number of bottles, assay version, how small an amount would have been seen. Today she types these in from three places.

Would be happy to never see a Cq value.

##### 4. David Clark, project manager. 31 March, office laptop, between calls

Task: tell me where the Cutlip job stands. 50 s. Confident. Wrong on 5 of the 8 crossings he named.

Reads NEG as "clear to build" and said so on a client call while I was there. Reads INV as "lab problem, ignore".

Reads left to right and stops at the first green block. Did not scroll down, so crossings 12 and up did not exist.

What he did with the answer: wrote down crossings where he thought crews had to go back. "That's the only thing I need from this screen. That and can I tell Chris it's done."

Asked for the map again. When asked what he would do with it, he said it would look good in the kickoff meeting. He has the GIS group's web map open in another tab.

##### 5. Nicholas Moore, lab manager. 2 April, office laptop

Task: explain to a biologist why one result is the way it is. 11 min, four tabs, one paper notebook.

Goes sample, then result, then plate, then blank, carrying ids on a sticky note. Wants on one panel: each bottle, every run in order, wells, IPC shift against the plate, volume, dilution, the trip blank, the extraction blank, the NTC.

"People see INVALID and think we botched it. Half the time there's a perfectly good answer under there."

Is the only one of the six who wants Cq values, and wants them one tap down, not on the grid.

##### 6. Christopher Perez, environmental permitting lead, Cutlip Gas Transmission. 9 April, his own laptop, screen share

Task: tell me what you take away from your view. 2 min.

"So the ones that say withheld, that's where you found something, right?" He then read out the list of crossings.

Needs from it: is fieldwork finished, which visits are still to come and when, what the consultants are waiting on. His schedule is by crossing number. Has no wish to become an expert in darters.

Passes screenshots on to his construction contractor.
