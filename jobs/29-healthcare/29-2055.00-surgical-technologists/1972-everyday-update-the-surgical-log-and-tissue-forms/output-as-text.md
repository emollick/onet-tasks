# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Surgical\_Log\_2026.xlsx

[Open the file](output/Surgical_Log_2026.xlsx) · Excel workbook, 51 KB

**Sheet: How we log**

- Surgical Log 2026
- Papago Foot &amp; Ankle Surgery Center. Kept by the surgical techs. Questions: Debra.
- CASE LOG
- One row per case number, in order. Cancelled cases keep their number and get a row: date, patient, surgeon, booked procedure, side, Status, and the reason in Comments. Leave the rest blank.
- Procedure performed is what was done, not what was booked. Use the names on the Lists tab, main procedure first, separated by semicolons.
- Age is age on the day of surgery. Room min is a formula, copy it down.
- Tourniquet min is total up time, all inflations added together. 0 if not used.
- Anesthesia: use the Lists tab terms. Local cases have no anesthesia provider, put None.
- Implant is Y if the case has any row on the Implant Log or Tissue Log.
- IMPLANT LOG
- Log everything that stays in the patient: plates, screws, staples, anchors, buttons, toe implants, synthetic graft, and K-wires left in at closure.
- Do not log guide wires, temporary fixation, sizers, drill bits, blades or suture.
- One row per REF and lot for each disposition. Two of the same screw from the same lot is one row, Qty 2. A kit with one sticker is Qty 1.
- I = implanted. W = sterile pack opened and not left in the patient. E = explanted.
- Set hardware has no lot. Put SET for Lot, leave Exp blank, and log the final construct only (screws swapped out for length are not logged). Fill in Set ID, Load # and BI from the sterilizer load log, using the last load that set went through before the case.
- If the sticker gives only year and month, Exp is the last day of that month.
- Explants: if we put it in, carry over REF, Set ID, Load # or lot from the original row and give the original case number in Comments. If not ours, put Unknown. Say in Comments where the hardware went.
- TISSUE LOG
- Human tissue goes here only, not on the Implant Log. The row is started when the graft is received. Finish that row when the graft is opened.
- Every graft opened gets its row finished and a Tissue Tracing Form, implanted or not. One form per graft.
- Form mailed is filled in by Debra when it goes out.

**Sheet: Case Log**

| Case # | Date | OR | MRN | Initials | Age | Sex | Surgeon | Anesthesia | Anes provider | ASA | Procedure performed | Side | Wound class | In room | Incision |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-001 | 2026-01-05 | 1 | 103713 | A.J. | 72 | F | Gutierrez | MAC + block | Tidwell | 2 | Bunionectomy, distal 1st metatarsal osteotomy (chevron type) | R | I | 07:28 | 07:48 |
| 26-002 | 2026-01-05 | 2 | 103716 | C.S. | 39 | F | Gutierrez | MAC + block | Tidwell | 2 | Bunionectomy, distal 1st metatarsal osteotomy (chevron type) | L | I | 09:14 | 09:39 |
| 26-003 | 2026-01-06 | 1 | 103724 | G.K. | 56 | M | Abebe | MAC + local | Tidwell | 2 | Removal of hardware | R | I | 07:32 | 07:50 |
| 26-004 | 2026-01-06 | 2 | 103738 | A.K. | 39 | F | Abebe | MAC + block | Tidwell | 2 | Arthrodesis, PIP joint, lesser toe(s) | L | I | 08:54 | 09:16 |
| 26-005 | 2026-01-07 | 1 | 103877 | E.V. | 33 | F | Hughes | General + block | Tidwell | 1 | ORIF, ankle, lateral malleolus; ORIF, distal tib-fib syndesmosis | R | I | 07:27 | 08:00 |
| 26-006 | 2026-01-07 | 2 | 103769 | D.B. | 69 | F | Hughes | General + block | Tidwell | 1 | Repair, lateral ankle ligaments | L | I | 09:57 | 10:27 |
| 26-007 | 2026-01-07 | 1 | 103774 | N.W. | 45 | F | Hughes | General + block | Tidwell | 2 | ORIF, metatarsal fracture | L | I | 12:05 | 12:36 |
| 26-008 | 2026-01-08 | 1 | 103788 | L.P. | 35 | F | Gutierrez | MAC + block | Tidwell | 1 | Arthroplasty, 1st MTP joint, with implant | L | I | 07:25 | 07:48 |
| 26-009 | 2026-01-08 | 2 | 103791 | E.R. | 65 | M | Gutierrez | General + block | Tidwell | 1 | Arthrodesis, 1st TMT joint (Lapidus) | L | I | 09:32 | 10:05 |
| 26-010 | 2026-01-09 | 1 | 103794 | D.D. | 52 | F | Abebe | General + block | Tidwell | 1 | Repair, peroneal tendon(s) | L | I | 07:28 | 08:02 |
| 26-011 | 2026-01-12 | 1 | 103811 | T.N. | 44 | F | Gutierrez | Local | None | 2 | Exostectomy, toe or metatarsal | L | I | 07:26 | 07:33 |
| 26-012 | 2026-01-13 | 1 | 103828 | K.C. | 38 | M | Abebe | General + block | Tidwell | 2 | Arthrodesis, 1st MTP joint | R | I | 07:26 | 07:59 |
| 26-013 | 2026-01-13 | 2 | 103845 | M.N. | 55 | F | Abebe | General + block | Tidwell | 2 | Arthrodesis, 1st TMT joint (Lapidus); Osteotomy, proximal phalanx, hallux | L | I | 09:55 | 10:28 |
| 26-014 | 2026-01-14 | 1 | 103862 | T.T. | 55 | F | Hughes | General + block | Tidwell | 2 | ORIF, ankle, lateral malleolus | R | I | 07:30 | 08:00 |
| 26-015 | 2026-01-15 | 1 | 103865 | T.J. | 41 | F | Gutierrez | MAC + block | Tidwell | 2 | Arthrodesis, PIP joint, lesser toe(s) | R | I | 07:31 | 07:52 |
| 26-016 | 2026-01-15 | 2 | 103870 | S.D. | 47 | F | Gutierrez | General + block | Tidwell | 2 | Exostectomy, posterior calcaneus; Repair, Achilles tendon, with detachment and reattachment | L | I | 09:19 | 09:53 |
| 26-017 | 2026-01-15 |   | 103873 | G.J. | 63 | F | Gutierrez |   |   |   | Excision, interdigital neuroma | L |   |   |   |
| 26-018 | 2026-01-16 | 1 | 103878 | B.C. | 44 | F | Abebe | General + block | Tidwell | 2 | Arthrodesis, TMT joint(s), lesser | R | I | 07:26 | 08:01 |
| 26-019 | 2026-01-16 | 2 | 103883 | C.T. | 44 | F | Abebe | General + block | Tidwell | 3 | Arthrodesis, 1st TMT joint (Lapidus) | R | I | 10:34 | 11:04 |
| 26-020 | 2026-01-20 | 1 | 103900 | H.C. | 14 | F | Abebe | General + block | Tidwell | 1 | Osteotomy, calcaneus, lateral column lengthening; Lengthening, Achilles tendon | L | I | 07:31 | 08:00 |
| 26-021 | 2026-01-20 | 2 | 103905 | T.S. | 39 | F | Abebe | MAC + local | Tidwell | 3 | Lengthening, Achilles tendon | R | I | 09:53 | 10:12 |
| 26-022 | 2026-01-21 | 1 | 103913 | F.E. | 35 | M | Hughes | General + block | Tidwell | 1 | Repair, lateral ankle ligaments | L | I | 07:28 | 08:01 |
| 26-023 | 2026-01-21 | 2 | 103930 | T.F. | 71 | F | Hughes | General + block | Tidwell | 2 | Repair, peroneal tendon(s) | R | I | 09:40 | 10:14 |
| 26-024 | 2026-01-22 | 1 | 103947 | T.N. | 60 | F | Gutierrez | MAC + block | Tidwell | 2 | Bunionectomy, distal 1st metatarsal osteotomy (chevron type); Osteotomy, proximal phalanx, hallux | R | I | 07:32 | 07:52 |
| 26-025 | 2026-01-22 | 2 | 103958 | A.C. | 68 | F | Gutierrez | Local | None | 2 | Excision, ganglion or soft tissue mass | L | I | 09:35 | 09:46 |
| 26-026 | 2026-01-22 | 1 | 103972 | B.M. | 56 | F | Gutierrez | MAC + local | Tidwell | 1 | Cheilectomy, 1st MTP joint | L | I | 10:50 | 11:06 |
| 26-027 | 2026-01-23 | 1 | 103980 | P.M. | 72 | F | Abebe | General + block | Tidwell | 2 | Osteotomy, calcaneus, medial displacement; Transfer, FDL tendon to navicular | R | I | 07:32 | 08:02 |
| 26-028 | 2026-01-23 | 2 | 103994 | K.N. | 15 | M | Abebe | General + block | Tidwell | 1 | Osteotomy, calcaneus, lateral column lengthening; Lengthening, Achilles tendon | R | I | 10:34 | 11:08 |
| 26-029 | 2026-01-26 | 1 | 104011 | W.N. | 54 | F | Gutierrez | MAC + block | Tidwell | 3 | Arthrodesis, PIP joint, lesser toe(s) | R | I | 07:30 | 07:54 |
| 26-030 | 2026-01-26 | 2 | 104016 | A.A. | 25 | F | Gutierrez | MAC + block | Tidwell | 3 | Arthrodesis, PIP joint, lesser toe(s) | R | I | 09:03 | 09:23 |
| 26-031 | 2026-01-26 | 1 | 104027 | D.T. | 67 | F | Gutierrez | MAC + block | Tidwell | 2 | Bunionectomy, distal 1st metatarsal osteotomy (chevron type) | L | I | 10:32 | 10:56 |
| 26-032 | 2026-01-27 | 1 | 104044 | G.A. | 50 | F | Abebe | General + block | Tidwell | 1 | Arthrodesis, TMT joint(s), lesser | L | I | 07:31 | 08:02 |
| 26-033 | 2026-01-27 | 2 | 104061 | T.J. | 43 | F | Abebe | MAC + local | Tidwell | 1 | Lengthening, Achilles tendon | R | I | 10:31 | 10:48 |
| 26-034 | 2026-01-28 |   | 104064 | L.H. | 69 | F | Hughes |   |   |   | ORIF, ankle, bimalleolar | R |   |   |   |
| 26-035 | 2026-01-28 | 2 | 104078 | D.H. | 54 | F | Hughes | MAC + local | Tidwell | 2 | Removal of hardware | L | I | 10:15 | 10:33 |
| 26-036 | 2026-01-29 | 1 | 104095 | E.W. | 68 | F | Gutierrez | General + block | Tidwell | 1 | Exostectomy, posterior calcaneus; Repair, Achilles tendon, with detachment and reattachment | L | I | 07:31 | 08:02 |
| 26-037 | 2026-01-29 | 2 | 104098 | K.D. | 46 | M | Gutierrez | MAC + local | Tidwell | 2 | Excision, interdigital neuroma | R | I | 10:08 | 10:27 |
| 26-038 | 2026-01-30 | 1 | 104106 | A.T. | 72 | F | Abebe | MAC + block | Tidwell | 2 | Arthrodesis, PIP joint, lesser toe(s) | L | I | 07:32 | 07:56 |
| 26-039 | 2026-01-30 | 2 | 104114 | H.C. | 36 | F | Abebe | General + block | Tidwell | 2 | Arthrodesis, 1st TMT joint (Lapidus); Osteotomy, proximal phalanx, hallux | L | I | 09:14 | 09:46 |
| 26-040 | 2026-02-02 | 1 | 104125 | B.T. | 58 | F | Gutierrez | MAC + block | Tidwell | 2 | Arthrodesis, PIP joint, lesser toe(s) | R | I | 07:25 | 07:48 |
| 26-041 | 2026-02-02 | 2 | 104128 | K.W. | 71 | F | Gutierrez | MAC + block | Tidwell | 2 | Bunionectomy, distal 1st metatarsal osteotomy (chevron type) | L | I | 09:15 | 09:36 |
| 26-042 | 2026-02-03 | 1 | 104142 | V.S. | 39 | F | Abebe | General + block | Tidwell | 2 | Arthrodesis, 1st TMT joint (Lapidus) | R | I | 07:31 | 08:03 |
| 26-043 | 2026-02-03 | 2 | 104145 | V.D. | 30 | M | Abebe | General + block | Tidwell | 2 | Osteotomy, calcaneus, medial displacement; Transfer, FDL tendon to navicular | L | I | 10:10 | 10:44 |
| 26-044 | 2026-02-04 | 1 | 104159 | T.T. | 31 | F | Hughes | General | Tidwell | 3 | Arthroscopy, ankle, with debridement | R | I | 07:25 | 07:52 |
| 26-045 | 2026-02-04 | 2 | 104167 | G.S. | 30 | F | Hughes | General | Tidwell | 3 | Arthroereisis, subtalar, with implant | R | I | 09:13 | 09:40 |
| 26-046 | 2026-02-05 | 1 | 104178 | D.N. | 62 | M | Gutierrez | General + block | Tidwell | 2 | Arthrodesis, 1st TMT joint (Lapidus) | R | I | 07:31 | 08:05 |
| 26-047 | 2026-02-05 | 2 | 104186 | A.L. | 57 | F | Gutierrez | Local | None | 1 | Excision, ganglion or soft tissue mass | L | I | 10:08 | 10:21 |
| 26-048 | 2026-02-06 | 1 | 104203 | N.A. | 38 | F | Abebe | General + block | Tidwell | 1 | Repair, peroneal tendon(s) | R | I | 07:31 | 08:01 |
| 26-049 | 2026-02-06 | 2 | 104214 | R.K. | 29 | M | Abebe | General + block | Tidwell | 2 | Arthrodesis, 1st MTP joint | R | I | 09:33 | 10:05 |
| 26-050 | 2026-02-06 | 1 | 104222 | V.M. | 25 | F | Abebe | MAC + local | Tidwell | 1 | Removal of hardware | L | I | 11:58 | 12:17 |
| 26-051 | 2026-02-09 | 1 | 104236 | T.A. | 27 | M | Gutierrez | MAC + block | Tidwell | 1 | Arthroplasty, 1st MTP joint, with implant | L | I | 07:27 | 07:53 |
| 26-052 | 2026-02-09 | 2 | 104239 | H.J. | 56 | F | Gutierrez | MAC + local | Tidwell | 2 | Cheilectomy, 1st MTP joint | L | I | 09:32 | 09:46 |
| 26-053 | 2026-02-09 | 1 | 104247 | B.L. | 38 | F | Gutierrez | Local | None | 3 | Exostectomy, toe or metatarsal | L | I | 11:00 | 11:10 |
| 26-054 | 2026-02-10 | 1 | 104252 | E.B. | 25 | F | Abebe | General + block | Tidwell | 3 | Arthrodesis, 1st TMT joint (Lapidus) | R | I | 07:29 | 08:00 |
| 26-055 | 2026-02-11 | 1 | 104269 | R.R. | 47 | F | Hughes | MAC + local | Tidwell | 2 | Fasciotomy, plantar | R | I | 07:30 | 07:50 |
| 26-056 | 2026-02-11 | 2 | 104283 | W.T. | 64 | M | Hughes | MAC + local | Tidwell | 1 | Fasciotomy, plantar | R | I | 08:47 | 09:06 |
| 26-057 | 2026-02-12 | 1 | 104291 | W.G. | 59 | M | Gutierrez | MAC + block | Tidwell | 2 | Bunionectomy, distal 1st metatarsal osteotomy (chevron type); Osteotomy, proximal phalanx, hallux | L | I | 07:30 | 07:56 |
| 26-058 | 2026-02-12 | 2 | 104302 | V.L. | 40 | F | Gutierrez | Local | None | 1 | Exostectomy, toe or metatarsal | R | I | 09:42 | 09:55 |
| 26-059 | 2026-02-13 | 1 | 104316 | B.S. | 45 | M | Abebe | General + block | Tidwell | 2 | Arthrodesis, TMT joint(s), lesser | R | I | 07:31 | 08:02 |

… (44 more rows and more columns in the original file)

**Sheet: Implant Log**

| Case # | Date | MRN | Surgeon | Item description | Manufacturer | REF | Lot | Exp | Qty | Side | Site | I/W/E | Source | Set ID | Load # |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-001 | 2026-01-05 | 103713 | Gutierrez | TruLine headless compression screw 3.0 x 18 mm, Ti | Halden Extremity | HX-3018 | H24K3069 | 2029-11-11 | 1 | R | 1st metatarsal head | I | STERILE PK |   |   |
| 26-001 | 2026-01-05 | 103713 | Gutierrez | TruLine headless compression screw 3.0 x 20 mm, Ti | Halden Extremity | HX-3020 | H24K3098 | 2029-11-14 | 1 | R | 1st metatarsal head | I | STERILE PK |   |   |
| 26-002 | 2026-01-05 | 103716 | Gutierrez | TruLine headless compression screw 3.0 x 16 mm, Ti | Halden Extremity | HX-3016 | H25C2437 | 2030-03-15 | 1 | L | 1st metatarsal head | I | STERILE PK |   |   |
| 26-002 | 2026-01-05 | 103716 | Gutierrez | TruLine headless compression screw 3.0 x 20 mm, Ti | Halden Extremity | HX-3020 | H24K3098 | 2029-11-14 | 1 | L | 1st metatarsal head | I | STERILE PK |   |   |
| 26-002 | 2026-01-05 | 103716 | Gutierrez | TruLine headless compression screw 3.0 x 16 mm, Ti | Halden Extremity | HX-3016 | H25C2437 | 2030-03-15 | 1 | L | 1st metatarsal head | W | STERILE PK |   |   |
| 26-003 | 2026-01-06 | 103724 | Abebe | Screws, outside hospital hardware | Unknown | Unknown | Unknown |   | 2 | R | 1st metatarsal | E |   |   |   |
| 26-004 | 2026-01-06 | 103738 | Abebe | ToeLock hammertoe implant, 0 deg, medium | Pedimetrix | PD-TL-M0 | PM-24-1185 | 2028-12-31 | 1 | L | 2nd toe PIPJ | I | STERILE PK |   |   |
| 26-005 | 2026-01-07 | 103877 | Hughes | 1/3 tubular plate, 6-hole | Corvantis Ortho | CV-TUB-6 | SET |   | 1 | R | Distal fibula | I | SET | CF-AF1 | S1-0102-3 |
| 26-005 | 2026-01-07 | 103877 | Hughes | 3.5 mm cortical screw x 14 mm | Corvantis Ortho | CV-35C-14 | SET |   | 3 | R | Distal fibula | I | SET | CF-AF1 | S1-0102-3 |
| 26-005 | 2026-01-07 | 103877 | Hughes | 4.0 mm cancellous screw, full thread x 16 mm | Corvantis Ortho | CV-40C-16 | SET |   | 2 | R | Distal fibula | I | SET | CF-AF1 | S1-0102-3 |
| 26-005 | 2026-01-07 | 103877 | Hughes | 3.5 mm cortical screw x 50 mm | Corvantis Ortho | CV-35C-50 | SET |   | 2 | R | Distal tib-fib syndesmosis | I | SET | CF-AF1 | S1-0102-3 |
| 26-006 | 2026-01-07 | 103769 | Hughes | Knotless suture anchor 3.0 mm, PEEK | Tendrix Surgical | TX-A30K | 1039517 | 2028-02-03 | 2 | L | Distal fibula | I | STERILE PK |   |   |
| 26-007 | 2026-01-07 | 103774 | Hughes | TruLine solid metatarsal screw 5.5 x 50 mm, Ti | Halden Extremity | HX-5550 | H25A0930 | 2030-01-27 | 1 | L | 5th metatarsal | I | STERILE PK |   |   |
| 26-008 | 2026-01-08 | 103788 | Gutierrez | FlexHinge 1st MTP silicone implant, size 2 | Pedimetrix | PD-FH-2 | PM-25-0222 | 2029-04-30 | 1 | L | 1st MTP | I | STERILE PK |   |   |
| 26-008 | 2026-01-08 | 103788 | Gutierrez | FlexHinge grommet pair, Ti, size 2 | Pedimetrix | PD-FHG-2 | PM-25-0232 | 2030-04-30 | 1 | L | 1st MTP | I | STERILE PK |   |   |
| 26-009 | 2026-01-08 | 103791 | Gutierrez | Medial Lapidus plate, left | Corvantis Ortho | CV-LPM-L | SET |   | 1 | L | 1st TMT | I | SET | CF-LP1 | S1-0102-3 |
| 26-009 | 2026-01-08 | 103791 | Gutierrez | 3.5 mm locking screw x 14 mm | Corvantis Ortho | CV-35L-14 | SET |   | 2 | L | 1st TMT | I | SET | CF-LP1 | S1-0102-3 |
| 26-009 | 2026-01-08 | 103791 | Gutierrez | 3.5 mm locking screw x 16 mm | Corvantis Ortho | CV-35L-16 | SET |   | 2 | L | 1st TMT | I | SET | CF-LP1 | S1-0102-3 |
| 26-009 | 2026-01-08 | 103791 | Gutierrez | TruLine headless compression screw 4.0 x 40 mm, Ti | Halden Extremity | HX-4040 | H24K3798 | 2029-11-14 | 1 | L | 1st TMT | I | STERILE PK |   |   |
| 26-009 | 2026-01-08 | 103791 | Gutierrez | Synthetic bone void filler, beta-TCP granules, 5 cc | Halden Extremity | HB-TCP5 | B25-3308 | 2028-04-30 | 1 | L | 1st TMT | I | STERILE PK |   |   |
| 26-012 | 2026-01-13 | 103828 | Abebe | 1st MTP fusion plate, right | Corvantis Ortho | CV-MTP-R | SET |   | 1 | R | 1st MTP | I | SET | CF-MF1 | S1-0102-3 |
| 26-012 | 2026-01-13 | 103828 | Abebe | 2.7 mm locking screw x 12 mm | Corvantis Ortho | CV-27L-12 | SET |   | 2 | R | 1st MTP | I | SET | CF-MF1 | S1-0102-3 |
| 26-012 | 2026-01-13 | 103828 | Abebe | 2.7 mm locking screw x 14 mm | Corvantis Ortho | CV-27L-14 | SET |   | 2 | R | 1st MTP | I | SET | CF-MF1 | S1-0102-3 |
| 26-012 | 2026-01-13 | 103828 | Abebe | 2.7 mm non-locking screw x 16 mm | Corvantis Ortho | CV-27N-16 | SET |   | 2 | R | 1st MTP | I | SET | CF-MF1 | S1-0102-3 |
| 26-012 | 2026-01-13 | 103828 | Abebe | TruLine headless compression screw 4.0 x 36 mm, Ti | Halden Extremity | HX-4036 | H24K3740 | 2029-11-08 | 1 | R | 1st MTP | I | STERILE PK |   |   |
| 26-013 | 2026-01-13 | 103845 | Abebe | Medial Lapidus plate, left | Corvantis Ortho | CV-LPM-L | SET |   | 1 | L | 1st TMT | I | SET | CF-LP1 | S1-0108-3 |
| 26-013 | 2026-01-13 | 103845 | Abebe | 3.5 mm locking screw x 14 mm | Corvantis Ortho | CV-35L-14 | SET |   | 2 | L | 1st TMT | I | SET | CF-LP1 | S1-0108-3 |
| 26-013 | 2026-01-13 | 103845 | Abebe | 3.5 mm locking screw x 16 mm | Corvantis Ortho | CV-35L-16 | SET |   | 2 | L | 1st TMT | I | SET | CF-LP1 | S1-0108-3 |
| 26-013 | 2026-01-13 | 103845 | Abebe | TruLine headless compression screw 4.0 x 36 mm, Ti | Halden Extremity | HX-4036 | H24K3740 | 2029-11-08 | 1 | L | 1st TMT | I | STERILE PK |   |   |
| 26-013 | 2026-01-13 | 103845 | Abebe | Nitinol compression staple 10 x 10 mm | Halden Extremity | HS-1010 | N24-1141 | 2029-11-20 | 1 | L | Hallux proximal phalanx | I | STERILE PK |   |   |
| 26-014 | 2026-01-14 | 103862 | Hughes | 1/3 tubular plate, 6-hole | Corvantis Ortho | CV-TUB-6 | SET |   | 1 | R | Distal fibula | I | SET | CF-AF1 | S1-0107-2 |
| 26-014 | 2026-01-14 | 103862 | Hughes | 3.5 mm cortical screw x 14 mm | Corvantis Ortho | CV-35C-14 | SET |   | 3 | R | Distal fibula | I | SET | CF-AF1 | S1-0107-2 |
| 26-014 | 2026-01-14 | 103862 | Hughes | 3.5 mm cortical screw x 22 mm | Corvantis Ortho | CV-35C-22 | SET |   | 1 | R | Distal fibula | I | SET | CF-AF1 | S1-0107-2 |
| 26-014 | 2026-01-14 | 103862 | Hughes | 4.0 mm cancellous screw, full thread x 16 mm | Corvantis Ortho | CV-40C-16 | SET |   | 2 | R | Distal fibula | I | SET | CF-AF1 | S1-0107-2 |
| 26-015 | 2026-01-15 | 103865 | Gutierrez | K-wire, smooth, 1.6 x 150 mm, SS, sterile | Halden Extremity | HK-16150 | K25B0093 | 2030-02-11 | 2 | R | 2nd and 3rd toe PIPJ | I | STERILE PK |   |   |
| 26-016 | 2026-01-15 | 103870 | Gutierrez | Achilles double-row anchor kit (4 anchors) | Tendrix Surgical | TX-ACH4 | 1042275 | 2028-05-21 | 1 | L | Posterior calcaneus | I | STERILE PK |   |   |
| 26-018 | 2026-01-16 | 103878 | Abebe | 2.7 mm T-plate, right | Corvantis Ortho | CV-27T-R | SET |   | 1 | R | 2nd TMT | I | SET | CF-MF2 | S1-0102-3 |
| 26-018 | 2026-01-16 | 103878 | Abebe | 2.7 mm locking screw x 16 mm | Corvantis Ortho | CV-27L-16 | SET |   | 2 | R | 2nd TMT | I | SET | CF-MF2 | S1-0102-3 |
| 26-018 | 2026-01-16 | 103878 | Abebe | 2.7 mm non-locking screw x 18 mm | Corvantis Ortho | CV-27N-18 | SET |   | 2 | R | 2nd TMT | I | SET | CF-MF2 | S1-0102-3 |
| 26-018 | 2026-01-16 | 103878 | Abebe | Nitinol compression staple 18 x 18 mm | Halden Extremity | HS-1818 | N25-0763 | 2030-07-18 | 1 | R | 3rd TMT | I | STERILE PK |   |   |
| 26-019 | 2026-01-16 | 103883 | Abebe | Medial Lapidus plate, right | Corvantis Ortho | CV-LPM-R | SET |   | 1 | R | 1st TMT | I | SET | CF-LP1 | S1-0113-3 |
| 26-019 | 2026-01-16 | 103883 | Abebe | 3.5 mm locking screw x 14 mm | Corvantis Ortho | CV-35L-14 | SET |   | 2 | R | 1st TMT | I | SET | CF-LP1 | S1-0113-3 |
| 26-019 | 2026-01-16 | 103883 | Abebe | 3.5 mm locking screw x 16 mm | Corvantis Ortho | CV-35L-16 | SET |   | 2 | R | 1st TMT | I | SET | CF-LP1 | S1-0113-3 |
| 26-019 | 2026-01-16 | 103883 | Abebe | TruLine headless compression screw 4.0 x 38 mm, Ti | Halden Extremity | HX-4038 | H24K3769 | 2029-11-11 | 1 | R | 1st TMT | I | STERILE PK |   |   |
| 26-019 | 2026-01-16 | 103883 | Abebe | Synthetic bone void filler, beta-TCP granules, 5 cc | Halden Extremity | HB-TCP5 | B25-3308 | 2028-04-30 | 1 | R | 1st TMT | I | STERILE PK |   |   |
| 26-020 | 2026-01-20 | 103900 | Abebe | Nitinol compression staple 20 x 20 mm | Halden Extremity | HS-2020 | N24-1174 | 2029-11-20 | 1 | L | Calcaneus | I | STERILE PK |   |   |
| 26-022 | 2026-01-21 | 103913 | Hughes | Knotless suture anchor 3.0 mm, PEEK | Tendrix Surgical | TX-A30K | 1039517 | 2028-02-03 | 2 | L | Distal fibula | I | STERILE PK |   |   |
| 26-024 | 2026-01-22 | 103947 | Gutierrez | TruLine headless compression screw 3.0 x 18 mm, Ti | Halden Extremity | HX-3018 | H25C2474 | 2030-03-16 | 1 | R | 1st metatarsal head | I | STERILE PK |   |   |
| 26-024 | 2026-01-22 | 103947 | Gutierrez | TruLine headless compression screw 3.0 x 14 mm, Ti | Halden Extremity | HX-3014 | H24K3011 | 2029-11-05 | 1 | R | 1st metatarsal head | I | STERILE PK |   |   |
| 26-024 | 2026-01-22 | 103947 | Gutierrez | Nitinol compression staple 10 x 10 mm | Halden Extremity | HS-1010 | N25-0741 | 2030-07-18 | 1 | R | Hallux proximal phalanx | I | STERILE PK |   |   |
| 26-027 | 2026-01-23 | 103980 | Abebe | TruLine headless compression screw 7.0 x 75 mm, Ti | Halden Extremity | HX-7075 | H24M5275 | 2029-12-09 | 2 | R | Calcaneus | I | STERILE PK |   |   |
| 26-027 | 2026-01-23 | 103980 | Abebe | Biotenodesis screw 6.0 x 15 mm, biocomposite | Tendrix Surgical | TX-BT6 | 1043310 | 2027-12-14 | 1 | R | Navicular | I | STERILE PK |   |   |
| 26-028 | 2026-01-23 | 103994 | Abebe | Nitinol compression staple 20 x 20 mm | Halden Extremity | HS-2020 | N25-0774 | 2030-07-18 | 1 | R | Calcaneus | I | STERILE PK |   |   |
| 26-029 | 2026-01-26 | 104011 | Gutierrez | ToeLock hammertoe implant, 0 deg, large | Pedimetrix | PD-TL-L0 | PM-25-0418 | 2029-09-30 | 1 | R | 2nd toe PIPJ | I | STERILE PK |   |   |
| 26-030 | 2026-01-26 | 104016 | Gutierrez | ToeLock hammertoe implant, 0 deg, medium | Pedimetrix | PD-TL-M0 | PM-25-0415 | 2029-09-30 | 1 | R | 3rd toe PIPJ | I | STERILE PK |   |   |
| 26-031 | 2026-01-26 | 104027 | Gutierrez | TruLine headless compression screw 3.0 x 18 mm, Ti | Halden Extremity | HX-3018 | H24K3069 | 2029-11-11 | 1 | L | 1st metatarsal head | I | STERILE PK |   |   |
| 26-031 | 2026-01-26 | 104027 | Gutierrez | TruLine headless compression screw 3.0 x 20 mm, Ti | Halden Extremity | HX-3020 | H24K3098 | 2029-11-14 | 1 | L | 1st metatarsal head | I | STERILE PK |   |   |
| 26-032 | 2026-01-27 | 104044 | Abebe | 2.7 mm T-plate, left | Corvantis Ortho | CV-27T-L | SET |   | 1 | L | 2nd TMT | I | SET | CF-MF2 | S1-0116-2 |
| 26-032 | 2026-01-27 | 104044 | Abebe | 2.7 mm locking screw x 16 mm | Corvantis Ortho | CV-27L-16 | SET |   | 2 | L | 2nd TMT | I | SET | CF-MF2 | S1-0116-2 |

… (135 more rows and more columns in the original file)

**Sheet: Tissue Log**

| Rec'd | Rec'd by | Graft | Tissue bank | Product code | Graft ID | Exp | Pkg / temp OK | Storage | Date used | Case # | MRN | Surgeon | Side | Site | Prep solution |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-11-18 | Nguyen | Cancellous chips, freeze-dried, 5 cc | Copper Basin Tissue Bank | CBT-CC05 | CB25-09834-005 | 2029-01-31 | OK | Ambient cab T-1 | 2026-01-13 | 26-013 | 103845 | Abebe | L | 1st TMT joint | 0.9% NaCl irrigation |
| 2025-11-18 | Harris | Cancellous chips, freeze-dried, 10 cc | Copper Basin Tissue Bank | CBT-CC10 | CB25-09834-017 | 2029-01-31 | OK | Ambient cab T-1 | 2026-01-27 | 26-032 | 104044 | Abebe | L | 2nd and 3rd TMT joints | 0.9% NaCl irrigation |
| 2025-11-18 | Harris | Cancellous chips, freeze-dried, 5 cc | Copper Basin Tissue Bank | CBT-CC05 | CB25-09834-023 | 2029-01-31 | OK | Ambient cab T-1 | 2026-02-03 | 26-042 | 104142 | Abebe | R | 1st TMT joint | 0.9% NaCl irrigation |
| 2025-11-18 | Nguyen | DBM putty, 1 cc | Copper Basin Tissue Bank | CBT-DP01 | CB25-09834-029 | 2027-03-31 | OK | Ambient cab T-1 | 2026-02-06 | 26-049 | 104214 | Abebe | R | 1st MTP joint | None |
| 2025-11-18 | Nguyen | Cancellous chips, freeze-dried, 10 cc | Copper Basin Tissue Bank | CBT-CC10 | CB25-09834-032 | 2029-01-31 | OK | Ambient cab T-1 | 2026-02-13 | 26-059 | 104316 | Abebe | R | 2nd and 3rd TMT joints | 0.9% NaCl irrigation |
| 2025-11-18 | Harris | Cancellous chips, freeze-dried, 5 cc | Copper Basin Tissue Bank | CBT-CC05 | CB25-10215-038 | 2029-04-30 | OK | Ambient cab T-1 | 2026-02-19 | 26-066 | 104360 | Gutierrez | R | 1st TMT joint | 0.9% NaCl irrigation |
| 2025-11-18 | Harris | DBM putty, 1 cc | Copper Basin Tissue Bank | CBT-DP01 | CB25-10482-002 | 2027-07-31 | OK | Ambient cab T-1 | 2026-01-13 | 26-012 | 103828 | Abebe | R | 1st MTP joint | None |
| 2025-12-09 | Nguyen | Evans wedge, bicortical, freeze-dried, 10 mm | Copper Basin Tissue Bank | CBT-EW10 | CB25-09834-014 | 2029-01-31 | OK | Ambient cab T-1 | 2026-01-23 | 26-028 | 103994 | Abebe | R | Calcaneus (Evans) | 0.9% NaCl irrigation |
| 2025-12-09 | Harris | DBM putty, 1 cc | Copper Basin Tissue Bank | CBT-DP01 | CB25-09834-044 | 2027-03-31 | OK | Ambient cab T-1 | 2026-02-27 | 26-077 | 104452 | Abebe | R | 1st MTP joint | None |
| 2025-12-09 | Harris | Cancellous chips, freeze-dried, 5 cc | Copper Basin Tissue Bank | CBT-CC05 | CB25-09977-035 | 2029-02-28 | OK | Ambient cab T-1 | 2026-02-17 | 26-062 | 104341 | Abebe | L | 1st TMT joint | 0.9% NaCl irrigation |
| 2025-12-09 | Harris | Cancellous chips, freeze-dried, 5 cc | Copper Basin Tissue Bank | CBT-CC05 | CB25-09977-047 | 2029-02-28 | OK | Ambient cab T-1 | 2026-02-27 | 26-078 | 104469 | Abebe | L | 1st TMT joint | 0.9% NaCl irrigation |
| 2025-12-09 | Nguyen | Evans wedge, bicortical, freeze-dried, 10 mm | Copper Basin Tissue Bank | CBT-EW10 | CB25-10215-041 | 2029-04-30 | OK | Ambient cab T-1 | 2026-02-20 | 26-068 | 104379 | Abebe | R | Calcaneus (Evans) | 0.9% NaCl irrigation |
| 2025-12-16 | Harris | Cancellous chips, freeze-dried, 10 cc | Copper Basin Tissue Bank | CBT-CC10 | CB25-10215-008 | 2029-04-30 | OK | Ambient cab T-1 | 2026-01-16 | 26-018 | 103878 | Abebe | R | 2nd and 3rd TMT joints | 0.9% NaCl irrigation |
| 2026-01-13 | Harris | Evans wedge, bicortical, freeze-dried, 10 mm | Copper Basin Tissue Bank | CBT-EW10 | CB25-09834-011 | 2029-01-31 | OK | Ambient cab T-1 | 2026-01-20 | 26-020 | 103900 | Abebe | L | Calcaneus (Evans) | 0.9% NaCl irrigation |
| 2026-01-13 | Harris | Evans wedge, bicortical, freeze-dried, 8 mm | Copper Basin Tissue Bank | CBT-EW08 | CB25-09977-031 | 2029-02-28 | OK | Ambient cab T-1 | 2026-03-10 | 26-093 | 104812 | Abebe | R | Calcaneus (Evans) | 0.9% NaCl irrigation |
| 2026-01-13 | Nguyen | Cancellous chips, freeze-dried, 5 cc | Copper Basin Tissue Bank | CBT-CC05 | CB25-10215-020 | 2029-04-30 | OK | Ambient cab T-1 | 2026-01-30 | 26-039 | 104114 | Abebe | L | 1st TMT joint | 0.9% NaCl irrigation |
| 2026-01-13 | Harris | Cancellous chips, freeze-dried, 5 cc | Copper Basin Tissue Bank | CBT-CC05 | CB25-10482-017 | 2029-06-30 | OK | Ambient cab T-1 | 2026-03-03 | 26-082 | 104655 | Abebe | L | 1st TMT joint | 0.9% NaCl irrigation |
| 2026-01-13 | Nguyen | Cancellous chips, freeze-dried, 5 cc | Copper Basin Tissue Bank | CBT-CC05 | CB25-10482-026 | 2029-06-30 | OK | Ambient cab T-1 | 2026-02-05 | 26-046 | 104178 | Gutierrez | R | 1st TMT joint | 0.9% NaCl irrigation |
| 2026-01-13 | Harris | Cancellous chips, freeze-dried, 10 cc | Copper Basin Tissue Bank | CBT-CC10 | CB25-10482-044 | 2029-06-30 | OK | Ambient cab T-1 | 2026-03-13 | 26-101 | 104588 | Abebe | L | 2nd and 3rd TMT joints | 0.9% NaCl irrigation |
| 2026-02-10 | Nguyen | DBM putty, 1 cc | Copper Basin Tissue Bank | CBT-DP01 | CB25-11120-006 | 2027-10-31 | OK | Ambient cab T-1 | 2026-03-03 | 26-083 | 104790 | Abebe | R | 1st MTP joint | None |
| 2026-02-10 | Nguyen | DBM putty, 1 cc | Copper Basin Tissue Bank | CBT-DP01 | CB25-11120-007 | 2027-10-31 | OK | Ambient cab T-1 |   |   |   |   |   |   |   |
| 2026-02-10 | Nguyen | Amniotic membrane, dehydrated, 2 x 2 cm | Velamen Biologics | VB-AM22 | VB-2509-00288 | 2030-08-31 | OK | Ambient cab T-2 |   |   |   |   |   |   |   |
| 2026-02-10 | Nguyen | Amniotic membrane, dehydrated, 2 x 4 cm | Velamen Biologics | VB-AM24 | VB-2509-00317 | 2030-08-31 | OK | Ambient cab T-2 | 2026-03-12 | 26-100 | 104315 | Gutierrez | R | Posterior tibial nerve | None |
| 2026-02-24 | Harris | Evans wedge, bicortical, freeze-dried, 10 mm | Copper Basin Tissue Bank | CBT-EW10 | CB25-11354-012 | 2029-09-30 | OK | Ambient cab T-1 | 2026-03-10 | 26-093 | 104812 | Abebe | R | Calcaneus (Evans) | 0.9% NaCl irrigation |
| 2026-02-24 | Harris | Evans wedge, bicortical, freeze-dried, 10 mm | Copper Basin Tissue Bank | CBT-EW10 | CB25-11354-013 | 2029-09-30 | OK | Ambient cab T-1 |   |   |   |   |   |   |   |
| 2026-02-24 | Harris | Cotton wedge, bicortical, freeze-dried, 6 mm | Copper Basin Tissue Bank | CBT-CW06 | CB25-11354-027 | 2029-09-30 | OK | Ambient cab T-1 | 2026-03-10 | 26-093 | 104812 | Abebe | R | Medial cuneiform (Cotton) | 0.9% NaCl irrigation |
| 2026-02-24 | Harris | Cancellous chips, freeze-dried, 5 cc | Copper Basin Tissue Bank | CBT-CC05 | CB25-11402-019 | 2029-10-31 | OK | Ambient cab T-1 |   |   |   |   |   |   |   |
| 2026-03-05 | Harris | Semitendinosus tendon, frozen | Copper Basin Tissue Bank | CBT-STF | CB25-12061-003 | 2030-11-30 | OK, dry ice | Freezer F-1 | 2026-03-13 | 26-103 | 104747 | Abebe | R | Peroneus brevis | 0.9% NaCl irrigation |
| 2026-03-10 | Harris | Cancellous chips, freeze-dried, 5 cc | Copper Basin Tissue Bank | CBT-CC05 | CB25-11402-022 | 2029-10-31 | OK | Ambient cab T-1 |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Lists**

| Procedure names | Anesthesia | Surgeons | Staff | Set ID | Tissue bank tracing address |
|---|---|---|---|---|---|
| Amputation, toe | General | Winona Gutierrez, DPM | Debra Nguyen, RN, CNOR | CF-LP1  Corvantis Lapidus Plating Set | Copper Basin Tissue Bank, Donor Records, 2270 W. Copper Queen Way, Tucson, AZ 85745. Fax (520) 555-0122 |
| Arthrodesis, 1st MTP joint | General + block | Sandra Abebe, DPM | Chidi Harris, RN | CF-MF1  Corvantis Forefoot/Midfoot 2.7 Set #1 | Velamen Biologics, Tissue Tracking, 880 Harbor Mill Rd., Suite 4, San Marcos, CA 92069. Fax (760) 555-0177 |
| Arthrodesis, 1st TMT joint (Lapidus) | MAC + block | Vincent Hughes, DPM | Jason Tidwell, CRNA | CF-MF2  Corvantis Forefoot/Midfoot 2.7 Set #2 |   |
| Arthrodesis, PIP joint, lesser toe(s) | MAC + local |   | John Smith, CST | CF-AF1  Corvantis Ankle Fracture Set |   |
| Arthrodesis, TMT joint(s), lesser | Local |   | Brandon Sims, CST |   |   |
| Arthrodesis, subtalar joint |   |   | Jean Mitchell, Administrator |   |   |
| Arthroereisis, subtalar, with implant |   |   |   |   |   |
| Arthroplasty, 1st MTP joint, with implant |   |   |   |   |   |
| Arthroplasty, PIP joint, lesser toe(s) |   |   |   |   |   |
| Arthroscopy, ankle, with debridement |   |   |   |   |   |
| Bunionectomy, distal 1st metatarsal osteotomy (chevron type) |   |   |   |   |   |
| Cheilectomy, 1st MTP joint |   |   |   |   |   |
| Excision, ganglion or soft tissue mass |   |   |   |   |   |
| Excision, interdigital neuroma |   |   |   |   |   |
| Exostectomy, posterior calcaneus |   |   |   |   |   |
| Exostectomy, toe or metatarsal |   |   |   |   |   |
| Fasciotomy, plantar |   |   |   |   |   |
| Incision and drainage, foot |   |   |   |   |   |
| Lengthening, Achilles tendon |   |   |   |   |   |
| Lengthening, gastrocnemius aponeurosis (recession) |   |   |   |   |   |
| ORIF, ankle, bimalleolar |   |   |   |   |   |
| ORIF, ankle, lateral malleolus |   |   |   |   |   |
| ORIF, distal tib-fib syndesmosis |   |   |   |   |   |
| ORIF, metatarsal fracture |   |   |   |   |   |
| Osteotomy, calcaneus, lateral column lengthening |   |   |   |   |   |
| Osteotomy, calcaneus, medial displacement |   |   |   |   |   |
| Osteotomy, lesser metatarsal, shortening |   |   |   |   |   |
| Osteotomy, medial cuneiform, opening wedge |   |   |   |   |   |
| Osteotomy, proximal phalanx, hallux |   |   |   |   |   |
| Reconstruction, peroneal tendon, with graft |   |   |   |   |   |
| Release, tarsal tunnel |   |   |   |   |   |
| Removal of hardware |   |   |   |   |   |
| Repair, Achilles tendon, with detachment and reattachment |   |   |   |   |   |
| Repair, lateral ankle ligaments |   |   |   |   |   |
| Repair, peroneal tendon(s) |   |   |   |   |   |
| Transfer, FDL tendon to navicular |   |   |   |   |   |

## Tissue\_Tracing\_Forms\_Mar02-13\_2026.pdf

[Open the file](output/Tissue_Tracing_Forms_Mar02-13_2026.pdf) · PDF, 249 KB

```
--- page 1 of 8 ---
Papago Foot & Ankle Surgery Center
4415 E. Thomas Rd., Suite 130, Phoenix, AZ 85018   Tel (602) 555-0148   Fax (602) 555-0149
TISSUE TRACING FORM
One form per graft opened. Return to the tissue bank.
Return to
Tissue bank
Copper Basin Tissue Bank
Address / fax
Donor Records, 2270 W. Copper Queen Way, Tucson, AZ 85745. Fax (520) 555-0122
1. Graft
Graft type
Cancellous chips, freeze-dried, 5 cc
Product code
CBT-CC05
Graft ID
CB25-10482-017
Expiration date
06/30/2029
Date received
01/13/2026
2. Recipient and procedure
MRN (no names)
104655
Sex
F
Date of birth
09/09/1987
Date of surgery
03/03/2026
Surgeon
Sandra Abebe, DPM
Case #
26-082
Procedure performed
Arthrodesis, 1st TMT joint (Lapidus)
Side
Left
Anatomic site
1st TMT joint
3. Preparation
Solution
0.9% NaCl irrigation
Lot / exp
Y527714 / 08/31/2027
Start time
08:12
Ready time
08:42
Prepared by
Brandon Sims, CST
4. Disposition
Check one
 Implanted      
 Opened, not implanted, discarded      
 Returned unopened
☒
☐
☐
Reason if not implanted
N/A
Complications at time of 
surgery
None
5. Completed by
Name / title
Brandon Sims, CST
Date
03/16/2026
RN review (signature)
Date
PFASC Form 224 rev 01/2025

--- page 2 of 8 ---
Papago Foot & Ankle Surgery Center
4415 E. Thomas Rd., Suite 130, Phoenix, AZ 85018   Tel (602) 555-0148   Fax (602) 555-0149
TISSUE TRACING FORM
One form per graft opened. Return to the tissue bank.
Return to
Tissue bank
Copper Basin Tissue Bank
Address / fax
Donor Records, 2270 W. Copper Queen Way, Tucson, AZ 85745. Fax (520) 555-0122
1. Graft
Graft type
DBM putty, 1 cc
Product code
CBT-DP01
Graft ID
CB25-11120-006
Expiration date
10/31/2027
Date received
02/10/2026
2. Recipient and procedure
MRN (no names)
104790
Sex
M
Date of birth
12/30/1964
Date of surgery
03/03/2026
Surgeon
Sandra Abebe, DPM
Case #
26-083
Procedure performed
Arthrodesis, 1st MTP joint
Side
Right
Anatomic site
1st MTP joint
3. Preparation
Solution
None, used as supplied
Lot / exp
N/A
Start time
N/A
Ready time
N/A
Prepared by
John Smith, CST
4. Disposition
Check one
 Implanted      
 Opened, not implanted, discarded      
 Returned unopened
☒
☐
☐
Reason if not implanted
N/A
Complications at time of 
surgery
None
5. Completed by
Name / title
Brandon Sims, CST
Date
03/16/2026
RN review (signature)
Date
PFASC Form 224 rev 01/2025

--- page 3 of 8 ---
Papago Foot & Ankle Surgery Center
4415 E. Thomas Rd., Suite 130, Phoenix, AZ 85018   Tel (602) 555-0148   Fax (602) 555-0149
TISSUE TRACING FORM
One form per graft opened. Return to the tissue bank.
Return to
Tissue bank
Copper Basin Tissue Bank
Address / fax
Donor Records, 2270 W. Copper Queen Way, Tucson, AZ 85745. Fax (520) 555-0122
1. Graft
Graft type
Evans wedge, bicortical, freeze-dried, 8 mm
Product code
CBT-EW08
Graft ID
CB25-09977-031
Expiration date
02/28/2029
Date received
01/13/2026
2. Recipient and procedure
MRN (no names)
104812
Sex
M
Date of birth
06/23/2010
Date of surgery
03/10/2026
Surgeon
Sandra Abebe, DPM
Case #
26-093
Procedure performed
Osteotomy, calcaneus, lateral column lengthening; Osteotomy, medial cuneiform, opening 
wedge; Lengthening, Achilles tendon
Side
Right
Anatomic site
Calcaneus (Evans)
3. Preparation
Solution
0.9% NaCl irrigation
Lot / exp
Y527714 / 08/31/2027
Start time
08:06
Ready time
08:36
Prepared by
John Smith, CST
4. Disposition
Check one
 Implanted      
 Opened, not implanted, discarded      
 Returned unopened
☐
☒
☐
Reason if not implanted
Trialed, too small. Discarded. 10 mm Evans wedge CB25-11354-012 implanted instead.
Complications at time of 
surgery
None
5. Completed by
Name / title
Brandon Sims, CST
Date
03/16/2026
RN review (signature)
Date
PFASC Form 224 rev 01/2025

--- page 4 of 8 ---
Papago Foot & Ankle Surgery Center
4415 E. Thomas Rd., Suite 130, Phoenix, AZ 85018   Tel (602) 555-0148   Fax (602) 555-0149
TISSUE TRACING FORM
One form per graft opened. Return to the tissue bank.
Return to
Tissue bank
Copper Basin Tissue Bank
Address / fax
Donor Records, 2270 W. Copper Queen Way, Tucson, AZ 85745. Fax (520) 555-0122
1. Graft
Graft type
Evans wedge, bicortical, freeze-dried, 10 mm
Product code
CBT-EW10
Graft ID
CB25-11354-012
Expiration date
09/30/2029
Date received
02/24/2026
2. Recipient and procedure
MRN (no names)
104812
Sex
M
Date of birth
06/23/2010
Date of surgery
03/10/2026
Surgeon
Sandra Abebe, DPM
Case #
26-093
Procedure performed
Osteotomy, calcaneus, lateral column lengthening; Osteotomy, medial cuneiform, opening 
wedge; Lengthening, Achilles tendon
Side
Right
Anatomic site
Calcaneus (Evans)
3. Preparation
Solution
0.9% NaCl irrigation
Lot / exp
Y527714 / 08/31/2027
Start time
08:38
Ready time
09:08
Prepared by
John Smith, CST
4. Disposition
Check one
 Implanted      
 Opened, not implanted, discarded      
 Returned unopened
☒
☐
☐
Reason if not implanted
N/A
Complications at time of 
surgery
None
5. Completed by
Name / title
Brandon Sims, CST
Date
03/16/2026
RN review (signature)
Date
PFASC Form 224 rev 01/2025

--- page 5 of 8 ---
Papago Foot & Ankle Surgery Center
4415 E. Thomas Rd., Suite 130, Phoenix, AZ 85018   Tel (602) 555-0148   Fax (602) 555-0149
TISSUE TRACING FORM
One form per graft opened. Return to the tissue bank.
Return to
Tissue bank
Copper Basin Tissue Bank
Address / fax
Donor Records, 2270 W. Copper Queen Way, Tucson, AZ 85745. Fax (520) 555-0122
1. Graft
Graft type
Cotton wedge, bicortical, freeze-dried, 6 mm
Product code
CBT-CW06
Graft ID
CB25-11354-027
Expiration date
09/30/2029
Date received
02/24/2026
2. Recipient and procedure
MRN (no names)
104812
Sex
M
Date of birth
06/23/2010
Date of surgery
03/10/2026
Surgeon
Sandra Abebe, DPM
Case #
26-093
Procedure performed
Osteotomy, calcaneus, lateral column lengthening; Osteotomy, medial cuneiform, opening 
wedge; Lengthening, Achilles tendon
Side
Right
Anatomic site
Medial cuneiform (Cotton)
3. Preparation
Solution
0.9% NaCl irrigation
Lot / exp
Y527714 / 08/31/2027
Start time
08:38
Ready time
09:08
Prepared by
John Smith, CST
4. Disposition
Check one
 Implanted      
 Opened, not implanted, discarded      
 Returned unopened
☒
☐
☐
Reason if not implanted
N/A
Complications at time of 
surgery
None
5. Completed by
Name / title
Brandon Sims, CST
Date
03/16/2026
RN review (signature)
Date
PFASC Form 224 rev 01/2025

--- page 6 of 8 ---
Papago Foot & Ankle Surgery Center
4415 E. Thomas Rd., Suite 130, Phoenix, AZ 85018   Tel (602) 555-0148   Fax (602) 555-0149
TISSUE TRACING FORM
One form per graft opened. Return to the tissue bank.
Return to
Tissue bank
Velamen Biologics
Address / fax
Tissue Tracking, 880 Harbor Mill Rd., Suite 4, San Marcos, CA 92069. Fax (760) 555-0177
1. Graft
Graft type
Amniotic membrane, dehydrated, 2 x 4 cm
Product code
VB-AM24
Graft ID
VB-2509-00317
Expiration date
08/31/2030
Date received
02/10/2026
2. Recipient and procedure
MRN (no names)
104315
Sex
F
Date of birth
06/30/1975
Date of surgery
03/12/2026
Surgeon
Winona Gutierrez, DPM
Case #
26-100
Procedure performed
Release, tarsal tunnel
Side
Right
Anatomic site
Posterior tibial nerve
3. Preparation
Solution
None, used as supplied
Lot / exp
N/A
Start time
N/A
Ready time
N/A
Prepared by
Brandon Sims, CST
4. Disposition
Check one
 Implanted      
 Opened, not implanted, discarded      
 Returned unopened
☒
☐
☐
Reason if not implanted
N/A
Complications at time of 
surgery
None
5. Completed by
Name / title
Brandon Sims, CST
Date
03/16/2026
RN review (signature)
Date
PFASC Form 224 rev 01/2025

--- page 7 of 8 ---
Papago Foot & Ankle Surgery Center
4415 E. Thomas Rd., Suite 130, Phoenix, AZ 85018   Tel (602) 555-0148   Fax (602) 555-0149
TISSUE TRACING FORM
One form per graft opened. Return to the tissue bank.
Return to
Tissue bank
Copper Basin Tissue Bank
Address / fax
Donor Records, 2270 W. Copper Queen Way, Tucson, AZ 85745. Fax (520) 555-0122
1. Graft
Graft type
Cancellous chips, freeze-dried, 10 cc
Product code
CBT-CC10
Graft ID
CB25-10482-044
Expiration date
06/30/2029
Date received
01/13/2026
2. Recipient and procedure
MRN (no names)
104588
Sex
M
Date of birth
05/16/1968
Date of surgery
03/13/2026
Surgeon
Sandra Abebe, DPM
Case #
26-101
Procedure performed
Arthrodesis, TMT joint(s), lesser
Side
Left
Anatomic site
2nd and 3rd TMT joints
3. Preparation
Solution
0.9% NaCl irrigation
Lot / exp
Y527714 / 08/31/2027
Start time
08:30
Ready time
09:00
Prepared by
John Smith, CST
4. Disposition
Check one
 Implanted      
 Opened, not implanted, discarded      
 Returned unopened
☒
☐
☐
Reason if not implanted
N/A
Complications at time of 
surgery
None
5. Completed by
Name / title
Brandon Sims, CST
Date
03/16/2026
RN review (signature)
Date
PFASC Form 224 rev 01/2025

--- page 8 of 8 ---
Papago Foot & Ankle Surgery Center
4415 E. Thomas Rd., Suite 130, Phoenix, AZ 85018   Tel (602) 555-0148   Fax (602) 555-0149
TISSUE TRACING FORM
One form per graft opened. Return to the tissue bank.
Return to
Tissue bank
Copper Basin Tissue Bank
Address / fax
Donor Records, 2270 W. Copper Queen Way, Tucson, AZ 85745. Fax (520) 555-0122
1. Graft
Graft type
Semitendinosus tendon, frozen
Product code
CBT-STF
Graft ID
CB25-12061-003
Expiration date
11/30/2030
Date received
03/05/2026
2. Recipient and procedure
MRN (no names)
104747
Sex
F
Date of birth
08/29/1984
Date of surgery
03/13/2026
Surgeon
Sandra Abebe, DPM
Case #
26-103
Procedure performed
Reconstruction, peroneal tendon, with graft
Side
Right
Anatomic site
Peroneus brevis
3. Preparation
Solution
0.9% NaCl irrigation
Lot / exp
Y527714 / 08/31/2027
Start time
13:22
Ready time
13:57
Prepared by
John Smith, CST
4. Disposition
Check one
 Implanted      
 Opened, not implanted, discarded      
 Returned unopened
☒
☐
☐
Reason if not implanted
N/A
Complications at time of 
surgery
None
5. Completed by
Name / title
Brandon Sims, CST
Date
03/16/2026
RN review (signature)
Date
PFASC Form 224 rev 01/2025
```
