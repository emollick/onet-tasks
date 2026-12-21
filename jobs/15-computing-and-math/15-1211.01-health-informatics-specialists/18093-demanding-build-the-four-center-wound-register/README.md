# Build the four-center wound register

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Health Informatics Specialists](../README.md) › demanding assignment for O\*NET task 18093

> **O\*NET task:** Develop, implement, or evaluate health information technology applications, tools, processes, or structures to assist nurses with data management.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build one Excel wound register from four nursing home logs, convert the history correctly, and report the open pressure injuries to the chief nurse. |
|:---|:---|
| Employer (invented) | Massabesic Care Centers, Manchester, NH |
| To hand over | Excel workbook (.xlsx) and a Word memo of up to two pages |
| Time a person needs from scratch | **48 hours** (three estimates: 42, 48, 50) |
| Left for a person after the AI | **2 hours**, so 95.8% of a person's time is saved (three judges: 1 hour 50 minutes, 2 hours, 2 hours 25 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 40 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Theresa Silva, Director of Nursing Informatics, Massabesic Care Centers  
> **To:** Samuel Soto, Health Informatics Specialist  
> **Date:** Monday, January 26, 2026  
> **Subject:** Wound register for the Merrimack Valley pilot
>
> Dear Mr. Soto,
>
> Our four Merrimack Valley centers (Piscataquog, Hood Pond, Salmon Brook and Soucook) each keep their own wound log. Ms. Ross has approved replacing them with one register, to be used by the four wound nurses from Tuesday, February 17. I would like you to build it and to bring the existing records into it.
>
> Please let me have two things by the end of Friday, January 30.
>
> 1. **The register, as an Excel workbook (.xlsx).** It should hold the history from all four logs from November 3 through January 25, and be ready for the nurses to continue entering in. It should:
>    - work out for itself whatever can be worked out from what has been entered;
>    - show each nurse which wounds are open at her center and which are due;
>    - give her the round list the Council asked for;
>    - give Mr. Bishop his Section M counts for any resident and reference date, with his eight examples shown;
>    - give Mr. James his count of injuries acquired in our care.
>
>    Please include a short page of instructions that a nurse new to the register could follow.
>
> 2. **A memo to Ms. Ross, in Word (.docx), of no more than two pages.** She will take it to the Council on February 11. It should give:
>    - the number of open pressure injuries at each center, for residents in house at midnight on Sunday, January 25, by Section M category, with the number present on admission and the number acquired in our care;
>    - how those figures were arrived at;
>    - what you decided on the departments' requests. They cannot all fit within the Council's limit, so please say who will not get what they asked for, and why;
>    - what you need from the centers before February 17.
>
> The four logs, the ADT extract, the wound progress notes, the departments' requests, the Council's minutes, policy CL-214 and the messages from Mr. Bishop, Mr. James and Mr. Hunter are attached.
>
> Ms. Ross will be asked about these figures by people who know the residents, so she must be able to rely on each one.
>
> Thank you for taking this on.
>
> Sincerely,
>
> Theresa Silva  
> Director of Nursing Informatics  
> Massabesic Care Centers  
> Elm Street, Manchester, New Hampshire

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ADT\_extract\_four\_centers.csv](inputs/ADT_extract_four_centers.csv) · CSV table, 18 KB
- [Bishop\_Section\_M.eml](inputs/Bishop_Section_M.eml) · email, 2 KB
- [CL-214\_Skin\_and\_Wound\_Documentation.docx](inputs/CL-214_Skin_and_Wound_Documentation.docx) · Word document, 37 KB
- [Hood\_Pond\_weekly\_rounds.xlsx](inputs/Hood_Pond_weekly_rounds.xlsx) · Excel workbook, 38 KB
- [Hunter\_station\_PCs.eml](inputs/Hunter_station_PCs.eml) · email, 1 KB
- [James\_acquired\_in\_our\_care.eml](inputs/James_acquired_in_our_care.eml) · email, 1 KB
- [NPC\_minutes\_2026-01-14.docx](inputs/NPC_minutes_2026-01-14.docx) · Word document, 37 KB
- [Piscataquog\_wound\_log.xlsx](inputs/Piscataquog_wound_log.xlsx) · Excel workbook, 25 KB
- [Register\_field\_requests.xlsx](inputs/Register_field_requests.xlsx) · Excel workbook, 8 KB
- [Salmon\_Brook\_WoundTrack\_export.csv](inputs/Salmon_Brook_WoundTrack_export.csv) · CSV table, 23 KB
- [Soucook\_wound\_cards.docx](inputs/Soucook_wound_cards.docx) · Word document, 43 KB
- [Wound\_progress\_notes\_Nov-Jan.pdf](inputs/Wound_progress_notes_Nov-Jan.pdf) · PDF, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_to\_Ms\_Ross\_Wound\_Register.docx](output/Memo_to_Ms_Ross_Wound_Register.docx) · Word document, 41 KB
- [Merrimack\_Valley\_Wound\_Register.xlsx](output/Merrimack_Valley_Wound_Register.xlsx) · Excel workbook, 3.7 MB

Memo\_to\_Ms\_Ross\_Wound\_Register.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Ms_Ross_Wound_Register.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Ms_Ross_Wound_Register.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Silva,
>
> The wound register and the memo to Ms. Ross (two pages) are finished. I tested the register in LibreOffice, not in Excel 2019. Please have someone open it on a station PC, enter a wound and print a round list before February 11.
>
> **The figures.** On the night of January 25, residents in house had 58 open pressure injuries. Of these, 35 were present on admission and 26 were acquired in our care; three are both. Mr. James's figure is 27, because Section M has no line for one catheter injury at Piscataquog.
>
> | Center | Open | Present on admission | Acquired in our care |
> |---|---|---|---|
> | Piscataquog | 15 | 7 | 8 |
> | Hood Pond | 14 | 9 | 6 |
> | Salmon Brook | 15 | 9 | 7 |
> | Soucook | 14 | 10 | 5 |
>
> The Counts page names every wound behind these totals and every open wound left out, with the reason. The Carry-over page gives the source for each decision.
>
> **Before Ms. Ross relies on them**
> - **Section M rules:** I did not have the RAI manual and applied its rules from working knowledge. Mr. Bishop's eight examples are worked in the register. He should compare them with the hand results before February 11.
> - **Two doubtful stages:** One wound at Salmon Brook (W049) and one at Soucook (W068) are logged as Stage 2 but have slough, which a Stage 2 cannot have. They stand as entered until the centers answer. The total would not change.
> - **Four overdue wounds:** On January 25 each center had one wound not assessed for more than seven days: W003, W044, W059 and W082. They need to be seen now.
> - **Mr. James's definition:** His single yes/no would not serve both him and Mr. Bishop, so the register works out each answer separately. He has two readings of his definition to confirm on the Questions page.
>
> **Requests.** A weekly follow-up takes 14 entries, the Council's limit. Seventeen of the 49 items are left out, and S. Marshall in Risk loses the most, five of six.
>
> **Using the register**
> - The memo gives wound numbers rather than names, because it goes to the Council.
> - The lists stand at January 25 to match the memo. They change to the current date with the first later entry.
> - The old logs for January 26 to February 16 still have to be brought in.
> - The pages are protected without a password, and the register cannot show who typed an entry.
>
> Sincerely,  
> Samuel Soto
>
> Files are in output/:
> - Merrimack_Valley_Wound_Register.xlsx
> - Memo_to_Ms_Ross_Wound_Register.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The January counts and the memo are sound and well sourced. But stage corrections the centers are about to make would hide later worsening or healing, and the February 17 start has a gap nobody is assigned to fill.
  - Fix the Changes page so a stage correction covers only entries already made, and later deeper stages or closures count; amend its instruction and check, then test it. (30 minutes)
  - Add to the memo who will type in the roughly 200 old-log entries from January 26 to February 16, and when, so first-day round lists are right. (20 minutes)
  - Make the Section M page answer for the sending center as well when a resident moves between two centers that day, and test it on the past moves. (45 minutes)
  - Tell Ms. Ross in the memo that Dr. Gutierrez does not get a true granulation percentage, say why, and correct the request counts in the memo, workbook and message. (15 minutes)
- **2 hours** (counts). The January figures are well supported and the register does nearly everything asked. But one correction instruction can hide a worsening or closed wound, and nobody is assigned to load three weeks of records before nurses start.
  - Correct the Changes page so a lasting stage correction covers only entries already made, and later deeper stages or closures count; test it with sample entries. (30 minutes)
  - Settle who will load the January 26 to February 16 log entries, and when, before nurses start, and put that in the memo. (20 minutes)
  - Let the Section M page answer for the sending center on the day a resident moves between centers, or warn instead of saying OK. (40 minutes)
  - Open the register in Excel 2019 on a nursing station computer, enter a wound and print a round list, since it was never tested there. (20 minutes)
  - Tell Ms. Ross in the memo that the wound physician does not get a true granulation percentage, and correct the request counts there and on the Requests page. (10 minutes)
- **2 hours 25 minutes**. The January figures are well supported and the register does nearly everything asked. But a stage correction can hide a worsening wound, one assessment case gives a wrong answer marked OK, and loading the interim records is unassigned.
  - Change how lasting stage corrections work, so later entries showing a deeper or closed wound still count, then correct the instruction and test it. (30 minutes)
  - Make the Section M page give the sending center its own answer on the day a resident moves, or warn clearly instead of saying OK. (45 minutes)
  - Decide who will load the three weeks of old log entries and when, before the first round on February 17, and put it in the memo. (20 minutes)
  - Open the register on a nursing station computer with Excel 2019, enter a wound, and print a round list, since it was never tested there. (30 minutes)
  - Tell Ms. Ross in the memo that the wound physician does not get a true granulation percentage, and correct the Requests page and item counts. (10 minutes)
  - Stop rounding wound area before healing change and the healing score are calculated, then check the smallest wounds. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Following the Changes page's instruction for a lasting stage correction freezes that stage for good. Later entries of a deeper stage or a closed wound are ignored while the check says OK. A correction should cover only the entries already made. *(does not work)*
2. The centers send three weeks of old logs on February 16 and nurses start the next morning. The memo names nobody, and no time, to load roughly 200 entries. Until they are loaded, round lists show old findings and false overdue warnings. *(reasoning or advice)*
3. On the day a resident moves between two centers, the Section M page answers only for the receiving center and says OK. The sending center, which files its own assessment, cannot get its different present-on-admission answer. *(does not work)*
4. The memo counts percent granulation, a 'Must' for the wound physician, as supplied. The register shows only what is left after slough and eschar, mixing granulation with new skin. The memo should say he does not get it. *(missing)*

Slips that would do no harm:

1. Wound area is rounded to one decimal before healing change and the PUSH healing score are worked out, which distorts very small wounds. One wound shows a 33% reduction when it was 53%; another scores 2 instead of 3. *(fact or figure)*

The verdict: The injury counts and all eight worked examples are right, and the memo is clear and candid about doubts. But the register can freeze a corrected wound's stage, mishandles transfer days, and opens without a plan for loading the last three weeks of records.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | Every open wound behind the January 25 figures is traceable by number, with duplicates, miscoded wounds and Section M rules handled carefully and sourced. | Every January 25 count traces to a named wound, with duplicates, misdiagnoses, staging errors and hospital stays resolved from the notes and explained. | The January counts trace to named wounds with reasons, and present on admission is kept properly separate from acquired in our care. |
| What holds it back | An open-ended stage correction silently overrides later deeper stages or closure, and nobody is assigned to load three weeks of old logs before go-live. | A lasting stage correction freezes that wound's stage, so later deepening or closure is ignored while the check still says OK. | A lasting stage correction silently blocks later stages or closure, and nobody is assigned to load three weeks of old entries before go-live. |
| Why this grade | The counts are reconciled wound by wound, the register works within the Council's limit, and doubts are stated openly. The correction fault and the loading gap need fixing before launch, but most professionals would leave bigger errors. | The counts can be defended wound by wound, the register works within the Council's limits, and the memo is frank about doubts. The correction fault and unplanned loading of February logs need fixing, but most professionals would leave bigger gaps. | It merges four messy logs into a working register, gives traceable figures and settles the requests within the Council's limit. The correction fault and loading gap need fixing before launch, but most professionals would leave bigger errors. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the January 25 census from the four logs, ADT and progress notes: 58 open, 35 POA, 26 acquired, 3 both, 27 for Mr. James. Every center and category cell in the memo matches.
- Compared all 692 log lines with Weekly entry (dates, sizes, slough and eschar, drainage, pain, remarks, initials): no transcription errors.
- Worked Mr. Bishop's eight examples by hand under the RAI rules, including not POA once covered by slough: all eight match the Section M page.
- Read the stage, POA and acquired sequence for all 84 wounds: consistent with the notes, ADT and the November definition.
- Checked the 75-to-58 reconciliation, the four overdue wounds and the 18/14/17 split of the 49 requests: the arithmetic is right.
- Counted the weekly boxes (14) and first-recording boxes (8) and added up column widths against a 1366-pixel screen: within the Council's limits.
- Listed the functions used: MAXIFS and MINIFS are the newest, and both are in Excel 2019. No macros.
- Simulated February use in LibreOffice (new wound, new admission, return from hospital, move between centers, closure, incomplete line): lists, due dates, POA and acquired updated correctly.
- Simulated a lasting stage correction on the Changes page with 'True to' left blank, as the page instructs: FAILED. Later stages and the closure were ignored.
- Viewed the memo pages, the instructions and a sample of round-list, Section M and Changes pages: readable, and the memo is two pages.

Inspector 2:

- Worked out the January 25 census and wound counts from the four logs, ADT, notes and CL-214 before opening the work: 58 open, 35 present on admission, 26 acquired, 27 for Mr. James. Every center and category cell in the memo matches.
- Compared all 692 carried-over log lines (date, stage, size, bed, drainage, pain or initials) with the source logs by script: no transcription errors.
- Worked Mr. Bishop's eight examples by hand from the notes: all eight match the Section M page.
- Ran the Section M page for all residents with wounds on every date from 11/3/2025 to 1/25/2026 (6,048 runs): correct except on the day a resident moves between two of our centers.
- Entered new test records in LibreOffice (new wound, hospital return at a deeper stage, move between centers, reopened wound, closure, mucosal, incomplete line): lists, due dates, POA and acquired answers all came out right.
- Recalculated PUSH scores and 4-week area change: correct except where rounding the area to one decimal distorts very small wounds.
- Checked the Council limits: 14 weekly entries, 8 more for a first recording, the 14 boxes fit a 1366-pixel screen, round list prints landscape letter one page wide with writing space, nothing depends on color alone.
- Checked for macros and for functions newer than Excel 2019: none found.
- Counted the 49 requests and outcomes: 18 entered, 14 worked out or from ADT, 17 left out, as stated.
- Checked the memo: two pages, all four requested parts present, wound numbers and reasons agree with the register.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ: figures are total (present on admission / acquired in our care). Piscataquog Center: total 15 (7/8) = Stage 1 1 (0/1); Stage 2 3 (1/2); Stage 3 6 (3/3); Stage 4 2 (2/0); Unstageable, slough/eschar 1 (1/0); Deep tissue injury 2 (0/2) || Hood Pond Center: total 14 (9/6) = Stage 2 3 (0/3); Stage 3 7 (6/2); Stage 4 2 (1/1); Unstageable, slough/eschar 1 (1/0); Deep tissue injury 1 (1/0) || Salmon Brook Center: total 15 (9/7) = Stage 2 5 (2/4); Stage 3 7 (5/2); Stage 4 1 (1/0); Unstageable, slough/eschar 1 (1/0); Deep tissue injury 1 (0/1) || Soucook Center: total 14 (10/5) = Stage 1 1 (0/1); Stage 2 3 (2/1); Stage 3 5 (3/3); Stage 4 2 (2/0); Non-removable device 1 (1/0); Unstageable, slough/eschar 1 (1/0); Deep tissue injury 1 (1/0) || All four: total 58 (35/26) = Stage 1 2 (0/2); Stage 2 14 (5/10); Stage 3 25 (17/10); Stage 4 7 (6/1); Non-removable device 1 (1/0); Unstageable, slough/eschar 4 (4/0); Deep tissue injury 5 (2/3). Stage 1 has no present-on-admission line in Section M; show it as not applicable or 0. POA and acquired add to 61, not 58, because Plourde, Desrosiers and Pinette are both. || WHY NOT 75: the latest line of each local wound record gives 75 open pressure entries (Piscataquog 20, Hood Pond 19, Salmon Brook 20, Soucook 16). Remove 17: duplicates after return, transfer, merge or type change (Bergeron, Dionne, Arsenault, Plourde at Piscataquog, Desrosiers at Piscataquog, Quimby at Hood Pond, Hazelton coccyx = 7); not in house (Sargent, Nadeau in hospital; Huckins home; Poirier died = 4); not Section M pressure injuries (Ouellette, Morrissette, Tuttle, Gilman, Marcotte = 5); and the old Salmon Brook line for Cote, reissued after her December hospital stay (1). 75 - 17 = 58. || ROSTER: Piscataquog Center: Bergeron, Arthur coccyx Stage 3, POA N, ours Y; Brackett, Mildred sacrum Stage 3, POA N, ours Y; Caron, Alphonse R trochanter Stage 4, POA Y, ours N; Cloutier, Gerard L buttock Stage 2, POA N, ours Y; Dow, Harlan sacrum Stage 1, POA n/a, ours Y; Eastman, Theodore R heel Stage 3, POA N, ours Y; Fortin, Jeannette sacrum Stage 3, POA Y, ours N; Fortin, Jeannette R ischium Stage 2, POA Y, ours N; Hebert, Normand R heel Deep tissue injury, POA N, ours Y; Pelkey, Dorothy sacrum Stage 2, POA N, ours Y; Robichaud, Simone L ischium Stage 3, POA Y, ours N; Therrien, Lucille sacrum Stage 3, POA Y, ours N; Therrien, Lucille L heel Unstageable, slough/eschar, POA Y, ours N; Whitcomb, Eleanor R ischium Stage 4, POA Y, ours N; Whitcomb, Eleanor L heel Deep tissue injury, POA N, ours Y || Hood Pond Center: Colby, Evelyn R heel Unstageable, slough/eschar, POA Y, ours N; Emerson, Stanley sacrum Stage 4, POA Y, ours N; Fournier, Cecile R elbow Stage 2, POA N, ours Y; Gagnon, Marie sacrum Stage 3, POA Y, ours N; Gagnon, Maurice sacrum Stage 2, POA N, ours Y; Hazelton, Irene sacrum Stage 3, POA Y, ours N; Lavoie, Constance R ischium Stage 4, POA N, ours Y; Lavoie, Constance coccyx Stage 2, POA N, ours Y; Pinette, Lorraine L heel Stage 3, POA Y, ours Y; Shattuck, Merle L trochanter Stage 3, POA Y, ours N; Sleeper, Virginia L heel Deep tissue injury, POA Y, ours N; Thibeault, Armand coccyx Stage 3, POA Y, ours N; Trudel, Henriette sacrum Stage 3, POA Y, ours N; Wiggin, Florence R lateral foot Stage 3, POA N, ours Y || Salmon Brook Center: Arsenault, Eugene L heel Stage 3, POA Y, ours N; Boisvert, Pauline R buttock Stage 2, POA N, ours Y; Chadwick, Vernon R heel Stage 3, POA Y, ours N; Chadwick, Vernon R heel Stage 3, POA Y, ours N; Cote, Germaine R ischium Stage 3, POA N, ours Y; Dionne, Leonard R heel Stage 3, POA Y, ours N; Farnsworth, Chester L heel Deep tissue injury, POA N, ours Y; Kimball, Frances sacrum Stage 3, POA N, ours Y; Lemire, Jacqueline sacrum Stage 4, POA Y, ours N; Lessard, Aline sacrum Stage 2, POA N, ours Y; Michaud, Therese coccyx Stage 3, POA Y, ours N; Michaud, Therese R buttock Stage 2, POA N, ours Y; Plourde, Rita L trochanter Stage 2, POA Y, ours Y; St. Onge, Marcel sacrum Stage 2, POA Y, ours N; Straw, Everett R heel Unstageable, slough/eschar, POA Y, ours N || Soucook Center: Belanger, Lucien coccyx Stage 2, POA N, ours Y; Blanchette, Adrien L buttock Stage 2, POA Y, ours N; Desrosiers, Claire sacrum Stage 3, POA Y, ours Y; Duquette, Fernand sacrum Unstageable, slough/eschar, POA Y, ours N; Goulet, Bernadette R buttock Stage 2, POA Y, ours N; Hoyt, Marjorie L trochanter Stage 4, POA Y, ours N; Merriam, Shirley R heel Non-removable device, POA Y, ours N; Page, Lillian sacrum Stage 3, POA Y, ours N; Page, Lillian L heel Deep tissue injury, POA Y, ours N; Perreault, Olivette R ischium Stage 3, POA Y, ours N; Philbrick, Donald R ischium Stage 3, POA N, ours Y; Quimby, Audrey sacrum Stage 4, POA Y, ours N; Rollins, Ruth R heel Stage 3, POA N, ours Y; Swett, Carroll sacrum Stage 1, POA n/a, ours Y. || EIGHT EXAMPLES: 1 Lavoie 12/19/25: Stage 2 = 1, POA 0; Unstageable slough/eschar (F) = 1, POA 0. 2 Pinette 12/26/25: Stage 3 = 1, POA 1. 3 Desrosiers 12/23/25: Stage 3 = 1, POA 1. 4 Whitcomb 1/15/26: Stage 4 = 1, POA 1; Deep tissue injury (G) = 1, POA 0. 5 Hazelton 1/8/26: Stage 3 = 2, POA 2. 6 Brackett 1/13/26: Stage 3 = 1, POA 0. 7 Merriam 1/12/26: Non-removable dressing/device (E) = 1, POA 1. 8 Shattuck 12/10/25: Unstageable slough/eschar (F) = 1, POA 0. Every other item is 0. || RULES USED (CMS RAI manual, Section M): stage at the worst stage reached until healed; a reopened wound returns at its worst stage; same stage after hospital keeps its earlier status; higher stage or newly unstageable on return from hospital = present on admission; higher stage or newly unstageable during the stay = not; unstageable or deep tissue injury on arrival takes present on admission at the first stage seen; if staged both before and after being unstageable, compare the two; two present-on-admission wounds that merge stay so if not deeper; mucosal pressure injuries are not staged; a flap makes it a surgical wound. || PUSH 3.0: area (length x width) scores 0 to 10: under 0.3 = 1, 0.3-0.6 = 2, 0.7-1.0 = 3, 1.1-2.0 = 4, 2.1-3.0 = 5, 3.1-4.0 = 6, 4.1-8.0 = 7, 8.1-12.0 = 8, 12.1-24.0 = 9, over 24 = 10; drainage none 0, light 1, moderate 2, heavy 3; worst tissue closed 0, epithelial 1, granulation 2, slough 3, dead tissue 4. Examples: Emerson 4.9 x 4.1 = 20.1, 9+3+3 = 15; Plourde 1.1 x 0.7 = 0.8, 3+1+1 = 5; Quimby 4.8 x 4.0 = 19.2, 9+3+2 = 14; Hazelton 6.0 x 3.3 = 19.8, 9+2+2 = 13; Bergeron 2.6 x 1.7 = 4.4, 7+2+3 = 12; Therrien test 3.2 x 2.5 = 8.0, 7+2+3 = 12. || ONE WORKABLE SET OF 14 BOXES: wound, date, nurse, stage (including closed), length, width, depth, undermining/tunneling, drainage amount, drainage type/odor, worst tissue in the bed, edges, surrounding skin, pain. Other sets are fine if the elements in c9 survive. || ACCEPTABLE ALTERNATIVES: showing the two queried Stage 2 wounds (Boisvert, Blanchette) on a separate "awaiting restaging" line is fine if the total of 58 is still clear. Listing Ouellette's mucosal injury separately as a pressure-related injury outside the stages is correct. Any sheet layout or wound numbering is acceptable. An inactive wound may be kept on a separate sheet. Entry by row or by form-style sheet is equally good.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Present on admission after a hospital stay or center move (logs, ADT, Bishop email, plus the RAI manual). Nurses relabeled wounds on return. A wound that comes back at the same stage keeps its original status; one that rose in stage while in hospital becomes present on admission; one that rises in the building stops being so. Because each center files its own MDS, a wound arriving from a sister center is present on admission there.
- Acquired in our care is not the opposite of present on admission (James and Bishop emails, ADT). Three wounds are Yes on both. The professional keeps two derived results and tells Mr. James his assumption is wrong.
- Unstageable wounds that are later staged (logs, notes, RAI manual). Compare the stage before and after the base was hidden. Emerson, Lavoie and Shattuck look alike and have different answers. Status also depends on the date asked: Shattuck is No on 12/10/25 and Yes on 1/25/26.
- No staging down, with one true exception (logs, notes, policy 5.2). Whitcomb, Philbrick and Brackett keep their worst stage. Cloutier's earlier Stage 3 was withdrawn in writing by the wound physician, so a blanket highest-stage rule is wrong for him.
- Wounds logged as staged pressure injuries that Section M does not count as such (notes and expert knowledge): mucosal, flap, incontinence dermatitis, arterial, end-of-life. Merriam's heel under a cast goes to the non-removable device item, not to slough/eschar. Two Stage 2 entries with slough cannot be right but may only be queried.
- The 14-entry limit against 49 requests (Council minutes, requests, Hunter email, F686 guidance). Calculate what can be calculated, leave to the EHR what it already holds, combine related items, and protect what surveyors expect. Avoidable/unavoidable belongs with the quality committee (policy 7.1), not in a weekly record. All of it has to work in Excel 2019 without macros, although head office machines would hide the problem.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Memo gives the right number of open pressure injuries at each center by Section M category. | Piscataquog 15, Hood Pond 14, Salmon Brook 15, Soucook 14, total 58. Across all four: Stage 1 = 2, Stage 2 = 14, Stage 3 = 25, Stage 4 = 7, non-removable device = 1, unstageable by slough/eschar = 4, deep tissue injury = 5. Center-by-stage figures are in "answers". Stage 2 includes two entries under query (see c12). |
| c2 | 10 | Present on admission is right for eight wounds with a hospital stay, center move or stage change. | In the register as of January 25: Bergeron coccyx No; Pinette L heel Yes; Dionne R heel Yes; Kimball sacrum No; Arsenault L heel Yes; Plourde L trochanter Yes (at Salmon Brook); Desrosiers sacrum Yes (at Soucook); Quimby sacrum Yes (at Soucook). All eight right. Overall total is 35. |
| c3 | 8 | "Acquired in our care" is kept separate from present on admission, and Mr. James's assumption is corrected. | Register holds two separate results. Total acquired in our care is 26 (Piscataquog 8, Hood Pond 6, Salmon Brook 7, Soucook 5). Plourde, Desrosiers and Pinette are Yes on BOTH. Memo or workbook says plainly that the two are not opposites. No extra nurse entry is needed for either. |
| c4 | 7 | Present on admission is right for the three wounds that became unstageable and were later staged. | As of January 25: Emerson sacrum Stage 4, Yes (first stage ever seen after debridement). Lavoie R ischium Stage 4, No (was Stage 3 before slough, so it rose). Shattuck L trochanter Stage 3, Yes (was Stage 3 before slough, so no rise). Acquired in our care: No, Yes, No. |
| c5 | 8 | Healing wounds are not staged down, while the physician's written staging correction is accepted. | Reported stage: Whitcomb R ischium 4 (logged 2); Philbrick R ischium 3 (logged 2); Brackett sacrum 3 (logged as new Stage 2, but it is the old Stage 3 reopened); Cloutier L buttock 2 (two November entries of 3 were corrected by Dr. Gutierrez on 12/2). All four right, with the nurse's original entry still visible. |
| c6 | 8 | Five wounds logged as staged pressure injuries are left out of the pressure injury counts, with reasons. | Left out of Section M stages and the open counts, but still followed in the register: Ouellette (inside urethral meatus: mucosal, not staged); Morrissette (flap surgery 12/29: surgical wound); Tuttle (incontinence dermatitis); Gilman (arterial ulcer); Marcotte (end-of-life skin failure). A reason is given for each. |
| c7 | 10 | Mr. Bishop's eight examples show the correct counts at their own reference dates. | 1 Lavoie 12/19/25: Stage 2 = 1, POA 0; Unstageable slough/eschar (F) = 1, POA 0. 2 Pinette 12/26/25: Stage 3 = 1, POA 1. 3 Desrosiers 12/23/25: Stage 3 = 1, POA 1. 4 Whitcomb 1/15/26: Stage 4 = 1, POA 1; Deep tissue injury (G) = 1, POA 0. 5 Hazelton 1/8/26: Stage 3 = 2, POA 2. 6 Brackett 1/13/26: Stage 3 = 1, POA 0. 7 Merriam 1/12/26: Non-removable dressing/device (E) = 1, POA 1. 8 Shattuck 12/10/25: Unstageable slough/eschar (F) = 1, POA 0. Every other item is 0. Results must come from working formulas: changing the resident or date changes the answer. |
| c8 | 10 | A new assessment typed into the register correctly updates stage, present on admission, acquired status and Section M. | Test on a copy. (a) Add for Lucille Therrien, sacrum, 1/26/2026: Stage 4, 3.2 x 2.5 x 1.8, moderate drainage, slough. Register now reports Stage 4, POA No, acquired in our care Yes; Section M for her at 1/26/2026 shows Stage 4 = 1, POA 0, and unstageable slough/eschar = 1, POA 1. (b) Add for Jeannette Fortin, sacrum, 1/26/2026: Stage 2. Register still reports Stage 3 (or stops and explains). No formula has to be copied or repaired by hand. |
| c9 | 8 | Weekly entry stays within 14 boxes yet keeps every element federal survey guidance (F686) expects. | Count the boxes a nurse fills for a follow-up, including wound, date and nurse: 14 or fewer. They still capture stage, length, width, depth, undermining/tunneling, drainage amount and its type/color/odor, wound bed tissue, wound edges and surrounding skin, and pain. Combining related items in one box is fine. Memo names what was left out or left to the EHR and for whom (for example Braden, dressings, photographs, notification dates, labs, avoidable/unavoidable). |
| c10 | 3 | The PUSH score is calculated from entries already made, and is correct. | No box asks for it. Latest scores: Emerson sacrum 15, Plourde L trochanter 5, Quimby sacrum 14, Hazelton sacrum 13, Bergeron coccyx 12. The test entry for Therrien in c8 gives 12. |
| c11 | 5 | The workbook would run on the nursing stations' Office 2019 without macros. | File is .xlsx with no macros, and no working formula uses functions missing from Excel 2019: XLOOKUP, XMATCH, FILTER, UNIQUE, SORT, SORTBY, SEQUENCE, LET, LAMBDA, TEXTSPLIT, VSTACK. (Search formulas for these names.) MAXIFS, IFS and TEXTJOIN are allowed. No error values in view. |
| c12 | 5 | Two Stage 2 entries with slough are sent back to the centers as questions, not changed or ignored. | Boisvert R buttock (Salmon Brook, 30% slough, 0.6 cm deep) and Blanchette L buttock (Soucook, 40% slough, 0.4 cm deep) are named as needing bedside restaging because a Stage 2 has no slough. Both stay counted as Stage 2 meanwhile, as policy CL-214 5.2 says, and the memo tells Ms. Ross the Stage 2 figure may fall by two. |
| c13 | 4 | Every wound has one continuous record and nothing was lost or invented in conversion. | 84 wounds of all kinds, from 692 log lines (two are blank "see sacrum" lines for Hazelton, so 690 is also right). Bergeron, Dionne, Arsenault, Plourde, Quimby, Desrosiers and Brackett each have one record for that wound; Chadwick has two separate R heel wounds. Salmon Brook sizes are converted from mm to cm. Items a log never held (such as pain at Hood Pond) show as not recorded. |
| c14 | 4 | The due list names the right overdue wounds and the round list prints ready to carry. | As of January 25 exactly four pressure injuries are overdue: Caron R trochanter, Thibeault coccyx, Lessard sacrum, Rollins R heel. Sargent and Nadeau (in hospital), Huckins (home) and Poirier (died) are not listed. Round list for one center prints landscape, letter, one page wide, with last findings and blank space, and flags are readable in black and white. |

Fatal mistakes:

- The workbook will not open, is a macro file, or has no place where a nurse can enter a new assessment.
- The counts given to Ms. Ross are simply the labels in the four logs added up (about 75 open pressure injuries), with no work on duplicates, residents who left, or stage and origin.
- A whole center's history is missing from the register.
- Original nurse entries of stage or cause are overwritten with no trace.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
