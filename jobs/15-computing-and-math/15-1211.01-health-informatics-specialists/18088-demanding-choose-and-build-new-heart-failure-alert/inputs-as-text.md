# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_RE\_alert\_rules\_data.eml

[Open the file](inputs/FW_RE_alert_rules_data.eml) · email, 2 KB

```
From: Terry Grant <tgrant@oldharborvna.org>
To: Evelyn Ferguson <eferguson@oldharborvna.org>
Date: Tue, 10 Nov 2026 16:52:08 -0500
Subject: FW: RE: alert rules, data for Maxine

Evelyn, the back and forth so far, so you have it before Maxine writes to you. T.

-----Original Message-----
From: Lucas Mendoza <lmendoza@oldharborvna.org>
Sent: Tuesday, November 10, 2026 3:31 PM
To: Terry Grant; Joshua Wong; Graciela Fuller
Subject: RE: alert rules, data for Maxine

Extracts are done and in the folder: readings, alert log, patient list with holds. All times are Boston time. v3 went in at midnight going into July 1 with nothing carried over from the old rules, so the log starts clean.

The sandbox is free from now to the holidays. I load whatever .json I am given, I do not build rules from a Word table any more, not after last time. If the file breaks a limit in the guide it bounces.

Lucas

-----Original Message-----
From: Joshua Wong <jwong@oldharborvna.org>
Sent: Tuesday, November 10, 2026 1:07 PM
To: Terry Grant; Lucas Mendoza; Graciela Fuller
Subject: RE: alert rules, data for Maxine

One thing for whoever uses the log. Alerting was down all day August 18 and 19 for the Carewick upgrade. Readings still came in but no alerts were raised, we went through the readings by hand. So there is a hole in the log on those two days.

Also the minutes in the log are what we typed in, they are honest but they are rounded.

Josh

-----Original Message-----
From: Graciela Fuller <gfuller@oldharborvna.org>
Sent: Tuesday, November 10, 2026 11:40 AM
To: Terry Grant
Subject: RE: alert rules, data for Maxine

Disposition codes, since Maxine asked:
REVIEWED = opened it, looked at the chart, no call
CALLED_NOACT = called the patient, nothing changed
PROVIDER = called the doctor's office, no order came back
MEDCHG = called, and a medication was changed
VISIT = sent a nurse out

PD in the RN column is per diem.

The Carewick rep told Maxine their pack would cut our alerts by 90 percent. I am all for that.

Graciela
```

## carewick\_hf\_essentials\_pack.json

[Open the file](inputs/carewick_hf_essentials_pack.json) · JSON data, 2 KB

```
{
  "schema": "hearthline-rules/4",
  "set_name": "Carewick HF Essentials",
  "version": "2026.2",
  "loaded_at": null,
  "mode": "LIVE",
  "max_weight_step_lb": 0,
  "rules": [
    {
      "rule_id": "HFE-1",
      "label": "Rapid weight gain, 1 day",
      "type": "CHANGE",
      "metric": "WEIGHT",
      "value": 3,
      "compare_to": "WINDOW_MIN",
      "lookback_hours": 24,
      "lockout_hours": 72,
      "worklist": "RN",
      "message": "Rapid weight gain detected. Review patient."
    },
    {
      "rule_id": "HFE-2",
      "label": "Weight gain, 1 week",
      "type": "CHANGE",
      "metric": "WEIGHT",
      "value": 5,
      "compare_to": "WINDOW_MIN",
      "lookback_hours": 168,
      "lockout_hours": 72,
      "worklist": "RN",
      "message": "Weekly weight gain detected. Review patient."
    },
    {
      "rule_id": "HFE-3",
      "label": "High systolic",
      "type": "THRESHOLD",
      "metric": "SBP",
      "operator": "GT",
      "value": 160,
      "consecutive": 1,
      "lockout_hours": 72,
      "worklist": "RN",
      "message": "Elevated blood pressure. Review patient."
    },
    {
      "rule_id": "HFE-4",
      "label": "Fast pulse",
      "type": "THRESHOLD",
      "metric": "HR",
      "operator": "GT",
      "value": 110,
      "consecutive": 1,
      "lockout_hours": 72,
      "worklist": "RN",
      "message": "Elevated heart rate. Review patient."
    },
    {
      "rule_id": "HFE-5",
      "label": "Low oxygen",
      "type": "THRESHOLD",
      "metric": "SPO2",
      "operator": "LT",
      "value": 90,
      "consecutive": 1,
      "lockout_hours": 72,
      "worklist": "RN",
      "message": "Low SpO2. Review patient."
    }
  ]
}
```

## committee\_minutes\_2026-10-21.docx

[Open the file](inputs/committee_minutes_2026-10-21.docx) · Word document, 38 KB

#### Joint Telemonitoring Committee

Old Harbor Visiting Nurse Association and Tremont Physicians Network ACO  
Minutes, Wednesday 21 October 2026, 12:00 to 1:10 pm, Morrissey Blvd, Room 3B and by video

Present: Maxine Bowman (Tremont, chair), Dwight Crawford MD (Tremont), Terry Grant (Old Harbor, telehealth manager), Timothy Tidwell (Old Harbor, VP clinical operations), Graciela Fuller RN, Joshua Wong RN, Olga Carroll (telehealth technician), Lucas Mendoza (platform administrator). Minutes: T. Grant.

##### 1. Last meeting

Minutes of 16 September accepted. Batteries for the blood pressure cuffs have been re-ordered (PO 88-2417). Interpreter line for install visits is now Boston Language Partners.

##### 2. New patients in January

Tremont is bringing in the Weymouth and Randolph practices. Timothy expects about 330 patients on service on a typical day from the first full week of January. Mix of patients should look much like today. The contract amendment is with legal at both ends. Install visits start 7 December.

Lucas has 20 new HL-3 hubs in the stockroom for this and 45 more on order for the second half of January.

##### 3. Staffing

Timothy confirmed there is no new money for telehealth staff before July 2027. Everyone should plan on what we have:

| Worklist | Who                                  | When staffed          | Time set aside for alerts   |
|----------|--------------------------------------|-----------------------|-----------------------------|
| RN       | Two telehealth RNs, Monday to Friday | 8:00 am to 4:30 pm    | 90 minutes each, 180 in all |
| RN       | One RN, Saturday and Sunday          | 8:00 am to 12:00 noon | 120 minutes                 |
| TECH     | Olga, Monday to Friday only          | 8:30 am to 12:30 pm   | 120 minutes of calls        |

The rest of the RN day is scheduled calls, teaching and discharge planning. Monday holidays are staffed as ordinary weekdays. An alert raised when a worklist is not staffed waits for the next shift. Olga timed her outreach calls for three weeks in September: about 8 minutes each with the notes.

Olga handles equipment and "are you all right, we have not heard from you" calls. She passes anyone with symptoms, and anyone she cannot reach, to the RN.

##### 4. What we want from the alert rules

Long discussion. The committee settled on the following for judging any set of rules:

1.  The admissions that matter are unplanned hospital stays, inpatient or observation, with heart failure as the principal diagnosis, for patients who were on service and not on hold when they went in.

2.  A stay counts as caught if at least one alert for that patient, on either worklist, was in front of staff no later than 24 hours before the admission and no earlier than 7 days before it. "In front of staff" means the time it was raised if that worklist was staffed then, otherwise the start of its next shift.

3.  We would like at least 7 in 10 caught.

4.  Each worklist has to be cleared the day it lands.

Graciela: at the moment most alerts get a look at the chart and nothing else because there are so many. Under the new rules every RN alert gets a phone call to the patient. Agreed.

##### 5. Where the rules come from

Three on the table: carry on with v3, switch to the Carewick HF Essentials pack, or the set Dr. Crawford is writing up. Maxine will ask Old Harbor informatics to look at all three. It need not be one of the three as it stands. Dr. Crawford signs off the clinical content for Tremont, Timothy for Old Harbor.

##### 6. Any other business

Two complaints about the hub voice prompt being too loud. Lucas to send the volume instructions round again. Next meeting Wednesday 2 December 2026, 12:00. Papers by noon Friday 27 November. New rules go on Monday 4 January 2027.

## crawford\_proposed\_rules\_draft2.docx

[Open the file](inputs/crawford_proposed_rules_draft2.docx) · Word document, 37 KB

#### Proposed heart failure alert rules

Dwight Crawford, MD, Cardiology, Tremont Physicians Network  
3 November 2026, draft 2

My aim is simple: I would rather we were called about ten people who are fine than miss the one who is not. I have set these tight on purpose. I filled in the Hearthline fields as best I could from the guide Lucas sent.

| No. | What                    | Fires when                               | Compared with                     | Repeat no sooner than | Worklist |
|-----|-------------------------|------------------------------------------|-----------------------------------|-----------------------|----------|
| 1   | Weight up overnight     | 2 lb or more                             | Lowest weight, previous 24 hours  | 24 hours              | RN       |
| 2   | Weight up over the week | 5 lb or more                             | Lowest weight, previous 168 hours | 24 hours              | RN       |
| 3   | Systolic high           | over 150                                 |                                   | 24 hours              | RN       |
| 4   | Systolic low            | under 90                                 |                                   | 24 hours              | RN       |
| 5   | Pulse fast              | over 100                                 |                                   | 24 hours              | RN       |
| 6   | Pulse slow              | under 50                                 |                                   | 24 hours              | RN       |
| 7   | Oxygen low              | under 92                                 |                                   | 24 hours              | RN       |
| 8   | Nothing received        | 24 hours or more since last transmission |                                   | 24 hours              | RN       |

All single readings. Everything not mentioned can stay at the Hearthline default.

On number 3: uncontrolled pressure is the commonest cause of heart failure in our patients, especially with preserved ejection fraction. I would want a good reason before dropping it.

On number 7: I know some of the lung patients sit at 90 or 91 all day. I could live with something different for them if the system allows it, but I do not want anyone with no oxygen alert at all.

## hearthline\_alert\_log\_2026Q3.csv

[Open the file](inputs/hearthline_alert_log_2026Q3.csv) · CSV table, 459 KB

| alert\_id | patient\_id | rule\_id | value | raised\_at | worked\_at | rn | handle\_min | disposition | note |
|---|---|---|---|---|---|---|---|---|---|
| AL260700001 | OH-10332 | V3-1 | 162.2 | 2026-07-01 05:38:13 | 2026-07-01 08:00:00 | GF | 3 | REVIEWED | above enrollment wt, longstanding |
| AL260700003 | OH-10941 | V3-1 | 177.0 | 2026-07-01 05:53:49 | 2026-07-01 08:00:00 | GF | 15 | CALLED\_NOACT | Feels fine, ate out |
| AL260700008 | OH-10941 | V3-6 | 91.0 | 2026-07-01 05:53:49 | 2026-07-01 08:00:00 | GF | 1 | REVIEWED | COPD baseline |
| AL260700011 | OH-11285 | V3-1 | 232.2 | 2026-07-01 05:58:54 | 2026-07-01 08:00:00 | JW | 4 | REVIEWED |   |
| AL260700014 | OH-11413 | V3-1 | 178.2 | 2026-07-01 06:00:57 | 2026-07-01 08:00:00 | JW | 1 | REVIEWED | same as yest |
| AL260700017 | OH-11413 | V3-2 | 156.0 | 2026-07-01 06:00:57 | 2026-07-01 08:00:00 | JW | 2 | REVIEWED |   |
| AL260700020 | OH-10872 | V3-1 | 230.4 | 2026-07-01 06:02:44 | 2026-07-01 08:00:00 | JW | 4 | REVIEWED | above enrollment wt, longstanding |
| AL260700022 | OH-11411 | V3-1 | 238.8 | 2026-07-01 06:13:02 | 2026-07-01 08:00:00 | GF | 4 | REVIEWED | same as yest |
| AL260700025 | OH-10339 | V3-6 | 91.0 | 2026-07-01 06:23:35 | 2026-07-01 08:00:00 | GF | 3 | REVIEWED | usual for pt |
| AL260700029 | OH-11923 | V3-1 | 173.6 | 2026-07-01 06:29:37 | 2026-07-01 08:00:00 | GF | 4 | REVIEWED | same as yest |
| AL260700032 | OH-11609 | V3-1 | 225.0 | 2026-07-01 06:31:42 | 2026-07-01 08:00:00 | GF | 3 | REVIEWED |   |
| AL260700033 | OH-11284 | V3-1 | 235.2 | 2026-07-01 06:37:18 | 2026-07-01 08:00:00 | JW | 2 | REVIEWED | same as yest |
| AL260700038 | OH-11555 | V3-4 | 104.0 | 2026-07-01 06:45:56 | 2026-07-01 08:00:00 | GF | 3 | REVIEWED | known AF |
| AL260700040 | OH-10664 | V3-1 | 183.6 | 2026-07-01 06:53:13 | 2026-07-01 08:00:00 | JW | 5 | REVIEWED |   |
| AL260700044 | OH-11975 | V3-1 | 198.2 | 2026-07-01 06:55:36 | 2026-07-01 08:00:00 | GF | 1 | REVIEWED |   |
| AL260700045 | OH-11985 | V3-6 | 91.0 | 2026-07-01 07:03:13 | 2026-07-01 08:00:00 | GF | 4 | REVIEWED |   |
| AL260700048 | OH-11056 | V3-2 | 153.0 | 2026-07-01 07:04:31 | 2026-07-01 08:00:00 | GF | 4 | REVIEWED |   |
| AL260700051 | OH-12052 | V3-1 | 192.8 | 2026-07-01 07:06:48 | 2026-07-01 08:00:00 | GF | 4 | REVIEWED |   |
| AL260700055 | OH-12806 | V3-2 | 161.0 | 2026-07-01 07:08:20 | 2026-07-01 08:00:00 | JW | 3 | REVIEWED | ok yest |
| AL260700057 | OH-11073 | V3-1 | 150.0 | 2026-07-01 07:12:44 | 2026-07-01 08:00:00 | JW | 14 | CALLED\_NOACT | Feels fine, ate out |
| AL260700062 | OH-11925 | V3-1 | 222.6 | 2026-07-01 07:13:17 | 2026-07-01 08:00:00 | JW | 4 | REVIEWED |   |
| AL260700064 | OH-10768 | V3-1 | 175.8 | 2026-07-01 07:14:38 | 2026-07-01 08:00:00 | GF | 3 | REVIEWED |   |
| AL260700066 | OH-10250 | V3-1 | 219.8 | 2026-07-01 07:14:54 | 2026-07-01 08:00:00 | GF | 3 | REVIEWED | same as yest |
| AL260700071 | OH-12201 | V3-1 | 190.2 | 2026-07-01 07:14:57 | 2026-07-01 08:00:00 | JW | 3 | REVIEWED |   |
| AL260700072 | OH-10486 | V3-1 | 173.2 | 2026-07-01 07:15:21 | 2026-07-01 08:00:00 | GF | 2 | REVIEWED |   |
| AL260700077 | OH-12132 | V3-6 | 90.0 | 2026-07-01 07:19:12 | 2026-07-01 08:00:00 | GF | 4 | REVIEWED |   |
| AL260700078 | OH-10752 | V3-1 | 157.8 | 2026-07-01 07:20:44 | 2026-07-01 08:00:00 | JW | 2 | REVIEWED |   |
| AL260700082 | OH-10288 | V3-1 | 229.8 | 2026-07-01 07:22:24 | 2026-07-01 08:00:00 | JW | 4 | REVIEWED |   |
| AL260700084 | OH-12803 | V3-1 | 187.2 | 2026-07-01 07:27:35 | 2026-07-01 08:00:00 | JW | 18 | CALLED\_NOACT | No edema, no SOB |
| AL260700089 | OH-10879 | V3-6 | 91.0 | 2026-07-01 07:30:01 | 2026-07-01 08:00:00 | JW | 3 | REVIEWED |   |
| AL260700092 | OH-11382 | V3-1 | 242.6 | 2026-07-01 07:30:35 | 2026-07-01 08:00:00 | GF | 3 | REVIEWED |   |
| AL260700094 | OH-11382 | V3-4 | 102.0 | 2026-07-01 07:30:35 | 2026-07-01 08:00:00 | GF | 1 | REVIEWED |   |
| AL260700098 | OH-10242 | V3-1 | 219.2 | 2026-07-01 07:31:46 | 2026-07-01 08:00:00 | JW | 10 | CALLED\_NOACT | Feels fine, ate out |
| AL260700100 | OH-12034 | V3-6 | 91.0 | 2026-07-01 07:32:51 | 2026-07-01 08:00:00 | GF | 3 | REVIEWED |   |
| AL260700102 | OH-11910 | V3-1 | 239.4 | 2026-07-01 07:35:02 | 2026-07-01 08:00:00 | JW | 4 | REVIEWED |   |
| AL260700107 | OH-10277 | V3-1 | 219.2 | 2026-07-01 07:35:49 | 2026-07-01 08:00:00 | JW | 3 | REVIEWED |   |
| AL260700110 | OH-11568 | V3-1 | 220.6 | 2026-07-01 07:36:15 | 2026-07-01 08:00:00 | JW | 11 | CALLED\_NOACT | No edema, no SOB |
| AL260700113 | OH-10608 | V3-1 | 190.6 | 2026-07-01 07:36:24 | 2026-07-01 08:00:00 | JW | 13 | CALLED\_NOACT | Feels fine, ate out |
| AL260700114 | OH-10608 | V3-2 | 159.0 | 2026-07-01 07:36:24 | 2026-07-01 08:00:00 | JW | 2 | REVIEWED | single reading |
| AL260700117 | OH-10801 | V3-1 | 210.4 | 2026-07-01 07:36:47 | 2026-07-01 08:00:00 | JW | 5 | REVIEWED |   |
| AL260700121 | OH-12441 | V3-1 | 217.8 | 2026-07-01 07:40:48 | 2026-07-01 08:00:00 | JW | 13 | CALLED\_NOACT | No edema, no SOB |
| AL260700124 | OH-12019 | V3-4 | 106.0 | 2026-07-01 07:42:34 | 2026-07-01 08:00:00 | JW | 3 | REVIEWED |   |
| AL260700126 | OH-10647 | V3-1 | 121.4 | 2026-07-01 07:44:42 | 2026-07-01 08:00:00 | JW | 3 | REVIEWED | above enrollment wt, longstanding |
| AL260700130 | OH-11209 | V3-2 | 161.0 | 2026-07-01 07:47:18 | 2026-07-01 08:00:00 | GF | 3 | REVIEWED |   |
| AL260700134 | OH-12385 | V3-1 | 174.6 | 2026-07-01 07:48:03 | 2026-07-01 08:00:00 | JW | 3 | REVIEWED | same as yest |
| AL260700137 | OH-12327 | V3-6 | 91.0 | 2026-07-01 07:51:39 | 2026-07-01 08:00:00 | GF | 4 | REVIEWED |   |
| AL260700139 | OH-12212 | V3-2 | 156.0 | 2026-07-01 07:52:42 | 2026-07-01 08:00:00 | JW | 5 | REVIEWED | ok yest |
| AL260700143 | OH-11633 | V3-2 | 154.0 | 2026-07-01 08:00:29 | 2026-07-01 08:00:29 | JW | 3 | REVIEWED | ok yest |
| AL260700145 | OH-11093 | V3-1 | 252.6 | 2026-07-01 08:01:33 | 2026-07-01 08:01:33 | GF | 2 | REVIEWED | above enrollment wt, longstanding |
| AL260700148 | OH-11079 | V3-1 | 212.8 | 2026-07-01 08:01:37 | 2026-07-01 08:01:37 | GF | 3 | REVIEWED | above enrollment wt, longstanding |
| AL260700151 | OH-12120 | V3-1 | 193.4 | 2026-07-01 08:04:29 | 2026-07-01 08:04:29 | GF | 3 | REVIEWED |   |
| AL260700154 | OH-11403 | V3-1 | 218.8 | 2026-07-01 08:06:31 | 2026-07-01 08:06:31 | GF | 2 | REVIEWED | same as yest |
| AL260700156 | OH-11403 | V3-6 | 91.0 | 2026-07-01 08:06:31 | 2026-07-01 08:06:31 | JW | 2 | REVIEWED |   |
| AL260700160 | OH-11053 | V3-1 | 173.2 | 2026-07-01 08:08:08 | 2026-07-01 08:08:08 | GF | 12 | CALLED\_NOACT | No edema, no SOB |
| AL260700164 | OH-11367 | V3-1 | 220.4 | 2026-07-01 08:11:32 | 2026-07-01 08:11:32 | GF | 4 | REVIEWED |   |
| AL260700167 | OH-10478 | V3-1 | 178.2 | 2026-07-01 08:15:08 | 2026-07-01 08:15:08 | JW | 4 | REVIEWED |   |
| AL260700168 | OH-12710 | V3-1 | 229.2 | 2026-07-01 08:15:57 | 2026-07-01 08:15:57 | JW | 6 | REVIEWED |   |
| AL260700171 | OH-10447 | V3-4 | 109.0 | 2026-07-01 08:21:24 | 2026-07-01 08:21:24 | GF | 2 | REVIEWED |   |
| AL260700175 | OH-10390 | V3-1 | 160.0 | 2026-07-01 08:22:42 | 2026-07-01 08:22:42 | GF | 3 | REVIEWED | above enrollment wt, longstanding |

… (4,877 more rows in the original file)

## hearthline\_patients\_2026Q3.xlsx

[Open the file](inputs/hearthline_patients_2026Q3.xlsx) · Excel workbook, 23 KB

**Sheet: Enrollment**

| patient\_id | age | sex | town | referring\_practice | hf\_type | enroll\_date | disenroll\_date | disenroll\_reason | baseline\_weight\_lb | tags | hub\_model |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OH-10211 | 77 | M | Jamaica Plain | Tremont Street Medical | HFpEF | 2026-01-12 |   |   | 168.8 |   | HL-3 |
| OH-10222 | 78 | F | Hyde Park | Tremont Street Medical | HFrEF | 2026-02-18 | 2026-09-16 | Patient request | 205.4 |   | HL-3 |
| OH-10242 | 89 | M | Mattapan | Codman Hill Primary Care | HFmrEF | 2026-03-21 |   |   | 209.5 | COPD;HOME\_O2 | HL-3 |
| OH-10250 | 78 | M | Quincy | Quincy Shore Medical Group | HFpEF | 2026-06-19 |   |   | 212.4 | AFIB | HL-3 |
| OH-10254 | 92 | M | Mattapan | Quincy Shore Medical Group | HFpEF | 2026-08-18 |   |   | 235.7 |   | HL-3 |
| OH-10272 | 67 | M | Randolph | Neponset Family Practice | HFrEF | 2026-07-26 |   |   | 279.3 | AFIB | HL-3 |
| OH-10277 | 76 | F | Weymouth | Codman Hill Primary Care | HFmrEF | 2026-01-18 |   |   | 215.2 | CKD | HL-3 |
| OH-10285 | 71 | M | Jamaica Plain | Codman Hill Primary Care | HFrEF | 2026-09-07 |   |   | 204.9 | AFIB;COPD | HL-3 |
| OH-10288 | 76 | F | Milton | Quincy Shore Medical Group | HFpEF | 2025-11-09 |   |   | 219.4 | CKD | HL-3 |
| OH-10291 | 68 | F | Hyde Park | Quincy Shore Medical Group | HFpEF | 2026-03-04 | 2026-09-20 | Hospice | 242.6 | AFIB | HL-3 |
| OH-10326 | 79 | M | Weymouth | Forest Hills Cardiology | HFpEF | 2026-03-04 | 2026-09-26 | Goals met | 210.2 |   | HL-3 |
| OH-10332 | 86 | F | Randolph | Quincy Shore Medical Group | HFpEF | 2026-01-05 |   |   | 157.8 |   | HL-3 |
| OH-10333 | 79 | F | Milton | Tremont Street Medical | HFrEF | 2026-07-11 |   |   | 182.4 |   | HL-3 |
| OH-10339 | 74 | F | Quincy | Forest Hills Cardiology | HFmrEF | 2025-12-09 |   |   | 187.5 | AFIB;COPD;HOME\_O2 | HL-3 |
| OH-10343 | 73 | F | Mattapan | Codman Hill Primary Care | HFrEF | 2026-07-03 |   |   | 186.7 |   | HL-3 |
| OH-10351 | 83 | F | Milton | Ashmont Internal Medicine | HFrEF | 2026-01-01 |   |   | 179.9 | CKD | HL-3 |
| OH-10367 | 86 | M | Randolph | Tremont Street Medical | HFrEF | 2026-07-12 |   |   | 260.6 | AFIB;COPD;HOME\_O2 | HL-3 |
| OH-10369 | 76 | F | East Boston | Neponset Family Practice | HFrEF | 2026-07-17 |   |   | 160.2 | CKD | HL-3 |
| OH-10372 | 74 | M | Weymouth | Codman Hill Primary Care | HFrEF | 2026-06-24 |   |   | 241.8 | AFIB;COPD | HL-1 |
| OH-10385 | 83 | M | Dedham | Quincy Shore Medical Group | HFpEF | 2025-10-13 |   |   | 240.8 | AFIB | HL-3 |
| OH-10390 | 76 | M | Randolph | Codman Hill Primary Care | HFrEF | 2026-04-09 | 2026-09-21 | Hospice | 151 | CKD | HL-3 |
| OH-10393 | 83 | F | Randolph | Codman Hill Primary Care | HFpEF | 2026-08-31 |   |   | 201.4 | AFIB;CKD | HL-3 |
| OH-10404 | 72 | F | Weymouth | Neponset Family Practice | HFmrEF | 2026-02-10 |   |   | 211.1 | CKD | HL-3 |
| OH-10413 | 84 | F | Revere | Forest Hills Cardiology | HFmrEF | 2026-08-17 |   |   | 208.4 | AFIB;COPD;HOME\_O2 | HL-3 |
| OH-10416 | 86 | F | East Boston | Codman Hill Primary Care | HFpEF | 2026-08-24 |   |   | 163.7 |   | HL-3 |
| OH-10417 | 72 | M | Chelsea | Quincy Shore Medical Group | HFrEF | 2026-06-12 |   |   | 198.6 | CKD | HL-3 |
| OH-10420 | 72 | M | Hyde Park | Tremont Street Medical | HFmrEF | 2026-04-18 |   |   | 159.8 | AFIB | HL-3 |
| OH-10431 | 85 | F | East Boston | Tremont Street Medical | HFrEF | 2025-10-18 | 2026-07-08 | Deceased | 219 | CKD | HL-3 |
| OH-10440 | 72 | M | Quincy | Forest Hills Cardiology | HFpEF | 2025-10-31 | 2026-09-24 | Goals met | 210.6 | COPD;HOME\_O2 | HL-3 |
| OH-10444 | 68 | M | Dorchester | Codman Hill Primary Care | HFmrEF | 2026-03-01 | 2026-08-13 | Goals met | 194 | CKD | HL-3 |
| OH-10447 | 68 | M | Dedham | Forest Hills Cardiology | HFpEF | 2026-06-16 |   |   | 195.7 | AFIB;CKD | HL-3 |
| OH-10478 | 70 | F | Mattapan | Tremont Street Medical | HFrEF | 2026-04-29 | 2026-09-06 | Hospice | 174.4 | AFIB | HL-3 |
| OH-10479 | 74 | M | Milton | Tremont Street Medical | HFpEF | 2026-08-24 |   |   | 166.5 |   | HL-3 |
| OH-10486 | 70 | F | Weymouth | Codman Hill Primary Care | HFmrEF | 2026-02-23 |   |   | 161.3 | CKD | HL-3 |
| OH-10487 | 86 | M | South Boston | Quincy Shore Medical Group | HFrEF | 2026-07-26 |   |   | 216.5 |   | HL-3 |
| OH-10511 | 76 | F | Mattapan | Ashmont Internal Medicine | HFrEF | 2026-08-31 |   |   | 234.4 |   | HL-3 |
| OH-10528 | 89 | F | Dedham | Codman Hill Primary Care | HFrEF | 2026-05-18 |   |   | 230.6 | CKD | HL-3 |
| OH-10544 | 71 | F | Braintree | Ashmont Internal Medicine | HFrEF | 2026-08-21 |   |   | 216.6 |   | HL-3 |
| OH-10552 | 83 | M | Revere | Forest Hills Cardiology | HFmrEF | 2026-08-28 |   |   | 271.8 |   | HL-3 |
| OH-10584 | 81 | M | Weymouth | Tremont Street Medical | HFrEF | 2026-09-08 |   |   | 173.4 | AFIB | HL-3 |
| OH-10588 | 65 | M | Jamaica Plain | Ashmont Internal Medicine | HFmrEF | 2026-01-14 | 2026-09-03 | Hospice | 202.5 | AFIB | HL-3 |
| OH-10599 | 87 | M | Randolph | Ashmont Internal Medicine | HFmrEF | 2026-07-05 |   |   | 190.9 |   | HL-3 |
| OH-10601 | 78 | F | Revere | Codman Hill Primary Care | HFrEF | 2026-07-07 |   |   | 167.3 | COPD | HL-3 |
| OH-10608 | 85 | F | Roslindale | Ashmont Internal Medicine | HFrEF | 2026-06-12 |   |   | 178.7 | CKD | HL-3 |
| OH-10613 | 72 | M | South Boston | Quincy Shore Medical Group | HFmrEF | 2025-10-17 | 2026-08-25 | Hospice | 120.9 | AFIB;COPD;HOME\_O2 | HL-3 |
| OH-10623 | 74 | M | Roslindale | Forest Hills Cardiology | HFmrEF | 2025-11-10 |   |   | 189.4 | AFIB;CKD | HL-3 |
| OH-10627 | 81 | F | Dedham | Ashmont Internal Medicine | HFpEF | 2026-03-18 |   |   | 158.3 | AFIB;CKD | HL-3 |
| OH-10632 | 64 | M | Roslindale | Tremont Street Medical | HFpEF | 2026-05-24 | 2026-09-23 | Patient request | 161.3 | CKD | HL-3 |
| OH-10644 | 90 | F | Revere | Neponset Family Practice | HFrEF | 2026-08-15 |   |   | 159 | AFIB | HL-3 |
| OH-10647 | 77 | M | Dedham | Neponset Family Practice | HFrEF | 2026-03-26 | 2026-08-22 | Goals met | 115.1 | COPD;HOME\_O2 | HL-3 |
| OH-10652 | 81 | M | South Boston | Forest Hills Cardiology | HFpEF | 2026-08-30 |   |   | 216.2 | CKD | HL-3 |
| OH-10664 | 72 | F | Revere | Neponset Family Practice | HFpEF | 2026-06-21 |   |   | 180.5 | AFIB;CKD | HL-3 |
| OH-10667 | 89 | M | Mattapan | Codman Hill Primary Care | HFrEF | 2026-07-28 |   |   | 153.8 | CKD | HL-3 |
| OH-10683 | 66 | F | Milton | Quincy Shore Medical Group | HFpEF | 2026-04-14 | 2026-08-18 | Hospice | 156.9 | AFIB;CKD | HL-3 |
| OH-10702 | 74 | F | Braintree | Neponset Family Practice | HFmrEF | 2025-11-12 |   |   | 228.9 | COPD;HOME\_O2 | HL-3 |
| OH-10704 | 73 | M | Randolph | Neponset Family Practice | HFpEF | 2025-10-17 |   |   | 205.5 | AFIB;CKD | HL-3 |
| OH-10709 | 76 | M | Chelsea | Ashmont Internal Medicine | HFpEF | 2026-02-25 |   |   | 104 | CKD;COPD | HL-3 |
| OH-10720 | 81 | M | Dedham | Ashmont Internal Medicine | HFpEF | 2026-08-21 |   |   | 181.3 | CKD | HL-3 |
| OH-10735 | 80 | M | Milton | Codman Hill Primary Care | HFpEF | 2026-06-23 |   |   | 205.1 | AFIB | HL-3 |

… (189 more rows in the original file)

**Sheet: Holds**

| patient\_id | hold\_reason | hold\_start | hold\_end |
|---|---|---|---|
| OH-11284 | PATIENT\_PAUSE | 2026-07-04 09:00 | 2026-07-08 12:00 |
| OH-12554 | SNF\_REHAB | 2026-07-06 11:00 | 2026-07-10 12:00 |
| OH-12117 | SNF\_REHAB | 2026-07-06 13:00 | 2026-07-15 13:00 |
| OH-10601 | TRAVEL | 2026-07-11 09:00 | 2026-07-22 13:00 |
| OH-10291 | EQUIPMENT | 2026-07-13 13:00 | 2026-07-25 12:00 |
| OH-11073 | HOSPITAL | 2026-07-15 11:00 | 2026-07-20 12:00 |
| OH-11411 | HOSPITAL | 2026-07-16 10:00 | 2026-07-18 11:00 |
| OH-11079 | SNF\_REHAB | 2026-07-16 10:00 | 2026-07-27 09:00 |
| OH-11791 | SNF\_REHAB | 2026-07-16 13:00 | 2026-07-24 13:00 |
| OH-11413 | PATIENT\_PAUSE | 2026-07-17 09:00 | 2026-07-30 12:00 |
| OH-10367 | SNF\_REHAB | 2026-07-17 14:00 | 2026-07-29 11:00 |
| OH-11209 | HOSPITAL | 2026-07-18 09:00 | 2026-07-22 09:00 |
| OH-10339 | EQUIPMENT | 2026-07-18 12:00 | 2026-07-29 10:00 |
| OH-12554 | TRAVEL | 2026-07-19 09:00 | 2026-08-01 10:00 |
| OH-12270 | HOSPITAL | 2026-07-19 09:22 | 2026-07-23 10:00 |
| OH-12806 | HOSPITAL | 2026-07-21 09:08 | 2026-07-27 14:00 |
| OH-10739 | PATIENT\_PAUSE | 2026-07-22 14:00 | 2026-07-26 13:00 |
| OH-10250 | HOSPITAL | 2026-07-23 09:53 | 2026-07-26 12:00 |
| OH-12045 | HOSPITAL | 2026-07-23 14:00 | 2026-07-24 15:00 |
| OH-11427 | SNF\_REHAB | 2026-07-24 12:00 | 2026-08-07 12:00 |
| OH-12117 | EQUIPMENT | 2026-07-26 10:00 | 2026-07-31 11:00 |
| OH-11749 | HOSPITAL | 2026-07-26 10:00 | 2026-07-28 14:00 |
| OH-10702 | SNF\_REHAB | 2026-07-27 13:00 | 2026-08-02 12:00 |
| OH-12430 | TRAVEL | 2026-07-27 14:00 | 2026-08-08 13:00 |
| OH-11490 | HOSPITAL | 2026-07-28 14:00 | 2026-07-31 12:00 |
| OH-10735 | HOSPITAL | 2026-07-29 09:00 | 2026-08-03 11:00 |
| OH-12260 | SNF\_REHAB | 2026-07-29 10:00 | 2026-08-07 10:00 |
| OH-10420 | HOSPITAL | 2026-07-29 14:00 | 2026-08-04 15:00 |
| OH-10478 | HOSPITAL | 2026-07-31 11:00 | 2026-08-06 13:00 |
| OH-12064 | HOSPITAL | 2026-08-01 09:00 | 2026-08-02 13:00 |
| OH-12574 | SNF\_REHAB | 2026-08-01 10:00 | 2026-08-10 09:00 |
| OH-10588 | HOSPITAL | 2026-08-03 13:00 | 2026-08-09 12:00 |
| OH-10486 | HOSPITAL | 2026-08-04 09:00 | 2026-08-06 12:00 |
| OH-11284 | HOSPITAL | 2026-08-05 13:00 | 2026-08-07 09:00 |
| OH-11726 | HOSPITAL | 2026-08-06 09:24 | 2026-08-09 14:00 |
| OH-11371 | HOSPITAL | 2026-08-07 09:27 | 2026-08-12 10:00 |
| OH-11965 | HOSPITAL | 2026-08-09 09:05 | 2026-08-11 10:00 |
| OH-11902 | HOSPITAL | 2026-08-09 11:00 | 2026-08-14 12:00 |
| OH-11491 | HOSPITAL | 2026-08-10 15:00 | 2026-08-11 13:00 |
| OH-10369 | PATIENT\_PAUSE | 2026-08-12 12:00 | 2026-08-19 11:00 |
| OH-12503 | TRAVEL | 2026-08-13 12:00 | 2026-08-22 11:00 |
| OH-11403 | HOSPITAL | 2026-08-13 13:00 | 2026-08-15 15:00 |
| OH-11093 | HOSPITAL | 2026-08-14 09:54 | 2026-08-18 10:00 |
| OH-11285 | TRAVEL | 2026-08-14 10:00 | 2026-08-28 11:00 |
| OH-10417 | HOSPITAL | 2026-08-15 12:00 | 2026-08-20 15:00 |
| OH-11853 | TRAVEL | 2026-08-15 14:00 | 2026-08-23 13:00 |
| OH-12260 | EQUIPMENT | 2026-08-16 10:00 | 2026-08-29 13:00 |
| OH-10702 | TRAVEL | 2026-08-16 14:00 | 2026-08-21 10:00 |
| OH-10664 | SNF\_REHAB | 2026-08-18 14:00 | 2026-08-27 09:00 |
| OH-10820 | HOSPITAL | 2026-08-19 09:28 | 2026-08-21 12:00 |
| OH-11879 | EQUIPMENT | 2026-08-19 11:00 | 2026-08-26 12:00 |
| OH-10623 | HOSPITAL | 2026-08-20 10:00 | 2026-08-22 09:00 |
| OH-10277 | HOSPITAL | 2026-08-21 09:00 | 2026-08-26 13:00 |
| OH-11382 | HOSPITAL | 2026-08-21 12:00 | 2026-08-23 10:00 |
| OH-10242 | EQUIPMENT | 2026-08-24 13:00 | 2026-09-01 10:00 |
| OH-12659 | HOSPITAL | 2026-08-24 15:00 | 2026-08-28 10:00 |
| OH-11173 | HOSPITAL | 2026-08-25 09:41 | 2026-08-29 12:00 |
| OH-12052 | HOSPITAL | 2026-08-25 11:00 | 2026-08-29 11:00 |
| OH-12333 | TRAVEL | 2026-08-25 13:00 | 2026-09-03 10:00 |

… (31 more rows in the original file)

**Sheet: Field notes**

| Field | Meaning |
|---|---|
| enroll\_date / disenroll\_date | First and last day on service. Blank disenroll\_date = still on service at 30 Sep 2026. |
| baseline\_weight\_lb | Weight recorded by the installer at enrollment. Not updated afterwards. |
| tags | Problem tags on the Hearthline patient record, semicolon separated. |
| hub\_model | Model of the in-home hub. |
| Holds | Entered by hand when someone is away, in hospital or between devices. hold\_end blank = still open at 30 Sep 2026. Hospital holds are entered when we find out, so they usually start late. |
| Extract | Run by L. Mendoza 2026-11-06 08:14. Anyone on service for any part of 1 Jul to 30 Sep 2026. |

## hearthline\_readings\_2026Q3.csv

[Open the file](inputs/hearthline_readings_2026Q3.csv) · CSV table, 1.1 MB

| session\_id | patient\_id | measured\_at | received\_at | weight\_lb | sbp | dbp | hr | spo2 |
|---|---|---|---|---|---|---|---|---|
| 4410233 | OH-10976 | 2026-07-01 05:24 | 2026-07-01 05:24:20 | 178.4 | 147 | 91 | 80 | 96 |
| 4410234 | OH-10332 | 2026-07-01 05:37 | 2026-07-01 05:38:13 | 162.2 | 123 | 76 | 74 | 96 |
| 4410235 | OH-10941 | 2026-07-01 05:52 | 2026-07-01 05:53:49 | 177.0 | 119 | 72 | 68 | 91 |
| 4410236 | OH-11440 | 2026-07-01 05:56 | 2026-07-01 05:57:55 | 156.0 | 115 | 72 | 58 | 95 |
| 4410237 | OH-11285 | 2026-07-01 05:56 | 2026-07-01 05:58:54 | 232.2 | 126 | 78 | 65 | 95 |
| 4410238 | OH-10444 | 2026-07-01 06:00 | 2026-07-01 06:00:53 | 194.6 | 127 | 74 | 76 | 98 |
| 4410239 | OH-11413 | 2026-07-01 06:00 | 2026-07-01 06:00:57 | 178.2 | 156 | 78 | 70 | 97 |
| 4410240 | OH-10872 | 2026-07-01 06:01 | 2026-07-01 06:02:44 | 230.4 | 148 | 92 | 67 | 95 |
| 4410241 | OH-10735 | 2026-07-01 06:07 | 2026-07-01 06:09:12 | 205.8 | 115 | 63 | 94 | 97 |
| 4410242 | OH-10588 | 2026-07-01 06:09 | 2026-07-01 06:10:19 | 201.8 | 107 | 65 | 81 | 96 |
| 4410243 | OH-12260 | 2026-07-01 06:09 | 2026-07-01 06:11:59 | 225.8 | 111 | 59 | 69 | 98 |
| 4410244 | OH-11411 | 2026-07-01 06:10 | 2026-07-01 06:13:02 | 238.8 | 118 | 67 | 73 | 97 |
| 4410245 | OH-11330 | 2026-07-01 06:12 | 2026-07-01 06:15:31 | 181.8 | 118 | 82 | 77 | 92 |
| 4410246 | OH-11620 | 2026-07-01 06:17 | 2026-07-01 06:20:02 | 108.4 | 125 | 80 | 90 | 97 |
| 4410247 | OH-10339 | 2026-07-01 06:20 | 2026-07-01 06:23:35 | 188.4 | 124 | 80 | 81 | 91 |
| 4410248 | OH-10222 | 2026-07-01 06:21 | 2026-07-01 06:24:14 | 205.6 | 112 | 70 | 86 | 96 |
| 4410249 | OH-10385 | 2026-07-01 06:27 | 2026-07-01 06:27:25 | 242.4 | 136 | 74 | 85 | 97 |
| 4410250 | OH-11258 | 2026-07-01 06:25 | 2026-07-01 06:28:56 | 200.4 | 98 | 70 | 73 | 95 |
| 4410251 | OH-12579 | 2026-07-01 06:26 | 2026-07-01 06:29:27 | 160.8 | 124 | 75 | 100 | 96 |
| 4410252 | OH-11923 | 2026-07-01 06:29 | 2026-07-01 06:29:37 | 173.6 | 127 | 69 | 99 | 95 |
| 4410253 | OH-12667 | 2026-07-01 06:28 | 2026-07-01 06:29:46 | 206.8 | 129 | 80 | 62 | 97 |
| 4410254 | OH-10440 | 2026-07-01 06:28 | 2026-07-01 06:30:21 | 209.0 | 108 | 61 | 72 | 92 |
| 4410255 | OH-12559 | 2026-07-01 06:28 | 2026-07-01 06:30:35 | 137.4 | 121 | 78 | 95 | 94 |
| 4410256 | OH-11609 | 2026-07-01 06:29 | 2026-07-01 06:31:42 | 225.0 | 145 | 89 | 99 | 98 |
| 4410257 | OH-12601 | 2026-07-01 06:33 | 2026-07-01 06:33:37 | 109.6 | 125 | 75 | 63 | 98 |
| 4410258 | OH-11427 | 2026-07-01 06:36 | 2026-07-01 06:37:15 | 214.5 | 147 | 88 | 64 | 95 |
| 4410259 | OH-11284 | 2026-07-01 06:37 | 2026-07-01 06:37:18 | 235.2 | 113 | 73 | 86 | 95 |
| 4410260 | OH-10632 | 2026-07-01 06:40 | 2026-07-01 06:40:17 | 163.2 | 121 | 83 | 78 | 96 |
| 4410261 | OH-12791 | 2026-07-01 06:44 | 2026-07-01 06:45:24 | 224.4 | 125 | 75 | 75 | 92 |
| 4410262 | OH-11555 | 2026-07-01 06:42 | 2026-07-01 06:45:56 | 144.8 | 108 | 61 | 104 | 92 |
| 4410263 | OH-11879 | 2026-07-01 06:44 | 2026-07-01 06:47:03 | 238.0 | 117 | 70 | 70 | 92 |
| 4410264 | OH-10741 | 2026-07-01 06:46 | 2026-07-01 06:48:06 | 222.4 | 99 | 61 | 74 | 95 |
| 4410265 | OH-10417 | 2026-07-01 06:46 | 2026-07-01 06:48:49 | 200.0 | 122 | 71 | 87 | 96 |
| 4410266 | OH-12451 | 2026-07-01 06:46 | 2026-07-01 06:49:50 | 201.8 | 115 | 65 | 79 | 94 |
| 4410267 | OH-10291 | 2026-07-01 06:50 | 2026-07-01 06:52:41 | 241.0 | 112 | 76 | 77 | 96 |
| 4410268 | OH-10664 | 2026-07-01 06:53 | 2026-07-01 06:53:13 | 183.6 | 108 | 67 | 91 | 94 |
| 4410269 | OH-10404 | 2026-07-01 06:52 | 2026-07-01 06:54:04 | 207.2 | 98 | 67 | 63 | 96 |
| 4410270 | OH-12360 | 2026-07-01 06:54 | 2026-07-01 06:54:55 | 203.8 | 131 | 63 | 62 | 94 |
| 4410271 | OH-11975 | 2026-07-01 06:54 | 2026-07-01 06:55:36 | 198.2 | 150 | 83 | 81 | 96 |
| 4410272 | OH-12574 | 2026-07-01 06:56 | 2026-07-01 06:58:57 | 175.4 | 96 | 78 | 70 | 97 |
| 4410273 | OH-10528 | 2026-07-01 06:57 | 2026-07-01 07:00:50 | 230.0 | 134 | 75 | 78 |   |
| 4410274 | OH-10326 | 2026-07-01 07:00 | 2026-07-01 07:01:29 | 212.2 | 124 | 78 | 71 | 96 |
| 4410275 | OH-11490 | 2026-07-01 07:00 | 2026-07-01 07:02:36 | 104.6 | 115 | 64 | 63 | 97 |
| 4410276 | OH-12792 | 2026-07-01 07:02 | 2026-07-01 07:02:58 | 252.8 | 124 | 69 | 80 | 96 |
| 4410277 | OH-11985 | 2026-07-01 07:03 | 2026-07-01 07:03:13 | 236.8 | 129 | 81 | 58 | 91 |
| 4410278 | OH-12317 | 2026-07-01 07:02 | 2026-07-01 07:04:16 | 121.0 | 109 | 69 | 97 | 96 |
| 4410279 | OH-11056 | 2026-07-01 07:02 | 2026-07-01 07:04:31 | 220.2 | 153 | 85 | 81 | 98 |
| 4410280 | OH-10431 | 2026-07-01 07:05 | 2026-07-01 07:06:06 | 217.6 | 108 | 67 | 82 | 97 |
| 4410281 | OH-11702 | 2026-07-01 07:04 | 2026-07-01 07:06:09 | 192.6 | 126 | 64 | 70 | 98 |
| 4410282 | OH-12554 | 2026-07-01 07:04 | 2026-07-01 07:06:35 | 270.4 | 133 | 81 | 59 | 96 |
| 4410283 | OH-12052 | 2026-07-01 07:06 | 2026-07-01 07:06:48 | 192.8 | 117 | 69 | 76 | 95 |
| 4410284 | OH-12806 | 2026-07-01 07:08 | 2026-07-01 07:08:20 | 173.0 | 161 | 87 | 67 | 97 |
| 4410285 | OH-11073 | 2026-07-01 07:10 | 2026-07-01 07:12:44 | 150.0 |   |   | 96 | 93 |
| 4410286 | OH-12787 | 2026-07-01 07:09 | 2026-07-01 07:12:57 | 192.2 | 123 | 71 | 62 | 98 |
| 4410287 | OH-11925 | 2026-07-01 07:13 | 2026-07-01 07:13:17 | 222.6 | 111 | 62 | 75 | 95 |
| 4410288 | OH-10768 | 2026-07-01 07:11 | 2026-07-01 07:14:38 | 175.8 | 142 | 81 | 69 | 94 |
| 4410289 | OH-10613 | 2026-07-01 07:14 | 2026-07-01 07:14:42 | 121.6 | 127 | 65 | 90 | 92 |
| 4410290 | OH-10904 | 2026-07-01 07:14 | 2026-07-01 07:14:52 | 187.4 | 132 | 75 | 71 | 96 |
| 4410291 | OH-10250 | 2026-07-01 07:11 | 2026-07-01 07:14:54 | 219.8 | 109 | 59 | 92 | 96 |

… (15,217 more rows in the original file)

## hearthline\_rules\_engine\_guide\_4.2.pdf

[Open the file](inputs/hearthline_rules_engine_guide_4.2.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
HL-RE-042 rev C    Carewick Systems    Customer confidential
Page 1
Hearthline Remote Monitoring
Rules Engine Configuration Guide, release 4.2
Carewick Systems, document HL-RE-042, revision C, August 2026. For customer administrators. Describes
release 4.2 as installed on or after 18 August 2026. Rule behavior described in sections 1 to 5 is unchanged
from release 4.1.
1. When rules are evaluated
1.1 The engine evaluates a reading once, at the moment the server receives it (received_at). Readings are
taken in order of receipt. When several arrive with the same receipt time they are taken in order of
measurement (measured_at).
1.2 A reading that is more than 24 hours old when it is received is filed to the chart and is available as history
for later readings. It does not raise alerts itself.
1.3 NO_DATA rules are not driven by readings. They run once a day at 09:00 local time for every patient on
service that day.
1.4 Readings received while a patient is on hold are evaluated like any others.
1.5 The raise time of an alert is the receipt time of the reading that caused it, or 09:00 for a NO_DATA alert.
2. Rule types
2.1 THRESHOLD. Compares one value with a fixed limit. Metrics: WEIGHT, SBP, DBP, HR, SPO2. Operators:
GT, GE, LT, LE. If consecutive is 2 or more, this reading and the readings immediately before it, by
measurement time, must all meet the test. Readings with no value for the metric are skipped.
2.2 CHANGE. WEIGHT only. Raises an alert when this weight is higher than the comparison weight by value
pounds or more. The comparison weight is set by compare_to:
compare_to
Comparison weight
BASELINE
baseline_weight_lb on the patient record.
WINDOW_MIN
The lowest weight on file measured in the lookback_hours hours before this reading was measured.
The window is counted in hours and minutes from the measurement time and includes a weight
measured exactly lookback_hours earlier. If there is no weight in the window the rule is not evaluated.
2.3 NO_DATA. Raises an alert when hours or more have passed at 09:00 since anything was last received
from the patient. If nothing has been received the count starts at 00:00 on the enrollment date, or when the rule
set was loaded if that is later. Patients on hold are included unless respect_hold is true.
3. Settings for each rule
Field
Applies to
Allowed
Default if left out
rule_id, label
all
Text, up to 12 and 40 characters
Required
type
all
THRESHOLD, CHANGE, NO_DATA
Required
metric
THRESHOLD, CHANGE
See 2.1, 2.2
Required
operator, value
THRESHOLD (operator),
both (value)
Value may have one decimal
Required
consecutive
THRESHOLD
1 to 5
1

--- page 2 of 3 ---
HL-RE-042 rev C    Carewick Systems    Customer confidential
Page 2
Field
Applies to
Allowed
Default if left out
compare_to
CHANGE
BASELINE, WINDOW_MIN
BASELINE
lookback_hours
CHANGE with
WINDOW_MIN
1 to 336
24
hours
NO_DATA
12 to 336
Required
respect_hold
NO_DATA
true, false
false
exclude_tag
all
One tag from the patient record. Patients
with the tag are skipped by this rule.
None
lockout_hours
all
1 to 336
24
worklist
all
RN, TECH
RN
message
all
Text shown to staff, up to 120 characters
Label is shown
3.1 Lockout. After a rule raises an alert for a patient, the same rule raises no more for that patient until
lockout_hours have passed since that alert was raised. Other rules are not affected. There is no setting that
links one rule to another.
4. Settings for the whole set
Field
Allowed
Default
Notes
mode
LIVE, SILENT
LIVE
In SILENT mode alerts are written to the log but not shown
on any worklist. One LIVE set and one SILENT set can run
side by side.
max_weight_step_lb
0 to 50
0 (off)
See 4.1.
4.1 Weight step filter. When this is above 0, a weight that differs from the last accepted weight by more than
the setting, up or down, is set aside. It is kept on the chart but is not used by CHANGE rules, either as the
reading or as history. It still counts as a transmission. If the last accepted weight was measured 168 hours or
more before the new one, the new weight is accepted whatever it is. When the filter is first switched on, or a
patient is enrolled, the last accepted weight is taken to be baseline_weight_lb as of that moment.
5. Limits
5.1 A rule set may contain no more than 6 rules. 5.2 A rule tests one metric. Rules cannot be combined with
AND or OR. 5.3 One exclude_tag per rule. 5.4 A file that breaks a limit, or has a field not listed in section 3 or 4,
is rejected whole. The fields schema, set_name, version and loaded_at are for reference; loaded_at is filled in
by the server.
6. Hubs
Model
Connection
How it sends
HL-1
Landline or weak-signal cellular
Stores readings and sends them in a batch, normally every second or
third day. Cannot be changed. Support ends 31 March 2027.
HL-3
Cellular, 4G/LTE
Sends each reading within about 5 minutes. If there is no signal, holds it
and retries.

--- page 3 of 3 ---
HL-RE-042 rev C    Carewick Systems    Customer confidential
Page 3
7. File layout
Rule sets are loaded as a single JSON file. The shortest valid file looks like this:
{
  "schema": "hearthline-rules/4",
  "set_name": "Example",
  "version": "1.0",
  "mode": "SILENT",
  "max_weight_step_lb": 0,
  "rules": [
    {"rule_id": "EX-1", "label": "Very high systolic", "type": "THRESHOLD",
     "metric": "SBP", "operator": "GE", "value": 190,
     "lockout_hours": 24, "worklist": "RN",
     "message": "SBP 190 or higher. Repeat after 5 minutes seated."}
  ]
}
8. Revision history
Rev
Date
Change
A
March 2026
First issue for release 4.1
B
May 2026
Added section 6
C
August 2026
Release 4.2. New worklist screen. SILENT mode can now run beside a LIVE set.
```

## rules\_v3\_current.json

[Open the file](inputs/rules_v3_current.json) · JSON data, 2 KB

```
{
  "schema": "hearthline-rules/4",
  "set_name": "Old Harbor HF v3",
  "version": "3.0",
  "loaded_at": "2026-07-01T00:00:00",
  "mode": "LIVE",
  "max_weight_step_lb": 0,
  "rules": [
    {
      "rule_id": "V3-1",
      "label": "Weight above baseline",
      "type": "CHANGE",
      "metric": "WEIGHT",
      "value": 3,
      "compare_to": "BASELINE",
      "lockout_hours": 24,
      "worklist": "RN",
      "message": "Weight 3 lb or more over baseline"
    },
    {
      "rule_id": "V3-2",
      "label": "High systolic",
      "type": "THRESHOLD",
      "metric": "SBP",
      "operator": "GT",
      "value": 150,
      "consecutive": 1,
      "lockout_hours": 24,
      "worklist": "RN",
      "message": "SBP over 150"
    },
    {
      "rule_id": "V3-3",
      "label": "Low systolic",
      "type": "THRESHOLD",
      "metric": "SBP",
      "operator": "LT",
      "value": 90,
      "consecutive": 1,
      "lockout_hours": 24,
      "worklist": "RN",
      "message": "SBP under 90"
    },
    {
      "rule_id": "V3-4",
      "label": "Fast pulse",
      "type": "THRESHOLD",
      "metric": "HR",
      "operator": "GT",
      "value": 100,
      "consecutive": 1,
      "lockout_hours": 24,
      "worklist": "RN",
      "message": "HR over 100"
    },
    {
      "rule_id": "V3-5",
      "label": "Slow pulse",
      "type": "THRESHOLD",
      "metric": "HR",
      "operator": "LT",
      "value": 50,
      "consecutive": 1,
      "lockout_hours": 24,
      "worklist": "RN",
      "message": "HR under 50"
    },
    {
      "rule_id": "V3-6",
      "label": "Low oxygen",
      "type": "THRESHOLD",
      "metric": "SPO2",
      "operator": "LT",
      "value": 92,
      "consecutive": 1,
      "lockout_hours": 24,
      "worklist": "RN",
      "message": "SpO2 under 92"
    }
  ]
}
```

## tremont\_admissions\_2026Q3.xlsx

[Open the file](inputs/tremont_admissions_2026Q3.xlsx) · Excel workbook, 10 KB

**Sheet: Q3 hospital use**

| Tremont Physicians Network ACO: hospital use, Hearthline patients, admit dates 1 Jul to 30 Sep 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: ADT feed matched to Q3 claims, pulled 2026-11-04. One row per facility stay. Matched on Old Harbor patient ID. |   |   |   |   |   |   |   |   |
| stay\_ref | patient\_id | admit\_at | discharge\_at | facility | admit\_type | patient\_class | principal\_dx | other\_dx |
| TPN-260004 | OH-12183 | 2026-07-07 11:15 | 2026-07-11 17:07 | Quincy Bay Hospital | Emergency | Inpatient | I11.0 | I50.33 |
| TPN-260011 | OH-12659 | 2026-07-13 14:29 | 2026-07-18 15:14 | Longfellow University Hospital | Emergency | Inpatient | I13.0 | I50.33, N18.4, I48.20 |
| TPN-260014 | OH-11073 | 2026-07-14 14:57 | 2026-07-15 15:12 | St. Brendan's Hospital | Emergency | Inpatient | I11.0 | I50.43, I48.20 |
| TPN-260025 | OH-11073 | 2026-07-15 16:45 | 2026-07-19 16:41 | Longfellow University Hospital | Urgent | Inpatient | I11.0 | I50.43, I48.20 |
| TPN-260030 | OH-11411 | 2026-07-16 06:42 | 2026-07-18 16:29 | Quincy Bay Hospital | Elective | Inpatient | M17.11 | I50.32, I10 |
| TPN-260038 | OH-11209 | 2026-07-17 17:52 | 2026-07-21 13:23 | Milton General | Emergency | Inpatient | J18.9 | I50.22, J44.1 |
| TPN-260045 | OH-12270 | 2026-07-18 15:09 | 2026-07-23 12:27 | Boston South Medical Center | Urgent | Inpatient | I11.0 | I50.23 |
| TPN-260050 | OH-12806 | 2026-07-20 15:03 | 2026-07-26 13:54 | Boston South Medical Center | Emergency | Inpatient | I50.33 | I25.10 |
| TPN-260061 | OH-12045 | 2026-07-21 17:03 | 2026-07-24 17:47 | Milton General | Emergency | Observation | I11.0 | I50.23 |
| TPN-260063 | OH-10250 | 2026-07-22 15:46 | 2026-07-26 12:33 | Longfellow University Hospital | Emergency | Inpatient | I11.0 | I50.33, I48.20 |
| TPN-260071 | OH-10667 | 2026-07-22 21:24 | 2026-07-26 14:36 | Milton General | Emergency | Inpatient | I13.0 | I50.23, N18.4 |
| TPN-260079 | OH-10683 | 2026-07-23 10:12 | 2026-07-23 17:32 | Boston South Medical Center | Emergency | ED only | I13.0 | I50.33, N18.31, I48.20 |
| TPN-260087 | OH-11749 | 2026-07-24 17:39 | 2026-07-28 17:34 | St. Brendan's Hospital | Emergency | Inpatient | I11.0 | I50.23, I48.20 |
| TPN-260093 | OH-10420 | 2026-07-27 17:07 | 2026-08-03 17:14 | St. Brendan's Hospital | Emergency | Inpatient | I50.43 | I48.20 |
| TPN-260098 | OH-11490 | 2026-07-27 20:06 | 2026-07-31 14:59 | Milton General | Emergency | Inpatient | I63.9 | I48.20, I50.32 |
| TPN-260105 | OH-10735 | 2026-07-28 16:19 | 2026-08-03 15:01 | Longfellow University Hospital | Emergency | Inpatient | I11.0 | I50.33, I48.20 |
| TPN-260112 | OH-10478 | 2026-07-30 13:02 | 2026-08-05 15:12 | St. Brendan's Hospital | Emergency | Inpatient | I11.0 | I50.23, I48.20 |
| TPN-260119 | OH-12064 | 2026-07-30 19:49 | 2026-08-02 13:42 | St. Brendan's Hospital | Emergency | Inpatient | I50.23 | I25.5 |
| TPN-260126 | OH-10588 | 2026-08-02 19:13 | 2026-08-08 14:13 | Boston South Medical Center | Emergency | Inpatient | I11.0 | I50.43, I48.20 |
| TPN-260138 | OH-10486 | 2026-08-02 20:08 | 2026-08-06 15:34 | St. Brendan's Hospital | Emergency | Inpatient | I13.10 | N18.4, E87.5 |
| TPN-260141 | OH-11284 | 2026-08-03 10:27 | 2026-08-06 17:40 | Quincy Bay Hospital | Emergency | Observation | I13.0 | I50.23, N18.31, I48.20 |
| TPN-260150 | OH-11726 | 2026-08-05 13:12 | 2026-08-09 14:51 | Quincy Bay Hospital | Urgent | Inpatient | I11.0 | I50.23 |
| TPN-260158 | OH-11371 | 2026-08-06 20:37 | 2026-08-12 14:56 | Longfellow University Hospital | Emergency | Inpatient | I50.33 | E78.5, Z95.5 |
| TPN-260162 | OH-11902 | 2026-08-07 14:25 | 2026-08-13 15:29 | Quincy Bay Hospital | Emergency | Inpatient | I13.0 | I50.33, N18.31, I48.20 |
| TPN-260169 | OH-11491 | 2026-08-08 16:49 | 2026-08-11 14:21 | Longfellow University Hospital | Emergency | Inpatient | I11.0 | I50.33 |
| TPN-260177 | OH-11965 | 2026-08-08 17:02 | 2026-08-11 12:06 | St. Brendan's Hospital | Urgent | Observation | I13.2 | I50.43, N18.6, I48.20 |
| TPN-260183 | OH-11560 | 2026-08-08 18:57 | 2026-08-14 15:09 | St. Brendan's Hospital | Emergency | Inpatient | I11.0 | I50.33 |
| TPN-260194 | OH-11403 | 2026-08-11 14:53 | 2026-08-14 13:05 | Boston South Medical Center | Emergency | Inpatient | S72.141A | I50.32, I10 |
| TPN-260197 | OH-11093 | 2026-08-13 18:52 | 2026-08-17 17:10 | Longfellow University Hospital | Emergency | Inpatient | A41.9 | I50.22, N17.9 |
| TPN-260208 | OH-10479 | 2026-08-15 11:19 | 2026-08-21 16:59 | St. Brendan's Hospital | Emergency | Inpatient | I50.33 | I25.5 |
| TPN-260214 | OH-10417 | 2026-08-15 11:27 | 2026-08-20 13:29 | Longfellow University Hospital | Emergency | Inpatient | I13.0 | I50.23, N18.32 |
| TPN-260222 | OH-10623 | 2026-08-18 06:55 | 2026-08-22 12:11 | St. Brendan's Hospital | Elective | Inpatient | I50.22 | Z45.02, I25.5 |
| TPN-260224 | OH-10444 | 2026-08-18 14:03 | 2026-08-22 11:33 | Longfellow University Hospital | Emergency | Inpatient | I50.43 | I25.5 |
| TPN-260233 | OH-10820 | 2026-08-18 15:33 | 2026-08-20 11:18 | Quincy Bay Hospital | Emergency | Observation | R55 | I50.22, I95.2 |
| TPN-260241 | OH-11382 | 2026-08-19 11:12 | 2026-08-23 13:20 | Milton General | Emergency | Inpatient | I11.0 | I50.33, I48.20 |
| TPN-260247 | OH-10277 | 2026-08-20 21:37 | 2026-08-26 13:08 | St. Brendan's Hospital | Emergency | Inpatient | I13.0 | I50.43, N18.4 |
| TPN-260255 | OH-12388 | 2026-08-21 14:29 | 2026-08-25 12:25 | St. Brendan's Hospital | Emergency | Inpatient | I13.0 | I50.33, N18.32, I48.20 |
| TPN-260263 | OH-12659 | 2026-08-23 15:10 | 2026-08-27 14:44 | Milton General | Emergency | Inpatient | I13.0 | I50.33, N18.4, I48.20 |
| TPN-260269 | OH-12052 | 2026-08-23 19:47 | 2026-08-24 15:45 | Milton General | Emergency | Inpatient | I50.23 | I25.5 |
| TPN-260273 | OH-12052 | 2026-08-24 16:48 | 2026-08-29 12:46 | Longfellow University Hospital | Urgent | Inpatient | I50.23 | I25.5 |
| TPN-260285 | OH-11173 | 2026-08-24 21:05 | 2026-08-28 11:54 | Quincy Bay Hospital | Urgent | Inpatient | I11.0 | I50.23 |
| TPN-260290 | OH-10339 | 2026-08-24 21:13 | 2026-08-29 13:57 | Milton General | Emergency | Inpatient | E11.649 | I50.32 |
| TPN-260299 | OH-10372 | 2026-08-25 21:07 | 2026-08-29 15:19 | Longfellow University Hospital | Emergency | Inpatient | I50.23 | I48.20 |
| TPN-260302 | OH-12117 | 2026-08-26 06:17 | 2026-08-28 12:17 | Milton General | Elective | Inpatient | C18.2 | I50.22 |
| TPN-260310 | OH-12277 | 2026-08-26 06:29 | 2026-08-30 12:07 | Quincy Bay Hospital | Elective | Inpatient | I11.0 | I50.22, Z45.018 |
| TPN-260320 | OH-12822 | 2026-08-26 11:47 | 2026-09-02 16:57 | St. Brendan's Hospital | Emergency | Inpatient | I50.33 | I25.10 |
| TPN-260323 | OH-12430 | 2026-08-26 17:56 | 2026-08-30 16:44 | Quincy Bay Hospital | Emergency | Inpatient | I48.91 | I50.22 |
| TPN-260329 | OH-11908 | 2026-08-26 20:30 | 2026-08-30 13:26 | Longfellow University Hospital | Emergency | Inpatient | I11.0 | I50.23, I48.20 |
| TPN-260338 | OH-11351 | 2026-08-27 06:31 | 2026-08-29 13:10 | St. Brendan's Hospital | Elective | Inpatient | I50.22 | Z45.02 |
| TPN-260347 | OH-11925 | 2026-08-28 18:51 | 2026-09-01 12:57 | Milton General | Emergency | Inpatient | I50.33 | I25.10 |
| TPN-260350 | OH-12006 | 2026-08-29 10:33 | 2026-09-04 17:05 | St. Brendan's Hospital | Emergency | Inpatient | I11.0 | I50.23 |
| TPN-260362 | OH-11910 | 2026-08-29 16:11 | 2026-09-04 16:21 | Milton General | Emergency | Inpatient | N17.9 | I50.22, I95.2 |
| TPN-260366 | OH-12141 | 2026-08-29 17:23 | 2026-09-02 13:11 | Boston South Medical Center | Emergency | Inpatient | I50.33 | I25.10 |
| TPN-260372 | OH-10608 | 2026-08-30 10:48 | 2026-09-05 13:37 | Quincy Bay Hospital | Emergency | Inpatient | K92.2 | I50.22, D62 |
| TPN-260381 | OH-10647 | 2026-08-30 14:25 | 2026-09-03 15:47 | Quincy Bay Hospital | Emergency | Inpatient | I11.0 | I50.23 |
| TPN-260390 | OH-11583 | 2026-08-30 20:35 | 2026-09-04 17:23 | Longfellow University Hospital | Emergency | Inpatient | I50.23 | I25.10 |
| TPN-260397 | OH-10720 | 2026-09-02 17:36 | 2026-09-05 14:58 | Boston South Medical Center | Emergency | Observation | I13.0 | I50.33, N18.31 |

… (18 more rows in the original file)
