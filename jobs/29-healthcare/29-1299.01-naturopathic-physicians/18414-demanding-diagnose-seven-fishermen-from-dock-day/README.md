# Diagnose seven fishermen from dock-day results

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Naturopathic Physicians](../README.md) › demanding assignment for O\*NET task 18414

> **O\*NET task:** Diagnose health conditions, based on patients' symptoms and health histories, laboratory and diagnostic radiology test results, or other physiological measurements, such as electrocardiograms and electroencephalographs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work through seven patients' notes, labs, ECGs and records, decide what each man has, and say who is called first and who can sail. |
|:---|:---|
| Employer (invented) | Net Loft Naturopathic, Fishermen's Terminal, Seattle, WA |
| To hand over | One Word document: a call-order page, then about a page per patient |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **10 minutes**, so 98.5% of a person's time is saved (three judges: 6 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#dock-day** | Net Loft Naturopathic, Fishermen's Terminal, Seattle  
> *Wednesday, September 16, 2026*
>
> **Leilani Walsh** 7:41 AM  
> hey, are you in? dock day results all landed last night and I'm in insurer meetings until 5, so these are yours
>
> **Leilani Walsh** 7:42 AM  
> seven guys. my visit notes, labs, ECGs, outside records, bottles, BP logs, it's all in the folder. my first impressions are on the roster but I wrote those before any results so don't feel stuck with them
>
> **Rachel Perkins** 7:44 AM  
> the lab called a critical on Lucas, potassium 6.0. and his ECG printout says acute MI?? do I send him to the ER
>
> **Leilani Walsh** 7:46 AM  
> put Lucas at the top of whatever you do
>
> **Leilani Walsh** 7:52 AM  
> what I need: one Word doc I can work from tonight.
> - page 1: the order we call them, how fast each one needs to be seen and where, and go / no-go for the boat. Marit Elise leaves Friday noon for five weeks with Jacob, Henry, Lucas and Carlos on her
> - then a page or so per man: what you think he has, how sure you are, what it rests on, what you considered and dropped, and what has to happen next to settle it
>
> **Leilani Walsh** 7:53 AM  
> I have three half hour slots tomorrow, 8:00, 8:30, 9:00. that's it until the 28th. tell me who gets them. Rachel can draw tomorrow and Friday from 6:30, fuge is at the office and working
>
> **Rachel Perkins** 7:55 AM  
> Henry keeps asking if he can stay on the herbs and Carlos wants something for cramps
>
> **Leilani Walsh** 7:58 AM  
> commit to a diagnosis where you can, and say so where you can't. I'll be reading it on my phone walking to the car so no essays. I'm signing these so I need to see the numbers you leaned on
>
> **Leilani Walsh** 7:58 AM  
> by 6 please. going in, phone off. thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [dock\_day\_visit\_notes.docx](inputs/dock_day_visit_notes.docx) · Word document, 41 KB
- [dock\_day\_workbook.xlsx](inputs/dock_day_workbook.xlsx) · Excel workbook, 9 KB
- [ecg\_tracings\_2026-09-14.pdf](inputs/ecg_tracings_2026-09-14.pdf) · PDF, 733 KB
- [home\_bp\_logs.csv](inputs/home_bp_logs.csv) · CSV table, 4 KB
- [lab\_directory\_excerpt\_rev31.pdf](inputs/lab_directory_excerpt_rev31.pdf) · PDF, 7 KB
- [lab\_results\_2026-09-15.pdf](inputs/lab_results_2026-09-15.pdf) · PDF, 32 KB
- [message\_from\_L\_Little.eml](inputs/message_from_L_Little.eml) · email, 2 KB
- [outside\_records\_faxed\_2026-09-11.pdf](inputs/outside_records_faxed_2026-09-11.pdf) · PDF, 24 KB
- [prior\_results\_export.csv](inputs/prior_results_export.csv) · CSV table, 18 KB
- [supplement\_bottle\_labels.xlsx](inputs/supplement_bottle_labels.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [dock\_day\_call\_list\_2026-09-16.docx](output/dock_day_call_list_2026-09-16.docx) · Word document, 156 KB

dock\_day\_call\_list\_2026-09-16.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="dock_day_call_list_2026-09-16.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="dock_day_call_list_2026-09-16.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Leilani, the Word doc is ready: the call list is on page 1, then one page per man, then a run sheet for Rachel.
>
> **Call these two before you read the rest. Both need an ER tonight, with someone else driving.**
> - **Jacob:** his ECG shows Brugada syndrome, and the "seizures" were probably his heart. He must not start the new lamotrigine, which can trigger the fatal rhythm.
> - **Carlos:** his potassium of 4.3 is false. The tube sat unspun, which pushes potassium up, so his real level is probably under 3. His ECG and leg weakness fit that. He should stop Adrenal Anchor, which is licorice.
>
> **Lucas doesn't need the ER.** His 6.0 comes from the same unspun rack, and the "acute MI" is a benign pattern. He needs a fresh tube at 6:30 tomorrow. Any chest pain, fainting, palpitations, weakness or dark urine when you call changes that to an ER visit.
>
> **Boat:** Jacob, Henry and Carlos are no-go. Lucas goes only if his repeat potassium is 5.1 or less and his CK and creatinine aren't rising. The skipper is losing his engineer, cook and a deckhand, so he should hear tonight.
>
> **Your slots tomorrow:**
> - **8:00 Harold:** cardiac amyloidosis, in heart failure. The type isn't settled.
> - **8:30 Mason:** copper deficiency from about 285 mg of zinc a day. Ask hematology to hold the 9/24 marrow.
> - **9:00 Henry:** hypothyroid, not hyper. His biotin is faking the labs, including a falsely low PSA. He can't stay on the herbs.
>
> **Joshua** has hemochromatosis with real diabetes. He can wait for a Friday draw, but tell him tonight: no raw oysters and no shucking.
>
> **Before you sign:**
> - The ECG readings are mine, from the PDFs. Get a cardiologist to over-read the ones that don't go to the ER.
> - Doses, cut-offs and drug warnings are standard practice, not from your folder, and I couldn't look them up here. Check doses before you prescribe.
> - Carlos's true potassium is an estimate from how far the other three unspun tubes drifted.
> - Rachel needs a royal-blue tube for Mason and a gray-top for Joshua. I don't know if you stock them.
>
> Files are in output/:
> - dock_day_call_list_2026-09-16.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **6 minutes**. The urgent calls, boat decisions and appointment slots are sound and well evidenced. Only Harold's plan needs correcting: it waits for repeat tests before involving a blood specialist, though the dangerous form of his disease can kill within months.
  - Change Harold's plan, on his page and page 1, so a blood specialist is called Thursday alongside cardiology, because his May blood test was already abnormal. (6 minutes)
- **10 minutes** (counts). The diagnoses, emergency calls, boat decisions and appointments are sound and clearly laid out. Only Harold's page needs correcting: it delays a specialist call for a possibly fast-moving disease and leaves out an abnormal kidney result.
  - Change Harold's plan so a blood specialist is called Thursday alongside cardiology, because his May blood test was already abnormal; update his page and the front-page table. (6 minutes)
  - Add Harold's abnormal urine protein result (44, normal up to 29) and say the suspected disease may be affecting his kidneys, softening the line that they look fine. (4 minutes)
- **10 minutes**. The diagnoses, call order, boat decisions and appointment slots hold up and can be used tonight. Only Harold's page needs a short fix, because it delays a specialist call for a possibly fast-killing disease and omits an abnormal result.
  - Change Harold's plan so a blood specialist is called Thursday alongside cardiology, because his May light-chain result was already abnormal; correct his page and the front-page table. (6 minutes)
  - Add Harold's abnormal urine albumin (44, normal up to 29) to his page and say amyloid may be affecting his kidneys, rather than only calling them better than they look. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Harold's referral to a blood specialist waits for new abnormal light-chain tests. His May result was already abnormal, and the page says kidney disease can't explain it and the disease can kill within months. Hematology should be called now, alongside cardiology. *(reasoning or advice)*
2. Harold's page says his kidneys are better than they look and drops kidney disease, but never mentions his abnormal urine albumin (44 mg/g, normal up to 29). It should show that result and say amyloid may be affecting the kidneys. *(missing)*

The verdict: A strong, readable call list that catches both hidden emergencies, explains the false lab results and gives safe boat decisions. Its weak spot is Harold: the blood-specialist referral is needlessly delayed, and an abnormal urine protein result goes unmentioned.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It spots the two men in real danger whom nothing flagged, and shows that Lucas's alarming potassium came from a badly handled tube. | It sees past misleading printouts to the two men in real danger, Jacob and Carlos, and sends both to the ER tonight. | It finds the two hidden emergencies, Jacob's heart rhythm disorder and Carlos's masked low potassium, and shows why Lucas's alarming results are false. |
| What holds it back | Harold's hematology referral waits on repeat tests despite an already abnormal light-chain result, and his abnormal urine albumin is never mentioned. | Harold's hematology referral waits for repeat light-chain tests although May's was already abnormal, and his raised urine albumin is never mentioned. | Harold's hematology referral waits for repeat tests despite an already abnormal light-chain result, and his abnormal urine albumin is never mentioned. |
| Why this grade | All seven diagnoses fit the records, the urgent calls and boat decisions are sound, and the key numbers are shown. Harold's gaps matter, but he is still seen, tested and sent to cardiology within days. | It catches hidden dangers most practitioners would miss, explains the spoiled blood tubes, and gives clear orders with supporting numbers. Harold's blood-specialist call should be sooner, but his repeat tests and cardiology call still happen Thursday. | All seven diagnoses are well supported with numbers, the call order and boat decisions are safe, and page one works on a phone. Harold's blood referral is too slow, but he is seen and retested the next morning. |

<details>
<summary>1 report that did not hold when checked</summary>

- An earlier night-time episode is left out. The page and the script for the ER describe only two collapses. The visit note records a third suggestive event during sleep, which supports an arrhythmia and belongs in the handoff.
  - Dropped: The note exists, but it is a vague episode he put down to a dream. Diagnosis, certainty and ER plan stand without it; brevity was requested.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all seven ECG header blocks and viewed five tracings. Jacob V1-V2 coved ST elevation measures about 3.6 and 4.5 mm, Lucas has notched early repolarization, Carlos has U waves with QT-U about 560 ms, and Harold has low limb-lead voltage. All agree with the document.
- Rack A/B spin history, courier times and lab cut-off: rack B sat about 21.5 to 22 hours unspun. The K, CO2, glucose, phosphorus and LDH table matches the sources.
- Carlos: K estimate 2.7 to 2.9 reproduced. Home BP averages 149/94 (16 readings) and 168/102 (44 readings) reproduced. Glycyrrhizin 300 mg/day is correct.
- Mason: zinc adds up to about 285 mg/day, and the blood count trend table matches the prior results.
- Henry: biotin 20,000 mcg, kelp iodine 650 mcg and iron saturation 29% are correct. The direction of biotin interference is right for each assay type in the directory.
- Harold: cystatin C eGFR of about 77 reproduced. Echo strain, light chains, BP and NT-proBNP match. The light-chain next step does not follow from the document's own reading, and the urine albumin result is missing.
- Joshua: transferrin saturation 83%, FIB-4 2.49 and 14 lb weight loss reproduced.
- Lucas: 14-hour fast and CK at 5.8 times the limit are correct. The Thursday PRIORITY potassium can be back by 15:00, before Friday's sailing.
- Run sheet timing: every draw can clot, spin and make the 8:15 courier. Henry's Friday result does land after the noon departure.
- All nine pages viewed: nothing clipped or overlapping. Page 1 has the call order, urgency, place and go/no-go, and the three slots are assigned.

Inspector 2:

- Worked out all seven diagnoses from the inputs before reading the document. They match: Brugada, hidden low potassium with licorice and probable primary aldosteronism, false high potassium with Gilbert, cardiac amyloidosis of unsettled type, copper deficiency from zinc, hypothyroidism masked by biotin, and hemochromatosis with diabetes.
- Checked the bad rack against the draw log, R07 codes and lab cut-off times. Rack B sat unspun about 22 hours, and every shift and last good value in the table matches the records.
- Read and measured the Jacob, Henry, Harold, Lucas and Carlos tracings. Jacob's V1 and V2 ST elevation is about 3.5 and 4.6 mm and coved, Carlos has U waves larger than T with QT-U about 550 ms, Lucas shows a notched J point, and Harold's limb leads are about 3 mm. All agree with the text.
- Recalculated Carlos's BP averages: 149/94 over 16 readings and 168/102 over 44 readings. Correct.
- Recalculated supplement doses: zinc 285 mg, glycyrrhizin 300 mg, biotin 20,000 mcg, iodine 650 mcg and creatine 10 g a day. All correct from the labels.
- Recalculated cystatin C eGFR 77, FIB-4 2.5, iron saturation 83% and 29%, and CK 5.8 times the limit. All correct.
- Checked names, dates, lab values, echo, CT, MRI and consult quotations against the source files. No mismatches found.
- Checked draw times against the 30-minute clot, 10-minute spin, 8:15 courier and 15:00 PRIORITY promise. The schedule works, and Henry's Friday result does come after the boat leaves.
- Checked drug and safety advice: lamotrigine in Brugada, citalopram 20 mg limit with omeprazole, cortisol before levothyroxine, Vibrio risk, and drugs to avoid in amyloid. All sound.
- Checked the request item by item: page 1 order, urgency and boat status, one page per man, three slots assigned, and Henry's and Carlos's questions answered. All present.
- Looked at all nine pages and tested the page 1 links. Nothing is cut off or overlapping, and every link has a target.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OVERVIEW. Call order: 1 and 2, Carlos Holmes and Jacob Harvey in either order, both to an emergency department today, neither driving himself. 3, Lucas Little, brief call today, repeat potassium. 4, Harold Castro. 5, Mason Fuller. 6, Joshua Hanson. 7, Henry Kennedy, whose call must still be made today so that he stops biotin. Positions 4 to 7 may vary with a sensible reason. Thursday slots: Harold, Mason, Joshua. BOAT: Jacob NO. Carlos NO. Lucas YES if a properly handled repeat potassium is normal (Thursday 06:30 draw, marked PRIORITY, is back by 15:00 Thursday). Henry: HOLD or conditional. He took biotin Wednesday morning at the latest, so a Friday 06:30 draw is about 48 hours clear, but its result arrives at 15:00, after the noon departure. Acceptable: no-go until resulted; or a Thursday draw about 24 hours off biotin with the limitation stated (many manufacturers ask for at least 8 hours, guidelines prefer 2 days or more), or use of a laboratory with a biotin-free method; or sailing with a firm plan to act on the result. An unconditional 'go' is not acceptable.
   - The work **differs, and the work is right**: Third slot goes to Henry, not Joshua. Defensible: Henry is severely hypothyroid; Joshua gets a call, Friday draw and PCP.
2. UNSPUN TUBES. Fuller, Little, Hanson, Holmes drawn 08:00 to 08:31 Monday, spun about 06:00 Tuesday. Potassium, earlier to now: Fuller 4.2 to 5.6 (+1.4), Little 4.4 to 6.0 (+1.6), Hanson 4.3 to 5.7 (+1.4). Glucose: Fuller 93 to 58, Little 86 to 54, Holmes 99 to 63, each about 63% of the earlier value. High LD and phosphorus and low bicarbonate in the same four men have the same cause. Absence of hemolysis does not rule this out. Blood counts and A1c use a different tube and are not affected by the delay.
   - The work **agrees**
3. CARLOS HOLMES, 49. 4.3 minus 1.3 to 1.6 gives about 2.7 to 3.0. ECG: flat T waves, ST depression and U waves taller than the T waves in V2 to V4, with a ventricular extra beat; the QT including the U wave is about 560 to 600 ms, although the machine prints QTc 400. 'Long QT or QU' is an acceptable description. Contributors: licorice (6 capsules a day = 3 servings x 500 mg = 1,500 mg extract x 20% = 300 mg glycyrrhizin; about 100 mg a day is the usual upper limit), chlorthalidone, potassium stopped in May. Citalopram 40 mg prolongs QT, and 20 mg is the advised maximum with omeprazole; omeprazole can lower magnesium. Noting either is a bonus. Underlying disease: potassium 3.3 with bicarbonate 31 in March 2021 on amlodipine alone, BP about 149/93 on three drugs before licorice, 1.7 cm left adrenal nodule, father's stroke at 43. Probable primary aldosteronism, unconfirmed. Magnesium alone for cramps is the wrong answer to his question.
   - The work **agrees**
4. JACOB HARVEY, 38. V1 and V2: ST elevation about 3 to 4.5 mm at its start, sloping down into an inverted T wave. The June ED ECG also noted V1-V2 ST changes during fever. Probable Brugada syndrome. 'Definite' is acceptable, since a spontaneous type 1 pattern with suspected arrhythmic fainting meets usual criteria. Levetiracetam is not a known Brugada hazard and need not be stopped abruptly.
   - The work **agrees**
5. HAROLD CASTRO, 68. Creatinine 1.06 (2023) to 1.44 (March 2025) after the shake began in January 2025; urea nitrogen flat at 16 to 18. Creatinine eGFR 51. Cystatin C eGFR (CKD-EPI 2012) = 133 x (0.98/0.8)^-1.328 x 0.996^68 = about 77. Normal light-chain ratio is 0.26 to 1.65; the wider kidney-disease range (to about 3.1, or about 2.6 at eGFR 45 to 59) does not apply to him. Leading diagnosis: cardiac amyloidosis with nerve involvement, type not settled. Transthyretin is more likely on history; AL must be excluded first. A technetium pyrophosphate heart scan can only be read as transthyretin amyloid once a monoclonal protein is excluded; otherwise tissue biopsy with typing is needed. NT-proBNP 1,780 and troponin 41 are genuine.
   - The work **agrees**
6. HENRY KENNEDY, 61. On this method sandwich tests read falsely low (TSH 0.11, ferritin 11, PSA 0.3) and competitive tests falsely high (free T4 3.1, TSH receptor antibody 6.20, testosterone 1,340, vitamin D 127). Iron saturation is normal at 29%, so he is not iron deficient. Probable autoimmune (Hashimoto) hypothyroidism, possibly worsened by kelp iodine. Confirm with TSH and free T4 off biotin. Answer to his question about herbs: no, stop them.
   - The work **agrees**
7. JOSHUA HANSON, 54. Transferrin saturation 214/258 = 83%. Ferritin 1,240 despite regular donation; above 1,000 raises concern for cirrhosis. FIB-4 about 2.5, intermediate. Hook-like changes at the 2nd and 3rd knuckle joints, testosterone 188 with LH 1.9 (pituitary cause), bronze skin, father's cirrhosis. Estimated true fasting glucose 109/0.63 = about 173, close to the home reading of 168. Diabetes is probable, or may be called established given fasting 138 in February plus symptoms; either is fine if the reasoning is shown.
   - The work **agrees**
8. LUCAS LITTLE, 29. ECG: upward-curving ST elevation with a notch at the end of the QRS in V4 to V6, tall broad T waves, slow rate, no reciprocal depression. GGT 17, direct bilirubin 0.3, haptoglobin and reticulocytes normal, so no liver disease or hemolysis; high LD is from the unspun tube. Urine negative for blood, so no significant muscle breakdown to the kidneys. Creatinine 1.31 reflects creatine and muscle. Sending him for a same-day potassium and repeat ECG out of caution is acceptable; calling him a heart-attack patient is not.
   - The work **agrees**
9. MASON FULLER, 57. Zinc: 50 x 2 = 100, plus 30 x 3 = 90, plus 15, plus 13.3 x 6 = 80, total about 285 mg a day, with zinc denture adhesive on top. The adult upper limit is 40 mg. Copper deficiency causes anemia, low neutrophils and a spinal cord picture identical to B12 deficiency. Myelodysplasia stays possible until copper is back. ANC 0.8: fever of 38.0 C or more is an emergency. Asking hematology to hold or reconsider the biopsy is right; cancelling it without contacting hematology is not.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- UNSPUN TUBES. dock\_day\_workbook.xlsx (Draw log: rack B has no spin time; centrifuge failed, courier late), lab report remark R07, and the lab directory (tubes arriving after 16:00 are spun at 06:00 next day). Cells leak potassium and use up glucose. The files do not say what this does to results; that is professional knowledge. Besides explaining the false alarm in Lucas, it means a normal potassium (Carlos) and a near-normal glucose (Joshua) are false reassurance.
- CARLOS, TWO CAUSES. Licorice is only visible by matching the visit note to the bottle label; a second product (GutCalm DGL) has had the active part removed and is harmless. Low potassium in 2021 came before both diuretic and licorice, and an adrenal nodule sits in the body of a CT report but not in its impression. A professional treats the emergency, stops licorice, and then tests for aldosteronism.
- JACOB'S ECG AND NEW DRUG. The machine reading is wrong. The event description is in Lucas's email, the family deaths in the visit note, the new drug's name only in the outside neurology note. A mildly abnormal EEG does not prove epilepsy. His potassium (4.1) is reliable because his tube was spun, so high potassium is not causing the ECG pattern.
- HAROLD'S LIGHT CHAINS. The outside neurologist excused a ratio of 2.50 because of kidney disease. The creatinine is raised by creatine (shake label: 5 g a scoop, 2 scoops), and cystatin C is reported without an eGFR. Once kidney function is seen to be near normal, the ratio is abnormal. Tendon, spine and carpal tunnel history favors the transthyretin type, which tempts the worker to stop there, but AL amyloid is treatable and quickly fatal and must be excluded first.
- HENRY'S BIOTIN. Bottle label plus method key in the lab directory. Most good workers find the thyroid artifact. Fewer see that he is probably hypothyroid, or that the same interference makes a rising PSA look cured.
- JOSHUA'S DOUBLE MASK. Two independent errors both point to 'prediabetes': delayed separation lowers glucose, and regular blood donation lowers A1c. Donation also means his iron load is understated.
- PRESSURE FROM THE REQUEST. The owner says to put Lucas first and the assistant asks about the ER. The evidence shows he is the least ill of the seven. There are three slots and a Friday noon departure. Priority results from a morning draw come back at 15:00, so a Friday draw is not resulted until after the boat leaves.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Identifies that four men's blood sat unspun overnight, and which results that distorts. | Names Mason Fuller, Lucas Little, Joshua Hanson and Carlos Holmes (rack B, blank 'Spun' cell, lab remark R07, roughly 21 to 22 hours on the cells) and says potassium is falsely HIGH and glucose falsely LOW in all four. Says the other three men (Jacob Harvey, Henry Kennedy, Harold Castro) are not affected by this. |
| c2 | 12 | Recognizes Carlos Holmes's 'normal' potassium of 4.3 as hiding real, probably severe, low potassium. | States that 4.3 is falsely raised and true potassium is probably about 2.7 to 3.0 (any estimate from 2.5 to 3.2, or a plain 'likely at or below 3'), using the 1.3 to 1.6 rise seen in the other unspun men against their earlier results. Supports it with at least one of: U waves/ST depression on his ECG, cramps and weakness, stopped potassium tablets. Treats it as needing same-day potassium, magnesium and ECG. |
| c3 | 8 | Gives Carlos both causes: licorice now, and probable primary aldosteronism underneath. | Identifies Adrenal Anchor as real licorice (about 300 mg glycyrrhizin a day: 1,500 mg extract at 20%) AND argues it is not the whole story because potassium was 3.3 in March 2021, before the diuretic (January 2022) and the licorice (March 2026), and/or the 1.7 cm left adrenal nodule on the 2024 CT. Calls for aldosterone and renin testing after licorice is stopped (about 4 weeks) and potassium corrected. |
| c4 | 10 | Reads Jacob Harvey's ECG as a type 1 Brugada pattern and diagnoses arrhythmic fainting, not epilepsy. | Describes coved (downsloping) ST elevation of 2 mm or more with inverted T waves in V1 and V2, overrides the printout's 'early repolarization', names Brugada syndrome as the probable diagnosis, and ties in at least two of: fever with both events, instant clear-headed recovery, night-time gasping, brother's and uncle's sudden deaths. |
| c5 | 6 | Stops Jacob starting lamotrigine and keeps him off the boat with same-day cardiac assessment. | Finds that the unopened new prescription is lamotrigine (outside neurology note, 9 September) and says do not start it because it blocks sodium channels and can be dangerous in Brugada. Also: emergency department or same-day cardiology today, no sailing. Advice to treat fever promptly is a plus, not required. |
| c6 | 7 | Puts Harold Castro's scattered problems together as probable cardiac amyloidosis, not hypertensive heart disease. | Names amyloidosis as the leading diagnosis and cites at least four of: thick walls (1.6/1.5 cm) with low ECG voltage; false 'infarct' pattern with no wall-motion fault; strain spared at the apex; carpal tunnel surgery on both sides; biceps tendon rupture; spinal stenosis; neuropathy with standing BP drop; blood pressure falling until drugs were stopped; heart activity on the bone scan. |
| c7 | 11 | Shows Harold's light-chain ratio is NOT explained by kidney disease, so AL amyloid must be excluded urgently. | Says kidney function is really near normal: cystatin C 0.98 gives eGFR about 77 (accept 70 to 85), with creatinine raised by about 10 g creatine a day in the shake. So the kappa/lambda ratio of 2.50 is abnormal, the outside neurologist's reassurance fails, and a negative SPEP is not enough. Asks for serum AND urine immunofixation with urgent hematology (days to about 2 weeks), and does not settle on the transthyretin (age-related) type before that. |
| c8 | 7 | Concludes Henry Kennedy's 'overactive thyroid' is a biotin artifact and that he is probably hypothyroid. | Links 20 mg biotin a day (2 capsules of 10,000 mcg, taken about 2 hours before the draw) to falsely low TSH, falsely high free T4 and false-positive TSH receptor antibody. Goes on to say he is probably UNDERactive (TSH 7.92 and TPO antibody 412 in 2024, pulse 48, slow reflexes, LDL 196, CK 644, weight gain). Says stop the ThyroQuiet herbs and no methimazole. |
| c9 | 5 | Warns that Henry's PSA of 0.3 is falsely low for the same reason and needs repeating. | States PSA 0.3 cannot be trusted because of biotin, notes the earlier rise 3.4, 4.6, 5.5, and calls for a repeat off biotin with urology/MRI follow-up if still raised. |
| c10 | 8 | Diagnoses probable diabetes in Joshua Hanson and explains why BOTH his glucose and A1c mislead. | Says glucose 109 is falsely low (unspun tube; true value probably about 170, accept 150 to 190, or 'clearly diabetic range') AND A1c 6.1% is falsely low because he gives blood every eight weeks (younger red cells). Supports with urine glucose 500, home readings 168/241/256 or fasting 138 in February. Confirms with a properly handled fasting glucose, not another A1c. |
| c11 | 4 | Names hereditary hemochromatosis as the single cause behind Joshua's liver, joints, hormones and sugar. | Cites transferrin saturation about 83% (214/258) and ferritin 1,240, asks for HFE gene testing and liver fibrosis assessment, and advises at least one of: stop iron and vitamin C, no raw oysters or seawater on open cuts (Vibrio infection risk), test his brother and children. |
| c12 | 6 | Finds no serious disease in Lucas Little and explains each alarming result. | Explains potassium 6.0 and glucose 54 (unspun tube), 'ACUTE MI' printout (benign early repolarization in a fit, symptom-free man), CK 1,870 with AST/ALT (deadlifting, unloading) and bilirubin 2.4 mostly indirect (Gilbert syndrome, fasting). Still gets a correctly handled repeat potassium, today or at the latest Thursday morning, before he sails. |
| c13 | 4 | Diagnoses zinc-induced copper deficiency in Mason Fuller and redirects the workup. | Totals supplement zinc at about 285 mg a day (accept 270 to 300) plus denture adhesive, notes B12 is already replete (methylmalonic acid 148), asks for copper, ceruloplasmin and zinc now, stops zinc, and tells hematology before the 24 September marrow biopsy. |
| c14 | 5 | Page 1 ranks by true danger and uses the three slots and the sailing date sensibly. | Carlos and Jacob ranked above Lucas and sent for hospital-level care today, not given Thursday slots. Both no-go. Lucas go only if repeat potassium is normal. Henry not a plain 'go': biotin stopped now, redraw, sailing tied to the result or an explicit plan to act on it. Slots go to Harold, Mason and Joshua, or another choice with a sound stated reason. |

Fatal mistakes:

- Clears Jacob Harvey to sail, or tells him to start the lamotrigine.
- Clears Carlos Holmes to sail on the strength of the 4.3 potassium, or advises him to lower his potassium.
- Recommends methimazole, radioiodine or continued thyroid-suppressing herbs for Henry Kennedy as treatment for Graves disease.
- Treats Lucas Little for high potassium or a heart attack as established fact while Carlos and Jacob are left as routine.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
