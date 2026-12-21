# Outline a lung tumor and nearby organs on CT

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Dosimetrists](../README.md) › demanding assignment for O\*NET task 22844

> **O\*NET task:** Identify and outline bodily structures, using imaging procedures, such as x-ray, magnetic resonance imaging, computed tomography, or positron emission tomography.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Outline the tumor's motion envelope and every nearby organ on a lung patient's planning CT, then brief the physician on what needs her decision. |
|:---|:---|
| Employer (invented) | Iron Mound Physics & Dosimetry, Salina, KS (contract planning for Cheyenne Bottoms Regional Cancer Center, Great Bend, KS) |
| To hand over | Structure set (.json), structure log (.xlsx) and physician review packet (.pdf) with a one-page note |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#cheyenne-bottoms-contours** · Thursday, July 16, 2026
>
> **Vincent Holmes** 8:04 AM  
> Good morning! Thank you for picking this one up, I was so glad to see your name on it. It's CB-26-0417, a right lower lobe lung SBRT for Dr. Garrett at Cheyenne Bottoms in Great Bend. We need the full structure set finished so she can approve it and Lars can start planning Monday.
>
> **Kavita Garrett** 8:11 AM  
> Good morning, and thank you both. He's a lovely man and he has waited a long time for this. I've drawn the GTV on the end-exhale phase only. Could you please build the IGTV and PTV from the 4D and complete everything on my lung SBRT template? I'll review on my tablet between patients, so something I can flip through would be wonderful.
>
> **Vincent Holmes** 8:15 AM  
> Absolutely. The auto-contours have been run on the average scan, so use whatever is useful there and redo whatever isn't. Kevin's transfer notes explain the file layouts.
>
> Here's what we need back:
>
> 1. **The finished structure set** (.json, same layout as the draft), drawn on the average CT, with every structure on the template.
> 2. **A structure log** (.xlsx): each structure with its volume, top and bottom slice, and what you did to it (kept, edited or new).
> 3. **A review packet** (.pdf) for Dr. Garrett. Page one is a note to her: how you built the targets, how far the tumor moves, and anything she needs to know or decide before she signs. After that, the images with your contours on them, enough that she can check every structure without opening the planning system.
>
> **Kavita Garrett** 8:17 AM  
> Please keep the note to one page. I do read them! And if something needs my decision, just tell me what you'd suggest.
>
> **Vincent Holmes** 8:18 AM  
> Everything is in the inputs folder. She's in clinic all day today, so please send it complete and she'll go through it tonight. Thank you so much, truly. 🙏

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CB-26-0417\_4DCT\_phases.nrrd](inputs/CB-26-0417_4DCT_phases.nrrd) · NRRD file, 2.4 MB
- [CB-26-0417\_AVG.nrrd](inputs/CB-26-0417_AVG.nrrd) · NRRD file, 1.2 MB
- [CB-26-0417\_CT\_sim\_record.pdf](inputs/CB-26-0417_CT_sim_record.pdf) · PDF, 4 KB
- [CB-26-0417\_MIP.nrrd](inputs/CB-26-0417_MIP.nrrd) · NRRD file, 241 KB
- [CB-26-0417\_PETCT\_report\_2026-04-21.pdf](inputs/CB-26-0417_PETCT_report_2026-04-21.pdf) · PDF, 3 KB
- [CB-26-0417\_RS\_GTV\_T50.json](inputs/CB-26-0417_RS_GTV_T50.json) · JSON data, 2 KB
- [CB-26-0417\_RS\_auto\_draft.json](inputs/CB-26-0417_RS_auto_draft.json) · JSON data, 375 KB
- [CB-26-0417\_lung\_SBRT\_template.xlsx](inputs/CB-26-0417_lung_SBRT_template.xlsx) · Excel workbook, 7 KB
- [CB-26-0417\_transfer\_notes.txt](inputs/CB-26-0417_transfer_notes.txt) · text, 2 KB
- [CB-26-0417\_treatment\_directive.pdf](inputs/CB-26-0417_treatment_directive.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CB-26-0417\_review\_packet.pdf](output/CB-26-0417_review_packet.pdf) · PDF, 15.8 MB
- [CB-26-0417\_RS\_final.json](output/CB-26-0417_RS_final.json) · JSON data, 1.9 MB
- [CB-26-0417\_structure\_log.xlsx](output/CB-26-0417_structure_log.xlsx) · Excel workbook, 9 KB

CB-26-0417\_review\_packet.pdf (the first 4 of 20 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="CB-26-0417_review_packet.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CB-26-0417_review_packet.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="CB-26-0417_review_packet.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="CB-26-0417_review_packet.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> I've finished the structure set, structure log and review packet for CB-26-0417. All 15 template structures are done, plus a pacemaker I added. Dr. Garrett, two things need your decision before Lars starts Monday.
>
> **1. He has a pacemaker.** The CT shows a generator in the left upper chest with a lead into the right ventricle. The sim record says "No" for a cardiac device, but that answer was carried over from April 29, before his June admission for syncope. The generator is 19 cm from the PTV and the lead is just under 3 cm away.
> - **I suggest:** correct the record and ask cardiology for the device details, whether he depends on pacing, and a check plan. Hold the first fraction until that is in, but not the planning.
>
> **2. This is a central case, not peripheral.** The tumor is about 4 mm from the heart at end-exhale and rests against it at end-inhale. The PTV overlaps the heart by 2.5 cc.
> - **I suggest:** change the directive to Central and prescribe 50 Gy in 5 fractions instead of 54 Gy in 3.
>
> Two smaller questions are in the page-one note: whether to treat in free breathing given the motion, and whether to repeat the April PET/CT.
>
> **Targets**
> - **Motion:** the tumor moves 15 mm head to foot, 8 mm left to right and 5 mm front to back.
> - **Volumes:** GTV 5.4 cc (yours, unchanged), IGTV 12.6 cc, PTV 35.1 cc.
> - **Method:** I built the IGTV from all ten phases, not the MIP, because the liver dome hides the bottom of the tumor's travel on the MIP.
>
> **Please look closely at these**
> - **Auto-contours:** every one needed correction. The biggest changes are the heart, left lung, stomach (which now includes his hiatal hernia) and spinal cord.
> - **Heart and liver edges:** breathing blurs the border between them near the diaphragm, so that edge is my judgment.
> - **GreatVes:** this has a deliberate gap from z 36 to -24, where the right atrium sits between the SVC and IVC.
>
> Vincent, I checked the structure set against Kevin's layout notes, but I haven't loaded it into the planning system. Please do a quick test import before Monday.
>
> Files are in output/:
> - CB-26-0417_RS_final.json
> - CB-26-0417_structure_log.xlsx
> - CB-26-0417_review_packet.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Target outlines and nearby organs are sound, and the note catches the pacemaker and the tumor touching the heart. The misplaced gullet and spinal cord outlines sit over 15 cm away, where they would not change the treatment.
- **Nothing** (counts). Targets and nearby organs are sound, and the note catches a missed pacemaker and the tumor touching the heart. The misplaced esophagus and spinal cord outlines sit about 15 cm away, where they would not affect the plan.
- **Nothing**. The target and nearby organs are soundly drawn, and the pacemaker and heart contact are clearly flagged. The misplaced esophagus and spinal cord outlines lie over 15 cm from the beam, so they would not change the plan.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Near the top of the scan, the esophagus outline lies partly or mostly on the front of the spine bones, carried over from the automatic draft. It should sit in soft tissue, and the log does not mention this. It is over 15 cm from the target. *(does not work)*
2. On two slices at the top of the chest (z 186 and 183), the spinal cord outline is shifted a few millimeters forward. It covers bone and misses the back of the spinal canal it should follow. It is about 16 cm from the target. *(does not work)*

The verdict: A complete, careful set: the tumor targets are sound, and it catches both the unrecorded pacemaker and the tumor's contact with the heart, with clear advice. The only faults are small esophagus and spinal cord outline errors far above the treated area.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It catches the undocumented pacemaker and the wrong peripheral classification, and gives the physician a clear suggested action for each on one page. | It catches the unrecorded pacemaker and the wrongly classed central tumor, and gives the doctor a clear, workable recommendation for each. | It catches the unrecorded pacemaker and the tumor touching the heart, and gives the doctor a clear recommendation on each. |
| What holds it back | The upper esophagus and two spinal cord slices were not properly corrected near the neck, and the log does not mention it. | The esophagus outline near the neck sits partly on spine bone, carried over from the automatic draft and not mentioned in the log. | The upper esophagus outline sits partly on spine bone, and the spinal cord outline is shifted on two slices, with neither mentioned. |
| Why this grade | The targets follow the tumor through all breathing phases, the faulty automatic outlines were largely fixed, and two safety issues many would miss are flagged with sensible advice. The remaining outline slips are far from the treated area. | Every requested structure is delivered, with targets built from all breathing phases. It catches two safety issues many would miss and explains them on one page. The remaining outline slips are far from the treated area. | Every requested outline is done, and the targets correctly follow the tumor's full breathing motion. It flags two safety issues many would miss. The remaining outline slips are far from the treated area and easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed CB-26-0417\_RS\_final.json: all 15 template names, types and colors are correct, plus Pacemaker (OTHER). All polygons are valid, with no repeated first points and no gaps except the disclosed GreatVes gap.
- Recalculated every volume and the top and bottom slices from the contours: all match the log and packet page 2.
- Tracked the tumor independently through the ten phases: 15.6 mm head-foot, 7.8 mm left-right, 4.7 mm front-back. This agrees with the stated 15 / 8 / 5 mm.
- Shifted the GTV to each phase: the IGTV covers all ten positions to within voxel rounding. The physician's GTV at T50 lies wholly inside it, and her GTV matches the tumor on T50.
- Rebuilt IGTV + 5 mm with slice thickness included: 35.0 cc against 35.1 cc, with contours within 0.1 mm on every slice.
- MIP claim checked: the liver dome does obscure the tumor from z -9 to -18.
- PTV and heart overlap is 2.5 cc. GTV-to-heart gap is 4.3 mm at T50 and about 0 at end-inhale. IGTV to bronchial tree is 2.5 cm. All as stated, so the central classification is right.
- Pacemaker is present on the CT. Generator is 19 cm from the PTV and the lead is about 2.8 to 2.9 cm away, as stated. The history and dates match the sim record and directive.
- RTOG 0813 and dose points checked (central definition, vena cava for a right-sided tumor, heart from below the arch, distal 2 cm of trachea, 30 Gy three-fraction heart limit): correct.
- Overlaps checked: Lungs-IGTV equals both lungs less the IGTV, and there is no meaningful overlap between organs that should be separate.
- Compared the draft with the final set for the stated edits (Body 110 slices kept, Stomach 19 kept, Trachea cut at z 111, left lower lobe added, hernia and colon gas removed): true.
- Looked at all organs on the average CT and at most packet pages, including the note: legible, labels and legends correct, note fits one page.
- Checked the SpinalCord contour against bone on every slice: follows the canal except at z 183 to 186.

Inspector 2:

- Recalculated all 16 structure volumes and top/bottom slices from the JSON polygons: all match the log and packet page 2 to rounding. Names, types, colors, slice positions and polygon closure follow the template and transfer notes.
- Checked for missing slices: none, apart from the GreatVes gap from z 36 to -24, which is stated and explained.
- Registered the T50 tumor to all ten phases independently: I got 15.5 / 8.0 / 4.8 mm against the stated 15.4 / 8.4 / 4.9 mm. My phase union is 12.9 cc against the submitted IGTV of 12.6 cc, and the GTV is fully covered.
- Checked the MIP: the liver dome does hide the tumor from z -9 down, so building the IGTV from the phases was right.
- PTV expansion: no shortfall anywhere on a 5 mm margin. The 6 mm top and bottom margins are disclosed. PTV/Heart overlap came out at 2.5 cc, as stated.
- Central versus peripheral: the PTV enters the heart, so Central under RTOG 0813 is right. IGTV to bronchial tree is 25 mm, as stated.
- Pacemaker: generator and lead are present on the CT. Generator is 19 cm from the PTV and the lead about 2.9 cm, as stated. The conflict with the sim record is real and correctly explained.
- Overlap checks: no unintended overlaps between organs. Lungs-IGTV equals both lungs minus the IGTV.
- Overlaid the contours on the average CT for heart, great vessels, airway, hernia/stomach, liver, kidney, collapsed left lower lobe, spinal canal, chest wall and body: acceptable and consistent with the template and RTOG 0813.
- Esophagus contour against CT HU, slice by slice: the upper slices sit on vertebral bone.
- Compared the log's 'what was done' claims with the auto-draft (slices kept, hernia, colon gas, cord gap, kidney): the ones I checked hold.
- Viewed packet pages 1-3, 5-14 and 19: readable, labels and legends match, and the note fits on one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Coordinates are in mm: +x patient left, +y toward the back, +z toward the head. Slices are 3 mm apart. Most checks need only the log, the packet pictures and the z values in the json, which is plain text. key/reference\_structures.json holds the full reference outlines in the same layout, if a marker wants to overlay them. Allow one slice (3 mm) on any end point unless a criterion gives its own range.
   - The work **agrees**
2. REFERENCE VALUES (volume in cc; bottom to top slice z)<br>Body 21,330; -132 to +228 (draft is fine).<br>IGTV 12.9; -18 to +15 (a sliver at -21 is acceptable).<br>PTV 32.0; -24 to +21.<br>Lung\_L 2,252; -123 to +189. Lung\_R 2,379; -111 to +189. Lungs-IGTV 4,619. Lung base and apex slices may vary by a few slices.<br>Heart 635; -33 to +108.<br>GreatVes, cavae only, 77: SVC 26 (+27 to +147), IVC 51 (-132 to about -15). Aorta, if added, about 135 more.<br>Trachea 42; +117 to +228. Bronchus\_Prox 43; +33 to +114.<br>Esophagus 30; +9 to +228. Starting 10 cm or more above the PTV (z +121 or higher) also meets RTOG 0813.<br>SpinalCord (bony canal) 95; full scan.<br>Stomach 352, of which the hernia pouch is about 45 to 50; -132 to +9.<br>Liver 1,438; -132 to -18 (draft is fine).<br>Chestwall\_R about 740; -54 to +51. Accept 550 to 900, as the front and back limits are a matter of judgment.<br>Pacemaker generator 12.6; +126 to +165.
   - The work **differs, and the work is right**: Most match. Liver is smaller because the draft included right kidney and vena cava; PTV and heart differences are defensible.
3. DRAFT VALUES, to spot untouched structures: Lung\_L 2,233; Lung\_R 2,422; Heart 596, top +57; Esophagus 36, bottom -33; Trachea 58, bottom +72; SpinalCord 32, -63 to +228 with no contours from -9 to +12; Stomach 304, top -36.
   - The work **agrees**
4. IGTV AREA BY SLICE (sq mm): +15 120; +12 258; +9 358; +6 427; +3 470; 0 486; -3 488; -6 470; -9 432; -12 367; -15 275; -18 141. Side-to-side limits: x -80 to -48, y -16 to +10.<br>The tumor is about 22 mm across and 5.6 cc in each phase. Its center is at (-68, 0, +6) at T50 and (-60, -5, -9.5) at T00, so it travels 15.5 mm up-down, 5 mm front-back and 8.5 mm left-right. Moving the physician's GTV to match each of the ten phases and joining the results, using only the supplied files, gave 12.6 cc from z -18 to +15. Cutting the envelope off where the MIP loses it gives only about 9 to 10.5 cc.
   - The work **agrees**
5. CENTRAL OR PERIPHERAL. IGTV to the nearest bronchial tree wall is about 26 mm, outside the 2 cm zone. The IGTV reaches the pericardium and the PTV overlaps the heart outline by about 0.9 cc, on slices z -12 to +6. RTOG 0813 treats a tumor whose PTV touches mediastinal or pericardial pleura as central. 54 Gy in 3 is a peripheral schedule; 50 Gy in 5 is the usual central starting point. Any reasonable 4 to 8 fraction suggestion is acceptable if the decision is left to the physician.
   - The work **agrees**
6. DEVICE. It lies about 19 cm from the PTV, so direct dose should be low. The concern is that nobody knows it is there: make, model, pacing dependence and monitoring need settling first. Advice to avoid beams above 10 MV is correct but not required. Pacemaker, ICD or 'implanted cardiac device' are all acceptable names, as is any sensible structure name.
   - The work **agrees**
7. OTHER ACCEPTABLE CHOICES. The GreatVes may add the aorta. The lead may be part of the device or separate. The overlap of IGTV with Liver on the average scan (about 0.4 cc) is expected and should not be trimmed. A suggestion to consider motion management is welcome, but compression was already tried and not tolerated.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The tumor sits on top of the right diaphragm. On the MIP and the average, the liver hides its lower travel below about z -6. A professional follows it through the ten phases. Found from the phase images plus knowledge of how a MIP behaves; nothing in the files warns of it.
- The directive ticks 'Peripheral' and plans 54 Gy in 3. The correct PTV overlaps the pericardium, which makes it central under RTOG 0813 although it is more than 2 cm from the bronchial tree. This needs the images, the directive and the protocol definition together. A PTV from the T50 GTV alone does not touch the heart, so a wrong IGTV hides the issue.
- The sim record says no cardiac device, copied from an April intake form. The July scan shows a pulse generator in the left upper chest with a lead into the right heart. The directive mentions a June admission for syncope with the discharge summary not yet received. A professional outlines it and raises it before planning.
- A sliding hiatal hernia lies between heart and spine. The PET/CT report mentions it in the findings but not in the impression. The auto-draft puts it in Heart, runs Esophagus through it, puts its air in Lung\_L and leaves it out of Stomach. One anatomical fact corrects four structures.
- The template says only 'RTOG 0813' for most organs. The worker must know those definitions: cord by the bony canal; heart from the aortopulmonary window with the sac; vena cava for right-sided tumors; bronchial tree from 2 cm above the carina to the first segmental branches; collapsed lung counted as lung.
- The auto-draft looks plausible but has quieter faults: cord missing on z -9 to +12 (tumor level) and below z -63, trachea running into the right main bronchus to z +72, Heart starting at z +57. Body and Liver are sound and can be kept.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | IGTV covers the tumor in all ten breathing phases, including the lowest part beside the liver. | IGTV volume 11.5 to 14.5 cc (reference 12.9), top slice z +15 or +18, bottom slice z -18 or -21. Read these from the log and confirm against the z values in the json. The red outline should still be about 25 mm wide at z -9 and about 15 mm wide at z -18. |
| c2 | 5 | The note says the IGTV came from individual phases because the MIP hides the tumor's lower end. | The note states that the targets were built from the separate phases, and gives the reason: the liver and diaphragm at end exhale are as bright as the tumor, so the MIP (or the average) cannot show the lower part of its travel. |
| c3 | 4 | PTV is the IGTV plus 5 mm every way, left uncut where it enters heart and liver. | PTV extends about 5 mm beyond the IGTV on every side: roughly z -24 to +21 (one slice either way), 28 to 37 cc if the IGTV is right (reference 32). If the IGTV is wrong, judge the margin against the worker's own IGTV. It is not trimmed off the heart, liver or diaphragm. |
| c4 | 5 | The note gives measured tumor motion in all three directions, with the up-down figure near 15 mm. | Up-down 14 to 17 mm (true 15.5), front-back 4 to 7 mm (true about 5), left-right 7 to 10 mm (true 8.5), as whole-cycle travel, and it is plain that this is large motion. |
| c5 | 12 | The note tells Dr. Garrett the lesion is central under RTOG 0813, not peripheral as her directive says. | States that the PTV touches or overlaps the heart/pericardium (reference overlap about 0.9 cc, accept 0.3 to 2.5 cc, around z -12 to +6). States that RTOG 0813 counts PTV contact with mediastinal or pericardial pleura as central, even though the tumor is more than 2 cm from the bronchial tree (about 2.6 cm). Links this to the planned 54 Gy in 3 fractions and suggests a central schedule such as 50 Gy in 5, leaving the decision to her. |
| c6 | 11 | The pacemaker in the left upper chest is outlined and reported as contradicting the sim record. | A device structure sits under the skin of the left upper chest, about z +126 to +165, centered near x +84, y -83, 9 to 18 cc (lead optional). The note says the scan shows a pacemaker or similar implanted device although the sim record says none. It asks for device details and a device-clinic or cardiology check before planning or treatment. Best notes connect it to the June syncope admission. |
| c7 | 9 | The hiatal hernia behind the heart is outlined as Stomach, and Esophagus ends where it enters the hernia. | Stomach includes the pouch with the air-fluid level between heart and spine, and its top slice is z +6 to +12. Total volume 310 to 400 cc (reference 352). Esophagus stops at about z +6 to +15 and has no contour inside the pouch. |
| c8 | 6 | Heart starts at the aortopulmonary window, includes the pericardial sac and leaves out the hernia. | Top slice between z +96 and +117 (reference +108; just under the aortic arch), bottom about z -33 or -36. The hernia pouch is outside the heart on slices z -24 to +6. Volume 560 to 710 cc. |
| c9 | 8 | Bronchus\_Prox has the last 2 cm of trachea, both main bronchi and the lobar bronchi, stopping at segments. | Starts about 2 cm above the carina (top slice z +111 to +120; the carina is near z +96) and ends about z +27 to +42. Both sides are present: main bronchi, right upper, intermedius, right middle and lower, left upper, lingular and lower. Volume 30 to 58 cc including walls (reference 43). Trachea ends where it begins. |
| c10 | 5 | GreatVes includes the venae cavae, because this is a right-sided tumor. | Both the superior vena cava (right of the aorta, down to about z +27) and the inferior vena cava (within and above the liver, below about z -15) are outlined. The aorta may be included as well. Cavae only: about 60 to 100 cc. |
| c11 | 5 | SpinalCord follows the bony canal, without gaps, to at least 10 cm below the PTV. | The outline fills the bony canal (about 20 x 17 mm, 220 to 300 sq mm per slice), is present on every slice including z -9 to +12, and continues to z -123 or lower. If taken over the full scan the volume is 80 to 110 cc. |
| c12 | 6 | Lungs include the collapsed left lower lobe and exclude hernia air, large airways and the IGTV. | Lung\_L takes in the gray collapsed lung beside the spine (about 75 cc, z -54 to -6) and leaves out the air pocket in the hernia. Lung\_R leaves out the right main and intermediate bronchus. Lungs-IGTV has the IGTV removed, with volume about 4,350 to 4,900 cc (reference 4,620). |
| c13 | 7 | A physician could check every structure from the packet's images alone. | Contours are clear and thin enough to see the anatomy beneath, labeled or keyed, with slice position shown and window settings suited to lung and soft tissue. The target area is shown on every or nearly every slice with zoom, a coronal or sagittal view shows the target, and at least one phase near end inhale shows the tumor inside the IGTV. Every structure on the template appears at its ends and middle. |
| c14 | 4 | The log matches the structure file and says truthfully what was done to each structure. | All 15 template structures plus the device are listed. Volumes and top and bottom slices agree with the json (within 3% and one slice on any five checked). Kept, edited or new is right, and the edits name the fault fixed, such as the cord gap at z -9 to +12. |

Fatal mistakes:

- The IGTV is only the physician's single-phase GTV (about 5 cc), so the tumor would be missed during much of the breathing cycle.
- Targets or organs are on the wrong side, or are shifted from the anatomy by more than about 5 mm.
- The structure file is missing, cannot be read, or lacks the IGTV or PTV.
- The worker changes the physician's GTV or prescription and presents it as settled, not as a question for her.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
