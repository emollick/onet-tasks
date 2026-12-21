# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26.4\_baseline.xlsx

[Open the file](output/26.4_baseline.xlsx) · Excel workbook, 125 KB

**Sheet: Read first**

| Release 26.4 baseline and work plan |   |
|---|---|
| For the change board, Thursday, September 17, 2026, 1:00 PM. Built from the exports of September 14. Times are Mountain. Status is candidate until every new render and comp is approved. |   |
| Recommendation |   |
| All eight modules | Can be ready for October 1 if the board approves the list below Thursday and the new pictures pass review by Friday, September 25. |
| Approve | CR-118 (16 shots, not 13), CR-129, CR-136 (4 shots still to redo, not done), CR-124, CR-132 (no new fog sims), CR-127 (20 new frames, not two full re-renders), CR-133. Also one request nobody has filed: three supers still say 20 MPH and Rule 1.31 goes to 15 on October 1. |
| Move to the next release | CR-135 (snow direction; short by 35.2 node-hours), CR-126 (Arnold 7.4.4.0), CR-123 (2027 livery). |
| Reject as filed | CR-130 (the gate timing it asks for is unsafe and is Class I), CR-121 (changes how textures load, not display only), CR-131 (would delete versions under every shot in this release). |
| Written variance | YRD-120/sh110 only. Its approved render was made on Arnold 7.4.4.0 in the test environment. |
| The numbers |   |
| Shots in the cuts | 102 shots, 104 uses. SIG-145L borrows SIG-140/sh030 and sh040. |
| Unchanged | 57 shots keep their approved render and comp. One of them, YRD-120/sh110, needs the variance. |
| Re-rendered | 31 shots, 3,355.1 node-hours. The most we should book is 3,481.6 (34 Arnold seats, 85 percent). 126.5 are left over. |
| New comp on existing renders | 14 shots. With THB-230/sh070 that is 15 comps where an artist changes the script. Soo-ah and Gloria have 16 slots. |
| Cloth sims | 13, 144.7 hours across the four FX nodes. No fog or snow sims. |
| To be reviewed | 45 shots: 31 new renders and 14 comp-only. None of the 102 shots was approved on its first render, so late review is the main risk. |
| Sheets |   |
| Requests | All 13, plus the new one, with reason and cost. What happens if the board votes differently is at the bottom. |
| Board wording | Text the board can adopt: the new request, the corrected CR-118 list, the variance. |
| Shots | Every shot in cut order: approved numbers, 26.4 numbers, how it gets there, fallback. |
| Versions | Every item under every shot: what the scene file says, what was in the approved picture, what 26.4 pins. |
| Library pins | The default pin for each library item and which shots differ. Package set. |
| Render plan | 31 jobs in run order with hours, inputs and what to check. |
| Sims and publishes | 13 cloth sims by node, and the versions that do not exist yet. |
| Comp plan | 15 artist comps by day, with the recipe, and 30 unattended re-comps. |
| Hours | Farm capacity and how far the hours go, request by request. |
| Calendar | Day by day, with checkpoints. |
| Open points | Assumptions, gaps in the exports, things outside this plan. |

**Sheet: Requests**

| Recommendation on every open request |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Order is the order they are admitted under CM plan 5.2 and 5.3: rule date first, then other Class I, then Class II by board priority. Added node-hours count each shot once, under the first request that needs it. |   |   |   |   |   |   |   |   |   |   |   |
| CR | Title | Class as filed | Class we advise | Class II priority | Recommendation | Reason | What gets done | Added node-hours | Cloth sims | Artist comps | Sign-off needed before the vote |
| CR-118 | Advance Approach aspect per GO 26-09 | I | I | - | Approve, list corrected to 16 shots | Required by October 1. The filed list misses three shots that show Advance Approach: SIG-101/sh120, THB-230/sh150 (background signal) and XNG-105/sh080. A full re-render of everything is not needed: where the approved render still has separate layers for the upper and lower heads, the change is … | Comp only, 7: SIG-101 sh030 sh050 sh120; SIG-140 sh030 sh060 sh110; XNG-105 sh080.<br>Re-render with sig\_mast\_2hd v009, 9: SIG-101 sh080; SIG-140 sh040 sh090; THB-230 sh150; SIG-220 sh020 sh050 sh060 sh100 sh130 (with CR-132).<br>SIG-145L keeps its own six mast shots and the old SIG-140 sh030 and … | 629 | 0 | 7 | J. Jackson (Rules) |
| New (number to be assigned) | Restricted Speed supers say 20 MPH | not filed | I | - | File it and approve it | Not on anyone's list. GO 26-09 Item 1 lowers Rule 1.31 to 15 MPH on every subdivision on October 1. The Judith Gap exception covers the signal change only, so SIG-145L needs this too. Every change needs a request (CM 5.1). | Change the super to NOT EXCEEDING 15 MPH in SIG-140/sh100, SIG-145L/sh060 and YRD-120/sh010. | 0 | 0 | 3 | J. Jackson (Rules) |
| CR-129 | Conductor getting off moving equipment | I | I | - | Approve | Three shots show what Safety Rule S-13.4 forbids. The corrected animation is already published. His whole body moves differently, so the vest cloth has to be simulated again before the render; the filed estimate leaves that out. | YRD-120 sh040 (anim v004), sh050 (anim v004), sh090 (anim v006). New cloth, then re-render. | 311 | 3 | 0 | K. Little (Safety) |
| CR-136 | Brake pipe gauge reads 110 psi | I | I | - | Approve. It is not done | The cab model was fixed on August 28 at 08:10 but the pictures were not. Four approved shots with readable gauges were rendered before that and still show 110: THB-110 sh020, sh050, sh070 and THB-230 sh030 (submitted 22 minutes before the fix). THB-110 sh100 and THB-230 sh080 were rendered after it … | Re-render the four shots on cab v012#2. Cab shots with the console out of view (SIG-140/sh010, SIG-220/sh030, THB-230/sh120) stay pinned to v012#1. No more resubmits under an existing version. | 325.8 | 0 | 0 | J. Jackson (Rules) |
| CR-124 | Conductor vest collar pops through jaw | II | II | 1 | Approve | Highest Class II priority and it fits. All 13 conductor shots need new cloth as well as a render, because the vest is a cloth cache driven by the body. Three of them (THB-110 sh080 sh090, YRD-120 sh130) were made with conductor v013, so they also pick up the Class 2 vest tape that came in with v014. | conductor\_m v015 in all 13 shots. Four are already being redone for CR-129 and CR-136. | 1041 | 10 | 0 | - |
| CR-132 | Fog too heavy to read the signal at distance | II | II | 2 | Approve | Fits. The change is a multiplier in the shader that reads the fog, and the fog movement is not changing, so none of the ten fog sims (about 300 hours) is needed. Five of the ten shots have to be redone for CR-118 anyway. | Publish fog\_profile with density 0.7 and re-render all 10 fog shots. SIG-220/sh040 uses the older v001 profile, so it gets its own version and nothing else in it changes. | 1037.9 | 0 | 0 | - |
| CR-135 | Snow blows the wrong way | II | II | 3 | Move to the next release | Does not fit. Only sh070 is wrong (left to right), so the job is one sim and one render, not four. It needs 172.1 node-hours and 136.9 are left after CR-132: short by 35.2. No rule depends on it. | Next release: turn sh070 to right to left, with the train and the other three shots. One sim (about 51 hours), one render (172.1). Check the ground drifts against the new direction. | 0 | 0 | 0 | - |
| CR-127 | Longer tails, THB-230 sh040 and sh070 | II | II | 4 | Approve | Nearly free. Renders carry 8 spare frames, so the 6 extra in sh040 already exist. sh070 needs 20, so 20 new frames keep the normal 8-frame handle. The new frames must use dusk sky v003#1, as the approved ones did; the sky was brightened half a stop on July 22 under the same version number and a … | sh040: extend cut out to f1134, no render. sh070: render f1131-1150, join to the approved frames, cut out f1142. THB-230 gets 26 frames longer. | 10.4 | 0 | 2 | - |
| CR-130 | Tighten XNG-105 sh030 | II | I | 5 | Reject, and reclass to Class I | Filed as cosmetic, but it changes how a crossing protects people. Gates would start down 2.0 seconds after the lights (3.0 now), be level 4.0 seconds before the train (7.0 now), and total warning would be 17.0 seconds (21.0 now). Federal minimums are 3, 5 and 20 seconds (49 CFR 234.223 and … | Nothing. If the take still drags, trim up to 40 frames before the flashers start, or after the train is in the crossing. That needs no render. File it as a new request. | 0 | 0 | 0 | - |
| CR-133 | Misspelled supers | II | II | 6 | Approve | Text only, and there is room for the three comps. Not Class I: spelling, no change to a rule or its wording. | APROACH to APPROACH in SIG-101/sh020 and SIG-140/sh020. REDUCITON to REDUCTION in THB-110/sh110. | 0 | 0 | 3 | - |
| CR-121 | btn\_ocio 2.4.0, crew tablet view | II | II | 7 | Reject as filed | Not display only. The diff changes the default rule from sRGB - Texture to ACEScg. Every texture without a recognized suffix would load differently from the next render on, so the 31 re-rendered shots would not match the 71 others. It also adds a rule for height maps. No package change mid-release … | Stay on btn\_ocio 2.3.0. Send back the tablet view by itself for the next release. File-rule clean-up goes on its own request with test renders. | 0 | 0 | 0 | - |
| CR-126 | Arnold 7.4.2.0 to 7.4.4.0 | II | II | 8 | Move to the next release | It does clear the fireflies, but it brightens fog by 1.8 to 2.4 percent in Walter's own test, so shots would not match across a release. One package set per release (CM 6.2). Going over means re-rendering all 102 shots, about 10,100 node-hours. | Stay on 7.4.2.0. Open the next release on 7.4.4.0. The test renders of SIG-220 sh050 and sh060 and YRD-120 sh110 became the approved ones. The first two are re-rendered on 7.4.2.0 under CR-118 and CR-132; sh110 needs the variance. | 0 | 0 | 0 | - |
| CR-123 | 2027 livery on BTN 4400 class | II | II | 9 | Move to the next release | 43 shots, 4,335.9 node-hours at what they burned last time. That is more than the whole window. The first repainted unit leaves the shop in February. | Keep loco\_btn4400 v019, v020 and v021 exactly as approved. v022 is already published and most scene files say latest, so it would leak into re-renders unless jobs are submitted from the lock. | 0 | 0 | 0 | - |
| CR-131 | Clear superseded library versions | II | II | 10 | Reject | Obliterate cannot be undone. 112 of the 144 library versions under this release are not the newest for their item, and every one of the 102 shots uses at least one. 22 of the 23 library pins in the released 26.3 lock would go too. It would also delete the mast SIG-145L has to keep. | Nothing deleted. Come back with a list that leaves out every version pinned by any lock, released or candidate. We only hold the 26.3 lock here. | 0 | 0 | 0 | - |
| Total |   |   |   |   |   |   |   | 3355.1 | 13 | 15 |   |
| If the board votes differently |   |   |   |   |   |   |   |   |   |   |   |
| CR-124 is refused |   | Frees 1,041.0 node-hours. CR-135 then fits, and YRD-120/sh110 can be re-rendered on the right Arnold (218.4) instead of taking a variance. CR-129 goes ahead with cloth from conductor v014. |   |   |   |   |   |   |   |   |   |
| CR-132 is refused |   | Frees 1,037.9 node-hours, so CR-135 fits. But SIG-220 sh020, sh050 and sh130 then need artist comps: 18 against 16 slots, so CR-133 waits. sh050 also needs its own variance. |   |   |   |   |   |   |   |   |   |
| The variance is refused |   | YRD-120/sh110 costs 218.4 node-hours and 126.5 are left. CR-132 does not fit and drops out, with the effects listed above. |   |   |   |   |   |   |   |   |   |
| CR-118, CR-129 or CR-136 is not signed |   | The vote cannot go ahead on that request. Without CR-118, SIG-101, SIG-140, SIG-220, THB-230 and XNG-105 cannot be used where the order applies from October 1. |   |   |   |   |   |   |   |   |   |

**Sheet: Board wording**

| Text the board can adopt |   |
|---|---|
| The requests need a board class and decision on the record (CM 5.1). These four are the ones where the filed text is not enough. |   |
| 1. New request, number to be assigned | Title: Restricted Speed supers, Rule 1.31. Class I. Needed by October 1, 2026 (GO 26-09, Item 1).<br>Change NOT EXCEEDING 20 MPH to NOT EXCEEDING 15 MPH in SIG-140/sh100, SIG-145L/sh060 and YRD-120/sh010. Comp only. Applies on all subdivisions, including Judith Gap and Fromberg.<br>Requested by: … |
| 2. CR-118, shot list as approved | SIG-101 sh030, sh050, sh080, sh120. SIG-140 sh030, sh040, sh060, sh090, sh110. SIG-220 sh020, sh050, sh060, sh100, sh130. THB-230 sh150. XNG-105 sh080. Sixteen shots.<br>SIG-145L is excluded, including its copies of SIG-140 sh030 and sh040, until the Judith Gap and Fromberg signals are converted. |
| 3. Variance for one shot, CM plan 6.2 | YRD-120/sh110 is released with render r003, made on Arnold 7.4.4.0 in td\_test. The rest of release 26.4 is on Arnold 7.4.2.0. Basis: no fog in the shot, mean brightness change 0.0 to 0.1 percent in the CR-126 test, grain difference not visible in motion, and dailies approval on August 28. Arnold … |
| 4. CR-130, class and decision | Reclassed from II to I: it changes the timing of a protective device. Rejected. |

**Sheet: Shots**

| Every shot in cut order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow rows change. A comp number after the approved one is reserved, not confirmed: the exports list approved comps only, so check the next free number in the depot before the first submit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Layers on disk: the September 5 cleanup kept RGBA only for renders approved on or before June 30, except SIG-101. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Module | Cut | Shot | Description | Frames in cut | Approved render | Approved comp | 26.4 render | 26.4 comp | How | Requests | State | Arnold | Layers on disk | If it is not approved by Friday 9/25 |
| SIG-101 | 1 | SIG-101/sh010 | Title move over Laurel yard throat, dusk. Super: rule title | 114 | r003 | c002 | r003 | c002 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | - |
| SIG-101 | 2 | SIG-101/sh020 | Two-head mast, Clear, static lock-off. Super: ADVANCE APROACH (lead-in) | 122 | r003 | c005 | r003 | c006 | New comp only | CR-133 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | r003 c005 |
| SIG-101 | 3 | SIG-101/sh030 | Two-head mast, train approaching camera left | 226 | r003 | c003 | r003 | c004 | New comp only | CR-118 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-101 | 4 | SIG-101/sh040 | Two-head mast, Approach | 104 | r002 | c005 | r002 | c005 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | - |
| SIG-101 | 5 | SIG-101/sh050 | Engineer-side wayside angle, mast fills right third | 178 | r002 | c004 | r002 | c005 | New comp only | CR-118 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-101 | 6 | SIG-101/sh060 | Dwarf signal, Restricting, siding switch | 222 | r002 | c003 | r002 | c003 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | - |
| SIG-101 | 7 | SIG-101/sh070 | Two-head mast, Diverging Clear, turnout ahead | 128 | r004 | c003 | r004 | c003 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | - |
| SIG-101 | 8 | SIG-101/sh080 | Aspect to aspect progression, three blocks seen end on | 220 | r003 | c006 | r004 | c007 | Re-render | CR-118 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-101 | 9 | SIG-101/sh090 | Two-head mast, Stop, train stopped short | 132 | r003 | c005 | r003 | c005 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | - |
| SIG-101 | 10 | SIG-101/sh100 | Diverging Approach, crossover in foreground | 126 | r003 | c003 | r003 | c003 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | - |
| SIG-101 | 11 | SIG-101/sh110 | Number plate close up, permissive signal | 142 | r002 | c006 | r002 | c006 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | - |
| SIG-101 | 12 | SIG-101/sh120 | Recap. Wide, train passes mast and continues | 126 | r004 | c003 | r004 | c004 | New comp only | CR-118 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-101 | 13 | SIG-101/sh130 | Recap. Wide, train stopped at absolute signal | 166 | r003 | c006 | r003 | c006 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | - |
| SIG-101 | 14 | SIG-101/sh140 | End card over empty main track, dusk | 100 | r004 | c005 | r004 | c005 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | - |
| SIG-140 | 1 | SIG-140/sh010 | POV through windshield, console below frame | 206 | r002 | c002 | r002 | c002 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | - |
| SIG-140 | 2 | SIG-140/sh020 | Map graphic over terrain, three blocks. Super: ADVANCE APROACH | 106 | r002 | c006 | r002 | c007 | New comp only | CR-133 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | r002 c006 |
| SIG-140 | 3 | SIG-140/sh030 | Mast at MP 41.7, train enters from right | 218 | r003 | c002 | r003 | c003 | New comp only | CR-118 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-140 | 4 | SIG-140/sh040 | Reverse of sh030 from fireman side, dusk | 176 | r002 | c005 | r003 | c006 | Re-render | CR-118 | To be approved | 7.4.2.0 | RGBA only | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-140 | 5 | SIG-140/sh050 | Train begins braking, truck level | 102 | r003 | c002 | r003 | c002 | Keep | - | Approved | 7.4.2.0 | RGBA only | - |
| SIG-140 | 6 | SIG-140/sh060 | Mast on curve, aspect comes into view late | 222 | r003 | c005 | r003 | c006 | New comp only | CR-118 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-140 | 7 | SIG-140/sh070 | Next signal, Approach, train slowing | 136 | r004 | c004 | r004 | c004 | Keep | - | Approved | 7.4.2.0 | RGBA only | - |
| SIG-140 | 8 | SIG-140/sh080 | Aerial, train length against block length | 98 | r004 | c005 | r004 | c005 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | - |
| SIG-140 | 9 | SIG-140/sh090 | Low angle beneath mast, ladder and heads | 102 | r002 | c006 | r003 | c007 | Re-render | CR-118 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-140 | 10 | SIG-140/sh100 | Train creeps past dwarf. Super: RESTRICTED SPEED - NOT EXCEEDING 20 MPH | 114 | r002 | c002 | r002 | c003 | New comp only | New, Rule 1.31 | To be approved | 7.4.2.0 | RGBA only | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-140 | 11 | SIG-140/sh110 | Long lens, two signals stacked, heat shimmer | 100 | r003 | c002 | r003 | c003 | New comp only | CR-118 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigA\_upper, sigA\_lower, sigB\_upper, sigB\_lower | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-140 | 12 | SIG-140/sh120 | Train stopped short of absolute signal | 204 | r002 | c006 | r002 | c006 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | - |
| SIG-220 | 1 | SIG-220/sh010 | Fog, empty main, title | 124 | r003 | c005 | r004 | c006 | Re-render | CR-132 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | r003 c005, with the rest of CR-132 (whole request or none). |
| SIG-220 | 2 | SIG-220/sh020 | Fog, mast emerges at 600 ft | 138 | r002 | c006 | r003 | c007 | Re-render | CR-118, CR-132 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-220 | 3 | SIG-220/sh030 | Fog, POV through windshield, console below frame | 196 | r003 | c004 | r004 | c005 | Re-render | CR-132 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | r003 c004, with the rest of CR-132 (whole request or none). |
| SIG-220 | 4 | SIG-220/sh040 | Fog, train headlight bloom toward camera | 170 | r004 | c005 | r005 | c006 | Re-render | CR-132 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | r004 c005, with the rest of CR-132 (whole request or none). |
| SIG-220 | 5 | SIG-220/sh050 | Fog, mast from ballast level | 192 | r003 | c003 | r004 | c004 | Re-render | CR-118, CR-132 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-220 | 6 | SIG-220/sh060 | Fog, train passes mast, headlight through both heads | 192 | r004 | c003 | r006 | c005 | Re-render | CR-118, CR-132 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-220 | 7 | SIG-220/sh070 | Blowing snow, wide, train right to left | 198 | r002 | c006 | r002 | c006 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | - |
| SIG-220 | 8 | SIG-220/sh080 | Blowing snow, snow packed in lower hood | 108 | r002 | c002 | r002 | c002 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sig | - |
| SIG-220 | 9 | SIG-220/sh090 | Blowing snow, switch stand and points | 96 | r002 | c003 | r002 | c003 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, key | - |
| SIG-220 | 10 | SIG-220/sh100 | Fog, dusk, mast and bungalow | 116 | r002 | c006 | r003 | c007 | Re-render | CR-118, CR-132 | To be approved | 7.4.2.0 | RGBA only | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-220 | 11 | SIG-220/sh110 | Fog, dark signal, treat as Stop | 226 | r002 | c006 | r003 | c007 | Re-render | CR-132 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | r002 c006, with the rest of CR-132 (whole request or none). |
| SIG-220 | 12 | SIG-220/sh120 | Fog, train stopped, headlight dimmed | 192 | r004 | c003 | r005 | c004 | Re-render | CR-132 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | r004 c003, with the rest of CR-132 (whole request or none). |
| SIG-220 | 13 | SIG-220/sh130 | Fog, recap, mast in mid distance | 180 | r003 | c006 | r004 | c007 | Re-render | CR-118, CR-132 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, sigUpper, sigLower | No fallback. Module stays off the LMS from October 1 where the order applies. |
| SIG-220 | 14 | SIG-220/sh140 | Blowing snow, end card | 148 | r004 | c005 | r004 | c005 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | - |
| THB-110 | 1 | THB-110/sh010 | Exterior, consist standing in yard, title | 102 | r002 | c006 | r002 | c006 | Keep | - | Approved | 7.4.2.0 | RGBA only | - |
| THB-110 | 2 | THB-110/sh020 | Cab, automatic brake handle to release, gauges readable | 168 | r002 | c003 | r003 | c004 | Re-render | CR-136 | To be approved | 7.4.2.0 | RGBA only | Old version shows 110 psi. Use only if Rules agrees in writing. |
| THB-110 | 3 | THB-110/sh030 | Conductor walks to rear car, EOT in hand | 210 | r004 | c004 | r005 | c005 | Re-render | CR-124 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | r004 c004, with the rest of CR-124 (whole request or none). |
| THB-110 | 4 | THB-110/sh040 | Conductor opens angle cock, close | 188 | r004 | c002 | r005 | c003 | Re-render | CR-124 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | r004 c002, with the rest of CR-124 (whole request or none). |
| THB-110 | 5 | THB-110/sh050 | Cab, conductor reads gauge aloud to engineer, gauges readable | 156 | r003 | c006 | r004 | c007 | Re-render | CR-136, CR-124 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | Old version shows 110 psi. Use only if Rules agrees in writing. |
| THB-110 | 6 | THB-110/sh060 | Schematic, brake pipe charging front to rear | 142 | r003 | c003 | r003 | c003 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | - |
| THB-110 | 7 | THB-110/sh070 | Cab, reduction made, gauges readable | 176 | r003 | c002 | r004 | c003 | Re-render | CR-136 | To be approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | Old version shows 110 psi. Use only if Rules agrees in writing. |
| THB-110 | 8 | THB-110/sh080 | Conductor observes piston travel, car 1 | 140 | r002 | c004 | r003 | c005 | Re-render | CR-124 | To be approved | 7.4.2.0 | RGBA only | r002 c004, with the rest of CR-124 (whole request or none). |
| THB-110 | 9 | THB-110/sh090 | Conductor observes piston travel, rear car | 174 | r003 | c002 | r004 | c003 | Re-render | CR-124 | To be approved | 7.4.2.0 | RGBA only | r003 c002, with the rest of CR-124 (whole request or none). |
| THB-110 | 10 | THB-110/sh100 | Cab, leakage test, gauges readable | 232 | r004 | c003 | r004 | c003 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | - |
| THB-110 | 11 | THB-110/sh110 | Schematic, 20 psi reduction | 116 | r003 | c004 | r003 | c005 | New comp only | CR-133 | To be approved | 7.4.2.0 | RGBA only | r003 c004 |
| THB-110 | 12 | THB-110/sh120 | Brake shoe contact, macro | 98 | r003 | c004 | r003 | c004 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto | - |
| THB-110 | 13 | THB-110/sh130 | Exterior, train releases and departs | 232 | r002 | c002 | r002 | c002 | Keep | - | Approved | 7.4.2.0 | RGBA only | - |
| THB-110 | 14 | THB-110/sh140 | End card over consist | 98 | r002 | c003 | r002 | c003 | Keep | - | Approved | 7.4.2.0 | RGBA only | - |
| THB-230 | 1 | THB-230/sh010 | Wide, foot of grade, title | 230 | r004 | c002 | r004 | c002 | Keep | - | Approved | 7.4.2.0 | RGBA only | - |
| THB-230 | 2 | THB-230/sh020 | Grade profile graphic over terrain | 188 | r002 | c002 | r002 | c002 | Keep | - | Approved | 7.4.2.0 | RGBA, N, Z, motion, crypto, default, key | - |

… (48 more rows in the original file)

**Sheet: Versions**

| Every item under every shot |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| In the approved picture: "latest" worked out as the highest version published when the approved render was submitted, with the publish log moved from UTC to Mountain. #1 and #2 are depot revisions. |   |   |   |   |   |   |   |   |   |
| 26.4 pin: what the lock loads. Yellow means it differs from the approved picture, and only approved requests cause that. The last rows are the two SIG-140 shots as used in SIG-145L. |   |   |   |   |   |   |   |   |   |
| Scope | Item | Type | Scene file says | In the approved picture | Depot change | 26.4 pin | Changed by | Newest published | Where in the lock |
| SIG-101/sh010 | env\_main\_prairie | env | v009 | v009#1 | 108247 | v009#1 | - | v010#1 | assets |
| SIG-101/sh010 | terr\_prairie\_base | env | latest | v010#1 | 116811 | v010#1 | - | v010#1 | override |
| SIG-101/sh010 | trk\_rail136\_kit | prop | v012 | v012#1 | 108353 | v012#1 | - | v012#1 | assets |
| SIG-101/sh010 | gnd\_ballast\_set | veg | latest | v007#1 | 111701 | v007#1 | - | v008#1 | override |
| SIG-101/sh010 | trk\_tie\_concrete | prop | v009 | v009#1 | 113754 | v009#1 | - | v009#1 | override |
| SIG-101/sh010 | hdri\_dusk\_rimrock | hdri | latest | v003#2 | 110328 | v003#2 | - | v003#2 | assets |
| SIG-101/sh010 | loco\_btn4400 | veh | latest | v021#1 | 110042 | v021#1 | - | v022#1 | override |
| SIG-101/sh010 | truck\_100t | veh | latest | v007#1 | 113729 | v007#1 | - | v007#1 | override |
| SIG-101/sh010 | engineer\_f | rig | v005 | v005#1 | 90110 | v005#1 | - | v007#1 | assets |
| SIG-101/sh010 | car\_boxcar\_60 | veh | latest | v008#1 | 99945 | v008#1 | - | v010#1 | assets |
| SIG-101/sh010 | car\_covhopper | veh | latest | v013#1 | 115687 | v013#1 | - | v013#1 | override |
| SIG-101/sh010 | veg\_cottonwood | veg | latest | v012#1 | 115671 | v012#1 | - | v012#1 | override |
| SIG-101/sh010 | veg\_bunchgrass | veg | latest | v013#1 | 107525 | v013#1 | - | v013#1 | assets |
| SIG-101/sh010 | mtl\_library | mtl | v011 | v011#1 | 115592 | v011#1 | - | v011#1 | override |
| SIG-101/sh010 | hud\_lowerthird | gfx | v004 | v004#1 | 91421 | v004#1 | - | v004#1 | assets |
| SIG-101/sh010 | cam\_SIG-101\_sh010 | cam | v003 | v003#1 | 116207 | v003#1 | - | v003#1 | shot items |
| SIG-101/sh010 | lgt\_SIG-101\_sh010 | lgt | v002 | v002#1 | 116944 | v002#1 | - | v002#1 | shot items |
| SIG-101/sh010 | anim\_SIG-101\_sh010 | anim | v004 | v004#1 | 115584 | v004#1 | - | v004#1 | shot items |
| SIG-101/sh020 | env\_main\_prairie | env | latest | v008#1 | 107138 | v008#1 | - | v010#1 | override |
| SIG-101/sh020 | terr\_prairie\_base | env | latest | v009#1 | 106725 | v009#1 | - | v010#1 | assets |
| SIG-101/sh020 | trk\_rail136\_kit | prop | v010 | v010#1 | 91981 | v010#1 | - | v012#1 | override |
| SIG-101/sh020 | gnd\_ballast\_set | veg | latest | v006#1 | 97860 | v006#1 | - | v008#1 | assets |
| SIG-101/sh020 | trk\_tie\_concrete | prop | latest | v006#1 | 103139 | v006#1 | - | v009#1 | assets |
| SIG-101/sh020 | hdri\_day\_clear | hdri | latest | v009#1 | 93639 | v009#1 | - | v011#1 | assets |
| SIG-101/sh020 | sig\_mast\_2hd | sig | v008 | v008#1 | 91353 | v008#1 | - | v009#1 | assets |
| SIG-101/sh020 | prop\_mile\_post | prop | v009 | v009#2 | 99371 | v009#2 | - | v010#1 | override |
| SIG-101/sh020 | veg\_bunchgrass | veg | latest | v013#1 | 107525 | v013#1 | - | v013#1 | assets |
| SIG-101/sh020 | veg\_cottonwood | veg | v009 | v009#1 | 105896 | v009#1 | - | v012#1 | override |
| SIG-101/sh020 | mtl\_library | mtl | latest | v009#1 | 92064 | v009#1 | - | v011#1 | assets |
| SIG-101/sh020 | hud\_lowerthird | gfx | latest | v004#1 | 91421 | v004#1 | - | v004#1 | assets |
| SIG-101/sh020 | cam\_SIG-101\_sh020 | cam | v005 | v005#1 | 106250 | v005#1 | - | v005#1 | shot items |
| SIG-101/sh020 | lgt\_SIG-101\_sh020 | lgt | v004 | v004#1 | 106648 | v004#1 | - | v004#1 | shot items |
| SIG-101/sh030 | env\_main\_prairie | env | v006 | v006#1 | 91047 | v006#1 | - | v010#1 | override |
| SIG-101/sh030 | terr\_prairie\_base | env | v007 | v007#1 | 91819 | v007#1 | - | v010#1 | override |
| SIG-101/sh030 | trk\_rail136\_kit | prop | latest | v011#1 | 92426 | v011#1 | - | v012#1 | override |
| SIG-101/sh030 | gnd\_ballast\_set | veg | v006 | v006#1 | 97860 | v006#1 | - | v008#1 | assets |
| SIG-101/sh030 | trk\_tie\_concrete | prop | v006 | v006#1 | 103139 | v006#1 | - | v009#1 | assets |
| SIG-101/sh030 | hdri\_day\_clear | hdri | latest | v009#1 | 93639 | v009#1 | - | v011#1 | assets |
| SIG-101/sh030 | sig\_mast\_2hd | sig | v008 | v008#1 | 91353 | v008#1 | - | v009#1 | assets |
| SIG-101/sh030 | prop\_mile\_post | prop | latest | v010#1 | 105136 | v010#1 | - | v010#1 | assets |
| SIG-101/sh030 | prop\_signal\_bungalow | prop | latest | v004#1 | 99072 | v004#1 | - | v005#1 | assets |
| SIG-101/sh030 | loco\_btn4400 | veh | latest | v020#1 | 95270 | v020#1 | - | v022#1 | assets |
| SIG-101/sh030 | truck\_100t | veh | latest | v006#1 | 95027 | v006#1 | - | v007#1 | assets |
| SIG-101/sh030 | engineer\_f | rig | v005 | v005#1 | 90110 | v005#1 | - | v007#1 | assets |
| SIG-101/sh030 | car\_covhopper | veh | v010 | v010#1 | 94189 | v010#1 | - | v013#1 | override |
| SIG-101/sh030 | car\_tank\_117 | veh | latest | v006#1 | 94889 | v006#1 | - | v010#1 | assets |
| SIG-101/sh030 | veg\_sagebrush | veg | v004 | v004#1 | 91926 | v004#1 | - | v006#1 | override |
| SIG-101/sh030 | veg\_cottonwood | veg | v008 | v008#1 | 90146 | v008#1 | - | v012#1 | assets |
| SIG-101/sh030 | mtl\_library | mtl | v009 | v009#1 | 92064 | v009#1 | - | v011#1 | assets |
| SIG-101/sh030 | cam\_SIG-101\_sh030 | cam | v005 | v005#1 | 104110 | v005#1 | - | v005#1 | shot items |
| SIG-101/sh030 | lgt\_SIG-101\_sh030 | lgt | v002 | v002#1 | 104944 | v002#1 | - | v002#1 | shot items |
| SIG-101/sh030 | anim\_SIG-101\_sh030 | anim | v002 | v002#1 | 104091 | v002#1 | - | v002#1 | shot items |
| SIG-101/sh040 | env\_main\_prairie | env | v007 | v007#1 | 93925 | v007#1 | - | v010#1 | override |
| SIG-101/sh040 | terr\_prairie\_base | env | latest | v008#1 | 94980 | v008#1 | - | v010#1 | override |
| SIG-101/sh040 | trk\_rail136\_kit | prop | v010 | v010#1 | 91981 | v010#1 | - | v012#1 | override |
| SIG-101/sh040 | gnd\_ballast\_set | veg | latest | v006#1 | 97860 | v006#1 | - | v008#1 | assets |

… (1,576 more rows in the original file)

**Sheet: Library pins**

| Packages and library pins |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Packages are the 26.3 set, unchanged (CM 6.2). One exception: YRD-120/sh110 on Arnold 7.4.4.0, by variance. |   |   |   |   |   |   |
| Package | 26.4 |   |   |   |   |   |
| maya | 2026.3 |   |   |   |   |   |
| mtoa | 5.5.2 |   |   |   |   |   |
| arnold | 7.4.2.0 |   |   |   |   |   |
| houdini | 21.0.440 |   |   |   |   |   |
| nuke | 16.0v5 |   |   |   |   |   |
| python | 3.11.9 |   |   |   |   |   |
| btn\_ocio | 2.3.0 |   |   |   |   |   |
| btn\_pipeline | 4.11.2 |   |   |   |   |   |
| Library item | 26.4 default | In 26.3 lock | Newest published | Shots on default | Shots on another pin | Which shots differ, and what they use |
| env\_laurel\_yard | v012#1 | v009 | v012#1 | 15 | 13 | v009#1: THB-110/sh110; v010#1: THB-110/sh020; v011#1: THB-110/sh010 THB-110/sh080 THB-110/sh090 THB-110/sh130 THB-110/sh140 YRD-120/sh010 YRD-120/sh060 YRD-120/sh070 YRD-120/sh080 YRD-120/sh110 YRD-120/sh130 |
| env\_rimrock\_grade | v006#1 | v005 | v007#1 | 8 | 8 | v005#1: THB-230/sh010 THB-230/sh020 THB-230/sh060 THB-230/sh070 THB-230/sh100 THB-230/sh110 THB-230/sh140 THB-230/sh160 |
| terr\_rimrock\_hi | v003#1 | v003 | v011#1 | 5 | 11 | v002#1: THB-230/sh060; v005#1: THB-230/sh070; v007#1: THB-230/sh040 THB-230/sh150; v008#1: THB-230/sh120; v009#1: THB-230/sh020 THB-230/sh130; v010#1: THB-230/sh050; v011#1: THB-230/sh030 THB-230/sh080 THB-230/sh090 |
| veg\_sagebrush | v005#1 | v004 | v006#1 | 28 | 18 | v004#1: SIG-101/sh030 SIG-140/sh040 SIG-220/sh100 THB-110/sh110 THB-230/sh100; v006#1: SIG-101/sh070 SIG-101/sh120 SIG-101/sh140 SIG-145L/sh030 SIG-145L/sh050 SIG-145L/sh060 SIG-220/sh010 SIG-220/sh020 SIG-220/sh030 SIG-220/sh120 SIG-220/sh130 THB-230/sh020 THB-230/sh120 |
| veg\_bunchgrass | v013#1 | v012 | v013#1 | 24 | 19 | v011#1: SIG-140/sh070 THB-230/sh110 THB-230/sh140; v012#1: SIG-101/sh050 SIG-101/sh080 SIG-101/sh100 SIG-101/sh110 SIG-140/sh040 SIG-140/sh050 SIG-140/sh060 SIG-140/sh100 THB-110/sh110 THB-230/sh010 THB-230/sh160 XNG-105/sh010 XNG-105/sh030 XNG-105/sh050 XNG-105/sh080 XNG-105/sh100 |
| gnd\_ballast\_set | v006#1 | v005 | v008#1 | 51 | 45 | v004#1: XNG-105/sh100; v005#1: SIG-101/sh050 SIG-101/sh080 SIG-101/sh100 SIG-140/sh070 SIG-220/sh080 THB-110/sh110 THB-230/sh140 XNG-105/sh030 XNG-105/sh090; v007#1: SIG-101/sh010 SIG-101/sh070 SIG-101/sh120 SIG-140/sh110 SIG-145L/sh010 SIG-145L/sh020 SIG-145L/sh030 SIG-145L/sh070 SIG-145L/sh080 … |
| hdri\_day\_clear | v009#1 | v009 | v011#1 | 47 | 30 | v008#1: SIG-101/sh080 SIG-140/sh030 XNG-105/sh010 XNG-105/sh030 XNG-105/sh060; v010#1: SIG-140/sh110 THB-110/sh030 THB-110/sh070 THB-230/sh030 THB-230/sh120; v011#1: SIG-101/sh070 SIG-101/sh120 SIG-145L/sh020 SIG-145L/sh030 SIG-145L/sh060 SIG-145L/sh070 SIG-145L/sh080 THB-110/sh040 THB-110/sh100 … |
| hdri\_overcast | v008#1 | v006 | v009#1 | 12 | 1 | v007#1: SIG-220/sh090 |
| trk\_rail136\_kit | v012#1 | v011 | v012#1 | 48 | 48 | v010#1: SIG-101/sh020 SIG-101/sh040 SIG-101/sh080 SIG-101/sh130 SIG-140/sh050 XNG-105/sh020 YRD-120/sh010 YRD-120/sh080 YRD-120/sh120; v011#1: SIG-101/sh030 SIG-101/sh050 SIG-101/sh090 SIG-101/sh100 SIG-140/sh010 SIG-140/sh020 SIG-140/sh030 SIG-140/sh040 SIG-140/sh060 SIG-140/sh070 SIG-140/sh080 … |
| trk\_turnout\_no11 | v010#1 | v008 | v012#1 | 12 | 13 | v009#1: SIG-101/sh060; v011#1: THB-110/sh040 YRD-120/sh040 YRD-120/sh050 YRD-120/sh090 YRD-120/sh140; v012#1: SIG-145L/sh060 YRD-120/sh020 YRD-120/sh030 YRD-120/sh060 YRD-120/sh070 YRD-120/sh100 YRD-120/sh110 |
| trk\_tie\_concrete | v006#1 | v005 | v009#1 | 34 | 62 | v004#1: SIG-140/sh040 THB-110/sh130; v005#1: SIG-101/sh050 SIG-101/sh100 SIG-140/sh050 SIG-140/sh070 SIG-140/sh100 SIG-220/sh100 THB-110/sh010 THB-110/sh080 THB-110/sh090 THB-110/sh110 THB-110/sh140 THB-230/sh010 THB-230/sh060 THB-230/sh110 THB-230/sh150 THB-230/sh160 XNG-105/sh030 XNG-105/sh040 … |
| prop\_switch\_stand | v005#1 | v003 | v006#1 | 4 | 4 | v004#1: YRD-120/sh090; v006#1: YRD-120/sh020 YRD-120/sh060 YRD-120/sh100 |
| prop\_eot\_device | v004#1 | v002 | v005#1 | 1 | 1 | v003#1: THB-110/sh080 |
| prop\_lantern | v003#1 | v003 | v005#1 | 2 | 1 | v002#1: YRD-120/sh050 |
| loco\_btn4400 | v020#1 | v019 | v022#1 | 21 | 22 | v019#1: SIG-140/sh040 XNG-105/sh030; v021#1: SIG-101/sh010 SIG-101/sh070 SIG-101/sh090 SIG-101/sh120 SIG-140/sh120 SIG-145L/sh010 SIG-145L/sh030 SIG-145L/sh040 SIG-145L/sh060 SIG-220/sh060 SIG-220/sh120 SIG-220/sh140 THB-230/sh040 THB-230/sh050 THB-230/sh120 THB-230/sh130 THB-230/sh150 … |
| car\_tank\_117 | v006#1 | v005 | v010#1 | 7 | 14 | v005#1: XNG-105/sh030; v007#1: THB-230/sh070; v008#1: SIG-140/sh120 SIG-145L/sh010 SIG-220/sh070; v009#1: SIG-101/sh090 SIG-145L/sh040 SIG-220/sh040 SIG-220/sh140 THB-230/sh130 THB-230/sh150; v010#1: SIG-101/sh120 SIG-145L/sh060 THB-230/sh050 |
| car\_boxcar\_60 | v008#1 | v006 | v010#1 | 31 | 12 | v006#1: THB-110/sh010; v007#1: SIG-101/sh070 SIG-140/sh030 THB-110/sh030 THB-110/sh080 THB-110/sh140 THB-230/sh010; v009#1: YRD-120/sh070; v010#1: SIG-145L/sh060 SIG-220/sh060 YRD-120/sh060 YRD-120/sh110 |
| car\_gondola | v008#1 | v007 | v009#1 | 14 | 6 | v007#1: SIG-140/sh070 SIG-145L/sh030 YRD-120/sh050; v009#1: SIG-220/sh060 THB-230/sh050 YRD-120/sh110 |
| truck\_100t | v006#1 | v004 | v007#1 | 27 | 16 | v004#1: XNG-105/sh030; v005#1: SIG-101/sh090 SIG-140/sh050 SIG-140/sh070; v007#1: SIG-101/sh010 SIG-101/sh070 SIG-101/sh120 SIG-145L/sh030 SIG-145L/sh060 SIG-220/sh060 SIG-220/sh120 SIG-220/sh140 THB-230/sh050 THB-230/sh120 THB-230/sh130 YRD-120/sh110 |
| engineer\_f | v005#1 | v005 | v007#1 | 45 | 6 | v004#1: SIG-220/sh140 XNG-105/sh080; v006#1: SIG-145L/sh060 THB-230/sh030 THB-230/sh080 YRD-120/sh110 |
| mtl\_library | v009#1 | v009 | v011#1 | 43 | 59 | v008#1: SIG-101/sh130 SIG-140/sh010 XNG-105/sh030 XNG-105/sh070 YRD-120/sh010; v010#1: SIG-101/sh060 SIG-101/sh070 SIG-101/sh090 SIG-101/sh110 SIG-140/sh110 SIG-140/sh120 SIG-145L/sh010 SIG-145L/sh030 SIG-145L/sh040 SIG-145L/sh070 SIG-220/sh020 SIG-220/sh040 SIG-220/sh080 SIG-220/sh090 … |
| hud\_lowerthird | v004#1 | v004 | v004#1 | 8 | 3 | v003#1: SIG-145L/sh060 THB-110/sh110 YRD-120/sh070 |
| car\_covhopper | v011#1 | - | v013#1 | 12 | 21 | v008#1: XNG-105/sh030; v010#1: SIG-101/sh030; v012#1: SIG-140/sh120 SIG-220/sh140 THB-110/sh030 THB-110/sh050 YRD-120/sh020 YRD-120/sh040 YRD-120/sh050 YRD-120/sh090 YRD-120/sh140; v013#1: SIG-101/sh010 SIG-101/sh120 SIG-220/sh120 THB-110/sh040 THB-230/sh120 THB-230/sh130 YRD-120/sh030 … |
| conductor\_m | v015#1 | - | v015#1 | 13 | 0 | - |
| env\_crossing\_cr9 | v008#1 | - | v009#1 | 4 | 6 | v005#1: XNG-105/sh030; v007#1: XNG-105/sh010 XNG-105/sh050 XNG-105/sh090 XNG-105/sh100; v009#1: XNG-105/sh040 |
| env\_judith\_gap | v010#1 | - | v010#1 | 4 | 4 | v008#1: SIG-145L/sh030; v009#1: SIG-145L/sh010 SIG-145L/sh040 SIG-145L/sh070 |
| env\_main\_prairie | v009#1 | - | v010#1 | 10 | 16 | v006#1: SIG-101/sh030 SIG-101/sh130 SIG-140/sh050; v007#1: SIG-101/sh040 SIG-101/sh050 SIG-101/sh080 SIG-101/sh100 SIG-140/sh010 SIG-140/sh040 SIG-140/sh060 SIG-140/sh070 SIG-140/sh080 SIG-140/sh100; v008#1: SIG-101/sh020 SIG-140/sh030 SIG-140/sh120 |
| env\_siding\_std | v006#1 | - | v007#1 | 7 | 7 | v005#1: SIG-220/sh070 SIG-220/sh100; v007#1: SIG-220/sh030 SIG-220/sh050 SIG-220/sh060 SIG-220/sh120 SIG-220/sh130 |
| flagger\_m | v008#1 | - | v010#1 | 4 | 4 | v007#1: XNG-105/sh100; v009#1: XNG-105/sh020 XNG-105/sh060 XNG-105/sh070 |
| fog\_profile | v004#1 | - | v002#1 | 9 | 1 | v003#1: SIG-220/sh040 |
| gnd\_snowpack | v007#1 | - | v009#1 | 4 | 0 | - |
| gobo\_clouds | v004#1 | - | v006#1 | 11 | 6 | v003#1: SIG-101/sh110 THB-110/sh110; v006#1: SIG-145L/sh050 SIG-145L/sh060 SIG-145L/sh080 THB-230/sh050 |
| hdri\_dusk\_rimrock | v003#2 | - | v003#2 | 6 | 6 | v003#1: SIG-101/sh130 SIG-140/sh040 SIG-220/sh100 THB-230/sh070 THB-230/sh160 XNG-105/sh100 |
| loco\_btn4400\_cab | v012#2 | - | v012#2 | 6 | 3 | v012#1: SIG-140/sh010 SIG-220/sh030 THB-230/sh120 |
| prop\_crossbuck | v007#1 | - | v008#1 | 6 | 4 | v003#1: XNG-105/sh030; v004#1: XNG-105/sh100; v005#1: XNG-105/sh050; v006#1: XNG-105/sh090 |
| prop\_crossing\_gate | v010#1 | - | v011#1 | 6 | 4 | v007#1: XNG-105/sh030; v008#1: XNG-105/sh090; v009#1: XNG-105/sh050 XNG-105/sh100 |
| prop\_mile\_post | v010#1 | - | v010#1 | 26 | 10 | v007#1: SIG-101/sh100; v008#1: SIG-140/sh070; v009#2: SIG-101/sh020 SIG-101/sh050 SIG-101/sh120 SIG-101/sh130 SIG-140/sh040 SIG-140/sh060 SIG-220/sh100 SIG-220/sh130 |
| prop\_signal\_bungalow | v004#1 | - | v005#1 | 14 | 10 | v003#1: SIG-101/sh110; v005#1: SIG-101/sh070 SIG-140/sh110 SIG-145L/sh070 SIG-145L/sh080 SIG-220/sh020 SIG-220/sh050 SIG-220/sh060 SIG-220/sh110 THB-230/sh150 |
| sig\_dwarf\_lh | v005#1 | - | v005#1 | 2 | 1 | v004#1: SIG-140/sh100 |
| sig\_mast\_2hd | v008#1 | - | v009#1 | 27 | 9 | v009#1: SIG-101/sh080 SIG-140/sh040 SIG-140/sh090 SIG-220/sh020 SIG-220/sh050 SIG-220/sh060 SIG-220/sh100 SIG-220/sh130 THB-230/sh150 |
| terr\_prairie\_base | v009#1 | - | v010#1 | 25 | 33 | v007#1: SIG-101/sh030 SIG-101/sh100 XNG-105/sh030; v008#1: SIG-101/sh040 SIG-101/sh050 SIG-101/sh080 SIG-101/sh090 SIG-101/sh130 SIG-140/sh040 SIG-140/sh050 SIG-140/sh060 SIG-140/sh070 SIG-140/sh100 SIG-140/sh110 SIG-145L/sh040 SIG-145L/sh070 SIG-220/sh100 SIG-220/sh140 XNG-105/sh050 XNG-105/sh070 … |
| veg\_cottonwood | v008#1 | - | v012#1 | 15 | 36 | v009#1: SIG-101/sh020 SIG-101/sh080 SIG-140/sh010 SIG-140/sh020 SIG-140/sh030 SIG-140/sh090 XNG-105/sh020 XNG-105/sh070 XNG-105/sh080; v011#1: SIG-101/sh060 SIG-101/sh090 SIG-101/sh110 SIG-101/sh120 SIG-140/sh110 SIG-140/sh120 SIG-145L/sh010 SIG-145L/sh020 SIG-145L/sh040 SIG-145L/sh070 … |
| veh\_pickup\_hirail | v006#1 | - | v006#1 | 2 | 0 | - |
| Not pinned |   |   |   |   |   | prop\_derail\_hb and hdri\_night\_yard are published but no shot in this release refers to them. See Open points for the derail. |

**Sheet: Render plan**

| 31 render jobs in run order |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours are what each approved job burned. Start and end assume every Arnold seat in use and 15 percent lost to crashes and requeues. Failed frames are requeued, not whole shots. |   |   |   |   |   |   |   |   |   |   |   |
| Submit from the lock, never from the scene file. Most scene files say latest, and latest today would bring in the 2027 livery, the new mast where it does not belong, and the brighter dusk sky. |   |   |   |   |   |   |   |   |   |   |   |
| CR-132 runs before most of CR-124 although it ranks below it. Both are in. If the farm falls behind, the nine remaining CR-124 shots can be held back cleanly; a half-finished fog change cannot, because five fog shots carry the new signal. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Start | End | Shot | New render | Frames | Node-hours | Running total | Requests | Why it has to be rendered | Changes from the approved render, and what to check | Reviewed by |
| CR-118, not in fog |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Fri 9/18 18:00 | Fri 9/18 22:19 | SIG-101/sh080 | r004 | 1001-1236 | 125.2 | 125.2 | CR-118 | Approved render has one signal layer for both heads, so they cannot be split in comp | sig\_mast\_2hd v009#1. Only the Advance Approach mast flashes. Approach and Stop unchanged. | J. Jackson |
| 2 | Fri 9/18 22:19 | Sat 9/19 02:02 | SIG-140/sh040 | r003 | 1001-1192 | 107.2 | 232.4 | CR-118 | Separate head layers were deleted September 5 (approved by June 30) | sig\_mast\_2hd v009#1. Dusk sky stays v003#1 and locomotive stays v019. SIG-145L keeps the old r002. | J. Jackson |
| 3 | Sat 9/19 02:02 | Sat 9/19 04:11 | SIG-140/sh090 | r003 | 1001-1118 | 62.2 | 294.6 | CR-118 | No signal layers were ever written | sig\_mast\_2hd v009#1. | J. Jackson |
| 4 | Sat 9/19 04:11 | Sat 9/19 08:28 | THB-230/sh150 | r003 | 1001-1228 | 123.6 | 418.2 | CR-118 | No signal layers were ever written | sig\_mast\_2hd v009#1. Signal is small and far off. Confirm the flash reads. | J. Jackson |
| CR-118 and CR-132, fog shots with Advance Approach |   |   |   |   |   |   |   |   |   |   |   |
| 5 | Sat 9/19 08:28 | Sat 9/19 12:06 | SIG-220/sh020 | r003 | 1001-1154 | 104.9 | 523.1 | CR-118, CR-132 | Fog change needs a render, so the new mast goes in with it | sig\_mast\_2hd v009#1; fog\_profile v004#1. Description says the mast emerges at 600 ft. Thinner fog shows it sooner. Rules to confirm the distance still holds. | J. Jackson |
| 6 | Sat 9/19 12:06 | Sat 9/19 16:36 | SIG-220/sh060 | r006 | 1001-1208 | 130.5 | 653.6 | CR-118, CR-132 | Approved render has one signal layer for both heads, so they cannot be split in comp | sig\_mast\_2hd v009#1; fog\_profile v004#1. Back on Arnold 7.4.2.0: worst firefly shot in the test (about 60 a frame). First call on the spare comp slot. | J. Jackson |
| 7 | Sat 9/19 16:36 | Sat 9/19 19:23 | SIG-220/sh100 | r003 | 1001-1132 | 80.3 | 733.9 | CR-118, CR-132 | Separate head layers were deleted September 5 (approved by June 30) | sig\_mast\_2hd v009#1; fog\_profile v004#1. Dusk sky stays v003#1. | J. Jackson |
| 8 | Sat 9/19 19:23 | Sun 9/20 00:16 | SIG-220/sh050 | r004 | 1001-1208 | 140.9 | 874.8 | CR-118, CR-132 | Fog change needs a render, so the new mast goes in with it | sig\_mast\_2hd v009#1; fog\_profile v004#1. Back on Arnold 7.4.2.0: expect fireflies and fog about 2 percent darker than the approved look. | J. Jackson |
| 9 | Sun 9/20 00:16 | Sun 9/20 04:53 | SIG-220/sh130 | r004 | 1001-1196 | 133.6 | 1008.4 | CR-118, CR-132 | Fog change needs a render, so the new mast goes in with it | sig\_mast\_2hd v009#1; fog\_profile v004#1. | J. Jackson |
| CR-127, fills the gap before the Sunday outage |   |   |   |   |   |   |   |   |   |   |   |
| 10 | Sun 9/20 04:53 | Sun 9/20 05:15 | THB-230/sh070 | r003 | 1131-1150 | 10.4 | 1018.8 | CR-127 | Frames past f1130 do not exist | Dusk sky v003#1, locomotive v020. Copy f1001-1130 from r002 unchanged. Check the join at f1130/1131. | J. Jackson |
| CR-136, no cloth needed |   |   |   |   |   |   |   |   |   |   |   |
| 11 | Sun 9/20 14:00 | Sun 9/20 16:21 | THB-110/sh020 | r003 | 1001-1184 | 68.1 | 1086.9 | CR-136 | Gauge face is in the render | loco\_btn4400\_cab v012#2. Cab goes from v011 to v012#2, so the gauge faces are also sharper. Gauge reads 90 in release. | J. Jackson |
| 12 | Sun 9/20 16:21 | Sun 9/20 19:23 | THB-110/sh070 | r004 | 1001-1192 | 87.7 | 1174.6 | CR-136 | Gauge face is in the render | loco\_btn4400\_cab v012#2. Check the gauge shows the reduction correctly from 90. | J. Jackson |
| 13 | Sun 9/20 19:23 | Sun 9/20 22:23 | THB-230/sh030 | r003 | 1001-1200 | 86.6 | 1261.2 | CR-136 | Gauge face is in the render | loco\_btn4400\_cab v012#2. Gauge reads 90. | J. Jackson |
| CR-132, rest of the fog, overnight |   |   |   |   |   |   |   |   |   |   |   |
| 14 | Sun 9/20 22:23 | Mon 9/21 01:36 | SIG-220/sh010 | r004 | 1001-1140 | 93 | 1354.2 | CR-132 | Fog is in the render | fog\_profile v004#1. | J. Jackson |
| 15 | Mon 9/21 01:36 | Mon 9/21 05:56 | SIG-220/sh040 | r005 | 1001-1186 | 125.1 | 1479.3 | CR-132 | Fog is in the render | fog\_profile v003#1. fog\_profile v003 (old v001 profile at 0.7), not v004. | J. Jackson |
| 16 | Mon 9/21 05:56 | Mon 9/21 10:10 | SIG-220/sh120 | r005 | 1001-1208 | 122.7 | 1602 | CR-132 | Fog is in the render | fog\_profile v004#1. | J. Jackson |
| CR-129 and the fourth CR-136 shot, after cloth is checked Monday morning |   |   |   |   |   |   |   |   |   |   |   |
| 17 | Mon 9/21 10:10 | Mon 9/21 14:31 | YRD-120/sh040 | r005 | 1001-1180 | 125.7 | 1727.7 | CR-129, CR-124 | Body motion and cloth change | conductor\_m v015#1; anim\_YRD-120\_sh040 v004#1; cfx\_YRD-120\_sh040 v003#1. Car is stopped before he steps off. | K. Little |
| 18 | Mon 9/21 14:31 | Mon 9/21 17:08 | YRD-120/sh050 | r003 | 1001-1114 | 75.3 | 1803 | CR-129, CR-124 | Body motion and cloth change | conductor\_m v015#1; anim\_YRD-120\_sh050 v004#1; cfx\_YRD-120\_sh050 v004#1. Three points of contact throughout. | K. Little |
| 19 | Mon 9/21 17:08 | Mon 9/21 21:16 | YRD-120/sh090 | r003 | 1001-1188 | 110 | 1913 | CR-129, CR-124 | Body motion and cloth change | conductor\_m v015#1; anim\_YRD-120\_sh090 v006#1; cfx\_YRD-120\_sh090 v005#1. Car is stopped before he steps off. | K. Little |
| 20 | Mon 9/21 21:16 | Tue 9/22 01:12 | THB-110/sh050 | r004 | 1001-1172 | 83.4 | 1996.4 | CR-136, CR-124 | Gauge face is in the render | loco\_btn4400\_cab v012#2; conductor\_m v015#1; cfx\_THB-110\_sh050 v006#1. Gauge reads 90. Collar does not break through. Check that he says 90 in the narration. | J. Jackson, K. Little |
| CR-132, last two |   |   |   |   |   |   |   |   |   |   |   |
| 21 | Tue 9/22 01:12 | Tue 9/22 08:14 | SIG-220/sh030 | r004 | 1001-1212 | 151.4 | 2147.8 | CR-132 | Fog is in the render | fog\_profile v004#1. | J. Jackson |
| 22 | Tue 9/22 08:14 | Tue 9/22 13:59 | SIG-220/sh110 | r003 | 1001-1242 | 166.3 | 2314.1 | CR-132 | Fog is in the render | fog\_profile v004#1. | J. Jackson |
| CR-124, remaining nine |   |   |   |   |   |   |   |   |   |   |   |
| 23 | Tue 9/22 13:59 | Tue 9/22 17:09 | YRD-120/sh020 | r005 | 1001-1152 | 91.4 | 2405.5 | CR-124 | Cloth and rig change | conductor\_m v015#1; cfx\_YRD-120\_sh020 v004#1. Collar stays outside the jaw when he looks down. | K. Little |
| 24 | Tue 9/22 17:09 | Tue 9/22 20:32 | YRD-120/sh030 | r004 | 1001-1154 | 93.6 | 2499.1 | CR-124 | Cloth and rig change | conductor\_m v015#1; cfx\_YRD-120\_sh030 v006#1. Collar stays outside the jaw when he looks down. | K. Little |
| 25 | Tue 9/22 20:32 | Wed 9/23 00:46 | YRD-120/sh060 | r004 | 1001-1132 | 89.9 | 2589 | CR-124 | Cloth and rig change | conductor\_m v015#1; cfx\_YRD-120\_sh060 v006#1. Collar stays outside the jaw when he looks down. | K. Little |
| 26 | Wed 9/23 00:46 | Wed 9/23 07:06 | YRD-120/sh100 | r005 | 1001-1202 | 134.5 | 2723.5 | CR-124 | Cloth and rig change | conductor\_m v015#1; cfx\_YRD-120\_sh100 v005#1. Collar stays outside the jaw when he looks down. | K. Little |
| 27 | Wed 9/23 07:06 | Wed 9/23 11:19 | YRD-120/sh130 | r004 | 1001-1184 | 115.3 | 2838.8 | CR-124 | Cloth and rig change | conductor\_m v015#1; cfx\_YRD-120\_sh130 v003#1. Collar stays outside the jaw when he looks down. | K. Little |
| 28 | Wed 9/23 11:19 | Wed 9/23 16:24 | THB-110/sh030 | r005 | 1001-1226 | 146.8 | 2985.6 | CR-124 | Cloth and rig change | conductor\_m v015#1; cfx\_THB-110\_sh030 v006#1. Collar stays outside the jaw when he looks down. | J. Jackson, K. Little |
| 29 | Wed 9/23 16:24 | Wed 9/23 21:21 | THB-110/sh040 | r005 | 1001-1204 | 132.7 | 3118.3 | CR-124 | Cloth and rig change | conductor\_m v015#1; cfx\_THB-110\_sh040 v005#1. Collar stays outside the jaw when he looks down. | J. Jackson, K. Little |
| 30 | Wed 9/23 21:21 | Thu 9/24 02:10 | THB-110/sh080 | r003 | 1001-1156 | 102.2 | 3220.5 | CR-124 | Cloth and rig change | conductor\_m v015#1; cfx\_THB-110\_sh080 v006#1. Collar stays outside the jaw when he looks down. | J. Jackson, K. Little |
| 31 | Thu 9/24 02:10 | Thu 9/24 08:22 | THB-110/sh090 | r004 | 1001-1190 | 134.6 | 3355.1 | CR-124 | Cloth and rig change | conductor\_m v015#1; cfx\_THB-110\_sh090 v004#1. Collar stays outside the jaw when he looks down. | J. Jackson, K. Little |
|   |   |   | Total |   |   | 3355.1 |   |   |   |   |   |

**Sheet: Sims and publishes**

| Cloth sims and versions still to be published |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One sim per FX node, no Arnold seats. Sims do not checkpoint and anything running Sunday at 06:00 is killed, so the first ten end by 00:36. Each could overrun by 17 percent and still clear. All 13 will not fit before the outage with any margin, so the three shortest after that start Sunday at 14:00. |   |   |   |   |   |   |   |
| Node | Shot | Cache | Made from | Hours | Start | End | Note |
| FX 1 | THB-110/sh040 | cfx\_THB-110\_sh040 | anim\_THB-110\_sh040 v002, conductor\_m v015 | 18.9 | Fri 9/18 18:00 | Sat 9/19 12:54 | New version v005 |
| FX 1 | YRD-120/sh030 | cfx\_YRD-120\_sh030 | anim\_YRD-120\_sh030 v005, conductor\_m v015 | 10.7 | Sat 9/19 12:54 | Sat 9/19 23:36 | New version v006 |
| FX 2 | YRD-120/sh040 | cfx\_YRD-120\_sh040 | anim\_YRD-120\_sh040 v004, conductor\_m v015 | 12.3 | Fri 9/18 18:00 | Sat 9/19 06:18 | New version v003. CR-129: new motion, so the sim time is an estimate. |
| FX 2 | YRD-120/sh020 | cfx\_YRD-120\_sh020 | anim\_YRD-120\_sh020 v002, conductor\_m v015 | 17.1 | Sat 9/19 06:18 | Sat 9/19 23:24 | New version v004 |
| FX 3 | YRD-120/sh090 | cfx\_YRD-120\_sh090 | anim\_YRD-120\_sh090 v006, conductor\_m v015 | 13.7 | Fri 9/18 18:00 | Sat 9/19 07:42 | New version v005. CR-129: new motion, so the sim time is an estimate. |
| FX 3 | THB-110/sh030 | cfx\_THB-110\_sh030 | anim\_THB-110\_sh030 v003, conductor\_m v015 | 12 | Sat 9/19 07:42 | Sat 9/19 19:42 | New version v006 |
| FX 4 | YRD-120/sh050 | cfx\_YRD-120\_sh050 | anim\_YRD-120\_sh050 v004, conductor\_m v015 | 9.1 | Fri 9/18 18:00 | Sat 9/19 03:06 | New version v004. CR-129: new motion, so the sim time is an estimate. |
| FX 4 | THB-110/sh050 | cfx\_THB-110\_sh050 | anim\_THB-110\_sh050 v004, conductor\_m v015 | 11.6 | Sat 9/19 03:06 | Sat 9/19 14:42 | New version v006 |
| FX 4 | THB-110/sh090 | cfx\_THB-110\_sh090 | anim\_THB-110\_sh090 v005, conductor\_m v015 | 9.9 | Sat 9/19 14:42 | Sun 9/20 00:36 | New version v004 |
| FX 1 | YRD-120/sh130 | cfx\_YRD-120\_sh130 | anim\_YRD-120\_sh130 v002, conductor\_m v015 | 8.3 | Sun 9/20 14:00 | Sun 9/20 22:18 | New version v003 |
| FX 2 | THB-110/sh080 | cfx\_THB-110\_sh080 | anim\_THB-110\_sh080 v002, conductor\_m v015 | 8 | Sun 9/20 14:00 | Sun 9/20 22:00 | New version v006 |
| FX 3 | YRD-120/sh060 | cfx\_YRD-120\_sh060 | anim\_YRD-120\_sh060 v005, conductor\_m v015 | 6.9 | Sun 9/20 14:00 | Sun 9/20 20:54 | New version v006 |
| FX 4 | YRD-120/sh100 | cfx\_YRD-120\_sh100 | anim\_YRD-120\_sh100 v002, conductor\_m v015 | 6.2 | Sun 9/20 14:00 | Sun 9/20 20:12 | New version v005 |
| Total |   |   |   | 144.7 |   |   |   |
| Publish | Item | New version | Made from | Used by | Owner | Needed by | Note |
| 1 | fog\_profile | v003 | v001 with density multiplier 0.7 | 1 shot | Soo-ah Walker | Fri 9/18 15:00 | SIG-220/sh040 only. Published first so that v004 is the newest. |
| 2 | fog\_profile | v004 | v002 with density multiplier 0.7 | 9 shots | Soo-ah Walker | Fri 9/18 15:00 | The other nine fog shots. |
| 3 | 13 cloth caches | see above | sims above | 13 shots | Maria Huang | Mon 9/21 10:00 | Look at the CR-129 caches first. They render from Mon 10:10. No need to work Sunday. |
| - | Already in the depot |   |   |   |   |   | sig\_mast\_2hd v009, conductor\_m v015, anim\_YRD-120\_sh040 v004, sh050 v004, sh090 v006, loco\_btn4400\_cab v012#2. |

**Sheet: Comp plan**

| Comps |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Soo-ah and Gloria can change two scripts each a day on Friday, Monday, Tuesday and Wednesday: 16 slots, 15 used. Rule work goes first. |   |   |   |   |   |   |   |
| Flash recipe: new picture = RGBA\_default + RGBA\_sigUpper x flash, with RGBA\_sigLower left out. At 24 fps, 60 a minute is a 24-frame cycle: 12 frames lit, 12 dark, hard on and off. Start and timing should match sig\_mast\_2hd v009. Work in ACEScg before the view transform. Glow on the ground and in … |   |   |   |   |   |   |   |
| Day | Artist | Shot | Render | New comp | Request | Change | Check |
| Fri 9/18 | Soo-ah | SIG-140/sh100 | r002 | c003 | New, Rule 1.31 | Super: 20 MPH to 15 MPH | Only RGBA survives for this render. If the script reads another layer, re-render it (71.6 node-hours, inside the 126.5 left). |
| Fri 9/18 | Soo-ah | YRD-120/sh010 | r004 | c003 | New, Rule 1.31 | Super: 20 MPH to 15 MPH | - |
| Fri 9/18 | Gloria | SIG-101/sh030 | r003 | c004 | CR-118 | Flash recipe | Rules to look at this one first; the rest follow it. |
| Fri 9/18 | Gloria | SIG-140/sh030 | r003 | c003 | CR-118 | Flash recipe | SIG-145L keeps the old c002. Do not repoint it. |
| Mon 9/21 | Soo-ah | SIG-145L/sh060 | r003 | c007 | New, Rule 1.31 | Super: 20 MPH to 15 MPH | Speed only. Signals in this module do not change. |
| Mon 9/21 | Soo-ah | SIG-101/sh120 | r004 | c004 | CR-118 | Flash recipe | Recap shot, not on the filed CR-118 list. |
| Mon 9/21 | Gloria | SIG-101/sh050 | r002 | c005 | CR-118 | Flash recipe | Approved June 18, but SIG-101 was on the hold list, so the layers are there. |
| Mon 9/21 | Gloria | SIG-140/sh060 | r003 | c006 | CR-118 | Flash recipe | Approved July 1, one day after the cleanup cut-off. |
| Tue 9/22 | Soo-ah | SIG-101/sh020 | r003 | c006 | CR-133 | Spelling: APPROACH | - |
| Tue 9/22 | Soo-ah | SIG-140/sh020 | r002 | c007 | CR-133 | Spelling: APPROACH | See whether the map graphic draws Advance Approach as yellow over yellow. If it does, fix it here under CR-118. |
| Tue 9/22 | Gloria | SIG-140/sh110 | r003 | c003 | CR-118 | Flash recipe on one signal of two: RGBA\_default + A\_upper x flash + B\_upper + B\_lower, with A\_lower left out | Assumes A is the Advance Approach mast and B is Approach. Look before starting. B must not flash. |
| Tue 9/22 | Gloria | XNG-105/sh080 | r002 | c007 | CR-118 | Flash recipe | Intermediate signal at left. Crossing flashers unchanged. |
| Wed 9/23 | Soo-ah | THB-110/sh110 | r003 | c005 | CR-133 | Spelling: REDUCTION | Only RGBA survives. Open the script Friday. If it needs other layers, put the correction over the approved comp. |
| Wed 9/23 | Gloria | THB-230/sh040 | r003 | c005 | CR-127 | Extend cut out from f1128 to f1134 | Two spare frames left after this. |
| Wed 9/23 | Gloria | THB-230/sh070 | r003 | c004 | CR-127 | Extend cut out from f1122 to f1142 | Uses new r003. Check brightness across f1130/1131. |
| Wed 9/23 | Soo-ah | Spare slot |   |   |   | Fireflies in SIG-220/sh060 or sh050, or a correction from review |   |
| Unattended re-comps: same script on the new render, on the spare CPU boxes, as each render finishes (30) |   |   |   |   |   |   |   |
|   |   | CR-118 |   |   |   | SIG-101/sh080 r004 to c007; SIG-140/sh040 r003 to c006; SIG-140/sh090 r003 to c007; THB-230/sh150 r003 to c004 |   |
|   |   | CR-118 and CR-132 |   |   |   | SIG-220/sh020 r003 to c007; SIG-220/sh060 r006 to c005; SIG-220/sh100 r003 to c007; SIG-220/sh050 r004 to c004; SIG-220/sh130 r004 to c007 |   |
|   |   | CR-136 |   |   |   | THB-110/sh020 r003 to c004; THB-110/sh070 r004 to c003; THB-230/sh030 r003 to c003 |   |
|   |   | CR-132 |   |   |   | SIG-220/sh010 r004 to c006; SIG-220/sh040 r005 to c006; SIG-220/sh120 r005 to c004 |   |
|   |   | CR-129 and the fourth CR-136 shot |   |   |   | YRD-120/sh040 r005 to c006; YRD-120/sh050 r003 to c006; YRD-120/sh090 r003 to c006; THB-110/sh050 r004 to c007 |   |
|   |   | CR-132 |   |   |   | SIG-220/sh030 r004 to c005; SIG-220/sh110 r003 to c007 |   |
|   |   | CR-124 |   |   |   | YRD-120/sh020 r005 to c006; YRD-120/sh030 r004 to c004; YRD-120/sh060 r004 to c003; YRD-120/sh100 r005 to c006; YRD-120/sh130 r004 to c005; THB-110/sh030 r005 to c005; THB-110/sh040 r005 to c003; THB-110/sh080 r003 to c005; THB-110/sh090 r004 to c003 |   |

**Sheet: Hours**

| Farm hours |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One render node takes one of the 34 Arnold seats, so nodes above 34 sit idle. Glenda asks us to book no more than 85 percent. |   |   |   |   |   |   |   |
| Arnold seats |   |   |   |   |   | 34 |   |
| Share we may book |   |   |   |   |   | 0.85 |   |
| Block | From | To | Hours | Nodes offered | Nodes usable | Node-hours |   |
| Friday | Fri 9/18 18:00 | Sun 9/20 06:00 | 36 | 48 | 34 | 1224 |   |
| Sunday | Sun 9/20 14:00 | Mon 9/21 08:00 | 18 | 48 | 34 | 612 |   |
| Monday | Mon 9/21 08:00 | Mon 9/21 20:00 | 12 | 40 | 34 | 408 |   |
| Monday night | Mon 9/21 20:00 | Tue 9/22 08:00 | 12 | 25 | 25 | 300 |   |
| Tuesday | Tue 9/22 08:00 | Tue 9/22 20:00 | 12 | 40 | 34 | 408 |   |
| Tuesday night | Tue 9/22 20:00 | Wed 9/23 08:00 | 12 | 25 | 25 | 300 |   |
| Wednesday | Wed 9/23 08:00 | Wed 9/23 20:00 | 12 | 40 | 34 | 408 |   |
| Wednesday night | Wed 9/23 20:00 | Thu 9/24 08:00 | 12 | 25 | 25 | 300 |   |
| Thursday | Thu 9/24 08:00 | Thu 9/24 12:00 | 4 | 40 | 34 | 136 |   |
| Sunday 06:00 to 14:00 | Sun 9/20 06:00 | Sun 9/20 14:00 | 8 | 0 | 0 | 0 | Power work |
| Total |   |   | 138 |   |   | 4096 |   |
| Most we should book |   |   |   |   |   | 3481.6 |   |
| Request, in order of admission | Full cost | Already counted | Added | Running total | Left | In or out | Note |
| CR-118, shots that must be rendered | 629 | 0 | 629 | 629 | 2852.6 | IN | SIG-101 sh080, SIG-140 sh040 sh090, THB-230 sh150, SIG-220 sh060 sh100 |
| New, Rule 1.31 supers | 0 | 0 | 0 | 629 | 2852.6 | IN | Comp only |
| CR-129 | 311 | 0 | 311 | 940 | 2541.6 | IN |   |
| CR-136 | 325.8 | 0 | 325.8 | 1265.8 | 2215.8 | IN |   |
| CR-124 (priority 1) | 1435.4 | 394.4 | 1041 | 2306.8 | 1174.8 | IN | Four shots shared with CR-129 and CR-136 |
| CR-132 (priority 2) | 1248.7 | 210.8 | 1037.9 | 3344.7 | 136.9 | IN | SIG-220 sh060 and sh100 shared with CR-118. Takes in the other three Advance Approach fog shots. |
| CR-135 (priority 3) | 172.1 | 0 | 172.1 | 3344.7 | 136.9 | OUT | One shot, sh070. Short by 35.2. |
| CR-127 (priority 4) | 10.4 | 0 | 10.4 | 3355.1 | 126.5 | IN | 20 frames |
| CR-133 (priority 6) | 0 | 0 | 0 | 3355.1 | 126.5 | IN | Comp only |
| CR-123 (priority 9) | 4335.9 | 0 | 4335.9 | 3355.1 | 126.5 | OUT | 43 shots |
| If needed: Re-render YRD-120/sh110 instead of a variance | 218.4 |   |   |   |   |   | More than is left, so the variance is the only way to keep CR-132. |
| If needed: Re-render SIG-140/sh100 if its comp needs lost layers | 71.6 |   |   |   |   |   | Fits. Takes first call on what is left. |
| If needed: Re-render THB-110/sh110 for the same reason | 74.7 |   |   |   |   |   | Does not fit on top of SIG-140/sh100. Patch the approved comp instead. |

**Sheet: Calendar**

| Day by day |   |   |   |
|---|---|---|---|
| Walter is out from Wednesday. Someone has to own the queue, including the weekend. That name is not in the folder and needs to come from Debra on Thursday. |   |   |   |
| Day | Farm | People | Review and checkpoints |
| Thu 9/17 | - | Before 1:00 PM: Rules signs CR-118, CR-136 and the new Rule 1.31 request. Safety signs CR-129.<br>1:00 PM: board.<br>After: publish the two fog\_profile versions, release the CR-129 animation, open the SIG-140/sh100 and THB-110/sh110 scripts on RGBA-only renders. | Name who runs the queue. |
| Fri 9/18 | 18:00 window opens. Renders start with CR-118. Ten cloth sims start. | Four comps. Test single frames at the workstations before 15:00: new mast lit and dark, fog at 0.7 on SIG-220/sh020, cab gauge at 90. | Rules looks at the fog frame and the flash before 18:00. 1,248.7 node-hours of fog shots rest on that one number. |
| Sat 9/19 | CR-118 done outside fog by 08:28, then five fog shots. | Queue watch. | - |
| Sun 9/20 | Renders clear by 05:15. Off 06:00 to 14:00. Restart with CR-136, then fog. Last three cloth sims end by 22:18. | Queue watch. Restart at 14:00. | - |
| Mon 9/21 | Fog until 10:10, then CR-129 and THB-110/sh050 through the night. | Maria checks cloth by 10:00. Four comps. | Review: ten weekend renders, CR-136, Friday comps. Anything rejected now can still be redone. |
| Tue 9/22 | Last two fog shots, then CR-124. | Four comps. | Review: CR-129, fog, Monday comps.<br>Checkpoint 08:00: the run should be at about 2,140 node-hours. If it is more than 100 behind, hold back the nine CR-124 shots not started and tell the board. The four conductor shots done for CR-129 and CR-136 would keep the collar fix. |
| Wed 9/23 | CR-124. | Three comps and one spare. | Review: the rest of the fog, Tuesday comps. |
| Thu 9/24 | Last render ends about 08:22. Farm goes back at 12:00. | Last unattended re-comps. | Review: CR-124, Wednesday comps. Nothing can be re-rendered after noon. |
| Fri 9/25 | - | Set the lock to released, with the date, once every render and comp in it is approved. | Final review. Any module with an unapproved rule shot is held. |
| Mon 9/28 | - | Modules go to the LMS. | - |
| Thu 10/1 | - | GO 26-09 takes effect at 00:01. | - |

**Sheet: Open points**

| Assumptions, gaps and things outside this plan |   |   |   |
|---|---|---|---|
|   | Point | Detail | Who |
| 1 | Narration and the LMS | The CM plan does not cover recorded audio, and it is not in the folder. If anyone says 20 miles an hour for Restricted Speed, yellow over yellow, or 110 pounds, it needs a re-record before October 1. Start with the three Rule 1.31 shots, SIG-101/sh060 and THB-110/sh050. | Leilani Davis, J. Jackson |
| 2 | Modules already released in 26.3 | HAZ-110, SWT-105 and EQP-115 are live. Nothing in the folder says whether they show Restricted Speed or Advance Approach. GO 26-09 Item 5 applies to them too. | J. Jackson |
| 3 | Yard limit signs | GO 26-09 Item 4 moves the Laurel yard limit to MP 15.6. The shot list mentions no yard limit sign, but SIG-101/sh010 and the YRD-120 shots are set in Laurel yard. Look before release. | J. Jackson |
| 4 | Fog distance | At 0.7 density you see roughly 1.4 times as far. SIG-220/sh020 is described as the mast emerging at 600 ft. If narration gives a distance, it may stop matching. | J. Jackson |
| 5 | YRD-120/sh070 car count | r004 is approved and is in the release. A later r005 was turned down on September 8 with the note "count in cars, not feet". No request covers it. If that is a safety point, it needs one; the shot costs about 77 node-hours and one comp. | K. Little |
| 6 | Renders nobody reviewed | SIG-101/sh090 r004 and SIG-220/sh060 r005 were never reviewed, so neither can be used (CM 6.3). sh090 stays on r003. sh060 becomes r006. | - |
| 7 | Derail missing from the export | YRD-120/sh120 is a close-up of a derail, but its export lists no prop\_derail\_hb. It may be built into the yard set. The render is approved and unchanged, so nothing is at risk now, but whoever rebuilds it later would be missing a pin. Same for the lantern in YRD-120/sh090, which is being … | Queue owner |
| 8 | Test environment | Three approved renders came from td\_test with Arnold 7.4.4.0. The farm log does not give its other packages. We assume mtoa and the rest matched production. Confirm for YRD-120/sh110 before the variance is filed. | Queue owner |
| 9 | Fog multiplier | We assume it lives in the published fog\_profile file. If Soo-ah sets it per shot instead, pin the new lighting files and leave fog\_profile at v002 (v001 in sh040). Hours do not change. | Soo-ah Walker |
| 10 | Comp numbers | Reserved as the next number after the approved one. SIG-220/sh060 skips c004 because the unreviewed r005 may have used it. | Comp artists |
| 11 | Hours for SIG-220 sh050 and sh060 | Taken from the approved jobs, which ran on 7.4.4.0. Their last runs on 7.4.2.0 were 145.6 and 130.2, so the estimate holds within 5 node-hours. | - |
| 12 | Crossing rule | The 3, 5 and 20 second minimums are 49 CFR 234.223 and 234.225, cited from memory. No copy is in the folder. Safety should confirm the citation before it goes in the minutes. | K. Little |
| 13 | UTC against Mountain time | The publish log is in UTC, the farm log in Mountain. Read without the six-hour shift, 19 items that said latest resolve to the wrong version, and 7 fixed references point to versions that did not exist yet. With the shift, all 1,591 references resolve. | - |
| 14 | Dusk sky, one number and two pictures | hdri\_dusk\_rimrock v003 was overwritten on July 22, half a stop brighter. Six shots were approved on #1 and six on #2. The lock keeps each as approved and names the revision on every pin, so a later resubmit cannot change the release. | - |
| 15 | Head layers for January | Judith Gap and Fromberg convert by about January 29, 2027, and SIG-145L will then need this same change. Ask Glenda to put SIG-145L sh020, sh030 and sh080 on the hold list before the next quarterly cleanup, or the cheap comp route is gone. sh050 and sh070 have no separate head layers and will need … | Glenda Gray |

## 26.4\_board\_memo.docx

[Open the file](output/26.4_board_memo.docx) · Word document, 39 KB

**Training modules, release 26.4: what we ask the board to approve**

To: Change Board From: Training Media pipeline desk September 16, 2026 For the vote on Thursday, September 17, 1:00 PM

**All eight modules can be ready for October 1 if the board approves the list below on Thursday.** That covers seven of the 13 open requests, one request nobody has filed yet, and one written exception. Three requests wait for a later release and three should be turned down. It is tight: the work uses all but 4 percent of the computer time we can safely book.

#### Please approve

Four of these change what people are taught, so Rules (Julie) or Safety (Kimberly) has to sign before the board votes.

| **Request**                                     | **What employees will see**                                                                                                                                                                               | **Sign first** |
|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| **CR-118 New Advance Approach signal**          | Flashing yellow over dark, in 16 shots. The request listed 13 and missed three. The Judith Gap and Fromberg module keeps yellow over yellow, because the General Order exempts those lines for now.       | Julie          |
| **Not yet filed Restricted Speed captions**     | Three captions still say 20 MPH. The General Order lowers the limit to 15 on October 1 on every subdivision, Judith Gap and Fromberg included. The wording for a request is in the workbook.              | Julie          |
| **CR-129 Getting off moving equipment**         | The conductor waits for the car to stop, and keeps three points of contact on the ladder. Three shots.                                                                                                    | Kimberly       |
| **CR-136 Brake pipe gauge**                     | The gauge reads 90 psi. The request says this is done. It is not: the model was fixed, but four finished shots still show 110.                                                                            | Julie          |
| **CR-124 Vest collar**                          | The collar no longer pokes through his chin. All 13 conductor shots.                                                                                                                                      | \-             |
| **CR-132 Fog**                                  | About a third thinner in all ten fog shots, so the signal can be picked out from the back of a room.                                                                                                      | \-             |
| **CR-127 Longer endings**                       | Two heavy-grade shots hold longer so the narration fits.                                                                                                                                                  | \-             |
| **CR-133 Spelling**                             | Three misspelled captions corrected.                                                                                                                                                                      | \-             |
| **Exception One yard shot (YRD-120, shot 110)** | No visible change. It was made with a newer version of the rendering software than the rest of the release, and our rules need the board to allow that in writing. Redoing it would push out the fog fix. | \-             |

#### What waits, and what to turn down

| **Request**                           | **Answer**      | **Why**                                                                                                                                                                                                                                                                                                            |
|---------------------------------------|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CR-135 Snow direction**             | Next release    | It misses by about 35 hours of computer time, after the requests the board ranked above it. In one shot the snow blows the opposite way from the other three. No rule depends on it.                                                                                                                               |
| **CR-126 Newer rendering software**   | Next release    | It changes the brightness of fog, so shots would not match unless all 102 were redone.                                                                                                                                                                                                                             |
| **CR-123 2027 paint scheme**          | Next release    | It needs more computer time than the whole window. The first repainted unit is not out until February.                                                                                                                                                                                                             |
| **CR-130 Shorten the crossing shot**  | Reject          | It was filed as cosmetic. It would show gates starting down 2 seconds after the lights, level 4 seconds before the train, with 17 seconds of warning. The federal minimums are 3, 5 and 20 (49 CFR 234; Kimberly, please confirm). The shot we have shows 3, 7 and 21 and is correct. Please record it as Class I. |
| **CR-121 Color settings for tablets** | Reject as filed | It was filed as display only, but it would also change how surfaces look in everything we redo. The tablet part can come back by itself.                                                                                                                                                                           |
| **CR-131 Delete old library files**   | Reject          | It would permanently delete files used by every shot in this release, and nearly everything the last release was built from.                                                                                                                                                                                       |

#### What we are risking

- **Review time is the biggest risk.** 45 shots need your approval. None of the 102 shots in this release was approved the first time it was shown. If they all reach you Thursday afternoon, September 24, there is no computer time left to fix anything. We ask Julie and Kimberly for a short review every morning, Monday, September 21 through Thursday, and a final look on Friday.

- **Rule changes have no backup.** If a signal or speed shot is not approved by Friday, September 25, its module has to stay off the LMS from October 1. Every module except Air Brake Tests has at least one. These shots go first for that reason.

- **There is little slack.** If the work falls behind by Tuesday morning, we will hold back the rest of the collar fix (CR-124). The old shots are still usable.

- **Thinner fog means you see farther, about 1.4 times.** One shot is described as the signal coming into view at 600 feet. Julie should look at a test frame on Friday before the full run starts at 6:00 PM.

- **Nobody is named to watch the computers.** Walter is out, and the work starts Friday evening and runs through the weekend.

#### What we have not checked

We checked pictures, not sound. Any narration that gives the old speed, the old signal or 110 psi also has to change by October 1. The three modules already in use from the last release (HAZ-110, SWT-105 and EQP-115) fall under the same General Order and are not in this review. We need Julie to tell us whether either one is a problem.

## lock\_26.4.json

[Open the file](output/lock_26.4.json) · JSON data, 47 KB

```
{
 "release": "26.4",
 "status": "candidate",
 "locked": null,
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
  "env_laurel_yard": "v012#1",
  "env_rimrock_grade": "v006#1",
  "terr_rimrock_hi": "v003#1",
  "veg_sagebrush": "v005#1",
  "veg_bunchgrass": "v013#1",
  "gnd_ballast_set": "v006#1",
  "hdri_day_clear": "v009#1",
  "hdri_overcast": "v008#1",
  "trk_rail136_kit": "v012#1",
  "trk_turnout_no11": "v010#1",
  "trk_tie_concrete": "v006#1",
  "prop_switch_stand": "v005#1",
  "prop_eot_device": "v004#1",
  "prop_lantern": "v003#1",
  "loco_btn4400": "v020#1",
  "car_tank_117": "v006#1",
  "car_boxcar_60": "v008#1",
  "car_gondola": "v008#1",
  "truck_100t": "v006#1",
  "engineer_f": "v005#1",
  "mtl_library": "v009#1",
  "hud_lowerthird": "v004#1",
  "car_covhopper": "v011#1",
  "conductor_m": "v015#1",
  "env_crossing_cr9": "v008#1",
  "env_judith_gap": "v010#1",
  "env_main_prairie": "v009#1",
  "env_siding_std": "v006#1",
  "flagger_m": "v008#1",
  "fog_profile": "v004#1",
  "gnd_snowpack": "v007#1",
  "gobo_clouds": "v004#1",
  "hdri_dusk_rimrock": "v003#2",
  "loco_btn4400_cab": "v012#2",
  "prop_crossbuck": "v007#1",
  "prop_crossing_gate": "v010#1",
  "prop_mile_post": "v010#1",
  "prop_signal_bungalow": "v004#1",
  "sig_dwarf_lh": "v005#1",
  "sig_mast_2hd": "v008#1",
  "terr_prairie_base": "v009#1",
  "veg_cottonwood": "v008#1",
  "veh_pickup_hirail": "v006#1"
 },
 "shots": {
  "SIG-101/sh010": {
   "render": "r003",
   "comp": "c002",
   "items": {
    "cam_SIG-101_sh010": "v003#1",
    "lgt_SIG-101_sh010": "v002#1",
    "anim_SIG-101_sh010": "v004#1"
   }
  },
  "SIG-101/sh020": {
   "render": "r003",
   "comp": "c006",
   "items": {
    "cam_SIG-101_sh020": "v005#1",
    "lgt_SIG-101_sh020": "v004#1"
   }
  },
  "SIG-101/sh030": {
   "render": "r003",
   "comp": "c004",
   "items": {
    "cam_SIG-101_sh030": "v005#1",
    "lgt_SIG-101_sh030": "v002#1",
    "anim_SIG-101_sh030": "v002#1"
   }
  },
  "SIG-101/sh040": {
   "render": "r002",
   "comp": "c005",
   "items": {
    "cam_SIG-101_sh040": "v003#1",
    "lgt_SIG-101_sh040": "v002#1"
   }
  },
  "SIG-101/sh050": {
   "render": "r002",
   "comp": "c005",
   "items": {
    "cam_SIG-101_sh050": "v002#1",
    "lgt_SIG-101_sh050": "v003#1"
   }
  },
  "SIG-101/sh060": {
   "render": "r002",
   "comp": "c003",
   "items": {
    "cam_SIG-101_sh060": "v003#1",
    "lgt_SIG-101_sh060": "v005#1"
   }
  },
  "SIG-101/sh070": {
   "render": "r004",
   "comp": "c003",
   "items": {
    "cam_SIG-101_sh070": "v002#1",
    "lgt_SIG-101_sh070": "v005#1",
    "anim_SIG-101_sh070": "v004#1"
   }
  },
  "SIG-101/sh080": {
   "render": "r004",
   "comp": "c007",
   "items": {
    "cam_SIG-101_sh080": "v005#1",
    "lgt_SIG-101_sh080": "v004#1"
   }
  },
  "SIG-101/sh090": {
   "render": "r003",
   "comp": "c005",
   "items": {
    "cam_SIG-101_sh090": "v005#1",
    "lgt_SIG-101_sh090": "v003#1",
    "anim_SIG-101_sh090": "v003#1"
   }
  },
  "SIG-101/sh100": {
   "render": "r003",
   "comp": "c003",
   "items": {
    "cam_SIG-101_sh100": "v002#1",
    "lgt_SIG-101_sh100": "v002#1"
   }
  },
  "SIG-101/sh110": {
   "render": "r002",
   "comp": "c006",
   "items": {
    "cam_SIG-101_sh110": "v002#1",
    "lgt_SIG-101_sh110": "v002#1"
   }
  },
  "SIG-101/sh120": {
   "render": "r004",
   "comp": "c004",
   "items": {
    "cam_SIG-101_sh120": "v005#1",
    "lgt_SIG-101_sh120": "v004#1",
    "anim_SIG-101_sh120": "v003#1"
   }
  },
  "SIG-101/sh130": {
   "render": "r003",
   "comp": "c006",
   "items": {
    "cam_SIG-101_sh130": "v003#1",
    "lgt_SIG-101_sh130": "v005#1",
    "anim_SIG-101_sh130": "v004#1"
   }
  },
  "SIG-101/sh140": {
   "render": "r004",
   "comp": "c005",
   "items": {
    "cam_SIG-101_sh140": "v003#1",
    "lgt_SIG-101_sh140": "v002#1"
   }
  },
  "SIG-140/sh010": {
   "render": "r002",
   "comp": "c002",
   "items": {
    "cam_SIG-140_sh010": "v004#1",
    "lgt_SIG-140_sh010": "v004#1",
    "anim_SIG-140_sh010": "v004#1"
   }
  },
  "SIG-140/sh020": {
   "render": "r002",
   "comp": "c007",
   "items": {
    "cam_SIG-140_sh020": "v004#1",
    "lgt_SIG-140_sh020": "v003#1"
   }
  },
  "SIG-140/sh030": {
   "render": "r003",
   "comp": "c003",
   "items": {
    "cam_SIG-140_sh030": "v003#1",
    "lgt_SIG-140_sh030": "v004#1",
    "anim_SIG-140_sh030": "v003#1"
   }
  },
  "SIG-140/sh040": {
   "render": "r003",
   "comp": "c006",
   "items": {
    "cam_SIG-140_sh040": "v002#1",
    "lgt_SIG-140_sh040": "v003#1",
    "anim_SIG-140_sh040": "v002#1"
   }
  },
  "SIG-140/sh050": {
   "render": "r003",
   "comp": "c002",
   "items": {
    "cam_SIG-140_sh050": "v004#1",
    "lgt_SIG-140_sh050": "v002#1",
    "anim_SIG-140_sh050": "v002#1"
   }
  },
  "SIG-140/sh060": {
   "render": "r003",
   "comp": "c006",
   "items": {
    "cam_SIG-140_sh060": "v003#1",
    "lgt_SIG-140_sh060": "v005#1"
   }
  },
  "SIG-140/sh070": {
   "render": "r004",
   "comp": "c004",
   "items": {
    "cam_SIG-140_sh070": "v003#1",
    "lgt_SIG-140_sh070": "v005#1",
    "anim_SIG-140_sh070": "v004#1"
   }
  },
  "SIG-140/sh080": {
   "render": "r004",
   "comp": "c005",
   "items": {
    "cam_SIG-140_sh080": "v004#1",
    "lgt_SIG-140_sh080": "v003#1",
    "anim_SIG-140_sh080": "v003#1"
   }
  },
  "SIG-140/sh090": {
   "render": "r003",
   "comp": "c007",
   "items": {
    "cam_SIG-140_sh090": "v004#1",
    "lgt_SIG-140_sh090": "v002#1"
   }
  },
  "SIG-140/sh100": {
   "render": "r002",
   "comp": "c003",
   "items": {
    "cam_SIG-140_sh100": "v002#1",
    "lgt_SIG-140_sh100": "v003#1",
    "anim_SIG-140_sh100": "v002#1"
   }
  },
  "SIG-140/sh110": {
   "render": "r003",
   "comp": "c003",
   "items": {
    "cam_SIG-140_sh110": "v003#1",
    "lgt_SIG-140_sh110": "v002#1"
   }
  },
  "SIG-140/sh120": {
   "render": "r002",
   "comp": "c006",
   "items": {
    "cam_SIG-140_sh120": "v002#1",
    "lgt_SIG-140_sh120": "v003#1",
    "anim_SIG-140_sh120": "v004#1"
   }
  },
  "SIG-220/sh010": {
   "render": "r004",
   "comp": "c006",
   "items": {
    "cam_SIG-220_sh010": "v004#1",
    "lgt_SIG-220_sh010": "v004#1",
    "fx_SIG-220_sh010": "v005#1"
   }
  },
  "SIG-220/sh020": {
   "render": "r003",
   "comp": "c007",
   "items": {
    "cam_SIG-220_sh020": "v003#1",
    "lgt_SIG-220_sh020": "v005#1",
    "fx_SIG-220_sh020": "v002#1"
   }
  },
  "SIG-220/sh030": {
   "render": "r004",
   "comp": "c005",
   "items": {
    "cam_SIG-220_sh030": "v002#1",
    "lgt_SIG-220_sh030": "v002#1",
    "anim_SIG-220_sh030": "v004#1",
    "fx_SIG-220_sh030": "v003#1"
   }
  },
  "SIG-220/sh040": {
   "render": "r005",
   "comp": "c006",
   "items": {
    "cam_SIG-220_sh040": "v005#1",
    "lgt_SIG-220_sh040": "v003#1",
    "anim_SIG-220_sh040": "v003#1",
    "fx_SIG-220_sh040": "v002#1"
   }
  },
  "SIG-220/sh050": {
   "render": "r004",
   "comp": "c004",
   "items": {
    "cam_SIG-220_sh050": "v003#1",
    "lgt_SIG-220_sh050": "v002#1",
    "fx_SIG-220_sh050": "v005#1"
   }
  },
  "SIG-220/sh060": {
   "render": "r006",
   "comp": "c005",
   "items": {
    "cam_SIG-220_sh060": "v003#1",
    "lgt_SIG-220_sh060": "v004#1",
    "anim_SIG-220_sh060": "v003#1",
    "fx_SIG-220_sh060": "v002#1"
   }
  },
  "SIG-220/sh070": {
   "render": "r002",
   "comp": "c006",
   "items": {
    "cam_SIG-220_sh070": "v003#1",
    "lgt_SIG-220_sh070": "v005#1",
    "anim_SIG-220_sh070": "v003#1",
    "fx_SIG-220_sh070": "v004#1"
   }
  },
  "SIG-220/sh080": {
   "render": "r002",
   "comp": "c002",
   "items": {
    "cam_SIG-220_sh080": "v003#1",
    "lgt_SIG-220_sh080": "v003#1",
    "fx_SIG-220_sh080": "v005#1"
   }
  },
  "SIG-220/sh090": {
   "render": "r002",
   "comp": "c003",
   "items": {
    "cam_SIG-220_sh090": "v005#1",
    "lgt_SIG-220_sh090": "v002#1",
    "fx_SIG-220_sh090": "v004#1"
   }
  },
  "SIG-220/sh100": {
   "render": "r003",
   "comp": "c007",
   "items": {
    "cam_SIG-220_sh100": "v005#1",
    "lgt_SIG-220_sh100": "v005#1",
    "fx_SIG-220_sh100": "v005#1"
   }
  },
  "SIG-220/sh110": {
   "render": "r003",
   "comp": "c007",
   "items": {
    "cam_SIG-220_sh110": "v005#1",
    "lgt_SIG-220_sh110": "v002#1",
    "fx_SIG-220_sh110": "v002#1"
   }
  },
  "SIG-220/sh120": {
   "render": "r005",
   "comp": "c004",
   "items": {
    "cam_SIG-220_sh120": "v004#1",
    "lgt_SIG-220_sh120": "v004#1",
    "anim_SIG-220_sh120": "v004#1",
    "fx_SIG-220_sh120": "v004#1"
   }
  },
  "SIG-220/sh130": {
   "render": "r004",
   "comp": "c007",
   "items": {
    "cam_SIG-220_sh130": "v004#1",
    "lgt_SIG-220_sh130": "v003#1",
    "fx_SIG-220_sh130": "v003#1"
   }
  },
  "SIG-220/sh140": {
   "render": "r004",
   "comp": "c005",
   "items": {
    "cam_SIG-220_sh140": "v004#1",
    "lgt_SIG-220_sh140": "v002#1",
    "anim_SIG-220_sh140": "v005#1",
    "fx_SIG-220_sh140": "v005#1"
   }
  },
  "THB-110/sh010": {
   "render": "r002",
   "comp": "c006",
   "items": {
    "cam_THB-110_sh010": "v002#1",
    "lgt_THB-110_sh010": "v005#1",
    "anim_THB-110_sh010": "v004#1"
   }
  },
  "THB-110/sh020": {
   "render": "r003",
   "comp": "c004",
   "items": {
    "cam_THB-110_sh020": "v005#1",
    "lgt_THB-110_sh020": "v003#1",
    "anim_THB-110_sh020": "v004#1"
   }
  },
  "THB-110/sh030": {
   "render": "r005",
   "comp": "c005",
   "items": {
    "cam_THB-110_sh030": "v004#1",
    "lgt_THB-110_sh030": "v002#1",
    "anim_THB-110_sh030": "v003#1",
    "cfx_THB-110_sh030": "v006#1"
   }
  },
  "THB-110/sh040": {
   "render": "r005",
   "comp": "c003",
   "items": {
    "cam_THB-110_sh040": "v005#1",
    "lgt_THB-110_sh040": "v004#1",
    "anim_THB-110_sh040": "v002#1",
    "cfx_THB-110_sh040": "v005#1"
   }
  },
  "THB-110/sh050": {
   "render": "r004",
   "comp": "c007",
   "items": {
    "cam_THB-110_sh050": "v003#1",
    "lgt_THB-110_sh050": "v003#1",
    "anim_THB-110_sh050": "v004#1",
    "cfx_THB-110_sh050": "v006#1"
   }
  },
  "THB-110/sh060": {
   "render": "r003",
   "comp": "c003",
   "items": {
    "cam_THB-110_sh060": "v003#1",
    "lgt_THB-110_sh060": "v005#1"
   }
  },
  "THB-110/sh070": {
   "render": "r004",
   "comp": "c003",
   "items": {
    "cam_THB-110_sh070": "v002#1",
    "lgt_THB-110_sh070": "v002#1",
    "anim_THB-110_sh070": "v002#1"
   }
  },
  "THB-110/sh080": {
   "render": "r003",
   "comp": "c005",
   "items": {
    "cam_THB-110_sh080": "v003#1",
    "lgt_THB-110_sh080": "v004#1",
    "anim_THB-110_sh080": "v002#1",
    "cfx_THB-110_sh080": "v006#1"
   }
  },
  "THB-110/sh090": {
   "render": "r004",
   "comp": "c003",
   "items": {
    "cam_THB-110_sh090": "v003#1",
    "lgt_THB-110_sh090": "v003#1",
    "anim_THB-110_sh090": "v005#1",
    "cfx_THB-110_sh090": "v004#1"
   }
  },
  "THB-110/sh100": {
   "render": "r004",
   "comp": "c003",
   "items": {
    "cam_THB-110_sh100": "v004#1",
    "lgt_THB-110_sh100": "v002#1",
    "anim_THB-110_sh100": "v003#1"
   }
  },
  "THB-110/sh110": {
   "render": "r003",
   "comp": "c005",
   "items": {
    "cam_THB-110_sh110": "v002#1",
    "lgt_THB-110_sh110": "v004#1"
   }
  },
  "THB-110/sh120": {
   "render": "r003",
   "comp": "c004",
   "items": {
    "cam_THB-110_sh120": "v004#1",
    "lgt_THB-110_sh120": "v002#1"
   }
  },
  "THB-110/sh130": {
   "render": "r002",
   "comp": "c002",
   "items": {
    "cam_THB-110_sh130": "v002#1",
    "lgt_THB-110_sh130": "v003#1",
    "anim_THB-110_sh130": "v004#1"
   }
  },
  "THB-110/sh140": {
   "render": "r002",
   "comp": "c003",
   "items": {
    "cam_THB-110_sh140": "v005#1",
    "lgt_THB-110_sh140": "v004#1",
    "anim_THB-110_sh140": "v003#1"
   }
  },
  "THB-230/sh010": {
   "render": "r004",
   "comp": "c002",
   "items": {
    "cam_THB-230_sh010": "v002#1",
    "lgt_THB-230_sh010": "v002#1",
    "anim_THB-230_sh010": "v002#1"
   }
  },
  "THB-230/sh020": {
   "render": "r002",
   "comp": "c002",
   "items": {
    "cam_THB-230_sh020": "v002#1",
    "lgt_THB-230_sh020": "v005#1"
   }

… (the rest is in the original file)
```
