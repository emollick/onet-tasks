# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CAD\_field\_notes.txt

[Open the file](inputs/CAD_field_notes.txt) · text, 1 KB

```
CAD EXPORT - FIELD NOTES
Pulled 2026-02-06 by V. Fisher, Communications Center
File: CAD_requests_CY2025.csv   Rotor-wing requests received 0000 CT 01/01/2025 to end of day 12/31/2025

REQ_NO         Request number. Gaps are ground and fixed-wing requests, not in this pull.
RECEIVED_Z     Request received, Zulu. A base accepts or declines within the same minute as far as
               CAD is concerned, so this is also the acceptance time.
RECEIVED_CT    Same moment in Central time (CST/CDT as in force).
REQ_TYPE       SCN scene, IFT interfacility.
ZONE           County zone of the sender. See run card.
DISPOSITION    ACCEPTED, DECLINED, CXL-REQUESTER (sender cancelled before we assigned anyone).
DECLINE_CODE   Declined requests only. See CC-204 section 5.
FLOWN_BY       Base that accepted.
LIFT_Z ... AT_DEST_Z   Crew button presses. Blank where the leg did not happen.
AVAILABLE_Z    Aircraft back in service at its base, or released there.
RESULT         COMPLETED, ABORT-PT (patient died or too unstable), ABORT-WX (turned back for weather),
               ABORT-REQ (sender cancelled after acceptance).
LINKED_REQ     Earlier request for the same patient, if there was one.

The status logs (aircraft, crew, weather) are separate files and are not joined to this one.
Weather log rows are changes of status; a status holds until the next row for that base.
```

## CAD\_requests\_CY2025.csv

[Open the file](inputs/CAD_requests_CY2025.csv) · CSV table, 565 KB

| REQ\_NO | RECEIVED\_Z | RECEIVED\_CT | REQ\_TYPE | ZONE | DISPOSITION | DECLINE\_CODE | FLOWN\_BY | LIFT\_Z | ON\_SCENE\_Z | DEPART\_PT\_Z | AT\_DEST\_Z | AVAILABLE\_Z | RESULT | LINKED\_REQ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25-10417 | 2025-01-01 10:11 | 01/01/2025 04:11 | IFT | DAV | ACCEPTED |   | RIM-1 | 2025-01-01 10:23 | 2025-01-01 11:03 | 2025-01-01 11:44 | 2025-01-01 12:31 | 2025-01-01 13:50 | COMPLETED |   |
| 25-10418 | 2025-01-01 14:12 | 01/01/2025 08:12 | IFT | CUM | ACCEPTED |   | RIM-4 | 2025-01-01 14:27 | 2025-01-01 14:53 | 2025-01-01 15:39 | 2025-01-01 16:27 | 2025-01-01 17:26 | COMPLETED |   |
| 25-10419 | 2025-01-01 14:42 | 01/01/2025 08:42 | IFT | CUM | ACCEPTED |   | RIM-8 | 2025-01-01 14:52 | 2025-01-01 15:21 | 2025-01-01 16:13 | 2025-01-01 16:59 | 2025-01-01 18:17 | COMPLETED |   |
| 25-10420 | 2025-01-02 00:46 | 01/01/2025 18:46 | IFT | LAW | DECLINED | 03 |   |   |   |   |   |   |   |   |
| 25-10421 | 2025-01-02 02:57 | 01/01/2025 20:57 | IFT | OVE | ACCEPTED |   | RIM-4 | 2025-01-02 03:05 | 2025-01-02 03:40 | 2025-01-02 04:21 | 2025-01-02 05:19 | 2025-01-02 06:31 | COMPLETED |   |
| 25-10422 | 2025-01-02 05:14 | 01/01/2025 23:14 | IFT | BAR | ACCEPTED |   | RIM-9 | 2025-01-02 05:24 | 2025-01-02 05:51 | 2025-01-02 06:25 | 2025-01-02 06:59 | 2025-01-02 07:57 | COMPLETED |   |
| 25-10423 | 2025-01-02 05:58 | 01/01/2025 23:58 | SCN | GIB | ACCEPTED |   | RIM-6 | 2025-01-02 06:11 | 2025-01-02 06:26 | 2025-01-02 06:48 | 2025-01-02 07:16 | 2025-01-02 07:59 | COMPLETED |   |
| 25-10424 | 2025-01-02 07:37 | 01/02/2025 01:37 | SCN | SMI | ACCEPTED |   | RIM-4 | 2025-01-02 07:46 | 2025-01-02 08:00 | 2025-01-02 08:16 | 2025-01-02 08:37 | 2025-01-02 09:16 | COMPLETED |   |
| 25-10425 | 2025-01-02 07:45 | 01/02/2025 01:45 | IFT | FRA | ACCEPTED |   | RIM-5 | 2025-01-02 07:56 | 2025-01-02 08:11 | 2025-01-02 08:32 | 2025-01-02 08:51 | 2025-01-02 09:24 | COMPLETED |   |
| 25-10426 | 2025-01-02 15:06 | 01/02/2025 09:06 | IFT | SIM | ACCEPTED |   | RIM-9 | 2025-01-02 15:16 | 2025-01-02 15:50 | 2025-01-02 16:41 | 2025-01-02 17:27 | 2025-01-02 18:47 | COMPLETED |   |
| 25-10427 | 2025-01-02 15:37 | 01/02/2025 09:37 | IFT | DAV | ACCEPTED |   | RIM-7 | 2025-01-02 15:44 | 2025-01-02 16:19 | 2025-01-02 17:04 | 2025-01-02 17:55 | 2025-01-02 19:06 | COMPLETED |   |
| 25-10428 | 2025-01-02 21:04 | 01/02/2025 15:04 | SCN | WAR | ACCEPTED |   | RIM-5 | 2025-01-02 21:16 | 2025-01-02 21:33 | 2025-01-02 21:57 | 2025-01-02 22:19 | 2025-01-02 23:03 | COMPLETED |   |
| 25-10429 | 2025-01-02 21:27 | 01/02/2025 15:27 | SCN | JAC | ACCEPTED |   | RIM-4 | 2025-01-02 21:37 | 2025-01-02 21:49 | 2025-01-02 22:02 | 2025-01-02 22:16 | 2025-01-02 22:45 | COMPLETED |   |
| 25-10430 | 2025-01-02 23:34 | 01/02/2025 17:34 | IFT | CUM | ACCEPTED |   | RIM-8 | 2025-01-02 23:45 | 2025-01-03 00:10 | 2025-01-03 00:47 | 2025-01-03 01:22 | 2025-01-03 02:12 | COMPLETED |   |
| 25-10431 | 2025-01-03 00:30 | 01/02/2025 18:30 | IFT | LIN | DECLINED | 04 |   |   |   |   |   |   |   |   |
| 25-10432 | 2025-01-03 05:06 | 01/02/2025 23:06 | SCN | SUM | DECLINED | 04 |   |   |   |   |   |   |   |   |
| 25-10433 | 2025-01-03 08:09 | 01/03/2025 02:09 | SCN | SUM | ACCEPTED |   | RIM-1 | 2025-01-03 08:20 | 2025-01-03 08:38 | 2025-01-03 08:55 | 2025-01-03 09:23 | 2025-01-03 10:05 | COMPLETED | 25-10432 |
| 25-10434 | 2025-01-03 08:21 | 01/03/2025 02:21 | SCN | HAR | DECLINED | 04 |   |   |   |   |   |   |   |   |
| 25-10435 | 2025-01-03 17:05 | 01/03/2025 11:05 | IFT | RUT | ACCEPTED |   | RIM-1 | 2025-01-03 17:14 | 2025-01-03 17:44 | 2025-01-03 18:16 | 2025-01-03 19:01 | 2025-01-03 20:00 | COMPLETED |   |
| 25-10436 | 2025-01-03 18:20 | 01/03/2025 12:20 | IFT | DAV | DECLINED | 01 |   |   |   |   |   |   |   |   |
| 25-10437 | 2025-01-03 18:58 | 01/03/2025 12:58 | SCN | FRA | DECLINED | 04 |   |   |   |   |   |   |   |   |
| 25-10438 | 2025-01-03 18:59 | 01/03/2025 12:59 | IFT | MRS | ACCEPTED |   | RIM-3 | 2025-01-03 19:06 | 2025-01-03 19:30 | 2025-01-03 19:52 | 2025-01-03 20:27 | 2025-01-03 21:10 | COMPLETED |   |
| 25-10439 | 2025-01-03 19:04 | 01/03/2025 13:04 | IFT | BED | ACCEPTED |   | RIM-5 | 2025-01-03 19:16 | 2025-01-03 19:37 | 2025-01-03 20:07 | 2025-01-03 20:41 | 2025-01-03 21:27 | COMPLETED |   |
| 25-10440 | 2025-01-03 22:05 | 01/03/2025 16:05 | IFT | GIB | ACCEPTED |   | RIM-6 | 2025-01-03 22:19 | 2025-01-03 22:33 | 2025-01-03 22:56 | 2025-01-03 23:23 | 2025-01-04 00:00 | COMPLETED |   |
| 25-10441 | 2025-01-03 22:55 | 01/03/2025 16:55 | IFT | CAR | ACCEPTED |   | RIM-7 | 2025-01-03 23:03 | 2025-01-03 23:33 | 2025-01-04 00:30 | 2025-01-04 01:22 | 2025-01-04 02:35 | COMPLETED |   |
| 25-10442 | 2025-01-04 00:36 | 01/03/2025 18:36 | IFT | MTG | ACCEPTED |   | RIM-2 | 2025-01-04 00:50 | 2025-01-04 01:13 | 2025-01-04 01:48 | 2025-01-04 02:27 | 2025-01-04 03:18 | COMPLETED |   |
| 25-10443 | 2025-01-04 01:25 | 01/03/2025 19:25 | IFT | WAR | ACCEPTED |   | RIM-5 | 2025-01-04 01:32 | 2025-01-04 02:13 | 2025-01-04 02:54 | 2025-01-04 03:50 | 2025-01-04 05:03 | COMPLETED |   |
| 25-10444 | 2025-01-04 04:16 | 01/03/2025 22:16 | IFT | PUT | ACCEPTED |   | RIM-4 | 2025-01-04 04:30 | 2025-01-04 04:46 | 2025-01-04 05:19 | 2025-01-04 05:44 | 2025-01-04 06:28 | COMPLETED |   |
| 25-10445 | 2025-01-04 06:04 | 01/04/2025 00:04 | IFT | RUT | ACCEPTED |   | RIM-5 | 2025-01-04 06:14 | 2025-01-04 06:38 | 2025-01-04 07:16 | 2025-01-04 07:50 | 2025-01-04 08:42 | COMPLETED |   |
| 25-10446 | 2025-01-04 09:43 | 01/04/2025 03:43 | SCN | MAD | CXL-REQUESTER |   |   |   |   |   |   |   |   |   |
| 25-10447 | 2025-01-04 11:51 | 01/04/2025 05:51 | SCN | WAY | ACCEPTED |   | RIM-3 | 2025-01-04 12:00 | 2025-01-04 12:16 | 2025-01-04 12:36 | 2025-01-04 13:02 | 2025-01-04 13:41 | COMPLETED |   |
| 25-10448 | 2025-01-04 12:09 | 01/04/2025 06:09 | SCN | WHI | ACCEPTED |   | RIM-8 | 2025-01-04 12:22 | 2025-01-04 12:44 | 2025-01-04 13:01 | 2025-01-04 13:30 | 2025-01-04 14:17 | COMPLETED |   |
| 25-10449 | 2025-01-04 17:02 | 01/04/2025 11:02 | IFT | HAR | ACCEPTED |   | RIM-6 | 2025-01-04 17:14 | 2025-01-04 17:44 | 2025-01-04 18:21 | 2025-01-04 19:02 | 2025-01-04 20:05 | COMPLETED |   |
| 25-10450 | 2025-01-04 17:27 | 01/04/2025 11:27 | SCN | WHI | ACCEPTED |   | RIM-8 | 2025-01-04 17:35 | 2025-01-04 17:54 | 2025-01-04 18:18 | 2025-01-04 18:49 | 2025-01-04 19:42 | COMPLETED |   |
| 25-10451 | 2025-01-04 19:22 | 01/04/2025 13:22 | SCN | CAR | ACCEPTED |   | RIM-7 | 2025-01-04 19:36 | 2025-01-04 19:57 | 2025-01-04 20:14 | 2025-01-04 20:42 | 2025-01-04 21:30 | COMPLETED |   |
| 25-10452 | 2025-01-04 19:36 | 01/04/2025 13:36 | SCN | BLE | DECLINED | 01 |   |   |   |   |   |   |   |   |
| 25-10453 | 2025-01-04 20:11 | 01/04/2025 14:11 | SCN | PUT | ACCEPTED |   | RIM-4 | 2025-01-04 20:20 | 2025-01-04 20:39 | 2025-01-04 21:01 | 2025-01-04 21:31 | 2025-01-04 22:19 | COMPLETED |   |
| 25-10455 | 2025-01-04 23:39 | 01/04/2025 17:39 | SCN | OVE | ACCEPTED |   | RIM-4 | 2025-01-04 23:48 | 2025-01-05 00:05 | 2025-01-05 00:22 | 2025-01-05 00:45 | 2025-01-05 01:23 | COMPLETED |   |
| 25-10456 | 2025-01-05 00:22 | 01/04/2025 18:22 | SCN | MRS | ACCEPTED |   | RIM-3 | 2025-01-05 00:29 | 2025-01-05 00:49 | 2025-01-05 01:15 | 2025-01-05 01:44 | 2025-01-05 02:30 | COMPLETED |   |
| 25-10457 | 2025-01-05 00:38 | 01/04/2025 18:38 | SCN | MTG | ACCEPTED |   | RIM-7 | 2025-01-05 00:53 | 2025-01-05 01:14 | 2025-01-05 01:38 | 2025-01-05 02:07 | 2025-01-05 03:02 | COMPLETED |   |
| 25-10458 | 2025-01-05 01:55 | 01/04/2025 19:55 | SCN | SIM | ACCEPTED |   | RIM-9 | 2025-01-05 02:08 | 2025-01-05 02:22 | 2025-01-05 02:42 | 2025-01-05 03:07 | 2025-01-05 03:50 | COMPLETED |   |
| 25-10459 | 2025-01-05 01:59 | 01/04/2025 19:59 | SCN | WHI | ACCEPTED |   | RIM-8 | 2025-01-05 02:08 | 2025-01-05 02:22 | 2025-01-05 02:44 | 2025-01-05 03:05 | 2025-01-05 03:47 | COMPLETED |   |
| 25-10460 | 2025-01-05 10:11 | 01/05/2025 04:11 | IFT | LIN | ACCEPTED |   | RIM-5 | 2025-01-05 10:20 | 2025-01-05 10:47 | 2025-01-05 11:28 | 2025-01-05 12:05 | 2025-01-05 13:01 | COMPLETED |   |
| 25-10461 | 2025-01-05 14:24 | 01/05/2025 08:24 | IFT | LAW | ACCEPTED |   | RIM-3 | 2025-01-05 14:32 | 2025-01-05 15:08 | 2025-01-05 15:48 | 2025-01-05 16:30 | 2025-01-05 17:40 | COMPLETED |   |
| 25-10462 | 2025-01-05 15:16 | 01/05/2025 09:16 | IFT | MTG | ACCEPTED |   | RIM-2 | 2025-01-05 15:27 | 2025-01-05 16:09 | 2025-01-05 16:53 | 2025-01-05 17:45 | 2025-01-05 19:00 | COMPLETED |   |
| 25-10463 | 2025-01-05 20:33 | 01/05/2025 14:33 | SCN | MAD | ACCEPTED |   | RIM-6 | 2025-01-05 20:41 | 2025-01-05 21:04 | 2025-01-05 21:29 | 2025-01-05 21:55 | 2025-01-05 22:46 | COMPLETED |   |
| 25-10464 | 2025-01-06 02:06 | 01/05/2025 20:06 | IFT | WIL | ACCEPTED |   | RIM-1 | 2025-01-06 02:20 | 2025-01-06 02:45 | 2025-01-06 03:20 | 2025-01-06 04:05 | 2025-01-06 04:59 | COMPLETED |   |
| 25-10465 | 2025-01-06 05:06 | 01/05/2025 23:06 | SCN | BLE | ACCEPTED |   | RIM-8 | 2025-01-06 05:17 | 2025-01-06 05:38 | 2025-01-06 06:03 | 2025-01-06 06:32 | 2025-01-06 07:23 | COMPLETED |   |
| 25-10466 | 2025-01-06 08:31 | 01/06/2025 02:31 | SCN | OVE | ACCEPTED |   | RIM-4 | 2025-01-06 08:41 | 2025-01-06 08:59 | 2025-01-06 09:14 | 2025-01-06 09:34 | 2025-01-06 10:14 | COMPLETED |   |
| 25-10467 | 2025-01-06 09:42 | 01/06/2025 03:42 | SCN | BEN | CXL-REQUESTER |   |   |   |   |   |   |   |   |   |
| 25-10468 | 2025-01-06 10:38 | 01/06/2025 04:38 | SCN | MTG | ACCEPTED |   | RIM-7 | 2025-01-06 10:53 | 2025-01-06 11:17 | 2025-01-06 11:39 | 2025-01-06 12:05 | 2025-01-06 12:57 | COMPLETED |   |
| 25-10469 | 2025-01-06 13:41 | 01/06/2025 07:41 | SCN | LAW | ACCEPTED |   | RIM-3 | 2025-01-06 13:49 | 2025-01-06 14:07 | 2025-01-06 14:23 | 2025-01-06 14:48 | 2025-01-06 15:29 | COMPLETED |   |
| 25-10470 | 2025-01-06 14:21 | 01/06/2025 08:21 | IFT | LEW | ACCEPTED |   | RIM-7 | 2025-01-06 14:30 | 2025-01-06 14:51 | 2025-01-06 15:21 | 2025-01-06 15:58 | 2025-01-06 16:45 | COMPLETED |   |
| 25-10471 | 2025-01-06 16:18 | 01/06/2025 10:18 | IFT | LIN | ACCEPTED |   | RIM-5 | 2025-01-06 16:33 | 2025-01-06 16:56 | 2025-01-06 17:28 | 2025-01-06 18:09 | 2025-01-06 18:58 | COMPLETED |   |
| 25-10472 | 2025-01-06 22:56 | 01/06/2025 16:56 | IFT | MAU | ACCEPTED |   | RIM-3 | 2025-01-06 23:06 | 2025-01-06 23:50 | 2025-01-07 00:44 | 2025-01-07 01:41 | 2025-01-07 03:00 | COMPLETED |   |
| 25-10473 | 2025-01-06 23:32 | 01/06/2025 17:32 | IFT | LAW | DECLINED | 01 |   |   |   |   |   |   |   |   |
| 25-10474 | 2025-01-07 00:46 | 01/06/2025 18:46 | IFT | WKY | ACCEPTED |   | RIM-9 | 2025-01-07 00:56 | 2025-01-07 01:23 | 2025-01-07 02:07 | 2025-01-07 02:54 | 2025-01-07 03:55 | COMPLETED |   |
| 25-10475 | 2025-01-07 01:15 | 01/06/2025 19:15 | IFT | WAY | DECLINED | 01 |   |   |   |   |   |   |   |   |
| 25-10476 | 2025-01-07 01:23 | 01/06/2025 19:23 | IFT | CUM | DECLINED | 04 |   |   |   |   |   |   |   |   |

… (4,242 more rows in the original file)

## CC-204\_request\_intake\_SOP.docx

[Open the file](inputs/CC-204_request_intake_SOP.docx) · Word document, 38 KB

#### CC-204 Request Intake and Aircraft Assignment

Highland Rim LifeFlight Services \| Communications Center \| Revision 11, effective December 16, 2024  
Owner: Vincent Fisher, Communications Center Manager Approved: Bernice Bergstrom, Director of Flight Operations

##### 1. Purpose

This procedure covers rotor-wing requests from the time a hospital, EMS agency or fire department calls until a base accepts or the request is declined. Ground and fixed-wing requests are handled under CC-210 and CC-215.

##### 2. Definitions

- Request: one call for transport of one patient. SCN is a scene response. IFT is a transfer between hospitals.

- First due and second due: the bases listed for the zone on the run card (Attachment 1). No third base is tried.

- Committed: a base is committed from the minute a request is accepted until its aircraft reports available.

- Missed patient: a patient whose request no base accepted. When the sender calls back about the same patient, the specialist links the new request to the earlier one. Linked requests are one patient, and the patient is not missed if any of them is accepted. Requests the sender cancels before assignment are not missed.

- Completed flight: an accepted request in which the patient is delivered. Flights aborted after acceptance are closed with an ABORT result.

##### 3. Assignment

Work the first-due base through the checks below in order. Stop at the first check that fails.

1.  Aircraft committed. Is the base already on a request?

2.  Aircraft in service. Is there an airworthy aircraft at the base?

3.  Crew. Is there a pilot (PIC), a flight nurse (FRN) and a second clinician (FP), all inside duty limits?

4.  Weather. Read the base weather status. If RED, do not call the pilot. If GREEN or YELLOW, page the pilot for a go or no-go. The pilot's answer is final and is not discussed.

If every check passes, assign the base. If not, work the second-due base, where there is one, through the same checks. If that base cannot go either, decline the request and offer the caller the mutual-aid list.

##### 4. Base weather status

The on-duty pilot sets the status for the base area and updates it whenever it changes.

| Status | Meaning                                                                         |
|--------|---------------------------------------------------------------------------------|
| GREEN  | Above company minima, none forecast below for the length of a normal mission.   |
| YELLOW | At or near company minima, or forecast to be. Pilot decides request by request. |
| RED    | Below company minima, icing or convective activity. No departures.              |

Current status for every base is shown live on the requester portal, which is open to all sending hospitals and EMS agencies. Aircraft and crew status are not shown.

##### 5. Decline codes

Enter one code per declined request: the check that stopped the first-due base. The second-due base's reason is not coded.

| Code | Check                                |
|------|--------------------------------------|
| 01   | Aircraft committed                   |
| 02   | Aircraft out of service              |
| 03   | Crew                                 |
| 04   | Weather (RED status, or pilot no-go) |

##### 6. Status logs

Maintenance Control, Crew Resources and the on-duty pilots keep the aircraft, crew and weather logs. CAD reads each log at the minute a request is received. Log times are Zulu.

- Aircraft out-of-service log: periods when a base had no airworthy aircraft, including periods when both spares were in use elsewhere.

- Crew gap log: periods when a base was missing a required crew position. Gaps for different positions may overlap.

##### 7. Revision history

Rev 11, 12/16/2024: added Morgan County to RIM-8; removed third-due column.

Rev 10, 03/04/2024: requester portal opened to EMS agencies.

Rev 9, 08/21/2023: code 05 (Other) retired.

## CY2025\_availability\_scorecard.pdf

[Open the file](inputs/CY2025_availability_scorecard.pdf) · PDF, 80 KB

```
--- page 1 of 2 ---
Highland Rim LifeFlight Services
CY2025 Availability Scorecard  |  Rotor-wing program  |  Issued January 26, 2026 by Finance & Performance (M.
Johnston)
Nine helicopter bases. The program is part of a 1,160-employee critical care transport service; ground units are reported separately.
By base
Base
Location
Requests
Declined
Accepted
Completed
Committed
(1)
Aircraft in
service (2)
PIC shift
fill (3)
Flyable
weather (4)
RIM-1
Smyrna TN
581
98
465
426
13.3%
99.1%
97.8%
87.9%
RIM-2
Clarksville TN
367
73
271
251
7.7%
98.0%
98.4%
86.9%
RIM-3
Columbia TN
471
110
347
316
9.6%
97.8%
95.9%
88.0%
RIM-4
Cookeville TN
512
183
327
293
8.9%
86.3%
98.1%
82.9%
RIM-5
Tullahoma TN
534
115
378
352
10.5%
97.8%
97.7%
86.7%
RIM-6
Jackson TN
535
201
301
284
8.5%
98.8%
87.9%
88.1%
RIM-7
Dickson TN
418
78
349
330
9.7%
99.0%
98.4%
87.0%
RIM-8
Crossville TN
429
121
292
268
8.2%
98.2%
95.1%
76.4%
RIM-9
Bowling Green KY
454
96
327
301
9.2%
99.1%
97.3%
86.7%
System
4301
1075
3057
2821
9.5%
97.1%
96.3%
85.6%
Requests and declines are shown against the first-due base; accepted and completed against the base that flew. System percentages are the
simple average of nine bases.
Declined requests
Declines are counts of requests as received, before call-backs on the same patient are linked.

--- page 2 of 2 ---
How the percentages are calculated
(1) Committed (Communications). Hours from acceptance of a request to the aircraft reporting available again, divided
by calendar hours.
(2) Aircraft in service (Maintenance). One minus unscheduled out-of-service hours without a spare, divided by
calendar hours. Scheduled inspection time is planned work and is not charged against this measure.
(3) PIC shift fill (Crew Resources). Pilot shifts with a named pilot at shift start, divided by 730 shifts. Pilots who reach a
limit part way through a shift, and medical crew gaps, are tracked in the gap log but not in this figure.
(4) Flyable weather (Flight Operations). Calendar hours with base status GREEN or YELLOW, divided by calendar
hours.
By quarter
Quarter
Requests
Cancelled before
assignment
Declined
Accepted
Aborted after
acceptance
Completed
Q1
963
39
319
605
54
551
Q2
1060
35
243
782
61
721
Q3
1172
51
258
863
58
805
Q4
1106
44
255
807
63
744
CY2025
4301
169
1075
3057
236
2821
```

## FW\_decline\_report\_thread.eml

[Open the file](inputs/FW_decline_report_thread.eml) · email, 2 KB

```
From: Keisha Lawson <keisha.lawson@highlandrimlifeflight.org>
To: Brandon Riley <brandon.riley@highlandrimlifeflight.org>
Date: Tue, 10 Feb 2026 08:12:44 -0600
Subject: FW: Re: Decline report - what is it telling me?

Brandon, for background. This is the thread that started it.

Keisha


-----Original Message-----
From: Stephen Mejia
Sent: Monday, February 9, 2026 5:40 PM
To: Carlos Ivanova; Sophia Harrison; Vincent Fisher; Bernice Bergstrom
Cc: Keisha Lawson; Margaret Johnston
Subject: Re: Decline report - what is it telling me?

Thanks, all. Useful, but I now have four answers and they don't share a
denominator. If I fix aircraft AND crew, do I get both slices of the pie back?
More? Less? And Margaret's scorecard has aircraft in service at about 97
percent, which doesn't look like our biggest problem to me.

Keisha, can your group take this apart properly before the retreat?

Stephen


From: Bernice Bergstrom
Sent: Monday, February 9, 2026 3:18 PM

Weather is weather. 2025 was an ordinary year for it as far as my pilots are
concerned. Flyable hours are on the scorecard.

Bernice


From: Sophia Harrison
Sent: Monday, February 9, 2026 1:55 PM

Crew is code 03 and it's the smallest slice, 171 of them. We did lose the
second pilot line at Jackson in March and it is still vacant. Two candidates
in process, nobody signed. Crossville has been one short since August too.

Sophia


From: Carlos Ivanova
Sent: Monday, February 9, 2026 11:26 AM

Stephen, code 02 is the biggest single reason we turn people down, 329 last
year. I have said for two budgets that two spares across nine bases isn't
enough. With a third one I think we'd get most of those 329 back.

My leads set their own inspection starts with the base pilots and they do a
good job of it.

Carlos


From: Stephen Mejia
Sent: Monday, February 9, 2026 9:02 AM

Morning. I'm looking at the 2025 decline report. 1,075 declines. Before we go
into budget, can each of you tell me what your piece of that is really costing
us in flights?

Stephen
```

## aircraft\_oos\_log\_CY2025.xlsx

[Open the file](inputs/aircraft_oos_log_CY2025.xlsx) · Excel workbook, 20 KB

**Sheet: OOS CY2025**

| Highland Rim LifeFlight Services - Aircraft out of service with no spare at base |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: maintenance tracking export 01/22/2026. One row per period a base had no airworthy aircraft. Periods covered by a spare are not listed. Times Zulu. |   |   |   |   |   |   |
| WO No | Base | Assigned tail | Class | Out of service (Z) | Returned (Z) | Work / remarks |
| WO-50212 | RIM-6 | N418RL | UNSCHED | 2025-01-02 12:38 | 2025-01-02 18:56 | MGB chip light - flush, ground run |
| WO-50217 | RIM-7 | N420RL | UNSCHED | 2025-01-03 04:53 | 2025-01-03 19:39 | AFCS actuator R&amp;R |
| WO-50218 | RIM-1 | N411RL | UNSCHED | 2025-01-04 05:39 | 2025-01-04 07:15 | Starter-generator R&amp;R |
| WO-50222 | RIM-2 | N412RL | SCHED | 2025-01-04 09:54 | 2025-01-05 04:15 | Skid gear periodic |
| WO-50226 | RIM-2 | N412RL | SCHED | 2025-01-07 10:51 | 2025-01-08 20:06 | Avionics database + pitot-static - moved up, wx |
| WO-50229 | RIM-7 | N420RL | SCHED | 2025-01-07 22:59 | 2025-01-08 17:35 | NVG lighting + searchlight |
| WO-50231 | RIM-6 | N418RL | SCHED | 2025-01-07 22:59 | 2025-01-08 19:08 | Engine 2 periodic |
| WO-50234 | RIM-5 | N417RL | UNSCHED | 2025-01-09 00:40 | 2025-01-09 06:16 | HTAWS fail, unit exchange |
| WO-50237 | RIM-4 | N415RL | SCHED | 2025-01-09 10:27 | 2025-01-10 21:11 | NVG lighting + searchlight |
| WO-50241 | RIM-1 | N411RL | SCHED | 2025-01-10 05:24 | 2025-01-10 16:32 | Litter mount + O2 system insp |
| WO-50242 | RIM-5 | N417RL | SCHED | 2025-01-10 05:59 | 2025-01-11 11:39 | Engine 2 periodic |
| WO-50247 | RIM-7 | N420RL | SCHED | 2025-01-10 06:53 | 2025-01-11 20:51 | MGB oil/filter, chip plug ck |
| WO-50250 | RIM-3 | N414RL | SCHED | 2025-01-10 08:07 | 2025-01-10 19:17 | Airframe periodic insp |
| WO-50253 | RIM-8 | N421RL | SCHED | 2025-01-11 05:52 | 2025-01-11 20:09 | Airframe periodic insp |
| WO-50255 | RIM-3 | N414RL | SCHED | 2025-01-11 08:14 | 2025-01-11 20:29 | Engine 1 borescope + oil |
| WO-50258 | RIM-4 | N415RL | SCHED | 2025-01-12 04:11 | 2025-01-12 18:41 | Main rotor track &amp; balance |
| WO-50262 | RIM-7 | N420RL | UNSCHED | 2025-01-17 15:01 | 2025-01-17 20:43 | Door latch, crew door |
| WO-50265 | RIM-8 | N421RL | SCHED | 2025-01-18 01:07 | 2025-01-20 21:22 | Litter mount + O2 system insp |
| WO-50268 | RIM-5 | N417RL | SCHED | 2025-01-18 04:26 | 2025-01-20 21:41 | Main rotor track &amp; balance |
| WO-50271 | RIM-9 | N423RL | SCHED | 2025-01-18 05:38 | 2025-01-20 00:40 | 800-hr airframe, ph 2 - moved up, wx |
| WO-50273 | RIM-3 | N414RL | SCHED | 2025-01-18 09:45 | 2025-01-20 06:06 | 100-hr / servicing |
| WO-50277 | RIM-1 | N411RL | SCHED | 2025-01-18 11:11 | 2025-01-20 06:25 | 800-hr airframe, ph 2 |
| WO-50278 | RIM-4 | N415RL | SCHED | 2025-01-18 23:42 | 2025-01-19 17:08 | 100-hr / servicing |
| WO-50283 | RIM-7 | N420RL | SCHED | 2025-01-20 06:17 | 2025-01-22 04:24 | NVG lighting + searchlight (early, wx) |
| WO-50285 | RIM-4 | N415RL | SCHED | 2025-01-20 07:08 | 2025-01-21 21:46 | NVG lighting + searchlight |
| WO-50287 | RIM-2 | N412RL | SCHED | 2025-01-20 21:26 | 2025-01-21 15:55 | 100-hr / servicing; pulled fwd |
| WO-50291 | RIM-1 | N411RL | SCHED | 2025-01-21 04:21 | 2025-01-21 19:44 | Airframe periodic insp; pulled fwd |
| WO-50293 | RIM-5 | N417RL | SCHED | 2025-01-21 05:46 | 2025-01-21 18:26 | Litter mount + O2 system insp |
| WO-50297 | RIM-1 | N411RL | UNSCHED | 2025-01-24 20:53 | 2025-01-25 01:54 | Eng 2 hyd leak |
| WO-50299 | RIM-6 | N418RL | UNSCHED | 2025-02-03 19:42 | 2025-02-04 04:18 | Eng 1 ITT exceedance insp |
| WO-50302 | RIM-1 | N411RL | SCHED | 2025-02-04 04:17 | 2025-02-05 19:12 | 100-hr / servicing (early, wx) |
| WO-50307 | RIM-5 | N417RL | SCHED | 2025-02-04 05:31 | 2025-02-07 02:05 | Engine 2 periodic - moved up, wx |
| WO-50310 | RIM-3 | N414RL | SCHED | 2025-02-04 06:09 | 2025-02-06 03:48 | NVG lighting + searchlight |
| WO-50311 | RIM-7 | N420RL | SCHED | 2025-02-04 06:16 | 2025-02-06 09:42 | MGB oil/filter, chip plug ck; pulled fwd |
| WO-50314 | RIM-2 | N412RL | SCHED | 2025-02-04 07:00 | 2025-02-06 14:27 | Engine 1 borescope + oil |
| WO-50318 | RIM-9 | N423RL | UNSCHED | 2025-02-05 05:33 | 2025-02-05 12:54 | MGB chip light - flush, ground run |
| WO-50320 | RIM-6 | N418RL | SCHED | 2025-02-05 07:53 | 2025-02-06 15:02 | Airframe periodic insp |
| WO-50324 | RIM-4 | N415RL | SCHED | 2025-02-05 08:04 | 2025-02-06 20:10 | 800-hr airframe, ph 2 - moved up, wx |
| WO-50328 | RIM-8 | N421RL | SCHED | 2025-02-08 01:09 | 2025-02-10 03:08 | MGB oil/filter, chip plug ck |
| WO-50331 | RIM-7 | N420RL | SCHED | 2025-02-08 08:27 | 2025-02-11 03:15 | Avionics database + pitot-static |
| WO-50334 | RIM-6 | N418RL | SCHED | 2025-02-08 10:07 | 2025-02-10 21:11 | AD compliance - T/R pitch links |
| WO-50337 | RIM-2 | N412RL | SCHED | 2025-02-08 11:46 | 2025-02-10 09:23 | Airframe periodic insp |
| WO-50338 | RIM-9 | N423RL | SCHED | 2025-02-09 04:19 | 2025-02-09 21:54 | Engine 2 periodic |
| WO-50342 | RIM-3 | N414RL | UNSCHED | 2025-02-09 09:30 | 2025-02-09 14:47 | MGB chip light - flush, ground run |
| WO-50345 | RIM-3 | N414RL | SCHED | 2025-02-10 11:56 | 2025-02-11 09:05 | MGB oil/filter, chip plug ck (early, wx) |
| WO-50349 | RIM-6 | N418RL | SCHED | 2025-02-11 08:21 | 2025-02-12 04:04 | Main rotor track &amp; balance |
| WO-50351 | RIM-3 | N414RL | SCHED | 2025-02-14 08:13 | 2025-02-16 01:34 | 800-hr airframe, ph 2 |
| WO-50354 | RIM-7 | N420RL | SCHED | 2025-02-14 20:23 | 2025-02-17 01:53 | Skid gear periodic; pulled fwd |
| WO-50356 | RIM-9 | N423RL | SCHED | 2025-02-14 22:30 | 2025-02-15 17:13 | AD compliance - T/R pitch links |
| WO-50360 | RIM-8 | N421RL | SCHED | 2025-02-15 00:29 | 2025-02-16 13:05 | 100-hr / servicing |
| WO-50364 | RIM-1 | N411RL | SCHED | 2025-02-15 03:56 | 2025-02-16 01:37 | Airframe periodic insp |
| WO-50366 | RIM-6 | N418RL | SCHED | 2025-02-15 06:51 | 2025-02-16 19:21 | Litter mount + O2 system insp |
| WO-50368 | RIM-8 | N421RL | SCHED | 2025-02-15 07:38 | 2025-02-15 16:09 | Litter mount + O2 system insp |
| WO-50371 | RIM-8 | N421RL | UNSCHED | 2025-02-16 06:10 | 2025-02-16 08:30 | AFCS actuator R&amp;R; part ovnt |
| WO-50376 | RIM-9 | N423RL | SCHED | 2025-02-16 07:46 | 2025-02-17 08:43 | Litter mount + O2 system insp |
| WO-50378 | RIM-2 | N412RL | SCHED | 2025-02-16 09:36 | 2025-02-17 02:53 | 800-hr airframe, ph 2 |
| WO-50380 | RIM-3 | N414RL | SCHED | 2025-02-17 05:33 | 2025-02-17 15:21 | Avionics database + pitot-static |

… (301 more rows in the original file)

## base\_weather\_status\_CY2025.csv

[Open the file](inputs/base_weather_status_CY2025.csv) · CSV table, 298 KB

| BASE | STATUS | EFFECTIVE\_Z | BASIS | SET\_BY |
|---|---|---|---|---|
| RIM-1 | GREEN | 2025-01-01 06:00 |   | MK |
| RIM-2 | GREEN | 2025-01-01 06:00 |   | AS |
| RIM-3 | GREEN | 2025-01-01 06:00 |   | AS |
| RIM-4 | GREEN | 2025-01-01 06:00 |   | MK |
| RIM-5 | GREEN | 2025-01-01 06:00 |   | RDH |
| RIM-6 | GREEN | 2025-01-01 06:00 |   | AS |
| RIM-7 | GREEN | 2025-01-01 06:00 |   | AS |
| RIM-8 | GREEN | 2025-01-01 06:00 |   | RDH |
| RIM-9 | GREEN | 2025-01-01 06:00 |   | PL |
| RIM-8 | YELLOW | 2025-01-01 06:54 | CIG | JT |
| RIM-4 | YELLOW | 2025-01-01 07:02 | CIG/VIS | RDH |
| RIM-5 | YELLOW | 2025-01-01 07:09 | CIG/VIS | CWB |
| RIM-3 | YELLOW | 2025-01-01 07:42 | BR/FG | MK |
| RIM-9 | YELLOW | 2025-01-01 08:13 | ICE | TN |
| RIM-8 | RED | 2025-01-01 09:04 | CIG/VIS | MK |
| RIM-3 | GREEN | 2025-01-01 09:57 |   | TN |
| RIM-9 | GREEN | 2025-01-01 10:16 |   | PL |
| RIM-4 | GREEN | 2025-01-01 10:48 |   | RDH |
| RIM-8 | YELLOW | 2025-01-01 10:49 | CIG/VIS | TN |
| RIM-5 | GREEN | 2025-01-01 10:54 |   | AS |
| RIM-8 | RED | 2025-01-01 15:01 | ICE | MK |
| RIM-4 | YELLOW | 2025-01-01 15:04 | VIS | TN |
| RIM-8 | YELLOW | 2025-01-01 15:55 | CIG/VIS | JT |
| RIM-4 | GREEN | 2025-01-01 16:03 |   | CWB |
| RIM-4 | YELLOW | 2025-01-01 17:07 | CIG | CWB |
| RIM-8 | GREEN | 2025-01-01 17:52 |   | JT |
| RIM-4 | GREEN | 2025-01-01 18:05 |   | JT |
| RIM-8 | RED | 2025-01-02 05:42 | CIG | MK |
| RIM-4 | YELLOW | 2025-01-02 06:19 | CIG/VIS | AS |
| RIM-8 | GREEN | 2025-01-02 06:46 |   | PL |
| RIM-4 | GREEN | 2025-01-02 07:13 |   | CWB |
| RIM-4 | YELLOW | 2025-01-02 10:49 | VIS | PL |
| RIM-8 | YELLOW | 2025-01-02 11:10 | BR/FG | RDH |
| RIM-4 | GREEN | 2025-01-02 11:53 |   | AS |
| RIM-4 | YELLOW | 2025-01-02 13:57 | CIG/VIS | JT |
| RIM-8 | GREEN | 2025-01-02 14:43 |   | AS |
| RIM-2 | YELLOW | 2025-01-02 14:45 | CIG | TN |
| RIM-6 | YELLOW | 2025-01-02 14:53 | CIG | TN |
| RIM-4 | GREEN | 2025-01-02 15:14 |   | RDH |
| RIM-6 | GREEN | 2025-01-02 15:58 |   | MK |
| RIM-2 | GREEN | 2025-01-02 17:12 |   | RDH |
| RIM-6 | YELLOW | 2025-01-02 17:44 | CIG | AS |
| RIM-2 | YELLOW | 2025-01-02 17:54 | TS | TN |
| RIM-6 | GREEN | 2025-01-02 18:40 |   | PL |
| RIM-2 | GREEN | 2025-01-02 19:14 |   | MK |
| RIM-1 | YELLOW | 2025-01-02 22:45 | TS | RDH |
| RIM-9 | YELLOW | 2025-01-02 22:48 | ICE | MK |
| RIM-5 | YELLOW | 2025-01-02 23:11 | ICE | JT |
| RIM-3 | YELLOW | 2025-01-02 23:54 | ICE | JT |
| RIM-6 | YELLOW | 2025-01-03 00:53 | TS | MK |
| RIM-8 | YELLOW | 2025-01-03 01:08 | BR/FG | TN |
| RIM-2 | YELLOW | 2025-01-03 01:55 | TS | TN |
| RIM-8 | RED | 2025-01-03 02:11 | CIG | TN |
| RIM-2 | GREEN | 2025-01-03 02:50 |   | CWB |
| RIM-8 | YELLOW | 2025-01-03 02:55 | BR/FG | AS |
| RIM-5 | RED | 2025-01-03 03:47 | ICE | RDH |
| RIM-2 | YELLOW | 2025-01-03 03:52 | CIG/VIS | AS |
| RIM-3 | RED | 2025-01-03 03:59 | CIG/VIS | JT |
| RIM-1 | RED | 2025-01-03 04:09 | CIG/VIS | MK |

… (8,339 more rows in the original file)

## crew\_gap\_log\_CY2025.csv

[Open the file](inputs/crew_gap_log_CY2025.csv) · CSV table, 40 KB

| GAP\_ID | BASE | POSITION | REASON | START\_Z | END\_Z | NOTE |
|---|---|---|---|---|---|---|
| CG-0001 | RIM-3 | FP | SICK - NO RELIEF | 2025-01-01 13:00 | 2025-01-02 01:00 |   |
| CG-0002 | RIM-7 | PIC | OPEN SHIFT | 2025-01-02 01:00 | 2025-01-02 13:00 |   |
| CG-0003 | RIM-1 | PIC | OPEN SHIFT | 2025-01-02 13:00 | 2025-01-03 01:00 | no relief avail |
| CG-0004 | RIM-3 | PIC | OPEN SHIFT | 2025-01-03 01:00 | 2025-01-03 13:00 | relief declined |
| CG-0005 | RIM-7 | FRN | SICK - NO RELIEF | 2025-01-03 13:00 | 2025-01-03 16:40 |   |
| CG-0006 | RIM-2 | PIC | DUTY/FLT TIME LIMIT | 2025-01-05 19:04 | 2025-01-06 01:00 |   |
| CG-0007 | RIM-1 | FRN | OPEN SHIFT | 2025-01-07 13:00 | 2025-01-07 18:26 |   |
| CG-0008 | RIM-5 | PIC | DUTY/FLT TIME LIMIT | 2025-01-08 04:26 | 2025-01-08 13:00 |   |
| CG-0009 | RIM-1 | PIC | DUTY/FLT TIME LIMIT | 2025-01-09 00:02 | 2025-01-09 01:00 |   |
| CG-0010 | RIM-2 | PIC | OPEN SHIFT | 2025-01-09 01:00 | 2025-01-09 13:00 | no relief avail |
| CG-0011 | RIM-4 | PIC | DUTY/FLT TIME LIMIT | 2025-01-09 05:05 | 2025-01-09 13:00 |   |
| CG-0012 | RIM-3 | PIC | OPEN SHIFT | 2025-01-09 13:00 | 2025-01-10 01:00 | OT offered, no takers |
| CG-0013 | RIM-5 | PIC | DUTY/FLT TIME LIMIT | 2025-01-09 20:47 | 2025-01-10 01:00 |   |
| CG-0014 | RIM-2 | FRN | SICK - NO RELIEF | 2025-01-14 01:00 | 2025-01-14 13:00 |   |
| CG-0015 | RIM-3 | PIC | DUTY/FLT TIME LIMIT | 2025-01-14 23:50 | 2025-01-15 01:00 |   |
| CG-0016 | RIM-1 | PIC | DUTY/FLT TIME LIMIT | 2025-01-15 23:09 | 2025-01-16 01:00 |   |
| CG-0017 | RIM-1 | PIC | DUTY/FLT TIME LIMIT | 2025-01-16 11:55 | 2025-01-16 13:00 |   |
| CG-0018 | RIM-4 | PIC | OPEN SHIFT | 2025-01-16 13:00 | 2025-01-17 01:00 | OT offered, no takers |
| CG-0019 | RIM-7 | FRN | SICK - NO RELIEF | 2025-01-16 13:00 | 2025-01-17 01:00 |   |
| CG-0020 | RIM-2 | PIC | DUTY/FLT TIME LIMIT | 2025-01-17 20:55 | 2025-01-18 01:00 |   |
| CG-0021 | RIM-3 | PIC | OPEN SHIFT | 2025-01-20 01:00 | 2025-01-20 13:00 |   |
| CG-0022 | RIM-3 | PIC | OPEN SHIFT | 2025-01-20 13:00 | 2025-01-21 01:00 |   |
| CG-0023 | RIM-9 | FP | SICK - NO RELIEF | 2025-01-20 13:00 | 2025-01-21 01:00 |   |
| CG-0024 | RIM-2 | PIC | OPEN SHIFT | 2025-01-21 01:00 | 2025-01-21 13:00 | relief declined |
| CG-0025 | RIM-8 | FRN | OPEN SHIFT | 2025-01-21 01:00 | 2025-01-21 13:00 |   |
| CG-0026 | RIM-1 | PIC | OPEN SHIFT | 2025-01-21 13:00 | 2025-01-22 01:00 |   |
| CG-0027 | RIM-1 | PIC | DUTY/FLT TIME LIMIT | 2025-01-23 11:07 | 2025-01-23 13:00 |   |
| CG-0028 | RIM-6 | FP | OPEN SHIFT | 2025-01-24 13:00 | 2025-01-25 01:00 |   |
| CG-0029 | RIM-7 | FRN | OPEN SHIFT | 2025-01-26 01:00 | 2025-01-26 13:00 |   |
| CG-0030 | RIM-1 | PIC | DUTY/FLT TIME LIMIT | 2025-01-26 21:38 | 2025-01-27 01:00 |   |
| CG-0031 | RIM-3 | PIC | OPEN SHIFT | 2025-01-27 01:00 | 2025-01-27 13:00 | relief declined |
| CG-0032 | RIM-2 | PIC | OPEN SHIFT | 2025-01-28 13:00 | 2025-01-29 01:00 |   |
| CG-0033 | RIM-3 | FRN | LATE RELIEF | 2025-01-28 15:21 | 2025-01-29 01:00 |   |
| CG-0034 | RIM-3 | PIC | OPEN SHIFT | 2025-01-28 15:21 | 2025-01-29 01:00 |   |
| CG-0035 | RIM-7 | PIC | OPEN SHIFT | 2025-01-29 13:00 | 2025-01-30 01:00 | OT offered, no takers |
| CG-0036 | RIM-8 | PIC | DUTY/FLT TIME LIMIT | 2025-01-30 10:03 | 2025-01-30 13:00 |   |
| CG-0037 | RIM-3 | PIC | OPEN SHIFT | 2025-01-30 13:10 | 2025-01-31 01:00 | no relief avail |
| CG-0038 | RIM-9 | PIC | OPEN SHIFT | 2025-01-31 01:00 | 2025-01-31 13:00 |   |
| CG-0039 | RIM-3 | PIC | OPEN SHIFT | 2025-01-31 13:00 | 2025-02-01 01:00 |   |
| CG-0040 | RIM-7 | PIC | DUTY/FLT TIME LIMIT | 2025-01-31 19:10 | 2025-02-01 01:00 |   |
| CG-0041 | RIM-6 | PIC | OPEN SHIFT | 2025-02-01 16:09 | 2025-02-02 01:00 | no relief avail |
| CG-0042 | RIM-4 | PIC | DUTY/FLT TIME LIMIT | 2025-02-02 00:11 | 2025-02-02 01:00 |   |
| CG-0043 | RIM-5 | PIC | OPEN SHIFT | 2025-02-02 13:00 | 2025-02-03 01:00 | no relief avail |
| CG-0044 | RIM-3 | PIC | OPEN SHIFT | 2025-02-03 13:00 | 2025-02-04 01:00 |   |
| CG-0045 | RIM-9 | PIC | OPEN SHIFT | 2025-02-03 13:00 | 2025-02-04 01:00 | no relief avail |
| CG-0046 | RIM-8 | FP | SICK - NO RELIEF | 2025-02-04 01:00 | 2025-02-04 05:26 |   |
| CG-0047 | RIM-3 | PIC | OPEN SHIFT | 2025-02-04 01:00 | 2025-02-04 13:00 |   |
| CG-0048 | RIM-3 | FP | LATE RELIEF | 2025-02-05 01:00 | 2025-02-05 07:23 |   |
| CG-0049 | RIM-8 | PIC | DUTY/FLT TIME LIMIT | 2025-02-05 06:04 | 2025-02-05 13:00 |   |
| CG-0050 | RIM-5 | PIC | OPEN SHIFT | 2025-02-06 01:00 | 2025-02-06 13:00 | OT offered, no takers |
| CG-0051 | RIM-5 | PIC | DUTY/FLT TIME LIMIT | 2025-02-08 23:21 | 2025-02-09 01:00 |   |
| CG-0052 | RIM-5 | PIC | DUTY/FLT TIME LIMIT | 2025-02-10 16:58 | 2025-02-11 01:00 |   |
| CG-0053 | RIM-5 | PIC | DUTY/FLT TIME LIMIT | 2025-02-11 06:09 | 2025-02-11 13:00 |   |
| CG-0054 | RIM-2 | PIC | DUTY/FLT TIME LIMIT | 2025-02-12 22:31 | 2025-02-13 01:00 |   |
| CG-0055 | RIM-2 | PIC | DUTY/FLT TIME LIMIT | 2025-02-13 12:04 | 2025-02-13 13:00 |   |
| CG-0056 | RIM-9 | PIC | DUTY/FLT TIME LIMIT | 2025-02-13 21:52 | 2025-02-14 01:00 |   |
| CG-0057 | RIM-3 | PIC | OPEN SHIFT | 2025-02-16 13:00 | 2025-02-17 01:00 | no relief avail |
| CG-0058 | RIM-5 | PIC | DUTY/FLT TIME LIMIT | 2025-02-16 23:55 | 2025-02-17 01:00 |   |
| CG-0059 | RIM-9 | PIC | OPEN SHIFT | 2025-02-18 01:00 | 2025-02-18 13:00 |   |

… (504 more rows in the original file)

## run\_card\_rev11.xlsx

[Open the file](inputs/run_card_rev11.xlsx) · Excel workbook, 8 KB

**Sheet: Run card**

| CC-204 Attachment 1 - Run card, rev 11 (effective 12/16/2024; no changes in CY2025) |   |   |   |   |
|---|---|---|---|---|
| Second due is blank where no other base can meet the response standard. |   |   |   |   |
| Zone | County | State | First due | Second due |
| ALN | Allen | KY | RIM-9 | RIM-1 |
| BAR | Barren | KY | RIM-9 |   |
| BED | Bedford | TN | RIM-5 | RIM-3 |
| BEN | Benton | TN | RIM-7 | RIM-6 |
| BLE | Bledsoe | TN | RIM-8 |   |
| CAR | Carroll | TN | RIM-6 | RIM-7 |
| CHE | Cheatham | TN | RIM-7 | RIM-1 |
| CHR | Christian | KY | RIM-2 |   |
| CLA | Clay | TN | RIM-4 |   |
| COF | Coffee | TN | RIM-5 | RIM-1 |
| CUM | Cumberland | TN | RIM-8 | RIM-4 |
| DAV | Davidson | TN | RIM-1 | RIM-7 |
| DEK | DeKalb | TN | RIM-4 | RIM-1 |
| DIC | Dickson | TN | RIM-7 | RIM-2 |
| FEN | Fentress | TN | RIM-8 | RIM-4 |
| FRA | Franklin | TN | RIM-5 |   |
| GIB | Gibson | TN | RIM-6 |   |
| GIL | Giles | TN | RIM-3 | RIM-5 |
| HAR | Hardin | TN | RIM-6 |   |
| HEN | Henderson | TN | RIM-6 |   |
| HIC | Hickman | TN | RIM-7 | RIM-3 |
| HOU | Houston | TN | RIM-7 | RIM-2 |
| HUM | Humphreys | TN | RIM-7 |   |
| JAC | Jackson | TN | RIM-4 |   |
| LAW | Lawrence | TN | RIM-3 |   |
| LEW | Lewis | TN | RIM-3 | RIM-7 |
| LIN | Lincoln | TN | RIM-5 |   |
| LOG | Logan | KY | RIM-9 | RIM-2 |
| MAD | Madison | TN | RIM-6 |   |
| MAU | Maury | TN | RIM-3 | RIM-1 |
| MOO | Moore | TN | RIM-5 | RIM-3 |
| MOR | Morgan | TN | RIM-8 |   |
| MRS | Marshall | TN | RIM-3 | RIM-5 |
| MTG | Montgomery | TN | RIM-2 | RIM-7 |
| OVE | Overton | TN | RIM-4 | RIM-8 |
| PER | Perry | TN | RIM-7 |   |
| PUT | Putnam | TN | RIM-4 | RIM-8 |
| ROB | Robertson | TN | RIM-2 | RIM-9 |
| RUT | Rutherford | TN | RIM-1 | RIM-5 |
| SIM | Simpson | KY | RIM-9 | RIM-1 |
| SMI | Smith | TN | RIM-4 |   |
| STE | Stewart | TN | RIM-2 |   |
| SUM | Sumner | TN | RIM-1 | RIM-9 |
| TOD | Todd | KY | RIM-2 | RIM-9 |
| WAR | Warren | TN | RIM-5 | RIM-4 |
| WAY | Wayne | TN | RIM-3 |   |
| WHI | White | TN | RIM-8 | RIM-4 |
| WIL | Wilson | TN | RIM-1 | RIM-4 |
| WKY | Warren | KY | RIM-9 |   |
| WMS | Williamson | TN | RIM-1 | RIM-3 |

**Sheet: Bases**

| Base | Location | Aircraft | Assigned tail | Staffing | Shift change (CT) | Opened |
|---|---|---|---|---|---|---|
| RIM-1 | Smyrna TN | H135 | N411RL | 1 PIC, 1 FRN, 1 FP, 24/7 | 0700 / 1900 | 1998 |
| RIM-2 | Clarksville TN | H135 | N412RL | 1 PIC, 1 FRN, 1 FP, 24/7 | 0700 / 1900 | 2003 |
| RIM-3 | Columbia TN | Bell 407GXi | N414RL | 1 PIC, 1 FRN, 1 FP, 24/7 | 0700 / 1900 | 2006 |
| RIM-4 | Cookeville TN | Bell 407GXi | N415RL | 1 PIC, 1 FRN, 1 FP, 24/7 | 0700 / 1900 | 2008 |
| RIM-5 | Tullahoma TN | Bell 407GXi | N417RL | 1 PIC, 1 FRN, 1 FP, 24/7 | 0700 / 1900 | 2011 |
| RIM-6 | Jackson TN | H135 | N418RL | 1 PIC, 1 FRN, 1 FP, 24/7 | 0700 / 1900 | 2004 |
| RIM-7 | Dickson TN | Bell 407GXi | N420RL | 1 PIC, 1 FRN, 1 FP, 24/7 | 0700 / 1900 | 2016 |
| RIM-8 | Crossville TN | Bell 407GXi | N421RL | 1 PIC, 1 FRN, 1 FP, 24/7 | 0700 / 1900 | 2013 |
| RIM-9 | Bowling Green KY | H135 | N423RL | 1 PIC, 1 FRN, 1 FP, 24/7 | 0700 / 1900 | 2009 |
| Spares | Smyrna hangar | Bell 407GXi / H135 | N425RL, N426RL | none |   |   |
