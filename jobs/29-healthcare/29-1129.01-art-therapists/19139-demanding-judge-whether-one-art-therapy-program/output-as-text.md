# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TNAP\_OpenStudio\_Analysis\_Workbook.xlsx

[Open the file](output/TNAP_OpenStudio_Analysis_Workbook.xlsx) · Excel workbook, 394 KB

**Sheet: README**

| Art therapy groups 2024-2025: analysis workbook |   |   |
|---|---|---|
| What this is | Supports the memo to the Clinical Quality Committee dated April 28, 2026. Compares TNAP with Open Studio for everyone who started in 2024-2025. |   |
| Confidential | Contains client-level data. Working file only. Per evaluation plan section 5, client IDs do not go in committee papers: do not attach this to the packet. |   |
| Source files | Thuy Perez pull of 04/03/2026, request HI-2026-0417; PPAT\_FEATS\_ratings.xlsx; evaluation plan BH-EV-017 rev. 2; TNAP protocol v1.3; Kavita Zhou slide 4/7; Stephen Richards email 4/9. |   |
| To check a memo number | Start at Memo\_Numbers. Each row links to the cell that calculates it. Click through to Results, then Clients, then the source forms. |   |
| To rebuild from scratch | 1) Score each PCL-5 form (Forms\_PCL5). 2) Keep each client's first enrollment. 3) End score = session 12; if none, exit form; if none, session 6; if none, session 1. 4) Change = end score minus session 1. 5) Average by group, then by DES-II below 30 / 30 or more. 6) Run the LINEST models. |   |
| Reading the signs | PCL-5 runs 0 to 80 and PHQ-9 0 to 27. Higher is worse. A negative change is improvement. |   |
| Yellow cells | Main outcome columns, or inputs you can change. |   |
| Sheets |   |   |
| Memo\_Numbers / Slide\_Check | Memo numbers traced; slide reproduced and recounted |   |
| Clients | One row per client |   |
| Results / Models / Sensitivity | Tables, regressions, alternative rules |   |
| Capacity / Drawings / Data\_Issues | FY27 seats; FEATS; data problems |   |
| Episodes, Forms\_PCL5, Forms\_PHQ9, Therapy, Crisis | Source rows the formulas read |   |
| Rules used in the formulas |   |   |
| Rule | Value | Why |
| High dissociation: DES-II at or above | 30 | Usual screening cut-off. A screening score, not a diagnosis. |
| Meaningful improvement: PCL-5 points | 10 | Commonly used minimum for a change that matters to the client. |
| Slide cut-off: PCL-5 points | 5 | Commonly used minimum for "more than noise." Used on the slide. |

**Sheet: Memo\_Numbers**

| Every number in the memo, and where it comes from |   |   |   |   |
|---|---|---|---|---|
| Memo section | Number in the memo | TNAP / value | Open Studio / second value | Calculated in |
| Short answer | People who started | 74 | 86 | Results B6 ; Results C6 |
| Short answer | PCL-5 change, everyone who started | -8.9688 | -6.9352 | Results B23 ; Results C23 |
| Short answer | Gap between groups, adjusted for session 1 score (M1) | -2.049 |   | Models P5 |
| Short answer | High dissociation: left early | 12 | 5 | Results B54 ; Results C54 |
| Short answer | High dissociation: number in group | 20 | 19 | Results B51 ; Results C51 |
| Short answer | High dissociation: crisis contact during group | 10 | 0 | Results B56 ; Results C56 |
| Short answer | Hours used / available | 607 | 610 | Capacity D23 ; Capacity B4 |
| July 1 | People starting per year | 80 |   | Capacity C12 |
| July 1 | High dissociation, total of 160 / per year | 39 | 19.5 | Capacity B13 ; Capacity C13 |
| July 1 | Yearly need: TNAP / Open Studio | 27 | 53 | Capacity C14 ; Capacity C16 |
| July 1 | Seats in recommended split | 32 | 70 | Capacity F23 ; Capacity G23 |
| July 1 | All-TNAP: hours / seats | 560 | 56 | Capacity D20 ; Capacity F20 |
| July 1 | All-TNAP: people without a seat | 24 |   | Capacity K20 |
| July 1 | FY26 split: hours / total seats | 605 | 90 | Capacity D21 ; Capacity H21 |
| July 1 | 4 + 6: hours / total seats | 566 | 92 | Capacity D22 ; Capacity H22 |
| July 1 | Flagstaff Open Studio need per year / Winslow | 39 | 14 | Capacity D16 ; Capacity E16 |
| July 1 | Hours by program, FY27 | 320 | 287 | Capacity C35 ; Capacity C36 |
| July 1 | Hours change from FY26 | -80 | 82 | Capacity D35 ; Capacity D36 |
| July 1 | All-TNAP: seats to high dissociation / leaving early | 13.65 | 8.19 | Capacity B39 ; Capacity B40 |
| July 1 | All-TNAP: crisis contacts, people | 6.825 |   | Capacity B41 |
| Chart | Lower dissociation: change | -13.6239 | -7.4793 | Results B40 ; Results C40 |
| Chart | Lower dissociation: people | 54 | 67 | Results B39 ; Results C39 |
| Chart | High dissociation: change | 3.6 | -5.0166 | Results B52 ; Results C52 |
| Chart | Lower dissociation: 95% margin | 3.1659 | 2.2613 | Results B41 ; Results C41 |
| Chart | High dissociation: 95% margin | 5.427 | 5.1193 | Results B53 ; Results C53 |
| What we found | Days from intake to session 1 | 68.6216 | 12.686 | Results B11 ; Results C11 |
| What we found | PCL-5 change before session 1 | -7.5853 | -1.7405 | Results B14 ; Results C14 |
| What we found | PCL-5 at session 1 | 44.5903 | 44.6897 | Results B13 ; Results C13 |
| What we found | Left early | 22 | 19 | Results B9 ; Results C9 |
| What we found | Trauma therapy during the group, % | 0.5405 | 0.2093 | Results B17 ; Results C17 |
| What we found | Extra change that goes with trauma therapy (M2) | -8.9378 |   | Models P7 |
| What we found | Gap after accounting for trauma therapy (M2) | 0.9133 |   | Models P6 |
| What we found | High dissociation: left for a reason tied to the group | 12 | 0 | Results B55 ; Results C55 |
| What we found | Lower dissociation: left for a reason tied to the group | 0 | 0 | Results B43 ; Results C43 |
| What we found | TNAP crisis contacts during group / in sessions 4-8 | 15 | 15 | Results B63 ; Results B64 |
| What we found | TNAP crisis contacts that name the group or timeline | 11 | 0 | Results B65 ; Results B66 |
| What we found | TNAP leavers who joined Open Studio: people / completed | 6 | 5 | Results B83 ; Results C83 |
| What we found | their average PCL-5 change in Open Studio | -9.1667 |   | Results D83 |
| What we found | Any crisis contact during the group, people | 12 | 5 | Results B34 ; Results C34 |
| How sure | High dissociation: extra people per year in Open Studio (now / FY27) | 9.5 | 19.5 | Results C51/2 ; Capacity C13 |
| How sure | High dissociation: improved 10+ | 3 | 7 | Results B57 ; Results C57 |
| How sure | All clients: 95% range, low / high (M1) | -5.7086 | 1.6107 | Models S5 ; Models T5 |
| How sure | All clients, trauma therapy counted: 95% range (M2) | -2.752 | 4.5787 | Models S6 ; Models T6 |
| How sure | Lower dissociation: estimate before / after trauma therapy (M3, M4) | -6.1259 | -2.8592 | Models P8 ; Models P9 |
| How sure | Lower dissociation: 95% range (M4) | -6.5385 | 0.8202 | Models S9 ; Models T9 |
| How sure | High dissociation: estimate (M6) | 9.7814 |   | Models P11 |
| How sure | High dissociation: 95% range (M6) | 2.2935 | 17.2693 | Models S11 ; Models T11 |
| How sure | Clients per group needed to detect 5 points | 75.7312 |   | Models P18 |
| Grant sentence | TNAP started / completed | 74 | 52 | Results B6 ; Results B7 |
| Grant sentence | TNAP completed, % | 0.7027 |   | Results B8 |
| Grant sentence | TNAP improved 10+: people / % | 35 | 0.473 | Results B28 ; Results B29 |
| Grant sentence | TNAP in trauma therapy during group: people / % | 40 | 0.5405 | Results B16 ; Results B17 |
| Slide table | Step 2: completers, session 1 to 12 | -14.3979 | -8.0511 | Results B22 ; Results C22 |
| Slide table | Improved 10+, % | 0.473 | 0.3721 | Results B29 ; Results C29 |
| Slide table | Improved 5+, % | 0.5946 | 0.593 | Results B31 ; Results C31 |
| Slide table | PHQ-9 change | -2.1622 | -1.7326 | Results B33 ; Results C33 |
| Slide table | End score, everyone | 35.6215 | 37.7545 | Slide\_Check F6 ; Slide\_Check G6 |
| Slide table | FEATS change, same materials | 2.3438 | 2.9831 | Drawings S7 ; Drawings S6 |

… (4 more rows in the original file)

**Sheet: Clients**

| One row per client (160). First enrollment only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Scores, flags and counts are live formulas on the source sheets to the right. Exit reasons and IDs are confidential: working file only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| client\_id | episode\_id | program | group\_code | site | sessions attended | status | exit reason (as typed) | exit related to group content (1/0) | later moved to Open Studio (1/0) | age | sex | index event | referred by | intake date | first session |
| SM-40237 | EP-1217 | TNAP | T02 | Flagstaff | 8 | Left early | Work schedule changed | 0 | 0 | 39 | M | Assault / IPV | Primary care | 2024-02-20 | 2024-04-09 |
| SM-40258 | EP-1258 | TNAP | T04 | Winslow | 12 | Completed |   | 0 | 0 | 34 | F | Motor vehicle crash | BH therapist | 2024-06-28 | 2024-08-14 |
| SM-40287 | EP-1295 | TNAP | T06 | Flagstaff | 11 | Completed |   | 0 | 0 | 37 | F | Work-related (fire / EMS) | BH therapist | 2024-11-05 | 2025-01-14 |
| SM-40724 | EP-1236 | TNAP | T03 | Flagstaff | 12 | Completed |   | 0 | 0 | 50 | F | Military | Self | 2024-03-25 | 2024-06-04 |
| SM-40755 | EP-1219 | TNAP | T02 | Flagstaff | 12 | Completed |   | 0 | 0 | 57 | F | Childhood abuse | BH therapist | 2024-01-26 | 2024-04-09 |
| SM-41230 | EP-1269 | TNAP | T05 | Flagstaff | 12 | Completed |   | 0 | 0 | 22 | M | Assault / IPV | BH therapist | 2024-07-26 | 2024-09-17 |
| SM-41292 | EP-1324 | TNAP | T08 | Winslow | 10 | Completed |   | 0 | 0 | 49 | F | Motor vehicle crash | Primary care | 2025-02-26 | 2025-05-07 |
| SM-41407 | EP-1307 | TNAP | T07 | Flagstaff | 9 | Completed |   | 0 | 0 | 27 | F | Assault / IPV | BH therapist | 2025-01-17 | 2025-03-11 |
| SM-41634 | EP-1297 | TNAP | T06 | Flagstaff | 12 | Completed |   | 0 | 0 | 48 | M | Work-related (fire / EMS) | BH therapist | 2024-09-26 | 2025-01-14 |
| SM-41793 | EP-1203 | TNAP | T01 | Flagstaff | 4 | Left early | Work schedule changed | 0 | 0 | 30 | M | Military | Primary care | 2023-11-14 | 2024-01-30 |
| SM-41798 | EP-1271 | TNAP | T05 | Flagstaff | 7 | Left early | No contact after 3 outreach calls | 0 | 0 | 24 | NB | Assault / IPV | Primary care | 2024-07-24 | 2024-09-17 |
| SM-41900 | EP-1204 | TNAP | T01 | Flagstaff | 2 | Left early | Transportation | 0 | 0 | 46 | F | Childhood abuse | BH therapist | 2023-11-20 | 2024-01-30 |
| SM-42278 | EP-1238 | TNAP | T03 | Flagstaff | 2 | Left early | Work schedule changed | 0 | 0 | 34 | F | Assault / IPV | BH therapist | 2024-03-07 | 2024-06-04 |
| SM-42400 | EP-1308 | TNAP | T07 | Flagstaff | 12 | Completed |   | 0 | 0 | 41 | M | Childhood abuse | Primary care | 2025-02-11 | 2025-03-11 |
| SM-42515 | EP-1356 | TNAP | T10 | Flagstaff | 11 | Completed |   | 0 | 0 | 42 | F | Motor vehicle crash | BH therapist | 2025-06-27 | 2025-09-09 |
| SM-42541 | EP-1239 | TNAP | T03 | Flagstaff | 11 | Completed |   | 0 | 0 | 50 | F | Other | Primary care | 2024-04-10 | 2024-06-04 |
| SM-42773 | EP-1357 | TNAP | T10 | Flagstaff | 10 | Completed |   | 0 | 0 | 19 | M | Assault / IPV | Primary care | 2025-07-08 | 2025-09-09 |
| SM-43097 | EP-1240 | TNAP | T03 | Flagstaff | 12 | Completed |   | 0 | 0 | 47 | F | Sudden loss | BH therapist | 2024-04-05 | 2024-06-04 |
| SM-43151 | EP-1260 | TNAP | T04 | Winslow | 9 | Completed |   | 0 | 0 | 35 | F | Motor vehicle crash | Self | 2024-06-28 | 2024-08-14 |
| SM-43204 | EP-1261 | TNAP | T04 | Winslow | 7 | Left early | Moved to Phoenix area | 0 | 0 | 24 | F | Childhood abuse | Self | 2024-04-26 | 2024-08-14 |
| SM-43696 | EP-1298 | TNAP | T06 | Flagstaff | 11 | Completed |   | 0 | 0 | 22 | F | Assault / IPV | Self | 2024-10-25 | 2025-01-14 |
| SM-43885 | EP-1325 | TNAP | T08 | Winslow | 11 | Completed |   | 0 | 0 | 27 | F | Motor vehicle crash | BH therapist | 2025-02-07 | 2025-05-07 |
| SM-43981 | EP-1205 | TNAP | T01 | Flagstaff | 11 | Completed |   | 0 | 0 | 22 | M | Motor vehicle crash | BH therapist | 2023-11-28 | 2024-01-30 |
| SM-44123 | EP-1272 | TNAP | T05 | Flagstaff | 6 | Left early | Moved to Phoenix area | 0 | 0 | 40 | M | Motor vehicle crash | Primary care | 2024-07-05 | 2024-09-17 |
| SM-44207 | EP-1273 | TNAP | T05 | Flagstaff | 11 | Completed |   | 0 | 0 | 19 | F | Sudden loss | Self | 2024-05-30 | 2024-09-17 |
| SM-44230 | EP-1222 | TNAP | T02 | Flagstaff | 10 | Completed |   | 0 | 0 | 26 | F | Assault / IPV | Self | 2024-01-26 | 2024-04-09 |
| SM-44591 | EP-1309 | TNAP | T07 | Flagstaff | 5 | Left early | No contact after 3 outreach calls | 0 | 0 | 50 | M | Motor vehicle crash | BH therapist | 2025-01-06 | 2025-03-11 |
| SM-44784 | EP-1223 | TNAP | T02 | Flagstaff | 9 | Completed |   | 0 | 0 | 19 | F | Assault / IPV | Primary care | 2024-02-15 | 2024-04-09 |
| SM-44914 | EP-1310 | TNAP | T07 | Flagstaff | 12 | Completed |   | 0 | 0 | 44 | F | Assault / IPV | BH therapist | 2024-12-24 | 2025-03-11 |
| SM-45063 | EP-1326 | TNAP | T08 | Winslow | 11 | Completed |   | 0 | 0 | 34 | M | Military | BH therapist | 2025-02-07 | 2025-05-07 |
| SM-45293 | EP-1263 | TNAP | T04 | Winslow | 12 | Completed |   | 0 | 0 | 50 | F | Other | BH therapist | 2024-06-14 | 2024-08-14 |
| SM-45299 | EP-1340 | TNAP | T09 | Flagstaff | 10 | Completed |   | 0 | 0 | 38 | M | Assault / IPV | Primary care | 2025-04-23 | 2025-07-08 |
| SM-45352 | EP-1299 | TNAP | T06 | Flagstaff | 10 | Completed |   | 0 | 0 | 19 | F | Motor vehicle crash | Self | 2024-11-08 | 2025-01-14 |
| SM-45403 | EP-1241 | TNAP | T03 | Flagstaff | 11 | Completed |   | 0 | 0 | 35 | F | Childhood abuse | Self | 2024-04-25 | 2024-06-04 |
| SM-45613 | EP-1327 | TNAP | T08 | Winslow | 5 | Left early | No contact after 3 outreach calls | 0 | 0 | 52 | M | Childhood abuse | Self | 2025-02-26 | 2025-05-07 |
| SM-45810 | EP-1341 | TNAP | T09 | Flagstaff | 12 | Completed |   | 0 | 0 | 51 | F | Childhood abuse | Self | 2025-04-15 | 2025-07-08 |
| SM-45900 | EP-1242 | TNAP | T03 | Flagstaff | 9 | Completed |   | 0 | 0 | 49 | F | Childhood abuse | BH therapist | 2024-04-02 | 2024-06-04 |
| SM-45919 | EP-1328 | TNAP | T08 | Winslow | 12 | Completed |   | 0 | 0 | 35 | F | Assault / IPV | Self | 2025-02-28 | 2025-05-07 |
| SM-45971 | EP-1300 | TNAP | T06 | Flagstaff | 11 | Completed |   | 0 | 0 | 38 | M | Other | Primary care | 2024-11-21 | 2025-01-14 |
| SM-46024 | EP-1208 | TNAP | T01 | Flagstaff | 12 | Completed |   | 0 | 0 | 19 | M | Assault / IPV | BH therapist | 2023-11-17 | 2024-01-30 |
| SM-46139 | EP-1274 | TNAP | T05 | Flagstaff | 11 | Completed |   | 0 | 0 | 32 | M | Sudden loss | Self | 2024-08-01 | 2024-09-17 |
| SM-46658 | EP-1275 | TNAP | T05 | Flagstaff | 11 | Completed |   | 0 | 0 | 31 | F | Sudden loss | BH therapist | 2024-06-14 | 2024-09-17 |
| SM-46676 | EP-1311 | TNAP | T07 | Flagstaff | 9 | Completed |   | 0 | 0 | 37 | M | Other | Self | 2025-01-06 | 2025-03-11 |
| SM-46693 | EP-1209 | TNAP | T01 | Flagstaff | 11 | Completed |   | 0 | 0 | 53 | M | Childhood abuse | Self | 2023-11-24 | 2024-01-30 |
| SM-47237 | EP-1276 | TNAP | T05 | Flagstaff | 11 | Completed |   | 0 | 0 | 50 | M | Childhood abuse | Primary care | 2024-07-10 | 2024-09-17 |
| SM-47324 | EP-1342 | TNAP | T09 | Flagstaff | 2 | Left early | Moved to Phoenix area | 0 | 0 | 33 | F | Assault / IPV | Primary care | 2025-05-06 | 2025-07-08 |
| SM-47522 | EP-1358 | TNAP | T10 | Flagstaff | 11 | Completed |   | 0 | 0 | 22 | M | Motor vehicle crash | Self | 2025-06-03 | 2025-09-09 |
| SM-47588 | EP-1359 | TNAP | T10 | Flagstaff | 11 | Completed |   | 0 | 0 | 38 | F | Motor vehicle crash | Self | 2025-08-12 | 2025-09-09 |
| SM-47671 | EP-1264 | TNAP | T04 | Winslow | 11 | Completed |   | 0 | 0 | 49 | F | Work-related (fire / EMS) | Primary care | 2024-06-03 | 2024-08-14 |
| SM-47782 | EP-1343 | TNAP | T09 | Flagstaff | 10 | Completed |   | 0 | 0 | 32 | F | Other | BH therapist | 2025-05-12 | 2025-07-08 |
| SM-47883 | EP-1224 | TNAP | T02 | Flagstaff | 10 | Completed |   | 0 | 0 | 44 | M | Motor vehicle crash | BH therapist | 2024-02-09 | 2024-04-09 |
| SM-47957 | EP-1225 | TNAP | T02 | Flagstaff | 9 | Completed |   | 0 | 0 | 41 | NB | Work-related (fire / EMS) | Self | 2024-02-07 | 2024-04-09 |
| SM-48592 | EP-1243 | TNAP | T03 | Flagstaff | 12 | Completed |   | 0 | 0 | 42 | F | Childhood abuse | Primary care | 2024-04-05 | 2024-06-04 |
| SM-48647 | EP-1345 | TNAP | T09 | Flagstaff | 11 | Completed |   | 0 | 0 | 28 | F | Sudden loss | Self | 2025-06-10 | 2025-07-08 |
| SM-40304 | EP-1250 | OSG | OS-TH | Flagstaff | 9 | Completed |   | 0 | 0 | 23 | F | Childhood abuse | BH therapist | 2024-07-19 | 2024-07-25 |
| SM-40327 | EP-1245 | OSG | OS-TH | Flagstaff | 12 | Completed |   | 0 | 0 | 31 | M | Childhood abuse | Community partner | 2024-06-14 | 2024-06-20 |
| SM-40360 | EP-1304 | OSG | OS-TH | Flagstaff | 10 | Completed |   | 0 | 0 | 35 | F | Sudden loss | Primary care | 2025-02-07 | 2025-02-20 |

… (103 more rows and more columns in the original file)

**Sheet: Slide\_Check**

| Kavita's slide, line by line: her number reproduced, then the same line recounted |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Slide line | TNAP: on slide | Open Studio: on slide | TNAP: reproduced | Open Studio: reproduced | TNAP: recounted | Open Studio: recounted | How it was recounted |
| People counted | 50 | 70 | 50 | 70 | 74 | 86 | Everyone who started, one row per person |
| PCL-5 at the start (chart) | 52.5 | 46.8 | 52.54 | 46.8143 | 44.5903 | 44.6897 | Session 1, everyone who started |
| PCL-5 at the end (chart) | 30.9 | 36.7 | 30.94 | 36.7286 | 35.6215 | 37.7545 | Session 12 or exit form, everyone who started |
| PCL-5 change | -21.6 | -10.1 | -21.6 | -10.0857 | -8.9688 | -6.9352 | Session 1 to end, everyone who started |
| Responders | 0.96 | 0.64 | 0.96 | 0.6429 | 0.473 | 0.3721 | Down 10+ points from session 1, everyone who started |
| Responders, keeping the 5-point cut-off | 0.96 | 0.64 | 0.96 | 0.6429 | 0.5946 | 0.593 | Down 5+ points from session 1, everyone who started |
| PHQ-9 change | -4.9 | -2.1 | -4.9 | -2.0714 | -2.1622 | -1.7326 | Session 1 to end, everyone who started |
| FEATS total change | 7.2 | 3 | 7.18 | 2.9831 | 2.3438 | 2.9831 | Only groups that used the same materials both times |
| PCL-5 change, intake to 3 months | -26.6 | -8.7 | -26.625 | -8.7368 | 1.3464 | 1.3947 | Session 12 to 3 months, completers reached |
| people with a 3-month form | 24 | 38 | 24 | 38 | 26 | 38 | First enrollment, plan scoring |
| Every slide number reproduces. The differences come from who is counted and when the clock starts, not from arithmetic. |   |   |   |   |   |   |   |
| 5 of the 70 Open Studio clients on the slide are people who had just left TNAP. They have no second intake packet, so the slide measured them from an intake done before TNAP. |   |   |   |   |   |   |   |

**Sheet: Results**

| Comparison tables behind the memo |   |   |   |   |
|---|---|---|---|---|
| All cells are live formulas on the Clients sheet unless marked. Negative change = symptoms went down (better). |   |   |   |   |
| A. Who was in each group |   |   |   |   |
| Measure | TNAP | Open Studio | TNAP minus Open Studio | Note |
| People who started | 74 | 86 |   | First enrollment; 6 clients enrolled twice |
| Completed | 52 | 67 |   | 9+ sessions and present at session 12 |
| Completed, % | 0.7027 | 0.7791 |   |   |
| Left early | 22 | 19 |   |   |
| Average DES-II at intake | 21.6014 | 18.4523 | 3.149 |   |
| Average days, intake to first session | 68.6216 | 12.686 | 55.9356 | TNAP waits for a cohort to open |
| PCL-5 at intake | 52.1757 | 46.4302 | 5.7454 |   |
| PCL-5 at session 1 | 44.5903 | 44.6897 | -0.0994 | The groups start level here, not at intake |
| Change before the group started (intake to session 1) | -7.5853 | -1.7405 | -5.8448 | Cannot be credited to the group |
| Had trauma-focused therapy before session 1 | 33 | 0 |   |   |
| Had trauma-focused therapy during the group | 40 | 18 |   | EMDR, CPT or PE |
| Had trauma-focused therapy during the group, % | 0.5405 | 0.2093 |   |   |
| B. How the slide gap shrinks (PCL-5) |   |   |   |   |
| Measure | TNAP | Open Studio | TNAP minus Open Studio | Note |
| Step 1. Completers, intake to session 12 (slide method, first enrollment, plan scoring) | -22.1347 | -9.927 | -12.2077 | Slide shows -21.6 and -10.1; small differences are 5 second enrollments and 4 forms with blanks |
| Step 2. Same people, starting from session 1 | -14.3979 | -8.0511 | -6.3467 | Removes change that happened before the group |
| Step 3. Everyone who started, session 1 to end score | -8.9688 | -6.9352 | -2.0336 | MAIN RESULT. Adds the people who left early |
| Step 4. Step 3, accounting for session 1 score and trauma therapy (model M2) |   |   | 0.9133 | Positive = Open Studio slightly ahead. 95% range on Models sheet |
| C. Everyone who started: other outcomes |   |   |   |   |
| Measure | TNAP | Open Studio | TNAP minus Open Studio | Note |
| Improved 10+ points | 35 | 32 |   | Session 1 to end score |
| Improved 10+ points, % | 0.473 | 0.3721 | 0.1009 |   |
| Improved 5+ points (slide cut-off) | 44 | 51 |   | Session 1 to end score |
| Improved 5+ points, % | 0.5946 | 0.593 | 0.0016 |   |
| Got worse by 10+ points | 7 | 3 |   |   |
| PHQ-9 change, session 1 to end | -2.1622 | -1.7326 | -0.4296 |   |
| Any crisis desk contact during the group | 12 | 5 |   | First to last session attended |
| End score carried forward from session 1 or 6 (no exit form) | 5 | 7 |   | 12 people; see Sensitivity |
| D. LOWER dissociation at intake (DES-II below 30) |   |   |   |   |
| Measure | TNAP | Open Studio | TNAP minus Open Studio | Note |
| People who started | 54 | 67 |   |   |
| PCL-5 change, session 1 to end | -13.6239 | -7.4793 | -6.1446 | Chart in memo (sign flipped: improvement shown as up) |
| 95% margin (+/-) | 3.1659 | 2.2613 |   | Whiskers on the chart |
| Left early | 10 | 14 |   |   |
| of these, exit reason tied to the group itself | 0 | 0 |   | Timeline images "too much", sleep worse after group, asked for a break |
| Any crisis desk contact during the group | 2 | 5 |   |   |
| Improved 10+ points | 32 | 25 |   |   |
| Got worse by 5+ points | 2 | 6 |   |   |
| Had trauma-focused therapy during the group | 31 | 14 |   |   |
| E. HIGH dissociation at intake (DES-II 30 or more) |   |   |   |   |
| Measure | TNAP | Open Studio | TNAP minus Open Studio | Note |
| People who started | 20 | 19 |   |   |
| PCL-5 change, session 1 to end | 3.6 | -5.0166 | 8.6166 | Chart in memo (sign flipped: improvement shown as up) |
| 95% margin (+/-) | 5.427 | 5.1193 |   | Whiskers on the chart |
| Left early | 12 | 5 |   |   |
| of these, exit reason tied to the group itself | 12 | 0 |   | Timeline images "too much", sleep worse after group, asked for a break |
| Any crisis desk contact during the group | 10 | 0 |   |   |
| Improved 10+ points | 3 | 7 |   |   |
| Got worse by 5+ points | 12 | 4 |   |   |
| Had trauma-focused therapy during the group | 9 | 4 |   |   |
| F. TNAP crisis contacts during the group: when they happened |   |   |   |   |
| Measure | TNAP |   |   | Note |
| Contacts during the group | 15 |   |   | More contacts than people: some called twice |
| of these, 21 to 50 days after session 1 (sessions 4 to 8) | 15 |   |   | Sessions 4-8 are the timeline, hardest image and telling sessions |
| of these, presenting problem names the group or timeline | 11 |   |   | Word match on the typed text. The other 4 say "Intrusive images, cannot return to work today" |
| Open Studio contacts during the group that mention it | 0 |   |   |   |

… (14 more rows in the original file)

**Sheet: Models**

| Regressions (ordinary least squares, Excel LINEST) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Negative TNAP coefficient = TNAP better. Positive = Open Studio better. Do not re-sort rows: each model uses a fixed row range. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| client\_id | change session 1 to end (Y) | PCL-5 session 1 | TNAP | trauma therapy during group | high dissociation | TNAP x high | PHQ-9 change (Y) | PHQ-9 session 1 | Model | Who | n | X columns | Effect | Estimate | Std. error |
| SM-40237 | 0 | 40 | 1 | 1 | 0 | 0 | -3 | 17 | M1 | All 160 | 160 | session 1 score, TNAP | TNAP vs Open Studio | -2.049 | 1.8528 |
| SM-40258 | -32 | 45 | 1 | 1 | 0 | 0 | -11 | 14 | M2 | All 160 | 160 | + trauma therapy | TNAP vs Open Studio | 0.9133 | 1.8556 |
| SM-40287 | -4 | 48 | 1 | 1 | 0 | 0 | 2 | 20 | M2 | All 160 | 160 | + trauma therapy | Trauma therapy during group | -8.9378 | 1.926 |
| SM-40724 | -22.1111 | 41 | 1 | 0 | 0 | 0 | -3 | 20 | M3 | Lower dissociation (DES-II &lt; 30) | 121 | session 1 score, TNAP | TNAP vs Open Studio | -6.1259 | 1.8671 |
| SM-40755 | -15 | 52 | 1 | 1 | 0 | 0 | -2 | 2 | M4 | Lower dissociation (DES-II &lt; 30) | 121 | + trauma therapy | TNAP vs Open Studio | -2.8592 | 1.8578 |
| SM-41230 | -3 | 45 | 1 | 0 | 0 | 0 | 4 | 22 | M5 | High dissociation (DES-II 30+) | 39 | session 1 score, TNAP | TNAP vs Open Studio | 8.6739 | 3.5885 |
| SM-41292 | -5 | 44 | 1 | 1 | 0 | 0 | 2 | 7 | M6 | High dissociation (DES-II 30+) | 39 | + trauma therapy | TNAP vs Open Studio | 9.7814 | 3.6884 |
| SM-41407 | -7.6842 | 33.6842 | 1 | 0 | 0 | 0 | -4 | 14 | M7 | All 160 | 160 | + high dissociation, TNAP x high | Extra effect of TNAP when dissociation is high | 13.6915 | 3.6516 |
| SM-41634 | -31.8947 | 54 | 1 | 1 | 0 | 0 | -11 | 11 |   |   |   |   |   |   |   |
| SM-41793 | -1 | 52 | 1 | 0 | 0 | 0 | 1 | 16 |   |   |   |   |   |   |   |
| SM-41798 | -5 | 38 | 1 | 0 | 0 | 0 | -2 | 8 | How to read: M2 says that, between two clients with the same session 1 score and the same trauma therapy status, the TNAP client is expected to change by \[Estimate\] more points than the Open Studio client. |   |   |   |   |   |   |
| SM-41900 | 0 | 49 | 1 | 0 | 0 | 0 | 1 | 11 | M4/M6 are M2 run separately on the fixed row ranges for each dissociation group (rows 5-125 and 126-164). If you change the cutoff on README, re-sort Clients and reset these ranges. |   |   |   |   |   |   |
| SM-42278 | -11 | 42 | 1 | 1 | 0 | 0 | -4 | 20 | Residual SD (M2), used for the sample-size line: |   |   |   |   | 10.9884 |   |
| SM-42400 | 8 | 30 | 1 | 0 | 0 | 0 | -1 | 10 | Clients needed per group to detect a 5-point difference (80% power, 5% two-sided): |   |   |   |   | 75.7312 |   |
| SM-42515 | -26 | 37 | 1 | 1 | 0 | 0 | -3 | 3 |   |   |   |   |   |   |   |
| SM-42541 | -11 | 45 | 1 | 1 | 0 | 0 | -1 | 11 |   |   |   |   |   |   |   |
| SM-42773 | -4 | 39 | 1 | 0 | 0 | 0 | -1 | 14 |   |   |   |   |   |   |   |
| SM-43097 | -35 | 48 | 1 | 1 | 0 | 0 | -8 | 11 |   |   |   |   |   |   |   |
| SM-43151 | -5 | 54 | 1 | 0 | 0 | 0 | -1 | 24 |   |   |   |   |   |   |   |
| SM-43204 | -14 | 44 | 1 | 1 | 0 | 0 | -4 | 20 |   |   |   |   |   |   |   |
| SM-43696 | -18 | 52 | 1 | 1 | 0 | 0 | -2 | 2 |   |   |   |   |   |   |   |
| SM-43885 | -28 | 33 | 1 | 1 | 0 | 0 | -8 | 13 |   |   |   |   |   |   |   |
| SM-43981 | -27 | 58 | 1 | 1 | 0 | 0 | -4 | 7 |   |   |   |   |   |   |   |
| SM-44123 | 2 | 40 | 1 | 1 | 0 | 0 | 0 | 15 |   |   |   |   |   |   |   |
| SM-44207 | -10 | 35 | 1 | 0 | 0 | 0 | -3 | 16 |   |   |   |   |   |   |   |
| SM-44230 | -19 | 45 | 1 | 1 | 0 | 0 | 1 | 12 |   |   |   |   |   |   |   |
| SM-44591 | 6 | 57 | 1 | 0 | 0 | 0 | 3 | 14 |   |   |   |   |   |   |   |
| SM-44784 | -16 | 30 | 1 | 1 | 0 | 0 | -4 | 15 |   |   |   |   |   |   |   |
| SM-44914 | -1 | 38 | 1 | 1 | 0 | 0 | 1 | 8 |   |   |   |   |   |   |   |
| SM-45063 | -15 | 47 | 1 | 1 | 0 | 0 | 1 | 5 |   |   |   |   |   |   |   |
| SM-45293 | -37 | 70 | 1 | 1 | 0 | 0 | -9 | 21 |   |   |   |   |   |   |   |
| SM-45299 | -15 | 48 | 1 | 0 | 0 | 0 | -2 | 18 |   |   |   |   |   |   |   |
| SM-45352 | -33 | 60 | 1 | 1 | 0 | 0 | -7 | 9 |   |   |   |   |   |   |   |
| SM-45403 | -4 | 30 | 1 | 1 | 0 | 0 | -4 | 11 |   |   |   |   |   |   |   |
| SM-45613 | 0 | 45 | 1 | 0 | 0 | 0 | 0 | 14 |   |   |   |   |   |   |   |
| SM-45810 | -15 | 57 | 1 | 0 | 0 | 0 | -11 | 12 |   |   |   |   |   |   |   |
| SM-45900 | -3 | 38 | 1 | 1 | 0 | 0 | -3 | 12 |   |   |   |   |   |   |   |
| SM-45919 | -1 | 33 | 1 | 0 | 0 | 0 | -1 | 15 |   |   |   |   |   |   |   |
| SM-45971 | -4 | 30 | 1 | 1 | 0 | 0 | 0 | 15 |   |   |   |   |   |   |   |
| SM-46024 | -30 | 59 | 1 | 1 | 0 | 0 | -6 | 18 |   |   |   |   |   |   |   |
| SM-46139 | -20 | 49 | 1 | 1 | 0 | 0 | -5 | 6 |   |   |   |   |   |   |   |
| SM-46658 | -16 | 49 | 1 | 1 | 0 | 0 | -1 | 16 |   |   |   |   |   |   |   |
| SM-46676 | -8 | 47 | 1 | 0 | 0 | 0 | -6 | 16 |   |   |   |   |   |   |   |
| SM-46693 | -23 | 45 | 1 | 0 | 0 | 0 | -3 | 17 |   |   |   |   |   |   |   |
| SM-47237 | -27 | 55 | 1 | 1 | 0 | 0 | -8 | 12 |   |   |   |   |   |   |   |
| SM-47324 | 0 | 34 | 1 | 0 | 0 | 0 | 0 | 21 |   |   |   |   |   |   |   |
| SM-47522 | -10 | 60 | 1 | 0 | 0 | 0 | -5 | 11 |   |   |   |   |   |   |   |
| SM-47588 | -12 | 50 | 1 | 0 | 0 | 0 | 0 | 10 |   |   |   |   |   |   |   |
| SM-47671 | -8 | 43 | 1 | 0 | 0 | 0 | -5 | 18 |   |   |   |   |   |   |   |
| SM-47782 | -26 | 61 | 1 | 0 | 0 | 0 | -8 | 15 |   |   |   |   |   |   |   |
| SM-47883 | -25 | 44 | 1 | 1 | 0 | 0 | -6 | 17 |   |   |   |   |   |   |   |
| SM-47957 | -25 | 35 | 1 | 1 | 0 | 0 | -6 | 13 |   |   |   |   |   |   |   |
| SM-48592 | -24 | 43 | 1 | 1 | 0 | 0 | -7 | 20 |   |   |   |   |   |   |   |
| SM-48647 | -19 | 31 | 1 | 0 | 0 | 0 | -6 | 14 |   |   |   |   |   |   |   |
| SM-40304 | -19 | 47 | 0 | 1 | 0 | 0 | -4 | 16 |   |   |   |   |   |   |   |
| SM-40327 | 6 | 46 | 0 | 0 | 0 | 0 | 3 | 13 |   |   |   |   |   |   |   |
| SM-40360 | -11 | 52 | 0 | 0 | 0 | 0 | -2 | 17 |   |   |   |   |   |   |   |

… (103 more rows and more columns in the original file)

**Sheet: Capacity**

| FY27 seats, hours and demand |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Inputs (Stephen's email, April 9) |   |   |   |   |   |   |   |   |   |   |   |
| Facilitator hours available | 610 |   |   |   |   |   |   |   |   |   |   |
| Hours per TNAP cohort | 80 |   |   |   |   |   |   |   |   |   |   |
| Seats per TNAP cohort | 8 |   |   |   |   |   |   |   |   |   |   |
| Hours per Open Studio block | 41 |   |   |   |   |   |   |   |   |   |   |
| Seats per Open Studio block | 10 |   |   |   |   |   |   |   |   |   |   |
| Yearly demand: 2024-2025 average, same mix |   |   |   |   |   |   |   |   |   |   |   |
|   | Two-year total | Per year | Flagstaff per year | Winslow per year | Note |   |   |   |   |   |   |
| People starting a group | 160 | 80 | 61 | 19 | First enrollments. 2024: 86 people, 2025: 74 |   |   |   |   |   |   |
| of these, high dissociation (DES-II 30+) | 39 | 19.5 | 16 | 3.5 | Should not be placed in TNAP as it now runs |   |   |   |   |   |   |
| TNAP need: TNAP clients with DES-II below 30 | 54 | 27 | 22 | 5 |   |   |   |   |   |   |   |
| TNAP clients who would move to Open Studio | 20 | 10 | 7.5 | 2.5 |   |   |   |   |   |   |   |
| Open Studio need: everyone else | 106 | 53 | 39 | 14 | Current Open Studio clients plus the row above |   |   |   |   |   |   |
| Options (whole cohorts and blocks only) |   |   |   |   |   |   |   |   |   |   |   |
| Option | TNAP cohorts | Open Studio blocks | Hours | Within hours? | TNAP seats | Open Studio seats | Total seats | TNAP seats minus need | Open Studio seats minus need | People without a suitable seat | Comment |
| All TNAP (Stephen's proposal) | 7 | 0 | 560 | Yes | 56 | 0 | 56 | 29 | -53 | 24 | 24 fewer seats than people, and TNAP would be the only group for the 20 a year with high dissociation |
| FY26 schedule | 5 | 5 | 605 | Yes | 40 | 50 | 90 | 13 | -3 | 3 | Too many TNAP seats, too few Open Studio seats once screening starts |
| 4 + 6 | 4 | 6 | 566 | Yes | 32 | 60 | 92 | 5 | 7 | 0 | Fits overall, but Flagstaff Open Studio would have 40 seats for 39 people a year |
| 4 + 7  RECOMMENDED | 4 | 7 | 607 | Yes | 32 | 70 | 102 | 5 | 17 | 0 | Flagstaff 3 cohorts + 5 blocks; Winslow 1 cohort + 2 blocks |
| 3 + 8 | 3 | 8 | 568 | Yes | 24 | 80 | 104 | -3 | 27 | 3 | TNAP short of seats |
| 3 + 9 | 3 | 9 | 609 | Yes | 24 | 90 | 114 | -3 | 37 | 3 | TNAP short of seats |
| 5 + 6 | 5 | 6 | 646 | No | 40 | 60 | 100 | 13 | 7 | 0 | Over the ceiling |
| Recommended split by site |   |   |   |   |   |   |   |   |   |   |   |
| Site | TNAP cohorts | Open Studio blocks | TNAP seats | TNAP need | Open Studio seats | Open Studio need |   |   |   |   |   |
| Flagstaff | 3 | 5 | 24 | 22 | 50 | 39 |   |   |   |   |   |
| Winslow | 1 | 2 | 8 | 5 | 20 | 14 |   |   |   |   |   |
| Facilitator hours by program |   |   |   |   |   |   |   |   |   |   |   |
|   | FY26 | FY27 recommended | Change |   |   |   |   |   |   |   |   |
| TNAP (two facilitators) | 400 | 320 | -80 |   |   |   |   |   |   |   |   |
| Open Studio (one facilitator) | 205 | 287 | 82 |   |   |   |   |   |   |   |   |
| All-TNAP plan: what 2024-2025 rates would predict for 56 seats at the same mix |   |   |   |   |   |   |   |   |   |   |   |
| Seats filled by clients with high dissociation | 13.65 |   |   |   |   |   |   |   |   |   |   |
| expected to leave early (TNAP rate, Results E) | 8.19 |   |   |   |   |   |   |   |   |   |   |
| expected to contact the crisis desk during the group | 6.825 |   |   |   |   |   |   |   |   |   |   |
| Assumes one seat per person. About 3 people a year re-enrolled (TNAP leavers joining Open Studio); 4 + 7 leaves room for them. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Drawings**

| FEATS drawing ratings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| client\_id | program | group\_code | session 12 materials | session 1 total | session 12 total | change | drawing\_no | program | group\_code | session | our rating | blind second rater | ours minus blind | Summary | n |
| SM-40327 | OSG | OS-TH | same as session 1 | 29 | 32.5 | 3.5 | P012 | TNAP | T02 | S1 | 43.5 | 43.5 | 0 | TNAP, all pairs: change (slide: +7.2) | 50 |
| SM-40360 | OSG | OS-TH | same as session 1 | 44.5 | 46.5 | 2 | P015 | TNAP | T02 | S1 | 38 | 37.5 | 0.5 | Open Studio, all pairs: change (slide: +3.0) | 59 |
| SM-41315 | OSG | OS-TH | same as session 1 | 34.5 | 43.5 | 9 | P016 | TNAP | T02 | S1 | 41.5 | 41 | 0.5 | TNAP cohorts 1-3, same materials both times: change | 16 |
| SM-41382 | OSG | OS-TH | same as session 1 | 34 | 38.5 | 4.5 | P024 | OSG | OS-WN | S1 | 44.5 | 44.5 | 0 | TNAP cohorts 4-10, materials changed at session 12: change | 34 |
| SM-42225 | OSG | OS-TH | same as session 1 | 34.5 | 37 | 2.5 | P032 | TNAP | T03 | S1 | 37.5 | 36.5 | 1 | Ours minus blind rater: TNAP session 12 (all from cohorts 4-10) | 14 |
| SM-42705 | OSG | OS-TH | same as session 1 | 43.5 | 47 | 3.5 | P033 | TNAP | T03 | S1 | 41.5 | 39.5 | 2 | Ours minus blind rater: TNAP session 1 | 8 |
| SM-44235 | OSG | OS-TH | same as session 1 | 38.5 | 44 | 5.5 | P038 | OSG | OS-TH | S12 | 37 | 36.5 | 0.5 | Ours minus blind rater: Open Studio session 1 | 10 |
| SM-44341 | OSG | OS-TH | same as session 1 | 34.5 | 39 | 4.5 | P049 | OSG | OS-TH | S1 | 40 | 36 | 4 | Ours minus blind rater: Open Studio session 12 | 4 |
| SM-44493 | OSG | OS-TH | same as session 1 | 42.5 | 46 | 3.5 | P054 | OSG | OS-TU | S1 | 36 | 35.5 | 0.5 |   |   |
| SM-44515 | OSG | OS-TH | same as session 1 | 41.5 | 43.5 | 2 | P077 | TNAP | T05 | S1 | 27 | 27 | 0 |   |   |
| SM-44576 | OSG | OS-TH | same as session 1 | 34.5 | 37 | 2.5 | P078 | OSG | OS-TH | S1 | 34.5 | 35.5 | -1 | From cohort T04 (August 2024) the session 12 drawing was made with different paper and media (Supplies log; protocol v1.2). |   |
| SM-44958 | OSG | OS-TH | same as session 1 | 45 | 42.5 | -2.5 | P082 | OSG | OS-TH | S12 | 41.5 | 40.5 | 1 | The jump in cohorts 4-10 is largest on color, energy, space and detail: the scales most exposed to a change of media: |   |
| SM-45485 | OSG | OS-TH | same as session 1 | 34.5 | 35.5 | 1 | P085 | OSG | OS-TH | S12 | 37 | 38 | -1 | Average change by FEATS scale | Open Studio |
| SM-46644 | OSG | OS-TH | same as session 1 | 35.5 | 35.5 | 0 | P089 | TNAP | T04 | S12 | 47.5 | 41 | 6.5 | Prominence of Color | 0.1949 |
| SM-46940 | OSG | OS-TH | same as session 1 | 33.5 | 36.5 | 3 | P092 | TNAP | T04 | S12 | 36.5 | 34 | 2.5 | Color Fit | 0.1441 |
| SM-46949 | OSG | OS-TH | same as session 1 | 37 | 43.5 | 6.5 | P093 | TNAP | T04 | S12 | 49.5 | 45 | 4.5 | Implied Energy | 0.2627 |
| SM-47254 | OSG | OS-TH | same as session 1 | 32 | 35.5 | 3.5 | P109 | OSG | OS-TH | S1 | 34.5 | 34 | 0.5 | Space | 0.1525 |
| SM-47691 | OSG | OS-TH | same as session 1 | 37 | 39 | 2 | P110 | OSG | OS-WN | S1 | 38.5 | 37 | 1.5 | Integration | 0.1949 |
| SM-47974 | OSG | OS-TH | same as session 1 | 40.5 | 40.5 | 0 | P116 | OSG | OS-TU | S1 | 29.5 | 29 | 0.5 | Logic | 0.1864 |
| SM-48438 | OSG | OS-TH | same as session 1 | 43.5 | 45 | 1.5 | P126 | TNAP | T07 | S1 | 31.5 | 31 | 0.5 | Realism | 0.2119 |
| SM-48694 | OSG | OS-TH | same as session 1 | 40 | 41.5 | 1.5 | P133 | OSG | OS-TU | S1 | 37 | 38 | -1 | Problem-Solving | 0.2373 |
| SM-48791 | OSG | OS-TH | same as session 1 | 36 | 38.5 | 2.5 | P143 | TNAP | T06 | S12 | 37.5 | 32 | 5.5 | Developmental Level | 0.2458 |
| SM-40400 | OSG | OS-TU | same as session 1 | 38 | 40 | 2 | P158 | TNAP | T07 | S12 | 42 | 37.5 | 4.5 | Details of Objects &amp; Environment | 0.2542 |
| SM-40783 | OSG | OS-TU | same as session 1 | 37 | 41.5 | 4.5 | P160 | TNAP | T07 | S12 | 53.5 | 50 | 3.5 | Line Quality | 0.1949 |
| SM-40897 | OSG | OS-TU | same as session 1 | 32.5 | 34 | 1.5 | P161 | TNAP | T07 | S12 | 50 | 46 | 4 | Person | 0.2881 |
| SM-40901 | OSG | OS-TU | same as session 1 | 33.5 | 36.5 | 3 | P169 | OSG | OS-TH | S1 | 35.5 | 35.5 | 0 | Rotation | 0.2119 |
| SM-41239 | OSG | OS-TU | same as session 1 | 41.5 | 45 | 3.5 | P178 | OSG | OS-TU | S1 | 27 | 27 | 0 | Perseveration | 0.2034 |
| SM-41886 | OSG | OS-TU | same as session 1 | 38 | 38 | 0 | P179 | TNAP | T08 | S12 | 38.5 | 32.5 | 6 |   |   |
| SM-42018 | OSG | OS-TU | same as session 1 | 47 | 50 | 3 | P181 | TNAP | T08 | S12 | 54.5 | 51 | 3.5 | Scale rows are typed values (from PPAT\_FEATS\_ratings.xlsx). No cohort 1-3 session 12 drawing was double-rated, so the |   |
| SM-42274 | OSG | OS-TU | same as session 1 | 41.5 | 44.5 | 3 | P182 | TNAP | T08 | S12 | 47 | 42.5 | 4.5 | rater gap and the materials change cannot be pulled apart. |   |
| SM-42812 | OSG | OS-TU | same as session 1 | 27 | 33.5 | 6.5 | P197 | TNAP | T10 | S1 | 40.5 | 42 | -1.5 |   |   |
| SM-42905 | OSG | OS-TU | same as session 1 | 51 | 52 | 1 | P202 | TNAP | T09 | S12 | 51.5 | 47 | 4.5 |   |   |
| SM-43149 | OSG | OS-TU | same as session 1 | 38 | 42.5 | 4.5 | P212 | TNAP | T10 | S12 | 43 | 42 | 1 |   |   |
| SM-43374 | OSG | OS-TU | same as session 1 | 42 | 48 | 6 | P213 | TNAP | T10 | S12 | 51 | 47 | 4 |   |   |
| SM-44343 | OSG | OS-TU | same as session 1 | 31 | 34.5 | 3.5 | P214 | TNAP | T10 | S12 | 51 | 44 | 7 |   |   |
| SM-44460 | OSG | OS-TU | same as session 1 | 41 | 43.5 | 2.5 | P216 | OSG | OS-TH | S12 | 36.5 | 34 | 2.5 |   |   |
| SM-46286 | OSG | OS-TU | same as session 1 | 33 | 35 | 2 |   |   |   |   |   |   |   |   |   |
| SM-46426 | OSG | OS-TU | same as session 1 | 37 | 42 | 5 |   |   |   |   |   |   |   |   |   |
| SM-46553 | OSG | OS-TU | same as session 1 | 37 | 40 | 3 |   |   |   |   |   |   |   |   |   |
| SM-47333 | OSG | OS-TU | same as session 1 | 36 | 42 | 6 |   |   |   |   |   |   |   |   |   |
| SM-47661 | OSG | OS-TU | same as session 1 | 29.5 | 32 | 2.5 |   |   |   |   |   |   |   |   |   |
| SM-48083 | OSG | OS-TU | same as session 1 | 30 | 33.5 | 3.5 |   |   |   |   |   |   |   |   |   |
| SM-48205 | OSG | OS-TU | same as session 1 | 36 | 36.5 | 0.5 |   |   |   |   |   |   |   |   |   |
| SM-48659 | OSG | OS-TU | same as session 1 | 46 | 50 | 4 |   |   |   |   |   |   |   |   |   |
| SM-41359 | OSG | OS-WN | same as session 1 | 44.5 | 47 | 2.5 |   |   |   |   |   |   |   |   |   |
| SM-41875 | OSG | OS-WN | same as session 1 | 36 | 35 | -1 |   |   |   |   |   |   |   |   |   |
| SM-42651 | OSG | OS-WN | same as session 1 | 45 | 49 | 4 |   |   |   |   |   |   |   |   |   |
| SM-42809 | OSG | OS-WN | same as session 1 | 39.5 | 45 | 5.5 |   |   |   |   |   |   |   |   |   |
| SM-43986 | OSG | OS-WN | same as session 1 | 42 | 42 | 0 |   |   |   |   |   |   |   |   |   |
| SM-44345 | OSG | OS-WN | same as session 1 | 44.5 | 46.5 | 2 |   |   |   |   |   |   |   |   |   |
| SM-44888 | OSG | OS-WN | same as session 1 | 39 | 41 | 2 |   |   |   |   |   |   |   |   |   |
| SM-46248 | OSG | OS-WN | same as session 1 | 37 | 40 | 3 |   |   |   |   |   |   |   |   |   |
| SM-47451 | OSG | OS-WN | same as session 1 | 34 | 38 | 4 |   |   |   |   |   |   |   |   |   |
| SM-48035 | OSG | OS-WN | same as session 1 | 38.5 | 41.5 | 3 |   |   |   |   |   |   |   |   |   |
| SM-48341 | OSG | OS-WN | same as session 1 | 42.5 | 49 | 6.5 |   |   |   |   |   |   |   |   |   |
| SM-48501 | OSG | OS-WN | same as session 1 | 29.5 | 32.5 | 3 |   |   |   |   |   |   |   |   |   |
| SM-48818 | OSG | OS-WN | same as session 1 | 39.5 | 42 | 2.5 |   |   |   |   |   |   |   |   |   |
| SM-48863 | OSG | OS-WN | same as session 1 | 44 | 46 | 2 |   |   |   |   |   |   |   |   |   |

… (51 more rows and more columns in the original file)

**Sheet: Sensitivity**

| Does the answer change if the rules change? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Calculated outside Excel (Python statsmodels) from the same 160 rows; rows marked M2, M4 and M6 are also live on the Models sheet. |   |   |   |   |   |   |   |
| Group | What changed | n | TNAP vs Open Studio (points) | 95% low | 95% high | p | Same conclusion? |
| All clients | Main model: session 1 score + trauma therapy (same as Models M2) | 160 | 0.9133 | -2.752 | 4.5787 | 0.6233 | Yes |
| All clients | Without accounting for trauma therapy | 160 | -2.049 | -5.7086 | 1.6107 | 0.2705 | Yes |
| All clients | Only people with a real end score (no carry-forward) | 148 | 0.9888 | -2.9189 | 4.8965 | 0.6177 | Yes |
| All clients | Allowing for clients in the same cohort being alike | 160 | 0.9133 | -2.6259 | 4.4526 | 0.613 | Yes |
| All clients | Trauma therapy counted over a fixed 12 weeks | 160 | 0.2535 | -3.3778 | 3.8848 | 0.8905 | Yes |
| All clients | CBT counted as trauma therapy too | 160 | -0.6169 | -4.3261 | 3.0923 | 0.743 | Yes |
| All clients | Also accounting for DES-II, age, sex, site, event, referral source, payer | 160 | -0.685 | -4.3489 | 2.979 | 0.7122 | Yes |
| All clients | Missing end scores: all TNAP 10 points worse, all Open Studio 10 better | 160 | 2.4286 | -1.2984 | 6.1556 | 0.1999 | Yes |
| All clients | Missing end scores: all TNAP 10 points better, all Open Studio 10 worse | 160 | -0.7968 | -4.5836 | 2.99 | 0.6783 | Yes |
| Lower dissociation | Main model: session 1 score + trauma therapy (same as Models M4) | 121 | -2.8592 | -6.5385 | 0.8202 | 0.1265 | Yes |
| Lower dissociation | Without accounting for trauma therapy | 121 | -6.1259 | -9.8233 | -2.4286 | 0.0014 | No |
| Lower dissociation | Only people with a real end score (no carry-forward) | 109 | -3.345 | -7.2278 | 0.5378 | 0.0906 | Yes |
| Lower dissociation | Allowing for clients in the same cohort being alike | 121 | -2.8592 | -6.7098 | 0.9915 | 0.1456 | Yes |
| Lower dissociation | Trauma therapy counted over a fixed 12 weeks | 121 | -3.6589 | -7.3367 | 0.0189 | 0.0512 | Yes |
| Lower dissociation | CBT counted as trauma therapy too | 121 | -4.5654 | -8.3931 | -0.7376 | 0.0198 | No |
| High dissociation | Main model: session 1 score + trauma therapy (same as Models M6) | 39 | 9.7814 | 2.2935 | 17.2693 | 0.0119 | Yes |
| High dissociation | Without accounting for trauma therapy | 39 | 8.6739 | 1.3961 | 15.9517 | 0.0208 | Yes |
| High dissociation | Only people with a real end score (no carry-forward) | 39 | 9.7814 | 2.2935 | 17.2693 | 0.0119 | Yes |
| High dissociation | Allowing for clients in the same cohort being alike | 39 | 9.7814 | 1.6847 | 17.8781 | 0.0179 | Yes |
| High dissociation | Trauma therapy counted over a fixed 12 weeks | 39 | 9.6401 | 2.3064 | 16.9738 | 0.0115 | Yes |
| High dissociation | CBT counted as trauma therapy too | 39 | 8.9568 | 1.6641 | 16.2495 | 0.0175 | Yes |
| "Same conclusion" means: all clients and lower dissociation, the range includes zero (no clear difference); high dissociation, the whole range is above zero (TNAP worse). |   |   |   |   |   |   |   |
| For lower-dissociation clients the size of the TNAP advantage (about 3 to 6 points) and whether it clears zero depend on how other therapy is counted. That is why the memo says "promising, not settled." |   |   |   |   |   |   |   |
| No client scored between 27.1 and 36.4 on the DES-II, so any cutoff from 28 to 36 puts every client in the same group. |   |   |   |   |   |   |   |
| The dissociation split was not named in evaluation plan BH-EV-017. It was examined after seeing the exit reasons and the crisis log, so treat it as a strong signal to confirm. |   |   |   |   |   |   |   |

**Sheet: Data\_Issues**

| What I found in the data and what I did about it |   |   |   |
|---|---|---|---|
| Issue | What I found | What I did | Effect |
| Six clients have two enrollments | All six left TNAP early, then joined Open Studio. They keep the old intake date and have no second intake packet. | Counted each person once, in the first group they joined. Second enrollments are on Episodes. | The slide counts 5 of them as Open Studio clients with a pre-TNAP intake score. |
| EHR total blank | 17 PCL-5 forms have blank items. 16 have 1-2 blanks; 1 has 8. | Scored the 16 by the plan rule; left the 1 unscored (a session 6 form). | Adds back 4 completers the slide dropped (2 per group). |
| End score for people who left early | 42 enrollments ended early; 41 were first enrollments. 29 of the 41 have an exit-call PCL-5. | Used the exit form. For the other 12, carried forward the session 6 form (6 people) or session 1 form (6 people). | Tested three other ways on Sensitivity. |
| Forms given off schedule | UNSCH forms include exit calls and forms given at a crisis visit. | Used an UNSCH form as an end score only if the client left early and the form is dated on or after the last session. | Crisis-visit forms during a completed enrollment are not used. |
| Two first-session dates do not match attendance | EP-1290 and EP-1291: first session and session 1 forms are dated 12/25/2024 and 01/02/2025, but the attendance sheet has session 1 on 01/08/2025 and 01/09/2025 (holiday weeks). | Kept the forms as entered. THUY: please check the dates. | Two Open Studio clients, off by one or two weeks. No effect on scores. |
| Drawing materials changed | Session 12 PPAT in TNAP cohorts 4-10 used different paper and media. | Did not use FEATS to compare groups. | See Drawings. |
| Completion status | Checked all 166 against attendance: 9+ sessions and present at session 12. | No changes. | All 166 match. Sessions attended and last session also match. |
| 3-month calls | Only completers were called. 64 forms. | Reported separately, not used as the main result. | Nothing is known about early leavers at 3 months. |
| DES-II given once | At intake only; TNAP clients then waited about 10 weeks. | Used as recorded. | Recommend repeating it at the TNAP entry meeting. |
| Crisis log | 44 contacts, whole department. | Matched on client ID; counted a contact if dated from first to last session attended. | Only contacts with our triage desk. Hospital or 911 use would not show. |

**Sheet: Episodes**

| All 166 enrollments, with the EHR totals the slide used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EHR totals are blank where any PCL-5 item is blank. Slide rule: completed, with an EHR total at intake and session 12. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| episode\_id | client\_id | program | group\_code | site | enrollment no. | status | first session | last session | sessions attended | PCL-5 intake (EHR total) | PCL-5 session 12 (EHR total) | PCL-5 3 months (EHR total) | PHQ-9 intake | PHQ-9 session 12 | counted on slide (1/0) |
| EP-1201 | SM-42274 | OSG | OS-TU | Flagstaff | 1 | Completed | 2024-01-23 | 2024-04-09 | 11 | 52 | 48 | 50 | 20 | 21 | 1 |
| EP-1202 | SM-40591 | TNAP | T01 | Flagstaff | 1 | Left early | 2024-01-30 | 2024-03-05 | 6 | 61 |   |   | 20 |   | 0 |
| EP-1203 | SM-41793 | TNAP | T01 | Flagstaff | 1 | Left early | 2024-01-30 | 2024-02-20 | 4 | 59 |   |   | 16 |   | 0 |
| EP-1204 | SM-41900 | TNAP | T01 | Flagstaff | 1 | Left early | 2024-01-30 | 2024-02-06 | 2 | 55 |   |   | 15 |   | 0 |
| EP-1205 | SM-43981 | TNAP | T01 | Flagstaff | 1 | Completed | 2024-01-30 | 2024-04-16 | 11 | 65 | 31 | 32 | 13 | 3 | 1 |
| EP-1206 | SM-43997 | TNAP | T01 | Flagstaff | 1 | Completed | 2024-01-30 | 2024-04-16 | 10 | 44 | 31 |   | 20 | 14 | 1 |
| EP-1207 | SM-44161 | TNAP | T01 | Flagstaff | 1 | Left early | 2024-01-30 | 2024-02-27 | 5 | 65 |   |   | 19 |   | 0 |
| EP-1208 | SM-46024 | TNAP | T01 | Flagstaff | 1 | Completed | 2024-01-30 | 2024-04-16 | 12 | 63 | 29 | 38 | 18 | 12 | 1 |
| EP-1209 | SM-46693 | TNAP | T01 | Flagstaff | 1 | Completed | 2024-01-30 | 2024-04-16 | 11 | 54 | 22 | 26 | 16 | 14 | 1 |
| EP-1210 | SM-44481 | OSG | OS-TU | Flagstaff | 1 | Left early | 2024-02-06 | 2024-02-27 | 4 | 57 |   |   | 14 |   | 0 |
| EP-1211 | SM-46248 | OSG | OS-WN | Winslow | 1 | Completed | 2024-02-07 | 2024-04-24 | 12 | 53 | 52 | 51 | 15 | 15 | 1 |
| EP-1212 | SM-48341 | OSG | OS-WN | Winslow | 1 | Completed | 2024-02-14 | 2024-05-01 | 12 | 45 | 32 |   | 13 | 11 | 1 |
| EP-1213 | SM-40400 | OSG | OS-TU | Flagstaff | 1 | Completed | 2024-03-05 | 2024-05-21 | 9 | 51 | 50 |   | 22 | 20 | 1 |
| EP-1214 | SM-44343 | OSG | OS-TU | Flagstaff | 1 | Completed | 2024-03-12 | 2024-05-28 | 12 | 33 | 17 | 12 | 19 | 19 | 1 |
| EP-1215 | SM-43986 | OSG | OS-WN | Winslow | 1 | Completed | 2024-03-27 | 2024-06-12 | 11 | 67 | 69 |   | 15 | 14 | 1 |
| EP-1216 | SM-42225 | OSG | OS-TH | Flagstaff | 1 | Completed | 2024-03-28 | 2024-06-13 | 11 | 47 | 45 |   | 14 | 12 | 1 |
| EP-1217 | SM-40237 | TNAP | T02 | Flagstaff | 1 | Left early | 2024-04-09 | 2024-05-28 | 8 | 48 |   |   | 22 |   | 0 |
| EP-1218 | SM-40591 | OSG | OS-TU | Flagstaff | 2 | Completed | 2024-04-09 | 2024-06-25 | 11 | 61 | 44 |   | 20 | 23 | 1 |
| EP-1219 | SM-40755 | TNAP | T02 | Flagstaff | 1 | Completed | 2024-04-09 | 2024-06-25 | 12 | 62 | 37 |   | 6 | 0 | 1 |
| EP-1220 | SM-43803 | TNAP | T02 | Flagstaff | 1 | Left early | 2024-04-09 | 2024-05-14 | 6 | 69 |   |   | 16 |   | 0 |
| EP-1221 | SM-44161 | OSG | OS-TU | Flagstaff | 2 | Completed | 2024-04-09 | 2024-06-25 | 11 | 65 | 48 |   | 19 | 21 | 1 |
| EP-1222 | SM-44230 | TNAP | T02 | Flagstaff | 1 | Completed | 2024-04-09 | 2024-06-25 | 10 | 54 | 26 | 22 | 10 | 13 | 1 |
| EP-1223 | SM-44784 | TNAP | T02 | Flagstaff | 1 | Completed | 2024-04-09 | 2024-06-25 | 9 | 51 | 14 | 16 | 17 | 11 | 1 |
| EP-1224 | SM-47883 | TNAP | T02 | Flagstaff | 1 | Completed | 2024-04-09 | 2024-06-25 | 10 | 52 | 19 | 23 | 20 | 11 | 1 |
| EP-1225 | SM-47957 | TNAP | T02 | Flagstaff | 1 | Completed | 2024-04-09 | 2024-06-25 | 9 | 38 | 10 | 9 | 15 | 7 | 1 |
| EP-1226 | SM-47570 | OSG | OS-TU | Flagstaff | 1 | Left early | 2024-04-16 | 2024-05-14 | 4 | 33 |   |   | 13 |   | 0 |
| EP-1227 | SM-43092 | OSG | OS-WN | Winslow | 1 | Left early | 2024-04-17 | 2024-05-29 | 6 | 38 |   |   | 24 |   | 0 |
| EP-1228 | SM-47714 | OSG | OS-TU | Flagstaff | 1 | Left early | 2024-04-30 | 2024-05-28 | 5 | 49 |   |   | 19 |   | 0 |
| EP-1229 | SM-41399 | OSG | OS-TH | Flagstaff | 1 | Left early | 2024-05-02 | 2024-06-20 | 7 | 67 |   |   | 18 |   | 0 |
| EP-1230 | SM-40145 | OSG | OS-TH | Flagstaff | 1 | Left early | 2024-05-09 | 2024-06-27 | 8 | 48 |   |   | 16 |   | 0 |
| EP-1231 | SM-44345 | OSG | OS-WN | Winslow | 1 | Completed | 2024-05-15 | 2024-07-31 | 12 | 52 | 54 |   | 15 | 18 | 1 |
| EP-1232 | SM-41382 | OSG | OS-TH | Flagstaff | 1 | Completed | 2024-05-16 | 2024-08-08 | 12 | 36 | 36 | 46 | 15 | 11 | 1 |
| EP-1233 | SM-46200 | OSG | OS-WN | Winslow | 1 | Left early | 2024-05-29 | 2024-06-12 | 3 | 59 |   |   | 14 |   | 0 |
| EP-1234 | SM-48438 | OSG | OS-TH | Flagstaff | 1 | Completed | 2024-05-30 | 2024-08-22 | 11 | 33 | 27 |   | 16 | 14 | 1 |
| EP-1235 | SM-40348 | TNAP | T03 | Flagstaff | 1 | Completed | 2024-06-04 | 2024-08-20 | 11 | 50 | 45 | 43 | 16 | 20 | 1 |
| EP-1236 | SM-40724 | TNAP | T03 | Flagstaff | 1 | Completed | 2024-06-04 | 2024-08-20 | 12 | 49 |   | 14 | 21 | 17 | 0 |
| EP-1237 | SM-40901 | OSG | OS-TU | Flagstaff | 1 | Completed | 2024-06-04 | 2024-08-20 | 9 | 49 | 26 | 28 | 17 | 13 | 1 |
| EP-1238 | SM-42278 | TNAP | T03 | Flagstaff | 1 | Left early | 2024-06-04 | 2024-06-11 | 2 | 61 |   |   | 22 |   | 0 |
| EP-1239 | SM-42541 | TNAP | T03 | Flagstaff | 1 | Completed | 2024-06-04 | 2024-08-20 | 11 | 52 | 34 |   | 13 | 10 | 1 |
| EP-1240 | SM-43097 | TNAP | T03 | Flagstaff | 1 | Completed | 2024-06-04 | 2024-08-20 | 12 | 45 | 13 | 15 | 14 | 3 | 1 |
| EP-1241 | SM-45403 | TNAP | T03 | Flagstaff | 1 | Completed | 2024-06-04 | 2024-08-20 | 11 | 41 | 26 |   | 11 | 7 | 1 |
| EP-1242 | SM-45900 | TNAP | T03 | Flagstaff | 1 | Completed | 2024-06-04 | 2024-08-20 | 9 | 48 | 35 |   | 14 | 9 | 1 |
| EP-1243 | SM-48592 | TNAP | T03 | Flagstaff | 1 | Completed | 2024-06-04 | 2024-08-20 | 12 | 47 | 19 | 28 | 20 | 13 | 1 |
| EP-1244 | SM-45539 | OSG | OS-WN | Winslow | 1 | Left early | 2024-06-05 | 2024-07-03 | 4 | 46 |   |   | 8 |   | 0 |
| EP-1245 | SM-40327 | OSG | OS-TH | Flagstaff | 1 | Completed | 2024-06-20 | 2024-09-12 | 12 | 52 | 52 |   | 15 | 16 | 1 |
| EP-1246 | SM-48791 | OSG | OS-TH | Flagstaff | 1 | Completed | 2024-06-20 | 2024-09-12 | 12 | 52 | 58 | 63 | 12 | 13 | 1 |
| EP-1247 | SM-42036 | OSG | OS-TU | Flagstaff | 1 | Left early | 2024-07-02 | 2024-07-30 | 4 | 47 |   |   | 10 |   | 0 |
| EP-1248 | SM-43803 | OSG | OS-TU | Flagstaff | 2 | Completed | 2024-07-02 | 2024-09-17 | 12 | 69 | 67 |   | 16 | 12 | 1 |
| EP-1249 | SM-42018 | OSG | OS-TU | Flagstaff | 1 | Completed | 2024-07-23 | 2024-10-08 | 11 | 51 | 47 |   | 15 | 11 | 1 |
| EP-1250 | SM-40304 | OSG | OS-TH | Flagstaff | 1 | Completed | 2024-07-25 | 2024-10-10 | 9 | 46 | 28 |   | 16 | 12 | 1 |
| EP-1251 | SM-42705 | OSG | OS-TH | Flagstaff | 1 | Completed | 2024-08-01 | 2024-10-17 | 12 | 33 | 31 | 27 | 15 | 13 | 1 |
| EP-1252 | SM-48694 | OSG | OS-TH | Flagstaff | 1 | Completed | 2024-08-01 | 2024-10-17 | 10 | 45 | 30 | 27 | 15 | 14 | 1 |
| EP-1253 | SM-41886 | OSG | OS-TU | Flagstaff | 1 | Completed | 2024-08-06 | 2024-10-22 | 11 | 46 | 35 |   | 14 | 8 | 1 |
| EP-1254 | SM-41644 | OSG | OS-WN | Winslow | 1 | Completed | 2024-08-07 | 2024-10-23 | 11 | 56 | 51 | 52 | 15 | 12 | 1 |
| EP-1255 | SM-44576 | OSG | OS-TH | Flagstaff | 1 | Completed | 2024-08-08 | 2024-10-24 | 11 | 46 | 29 |   | 14 | 11 | 1 |
| EP-1256 | SM-47974 | OSG | OS-TH | Flagstaff | 1 | Completed | 2024-08-08 | 2024-10-24 | 9 | 50 | 30 | 31 | 11 | 6 | 1 |
| EP-1257 | SM-47333 | OSG | OS-TU | Flagstaff | 1 | Completed | 2024-08-13 | 2024-10-29 | 11 | 35 | 37 | 42 | 12 | 9 | 1 |

… (109 more rows and more columns in the original file)

**Sheet: Forms\_PCL5**

| Every PCL-5 form, scored by the evaluation plan rule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plan rule: 0 blanks = sum; 1-4 blanks = mean of answered items x 20; 5+ blanks = not scored. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| form\_id | client\_id | episode\_id | form\_date | timepoint (EHR) | slot used here | mode | q1 | q2 | q3 | q4 | q5 | q6 | q7 | q8 | q9 |
| F211017 | SM-40145 | EP-1230 | 2024-04-29 | INTAKE | INTAKE | tablet | 2 | 2 | 3 | 3 | 2 | 3 | 2 | 4 | 1 |
| F211068 | SM-40145 | EP-1230 | 2024-05-09 | S1 | S1 | paper | 3 | 3 | 0 | 2 | 1 | 4 | 3 | 4 | 2 |
| F211342 | SM-40145 | EP-1230 | 2024-06-13 | S6 | S6 | paper | 0 |   | 2 | 1 | 1 | 4 | 2 | 1 | 2 |
| F211605 | SM-40145 | EP-1230 | 2024-07-12 | UNSCH | EXIT | phone | 2 | 1 | 2 | 4 | 1 | 1 | 1 | 0 | 1 |
| F210653 | SM-40237 | EP-1217 | 2024-02-20 | INTAKE | INTAKE | tablet | 4 | 2 | 4 | 4 | 3 | 1 | 2 | 3 | 3 |
| F210845 | SM-40237 | EP-1217 | 2024-04-09 | S1 | S1 | paper | 2 | 2 | 4 | 1 | 0 | 3 | 1 | 2 | 2 |
| F211100 | SM-40237 | EP-1217 | 2024-05-14 | S6 | S6 | paper | 4 | 0 | 3 | 4 | 1 | 2 | 1 | 0 | 2 |
| F211252 | SM-40237 | EP-1217 | 2024-06-03 | UNSCH | EXIT | phone | 4 | 2 | 3 | 3 | 2 | 3 | 2 | 1 | 1 |
| F211489 | SM-40258 | EP-1258 | 2024-06-28 | INTAKE | INTAKE | tablet | 3 | 2 | 2 | 2 | 3 | 0 | 2 | 2 | 1 |
| F211844 | SM-40258 | EP-1258 | 2024-08-14 | S1 | S1 | paper | 3 | 4 | 4 | 3 | 3 | 3 | 2 | 0 | 2 |
| F212143 | SM-40258 | EP-1258 | 2024-09-18 | S6 | S6 | paper | 3 | 3 | 2 | 2 | 0 | 1 | 1 | 0 | 1 |
| F212455 | SM-40258 | EP-1258 | 2024-10-30 | S12 | S12 | paper | 3 | 0 | 0 | 0 | 1 | 1 | 0 | 2 | 0 |
| F213015 | SM-40258 | EP-1258 | 2025-01-24 | FU3 | FU3 | phone | 1 | 1 | 0 | 0 | 0 | 2 | 1 | 0 | 1 |
| F212525 | SM-40269 | EP-1294 | 2024-11-08 | INTAKE | INTAKE | tablet | 2 | 4 | 2 | 3 | 3 | 1 | 2 | 2 | 2 |
| F212898 | SM-40269 | EP-1294 | 2025-01-14 | S1 | S1 | paper | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 |
| F213176 | SM-40269 | EP-1294 | 2025-02-18 | UNSCH | EXIT | phone | 4 | 2 | 3 | 3 | 3 | 2 | 4 | 4 | 4 |
| F213413 | SM-40269 | EP-1314 | 2025-03-18 | S1 | S1 | paper | 2 | 2 | 4 | 1 | 4 | 0 | 4 | 3 | 4 |
| F213687 | SM-40269 | EP-1314 | 2025-04-22 | S6 | S6 | paper | 4 | 4 | 3 | 4 | 2 | 3 | 2 | 4 | 2 |
| F213978 | SM-40269 | EP-1314 | 2025-06-03 | S12 | S12 | paper | 3 | 1 | 3 | 4 | 1 | 1 | 4 | 4 | 2 |
| F212496 | SM-40287 | EP-1295 | 2024-11-05 | INTAKE | INTAKE | tablet | 1 | 4 | 1 | 4 | 3 | 3 | 4 | 4 | 3 |
| F212903 | SM-40287 | EP-1295 | 2025-01-14 | S1 | S1 | paper | 1 | 1 | 1 | 2 | 3 | 2 | 4 | 3 | 3 |
| F213182 | SM-40287 | EP-1295 | 2025-02-18 | S6 | S6 | paper | 3 | 2 | 1 | 3 | 3 | 3 | 2 | 1 | 4 |
| F213517 | SM-40287 | EP-1295 | 2025-04-01 | S12 | S12 | paper | 4 | 0 | 3 | 2 | 3 | 0 | 3 | 3 | 0 |
| F211653 | SM-40304 | EP-1250 | 2024-07-19 | INTAKE | INTAKE | tablet | 0 | 1 | 2 | 4 | 3 | 4 | 3 | 4 | 1 |
| F211695 | SM-40304 | EP-1250 | 2024-07-25 | S1 | S1 | paper | 2 | 4 | 4 | 1 | 4 | 2 | 4 | 3 | 2 |
| F211986 | SM-40304 | EP-1250 | 2024-08-29 | S6 | S6 | paper | 0 | 1 |   | 0 | 1 | 1 | 3 |   | 1 |
| F212284 | SM-40304 | EP-1250 | 2024-10-10 | S12 | S12 | paper | 1 | 3 | 0 | 2 | 3 | 2 | 2 | 1 | 1 |
| F211371 | SM-40327 | EP-1245 | 2024-06-14 | INTAKE | INTAKE | tablet | 2 | 4 | 4 | 2 | 3 | 4 | 2 | 2 | 2 |
| F211414 | SM-40327 | EP-1245 | 2024-06-20 | S1 | S1 | paper | 2 | 3 | 0 | 3 | 3 | 2 | 1 | 2 | 3 |
| F211746 | SM-40327 | EP-1245 | 2024-08-01 | S6 | S6 | paper | 4 | 2 | 0 | 3 | 4 | 3 | 4 | 3 | 1 |
| F212050 | SM-40327 | EP-1245 | 2024-09-12 | S12 | S12 | paper | 4 | 2 | 3 | 3 | 4 | 3 | 1 | 2 | 3 |
| F210990 | SM-40348 | EP-1235 | 2024-04-25 | INTAKE | INTAKE | tablet | 3 | 4 | 1 | 2 | 4 | 2 | 1 | 3 | 3 |
| F211268 | SM-40348 | EP-1235 | 2024-06-04 | S1 | S1 | paper | 0 | 3 | 1 | 4 | 3 | 1 | 0 | 4 | 1 |
| F211433 | SM-40348 | EP-1235 | 2024-06-25 | UNSCH | OFF-SCHEDULE | paper | 2 | 1 | 3 | 4 | 3 | 2 | 0 | 3 | 2 |
| F211542 | SM-40348 | EP-1235 | 2024-07-09 | S6 | S6 | paper | 1 | 2 | 0 | 1 | 4 | 1 | 1 | 3 | 3 |
| F211895 | SM-40348 | EP-1235 | 2024-08-20 | S12 | S12 | paper | 2 | 3 | 4 | 4 | 2 | 2 | 3 | 2 | 1 |
| F212666 | SM-40348 | EP-1235 | 2024-11-27 | FU3 | FU3 | phone | 1 | 0 | 2 | 2 | 2 | 3 | 4 | 2 | 3 |
| F213076 | SM-40360 | EP-1304 | 2025-02-07 | INTAKE | INTAKE | tablet | 3 | 2 | 1 | 3 | 3 | 3 | 3 | 4 | 3 |
| F213217 | SM-40360 | EP-1304 | 2025-02-20 | S1 | S1 | paper | 2 | 3 | 2 | 4 | 2 | 2 | 3 | 4 | 3 |
| F213478 | SM-40360 | EP-1304 | 2025-03-27 | S6 | S6 | paper | 2 | 2 | 4 | 2 | 3 | 2 | 4 | 1 | 4 |
| F213805 | SM-40360 | EP-1304 | 2025-05-08 | S12 | S12 | paper | 2 | 1 | 4 | 2 | 3 | 3 | 3 | 2 | 3 |
| F210624 | SM-40400 | EP-1213 | 2024-02-13 | INTAKE | INTAKE | tablet | 3 | 2 | 2 | 3 | 3 | 4 | 4 | 2 | 4 |
| F210685 | SM-40400 | EP-1213 | 2024-03-05 | S1 | S1 | paper | 4 | 2 | 4 | 0 | 4 | 3 | 4 | 3 | 2 |
| F210851 | SM-40400 | EP-1213 | 2024-04-09 | S6 | S6 | paper | 2 | 3 | 1 | 3 | 4 | 4 | 2 | 3 | 4 |
| F211175 | SM-40400 | EP-1213 | 2024-05-21 | S12 | S12 | paper | 2 | 4 | 2 | 3 | 3 | 3 | 1 | 4 | 3 |
| F214305 | SM-40410 | EP-1348 | 2025-07-15 | INTAKE | INTAKE | tablet | 1 | 1 | 4 | 0 | 1 | 3 | 3 | 1 | 3 |
| F214395 | SM-40410 | EP-1348 | 2025-07-29 | S1 | S1 | paper | 2 | 4 | 3 | 3 | 2 | 4 | 1 | 1 | 1 |
| F214647 | SM-40410 | EP-1348 | 2025-09-09 | S6 | S6 | paper | 3 | 1 | 1 | 2 | 4 | 3 | 3 | 2 | 1 |
| F210441 | SM-40591 | EP-1202 | 2023-11-22 | INTAKE | INTAKE | tablet | 4 | 1 | 1 | 2 | 3 | 3 | 3 | 3 | 4 |
| F210534 | SM-40591 | EP-1202 | 2024-01-30 | S1 | S1 | paper | 3 | 2 | 2 | 3 | 3 | 2 | 1 | 4 | 3 |
| F210693 | SM-40591 | EP-1202 | 2024-03-05 | S6 | S6 | paper | 3 | 1 | 2 | 2 | 4 | 2 | 3 | 3 | 4 |
| F210767 | SM-40591 | EP-1202 | 2024-03-18 | UNSCH | EXIT | phone | 2 | 3 | 2 | 3 | 0 | 3 | 4 | 4 | 4 |
| F210858 | SM-40591 | EP-1218 | 2024-04-09 | S1 | S1 | paper | 4 | 2 | 4 | 4 | 1 | 4 | 1 | 2 | 2 |
| F211107 | SM-40591 | EP-1218 | 2024-05-14 | S6 | S6 | paper | 3 | 2 | 2 | 2 | 3 | 2 | 3 | 3 | 2 |
| F211439 | SM-40591 | EP-1218 | 2024-06-25 | S12 | S12 | paper | 4 | 4 | 2 | 0 | 1 | 2 | 4 | 1 | 2 |
| F212509 | SM-40657 | EP-1296 | 2024-11-06 | INTAKE | INTAKE | tablet | 4 | 0 | 3 | 2 | 1 | 1 | 3 | 1 | 2 |
| F212910 | SM-40657 | EP-1296 | 2025-01-14 | S1 | S1 | paper | 1 | 0 | 3 | 3 | 0 | 3 | 3 | 1 | 2 |

… (642 more rows and more columns in the original file)

… (3 more sheets in the original file: Forms\_PHQ9, Therapy, Crisis)

## TNAP\_OpenStudio\_Committee\_Memo\_2026-04-28.docx

[Open the file](output/TNAP_OpenStudio_Committee_Memo_2026-04-28.docx) · Word document, 103 KB

**Memo**

**To:** Clinical Quality Committee

**From:** Rosemary Gonzalez

**Cc:** Pamela Choi, LCSW, Director of Behavioral Health

**Date:** April 28, 2026

**Subject:** TNAP and Open Studio: 2024-2025 results and the July 1 decision

##### The short answer

**Keep both groups on July 1: 4 TNAP cohorts and 7 Open Studio blocks, 607 of the 610 hours. Place clients with a high dissociation score in Open Studio, not TNAP.** I do not recommend moving every hour to TNAP.

- **Did TNAP work better overall? We can’t show that it did.** Counting everyone who started, PTSD symptom scores (PCL-5, 0 to 80, higher is worse) fell 9.0 points in TNAP and 6.9 in Open Studio. A 2-point gap this size could easily be chance.

- **It depends on the client.** One client in four came in with a high dissociation score (DES-II of 30 or more: losing time, feeling detached or “not in the room”). In TNAP, those clients got worse on average, 12 of 20 left early, and 10 of 20 contacted our crisis desk during the group. In Open Studio, similar clients improved on average, 5 of 19 left early, and none contacted the crisis desk during the group.

##### What to do July 1

About 80 people a year start a group, and about 20 of them score high on dissociation. At the 2024-2025 mix, that means 27 people a year for TNAP and 53 for Open Studio.

| **Option**                                  | **Hours** | **TNAP seats (need 27)** | **Open Studio seats (need 53)** | **What happens**                                                            |
|---------------------------------------------|-----------|--------------------------|---------------------------------|-----------------------------------------------------------------------------|
| 7 TNAP + 0 Open Studio (Stephen’s proposal) | 560       | 56                       | 0                               | 24 of 80 people have no seat. The 20 with high dissociation have only TNAP. |
| 5 + 5 (this year)                           | 605       | 40                       | 50                              | Open Studio is 3 seats short once we screen.                                |
| 4 + 6                                       | 566       | 32                       | 60                              | Enough overall, but Flagstaff Open Studio is full: 40 seats, 39 people.     |
| **4 + 7 (recommended)**                     | **607**   | **32**                   | **70**                          | **Flagstaff 3 cohorts and 5 blocks; Winslow 1 and 2. Room at both sites.**  |

At 2024-2025 rates, the all-TNAP plan would put about 14 clients with high dissociation into TNAP each year. About 8 would leave early and 7 would contact the crisis desk.

**Staffing to confirm before the vote:** TNAP drops 80 facilitator hours and Open Studio gains 82. Either Jean and Roy take on more hours, or Theresa and Paul each lead a block. If neither works, 4 + 6 is the fallback. June TNAP training for Jean and Roy is not needed for this plan.

##### The sentence for the grant report

Please don’t use “96% of TNAP clients responded to treatment.” It leaves out the 22 people who left early, counts improvement from before the group began, and uses a low bar. Use this:

> *“Of the 74 adults who started our Trauma Narrative Art Protocol group in 2024-2025, 52 (70%) completed it and 35 (47%) improved by 10 or more points on a standard PTSD symptom scale (PCL-5) between their first session and their last group or exit assessment; because 54% were also in individual trauma therapy and there was no untreated comparison group, we cannot credit the improvement to the group alone.”*

##### What the client records show

**Clients with high dissociation did worse in TNAP. Other clients did well in it.**

(picture: Bar chart of average PCL-5 improvement. DES-II below 30: TNAP 13.6, Open Studio 7.5. DES-II 30 or more: TNAP minus 3.6 (worse), Open Studio 5.0.)

*Session 1 to last form, all 160 people who started. Thin lines show the 95% range for each average.*

- **Why they left.** All 12 TNAP clients with high dissociation who left early gave a reason tied to the group: the timeline images were “too much,” sleep got worse, or they needed a break. None of the other 10 TNAP clients who left early did.

- **When they called.** All 15 crisis contacts by TNAP clients during the group came between sessions 4 and 8, when the group works on the timeline and the hardest images. Five Open Studio clients also contacted the desk during their group; none named the group as the reason.

- **Why this was missed.** We score dissociation at intake, but nothing in the protocol tells facilitators to use it, and the crisis desk keeps its own log. This is a gap in our system, not in anyone’s facilitation.

- **Individual therapy explains much of the rest.** 54% of TNAP clients had individual trauma therapy (EMDR, CPT or PE) during the group, against 21% in Open Studio. In both groups, clients who had it improved about 9 points more. Once that is counted, the 2-point TNAP lead is gone.

- **What happened next.** Six of the 12 moved to Open Studio. Five completed it, and the six clients’ scores fell 9 points on average there. That is too few to prove anything, but the route works.

##### How sure we can be

- **Fairly sure: TNAP as now run is a poor fit for high dissociation.** The gap in favor of Open Studio is about 10 points once individual therapy is counted (95% range 2 to 17), and scores, exits and crisis contacts all agree. But it rests on 39 people, 3 of the 20 in TNAP improved by 10 points or more, and the evaluation plan did not name this split in advance. I would act on it as a safety matter now and keep checking.

- **Promising, not settled: TNAP for everyone else.** It leads by 3 to 6 points depending on how individual therapy is counted. The low end could be chance. This is why I would keep four cohorts.

- **Not shown: that either group is better overall.** The 95% range runs from TNAP 6 points better to Open Studio 2 points better. Counting individual therapy, it runs from TNAP 3 better to Open Studio 5 better.

- **The data can’t say** whether either group works better than no group, or how people who left early were doing at three months. Clients weren’t randomly assigned, and nobody called the early leavers. Another year of the same data won’t settle it either.

##### How this compares with Kavita’s slide

Kavita’s arithmetic is right: I reproduced every number. Her slide was marked a first pass. Mine differ because I count everyone who started, once each, and start the clock at session 1.

| **Slide line**                                 | **Slide: TNAP**            | **Slide: Open Studio**    | **Recount: TNAP**              | **Recount: Open Studio**       | **Why it changes**                                                                                                                                                                                                               |
|------------------------------------------------|----------------------------|---------------------------|--------------------------------|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PCL-5, start to end (chart)                    | 52.5 to 30.9               | 46.8 to 36.7              | 44.6 to 35.6                   | 44.7 to 37.8                   | TNAP clients waited 69 days on average (Open Studio 13) and improved 7.6 points before session 1. The groups began level.                                                                                                        |
| PCL-5 change; “twice as much”                  | −21.6                      | −10.1                     | −9.0                           | −6.9                           | For completers, starting at session 1 gives −14.4 and −8.1. Adding early leavers gives the recount.                                                                                                                              |
| Responders                                     | 96%                        | 64%                       | 47%                            | 37%                            | I use 10 points, the usual minimum for a meaningful change. At the slide’s 5 points, both groups are at 59%.                                                                                                                     |
| PHQ-9 change (depression)                      | −4.9                       | −2.1                      | −2.2                           | −1.7                           | Same two reasons. No clear difference.                                                                                                                                                                                           |
| FEATS change; “drawings show the same pattern” | +7.2                       | +3.0                      | +2.3                           | +3.0                           | From August 2024, TNAP’s last drawing used different paper and media. The recount uses the three cohorts with matching materials. On later drawings we also scored 4.4 points above a blind rater. Not usable to compare groups. |
| PCL-5 at three months; “gains hold”            | −26.6 from intake (n = 24) | −8.7 from intake (n = 38) | +1.3 since session 12 (n = 26) | +1.4 since session 12 (n = 38) | Scores held in both groups, for those reached. In TNAP, those were the clients who had improved most (21 points, against 8 for completers not reached).                                                                          |

##### What to change next year

1.  **Screen now, not July 1.** Repeat the DES-II at the TNAP entry meeting; 30 or more goes to Open Studio. Check anyone in a TNAP cohort today. The score is a screen, not a diagnosis, so it should start a conversation with the client’s therapist.

2.  **Connect the crisis desk to the groups.** Tell facilitators the same day, and agree when a client should pause. Open Studio will see about twice as many clients with high dissociation, so give Jean and Roy a named clinical backup.

3.  **Ask Theresa and Paul to adapt TNAP** with more preparation before session 5, and test it before high-scoring clients return.

4.  **Measure everyone from session 1.** Get an exit form and a three-month call for early leavers too. Record other therapy at session 1. Write the 10-point rule and the dissociation split into the evaluation plan.

5.  **Keep drawings comparable:** same paper and markers at sessions 1 and 12, apart from the closing activity, scored by someone who doesn’t know the group.

6.  **Review in January 2027:** exits, crisis contacts and seats filled. To settle TNAP against Open Studio for clients under 30, we would need random assignment and about 75 people per group, roughly three years of TNAP cohorts.
