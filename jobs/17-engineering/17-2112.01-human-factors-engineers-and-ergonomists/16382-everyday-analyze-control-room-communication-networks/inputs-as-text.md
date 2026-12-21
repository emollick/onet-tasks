# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HF-GL-014\_communication\_network\_analysis.docx

[Open the file](inputs/HF-GL-014_communication_network_analysis.docx) · Word document, 39 KB

**Communication network analysis of simulator sessions**

This guide sets the counting rules and measures used for every control room communication study, so that results can be compared from one study to the next.

#### 1. Sources

Telephone traffic comes from the simulator room voice recorder (recording group SIMRM). Face-to-face traffic is coded by two observers from the floor and checked against video. Each observer logs only what is started by roles in his or her own half of the room, so an exchange appears once. The session register gives the exercise times, holds, layouts and line numbers.

#### 2. What counts as an event

An event is one exchange started by one role and addressed to another. It belongs to the role that started it and is timed by its start.

- Count events that start at or after the exercise start and before the exercise end. Leave out any that start during a hold (at or after hold start, before hold end).

- Count answered calls only.

- Do not count acknowledgements and repeat-backs (code ACK). They close an exchange that has already been counted.

- An entry addressed to two roles counts once to each.

- Entries with an unknown addressee (UNK) are left out of the network. State how many there were.

- The boundary is the ten TSOC roles. Traffic to or from exercise control (CTL) is outside it.

- Broadcasts (ALL, or the all-call page line) are left out of the network and reported as a separate hourly rate. Otherwise one page would tie the caller to everyone.

#### 3. Building the network

Make one directed 10 by 10 matrix of event counts for each session, rows "from" and columns "to". Phone and face-to-face events are added together. All ten roles stay in the matrix even if one is silent.

Rates use running time: exercise end minus exercise start, less any hold. For measures that need a yes or no tie, a directed tie exists where the session count from one role to the other is two or more.

#### 4. Measures

| **Measure**                | **Definition**                                                                                                                                                              | **Based on**    |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| Sociometric status         | For each role, (events sent + events received) per running hour, divided by N - 1.                                                                                          | Hourly rates    |
| Key role                   | A role whose sociometric status is above the mean plus one standard deviation (n - 1) of the ten roles.                                                                     | Hourly rates    |
| Density                    | Directed ties present, divided by N(N - 1).                                                                                                                                 | Ties            |
| Betweenness                | For each role, the share of shortest directed paths between other pairs that pass through it. Unweighted, normalized by (N - 1)(N - 2). Pairs with no path contribute zero. | Ties            |
| Betweenness centralization | Sum over roles of (highest betweenness - role betweenness), divided by N - 1. It is 1 when one role brokers everything and 0 when all are equal.                            | Ties            |
| Broadcast rate             | Broadcasts per running hour.                                                                                                                                                | Broadcast count |

#### 5. Comparing two conditions

The crew is the unit of analysis. Work out each measure for each session first, then compare. Do not pool events across crews to test a difference, and do not treat two sessions by the same crew as independent.

Name one primary measure before the data are seen. Show every crew's values, the size of the difference with an interval, and a test suited to the number of crews. Secondary measures are descriptive and carry unadjusted p values, labeled as such.

For a link-by-link comparison, take the hourly rate of each directed pair in each session and average over the sessions in that condition.

#### 6. Sociograms

When two conditions are shown together, use one scale for line width and one for node size across both. Show direction. Suppress weak links if the drawing needs it, and print the cut-off on the drawing.

#### 7. Records

The analysis must be repeatable from the raw exports. Keep the screened event list, with the reason for each exclusion, and any script with the results.

## TSOC-SIM-A-112\_console\_plan.pdf

[Open the file](inputs/TSOC-SIM-A-112_console_plan.pdf) · PDF, 32 KB

```
VIDEO WALL
DOOR
TOW
TOE
RC
BA
GD
FDC
NTF
SS
DOL
SWC
60'-0"
38'-0"
11'-0"
11'-0"
11'-0"
11'-0"
15'-0"
CURRENT LAYOUT (sessions CT-01 to CT-06)
VIDEO WALL
DOOR
TOW
SWC
TOE
BA
GD
DOL
FDC
SS
RC
NTF
60'-0"
38'-0"
11'-0"
11'-0"
11'-0"
11'-0"
15'-0"
TRIAL LAYOUT (sessions CT-07 to CT-12)
HIGHLAND RIM ENERGY
Transmission System Operations Center, Nashville: development simulator
Console plan, current and trial layouts
DWG TSOC-SIM-A-112   REV C   14 JAN 2026   DRAWN: P. WELLS   SCALE: NTS
NOTES
1. Spacings are center to center of console. Overall room dimensions are inside faces.
2. Shaded consoles in the trial layout have changed position.
3. Role codes are as in the session register. Video wall content is the same in both layouts.
```

## face\_to\_face\_coding\_log.xlsx

[Open the file](inputs/face_to_face_coding_log.xlsx) · Excel workbook, 65 KB

**Sheet: Log**

| Session | Date | Time | Observer | From | To | Code |
|---|---|---|---|---|---|---|
| CT-01 | 2025-11-04 | 08:24 | AA | BA | SWC | INF |
| CT-01 | 2025-11-04 | 08:26 | AA | SWC | DOL | INF |
| CT-01 | 2025-11-04 | 08:26 | SW | FDC | RC | INF |
| CT-01 | 2025-11-04 | 08:30 | SW | TOE | ALL | INF |
| CT-01 | 2025-11-04 | 08:31 | SW | SS | NTF | INF |
| CT-01 | 2025-11-04 | 08:31 | SW | NTF | SS | ACK |
| CT-01 | 2025-11-04 | 08:32 | AA | GD | BA | REQ |
| CT-01 | 2025-11-04 | 08:32 | SW | SS | TOE | INF |
| CT-01 | 2025-11-04 | 08:32 | SW | TOE | SS | ACK |
| CT-01 | 2025-11-04 | 08:33 | SW | TOE | SS | INF |
| CT-01 | 2025-11-04 | 08:33 | SW | SS | TOE | ACK |
| CT-01 | 2025-11-04 | 08:34 | SW | FDC | SS | INF |
| CT-01 | 2025-11-04 | 08:34 | SW | SS | FDC | ACK |
| CT-01 | 2025-11-04 | 08:35 | AA | RC | TOE | INF |
| CT-01 | 2025-11-04 | 08:37 | SW | TOE | TOW | INF |
| CT-01 | 2025-11-04 | 08:37 | SW | TOW | TOE | ACK |
| CT-01 | 2025-11-04 | 08:38 | SW | TOW | TOE | REQ |
| CT-01 | 2025-11-04 | 08:39 | AA | SWC | SS | INF |
| CT-01 | 2025-11-04 | 08:39 | AA | GD | BA | INF |
| CT-01 | 2025-11-04 | 08:39 | AA | BA | GD | ACK |
| CT-01 | 2025-11-04 | 08:40 | AA | BA | GD | INF |
| CT-01 | 2025-11-04 | 08:40 | AA | RC | ALL | INF |
| CT-01 | 2025-11-04 | 08:40 | AA | GD | BA | ACK |
| CT-01 | 2025-11-04 | 08:40 | SW | SS | TOE | REQ |
| CT-01 | 2025-11-04 | 08:40 | SW | TOE | SS | ACK |
| CT-01 | 2025-11-04 | 08:41 | SW | TOW | TOE | REQ |
| CT-01 | 2025-11-04 | 08:41 | SW | SS | BA | DIR |
| CT-01 | 2025-11-04 | 08:42 | AA | BA | TOE | INF |
| CT-01 | 2025-11-04 | 08:43 | SW | TOW | TOE | INF |
| CT-01 | 2025-11-04 | 08:43 | SW | TOE | TOW | ACK |
| CT-01 | 2025-11-04 | 08:43 | SW | TOE | TOW | INF |
| CT-01 | 2025-11-04 | 08:43 | SW | TOW | TOE | ACK |
| CT-01 | 2025-11-04 | 08:44 | SW | SS | DOL | DIR |
| CT-01 | 2025-11-04 | 08:45 | AA | DOL | SS | ACK |
| CT-01 | 2025-11-04 | 08:45 | AA | GD | BA | DIR |
| CT-01 | 2025-11-04 | 08:45 | AA | BA | GD | ACK |
| CT-01 | 2025-11-04 | 08:45 | AA | DOL | SS | INF |
| CT-01 | 2025-11-04 | 08:46 | SW | SS | DOL | INF |
| CT-01 | 2025-11-04 | 08:46 | AA | DOL | SS | ACK |
| CT-01 | 2025-11-04 | 08:47 | AA | BA | GD | INF |
| CT-01 | 2025-11-04 | 08:48 | AA | GD | BA | ACK |
| CT-01 | 2025-11-04 | 08:50 | AA | RC | SS | INF |
| CT-01 | 2025-11-04 | 08:50 | SW | SS | RC | ACK |
| CT-01 | 2025-11-04 | 08:51 | SW | SS | RC | INF |
| CT-01 | 2025-11-04 | 08:51 | AA | RC | SS | ACK |
| CT-01 | 2025-11-04 | 08:54 | AA | RC | SS | REQ |
| CT-01 | 2025-11-04 | 08:56 | AA | GD | BA | REQ |
| CT-01 | 2025-11-04 | 08:56 | AA | DOL | SS | INF |
| CT-01 | 2025-11-04 | 08:56 | SW | SS | DOL | ACK |
| CT-01 | 2025-11-04 | 08:58 | SW | SS | NTF | INF |
| CT-01 | 2025-11-04 | 08:59 | AA | RC | BA | INF |
| CT-01 | 2025-11-04 | 09:00 | SW | TOE | DOL | REQ |
| CT-01 | 2025-11-04 | 09:00 | AA | DOL | TOE | ACK |
| CT-01 | 2025-11-04 | 09:02 | SW | SS | NTF | DIR |
| CT-01 | 2025-11-04 | 09:02 | SW | NTF | SS | ACK |
| CT-01 | 2025-11-04 | 09:07 | SW | NTF | ALL | INF |
| CT-01 | 2025-11-04 | 09:08 | AA | GD | BA | INF |
| CT-01 | 2025-11-04 | 09:10 | AA | GD | BA | REQ |
| CT-01 | 2025-11-04 | 09:10 | AA | BA | GD | ACK |

… (1,799 more rows in the original file)

**Sheet: Codes**

| Code | Meaning |
|---|---|
| INF | Gives information |
| REQ | Asks for information or action |
| DIR | Directs an action |
| ACK | Acknowledges or repeats back what was just said |
| ALL | To: spoken to the whole room |
| UNK | To: observer could not tell who was addressed |
| CTL | Exercise controller on the floor |
| SW / AA | Observers: Stephen Wong (west half and SS desk), Arjun Adams (east half) |

## session\_register.xlsx

[Open the file](inputs/session_register.xlsx) · Excel workbook, 9 KB

**Sheet: Sessions**

| TSOC console trial: session register |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Development simulator, Nashville. All times local (Central), recorder and observer clocks synchronized before each session. |   |   |   |   |   |   |   |   |   |
| Session | Crew | Layout | Scenario | Date | Exercise start | Exercise end | Hold start | Hold end | Remarks |
| CT-01 | A | Current | R1 | 2025-11-04 | 08:30 | 10:02 | 09:12 | 09:18 | Hold: EMS display refresh fault, cleared by simulator staff. |
| CT-02 | B | Current | R2 | 2025-11-05 | 08:30 | 09:58 |   |   |   |
| CT-03 | C | Current | R1 | 2025-11-06 | 13:00 | 14:35 |   |   | Ran long; second 161 kV line restored after the planned end point. |
| CT-04 | D | Current | R2 | 2025-11-12 | 08:30 | 10:00 | 09:40 | 09:44 | Hold: controller script page out of order. |
| CT-05 | E | Current | R1 | 2025-11-13 | 08:30 | 10:07 | 08:58 | 09:07 | Hold: fire panel trouble alarm in corridor, no evacuation. |
| CT-06 | F | Current | R2 | 2025-11-18 | 13:00 | 14:26 |   |   |   |
| CT-07 | B | Trial | R1 | 2026-02-03 | 08:30 | 10:01 |   |   |   |
| CT-08 | A | Trial | R2 | 2026-02-04 | 08:30 | 09:59 |   |   |   |
| CT-09 | D | Trial | R1 | 2026-02-05 | 13:00 | 14:39 | 13:51 | 14:02 | Hold: SWC headset failed, replaced. |
| CT-10 | C | Trial | R2 | 2026-02-10 | 08:30 | 09:57 |   |   |   |
| CT-11 | F | Trial | R1 | 2026-02-11 | 08:30 | 10:03 | 09:25 | 09:30 | Hold: simulator re-initialized from 09:24 snapshot. |
| CT-12 | E | Trial | R2 | 2026-02-12 | 13:00 | 14:30 |   |   |   |

**Sheet: Roles and lines**

| Code | Role | Line, current layout | Line, trial layout | Remarks |
|---|---|---|---|---|
| SS | Shift Supervisor | 4401 | 4401 |   |
| RC | Reliability Coordinator desk | 4402 | 4402 |   |
| TOE | Transmission Operator, East | 4403 | 4403 |   |
| TOW | Transmission Operator, West | 4404 | 4404 |   |
| BA | Balancing Authority desk | 4405 | 4405 |   |
| GD | Generation Dispatcher | 4406 | 4406 |   |
| SWC | Switching Coordinator | 4407 | 4421 | Recabled with the console move; old line disconnected |
| FDC | Field Dispatch Coordinator | 4408 | 4422 | Recabled with the console move; old line disconnected |
| DOL | Distribution Operations Liaison | 4409 | 4423 | Recabled with the console move; old line disconnected |
| NTF | Notifications desk | 4410 | 4410 |   |
| CTL | Exercise control (plays field crews, plants, neighboring utilities) | 4480-4483 | 4480-4483 | Not a TSOC role |
| ALL | All-call page to the room | 4500 | 4500 | Overhead speaker |

**Sheet: Scenarios**

| Scenario | Description |
|---|---|
| R1 | Severe thunderstorm line, 161 kV losses in the east. Seven restoration steps. |
| R2 | Severe thunderstorm line, 161 kV losses in the west. Seven restoration steps. Written as the matched pair to R1. |
| Order | Each crew ran one scenario in each layout. Current-layout sessions November 2025, trial-layout sessions February 2026 after the simulator consoles were moved. |
| Crews | Same ten people in both of a crew's sessions. All ten roles staffed throughout. |

## voice\_recorder\_export\_SIMRM.csv

[Open the file](inputs/voice_recorder_export_SIMRM.csv) · CSV table, 78 KB

| CallID | StartLocal | Duration\_s | CallingLine | CalledLine | Disposition | RecGroup |
|---|---|---|---|---|---|---|
| 780414 | 2025-11-04 08:10:32 | 12 | 4405 | 4402 | ANSWERED | SIMRM |
| 780416 | 2025-11-04 08:10:41 | 10 | 4407 | 4403 | ANSWERED | SIMRM |
| 780417 | 2025-11-04 08:13:52 | 9 | 4403 | 4408 | ANSWERED | SIMRM |
| 780420 | 2025-11-04 08:24:25 | 8 | 4402 | 4409 | ANSWERED | SIMRM |
| 780421 | 2025-11-04 08:30:07 | 12 | 4401 | 4407 | ANSWERED | SIMRM |
| 780423 | 2025-11-04 08:31:00 | 14 | 4401 | 4405 | ANSWERED | SIMRM |
| 780426 | 2025-11-04 08:31:36 | 35 | 4482 | 4407 | ANSWERED | SIMRM |
| 780428 | 2025-11-04 08:31:36 | 47 | 4483 | 4403 | ANSWERED | SIMRM |
| 780430 | 2025-11-04 08:31:50 | 18 | 4483 | 4408 | ANSWERED | SIMRM |
| 780432 | 2025-11-04 08:33:01 | 31 | 4407 | 4401 | ANSWERED | SIMRM |
| 780434 | 2025-11-04 08:35:04 | 57 | 4401 | 4407 | ANSWERED | SIMRM |
| 780435 | 2025-11-04 08:35:32 | 80 | 4404 | 4480 | ANSWERED | SIMRM |
| 780438 | 2025-11-04 08:36:03 | 20 | 4480 | 4403 | ANSWERED | SIMRM |
| 780439 | 2025-11-04 08:38:16 | 63 | 4407 | 4401 | ANSWERED | SIMRM |
| 780442 | 2025-11-04 08:39:43 | 32 | 4403 | 4401 | ANSWERED | SIMRM |
| 780444 | 2025-11-04 08:40:37 | 94 | 4483 | 4410 | ANSWERED | SIMRM |
| 780446 | 2025-11-04 08:42:07 | 29 | 4404 | 4409 | ANSWERED | SIMRM |
| 780447 | 2025-11-04 08:42:17 | 96 | 4483 | 4407 | ANSWERED | SIMRM |
| 780448 | 2025-11-04 08:42:23 | 57 | 4406 | 4481 | ANSWERED | SIMRM |
| 780449 | 2025-11-04 08:42:29 | 20 | 4410 | 4405 | ANSWERED | SIMRM |
| 780450 | 2025-11-04 08:43:59 | 26 | 4404 | 4401 | ANSWERED | SIMRM |
| 780451 | 2025-11-04 08:44:17 | 39 | 4409 | 4408 | ANSWERED | SIMRM |
| 780454 | 2025-11-04 08:44:52 | 85 | 4480 | 4407 | ANSWERED | SIMRM |
| 780457 | 2025-11-04 08:45:50 | 30 | 4402 | 4482 | ANSWERED | SIMRM |
| 780458 | 2025-11-04 08:46:05 | 64 | 4482 | 4406 | ANSWERED | SIMRM |
| 780459 | 2025-11-04 08:46:18 | 13 | 4409 | 4402 | BUSY | SIMRM |
| 780462 | 2025-11-04 08:47:28 | 33 | 4401 | 4407 | ANSWERED | SIMRM |
| 780463 | 2025-11-04 08:47:52 | 13 | 4402 | 4404 | ANSWERED | SIMRM |
| 780466 | 2025-11-04 08:48:55 | 24 | 4401 | 4407 | ANSWERED | SIMRM |
| 780469 | 2025-11-04 08:49:54 | 26 | 4403 | 4483 | ANSWERED | SIMRM |
| 780470 | 2025-11-04 08:50:18 | 12 | 4401 | 4407 | ANSWERED | SIMRM |
| 780473 | 2025-11-04 08:50:43 | 26 | 4401 | 4404 | ANSWERED | SIMRM |
| 780476 | 2025-11-04 08:50:54 | 23 | 4407 | 4408 | ANSWERED | SIMRM |
| 780478 | 2025-11-04 08:51:51 | 36 | 4403 | 4401 | ANSWERED | SIMRM |
| 780479 | 2025-11-04 08:53:12 | 40 | 4405 | 4401 | ANSWERED | SIMRM |
| 780480 | 2025-11-04 08:53:39 | 15 | 4404 | 4407 | ANSWERED | SIMRM |
| 780483 | 2025-11-04 08:54:11 | 56 | 4483 | 4408 | ANSWERED | SIMRM |
| 780485 | 2025-11-04 08:55:18 | 25 | 4406 | 4401 | ANSWERED | SIMRM |
| 780486 | 2025-11-04 08:57:08 | 14 | 4408 | 4409 | ANSWERED | SIMRM |
| 780488 | 2025-11-04 08:57:26 | 21 | 4401 | 4409 | ANSWERED | SIMRM |
| 780489 | 2025-11-04 08:59:31 | 21 | 4407 | 4408 | ANSWERED | SIMRM |
| 780490 | 2025-11-04 08:59:33 | 9 | 4401 | 4500 | ANSWERED | SIMRM |
| 780493 | 2025-11-04 09:00:23 | 51 | 4406 | 4401 | ANSWERED | SIMRM |
| 780494 | 2025-11-04 09:01:16 | 20 | 4402 | 4404 | ANSWERED | SIMRM |
| 780497 | 2025-11-04 09:02:02 | 33 | 4480 | 4407 | ANSWERED | SIMRM |
| 780498 | 2025-11-04 09:02:11 | 17 | 4403 | 4405 | ANSWERED | SIMRM |
| 780500 | 2025-11-04 09:03:57 | 69 | 4401 | 4402 | ANSWERED | SIMRM |
| 780502 | 2025-11-04 09:04:10 | 47 | 4482 | 4407 | ANSWERED | SIMRM |
| 780504 | 2025-11-04 09:05:12 | 51 | 4403 | 4482 | ANSWERED | SIMRM |
| 780505 | 2025-11-04 09:06:01 | 24 | 4402 | 4407 | ANSWERED | SIMRM |
| 780506 | 2025-11-04 09:06:07 | 47 | 4401 | 4404 | ANSWERED | SIMRM |
| 780507 | 2025-11-04 09:07:35 | 100 | 4401 | 4407 | ANSWERED | SIMRM |
| 780510 | 2025-11-04 09:09:55 | 45 | 4403 | 4401 | ANSWERED | SIMRM |
| 780512 | 2025-11-04 09:13:41 | 15 | 4403 | 4404 | ANSWERED | SIMRM |
| 780514 | 2025-11-04 09:17:17 | 26 | 4402 | 4401 | ANSWERED | SIMRM |
| 780516 | 2025-11-04 09:18:17 | 26 | 4404 | 4407 | ANSWERED | SIMRM |
| 780518 | 2025-11-04 09:19:18 | 25 | 4410 | 4409 | ANSWERED | SIMRM |
| 780520 | 2025-11-04 09:19:28 | 54 | 4401 | 4403 | ANSWERED | SIMRM |
| 780521 | 2025-11-04 09:20:31 | 15 | 4401 | 4402 | ANSWERED | SIMRM |

… (1,371 more rows in the original file)
