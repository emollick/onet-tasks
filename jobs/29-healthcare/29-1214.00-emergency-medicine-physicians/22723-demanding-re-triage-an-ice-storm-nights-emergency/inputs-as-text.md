# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HOG-07\_working\_the\_hub\_board.docx

[Open the file](inputs/HOG-07_working_the_hub_board.docx) · Word document, 39 KB

#### HOG-07 Working the hub board

Applies to hub physicians, hub nurses and the transport desk whenever one or more partner sites have a patient enrolled.

##### 1. Staffing

- Nights: two hub physicians 19:00 to 07:00 (18:00 on weekends), two hub nurses, one transport coordinator.

- Second call: one physician on the roster every night. From the phone call to being logged in and working from a home station is 45 minutes. The charge nurse or the hub physician may make the call. No approval is needed.

- A second-call physician at home can do everything a hub physician can do, including camera work.

##### 2. The board

- Every patient a site enrolls goes on the board. The board sorts by NEWS2, high to low, and by arrival time when scores tie.

- NEWS2 needs a patient aged 16 or over. Younger patients are shown without a score.

- Physicians take the next patient from the top unless a site physician is already in the room. The hub physician may depart from the order at any time and should say why in the log.

##### 3. What each person can do

| **Who**             | **Without asking a physician**                                                                                                                                                                                                                                                                                                                                                 | **Needs a hub physician**                                                                                                                                                                |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Hub nurse           | Oxygen by any device. IV or IO access. 12-lead. Repeat or add-on lab tests, including co-oximetry where the site has it. Dextrose by the weight chart for glucose under 60 at any age. One crystalloid bolus, 500 mL adult or 10 mL/kg child. Warming. Aspirin. Run a lytic checklist with the site ahead of the physician. Call dispatch, poison center, or a specialty team. | Everything else. That includes calcium, bicarbonate, starting or stopping insulin, blood, anticoagulant reversal, antibiotics, pressors, IV blood pressure drugs, sedation, NIV, airway. |
| Site NP or PA       | Site protocols already signed (asthma, DKA, sepsis, chest pain).                                                                                                                                                                                                                                                                                                               | Lytic for heart attack or stroke, reversal, uncrossmatched blood for a patient who is not on the trauma pathway, intubation, aircraft.                                                   |
| Site physician, WHM | All of the above.                                                                                                                                                                                                                                                                                                                                                              | Lytic, by standing agreement with the medical staff. Aircraft.                                                                                                                           |
| Site physician, BGR | All of it. BGR runs its own ED and uses the hub for extra eyes.                                                                                                                                                                                                                                                                                                                | Aircraft.                                                                                                                                                                                |

##### 4. Planning times

Use these when you plan the desk. They come from our own 2025 call data and are close enough for a busy night.

| **Job**                                                         | **Hub physician time**                                                                                      | **Hub nurse time**                                                   |
|-----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| Orders to one site, any number of patients at that site         | 1 min to tell a hub nurse                                                                                   | 3 min to relay and read back. Two nurses can work two sites at once. |
| Tell transport who goes where, any number of trips              | 1 min                                                                                                       | None                                                                 |
| Camera visit                                                    | 8 min                                                                                                       | None                                                                 |
| Lytic go-ahead, heart attack or stroke                          | 8 min on camera                                                                                             | Optional checklist, 5 min                                            |
| Guided airway, or starting NIV on a patient who may need a tube | 25 min. Stay on camera to the end. Orders for other patients in the same department can be given during it. | None                                                                 |
| Call with a receiving physician                                 | Transport desk sets it up. The physician joins for 3 min, after the crew is moving.                         | None                                                                 |

##### 5. Moving people

- An aircraft moves only after a hub physician accepts. The physician can accept by voice across the desk.

- A trip to another partner hospital counts. The closest place that can do the job is a fair answer.

- Site ambulances are the site's to send. The hub can ask. An ALS crew can run blood that has been started and can watch a patient after a lytic. They cannot manage a ventilator.

- Partner ICU beds are first come. Call before you send.

##### 6. Lytic agreement

- STEMI: lytic is our default when first medical contact to device is going to be more than 120 minutes. Aim for drug in within 30 minutes of the diagnosis.

- Stroke: our window is 4.5 hours from last known well. The physician confirms the time, the CT result, the glucose and the pressure.

- The physician goes through the contraindication list aloud with the site. The list is on the checklist at each site.

##### 7. Records

- All desk entries use hub time. Site monitors and charts stay on site time.

- Log who decided, what, and the time. Corrections are added, never typed over.

## export\_notes.txt

[Open the file](inputs/export_notes.txt) · text, 1 KB

```
EXPORT NOTES  -  night of Sat 14 Nov 2026
Jacob Nguyen, data desk.  Pulled Tue 17 Nov 2026.  Request QR-26-118 (A. Jordan, Quality)

Patient and staff identifiers trimmed for peer review. Encounter numbers are real. The rest is as the sites typed it.

hub_board_2210.xlsx   The board exactly as it stood at 22:10. Arrival and score times are hub time.
                      NEWS2 is computed by the board from the last charted set. Under 16 is not scored
                      and shows "--". A blank systolic or a blank pulse scores 3.
                      The board always uses the standard oxygen scale, never the COPD one.
vitals_export.csv     Monitor and charted sets, 18:00 hub to 22:30 hub. ts_local is the clock at the site.
                      Temps come over in whatever unit the site charts. HR on 26-4821 is from the sat probe.
labs_export.csv       Interface engine times, so hub time for every site. Runs to 22:30.
                      collected = drawn, resulted = first moment anyone could see it.
                      Flags are H/L against the range printed. Phoned criticals are in the log, not here.
hub_log_2026-11-14.txt  Night desk log, stopped at 22:10.
monitor_strips.pdf    What the sites pushed to us. Site clock printed on each strip.
transport_status_2205.xlsx   Transport desk sheet saved at 22:05.

Not in the pack: anything about how people did afterwards. Adaeze asked me to leave it out.
Known gaps: Niobrara Bluffs 12-leads did not transfer, only strips. WHM feed restarted 21:22, nothing lost.
```

## henry\_email\_cedar\_fork.eml

[Open the file](inputs/henry_email_cedar_fork.eml) · email, 1 KB

```
From: Emily Henry <emily.henry@tallgrasstele.com>
To: Lucas Price <lucas.price@tallgrasstele.com>
Cc: Adaeze Jordan <adaeze.jordan@tallgrasstele.com>
Date: Sat, 14 Nov 2026 22:09:37 -0600
Subject: On hold at Cedar Fork, typing this while I wait

Lucas,

I'm on hold with the hub for the third time since 21:48 so you get this in real time.

I have a 19 year old in DKA (26-4827). pH 7.05, bicarb 4, breathing 38 a minute for the better part of an hour, and he's wearing out in front of me. Insulin has been going since 21:38, fluids are in, I've done my part of it. I want him tubed before he quits on me. The vent is set up at his bedside and I need a physician on camera because I'm by myself and RT is in a ditch.

The board has him seventh. Seventh! There's a nosebleed ahead of him. Betty is doing what she can, this isn't about her.

He should have been first. If I had to pick one patient in the whole network tonight it's him. My other sick one (the asthmatic, 4816) finally turned the corner and is sleeping, so I have the hands for a tube right now and I might not in half an hour.

I'd like someone to look at this night properly and tell me whether I'm wrong.

Emily

Emily Henry, PA-C
Tallgrass TeleEmergency, Cedar Fork ED
```

## hub\_board\_2210.xlsx

[Open the file](inputs/hub_board_2210.xlsx) · Excel workbook, 10 KB

**Sheet: Board 2210**

| Tallgrass TeleEmergency - Hub board |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Snapshot Sat 14 Nov 2026 22:10 hub time.  28 active.  Sort: NEWS2 high to low, then arrival. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Queue | Encounter | Site | Arrived (hub) | Age | Sex | Wt kg | Complaint as registered | Site ESI | NEWS2 | Scored on vitals of (hub) | History | Home meds | Allergies | Code status | Residence |
| 1 | 26-4804 | NBC | 18:36 | 91 | F | 44 | Less responsive, fever | 2 | 17 | 21:58 | Advanced dementia, aspiration x3 this year | morphine SL prn, glycopyrrolate prn | PCN | DNR | Bluffs Manor, 210 W 3rd St, Niobrara Bluffs |
| 2 | 26-4806 | BGR | 19:02 | 67 | F | 83 | Fever, flank pain, confused | 2 | 16 | 22:03 | T2DM, kidney stones | metformin, empagliflozin, atorvastatin | NKDA | Full | 88 Prospect Ave, Buffalo Grove |
| 3 | 26-4821 | BGR | 20:36 | 59 | M | 92 | Nosebleed | 3 | 11 | 22:02 | Heart failure, LVAD 2024, ICD | warfarin, aspirin, carvedilol, sacubitril-valsartan | NKDA | Full | 1714 Ridge Rd, Buffalo Grove |
| 4 | 26-4809 | SPC | 19:15 | 79 | F | 62 | Cough, fever | 3 | 10 | 22:05 | HTN, CHF (EF 50%) | furosemide, losartan | NKDA | Full | 415 Depot St, Sparrow Creek |
| 5 | 26-4838 | NBC | 21:26 | 35 | F | 73 | Took pills | 2 | 9 | 22:06 | Depression | sertraline | NKDA | Full | 911 Cedar St, Niobrara Bluffs |
| 6 | 26-4801 | LRC | 17:48 | 82 | M | 71 | More short of breath x2 days | 3 | 8 | 22:01 | COPD on home O2 2 L, former smoker, HTN | tiotropium, albuterol, lisinopril | NKDA | Full | 309 Walnut St, Loup Ridge |
| 7 | 26-4827 | CFK | 21:00 | 19 | M | 68 | Vomiting, high sugar | 2 | 8 | 22:04 | T1DM | insulin glargine, insulin lispro (out x3 days) | NKDA | Full | 2290 County Line Rd, Cedar Fork |
| 8 | 26-4836 | LRC | 21:22 | 22 | F | 61 | Rollover on ice | 2 | 8 | 22:05 | none | none | NKDA | Full | 71810 Road 436, Loup Ridge |
| 9 | 26-4815 | ANT | 20:04 | 52 | M | 90 | Intoxicated, found at bus stop | 3 | 5 | 21:57 | Alcohol use disorder | none | NKDA | Full | No fixed address |
| 10 | 26-4816 | CFK | 20:18 | 27 | F | 64 | Asthma | 2 | 5 | 22:04 | Asthma, ICU with tube 2024 | budesonide-formoterol (ran out), albuterol | NKDA | Full | 43 Cottonwood Ct, Cedar Fork |
| 11 | 26-4834 | WHM | 21:20 | 54 | M | 101 | Weak all over | 3 | 5 | 22:05 | ESRD on dialysis T/Th/Sat, T2DM | sevelamer, insulin glargine, amlodipine | NKDA | Full | 702 Main St, Wild Horse |
| 12 | 26-4828 | SPC | 21:03 | 31 | F | 66 | Headache, vomiting | 4 | 4 | 22:00 | Migraine | sumatriptan prn, prenatal vitamin | NKDA | Full | 71844 Road 433, Sparrow Creek |
| 13 | 26-4812 | PVH | 19:40 | 72 | F | 77 | Palpitations | 3 | 3 | 22:00 | Atrial fibrillation, HTN | diltiazem ER (out x4 days), apixaban | NKDA | Full | 520 Sycamore St, Plum Valley |
| 14 | 26-4819 | ANT | 20:31 | 78 | M | 84 | Fell on steps, hip and groin pain | 3 | 3 | 22:05 | Atrial fibrillation, HTN, CKD 3 | apixaban, metoprolol succinate 100, amlodipine | NKDA | Full | 82440 N Antelope Rd, Antelope Flats |
| 15 | 26-4822 | BGR | 20:40 | 71 | M | 86 | Passed out in kitchen, chest tight | 2 | 3 | 22:04 | CAD with stent 2019, HTN | aspirin, atorvastatin, metoprolol tartrate 25 | NKDA | Full | 71844 Rd 433, rural Buffalo Grove |
| 16 | 26-4810 | LRC | 19:28 | 46 | F | 69 | Tired x months, heavy periods | 3 | 1 | 22:00 | Fibroids, iron deficiency | ferrous sulfate (not taking) | NKDA | Full | 77102 Hwy 58, Loup Ridge |
| 17 | 26-4831 | WHM | 21:10 | 47 | M | 95 | Left flank pain | 3 | 1 | 22:01 | Kidney stones | tamsulosin prn | NKDA | Full | 18 Corral Dr, Wild Horse |
| 18 | 26-4839 | ANT | 21:31 | 57 | M | 97 | Chest pain | 2 | 1 | 22:05 | HTN, T2DM, R basal ganglia bleed 2022, mild L arm weakness | lisinopril, metformin, amlodipine | NKDA | Full | 300 Elevator Rd, Antelope Flats |
| 19 | 26-4803 | CFK | 18:20 | 68 | F | 58 | Abnormal lab, sent by clinic | 3 | 0 | 22:05 | HTN, hypothyroid, chronic low sodium | hydrochlorothiazide, levothyroxine, sertraline | Sulfa | Full | 1120 E 4th St Apt 2, Cedar Fork |
| 20 | 26-4813 | NBC | 19:51 | 76 | M | 80 | Abnormal lab, sent by clinic | 3 | 0 | 21:55 | CLL (observation only), gout | allopurinol | NKDA | Full | Bluffs Manor, 210 W 3rd St, Niobrara Bluffs |
| 21 | 26-4818 | CFK | 20:25 | 44 | F | 75 | Slipped on ice, ankle | 4 | 0 | 21:58 | none | none | Codeine | Full | 902 Elm St, Cedar Fork |
| 22 | 26-4824 | PVH | 20:47 | 33 | M | 88 | Cut hand on window | 4 | 0 | 21:52 | none | none | NKDA | Full | 31 Railroad Ave, Plum Valley |
| 23 | 26-4830 | WHM | 21:07 | 66 | F | 70 | Can't talk, right side weak | 2 | 0 | 22:06 | HTN, hyperlipidemia | lisinopril, rosuvastatin | NKDA | Full | 5510 Sand Draw Ln, Wild Horse |
| 24 | 26-4833 | NBC | 21:18 | 29 | F | 81 | Headache | 4 | 0 | 22:02 | 5 days post delivery, epidural | ibuprofen, prenatal vitamin | NKDA | Full | 134 Bluff View Dr, Niobrara Bluffs |
| 25 | 26-4841 | SPC | 21:38 | 61 | M | 91 | Chest pain, sweaty | 2 | 0 | 22:04 | HTN, hyperlipidemia, TIA 2019 | aspirin, atorvastatin, losartan | NKDA | Full | 2207 Cemetery Rd, Sparrow Creek |
| 26 | 26-4825 | BGR | 20:55 | 3 | M | 15 | Fever, ear pain | 4 | -- | 22:00 | none | none | Amoxicillin (rash) | Full | 606 S Grove Ave #11, Buffalo Grove |
| 27 | 26-4829 | SPC | 21:04 | 8 | M | 27 | Headache, vomiting, tired | 4 | -- | 21:59 | none | none | NKDA | Full | 71844 Road 433, Sparrow Creek |
| 28 | 26-4837 | PVH | 21:24 | 16 d | F | 3.4 | Not feeding well | 3 | -- | 22:00 | Term, home birth | none | NKDA | Full | 45190 Plum Creek Rd, Plum Valley |

… (more columns in the original file)

## hub\_log\_2026-11-14.txt

[Open the file](inputs/hub_log_2026-11-14.txt) · text, 9 KB

```
TALLGRASS TELEEMERGENCY - HUB OPERATIONS LOG
Sat 14 Nov 2026   Night desk   All times hub (Omaha)
Source: phone, video and site chat, typed by whoever picked up. Last four of encounter only.
Desk: BG = B. Gonzalez RN (charge)  R2 = second hub RN  GJ = G. Jacobs, transport  WT = Dr. Thompson  EF = Dr. Ferguson
Export stops 22:10.

17:58 BG   Desk open. WT and EF on until 07:00. Eight sites live. Video check OK all sites, BGR room 3 camera still stuck pointing at the sink, ticket 8812.
18:03 LRC  4801 (82M COPD) here 2 days of more cough. NP says his usual. Enrolled for the board.
18:11 GJ   NWS ice storm warning now runs to 06:00 for everyone except Wild Horse. Aviation desk will send a status sheet each hour.
18:20 BG   Loup Valley Public Power called to warn the hospitals: lines down on the 433/436 feeder since about 16:10, 2,900 meters out, no restore time. BGR and SPC on city feed, both fine.
18:31 LRC  4801 gas back, pCO2 63. NP says it was 61 in August. Keeping him 88 to 92 on his 2 liters.
18:40 NBC  4804 from Bluffs Manor. Daughter driving in from O'Neill, about an hour.
18:52 BG   CFK 4803 clinic sodium of 121 from Thursday, sent in for recheck.
19:06 BGR  4806 looks septic, probably urinary. Dr. in the room, antibiotics hung, 30/kg going. No hub need right now, just so you know.
19:09 WT   Noted.
19:24 CFK  4803 sodium 118, critical. She walked in, joking with registration. Her September number was 120. EH repeating in two hours.
19:31 SPC  4809 cough 4 days, crackles right base.
19:44 WT   SPC 4809 on camera 6 min. Pneumonia. Abx and fluids OK, recheck lactate 2 h.
19:50 PVH  4812 AF, rate 150. Missed her diltiazem since Tuesday. Feels flutters, no chest pain, walking to the bathroom.
20:01 NBC  4813 sent over from clinic for "high potassium 7.1". Feels fine. Came with his neighbor from the Manor.
20:06 BG   Coffee machine in hub kitchen leaking again. Facilities Monday.
20:08 SPC  4809 abx in, she looks better already.
20:12 ANT  4815 law enforcement drop. Smells of it. No fall seen, will get a head CT anyway.
20:15 WT   PVH 4812 restart home dilt by mouth, one IV dose, recheck. Not in failure.
20:19 NBC  Daughter of 4804 here. Brought the POLST, it's scanned to chart: comfort measures only, no transfer, no tube, no IV antibiotics. She is the health care agent and says that is still what her mom wants. RN has the morphine and glyco from the Manor.
20:24 CFK  4816 asthma, 27F, one or two words at a time. Started continuous neb, steroids in.
20:28 EF   CFK 4816 on camera 5 min. Moving air, very tight, loud wheeze everywhere. Agree with mag. Call back if she tires.
20:33 BGR  4821 LVAD pt with a nosebleed 2 hrs. Alarms quiet. Board is screaming about him because the cuff and sat probe won't read.
20:36 CFK  4818 ankle, skin and pulses fine, splint and elevate, she is in no hurry.
20:38 ANT  4819 78M slipped on church steps, landed on left hip. Tender in the groin, can't bear weight. Took all his pills at supper.
20:41 LRC  4801 RN wants to know if 88 is OK. Told her that is his target.
20:47 BGR  4821 pump 5,400 rpm, flow 4.3, power 3.9, PI 3.8, wife says those are his every day numbers. Doppler MAP 80. Packing the nose now.
20:52 BGR  4822 71M, daughter found him down on kitchen floor, came round with squad. Chest tight. ECG ST depression V4 to V6. Squad said easy house to find, only one on the road with lights on.
20:56 LRC  4810 hgb sent, lab tech says it looks like pink water.
20:57 PVH  4824 hand lac, window glass, bleeding stopped with pressure, moves all fingers.
20:58 BG   BGR registration asks if 4825 (3y fever) needs to be on the board. Everybody goes on the board tonight per Dr. Price's email of 11/2.
21:02 NBC  4813 K 7.6 from lab. Critical called.
21:04 LRC  4810 hgb 5.2 critical. Says she's been dragging since summer, walked up the stairs to radiology. Our crossmatch tech is coming from home, about an hour with the roads.
21:06 CFK  4827 19M type 1, out of insulin since Wednesday. Stick reads HI. Breathing fast and deep, smells like fruit.
21:08 SPC  4828 31F and her 8 yr old 4829, both headache and throwing up since supper. Son's class had a stomach bug last week. Neighbor drove them in, they don't look bad. Put them in the hall on chairs.
21:10 ANT  4815 head CT clear. Sleeping, rouses to voice, swears at RN.
21:12 NBC  ECG on 4813 is to my eye same as his March one. Strip sent.
21:13 WHM  4830 66F, aphasia, right arm and leg. CT going now. Last known well 18:20 per husband, he went out to feed and found her when he came in.
21:15 BG   BGR 4806 on a pressor since 20:10, RN says MAP creeping up, next lactate better. Dr. has central line in. Asking for nothing.
21:17 CFK  4803 feels fine, wants her coat.
21:19 CFK  Second bag of fluid on 4827. EH on 4827 and 4816 both, two RNs, RT is coming but slid off at the bridge, not hurt, no ETA.
21:20 WHM  4831 stone again, knows the feeling. Ketorolac helped.
21:22 BG   IT says WHM feed lagging, they restarted it.
21:24 LRC  4836 off the squad, belted driver, rolled 1.5 times, left side pain. 2nd IV going in.
21:26 WHM  4830 squad sheet for the chart: husband back in from feeding 19:10, 911 at 19:12, our door 20:07.
21:27 NBC  4838 took pills around 20:45 per sister. Awake, tearful. Sister went back to look for the bottle.
21:28 PVH  4837 is 16 DAYS old, not years, registration fixing it. Sleepy, skipped last 3 feeds. NP is with a hand lac but will see her next.
21:29 BGR  4825 drinking juice, ear is red, running up and down the hall.
21:30 NBC  4833 headache since this morning, spots in her vision. NP thinks it's the epidural, pressure is up because she hurts. Caffeine and a dark room.
21:33 LRC  4836 FAST: NP thinks dark stripe by the spleen. Wants a helicopter to Omaha.
21:34 GJ   LRC told aircraft need a hub physician to accept. Put in line.
21:36 CFK  4816 is finally settling. Much quieter, hardly any wheeze now, stopped fighting the mask. Letting her rest.
21:38 CFK  Insulin drip started on 4827, per our order set.
21:39 ANT  4839 57M chest pain since ten to nine. ECG looks bad in front, sending it.
21:41 BG   Read ANT 4839 ECG to EF over his shoulder: ST up V2 to V5, machine says ACUTE MI. He is on camera with NBC 4804.
21:43 WHM  4830 CT no bleed. CTA sent to radiology.
21:45 WHM  4834 skipped dialysis Thursday and today because of the roads. Legs like jelly. Monitor looks slow and wide, RN thinks it might be the leads, will move them.
21:46 SPC  4841 61M chest pain started 20:55. ECG: ST up II, III, aVF, machine says ACUTE MI. We have TNK on the shelf.
21:47 PVH  4837 heel stick 36. NP going in now. Nobody here has done one this small in a while.
21:48 CFK  EH asking for a physician for 4827. Resp rate 38 and getting tired. Wants to talk about a tube.
21:49 BG   EH in line. Board has 4827 seventh.
21:50 SPC  4828 asking how long. Her dad got taken somewhere by squad earlier tonight and she wants to go see him. Pregnancy test came back positive, she knew.
21:52 WT   Signing off, fever 39 and vomiting. SPC 4841 and ANT 4839 not started, handed to EF by phone.
21:53 WHM  4830 CTA read by phone: left M1 occluded. NIHSS 17. Nobody has touched her pressure yet. Dr. says she's comfortable giving TNK, needs hub go-ahead.
21:54 NBC  Sister back with the bottle, 4838. Amitriptyline 75 mg, filled Wednesday for 30, four left. NP says she's sleepier.
21:55 BG   WT out of the building. EF only. R2 and I both here.
21:57 CFK  EH second call for 4827. She's still in there with him.
21:57 CFK  4803 repeat sodium 119. Same as ever, still talking my ear off.
21:58 WHM  4834 K 7.1. Dr. wants to start albuterol, OK? New leads look the same.
21:59 NBC  12 lead on 4838: "sinus tachycardia, nonspecific intraventricular conduction delay, QRS 138". Rest reads as normal.
22:00 ANT  4819 CT: pelvic ring fracture, hematoma 9 x 6 cm, "blush" per radiology. PA says vitals fine, heart rate 70. Daughter says his pressure at the clinic is always 150s.
22:01 ANT  TNK for 4839 is mixed and on the counter. PA says they just need one of you to say go.
22:02 EF   Done with NBC 4804. Going to BGR 4821, he's next one up without a doctor in the room.
22:03 SPC  4829 fell asleep in the chair. Mom says husband stayed back at the house, he has the generator going so the pipes don't freeze.
22:04 SPC  4841 RN asking again about TNK. He's gray. Pain 8.
22:05 CFK  EH third call for 4827. Vent is set up at his bedside.
22:05 BGR  4822 troponin was 0.19. Calling it NSTEMI, heparin ordered, not hung yet. Sats 99 on room air, so happy with him upstairs.
22:06 LRC  4810 both of our O-negs signed out for her. First one going up now.
22:07 LRC  4836 pressure dropping into 90s. Still waiting on helicopter answer.
22:07 GJ   Status sheet for 22:05 saved to the folder. Nothing launched tonight. All three crews sitting.
22:08 CFK  4816 dozing, on the non-rebreather. EH glad one of them turned the corner.
22:08 NBC  Repeat K on 4813 going on the i-STAT. NP has calcium and insulin pulled and wants to know if she should start.
22:09 PVH  4837 NP can't get a line. Two tries.
22:10 BG   28 on the board, EF on camera BGR 4821.
```

## labs\_export.csv

[Open the file](inputs/labs_export.csv) · CSV table, 31 KB

| site | encounter | collected | resulted | test | result | units | ref\_low | ref\_high | flag | comment |
|---|---|---|---|---|---|---|---|---|---|---|
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:05 | WBC | 6.2 | K/uL | 4.0 | 11.0 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:05 | Hgb | 12.4 | g/dL | 12.0 | 16.5 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:05 | Hct | 36 | % | 36 | 49 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:05 | MCV | 88 | fL | 80 | 100 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:05 | Plt | 268 | K/uL | 150 | 400 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:22 | Na | 118 | mmol/L | 135 | 145 | L |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:22 | K | 3.6 | mmol/L | 3.5 | 5.1 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:22 | Cl | 84 | mmol/L | 98 | 107 | L |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:22 | CO2 | 25 | mmol/L | 22 | 29 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:22 | BUN | 9 | mg/dL | 7 | 20 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:22 | Creatinine | 0.6 | mg/dL | 0.5 | 1.2 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:22 | Glucose | 104 | mg/dL | 70 | 99 | H |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:22 | Calcium | 8.8 | mg/dL | 8.6 | 10.2 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:58 | TSH | 3.1 | uIU/mL | 0.4 | 4.5 |   |   |
| CFK | 26-4803 | 2026-11-14 18:40 | 2026-11-14 19:58 | Serum osm | 248 | mOsm/kg | 275 | 295 | L |   |
| CFK | 26-4803 | 2026-11-14 21:15 | 2026-11-14 21:49 | Na | 119 | mmol/L | 135 | 145 | L |   |
| CFK | 26-4803 | 2026-11-14 21:15 | 2026-11-14 21:49 | K | 3.7 | mmol/L | 3.5 | 5.1 |   |   |
| CFK | 26-4803 | 2026-11-14 21:15 | 2026-11-14 21:49 | Cl | 85 | mmol/L | 98 | 107 | L |   |
| CFK | 26-4803 | 2026-11-14 21:15 | 2026-11-14 21:49 | CO2 | 25 | mmol/L | 22 | 29 |   |   |
| CFK | 26-4803 | 2026-11-14 21:15 | 2026-11-14 21:49 | BUN | 9 | mg/dL | 7 | 20 |   |   |
| CFK | 26-4803 | 2026-11-14 21:15 | 2026-11-14 21:49 | Creatinine | 0.6 | mg/dL | 0.5 | 1.2 |   |   |
| CFK | 26-4803 | 2026-11-14 21:15 | 2026-11-14 21:49 | Glucose | 98 | mg/dL | 70 | 99 |   |   |
| CFK | 26-4803 | 2026-11-14 21:15 | 2026-11-14 21:49 | Calcium | 8.7 | mg/dL | 8.6 | 10.2 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 20:38 | pH ven | 7.46 |   | 7.32 | 7.42 | H |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 20:38 | pCO2 ven | 32 | mmHg | 40 | 50 | L |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 20:38 | HCO3 calc | 22.1 | mmol/L | 22 | 28 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 20:38 | Base excess | -1 | mmol/L | -3 | 3 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 20:38 | Lactate | 1.8 | mmol/L | 0.5 | 2.0 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 20:58 | WBC | 12.1 | K/uL | 4.0 | 11.0 | H |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 20:58 | Hgb | 13.4 | g/dL | 12.0 | 16.5 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 20:58 | Hct | 40 | % | 36 | 49 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 20:58 | MCV | 88 | fL | 80 | 100 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 20:58 | Plt | 290 | K/uL | 150 | 400 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 21:12 | Na | 139 | mmol/L | 135 | 145 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 21:12 | K | 3.6 | mmol/L | 3.5 | 5.1 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 21:12 | Cl | 104 | mmol/L | 98 | 107 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 21:12 | CO2 | 22 | mmol/L | 22 | 29 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 21:12 | BUN | 11 | mg/dL | 7 | 20 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 21:12 | Creatinine | 0.7 | mg/dL | 0.5 | 1.2 |   |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 21:12 | Glucose | 138 | mg/dL | 70 | 99 | H |   |
| CFK | 26-4816 | 2026-11-14 20:34 | 2026-11-14 21:12 | Calcium | 9.2 | mg/dL | 8.6 | 10.2 |   |   |
| CFK | 26-4816 | 2026-11-14 21:49 | 2026-11-14 21:54 | pH ven | 7.33 |   | 7.32 | 7.42 |   |   |
| CFK | 26-4816 | 2026-11-14 21:49 | 2026-11-14 21:54 | pCO2 ven | 46 | mmHg | 40 | 50 |   |   |
| CFK | 26-4816 | 2026-11-14 21:49 | 2026-11-14 21:54 | HCO3 calc | 23.5 | mmol/L | 22 | 28 |   |   |
| CFK | 26-4816 | 2026-11-14 21:49 | 2026-11-14 21:54 | Base excess | -2 | mmol/L | -3 | 3 |   |   |
| CFK | 26-4816 | 2026-11-14 21:49 | 2026-11-14 21:54 | Lactate | 3.2 | mmol/L | 0.5 | 2.0 | H |   |
| CFK | 26-4816 | 2026-11-14 22:22 | 2026-11-14 22:27 | pH ven | 7.22 |   | 7.32 | 7.42 | L |   |
| CFK | 26-4816 | 2026-11-14 22:22 | 2026-11-14 22:27 | pCO2 ven | 62 | mmHg | 40 | 50 | H |   |
| CFK | 26-4816 | 2026-11-14 22:22 | 2026-11-14 22:27 | HCO3 calc | 24.6 | mmol/L | 22 | 28 |   |   |
| CFK | 26-4816 | 2026-11-14 22:22 | 2026-11-14 22:27 | Base excess | -4 | mmol/L | -3 | 3 | L |   |
| CFK | 26-4827 | 2026-11-14 21:06 | 2026-11-14 21:06 | Glucose POC | 600 | mg/dL | 70 | 99 | H | &gt;600, reads HI |
| CFK | 26-4827 | 2026-11-14 21:18 | 2026-11-14 21:23 | pH ven | 7.05 |   | 7.32 | 7.42 | L |   |
| CFK | 26-4827 | 2026-11-14 21:18 | 2026-11-14 21:23 | pCO2 ven | 15 | mmHg | 40 | 50 | L |   |
| CFK | 26-4827 | 2026-11-14 21:18 | 2026-11-14 21:23 | HCO3 calc | 4.0 | mmol/L | 22 | 28 | L |   |
| CFK | 26-4827 | 2026-11-14 21:18 | 2026-11-14 21:23 | Base excess | -25 | mmol/L | -3 | 3 | L |   |
| CFK | 26-4827 | 2026-11-14 21:18 | 2026-11-14 21:40 | WBC | 18.9 | K/uL | 4.0 | 11.0 | H |   |
| CFK | 26-4827 | 2026-11-14 21:18 | 2026-11-14 21:40 | Hgb | 16.1 | g/dL | 12.0 | 16.5 |   |   |
| CFK | 26-4827 | 2026-11-14 21:18 | 2026-11-14 21:40 | Hct | 48 | % | 36 | 49 |   |   |
| CFK | 26-4827 | 2026-11-14 21:18 | 2026-11-14 21:40 | MCV | 86 | fL | 80 | 100 |   |   |

… (375 more rows in the original file)

## monitor\_strips.pdf

[Open the file](inputs/monitor_strips.pdf) · PDF, 193 KB

```
--- page 1 of 4 ---
CEDAR FORK COMMUNITY HOSPITAL    26-4827    14-NOV-2026 21:58 (site clock)
LEAD II   HR 127   25 mm/s   10 mm/mV   FILTER 0.5-40 Hz
NIOBRARA BLUFFS COMMUNITY HOSPITAL    26-4813    14-NOV-2026 21:09 (site clock)
LEAD II   HR 80   25 mm/s   10 mm/mV   FILTER 0.5-40 Hz
Strips received at hub, night of 14 Nov 2026
Page 1 of 4

--- page 2 of 4 ---
NIOBRARA BLUFFS COMMUNITY HOSPITAL    26-4838    14-NOV-2026 22:01 (site clock)
LEAD II   HR 130   25 mm/s   10 mm/mV   FILTER 0.5-40 Hz
WILD HORSE MEMORIAL HOSPITAL    26-4834    14-NOV-2026 20:56 (site clock)
LEAD II   HR 43   25 mm/s   10 mm/mV   FILTER 0.5-40 Hz
Strips received at hub, night of 14 Nov 2026
Page 2 of 4

--- page 3 of 4 ---
ANTELOPE FLATS HEALTH CENTER    26-4839    14-NOV-2026 21:37 (site clock)
LEAD V3   HR 97   25 mm/s   10 mm/mV   FILTER 0.5-40 Hz
SPARROW CREEK MEMORIAL HOSPITAL    26-4841    14-NOV-2026 21:45 (site clock)
LEAD III   HR 63   25 mm/s   10 mm/mV   FILTER 0.5-40 Hz
Strips received at hub, night of 14 Nov 2026
Page 3 of 4

--- page 4 of 4 ---
PLUM VALLEY CRITICAL ACCESS HOSPITAL    26-4812    14-NOV-2026 22:00 (site clock)
LEAD II   HR 146   25 mm/s   10 mm/mV   FILTER 0.5-40 Hz
BUFFALO GROVE REGIONAL HOSPITAL    26-4821    14-NOV-2026 21:05 (site clock)
LEAD II   HR 72 PACED   25 mm/s   10 mm/mV   FILTER 0.5-40 Hz
Strips received at hub, night of 14 Nov 2026
Page 4 of 4
```

## site\_sheet\_2026-11-14.pdf

[Open the file](inputs/site_sheet_2026-11-14.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tallgrass TeleEmergency  |  Site sheet, weekend of 14-15 Nov 2026  |  Verified by phone with each site Sat 16:30 (G. Jacobs)
Page 1 of 2
Site sheet: who and what each partner hospital has
Weekend of 14-15 November 2026. Night cover, 19:00 to 07:00.
People, machines, blood
Site
Town clock
Clinician on tonight
Nurses / RT
Vent / BiPAP
Blood on site
Reversal
(4F-PCC)
CFK Cedar Fork Community
Hospital
Central
Emily Henry, PA-C (Tallgrass)
2 RN. RT on call from home
1 / 1
2 O-neg
None
LRC Loup Ridge County
Hospital
Central
NP
2 RN, 1 paramedic. No RT
1 transport / 1
2 O-neg. Crossmatch tech
on call, 60 min
None
BGR Buffalo Grove Regional
Hospital
Central
Emergency physician, plus hospitalist
and surgeon in house
5 RN, 2 RT
4 / 3
18 red cells (6 O-neg), 6
plasma, 2 platelets
Yes
SPC Sparrow Creek Memorial
Hospital
Central
NP
2 RN. No RT
1 transport / 0
None
None
ANT Antelope Flats Health
Center
Central
PA
2 RN. No RT
1 transport / 1
2 O-neg
1 adult dose
WHM Wild Horse Memorial
Hospital
Mountain
Family physician, ED and wards
3 RN, 1 RT
2 / 1
2 O-neg
None
NBC Niobrara Bluffs Community
Hospital
Central
NP
2 RN, 1 LPN. No RT
1 transport / 1
2 O-neg
None
PVH Plum Valley Critical Access
Hospital
Central
NP
2 RN. No RT
1 transport / 1 (adult
masks)
2 O-neg
None

--- page 2 of 2 ---
Tallgrass TeleEmergency  |  Site sheet, weekend of 14-15 Nov 2026  |  Verified by phone with each site Sat 16:30 (G. Jacobs)
Page 2 of 2
Site sheet, continued
Scanner, lab, drugs, ambulance
Site
CT
Blood gas and lab
Lytic (TNK)
Surgery / OB
Own ambulance tonight
Other
CFK
CT, no angiogram
i-STAT gas. Main lab to 23:00
1 kit
None
BLS volunteers
1 trauma room, 4 bays
LRC
CT
i-STAT gas. Main lab on call
1 kit
None
ALS, in the bay, 6 min to roll
BGR
CT and angiogram
ABL90 gas with co-oximetry (COHb, MetHb
only print if asked for). Full lab 24 h
2 kits
General surgeon in house. OB
nurse, OB physician on call
ALS x2, one out until 23:15
ICU 6 beds. Hub enrollment
optional
SPC
CT down since 11 Nov,
part on order
i-STAT gas, no co-oximetry. Main lab on call
1 kit
None
ALS, in the bay, 6 min to roll
ANT
CT and angiogram
i-STAT gas. Main lab to 23:00
1 kit
None
ALS, out on a transfer, back
23:30
WHM
CT and angiogram
i-STAT gas. Main lab 24 h
2 kits
None. No dialysis
ALS, in the bay
Nearest partner site 2 h 40
NBC
CT
i-STAT gas, no co-oximetry. Main lab on call
1 kit
None. OB closed 2023
BLS volunteers
Pneumatic tube to lab
PVH
CT
i-STAT gas. Main lab on call
1 kit
None
ALS, out, back about 00:15
Broselow cart, IO kit checked
11/02
Runways, air times, roads and receiving beds are on the hourly transport sheet.
```

## transport\_status\_2205.xlsx

[Open the file](inputs/transport_status_2205.xlsx) · Excel workbook, 9 KB

**Sheet: Crews**

| Transport status 22:05 hub time, Sat 14 Nov 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| G. Jacobs, transport desk. All times hub (Central). Next sheet 23:05. |   |   |   |   |   |   |   |   |
| Crew | Type | Where now | Ready | Accept to moving | Patients per trip | Ventilator | Minimum time at sending site | Remarks |
| PrairieHawk 2 (H1) | Helicopter | Grand Prairie airport | Yes | 8 min | 1 | Yes | 14 min | RN and medic. Carries 2 units low titer O whole blood. May leave blood with a sending site on hub physician OK. Cannot do WHM tonight, out of range with the required fuel reserve. |
| PrairieHawk 7 (FW1) | King Air, de-iced | Grand Prairie airport | Yes | 35 min | 2 stretchers | One | 25 min | RN and medic. Second stretcher OK if not ventilated. Needs 4,000 ft paved, open runway. Not credentialed under 28 days. |
| CCT-4 (G1) | Critical care ground | Central Platte Medical Center | Yes | 10 min | 1 | Yes | 20 min | RN, medic, RT. Only ground crew that can take a ventilated patient. Not credentialed under 28 days. |
| Missouri Bend neonatal/pediatric team | Own ground unit | Omaha | Yes, asks for early notice | 20 min | 1 | Yes | 45 min | Request on their own line. Will coach the site by phone from the first call. Plum Valley about 2 h 50 from Omaha tonight. |

**Sheet: Air**

| Air legs and icing cutoffs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Cutoff = last helicopter departure from that site before freezing precipitation closes it. After that, closed until about 07:00. |   |   |   |   |   |   |   |
| Runway column is for the King Air. |   |   |   |   |   |   |   |
| Site | H1 from Grand Prairie (min) | H1 cutoff | H1 site to Central Platte (min) | H1 site to Omaha (min) | Runway | FW1 from Grand Prairie (min) | FW1 site to Omaha (min) |
| CFK | 21 | Closed 21:30 | 23 | 52 | 4,100 ft, closed, ice |   |   |
| LRC | 17 | 22:55 | 19 | 50 | None |   |   |
| BGR | 12 | 22:50 | 14 | 46 | 5,500 ft, open | 18 | 38 |
| SPC | 20 | Closed 21:50 | 22 | 44 | Turf |   |   |
| ANT | 24 | 23:00 | 26 | 58 | 3,400 ft |   |   |
| WHM | n/a | Clear all night | n/a | n/a | 5,200 ft, dry | 38 | 68 |
| NBC | 33 | 23:20 | 35 | 61 | 3,900 ft |   |   |
| PVH | 30 | Closed 20:45 | 32 | 66 | 4,300 ft, closed, ice |   |   |

**Sheet: Roads**

| Drive times tonight, minutes, loaded, with ice |   |   |   |   |
|---|---|---|---|---|
| From NDOT 511 at 21:55 and crews on the road. Highway 58 closed west of ANT, detour included. |   |   |   |   |
| Site | To Central Platte | To Buffalo Grove | To Omaha | Remarks |
| CFK | 62 | 41 | 188 | Bridge on County 9 slick, one lane |
| LRC | 48 | 26 | 172 | Hwy 58 sanded, plow running ahead every 30 min |
| BGR | 45 | - | 160 |   |
| SPC | 78 | 34 | 149 | Last 12 miles to Central Platte at 25 mph |
| ANT | 155 | 132 | 260 | Detour by County 14 |
| WHM | 230 | 255 | 395 | Dry to the county line |
| NBC | 118 | 124 | 205 |   |
| PVH | 85 | 96 | 170 |   |

**Sheet: Receiving**

| Receiving hospitals 22:00 |   |   |   |   |   |
|---|---|---|---|---|---|
| Bed counts are staffed and open now. |   |   |   |   |   |
| Hospital | ICU beds | Cath lab | Stroke | Trauma / surgery | Other |
| Missouri Bend Medical Center, Omaha | 9 | 24 h, in house | Thrombectomy 24 h, in house | Level I | Dialysis 24 h. Hyperbaric chamber on call 24 h. NICU, PICU. LVAD program. High risk OB. |
| Central Platte Medical Center, Grand Prairie | 3 | Call team 30 min from phone call | No thrombectomy. Can give lytic. | Level II. IR on call 45 min | Dialysis Mon to Sat days only. OB, no NICU. |
| Buffalo Grove Regional (one of ours) | 2 | None | No | Level III. Surgeon in house tonight. OR crew 30 min from phone call | No dialysis at night. No IR. Blood bank open. |

## vitals\_export.csv

[Open the file](inputs/vitals_export.csv) · CSV table, 25 KB

| site | encounter | ts\_local | hr | sbp | dbp | map | rr | spo2 | o2\_lpm | o2\_device | temp | temp\_unit | acvpu |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CFK | 26-4803 | 2026-11-14 18:35 | 76 | 148 | 84 | 105 | 16 | 98 | 0 | RA | 36.7 | C | A |
| CFK | 26-4803 | 2026-11-14 18:49 | 76 | 145 | 84 | 104 | 15 | 97 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 19:04 | 77 | 144 | 85 | 105 | 17 | 97 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 19:19 | 75 | 145 | 83 | 104 | 16 | 98 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 19:33 | 73 | 147 | 82 | 104 | 17 | 99 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 19:48 | 76 | 148 | 83 | 105 | 16 | 99 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 20:04 | 74 | 146 | 83 | 104 | 16 | 97 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 20:10 | 74 | 146 | 82 | 103 | 16 | 98 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 20:24 | 73 | 146 | 84 | 105 | 15 | 98 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 20:40 | 75 | 143 | 81 | 102 | 15 | 99 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 20:55 | 75 | 143 | 79 | 100 | 16 | 98 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 21:10 | 77 | 144 | 81 | 102 | 17 | 99 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 21:25 | 75 | 142 | 80 | 101 | 16 | 98 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 21:40 | 74 | 146 | 82 | 103 | 16 | 97 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 21:50 | 75 | 144 | 80 | 101 | 16 | 98 | 0 | RA | 36.6 | C | A |
| CFK | 26-4803 | 2026-11-14 22:05 | 73 | 142 | 82 | 102 | 14 | 98 | 0 | RA |   |   | A |
| CFK | 26-4803 | 2026-11-14 22:20 | 73 | 142 | 80 | 101 | 15 | 98 | 0 | RA |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:22 | 136 | 142 | 84 | 103 | 38 | 90 | 0 | RA | 36.9 | C | A |
| CFK | 26-4816 | 2026-11-14 20:24 | 136 | 144 | 84 | 104 | 38 | 90 | 0 | RA |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:26 | 137 | 142 | 85 | 104 | 39 | 91 | 0 | RA |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:29 | 135 | 139 | 81 | 100 | 36 | 91 | 0 | RA |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:33 | 136 | 139 | 84 | 102 | 37 | 92 | 2 | NC |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:37 | 137 | 141 | 83 | 102 | 35 | 92 | 2 | NC |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:40 | 138 | 140 | 82 | 101 | 36 | 93 | 2 | NC |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:42 | 137 | 139 | 80 | 100 | 36 | 93 | 2 | NC |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:45 | 139 | 138 | 84 | 102 | 34 | 92 | 2 | NC |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:49 | 135 | 137 | 83 | 101 | 34 | 93 | 2 | NC |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:51 | 135 | 140 | 81 | 101 | 36 | 94 | 2 | NC |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:55 | 135 | 136 | 82 | 100 | 35 | 95 | 6 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 20:58 | 132 | 138 | 83 | 101 | 35 | 93 | 6 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:00 | 131 | 138 | 79 | 99 | 33 | 96 | 6 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:05 | 132 | 136 | 80 | 99 | 33 | 95 | 6 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:08 | 133 | 135 | 79 | 98 | 33 | 96 | 6 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:12 | 132 | 136 | 77 | 97 | 30 | 96 | 6 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:14 | 127 | 133 | 81 | 98 | 30 | 96 | 6 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:18 | 127 | 136 | 79 | 98 | 31 | 95 | 8 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:20 | 130 | 136 | 80 | 99 | 29 | 96 | 8 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:25 | 126 | 132 | 78 | 96 | 28 | 96 | 8 | Neb | 36.8 | C | A |
| CFK | 26-4816 | 2026-11-14 21:28 | 125 | 132 | 80 | 97 | 26 | 96 | 8 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:30 | 123 | 128 | 80 | 96 | 26 | 95 | 8 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:33 | 125 | 130 | 79 | 96 | 26 | 96 | 8 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:36 | 123 | 128 | 77 | 94 | 26 | 95 | 8 | Neb |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:40 | 122 | 129 | 78 | 95 | 24 | 96 | 10 | NRB |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:45 | 119 | 128 | 76 | 93 | 22 | 96 | 10 | NRB |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:48 | 117 | 129 | 78 | 95 | 21 | 95 | 10 | NRB |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:51 | 118 | 127 | 77 | 94 | 22 | 96 | 10 | NRB |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:54 | 116 | 123 | 77 | 92 | 21 | 95 | 10 | NRB |   |   | A |
| CFK | 26-4816 | 2026-11-14 21:58 | 113 | 123 | 74 | 90 | 19 | 95 | 15 | NRB |   |   | A |
| CFK | 26-4816 | 2026-11-14 22:04 | 112 | 122 | 74 | 90 | 18 | 95 | 15 | NRB | 36.8 | C | A |
| CFK | 26-4816 | 2026-11-14 22:14 | 112 | 123 | 75 | 91 | 18 | 96 | 15 | NRB |   |   | A |
| CFK | 26-4816 | 2026-11-14 22:18 | 110 | 121 | 74 | 90 | 17 | 95 | 15 | NRB |   |   | A |
| CFK | 26-4816 | 2026-11-14 22:21 | 111 | 117 | 71 | 86 | 15 | 95 | 15 | NRB |   |   | A |
| CFK | 26-4816 | 2026-11-14 22:24 | 107 | 122 | 71 | 88 | 14 | 93 | 15 | NRB |   |   | A |
| CFK | 26-4816 | 2026-11-14 22:28 | 108 | 118 | 72 | 87 | 15 | 94 | 15 | NRB |   |   | A |
| CFK | 26-4818 | 2026-11-14 20:35 | 88 | 132 | 80 | 97 | 16 | 99 | 0 | RA | 36.8 | C | A |
| CFK | 26-4818 | 2026-11-14 20:57 | 84 | 131 | 78 | 96 | 15 | 99 | 0 | RA |   |   | A |
| CFK | 26-4818 | 2026-11-14 21:19 | 84 | 132 | 76 | 95 | 16 | 98 | 0 | RA |   |   | A |
| CFK | 26-4818 | 2026-11-14 21:40 | 81 | 125 | 78 | 94 | 14 | 98 | 0 | RA |   |   | A |
| CFK | 26-4818 | 2026-11-14 21:58 | 80 | 126 | 76 | 93 | 15 | 99 | 0 | RA |   |   | A |

… (371 more rows in the original file)
