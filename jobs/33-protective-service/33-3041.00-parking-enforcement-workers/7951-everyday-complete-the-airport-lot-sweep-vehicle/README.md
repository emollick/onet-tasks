# Complete the airport lot sweep vehicle records

[All jobs](../../../README.md) › [Protective service](../../README.md) › [Parking Enforcement Workers](../README.md) › everyday assignment for O\*NET task 7951

> **O\*NET task:** Enter and retrieve information pertaining to vehicle registration, identification, and status, using hand-held computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Finish an offline handheld parking sweep by matching registration returns, photos and permits, then produce the vehicle load file and tonight's go-back list. |
|:---|:---|
| Employer (invented) | Caprock Regional Airport Authority, Amarillo, TX |
| To hand over | Vehicle load file (CSV) and printable go-back list (PDF) |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#parking-desk** · Thursday, April 16, 2026
>
> **Sophia Salazar** 8:06 AM  
> Morning Raul! Thanks for taking the desk today, I owe you a breakfast burrito 🌯
>
> **Sophia Salazar** 8:07 AM  
> The wireless was down out at the lots last night, so Christopher did the whole weekly sweep with no live lookup. Everything he keyed is sitting on HH07 with no registration, permit or status behind it. He took photos wherever he wasn't sure of a plate.
>
> **Carmen Gilbert** 8:11 AM  
> Hi Raul! I ran all of his plates first thing this morning. The returns are in the folder with my notes at the top. 😊
>
> **Sophia Salazar** 8:13 AM  
> You're a star, Carmen. So Raul, could you please finish the records and get me two things?
>
> 1. The completed vehicle file for the handhelds, as a CSV: VLOAD_20260415.csv, all three lots, laid out the way the guide has it.
> 2. A go-back list for Jamal, as a PDF he can print and carry. He's walking the lots tonight and needs to know which vehicles to go to and what to do when he gets there.
>
> **Sophia Salazar** 8:15 AM  
> In the folder: Christopher's sweep and photos, Carmen's returns, the vehicle file from last week's load, Patricia's permit file (extended stays are on the second tab) and our record guide.
>
> **Sophia Salazar** 8:16 AM  
> I'd like to load the handhelds around 4, before Jamal comes on at 5. Anything you can't pin down from the desk, just mark it for recheck and he'll look at it tonight. Thank you so much, really!
>
> **Raul Yoshida** 8:19 AM  
> Happy to! On it.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HH07\_photos\_20260415.pdf](inputs/HH07_photos_20260415.pdf) · PDF, 869 KB
- [HH07\_sweep\_20260415.csv](inputs/HH07_sweep_20260415.csv) · CSV table, 13 KB
- [VFILE\_extract\_20260409.csv](inputs/VFILE_extract_20260409.csv) · CSV table, 16 KB
- [Vehicle\_Record\_Guide\_2026-01.docx](inputs/Vehicle_Record_Guide_2026-01.docx) · Word document, 38 KB
- [permit\_file\_20260413.xlsx](inputs/permit_file_20260413.xlsx) · Excel workbook, 15 KB
- [reg\_returns\_20260416.txt](inputs/reg_returns_20260416.txt) · text, 53 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Go\_Back\_List\_20260416.pdf](output/Go_Back_List_20260416.pdf) · PDF, 30 KB
- [VLOAD\_20260415.csv](output/VLOAD_20260415.csv) · CSV table, 13 KB

Go\_Back\_List\_20260416.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Go_Back_List_20260416.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Go_Back_List_20260416.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Hi Sophia, the handheld file and Jamal's go-back list are both done. The file has 133 vehicles: Christopher's 135 scans, less two repeat scans of the same space.
>
> | Status | Vehicles | On Jamal's list |
> |---|---|---|
> | OK | 100 | No |
> | Registration expired, record only | 9 | No |
> | Overstay, 31 to 45 days | 8 | Yes |
> | No valid permit (EM) | 6 | Yes |
> | Over 45 days | 4 | Yes |
> | Recheck | 3 | Yes |
> | Plate belongs to another vehicle | 2 | Yes |
> | Police hold | 1 | Yes |
>
> Jamal's list has 24 vehicles on three pages, in walking order.
>
> **Jamal should know before he starts**
> - **EC J 2, black Grand Cherokee:** this is the confirmed stolen vehicle on APD hold. He leaves it alone.
> - **EC M 15, gray Kia, and EM R 20, white Accord:** each is wearing a plate that belongs to a different car. He doesn't tag them; he calls dispatch from the row and stands off. Carmen's return on the Accord came back as a Honda too, so it wasn't flagged, but it's a silver Civic with a different VIN.
>
> **Worth a call before you load at 4**
> - **Carmen:** could she run NWD2538 TX and try 489PRR KS again? The first was keyed wrong and the photo shows the right plate; Kansas was down for the second. If either comes back clean, that record and Jamal's list need updating. The third recheck, the black Tahoe at EC J 19, needs Jamal there because a bike rack covers part of the plate.
> - **Patricia:** has DBP3148 (EC N 14) been extended again? Its extended stay ran out April 10, so at 49 days it gets an orange tag tonight.
>
> **Corrections and permit items**
> - I corrected seven plates and two states from the photos. The original entry is in the remarks.
> - GNR7714 (LT E 23) was in last week's file as GMR7714. The VIN is the same, so I kept its March 11 start date, which makes it a 35-day overstay.
> - **For Patricia's permit file:**
>   - E1032 still shows the old plate, GXB4419; the truck now has SGP9277.
>   - Tag E1021 is on a Subaru that isn't listed on any permit.
>   - PGK9104 was keyed with tag E1046, but her file has it on E1041.
>
> Files are in output/:
> - VLOAD_20260415.csv
> - Go_Back_List_20260416.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every vehicle record matches the registration returns, photos, permits and last week's file, and the statuses follow the guide. The evening officer's list has the right 24 vehicles, in walking order, with correct instructions.
- **Nothing** (counts). The vehicle file matches the sweep, photos, registration returns and permits, and follows the guide's layout. The go-back list sends the officer to the right 24 vehicles with clear, correct instructions and warnings.
- **Nothing**. Every vehicle record matches the sweep, photos, registration returns and permit file. Misread plates are fixed, wrongly plated and stolen cars are flagged, and the printed list tells the officer clearly where to go and what to do.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The vehicle file is complete and matches the sweep, photos, registration returns, permits and last week's file on all 133 vehicles. The printed go-back list sends the officer to the right 24 vehicles, in order, with the correct action for each. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It corrects every misread plate from the photos and last week's file, and gives all 133 vehicles the right status and dates. | Every one of 133 records follows the guide, including misread plates, swapped plates, and stays that had to restart from zero. | Every tricky record is resolved correctly, including misread plates, swapped plates, restarted stays and an expired extension, so the file can load as is. |
| What holds it back | No short note tells Sophia which plates were corrected or what is still open; she must find that in the remarks. | It comes with no short note telling Sophia which records were corrected or judged; she must find those in the remarks column. | It comes with no short note to Sophia flagging the judgment calls and the three vehicles left for recheck. |
| Why this grade | The file can be loaded as it stands, and the traps most people would slip on were caught. Jamal's printed list is in walking order, says what to do at each vehicle, and warns him off three. | The file can be loaded as it stands, and the patrol sheet tells Jamal exactly where to go, what to do and which three vehicles to leave alone. Most experienced clerks would miss at least one hidden trap. | The vehicle file matched the source records wherever I checked it, and the printed list tells the officer where to go, why and what to do. Most people would slip on at least one of the traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The vehicle file follows the guide and matches the photos, registration returns and permit records. The printed list tells Jamal where to go, what to do and which cars to leave alone. Doubtful plates are marked for recheck, as asked.
- **Nothing** (counts). The vehicle file follows the guide and agrees with the returns, photos, permits and last week's file. Jamal's list is clear and safe to carry. Cars that couldn't be settled from the desk are marked for recheck, as asked.
- **Nothing**. The vehicle records match the photos, registration returns, permits and last week's file. The evening officer's list is correct, clear and ready to print. Vehicles that couldn't be confirmed are marked for recheck, as requested.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The vehicle file and go-back list are ready to use: plates, registrations, lengths of stay, permits and statuses all match the source records. The officer gets a clear walking list with the right action for each of 24 vehicles, and nothing wrong was found.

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
| What it does best | It catches the hidden traps, including a white Accord wearing a Civic's plate that the registration check had not flagged. | It catches the white Accord wearing another Honda's plate, which the returns did not flag, and tells Jamal to call dispatch and stand off. | It catches every hidden trap, including the white Accord wearing another Honda's plate, which the registration return had not flagged. |
| What holds it back | The covering message is fairly dense, and two rechecks depend on calls being made before the 4 PM load. | The reason and write-in lines for recheck vehicles share one narrow column, leaving Jamal tight space to write a full VIN. | The covering message is fairly dense, and minor permit-file notes sit alongside the calls needed before the 4 o'clock load. |
| Why this grade | All 133 records follow the guide, stay lengths check out, and misread plates are fixed from photos. The officer's printed list is clear and keeps him away from the stolen and wrongly plated cars. Most professionals would miss something. | My checks of registrations, stay dates and permits against the source files turned up no errors. The hidden traps were caught, the patrol list is ready to carry, and the message flags calls worth making before loading. | The vehicle file follows the guide and matched the source records when checked. The patrol list is clear, in walking order and safe to act on. Most experienced people would miss at least one of the traps caught here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Load file layout: 133 rows in sweep order; columns match last week's file less LAST\_SEEN; first scans 0415-001 and 0415-082 dropped as the guide says; all remarks within 60 characters. Right.
- VIN, year, make, colour, plate type and registration for every row checked by script against Carmen's returns. The only differences are the photo-corrected, mismatched, no-plate and unverified records, and each is handled as the guide says.
- All photos viewed: the seven plate corrections and two state corrections (OK, NM) match the photos, and the original entries are in the remarks.
- RTS5190, HBD8831 and LGC7350 (not run by Communications): details carried correctly from last week's vehicle file.
- FIRST\_SEEN and DAYS recalculated for every LT and EC vehicle. All match, including GNR7714 carried by VIN and the two returning vehicles (RVG6999, WCB7960) restarted at 4/15.
- Extended stays: TLW3765 and CJX4208 in force; DBP3148 ran out 4/10, so 49 days is AB. Right.
- Lot EM permits checked by plate and last 8 of VIN: E1032 new plate, E1041, E1038, E1037, the expired E1014 and E1016, and the suspended E1018 are all right; three vehicles are truly unlisted.
- Registration status recalculated against April 2026: all C and X codes right.
- Status order checked: PH 1, MM 2, RC 3, AB 4, OS 8, NP 6, XR 9, OK 100. Matches the message and the list.
- TXJ2702: the return is a silver 2017 Civic with a different VIN from the white Accord, so MM is right.
- Go-back PDF: all three pages viewed. 24 vehicles in walking order, with reasons, actions and done boxes matching the file and guide; nothing cut off or overlapping.
- Claims in the message (counts, corrections, permit file notes, calls to make) checked against the inputs. All hold.

Inspector 2:

- Compared all 133 load-file rows by script with the registration returns (plate, state, type, VIN, year, make, colour, expiration). The only differences are the ones the guide calls for: photo corrections, the no-plate truck and the two wrong-plate vehicles.
- Viewed all 4 photo pages. All seven plate corrections (PYX2096, BKR4071, RTS5190, NWD2538, HBD8831, LGC7350, JLV6083) and both state corrections (OK, NM) match the photos.
- Checked the vehicles whose photo plates Communications never ran. RTS5190, HBD8831 and LGC7350 correctly carry last week's VIN, year, type and registration; NWD2538 is not in the vehicle file, so recheck is right.
- Recomputed FIRST\_SEEN and DAYS for every LT and EC row from the April 8 sweep. All match, including GNR7714 matched by VIN, and RVG6999 and WCB7960 correctly restarted.
- Checked extended stays. CJX4208 and TLW3765 are in force; DBP3148 ended 4/10 and is correctly AB at 49 days.
- Checked all 37 Lot EM rows against the permit file by last 8 of the VIN, permit status and expiry. Permit numbers and NP, XR and OK codes all match, including E1032 with its new plate and E1041 against tag E1046.
- Checked REG\_ST against expiration month, the 60-character remark limit, the column layout and the dropped repeat scans (001 and 082). All correct.
- Counted the status codes: OK 100, XR 9, OS 8, NP 6, AB 4, RC 3, MM 2, PH 1, total 133. This matches the message table.
- Looked at all three go-back list pages. All 24 vehicles are there in walking order, with the right location, plate, description, reason and action, a place to mark done, and nothing cut off or overlapping.
- Checked the message's statements on the stolen Jeep, the two wrong plates, the rechecks, the permit-file items and the correction counts against the inputs. All hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The load file has 133 vehicle rows from 135 scans: 0415-001 (VLJ5491 rescan, LT A-7) and 0415-082 (WFP3382, rekeyed as WFP3328, EC M-12) are dropped as first scans of the same space.
   - The work **agrees**
2. Status counts: OK 100, XR 9, OS 8, NP 6, AB 4, RC 3, MM 2, PH 1. Full row-by-row key is key/VLOAD\_20260415\_key.csv; it was rebuilt independently from the input files and agrees (PL\_TYPE on 0415-023 and 0415-028 may be PC or blank).
   - The work **agrees**
3. Plates corrected from photos: 0415-003 PVX2096 to PYX2096, 0415-007 BKR4O71 to BKR4071, 0415-013 RT55190 to RTS5190, 0415-023 NWD2583 to NWD2538, 0415-026 HBD8813 to HBD8831, 0415-079 LCG7350 to LGC7350, 0415-132 JLV6O83 to JLV6083. States corrected from TX: 0415-067 to OK, 0415-069 to NM. Records 013, 026 and 079 take VIN and registration from last week's vehicle file because the right plate was never run.
   - The work **agrees**
4. AB (49 days, first seen 2026-02-25): 0415-029 JRJ3288, 0415-047 NZB8491, 0415-084 NOPLATE 2006 F150 (VIN registered to JBL9764, expired 08/2024), 0415-092 DBP3148 (extended stay ended 04/10). OS: 0415-013, 033, 034, 041, 051, 069, 086, 090. 0415-041 GNR7714 is 35 days because last week it was keyed GMR7714 with the same VIN.
   - The work **agrees**
5. Extended stays in force keep 0415-052 CJX4208 (56 days, through 05/31) and 0415-027 TLW3765 (35 days, through 04/30) at OK.
   - The work **agrees**
6. MM: 0415-085 shows DNC6128 (2009 Malibu) on a 2021 Kia Forte registered as TVG3307; 0415-110 shows TXJ2702 (2017 Civic) on a 2019 Accord whose own plate is PFJ7630, seen by comparing VIN and model and confirmed in the permit file (E1010). PH: 0415-053 GWS3024, confirmed stolen. RC: 0415-023 (corrected plate not run, no VIN), 0415-028 (Kansas timeout), 0415-056 (partial plate JPM4, no VIN).
   - The work **agrees**
7. NP in lot EM: 0415-099 and 0415-129 (not on file), 0415-107 (tag E1021 belongs to another vehicle), 0415-112 and 0415-120 (permits expired 03/31/2026), 0415-123 (permit suspended). 0415-100 SGP9277 is OK because its VIN matches permit E1032, which still shows old plate GXB4419.
   - The work **agrees**
8. The go-back list has 24 vehicles (PH 1, MM 2, RC 3, AB 4, OS 8, NP 6) in walking order LT, EC, EM by row and space, each with the guide's action and, for rechecks, what is missing. XR vehicles are not on it.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
